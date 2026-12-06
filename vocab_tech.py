"""Nhóm "Chuyên ngành mở rộng": bộ 39–45. Định dạng xem trong vocab_decks.py.

Thuật ngữ kỹ thuật tàu thủy — nên được người học chuyên ngành đóng tàu ở Nga rà soát lại trước khi dạy cho người khác.
"""
from typing import List, Tuple

DECKS_RAW: List[Tuple[str, str, str]] = []

DECKS_RAW.append(("39. Hàn & Gia công kim loại (Сварка и обработка металла)", "B1", """
Сва́рщик|xvár-schik|Thợ hàn|Welder|Сва́рщик рабо́тает в ма́ске.|Thợ hàn làm việc với mặt nạ.|A2
Свари́ть|xva-rít|Hàn (động từ)|To weld|Ну́жно свари́ть две пласти́ны.|Cần hàn hai tấm thép lại với nhau.
Электросва́рка|ê-lyêk-tra-xvár-ka|Hàn điện|Arc welding|Электросва́рка применя́ется в судостро́ении.|Hàn điện được dùng trong đóng tàu.
Электро́д|ê-lyêk-trôt|Que hàn|Electrode|Замени́ электро́д.|Hãy thay que hàn.
Полуавтомати́ческая сва́рка|pa-lu-af-ta-ma-tí-chi-xka-ya xvár-ka|Hàn bán tự động|Semi-automatic welding|Полуавтомати́ческая сва́рка бы́стрее ручно́й.|Hàn bán tự động nhanh hơn hàn tay.
Аргонодугова́я сва́рка|ar-ga-na-đu-ga-vá-ya xvár-ka|Hàn hồ quang argon (TIG)|TIG welding|Алюми́ний свари́вают аргонодугово́й сва́ркой.|Nhôm được hàn bằng hồ quang argon.
Газова́я ре́зка|ga-zô-va-ya ryêz-ka|Cắt bằng khí|Gas cutting|Газова́я ре́зка применя́ется для то́лстой ста́ли.|Cắt khí được dùng cho thép dày.
Пла́зменная ре́зка|plaz-myên-na-ya ryêz-ka|Cắt plasma|Plasma cutting|Пла́зменная ре́зка даёт то́чный рез.|Cắt plasma cho đường cắt chính xác.
Шлифова́ть|shli-fa-vát|Mài|To grind|Шов на́до зашлифова́ть.|Mối hàn cần được mài phẳng.
Болга́рка|bal-gár-ka|Máy mài góc|Angle grinder|Отре́жь болга́ркой.|Hãy cắt bằng máy mài góc.
Загото́вка|za-ga-tôf-ka|Phôi|Workpiece|Загото́вка из ста́ли.|Phôi làm từ thép.
То́карный стано́к|tô-kar-nưi xta-nôk|Máy tiện|Lathe|На то́карном станке́ обраба́тывают валы́.|Trên máy tiện người ta gia công các trục.
Фре́зерный стано́к|phryê-zir-nưi xta-nôk|Máy phay|Milling machine|На фре́зерном станке́ де́лают паз.|Trên máy phay người ta tạo rãnh.
Сверли́ть|xvir-lít|Khoan|To drill|Сверли́те отве́рстие диа́метром де́сять миллиме́тров.|Hãy khoan lỗ đường kính mười mi-li-mét.
Сверло́|xvir-lô|Mũi khoan|Drill bit|Сверло́ затупи́лось.|Mũi khoan đã bị cùn.
Отве́рстие|at-vyêr-xti-yê|Lỗ|Hole|В пласти́не четы́ре отве́рстия.|Trong tấm thép có bốn lỗ.
Резьба́|ri-zbá|Ren|Thread|Наре́жь резьбу́ на ва́лу.|Hãy tiện ren trên trục.
Болт|bôlt|Bu-lông|Bolt|Затяни́ болт ключо́м.|Hãy siết bu-lông bằng cờ-lê.
Га́йка|gái-ka|Đai ốc|Nut|Га́йка закру́чена слабо́.|Đai ốc vặn còn lỏng.
Ша́йба|shái-ba|Vòng đệm|Washer|Подло́жите ша́йбу под гайку́.|Hãy lót vòng đệm dưới đai ốc.
Закле́пка|za-klyêp-ka|Đinh tán|Rivet|Листы́ соедини́ли закле́пками.|Các tấm được nối bằng đinh tán.
Га́ечный ключ|gá-i-chnưi klyuch|Cờ-lê|Wrench|Мне ну́жен га́ечный ключ на два́дцать два.|Tôi cần cờ-lê cỡ hai mươi hai.
Молото́к|ma-la-tôk|Cái búa|Hammer|Забе́й гвоздь молотко́м.|Hãy đóng đinh bằng búa.
Напи́льник|na-píl-nik|Cái giũa|File (tool)|Зачи́сти кро́мку напи́льником.|Hãy làm sạch mép bằng giũa.
Тиски́|ti-xkí|Ê-tô|Vise|Зажми́ дета́ль в тиска́х.|Hãy kẹp chi tiết vào ê-tô.
Дета́ль|di-tál|Chi tiết (máy)|Part|Дета́ль на́до зачи́стить.|Chi tiết này cần được làm sạch.
До́пуск|đô-puxk|Dung sai|Tolerance|До́пуск на разме́р — одна́ деся́тая миллиме́тра.|Dung sai kích thước là một phần mười mi-li-mét.
Зачи́стка|za-chíx-tka|Làm sạch mép / mài nhẵn|Cleaning / Deburring|Зачи́стка шва — обяза́тельна.|Việc làm sạch mối hàn là bắt buộc.
Дефе́кт|di-phyêkt|Khuyết tật|Defect|В шве нашли́ дефе́кт.|Người ta tìm thấy khuyết tật trong mối hàn.
Контро́ль ка́чества|kan-trôl ká-chix-tva|Kiểm soát chất lượng|Quality control|Контро́ль ка́чества проводи́тся на ка́ждом эта́пе.|Kiểm soát chất lượng được tiến hành ở mỗi công đoạn.
Ультразвуково́й контро́ль|ul-tra-zvu-ka-vôi kan-trôl|Kiểm tra siêu âm|Ultrasonic testing|Ультразвуково́й контро́ль выявля́ет скры́тые дефе́кты.|Kiểm tra siêu âm phát hiện các khuyết tật ẩn.
Зазо́р|za-zôr|Khe hở|Gap|Зазо́р ме́жду листа́ми — два миллиме́тра.|Khe hở giữa các tấm là hai mi-li-mét.
Прихва́тка|pri-khvát-ka|Mối hàn đính|Tack weld|Снача́ла сде́лайте прихва́тки.|Trước hết hãy hàn đính.
"""))

