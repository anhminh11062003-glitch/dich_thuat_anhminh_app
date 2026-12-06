"""Nhóm "Giao tiếp cơ bản": bộ 25–32. Định dạng xem trong vocab_decks.py."""
from typing import List, Tuple

DECKS_RAW: List[Tuple[str, str, str]] = []

DECKS_RAW.append(("25. Chào hỏi & Xã giao (Приветствия и вежливость)", "A1", """
До́брой но́чи|đô-brôi nô-chi|Chúc ngủ ngon|Good night|До́брой но́чи, до за́втра!|Chúc ngủ ngon, mai gặp nhé!
До встре́чи|đa vxtrê-chi|Hẹn gặp lại|See you|До встре́чи в понеде́льник!|Hẹn gặp lại vào thứ Hai!
До за́втра|đa záf-tra|Hẹn mai gặp|See you tomorrow|До за́втра, друзья́!|Hẹn mai gặp lại các bạn!
Как дела́?|kak đi-lá|Dạo này thế nào?|How are you?|Как дела́? — Спаси́бо, хорошо́.|Dạo này thế nào? — Cảm ơn, tốt.
Хорошо́|kha-ra-shô|Tốt|Good / Fine|У меня́ всё хорошо́.|Mọi thứ của tôi đều tốt.
Норма́льно|nar-mál-nơ|Bình thường / ổn|OK / Fine|Как экза́мен? — Норма́льно.|Kỳ thi thế nào? — Cũng ổn.
Пло́хо|plô-kha|Tệ / không tốt|Bad|Сего́дня я пло́хо спал.|Hôm nay tôi ngủ không ngon.
А у вас?|a u vas|Còn bạn thì sao? (lịch sự)|And you? (formal)|У меня́ всё хорошо́, а у вас?|Tôi vẫn tốt, còn anh/chị thì sao?
Как тебя́ зову́т?|kak ti-byá za-vút|Bạn tên là gì?|What's your name?|Как тебя́ зову́т? — Меня́ зову́т Минь.|Bạn tên gì? — Tôi tên là Minh.
Меня́ зову́т...|mi-nyá za-vút|Tôi tên là...|My name is...|Меня́ зову́т Ань Минь.|Tôi tên là Anh Minh.
О́чень прия́тно|ô-chin pri-yát-nơ|Rất vui được gặp bạn|Nice to meet you|О́чень прия́тно познако́миться!|Rất vui được làm quen!
Познако́мьтесь|pa-zna-kôm-ti-xi|Xin giới thiệu / hãy làm quen|Let me introduce|Познако́мьтесь, э́то мой друг.|Xin giới thiệu, đây là bạn tôi.
Отку́да вы?|at-kú-đa vư|Bạn đến từ đâu?|Where are you from?|Отку́да вы? — Я из Вьетна́ма.|Bạn đến từ đâu? — Tôi đến từ Việt Nam.
Я из Вьетна́ма|ya iz vyêt-ná-ma|Tôi đến từ Việt Nam|I'm from Vietnam|Я из Вьетна́ма, учу́сь в Петербу́рге.|Tôi đến từ Việt Nam, đang học ở Sankt-Peterburg.
Я студе́нт|ya xtu-đyént|Tôi là sinh viên (nam)|I'm a student (m.)|Я студе́нт пе́рвого ку́рса.|Tôi là sinh viên năm nhất.
Я студе́нтка|ya xtu-đyént-ka|Tôi là sinh viên (nữ)|I'm a student (f.)|Я студе́нтка второ́го ку́рса.|Tôi là sinh viên năm hai.
Говори́ть по-ру́сски|ga-va-rít pa-rúx-ki|Nói tiếng Nga|To speak Russian|Я немно́го говорю́ по-ру́сски.|Tôi nói được một chút tiếng Nga.
Я не понима́ю|ya ni pa-ni-má-yu|Tôi không hiểu|I don't understand|Извини́те, я не понима́ю.|Xin lỗi, tôi không hiểu.
Ещё раз, пожа́луйста|yi-shô ras pa-zhá-lu-xta|Làm ơn một lần nữa|Once more, please|Ещё раз, пожа́луйста, ме́дленно.|Làm ơn nhắc lại một lần nữa, chậm thôi.
Говори́те ме́дленнее|ga-va-rí-ti myêđ-lin-ni-yê|Xin nói chậm hơn|Please speak slower|Говори́те ме́дленнее, пожа́луйста.|Xin hãy nói chậm hơn.
Как э́то пи́шется?|kak ê-ta pí-shi-txa|Từ này viết thế nào?|How is it spelled?|Как э́то пи́шется по-ру́сски?|Từ này viết bằng tiếng Nga thế nào?
Как по-ру́сски...?|kak pa-rúx-ki|Tiếng Nga nói ... thế nào?|How do you say ... in Russian?|Как по-ру́сски «cái cốc»?|Tiếng Nga «cái cốc» nói thế nào?
Коне́чно|ka-nyêsh-nơ|Tất nhiên|Of course|Мо́жно войти́? — Коне́чно!|Tôi vào được không? — Tất nhiên!
Да|đa|Vâng / Có|Yes|Да, я студе́нт.|Vâng, tôi là sinh viên.
Нет|nyêt|Không|No|Нет, спаси́бо.|Không, cảm ơn.
Мо́жет быть|mô-zhit bưt|Có thể|Maybe|Мо́жет быть, я приду́ за́втра.|Có thể ngày mai tôi sẽ đến.
Ничего́|ni-chi-vô|Không sao|It's OK|Извини́те! — Ничего́, всё хорошо́.|Xin lỗi! — Không sao, mọi chuyện ổn.
Большо́е спаси́бо|bal-shô-yê xpa-xí-bơ|Cảm ơn rất nhiều|Thank you very much|Большо́е спаси́бо за по́мощь!|Cảm ơn rất nhiều vì đã giúp đỡ!
Не́ за что|nyê za shtô|Không có chi|Don't mention it|Спаси́бо! — Не́ за что.|Cảm ơn! — Không có chi.
С днём рожде́ния!|z dnyôm razh-đyê-ni-ya|Chúc mừng sinh nhật!|Happy birthday!|С днём рожде́ния, дорого́й друг!|Chúc mừng sinh nhật, người bạn thân mến!
С Но́вым го́дом!|x nô-vưm gô-đam|Chúc mừng năm mới!|Happy New Year!|С Но́вым го́дом, жела́ю сча́стья!|Chúc mừng năm mới, chúc bạn hạnh phúc!
Поздравля́ю!|paz-đrav-lyá-yu|Xin chúc mừng!|Congratulations!|Поздравля́ю с побе́дой!|Chúc mừng chiến thắng!
Жела́ть — пожела́ть|zhi-lát — pa-zhi-lát|Chúc (НСВ — СВ)|To wish|Жела́ю тебе́ успе́хов!|Chúc bạn thành công!
Добро́ пожа́ловать!|đab-rô pa-zhá-la-vat|Chào mừng bạn!|Welcome!|Добро́ пожа́ловать в Росси́ю!|Chào mừng bạn đến nước Nga!
Прия́тного дня!|pri-yát-na-va đnya|Chúc một ngày tốt lành!|Have a nice day!|Спаси́бо, прия́тного дня!|Cảm ơn, chúc bạn một ngày tốt lành!
"""))

