BEGIN;

ALTER TABLE public.am_users ADD COLUMN IF NOT EXISTS sync_revision bigint NOT NULL DEFAULT 0;

CREATE TABLE IF NOT EXISTS public.am_account_operations (
    username text NOT NULL,
    operation_id text NOT NULL,
    PRIMARY KEY (username, operation_id)
);
ALTER TABLE public.am_account_operations ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON public.am_account_operations FROM PUBLIC, anon, authenticated;
GRANT SELECT, INSERT ON public.am_account_operations TO service_role;

CREATE OR REPLACE FUNCTION public.am_commit_account(
    p_username text,
    p_expected_revision bigint,
    p_operation_id text,
    p_payload jsonb
)
RETURNS text
LANGUAGE plpgsql
SECURITY INVOKER
SET search_path = ''
AS $$
DECLARE
    current_revision bigint;
    updated_profile public.am_users%ROWTYPE;
BEGIN
    SELECT sync_revision INTO current_revision
    FROM public.am_users WHERE username = p_username FOR UPDATE;

    IF EXISTS (
        SELECT 1 FROM public.am_account_operations
        WHERE username = p_username AND operation_id = p_operation_id
    ) THEN
        RETURN 'applied';
    END IF;

    IF current_revision IS DISTINCT FROM p_expected_revision THEN
        RETURN 'conflict';
    END IF;

    -- Accept existing installations whose payload column is JSON, JSONB or text.
    updated_profile := jsonb_populate_record(
        NULL::public.am_users, jsonb_build_object('payload', p_payload, 'updated_at', now())
    );

    IF p_expected_revision IS NULL THEN
        INSERT INTO public.am_users (username, payload, updated_at, sync_revision)
        VALUES (p_username, updated_profile.payload, updated_profile.updated_at, 1)
        ON CONFLICT (username) DO NOTHING;
        IF NOT FOUND THEN
            IF EXISTS (
                SELECT 1 FROM public.am_account_operations
                WHERE username = p_username AND operation_id = p_operation_id
            ) THEN
                RETURN 'applied';
            END IF;
            RETURN 'conflict';
        END IF;
    ELSE
        UPDATE public.am_users
        SET payload = updated_profile.payload, updated_at = updated_profile.updated_at,
            sync_revision = current_revision + 1
        WHERE username = p_username;
    END IF;

    INSERT INTO public.am_account_operations (username, operation_id)
    VALUES (p_username, p_operation_id);
    RETURN 'saved';
END;
$$;

REVOKE ALL ON FUNCTION public.am_commit_account(text, bigint, text, jsonb) FROM PUBLIC, anon, authenticated;
GRANT EXECUTE ON FUNCTION public.am_commit_account(text, bigint, text, jsonb) TO service_role;
NOTIFY pgrst, 'reload schema';

COMMIT;