DECKS_RAW.append(("40. Vật liệu & Kết cấu thân tàu (Материалы и конструкции)", "B1", """
Прока́т|pra-kát|Thép cán|Rolled steel|Прока́т закупа́ют на металлоба́зе.|Thép cán được mua ở kho kim loại.|A2
Чугу́н|chu-gún|Gang|Cast iron|Чугу́н хру́пкий.|Gang thì giòn.
Алюми́ний|a-lyu-mí-ni-i|Nhôm|Aluminium|Алюми́ний — лёгкий мета́лл.|Nhôm là kim loại nhẹ.
Медь|myêt|Đồng đỏ|Copper|Медь хорошо́ проводи́т ток.|Đồng dẫn điện tốt.
Лату́нь|la-tún|Đồng thau|Brass|Фи́тинги де́лают из лату́ни.|Phụ kiện ống được làm từ đồng thau.
Бро́нза|brôn-za|Đồng thanh|Bronze|Гребно́й винт — из бро́нзы.|Chân vịt làm bằng đồng thanh.
Сви́нец|xví-nyêts|Chì|Lead|Сви́нец ядови́т.|Chì là chất độc.
Ма́гний|má-gni-i|Magiê|Magnesium|Ма́гний — о́чень лёгкий мета́лл.|Magiê là kim loại rất nhẹ.
Нержаве́ющая сталь|nir-zha-vyê-yu-scha-ya xtal|Thép không gỉ|Stainless steel|Нержаве́ющая сталь не ржа́веет.|Thép không gỉ thì không bị gỉ.
Ока́лина|a-ká-li-na|Vảy cán (vảy oxit)|Mill scale|Ока́лину снима́ют пескостру́йкой.|Người ta loại bỏ vảy oxit bằng phun cát.
Пескостру́йка|pi-xka-xtrúi-ka|Phun cát|Sandblasting|Пескостру́йка очища́ет пове́рхность от ржа́вчины.|Phun cát làm sạch bề mặt khỏi rỉ sét.
Кра́ска|kráx-ka|Sơn|Paint|Нужна́ морска́я кра́ска.|Cần loại sơn dùng cho biển.
Грунто́вка|gran-tôf-ka|Lớp sơn lót|Primer|Снача́ла нано́сят грунто́вку.|Trước hết quét lớp sơn lót.
Покры́тие|pa-krứ-ti-yê|Lớp phủ|Coating|Защи́тное покры́тие продлева́ет срок слу́жбы.|Lớp phủ bảo vệ kéo dài tuổi thọ.
Цинк|tsink|Kẽm|Zinc|Цинк защища́ет сталь от корро́зии.|Kẽm bảo vệ thép khỏi bị ăn mòn.
Проте́ктор|pra-tyêk-tar|Anot hy sinh|Sacrificial anode|Проте́кторы стоя́т на ко́рпусе су́дна.|Các anot hy sinh được gắn trên thân tàu.
Лист|list|Tấm thép|Plate / Sheet|Толщина́ листа́ — де́сять миллиме́тров.|Độ dày của tấm là mười mi-li-mét.
Толщина́|tal-schi-ná|Độ dày|Thickness|Толщина́ обши́вки ра́вна двена́дцати миллиме́трам.|Độ dày tôn vỏ bằng mười hai mi-li-mét.
Ли́стовая сталь|lí-xta-va-ya xtal|Thép tấm|Sheet steel|Ли́стовая сталь идёт на обши́вку.|Thép tấm được dùng làm tôn vỏ.
Набо́р|na-bôr|Hệ khung kết cấu|Framing|Набо́р ко́рпуса состои́т из шпанго́утов и бимсо́в.|Hệ khung thân tàu gồm các sườn và xà ngang.
Ребро́ жёсткости|ri-brô zhôx-kax-ti|Gân tăng cứng|Stiffener|Ребро́ жёсткости приваре́но к листу́.|Gân tăng cứng được hàn vào tấm thép.
Бимс|bimx|Xà ngang boong|Deck beam|Бимс подде́рживает па́лубу.|Xà ngang đỡ boong tàu.
Стри́нгер|xtrin-gyêr|Dầm dọc|Stringer|Стри́нгеры иду́т вдоль су́дна.|Các dầm dọc chạy dọc theo tàu.
Кильсо́н|kil-xôn|Sống phụ ở đáy|Keelson|Кильсо́н уси́ливает дно.|Sống phụ gia cường cho đáy tàu.
Скула́|xku-lá|Hông tàu (đoạn cong)|Bilge|Скула́ соединя́ет дни́ще и борт.|Hông tàu nối đáy với mạn tàu.
Фундаме́нт|phun-đa-myênt|Bệ đỡ máy|Foundation|Дви́гатель стои́т на фундаме́нте.|Động cơ đặt trên bệ đỡ.
Отсе́к|at-xyêk|Khoang|Compartment|В отсе́ке ма́шинного отделе́ния жа́рко.|Trong khoang buồng máy rất nóng.
Люк|lyuk|Nắp hầm|Hatch|Люк на па́лубе закры́т.|Nắp hầm trên boong đã đóng.
Дни́ще|đní-schê|Đáy tàu|Bottom|Дни́ще покры́то антикорро́зионной кра́ской.|Đáy tàu được phủ sơn chống ăn mòn.
Борт|bôrt|Mạn tàu|Ship's side|Спаса́тельная шлю́пка виси́т на борту́.|Xuồng cứu sinh treo ở mạn tàu.
Фальшбо́рт|phal-shbôrt|Lan can mạn|Bulwark|Фальшбо́рт защища́ет па́лубу от волн.|Lan can mạn bảo vệ boong khỏi sóng.
Усиле́ние|u-xi-lyê-ni-yê|Sự gia cường|Reinforcement|Ну́жно усиле́ние дни́ща.|Cần gia cường đáy tàu.
Жёсткость|zhôxt-kaxt|Độ cứng vững|Rigidity|Жёсткость констру́кции вы́ше нормы́.|Độ cứng vững của kết cấu cao hơn tiêu chuẩn.
"""))