DECKS_RAW.append(("26. Số đếm & Số thứ tự (Числа)", "A1", """
Ноль|nôl|Số không|Zero|Температу́ра — ноль гра́дусов.|Nhiệt độ là không độ.
Оди́н / одна́ / одно́|a-đín / ad-ná / ad-nô|Một (giống đực / cái / trung)|One (m / f / n)|У меня́ оди́н брат и одна́ сестра́.|Tôi có một anh trai và một chị gái.
Два / две|đva / đvyê|Hai|Two|Две ко́мнаты и два окна́.|Hai căn phòng và hai cửa sổ.
Три|tri|Ba|Three|Три студе́нта в ко́мнате.|Có ba sinh viên trong phòng.
Четы́ре|chi-tứ-ri|Bốn|Four|Четы́ре ча́са утра́.|Bốn giờ sáng.
Пять|pyát|Năm|Five|Пять рубле́й.|Năm rúp.
Шесть|shêxt|Sáu|Six|Шесть студе́нтов.|Sáu sinh viên.
Семь|xyêm|Bảy|Seven|Семь дней в неде́ле.|Một tuần có bảy ngày.
Во́семь|vô-xyêm|Tám|Eight|Во́семь часо́в ве́чера.|Tám giờ tối.
Де́вять|đyê-vyat|Chín|Nine|Де́вять ме́сяцев.|Chín tháng.
Оди́ннадцать|a-đín-na-tsat|Mười một|Eleven|В гру́ппе оди́ннадцать челове́к.|Trong nhóm có mười một người.
Двена́дцать|đvi-nát-tsat|Mười hai|Twelve|Двена́дцать ме́сяцев в году́.|Một năm có mười hai tháng.
Трина́дцать|tri-nát-tsat|Mười ba|Thirteen|Ему́ трина́дцать лет.|Cậu ấy mười ba tuổi.
Четы́рнадцать|chi-tứr-na-tsat|Mười bốn|Fourteen|Четы́рнадцать дней — две неде́ли.|Mười bốn ngày là hai tuần.
Пятна́дцать|pit-nát-tsat|Mười lăm|Fifteen|Пятна́дцать мину́т переры́ва.|Giải lao mười lăm phút.
Шестна́дцать|shix-nát-tsat|Mười sáu|Sixteen|Шестна́дцать гра́дусов тепла́.|Mười sáu độ ấm.
Семна́дцать|xim-nát-tsat|Mười bảy|Seventeen|Ей семна́дцать лет.|Cô ấy mười bảy tuổi.
Восемна́дцать|va-xim-nát-tsat|Mười tám|Eighteen|Восемна́дцать лет — совершенноле́тие.|Mười tám tuổi là tuổi trưởng thành.
Девятна́дцать|đi-vit-nát-tsat|Mười chín|Nineteen|Мне девятна́дцать лет.|Tôi mười chín tuổi.
Два́дцать|đvát-tsat|Hai mươi|Twenty|Два́дцать студе́нтов в ауди́тории.|Hai mươi sinh viên trong giảng đường.
Три́дцать|trít-tsat|Ba mươi|Thirty|В ме́сяце три́дцать дней.|Một tháng có ba mươi ngày.
Со́рок|xô-rak|Bốn mươi|Forty|Ле́кция идёт со́рок мину́т.|Bài giảng kéo dài bốn mươi phút.
Пятьдеся́т|pit-đi-xyát|Năm mươi|Fifty|Пятьдеся́т проце́нтов.|Năm mươi phần trăm.
Шестьдеся́т|shiz-đi-xyát|Sáu mươi|Sixty|В часе́ шестьдеся́т мину́т.|Một giờ có sáu mươi phút.
Се́мьдесят|xyêm-đi-xyat|Bảy mươi|Seventy|Се́мьдесят пять рубле́й.|Bảy mươi lăm rúp.
Во́семьдесят|vô-xyêm-đi-xyat|Tám mươi|Eighty|Во́семьдесят студе́нтов на пото́ке.|Có tám mươi sinh viên trong một khóa.
Девяно́сто|đi-vi-nô-xta|Chín mươi|Ninety|Девяно́сто мину́т — це́лая па́ра.|Chín mươi phút là một cặp tiết đầy đủ.
Сто|xtô|Một trăm|One hundred|Сто рубле́й — э́то ма́ло.|Một trăm rúp là ít.
Две́сти|đvyêx-ti|Hai trăm|Two hundred|Две́сти гра́ммов сы́ра.|Hai trăm gam phô mai.
Три́ста|trí-xta|Ba trăm|Three hundred|Три́ста рубле́й за ме́сяц.|Ba trăm rúp một tháng.
Пятьсо́т|pit-xôt|Năm trăm|Five hundred|Пятьсо́т ме́тров до метро́.|Năm trăm mét đến ga tàu điện ngầm.
Ты́сяча|tứ-xi-cha|Một nghìn|Thousand|Ты́сяча рубле́й — не так ма́ло.|Một nghìn rúp không phải là ít.
Миллио́н|mil-lyôn|Một triệu|Million|В Петербу́рге пять миллио́нов жи́телей.|Sankt-Peterburg có năm triệu dân.
Пе́рвый|pyêr-vưi|Thứ nhất|First|Пе́рвый уро́к начина́ется в во́семь.|Tiết học đầu tiên bắt đầu lúc tám giờ.
Второ́й|fta-rôi|Thứ hai|Second|Второ́й эта́ж — спра́ва.|Tầng hai ở bên phải.
Тре́тий|trê-ti|Thứ ba|Third|Тре́тий курс — са́мый тру́дный.|Năm thứ ba là khó nhất.
Четвёртый|chit-vyốr-tưi|Thứ tư|Fourth|Четвёртый ряд, шесто́е ме́сто.|Hàng thứ tư, chỗ thứ sáu.
Пя́тый|pyá-tưi|Thứ năm|Fifth|Мы живём на пя́том этаже́.|Chúng tôi sống ở tầng năm.
Деся́тый|đi-xyá-tưi|Thứ mười|Tenth|Он на деся́том ме́сте.|Anh ấy đứng thứ mười.
Полови́на|pa-la-ví-na|Một nửa|Half|Полови́на гру́ппы сдала́ экза́мен.|Một nửa nhóm đã thi xong.
Че́тверть|chêt-vyêrt|Một phần tư|Quarter|Ле́кция начина́ется без че́тверти де́вять.|Bài giảng bắt đầu lúc tám giờ kém mười lăm.|A2
Ско́лько?|xkôl-ka|Bao nhiêu?|How many / much?|Ско́лько вам лет?|Bạn bao nhiêu tuổi?
Не́сколько|nyêx-kôl-ka|Một vài|Several|Мне ну́жно не́сколько мину́т.|Tôi cần vài phút.
Мно́го / ма́ло|mnô-ga / má-la|Nhiều / ít|Much / Little|У нас мно́го рабо́ты и ма́ло вре́мени.|Chúng tôi nhiều việc mà ít thời gian.
"""))

DECKS_RAW.append(("27. Thời gian & Lịch (Время и календарь)", "A1", """
Вре́мя|vrê-mya|Thời gian|Time|У меня́ нет вре́мени.|Tôi không có thời gian.
Час|chax|Giờ|Hour|Кото́рый час?|Mấy giờ rồi?
Мину́та|mi-nú-ta|Phút|Minute|Подожди́ одну́ мину́ту.|Đợi một phút nhé.
Секу́нда|xi-kún-đa|Giây|Second|Ещё одна́ секу́нда!|Thêm một giây nữa!
День|đyên|Ngày|Day|Како́й сего́дня день неде́ли?|Hôm nay là thứ mấy?
Неде́ля|ni-đyê-lya|Tuần|Week|На э́той неде́ле у нас три экза́мена.|Tuần này chúng tôi có ba kỳ thi.
Ме́сяц|mê-xyats|Tháng|Month|Че́рез ме́сяц нача́ло семе́стра.|Một tháng nữa là bắt đầu học kỳ.
Год|gôt|Năm|Year|Я в Росси́и уже́ полтора́ го́да.|Tôi ở Nga được một năm rưỡi rồi.
У́тро|ú-tra|Buổi sáng|Morning|У́тром я пью ко́фе.|Buổi sáng tôi uống cà phê.
Ве́чер|vyê-chir|Buổi tối|Evening|Ве́чером мы гуля́ем.|Buổi tối chúng tôi đi dạo.
Ночь|nôch|Ban đêm|Night|Но́чью я сплю.|Ban đêm tôi ngủ.
Днём|dnyôm|Ban ngày / buổi trưa|In the daytime|Днём у меня́ заня́тия.|Ban ngày tôi có lớp.
Сего́дня|xi-vôđ-nya|Hôm nay|Today|Сего́дня у нас ле́кция.|Hôm nay chúng tôi có bài giảng.
Вчера́ ве́чером|vchi-rá vyê-chi-ram|Tối hôm qua|Last evening|Вчера́ ве́чером я смотре́л фильм.|Tối hôm qua tôi đã xem phim.
За́втра|záf-tra|Ngày mai|Tomorrow|За́втра у меня́ экза́мен.|Ngày mai tôi có kỳ thi.
Послеза́втра|pos-li-záf-tra|Ngày kia|The day after tomorrow|Послеза́втра мы лети́м домо́й.|Ngày kia chúng tôi bay về nhà.
Позавчера́|pa-zaf-chi-rá|Hôm kia|The day before yesterday|Позавчера́ была́ гроза́.|Hôm kia có giông.
Сейча́с|xi-chás|Bây giờ|Now|Что ты де́лаешь сейча́с?|Bây giờ bạn đang làm gì?
Понеде́льник|pa-ni-đyếl-nik|Thứ Hai|Monday|В понеде́льник у нас ле́кция по ма́тематике.|Thứ Hai chúng tôi có bài giảng toán.
Вто́рник|ftôr-nik|Thứ Ba|Tuesday|Во вто́рник я иду́ в спортза́л.|Thứ Ba tôi đi tập gym.
Среда́|xri-đá|Thứ Tư|Wednesday|В сре́ду бу́дет контро́льная.|Thứ Tư sẽ có bài kiểm tra.
Четве́рг|chit-vyêrk|Thứ Năm|Thursday|В четве́рг мы сдаём рефера́т.|Thứ Năm chúng tôi nộp bài tiểu luận.
Пя́тница|pyát-ni-tsa|Thứ Sáu|Friday|В пя́тницу я свобо́ден.|Thứ Sáu tôi rảnh.
Суббо́та|xu-bô-ta|Thứ Bảy|Saturday|В суббо́ту мы е́здим на экску́рсию.|Thứ Bảy chúng tôi đi tham quan.
Выходны́е|vư-kha-đnứ-yê|Cuối tuần / ngày nghỉ|Weekend|На выходны́х я е́зжу в центр.|Cuối tuần tôi hay vào trung tâm.
Янва́рь|yin-vár|Tháng Một|January|В январе́ у нас зи́мняя сесси́я.|Tháng Một chúng tôi có kỳ thi mùa đông.
Февра́ль|fiv-rál|Tháng Hai|February|В феврале́ са́мые си́льные моро́зы.|Tháng Hai có những đợt rét nhất.
Март|mart|Tháng Ba|March|В ма́рте начина́ется весна́.|Tháng Ba mùa xuân bắt đầu.
Апре́ль|ap-ryêl|Tháng Tư|April|В апре́ле та́ет снег.|Tháng Tư tuyết tan.
Май|mai|Tháng Năm|May|В ма́е мы отдыха́ем на пра́здники.|Tháng Năm chúng tôi nghỉ lễ.
Ию́нь|i-yún|Tháng Sáu|June|В ию́не — бе́лые но́чи.|Tháng Sáu có những đêm trắng.
Ию́ль|i-yúl|Tháng Bảy|July|В ию́ле мы е́дем на мо́ре.|Tháng Bảy chúng tôi đi biển.
А́вгуст|áv-gust|Tháng Tám|August|В а́вгусте бы́вает жа́ркая пого́да.|Tháng Tám thường nóng.
Сентя́брь|xin-tyábr|Tháng Chín|September|Пе́рвого сентября́ начина́ется уче́ба.|Ngày một tháng Chín năm học bắt đầu.
Октя́брь|ak-tyábr|Tháng Mười|October|В октябре́ иду́т дожди́.|Tháng Mười hay có mưa.
Ноя́брь|na-yábr|Tháng Mười Một|November|В ноябре́ выпада́ет пе́рвый снег.|Tháng Mười Một có tuyết đầu mùa.
Дека́брь|di-kábr|Tháng Mười Hai|December|В декабре́ — но́вогодние пра́здники.|Tháng Mười Hai có kỳ nghỉ năm mới.
Ра́но|rá-nơ|Sớm|Early|Я встаю́ о́чень ра́но.|Tôi dậy rất sớm.
По́здно|pôz-nơ|Muộn|Late|Не ложи́сь спать по́здно.|Đừng đi ngủ muộn.
Всегда́|fxig-đá|Luôn luôn|Always|Он всегда́ прихо́дит во́время.|Anh ấy lúc nào cũng đến đúng giờ.
Ча́сто|chá-xtơ|Thường xuyên|Often|Я ча́сто звоню́ домо́й.|Tôi thường gọi điện về nhà.
Иногда́|i-nag-đá|Thỉnh thoảng|Sometimes|Иногда́ я гото́влю сам.|Thỉnh thoảng tôi tự nấu ăn.
Никогда́|ni-kag-đá|Không bao giờ|Never|Я никогда́ не опа́здываю.|Tôi không bao giờ đến muộn.
Уже́|u-zhê|Đã / rồi|Already|Мы уже́ зако́нчили.|Chúng tôi đã xong rồi.
Ещё|yi-shô|Vẫn / còn / nữa|Still / More|Ещё ра́но.|Vẫn còn sớm.
Подожди́те|pa-đazh-đí-ti|Xin đợi|Please wait|Подожди́те мину́тку, пожа́луйста.|Xin đợi một lát.
Во́время|vô-vri-mya|Đúng giờ|On time|Приходи́те во́время!|Hãy đến đúng giờ!
Начина́ться — нача́ться|na-chi-nát-txa — na-chát-txa|Bắt đầu (НСВ — СВ)|To begin|Заня́тия начина́ются в де́вять.|Buổi học bắt đầu lúc chín giờ.
Конча́ться — ко́нчиться|kan-chát-txa — kôn-chit-txa|Kết thúc (НСВ — СВ)|To end|Па́ра конча́ется в полови́не второ́го.|Tiết học kết thúc lúc một rưỡi.
Число́|chi-xlô|Ngày (trong tháng) / con số|Date / Number|Како́е сего́дня число́?|Hôm nay là ngày mấy?
Календа́рь|ka-lin-đár|Lịch|Calendar|Посмотри́ в календаре́.|Xem trong lịch đi.
Выходно́й|vư-khad-nôi|Ngày nghỉ|Day off|В выходно́й мы отдыха́ем.|Ngày nghỉ chúng tôi nghỉ ngơi.
Пра́здник|práz-nik|Ngày lễ|Holiday|Сего́дня пра́здник, вуз закры́т.|Hôm nay là ngày lễ, trường đóng cửa.
"""))