DECKS_RAW.append(("41. Bản vẽ kỹ thuật & CAD (Чертежи и CAD)", "B1", """
Ра́мка|rám-ka|Khung bản vẽ|Border frame|Нарису́йте ра́мку по образцу́.|Hãy vẽ khung bản vẽ theo mẫu.
Масшта́б|mash-táp|Tỷ lệ|Scale|Како́й масшта́б у э́того чертежа́?|Bản vẽ này có tỷ lệ bao nhiêu?
Эски́з|ês-kíx|Bản phác thảo|Sketch|Снача́ла сде́лай эски́з от руки́.|Trước hết hãy phác thảo bằng tay.
Вид|vit|Hình chiếu|View|На чертеже́ три ви́да: спе́реди, сбо́ку и све́рху.|Trên bản vẽ có ba hình chiếu: trước, bên và trên.
Разре́з|raz-ryêx|Hình cắt|Section view|Разре́з пока́зывает вну́треннее строе́ние.|Hình cắt cho thấy cấu tạo bên trong.
Прое́кция|pra-yêk-tsi-ya|Phép chiếu|Projection|Прое́кция дета́ли на пло́скость — окру́жность.|Hình chiếu của chi tiết lên mặt phẳng là đường tròn.
Осева́я ли́ния|a-xi-vá-ya lí-ni-ya|Đường tâm|Center line|Проведи́ осеву́ю ли́нию.|Hãy kẻ đường tâm.
Конту́р|kan-túr|Đường viền|Outline|Обведи́ конту́р дета́ли.|Hãy tô đường viền của chi tiết.
Штрихо́вка|shtri-khôf-ka|Nét gạch chéo (ký hiệu vật liệu)|Hatching|Штрихо́вка пока́зывает материа́л в разре́зе.|Nét gạch chéo thể hiện vật liệu trên hình cắt.
Специфика́ция|xpi-tsi-phi-ká-tsi-ya|Bảng kê vật liệu|Bill of materials|Все дета́ли ука́заны в специфика́ции.|Tất cả chi tiết đều được ghi trong bảng kê.
Обозначе́ние|a-ba-za-chyê-ni-yê|Ký hiệu|Designation|Обозначе́ние ма́рки ста́ли — на чертеже́.|Ký hiệu mác thép nằm trên bản vẽ.
Усло́вный знак|u-xlôv-nưi znak|Ký hiệu quy ước|Symbol|Усло́вные зна́ки даны́ в леге́нде.|Các ký hiệu quy ước được cho trong chú giải.
Теорети́ческий чертёж|ti-a-ri-tí-chi-xki chir-tyôsh|Tuyến hình (bản vẽ lý thuyết)|Lines plan|Теорети́ческий чертёж опи́сывает фо́рму ко́рпуса.|Tuyến hình mô tả hình dạng thân tàu.
Ба́зовая ли́ния|bá-za-va-ya lí-ni-ya|Đường chuẩn|Baseline|Ба́зовая ли́ния — нача́ло отсчёта.|Đường chuẩn là điểm bắt đầu tính.
Миде́ль-шпанго́ут|mi-đyêl-shpan-gô-ut|Sườn giữa tàu|Midship frame|Миде́ль-шпанго́ут — са́мое широ́кое сече́ние.|Sườn giữa là mặt cắt rộng nhất.
Трёхме́рная моде́ль|trêkh-myêr-na-ya ma-đyêl|Mô hình 3D|3D model|Мы стро́им трёхме́рную моде́ль ко́рпуса.|Chúng tôi dựng mô hình 3D của thân tàu.
Черти́ть|chir-tít|Vẽ kỹ thuật|To draw (technical)|На пе́рвом ку́рсе мы че́ртим вручну́ю.|Năm nhất chúng tôi vẽ kỹ thuật bằng tay.
Сло́й|xloi|Lớp (layer)|Layer|Переключи́ сло́й чертежа́.|Hãy chuyển lớp của bản vẽ.
Масштаби́ровать|mash-ta-bí-ra-vat|Chỉnh tỷ lệ|To scale|Ну́жно масштаби́ровать чертёж.|Cần chỉnh tỷ lệ bản vẽ.
Копи́ровать|ka-pí-ra-vat|Sao chép|To copy|Скопи́руйте эле́мент и вста́вьте ни́же.|Hãy sao chép phần tử rồi dán xuống phía dưới.
Отраже́ние|at-ra-zhyê-ni-yê|Phép đối xứng (lật gương)|Mirror|Сде́лайте отраже́ние отно́сительно оси́.|Hãy lấy đối xứng qua trục.
Ось|ôx|Trục|Axis|Ось симме́трии проходи́т че́рез центр.|Trục đối xứng đi qua tâm.
Симме́трия|xim-myêt-ri-ya|Tính đối xứng|Symmetry|Ко́рпус су́дна симметри́чен.|Thân tàu có tính đối xứng.
Координа́ты|ka-ar-đi-ná-tư|Tọa độ|Coordinates|Введи́те координа́ты то́чки.|Hãy nhập tọa độ của điểm.
То́чка|tôch-ka|Điểm|Point|Отме́тьте то́чку на чертеже́.|Hãy đánh dấu điểm trên bản vẽ.
Отре́зок|at-ryê-zak|Đoạn thẳng|Segment|Длина́ отре́зка — пять сантиме́тров.|Độ dài đoạn thẳng là năm xen-ti-mét.
Окру́жность|a-krúzh-nôxt|Đường tròn|Circle|Вы́чертите окру́жность ра́диусом три сантиме́тра.|Hãy vẽ đường tròn bán kính ba xen-ti-mét.
Паз|pas|Rãnh|Groove|Паз вы́фрезерован в плите́.|Rãnh được phay trên tấm.
Фа́ска|fás-ka|Vát mép|Chamfer|Сними́те фа́ску на кра́е.|Hãy vát mép ở rìa.
Скругле́ние|xkru-glyê-ni-yê|Bo tròn góc|Fillet|Ра́диус скругле́ния — де́сять миллиме́тров.|Bán kính bo tròn là mười mi-li-mét.
Экспорти́ровать|iks-par-tí-ra-vat|Xuất tệp|To export|Экспорти́руйте чертёж в PDF.|Hãy xuất bản vẽ ra tệp PDF.
Сохрани́ть|xa-khra-nít|Lưu|To save|Не забу́дьте сохрани́ть файл.|Đừng quên lưu tệp.
"""))