DECKS_RAW.append(("28. Gia đình & Con người (Семья и люди)", "A1", """
Семья́|xim-yá|Gia đình|Family|У меня́ больша́я семья́.|Tôi có một gia đình lớn.
Роди́тели|ra-đí-ti-li|Bố mẹ|Parents|Мои́ роди́тели живу́т во Вьетна́ме.|Bố mẹ tôi sống ở Việt Nam.
Мать / ма́ма|mat / má-ma|Mẹ|Mother / Mom|Ма́ма звони́т ка́ждое воскресе́нье.|Mẹ gọi điện vào mỗi Chủ nhật.
Оте́ц / па́па|a-tyéts / pá-pa|Bố|Father / Dad|Оте́ц рабо́тает инжене́ром.|Bố tôi làm kỹ sư.
Брат|brat|Anh / em trai|Brother|У меня́ ста́рший брат.|Tôi có một anh trai.
Сестра́|xi-xtrá|Chị / em gái|Sister|Моя́ мла́дшая сестра́ ещё шко́льница.|Em gái tôi vẫn còn là học sinh.
Сын|xưn|Con trai|Son|У них оди́н сын.|Họ có một con trai.
Дочь|đôch|Con gái|Daughter|Их дочь у́чится в шко́ле.|Con gái họ đang học ở trường.
Ба́бушка|bá-bush-ka|Bà|Grandmother|Ба́бушка гото́вит са́мый вку́сный суп.|Bà nấu món súp ngon nhất.
Де́душка|đyê-đush-ka|Ông|Grandfather|Де́душка живёт в дере́вне.|Ông sống ở quê.
Дя́дя|đyá-đya|Chú / bác / cậu|Uncle|Мой дя́дя — врач.|Chú tôi là bác sĩ.
Тётя|tyô-tya|Cô / dì / thím|Aunt|Тётя живёт в Москве́.|Cô tôi sống ở Moskva.
Муж|mush|Chồng|Husband|Её муж рабо́тает на заво́де.|Chồng cô ấy làm việc ở nhà máy.
Жена́|zhi-ná|Vợ|Wife|Его́ жена́ — учи́тельница.|Vợ anh ấy là giáo viên.
Ребёнок|ri-byô-nok|Đứa trẻ|Child|У них ма́ленький ребёнок.|Họ có một đứa con nhỏ.
Де́ти|đyê-ti|Trẻ em / con cái|Children|Де́ти игра́ют во дворе́.|Bọn trẻ chơi ngoài sân.
Друг|đruk|Bạn (nam)|Friend (m.)|Мой лу́чший друг у́чится в Москве́.|Bạn thân nhất của tôi học ở Moskva.
Подру́га|pad-rú-ga|Bạn (nữ)|Friend (f.)|Моя́ подру́га хорошо́ поёт.|Bạn gái tôi hát rất hay.
Знако́мый|zna-kô-mưi|Người quen|Acquaintance|У меня́ в Петербу́рге мно́го знако́мых.|Ở Sankt-Peterburg tôi có nhiều người quen.
Челове́к|chi-la-vyék|Con người / người|Person|Он о́чень до́брый челове́к.|Anh ấy là người rất tốt bụng.
Лю́ди|lyú-đi|Mọi người|People|В метро́ мно́го лю́дей.|Trong tàu điện ngầm có nhiều người.
Мужчи́на|mu-schí-na|Người đàn ông|Man|Мужчи́на помо́г ба́бушке.|Người đàn ông đã giúp bà cụ.
Же́нщина|zhên-schi-na|Người phụ nữ|Woman|Же́нщина несёт су́мку.|Người phụ nữ đang xách túi.
Ма́льчик|mál-chik|Bé trai|Boy|Ма́льчик чита́ет кни́гу.|Cậu bé đang đọc sách.
Де́вочка|đyê-vach-ka|Bé gái|Girl|Де́вочка ри́сует.|Bé gái đang vẽ tranh.
Па́рень|pá-ryên|Chàng trai (thân mật)|Guy|Он хоро́ший па́рень.|Anh ấy là chàng trai tốt.
Де́вушка|đyê-vush-ka|Cô gái / bạn gái|Young woman|Де́вушка, ска́жите, пожа́луйста, где вокза́л?|Cô ơi, làm ơn cho hỏi nhà ga ở đâu?
Взро́слый|vzrôx-lưi|Người lớn|Adult|Биле́т для взро́слых — три́ста рубле́й.|Vé người lớn giá ba trăm rúp.
Пожило́й|pa-zhi-lôi|Cao tuổi|Elderly|Уступи́те ме́сто пожилы́м лю́дям.|Hãy nhường chỗ cho người cao tuổi.
Колле́га|ka-lyê-ga|Đồng nghiệp|Colleague|Мой колле́га — ру́сский.|Đồng nghiệp của tôi là người Nga.|A2
Одноку́рсник|ad-na-kúrx-nik|Bạn cùng khóa|Classmate (same year)|Мой одноку́рсник из Кита́я.|Bạn cùng khóa của tôi đến từ Trung Quốc.
Одногру́ппник|ad-nag-rúp-nik|Bạn cùng nhóm|Groupmate|Одногру́ппники помога́ют друг дру́гу.|Các bạn cùng nhóm giúp đỡ lẫn nhau.
Ста́роста|xtá-ra-xta|Lớp trưởng|Group leader|Ста́роста собира́ет спра́вки.|Lớp trưởng thu các giấy xác nhận.
Иностра́нец|i-na-xtrán-yêts|Người nước ngoài|Foreigner|Мы — иностра́нцы в Росси́и.|Chúng tôi là người nước ngoài ở Nga.
Ру́сский / ру́сская|rúx-ki / rúx-ka-ya|Người Nga|Russian (person)|Мой сосе́д — ру́сский.|Bạn cùng phòng của tôi là người Nga.
Вьетна́мец / вьетна́мка|vyêt-ná-myêts / vyêt-nám-ka|Người Việt Nam|Vietnamese (person)|Я вьетна́мец, а он ру́сский.|Tôi là người Việt, còn anh ấy là người Nga.
"""))

DECKS_RAW.append(("29. Cảm xúc & Tính cách (Эмоции и характер)", "A2", """
Сча́стье|schás-tyê|Hạnh phúc|Happiness|Я жела́ю тебе́ сча́стья.|Tôi chúc bạn hạnh phúc.
Счастли́вый|schi-xlí-vưi|Hạnh phúc|Happy|Я о́чень счастли́в, что я здесь.|Tôi rất hạnh phúc vì có mặt ở đây.|A1
Ра́дость|rá-đax|Niềm vui|Joy|Э́то больша́я ра́дость для всех.|Đây là niềm vui lớn của mọi người.
Весёлый|vi-xyô-lưi|Vui vẻ|Cheerful|На вечери́нке бы́ло о́чень ве́село.|Bữa tiệc rất vui.|A1
Гру́стный|grúxt-nưi|Buồn|Sad|Почему́ ты тако́й гру́стный?|Sao bạn buồn thế?|A1
Скуча́ть|xku-chát|Nhớ / buồn chán|To miss|Я скуча́ю по до́му.|Tôi nhớ nhà.
Серди́тый|xir-đí-tưi|Giận dữ|Angry|Почему́ ты на меня́ серди́т?|Sao bạn giận tôi?
Злой|zlôi|Dữ / độc ác|Mean / Evil|Э́тот пёс не злой.|Con chó này không dữ.
Уста́лый|u-xtá-lưi|Mệt mỏi|Tired|Я о́чень уста́л по́сле экза́мена.|Tôi rất mệt sau kỳ thi.|A1
Волнова́ться|val-na-vá-txa|Lo lắng / hồi hộp|To worry|Не волну́йся, всё бу́дет хорошо́.|Đừng lo, mọi chuyện sẽ ổn.
Боя́ться|ba-yá-txa|Sợ|To be afraid|Я бою́сь экза́менов.|Tôi sợ các kỳ thi.
Удивле́ние|u-đi-vlyê-ni-yê|Sự ngạc nhiên|Surprise|К моему́ удивле́нию, он пришёл.|Tôi ngạc nhiên là anh ấy đã đến.|B1
Мне нра́вится...|mnyê nrá-vi-txa|Tôi thích...|I like...|Мне нра́вится Санкт-Петербу́рг.|Tôi thích Sankt-Peterburg.|A1
До́брый|đô-brưi|Tốt bụng|Kind|Она́ о́чень до́брая де́вушка.|Cô ấy là một cô gái rất tốt bụng.|A1
У́мный|úm-nưi|Thông minh|Smart|Он у́мный и трудолюби́вый.|Anh ấy thông minh và chăm chỉ.|A1
Трудолюби́вый|tru-đa-lyu-bí-vưi|Chăm chỉ|Hardworking|Студе́нты там о́чень трудолюби́вые.|Sinh viên ở đó rất chăm chỉ.
Лени́вый|li-ní-vưi|Lười|Lazy|Не будь лени́вым, учи́ся!|Đừng lười, hãy học đi!
Ве́жливый|vyêzh-li-vưi|Lịch sự|Polite|Он всегда́ ве́жливый.|Anh ấy lúc nào cũng lịch sự.
Споко́йный|xpa-kôi-nưi|Điềm tĩnh|Calm|Мой друг — споко́йный челове́к.|Bạn tôi là người điềm tĩnh.
Серьёзный|xi-ryôz-nưi|Nghiêm túc|Serious|Э́то серьёзный вопро́с.|Đây là một vấn đề nghiêm túc.
Общи́тельный|ap-schí-tyêl-nưi|Hòa đồng|Sociable|Она́ о́чень общи́тельная.|Cô ấy rất hòa đồng.
Стесни́тельный|xti-xní-tyêl-nưi|Nhút nhát / hay ngại|Shy|Не будь стесни́тельным, говори́!|Đừng ngại, hãy nói đi!
Че́стный|chêx-nưi|Trung thực|Honest|Он че́стный и откры́тый челове́к.|Anh ấy là người trung thực và cởi mở.
Ще́дрый|schêd-rưi|Hào phóng|Generous|Ба́бушка о́чень ще́драя.|Bà rất hào phóng.
Ску́чный|xkúsh-nưi|Chán|Boring|Ле́кция была́ о́чень ску́чная.|Bài giảng rất chán.
Интере́сный|in-ti-ryéx-nưi|Thú vị|Interesting|Э́то о́чень интере́сная кни́га.|Đây là cuốn sách rất hay.|A1
Любопы́тный|lyu-ba-pứt-nưi|Tò mò|Curious|Он любопы́тный, мно́го спра́шивает.|Anh ấy tò mò, hay hỏi.
Смешно́й|xmish-nôi|Buồn cười|Funny|Како́й смешно́й анекдо́т!|Chuyện cười hay quá!
Стра́шно|xtrásh-nơ|Đáng sợ|Scary|Мне стра́шно одному́ но́чью.|Ban đêm ở một mình tôi thấy sợ.
Ску́чно|xkúsh-nơ|Buồn chán|Bored|Мне ску́чно без дру́га.|Tôi thấy buồn khi không có bạn.
Обижа́ться — оби́деться|a-bi-zhá-txa — a-bí-đi-txa|Giận dỗi / tự ái (НСВ — СВ)|To take offence|Не обижа́йся на меня́.|Đừng giận tôi nhé.|B1
Горди́ться|gar-đít-txa|Tự hào|To be proud|Роди́тели гордя́тся мной.|Bố mẹ tự hào về tôi.|B1
Ра́доваться — обра́доваться|rá-da-va-txa — ab-rá-da-va-txa|Vui mừng (НСВ — СВ)|To rejoice|Все ра́дуются весне́.|Mọi người đều vui mừng đón xuân.|B1
Рад / ра́да|rat / rá-đa|Rất vui|Glad|Я рад тебя́ ви́деть!|Tôi rất vui được gặp bạn!
Жаль|zhal|Tiếc|Pity|Жаль, что ты не придёшь.|Tiếc là bạn không đến.
Наде́яться|na-đyê-ya-txa|Hy vọng|To hope|Я наде́юсь, что всё бу́дет хорошо́.|Tôi hy vọng mọi chuyện sẽ tốt đẹp.|B1
"""))