DECKS_RAW.append(("42. An toàn lao động (Охрана труда и безопасность)", "B1", """
Охра́на труда́|a-khrá-na tru-đá|An toàn lao động|Occupational safety|Охра́на труда́ — на пе́рвом ме́сте.|An toàn lao động là hàng đầu.
Те́хника безопа́сности|tyêkh-ni-ka bi-za-pá-xnôx-ti|Quy tắc an toàn|Safety rules|Изучи́те те́хнику безопа́сности.|Hãy nghiên cứu quy tắc an toàn.
Инструкта́ж|in-xtruk-tásh|Buổi hướng dẫn an toàn|Safety briefing|Пе́ред рабо́той — инструкта́ж.|Trước khi làm việc phải có buổi hướng dẫn an toàn.
Опа́сность|a-pás-nôxt|Mối nguy|Danger|Здесь опа́сность пожа́ра.|Ở đây có nguy cơ cháy.|A2
Опа́сно|a-pás-nơ|Nguy hiểm|Dangerous|Опа́сно! Высо́кое напряже́ние.|Nguy hiểm! Điện áp cao.|A2
Предупрежде́ние|pri-đu-pri-zhyê-ni-yê|Cảnh báo|Warning|Прочита́йте предупрежде́ние на табли́чке.|Hãy đọc cảnh báo trên biển.
Запрещено́|za-pri-shi-nô|Bị cấm|Forbidden|Здесь кури́ть запрещено́.|Ở đây cấm hút thuốc.|A2
Осторо́жно|a-xta-rôzh-nơ|Cẩn thận|Careful|Осторо́жно, ска́льзкий пол!|Cẩn thận, sàn trơn!|A2
Ка́ска|káx-ka|Mũ bảo hộ|Hard hat|Без ка́ски на объе́кт нельзя́.|Không có mũ bảo hộ thì không được vào công trường.
Защи́тные очки́|za-schít-nư-yê ach-kí|Kính bảo hộ|Safety glasses|При сва́рке нужны́ защи́тные очки́.|Khi hàn cần có kính bảo hộ.
Рабо́чие перча́тки|ra-bô-chi-yê pir-chát-ki|Găng tay bảo hộ|Work gloves|Наде́нь рабо́чие перча́тки.|Hãy đeo găng tay bảo hộ vào.
Респира́тор|ri-xpi-rá-tar|Khẩu trang chống bụi|Respirator|В пы́льном це́хе — респира́тор.|Trong xưởng nhiều bụi hãy đeo khẩu trang chống bụi.
Спецоде́жда|xpêts-a-đyêzh-đa|Quần áo bảo hộ|Work clothes|Спецоде́жда выдаётся беспла́тно.|Quần áo bảo hộ được phát miễn phí.
Бе́руши|byê-ru-shi|Nút tai chống ồn|Earplugs|В маши́нном отделе́нии нужны́ бе́руши.|Trong buồng máy cần có nút tai chống ồn.
Спаса́тельный жиле́т|xpa-xá-tyêl-nưi zhi-lyét|Áo phao cứu sinh|Life jacket|Наде́нь спаса́тельный жиле́т.|Hãy mặc áo phao cứu sinh vào.
Огнетуши́тель|ag-ni-tu-shí-tyêl|Bình chữa cháy|Fire extinguisher|Огнетуши́тель виси́т у вхо́да.|Bình chữa cháy treo ở cạnh cửa.
Пожа́р|pa-zhár|Hỏa hoạn|Fire|При пожа́ре сохраня́йте споко́йствие.|Khi có hỏa hoạn hãy giữ bình tĩnh.|A2
Эвакуа́ция|ê-va-ku-á-tsi-ya|Sơ tán|Evacuation|Эвакуа́ция прохо́дит по плану́.|Việc sơ tán diễn ra theo kế hoạch.
Запасно́й вы́ход|za-pax-nôi vứ-khat|Lối thoát hiểm|Emergency exit|Запасно́й вы́ход нахо́дится в конце́ коридо́ра.|Lối thoát hiểm ở cuối hành lang.
Авари́я|a-va-rí-ya|Tai nạn / sự cố|Accident|В це́хе произошла́ авари́я.|Trong xưởng đã xảy ra sự cố.
Несча́стный слу́чай|ni-schásn-nưi xlú-chai|Tai nạn lao động|Industrial accident|Несча́стный слу́чай на произво́дстве рассле́дуют.|Tai nạn lao động ở nhà máy đang được điều tra.
Тра́вма|trá-vma|Chấn thương|Injury|Он получи́л тра́вму руки́.|Anh ấy bị chấn thương ở tay.
Апте́чка|ap-tyêch-ka|Hộp sơ cứu|First-aid kit|Апте́чка нахо́дится на стене́.|Hộp sơ cứu đặt trên tường.
Пе́рвая по́мощь|pyêr-va-ya pô-mash|Sơ cứu|First aid|Окажи́те пе́рвую по́мощь пострада́вшему.|Hãy sơ cứu cho người bị nạn.
Ожо́г|a-zhôk|Vết bỏng|Burn|Охлади́те ожо́г холо́дной водо́й.|Hãy làm mát vết bỏng bằng nước lạnh.
Пораже́ние то́ком|pa-ra-zhyê-ni-yê tô-kam|Điện giật|Electric shock|Пораже́ние то́ком смерте́льно опа́сно.|Điện giật nguy hiểm đến tính mạng.
Заземле́ние|za-zim-lyê-ni-yê|Nối đất|Grounding|Заземле́ние обяза́тельно.|Nối đất là bắt buộc.
Изоля́ция|i-za-lyá-tsi-ya|Lớp cách điện|Insulation|Изоля́ция про́вода повреждена́.|Lớp cách điện của dây bị hỏng.
Высота́|vư-xa-tá|Độ cao|Height|Рабо́та на высоте́ тре́бует стра́ховки.|Làm việc trên cao cần có dây an toàn.
Леса́|li-xá|Giàn giáo|Scaffolding|Леса́ должны́ быть про́чными.|Giàn giáo phải chắc chắn.
Страхо́вочный по́яс|xtra-khô-vach-nưi pô-yas|Dây đai an toàn|Safety harness|Закрепи́те страхо́вочный по́яс.|Hãy cài dây đai an toàn.
Груз|grus|Hàng / vật nặng|Load|Не стой под гру́зом!|Đừng đứng dưới vật nặng đang được nâng!
Кран|kran|Cần cẩu|Crane|Кран подня́л груз на па́лубу.|Cần cẩu đã nâng hàng lên boong.
Вентиля́ция|vin-ti-lyá-tsi-ya|Thông gió|Ventilation|В закры́том помеще́нии нужна́ вентиля́ция.|Trong không gian kín cần có thông gió.
"""))

DECKS_RAW.append(("43. Thủy lực & Khí nén (Гидравлика и пневматика)", "B1", """
Гидропри́вод|gi-đra-pri-vôt|Truyền động thủy lực|Hydraulic drive|Гидропри́вод рабо́тает под давле́нием.|Truyền động thủy lực làm việc dưới áp suất.
Пневма́тика|pnyêv-má-ti-ka|Khí nén (hệ thống)|Pneumatics|Пневма́тика испо́льзует сжа́тый во́здух.|Hệ khí nén sử dụng không khí nén.
Жи́дкость|zhít-kôxt|Chất lỏng|Liquid|Жи́дкость не сжима́ется.|Chất lỏng không bị nén.
Гидравли́ческое ма́сло|gi-đra-vlí-chi-xka-ya má-sla|Dầu thủy lực|Hydraulic oil|Прове́рьте у́ровень гидравли́ческого ма́сла.|Hãy kiểm tra mức dầu thủy lực.
Рабо́чее давле́ние|ra-bô-chi-yê đav-lyê-ni-yê|Áp suất làm việc|Working pressure|Рабо́чее давле́ние — де́сять мегапаска́лей.|Áp suất làm việc là mười megapascal.
Мано́метр|ma-nô-myêtr|Đồng hồ đo áp suất|Pressure gauge|Мано́метр пока́зывает два́дцать бар.|Đồng hồ cho thấy hai mươi bar.
Насо́сная ста́нция|na-xô-xna-ya stán-tsi-ya|Trạm bơm|Pump station|Насо́сная ста́нция нахо́дится в маши́нном отделе́нии.|Trạm bơm nằm trong buồng máy.
Нагнета́ть|nag-ni-tát|Nén vào / bơm vào|To force in|Компре́ссор нагнета́ет во́здух в реси́вер.|Máy nén khí đưa không khí nén vào bình chứa.
Гидроцили́ндр|gi-đra-tsi-línđr|Xi-lanh thủy lực|Hydraulic cylinder|Гидроцили́ндр подни́мает груз.|Xi-lanh thủy lực nâng vật nặng.
По́ршень|pôr-shyên|Pít-tông|Piston|По́ршень дви́жется вниз.|Pít-tông chuyển động xuống dưới.
Шток|shtôk|Cần pít-tông|Piston rod|Шток вы́двигается из цили́ндра.|Cần pít-tông trượt ra khỏi xi-lanh.
Кла́пан|klá-pan|Van|Valve|Откро́йте кла́пан наполови́ну.|Hãy mở van một nửa.
Распредели́тель|ras-pri-đi-lí-tyêl|Van phân phối|Directional valve|Распредели́тель направля́ет пото́к жи́дкости.|Van phân phối điều hướng dòng chất lỏng.
Пото́к|pa-tôk|Dòng chảy|Flow|Пото́к равноме́рный.|Dòng chảy đều đặn.
Расхо́д|ras-khôt|Lưu lượng|Flow rate|Расхо́д ма́сла — пять литро́в в мину́ту.|Lưu lượng dầu là năm lít một phút.
Труба́|tru-bá|Ống|Pipe|Труба́ закры́та за́глушкой.|Ống được bịt bằng nút chặn.
Тру́бка|trúp-ka|Ống nhỏ|Small tube|Тру́бка соединя́ет мано́метр с ба́ком.|Ống nhỏ nối đồng hồ áp suất với thùng chứa.
Шланг|shlank|Ống mềm|Hose|Шланг лопну́л.|Ống mềm bị nổ.
Фи́тинг|phí-ting|Đầu nối ống|Fitting|Закрути́те фи́тинг ключо́м.|Hãy vặn đầu nối bằng cờ-lê.
Уплотне́ние|u-plat-nyê-ni-yê|Gioăng / phớt làm kín|Seal|Уплотне́ние изно́силось.|Phớt làm kín đã bị mòn.
Уте́чка|u-tyêch-ka|Sự rò rỉ|Leak|Обнару́жена уте́чка ма́сла.|Phát hiện rò rỉ dầu.
Фи́льтр|phíl-tr|Bộ lọc|Filter|Замени́те фи́льтр ка́ждые три ме́сяца.|Hãy thay bộ lọc mỗi ba tháng.
Бак|bak|Thùng chứa|Tank / Reservoir|Бак напо́лнен ма́слом.|Thùng chứa đầy dầu.
Аккумуля́тор давле́ния|a-ku-mu-lyá-tar đav-lyê-ni-ya|Bình tích áp|Accumulator|Аккумуля́тор давле́ния сгла́живает пульса́цию.|Bình tích áp làm trơn dao động áp suất.
Сжа́тый во́здух|xzhá-tưi vôz-dukh|Khí nén|Compressed air|Сжа́тый во́здух подаётся по трубопрово́ду.|Khí nén được cấp qua đường ống.
Реси́вер|ri-xí-vyêr|Bình chứa khí nén|Receiver|Реси́вер нака́пливает во́здух.|Bình chứa tích khí nén.
Регуля́тор|ri-gu-lyá-tar|Bộ điều chỉnh|Regulator|Регуля́тор подде́рживает давле́ние.|Bộ điều chỉnh giữ ổn định áp suất.
Предохрани́тельный кла́пан|pri-đa-khra-ní-tyêl-nưi klá-pan|Van an toàn|Relief valve|Предохрани́тельный кла́пан сбра́сывает избы́точное давле́ние.|Van an toàn xả bớt áp suất dư.
Герме́тичный|gir-myê-tích-nưi|Kín khí / kín nước|Airtight|Систе́ма должна́ быть герме́тичной.|Hệ thống phải kín.
При́вод|pri-vôt|Cơ cấu truyền động|Drive|При́вод рабо́тает от электродви́гателя.|Cơ cấu truyền động chạy bằng động cơ điện.
Рулево́й при́вод|ru-li-vôi pri-vôt|Hệ truyền động lái|Steering gear|Рулево́й при́вод — гидравли́ческий.|Hệ truyền động lái là loại thủy lực.
Лебёдка|li-byôt-ka|Tời|Winch|Лебёдка подни́мает я́корь.|Tời kéo neo lên.
Бра́шпиль|brásh-pil|Tời neo|Windlass|Бра́шпиль вытя́гивает я́корную цепь.|Tời neo kéo xích neo lên.
"""))