DECKS_RAW.append(("30. Cơ thể người (Тело человека)", "A1", """
Те́ло|tyê-la|Cơ thể|Body|Те́ло ну́жно закаля́ть.|Cơ thể cần được rèn luyện.|A2
Голова́|ga-la-vá|Đầu|Head|У меня́ кру́жится голова́.|Tôi bị chóng mặt.
Лицо́|li-tsô|Khuôn mặt|Face|У неё до́брое лицо́.|Cô ấy có khuôn mặt hiền hậu.
Глаз / глаза́|glas / gla-zá|Mắt|Eye / Eyes|У него́ голубы́е глаза́.|Anh ấy có đôi mắt xanh.
Нос|nôs|Mũi|Nose|У меня́ заби́т нос.|Tôi bị nghẹt mũi.
Рот|rôt|Miệng|Mouth|Откро́йте рот, пожа́луйста.|Xin hãy há miệng ra.
Зуб|zup|Răng|Tooth|У меня́ боли́т зуб.|Tôi bị đau răng.
Язы́к|i-zứk|Lưỡi / ngôn ngữ|Tongue / Language|Пока́жите язы́к.|Xin hãy thè lưỡi ra.
У́хо / у́ши|ú-kha / ú-shi|Tai|Ear / Ears|У меня́ боли́т у́хо.|Tôi bị đau tai.
Во́лосы|vô-la-xư|Tóc|Hair|У неё дли́нные чёрные во́лосы.|Cô ấy có mái tóc đen dài.
Ше́я|shê-ya|Cổ|Neck|У меня́ боли́т ше́я.|Tôi bị đau cổ.
Плечо́|pli-chô|Vai|Shoulder|Он положи́л ру́ку мне на плечо́.|Anh ấy đặt tay lên vai tôi.
Рука́|ru-ká|Tay|Hand / Arm|Пода́й мне ру́ку.|Đưa tay cho tôi.
Па́лец|pá-lyêts|Ngón tay|Finger|Я поре́зал па́лец.|Tôi bị đứt ngón tay.
Ладо́нь|la-đôn|Lòng bàn tay|Palm|У него́ мозо́листые ладо́ни.|Anh ấy có đôi bàn tay chai sần.|A2
Спина́|xpi-ná|Lưng|Back|Не суту́льтесь, держи́те спи́ну пря́мо.|Đừng gù lưng, hãy giữ lưng thẳng.
Живо́т|zhi-vôt|Bụng|Stomach / Belly|У ребёнка боли́т живо́т.|Đứa trẻ bị đau bụng.
Грудь|grut|Ngực|Chest|Больно́й жа́луется на боль в груди́.|Bệnh nhân kêu đau ở ngực.|A2
Нога́|na-gá|Chân|Leg / Foot|Я сло́мал но́гу.|Tôi bị gãy chân.
Коле́но|ka-lyê-na|Đầu gối|Knee|Он уши́б коле́но на трениро́вке.|Anh ấy bị đau đầu gối khi tập luyện.
Стопа́|xta-pá|Bàn chân|Foot (sole)|На стопе́ появи́лась мозо́ль.|Một vết chai xuất hiện ở bàn chân.|A2
Се́рдце|xyếr-tsê|Tim|Heart|Се́рдце бьётся бы́стро.|Tim đập nhanh.
Лёгкие|lyókh-ki-yê|Phổi|Lungs|Куре́ние вреди́т лёгким.|Hút thuốc có hại cho phổi.|A2
Же́лудок|zhê-lu-dak|Dạ dày|Stomach (organ)|У меня́ боли́т же́лудок.|Tôi bị đau dạ dày.|A2
Кровь|krôf|Máu|Blood|Ну́жен ана́лиз кро́ви.|Cần xét nghiệm máu.
Кость|kôxt|Xương|Bone|Кость сраста́ется шесть неде́ль.|Xương liền lại trong sáu tuần.|A2
Ко́жа|kô-zha|Da|Skin|У него́ чувстви́тельная ко́жа.|Da anh ấy nhạy cảm.
Мозг|môxk|Não|Brain|Мозг рабо́тает ле́гче по́сле сна.|Não hoạt động nhẹ nhàng hơn sau giấc ngủ.|A2
Мы́шца|mứsh-tsa|Cơ bắp|Muscle|Трениро́вка укрепля́ет мы́шцы.|Tập luyện làm cơ bắp khỏe hơn.|A2
Лоб|lôp|Trán|Forehead|У ребёнка горя́чий лоб.|Trán đứa trẻ nóng.
Щека́|schi-ká|Má|Cheek|У неё румя́ные щёки.|Cô ấy có đôi má hồng.|A2
Губа́|gu-bá|Môi|Lip|У меня́ потре́скались гу́бы.|Môi tôi bị nứt nẻ.|A2
Бровь|brôf|Lông mày|Eyebrow|У него́ густы́е бро́ви.|Anh ấy có lông mày rậm.|A2
Борода́|ba-ra-đá|Râu|Beard|Он но́сит бо́роду.|Anh ấy để râu.|A2
Но́готь|nô-gat|Móng|Nail|Подстриги́ но́гти.|Hãy cắt móng đi.|A2
Пя́тка|pyát-ka|Gót chân|Heel|У меня́ боли́т пя́тка.|Tôi bị đau gót chân.|A2
"""))