DECKS_RAW.append(("44. Điện tàu & Điện tử (Судовая электрика и электроника)", "B1", """
Электри́чество|ê-lyêk-trí-chix-tva|Điện|Electricity|Электри́чество на су́дне выраба́тывают генера́торы.|Điện trên tàu do các máy phát tạo ra.|A2
Ток|tôk|Dòng điện|Current|Си́ла то́ка измеря́ется в ампе́рах.|Cường độ dòng điện được đo bằng ampe.
Постоя́нный ток|pa-xta-yan-nưi tôk|Dòng một chiều|Direct current|Аккумуля́тор даёт постоя́нный ток.|Ắc quy cho dòng điện một chiều.
Сопротивле́ние|xa-pra-ti-vlyê-ni-yê|Điện trở|Resistance|Сопротивле́ние про́вода зави́сит от длины́.|Điện trở của dây phụ thuộc vào chiều dài.
Ампе́р|am-pyêr|Ampe|Ampere|Ток — пять ампе́р.|Dòng điện là năm ampe.
Вольт|vôlt|Vôn|Volt|Батаре́я на двена́дцать вольт.|Pin mười hai vôn.
Ватт|vat|Oát|Watt|Ла́мпа на сто ватт.|Bóng đèn một trăm oát.
Электроста́нция|ê-lyêk-tra-xtán-tsi-ya|Trạm điện|Power station|Судова́я электроста́нция пита́ет все потреби́тели.|Trạm điện tàu cấp điện cho mọi thiết bị.
Ди́зель-генера́тор|đí-zyêl-gi-ni-rá-tar|Tổ máy phát điện diesel|Diesel generator|Ди́зель-генера́тор даёт авари́йное пита́ние.|Tổ máy phát điện diesel cấp nguồn khẩn cấp.
Трансформа́тор|trans-phar-má-tar|Máy biến áp|Transformer|Трансформа́тор понижа́ет напряже́ние.|Máy biến áp hạ điện áp.
Выпрями́тель|vưp-ri-mí-tyêl|Bộ chỉnh lưu|Rectifier|Выпрями́тель преобразу́ет переме́нный ток в постоя́нный.|Bộ chỉnh lưu biến dòng xoay chiều thành một chiều.
Ка́бель|ká-byêl|Cáp điện|Cable|Ка́бель проло́жен по па́лубе.|Cáp điện được đặt dọc theo boong.
Про́вод|prô-vat|Dây dẫn|Wire|Про́вод оборва́лся.|Dây đã bị đứt.
Предохрани́тель|pri-đa-khra-ní-tyêl|Cầu chì|Fuse|Предохрани́тель перегоре́л.|Cầu chì đã cháy.
Автома́т|af-ta-mát|Aptomat (CB ngắt mạch)|Circuit breaker|Автома́т сра́ботал и обесто́чил цепь.|Aptomat đã nhảy và ngắt điện mạch.
Выключа́тель|vư-klyu-chá-tyêl|Công tắc|Switch|Включи́те выключа́тель на щи́те.|Hãy bật công tắc trên tủ điện.
Щит|schit|Tủ điện / bảng điện|Switchboard|Гла́вный распредели́тельный щит — в це́нтре управле́ния.|Tủ điện phân phối chính nằm ở trung tâm điều khiển.
Реле́|ri-lê|Rơ-le|Relay|Реле́ включа́ет конта́ктор.|Rơ-le đóng công-tắc-tơ.
Тахо́метр|ta-khô-myêtr|Máy đo vòng quay|Tachometer|Тахо́метр пока́зывает оборо́ты дви́гателя.|Máy đo vòng quay cho biết số vòng quay của động cơ.
Контролле́р|kan-tra-lyêr|Bộ điều khiển|Controller|Контролле́р управля́ет насо́сом.|Bộ điều khiển điều khiển bơm.
Микросхе́ма|mik-ra-xkhê-ma|Vi mạch|Integrated circuit|Микросхе́ма припая́на к пла́те.|Vi mạch được hàn vào bo mạch.
Пла́та|plá-ta|Bo mạch|Circuit board|Заме́ните пла́ту управле́ния.|Hãy thay bo mạch điều khiển.
Сигна́л|xig-nál|Tín hiệu|Signal|Сигна́л передаётся по ка́белю.|Tín hiệu được truyền qua cáp.
Анте́нна|an-tyên-na|Ăng-ten|Antenna|Анте́нна установлена́ на ма́чте.|Ăng-ten được lắp trên cột.
Радиосвя́зь|ra-đi-a-xvyás|Liên lạc vô tuyến|Radio communication|Радиосвя́зь рабо́тает на УКВ.|Liên lạc vô tuyến hoạt động ở băng sóng cực ngắn.
Рада́р|ra-đár|Ra-đa|Radar|Рада́р обнару́живает други́е суда́.|Ra-đa phát hiện các tàu khác.
Мегаомме́тр|mi-ga-am-myêtr|Đồng hồ đo cách điện|Megohmmeter|Мегаомме́тр проверя́ет изоля́цию.|Đồng hồ đo cách điện kiểm tra lớp cách điện.
Мультиме́тр|mul-ti-myêtr|Đồng hồ vạn năng|Multimeter|Мультиме́тр измеря́ет напряже́ние и ток.|Đồng hồ vạn năng đo điện áp và dòng điện.
Аккумуля́торная батаре́я|a-ku-mu-lyá-tar-na-ya ba-ta-rế-ya|Ắc quy|Storage battery|Аккумуля́торная батаре́я даёт авари́йное пита́ние.|Ắc quy cung cấp nguồn điện khẩn cấp.
Авари́йное освеще́ние|a-va-rí-i-na-yê a-xvi-schyê-ni-yê|Chiếu sáng khẩn cấp|Emergency lighting|Авари́йное освеще́ние включи́лось.|Đèn chiếu sáng khẩn cấp đã bật.
Пита́ние|pi-tá-ni-yê|Nguồn điện|Power supply|Пита́ние отключено́.|Nguồn điện đã bị ngắt.
Коро́ткое замыка́ние|ka-rôt-ka-yê za-mư-ká-ni-yê|Chập mạch|Short circuit|Коро́ткое замыка́ние вы́звало пожа́р.|Chập mạch đã gây ra hỏa hoạn.
Перегру́зка|pi-ri-grúx-ka|Quá tải|Overload|Перегру́зка се́ти опа́сна.|Quá tải mạng điện rất nguy hiểm.
Включа́ть — включи́ть|fklyu-chát — fklyu-chít|Bật (НСВ — СВ)|To switch on|Включи́те пита́ние.|Hãy bật nguồn điện.
Выключа́ть — вы́ключить|vư-klyu-chát — vứ-klyu-chit|Tắt (НСВ — СВ)|To switch off|Вы́ключите дви́гатель.|Hãy tắt động cơ.
"""))