DECKS_RAW.append(("31. Câu hỏi & Từ nối (Вопросы и связки)", "A1", """
Кто|kto|Ai|Who|Кто э́то?|Đây là ai?
Что|shto|Cái gì|What|Что ты де́лаешь?|Bạn đang làm gì?
Где|gđyê|Ở đâu|Where|Где нахо́дится библиоте́ка?|Thư viện ở đâu?
Куда́|ku-đá|Đi đâu|Where to|Куда́ ты идёшь?|Bạn đi đâu đấy?
Отку́да|at-kú-đa|Từ đâu|Where from|Отку́да ты прие́хал?|Bạn từ đâu đến?
Когда́|kag-đá|Khi nào|When|Когда́ начина́ется экза́мен?|Khi nào bắt đầu kỳ thi?
Почему́|pa-chi-mú|Tại sao|Why|Почему́ ты опозда́л?|Tại sao bạn đến muộn?
Заче́м|za-chêm|Để làm gì|What for|Заче́м тебе́ э́то?|Bạn cần cái đó để làm gì?
Как|kak|Như thế nào|How|Как пройти́ в библиоте́ку?|Đi vào thư viện như thế nào?
Како́й|ka-kôi|Cái nào / loại nào|Which / What kind|Како́й твой люби́мый предме́т?|Môn học yêu thích của bạn là gì?
Кото́рый|ka-tô-rưi|Cái nào (thứ tự) / mà|Which / that|Кото́рый час?|Mấy giờ rồi?
Чей / чья|chyêi / chya|Của ai|Whose|Чей э́то телефо́н?|Đây là điện thoại của ai?
И / А / Но|i / a / nô|Và / Còn / Nhưng|And / And (contrast) / But|Я хочу́ пойти́, но у меня́ нет вре́мени.|Tôi muốn đi nhưng không có thời gian.
И́ли|í-li|Hoặc / hay|Or|Чай и́ли ко́фе?|Trà hay cà phê?
Потому́ что|pa-ta-mú shta|Bởi vì|Because|Я опа́здываю, потому́ что была́ про́бка.|Tôi đến muộn vì kẹt xe.
Поэ́тому|pa-ê-ta-mu|Vì vậy|Therefore|Бы́ло хо́лодно, поэ́тому я оста́лся до́ма.|Trời lạnh nên tôi ở nhà.|A2
Хотя́|kha-tyá|Mặc dù|Although|Хотя́ уста́л, он пошёл на трениро́вку.|Dù mệt, anh ấy vẫn đi tập.|A2
Е́сли|yê-xli|Nếu|If|Е́сли хо́чешь, пойдём вме́сте.|Nếu bạn muốn, mình đi cùng nhau.
Что́бы|shtô-bư|Để (chỉ mục đích)|In order to|Я учу́ ру́сский, что́бы жить в Росси́и.|Tôi học tiếng Nga để sống ở Nga.|A2
То́же|tô-zhê|Cũng|Also / Too|Я то́же студе́нт.|Tôi cũng là sinh viên.
Та́кже|ták-zhê|Cũng như / ngoài ra|Also|Нам нужны́ кни́ги, а та́кже тетра́ди.|Chúng tôi cần sách và cả vở nữa.|A2
Снача́ла|xna-chá-la|Trước tiên|First|Снача́ла сде́лай дома́шнее зада́ние.|Trước hết hãy làm bài tập về nhà.
Пото́м|pa-tôm|Sau đó|Then|Пото́м мы пошли́ в кафе́.|Sau đó chúng tôi đi đến quán cà phê.
Наконе́ц|na-ka-nyéts|Cuối cùng|Finally|Наконе́ц я сдал экза́мен!|Cuối cùng tôi đã thi đỗ!
Тогда́|tag-đá|Khi đó / vậy thì|Then / In that case|Тогда́ я позвоню́ тебе́.|Vậy thì tôi sẽ gọi cho bạn.
Напри́мер|na-pri-myêr|Ví dụ|For example|Я люблю́ спорт, напри́мер футбо́л.|Tôi thích thể thao, ví dụ như bóng đá.
То е́сть|ta yê-xt|Tức là|That is|То е́сть вы не согла́сны?|Tức là bạn không đồng ý?|A2
Одна́ко|ad-ná-ka|Tuy nhiên|However|Он молодо́й, одна́ко о́чень опы́тный.|Anh ấy trẻ nhưng rất có kinh nghiệm.|B1
Кро́ме|krô-mi|Ngoài ra / trừ|Except / Besides|Все пришли́, кро́ме Ни́ны.|Tất cả đã đến, trừ Nina.|A2
Вме́сте|vmyêx-ti|Cùng nhau|Together|Дава́йте занима́ться вме́сте.|Chúng ta cùng học nhé.
Ка́ждый|kázh-đưi|Mỗi / mọi|Each / Every|Ка́ждый день я учу́ пять слов.|Mỗi ngày tôi học năm từ.
Друго́й|đru-gôi|Khác|Other|Покажи́те друго́й разме́р.|Xin cho xem cỡ khác.
Са́мый|xá-mưi|Nhất|The most|Э́то са́мый удо́бный путь.|Đây là con đường tiện nhất.
О́чень|ô-chin|Rất|Very|Я о́чень рад тебя́ ви́деть.|Tôi rất vui được gặp bạn.
Почти́|pach-tí|Gần như|Almost|Я почти́ зако́нчил рабо́ту.|Tôi gần xong việc rồi.
Совсе́м|xaf-xyêm|Hoàn toàn|Completely|Я совсе́м не понима́ю э́то.|Tôi hoàn toàn không hiểu điều này.
Да́же|đá-zhê|Thậm chí|Even|Да́же в воскресе́нье он у́чится.|Ngay cả Chủ nhật anh ấy cũng học.
То́лько|tôl-ka|Chỉ|Only|У меня́ то́лько пять мину́т.|Tôi chỉ có năm phút.
"""))