DECKS_RAW.append(("45. Xưởng & Dụng cụ (Цех и инструменты)", "B1", """
Цех|tsyêkh|Phân xưởng|Workshop|Он рабо́тает в сбо́рочном це́хе.|Anh ấy làm việc ở phân xưởng lắp ráp.
Верфь|vyêrf|Xưởng đóng tàu|Shipyard|На ве́рфи стро́ят нове́йшее су́дно.|Ở xưởng đóng tàu người ta đóng một con tàu hiện đại nhất.
Док|dôk|Ụ tàu|Dock|Су́дно ста́вят в сухо́й док.|Tàu được đưa vào ụ khô.
Ста́пель|stá-pyêl|Triền đà đóng tàu|Slipway|Ко́рпус собира́ют на ста́пеле.|Thân tàu được lắp ráp trên triền đà.
Сбо́рка|xbôr-ka|Sự lắp ráp|Assembly|Сбо́рка се́кции занима́ет неде́лю.|Việc lắp ráp một phân đoạn mất một tuần.
Ко́рпусная се́кция|kôr-pu-xna-ya xyêk-tsi-ya|Phân đoạn thân tàu|Hull section|Ко́рпусные се́кции собира́ют отде́льно.|Các phân đoạn thân tàu được lắp riêng.
Подъёмный кран|pad-yôm-nưi kran|Cần cẩu nâng|Lifting crane|Подъёмный кран переставля́ет се́кцию.|Cần cẩu nâng chuyển phân đoạn sang chỗ khác.
Те́льфер|tyêl-phyêr|Pa-lăng điện|Hoist|Те́льфер гру́зоподъёмностью две то́нны.|Pa-lăng điện nâng được hai tấn.
Трос|trôs|Dây cáp thép|Steel cable|Трос оборва́лся.|Dây cáp thép đã bị đứt.
Строп|xtrôp|Dây treo hàng|Sling|Закрепи́те строп на гру́зе.|Hãy móc dây treo vào hàng.
Такела́ж|ta-ki-lásh|Thiết bị nâng, dây nhợ|Rigging|Такела́ж ну́жно проверя́ть ка́ждый день.|Thiết bị nâng cần được kiểm tra hằng ngày.
Теле́жка|ti-lyêzh-ka|Xe đẩy|Cart|Положи́те дета́ли на теле́жку.|Hãy đặt các chi tiết lên xe đẩy.
Инструме́нт|in-xtru-myênt|Dụng cụ|Tool|Где мой инструме́нт?|Dụng cụ của tôi đâu?
Отвёртка|at-vyôrt-ka|Tua-vít|Screwdriver|Пода́й мне отвёртку.|Đưa cho tôi cái tua-vít.
Плоскогу́бцы|pla-ska-gúp-tsư|Kìm|Pliers|Возьми́ плоскогу́бцы.|Lấy cái kìm đi.
Разводно́й ключ|raz-vad-nôi klyuch|Mỏ-lết|Adjustable wrench|Разводно́й ключ подхо́дит к любо́й га́йке.|Mỏ-lết vừa với mọi đai ốc.
Дрель|drêl|Máy khoan tay|Drill|Дрель разряди́лась.|Máy khoan đã hết pin.
Ру́летка|ru-lyêt-ka|Thước cuộn|Tape measure|Изме́рь ру́леткой длину́ листа́.|Hãy đo chiều dài tấm bằng thước cuộn.
Штангенци́ркуль|shtan-gin-tsír-kul|Thước cặp|Caliper|Штангенци́ркулем измеря́ют диа́метр ва́ла.|Người ta đo đường kính trục bằng thước cặp.
Микро́метр|mik-rô-myêtr|Panme|Micrometer|Микро́метр даёт то́чность до со́тых до́лей миллиме́тра.|Panme cho độ chính xác đến phần trăm mi-li-mét.
У́ровень|ú-ra-vyên|Thước thủy|Level|Прове́рь у́ровнем горизонта́льность.|Hãy kiểm tra độ nằm ngang bằng thước thủy.
Отве́с|at-vyês|Dây dọi|Plumb line|Отве́с пока́зывает вертика́ль.|Dây dọi chỉ phương thẳng đứng.
Ке́рнер|kyêr-nyêr|Đột dấu|Center punch|Накерни́ то́чку ке́рнером.|Hãy đột dấu điểm bằng cái đột.
Ножо́вка|na-zhôf-ka|Cưa sắt|Hacksaw|Ножо́вкой пи́лят мета́лл.|Người ta cưa kim loại bằng cưa sắt.
Зуби́ло|zu-bí-la|Cái đục|Chisel|Зуби́ло ну́жно заточи́ть.|Cái đục cần được mài lại.
Нажда́к|nazh-đák|Máy mài / đá mài|Grinder|Заточи́те инструме́нт на нажда́ке.|Hãy mài dụng cụ trên máy mài.
Сма́зка|xmáx-ka|Mỡ bôi trơn|Lubricant|Нанеси́те сма́зку на подши́пник.|Hãy bôi mỡ vào ổ bi.
Подши́пник|pat-shíp-nik|Ổ bi / ổ trục|Bearing|Подши́пник перегре́лся.|Ổ bi bị quá nhiệt.
Вал|val|Trục|Shaft|Вал враща́ется с большо́й ско́ростью.|Trục quay với tốc độ lớn.
Шестерня́|shix-tir-nyá|Bánh răng|Gear|Шестерня́ износи́лась.|Bánh răng đã bị mòn.
Ремо́нт|ri-môn|Sửa chữa|Repair|Ремо́нт дли́тся неде́лю.|Việc sửa chữa kéo dài một tuần.|A2
Ремонти́ровать — отремонти́ровать|ri-man-tí-ra-vat — at-ri-man-tí-ra-vat|Sửa chữa (НСВ — СВ)|To repair|Мы ремонти́руем дви́гатель.|Chúng tôi đang sửa động cơ.
Заменя́ть — замени́ть|za-mi-nyát — za-mi-nít|Thay thế (НСВ — СВ)|To replace|Ну́жно замени́ть изно́шенную дета́ль.|Cần thay chi tiết bị mòn.
Собира́ть — собра́ть|xa-bi-rát — xa-brát|Lắp ráp (НСВ — СВ)|To assemble|Собери́те у́зел по чертежу́.|Hãy lắp cụm chi tiết theo bản vẽ.
Разбира́ть — разобра́ть|raz-bi-rát — ra-za-brát|Tháo rời (НСВ — СВ)|To disassemble|Разбери́те насо́с для осмо́тра.|Hãy tháo bơm ra để kiểm tra.
Осмо́тр|az-môtr|Kiểm tra bằng mắt|Inspection|Осмо́тр показа́л трещи́ну.|Việc kiểm tra cho thấy có vết nứt.
Трещи́на|tri-schí-na|Vết nứt|Crack|В шве появи́лась трещи́на.|Trong mối hàn xuất hiện vết nứt.
"""))