DECKS_RAW.append(("32. Cụm từ hay dùng hằng ngày (Разговорные выражения)", "A2", """
Что случи́лось?|shto xlu-chí-lax|Chuyện gì xảy ra vậy?|What happened?|Что случи́лось? Ты бле́дный.|Có chuyện gì vậy? Mặt bạn tái nhợt.
Ничего́ стра́шного|ni-chi-vô xtrásh-na-va|Không sao đâu|No big deal|Ничего́ стра́шного, бы́вает.|Không sao đâu, ai cũng có lúc thế.
Не беспоко́йтесь|ni bi-xpa-kôi-ti-xi|Xin đừng lo|Don't worry|Не беспоко́йтесь, я всё сде́лаю.|Đừng lo, tôi sẽ làm hết.
Всё в поря́дке|fxyô f pa-ryát-kyê|Mọi thứ ổn cả|Everything is fine|У нас всё в поря́дке.|Mọi thứ của chúng tôi đều ổn.
Мне всё равно́|mnyê fxyô rav-nô|Tôi thế nào cũng được|I don't mind|Мне всё равно́, куда́ идти́.|Tôi đi đâu cũng được.
Я не зна́ю|ya ni zná-yu|Tôi không biết|I don't know|Извини́те, я не зна́ю.|Xin lỗi, tôi không biết.|A1
Я согла́сен / согла́сна|ya xag-lá-xyên / xag-lá-xna|Tôi đồng ý|I agree|Я согла́сен с тобо́й.|Tôi đồng ý với bạn.
Я про́тив|ya prô-tif|Tôi phản đối|I disagree|Я про́тив э́того пла́на.|Tôi phản đối kế hoạch này.
Как жаль!|kak zhal|Tiếc quá!|What a pity!|Как жаль, что ты уезжа́ешь!|Tiếc quá, bạn lại phải đi rồi!
Молоде́ц!|ma-la-đyêts|Giỏi lắm!|Well done!|Молоде́ц, ты сдал экза́мен!|Giỏi lắm, bạn thi đỗ rồi!
Уда́чи!|u-đá-chi|Chúc may mắn!|Good luck!|Уда́чи на экза́мене!|Chúc may mắn trong kỳ thi!|A1
Бу́дьте здоро́вы!|bút-ti zđa-rô-vư|Chúc sức khỏe! (khi ai đó hắt hơi)|Bless you!|Апчхи́! — Бу́дьте здоро́вы!|Hắt xì! — Chúc bạn khỏe!
Проходи́те|pra-kha-đí-ti|Mời vào|Come in|Проходи́те, пожа́луйста, в ко́мнату.|Mời bạn vào phòng.
Сади́тесь|xa-đí-ti-xi|Mời ngồi|Sit down|Сади́тесь, пожа́луйста.|Xin mời ngồi.
Угоща́йтесь|u-ga-schái-ti-xi|Mời dùng (đồ ăn / uống)|Help yourself|Угоща́йтесь, пожа́луйста, ча́ем.|Mời bạn dùng trà.
Одну́ секу́нду|ad-nú xi-kún-du|Chờ một giây|Just a second|Одну́ секу́нду, я сейча́с верну́сь.|Chờ một giây, tôi quay lại ngay.
Мо́жно?|mô-zhnơ|Có thể không?|May I?|Мо́жно сесть здесь?|Tôi ngồi đây được không?|A1
Нельзя́|nil-zyá|Không được|Not allowed|Здесь кури́ть нельзя́.|Ở đây không được hút thuốc.|A1
На́до / ну́жно|ná-đa / núzh-na|Phải / cần|Must / Need|Мне на́до идти́ на ле́кцию.|Tôi phải đi dự bài giảng.|A1
Мне хо́чется|mnyê khô-chi-txa|Tôi thấy muốn (tự nhiên)|I feel like|Мне хо́чется спать.|Tôi buồn ngủ.
Я бы хоте́л|ya bư kha-tyêl|Tôi muốn (lịch sự)|I would like|Я бы хоте́л заказа́ть суп.|Tôi muốn gọi một món súp.
Дава́й(те)|đa-váy(-ti)|Nào, chúng ta hãy...|Let's|Дава́й пойдём в кафе́!|Mình đi quán cà phê nhé!
Мне пора́|mnyê pa-rá|Tôi phải đi rồi|I have to go|Извини́те, мне пора́ идти́.|Xin lỗi, tôi phải đi rồi.
Ну и что?|nu i shto|Thì sao?|So what?|Ну и что? Я не бою́сь.|Thì sao? Tôi không sợ.|B1
Вот и всё|vôt i fxyô|Thế là xong|That's all|Вот и всё, экза́мен сдан.|Thế là xong, thi xong rồi.
Всего́ до́брого!|fxi-vô đô-bra-va|Chúc mọi điều tốt lành! (chào tạm biệt)|All the best!|Всего́ до́брого, до встре́чи!|Chúc mọi điều tốt đẹp, hẹn gặp lại!
Счастли́вого пути́!|schi-xlí-va-va pu-tí|Thượng lộ bình an!|Have a safe trip!|Счастли́вого пути́ домо́й!|Chúc bạn thượng lộ bình an về nhà!
Прости́те за беспоко́йство|pra-xtí-ti za bi-xpa-kôi-xtva|Xin lỗi đã làm phiền|Sorry to bother you|Прости́те за беспоко́йство, где ка́сса?|Xin lỗi đã làm phiền, quầy thu ngân ở đâu?
Спаси́бо за вни́мание|xpa-xí-ba za vni-má-ni-yê|Cảm ơn đã lắng nghe|Thank you for your attention|Спаси́бо за вни́мание!|Cảm ơn mọi người đã lắng nghe!
Слы́шно?|xlưsh-nơ|Nghe được không?|Can you hear?|Вам слы́шно? Я говорю́ гро́мче.|Bạn nghe được không? Tôi sẽ nói to hơn.
Давно́ не ви́делись|đav-nô ni ví-đi-lix|Lâu rồi không gặp|Long time no see|Приве́т! Давно́ не ви́делись!|Chào! Lâu rồi không gặp!
Мир те́сен|mir tyê-xyên|Thế giới nhỏ thật|It's a small world|Ты то́же здесь? Мир те́сен!|Bạn cũng ở đây sao? Thế giới nhỏ thật!|B1
Ну, пока́!|nu pa-ká|Thôi, tạm biệt nhé!|Well, bye!|Ну, пока́, до понеде́льника!|Thôi, tạm biệt, hẹn thứ Hai!
Что но́вого?|shtô nô-va-va|Có gì mới không?|What's new?|Что но́вого в университе́те?|Ở trường có gì mới không?
Как прошёл день?|kak pra-shôt đyên|Hôm nay thế nào?|How was your day?|Как прошёл твой день? — Отли́чно!|Hôm nay của bạn thế nào? — Tuyệt!
"""))
