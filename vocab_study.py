"""Nhóm "Học tập & thi cử": bộ 33–38. Định dạng xem trong vocab_decks.py."""
from typing import List, Tuple

DECKS_RAW: List[Tuple[str, str, str]] = []

DECKS_RAW.append(("33. Lớp học & Đồ dùng học tập (Учебный класс)", "A1", """
Кабине́т|ka-bi-nyét|Phòng làm việc / phòng bộ môn|Office / Study room|Кабине́т профе́ссора на тре́тьем этаже́.|Phòng của giáo sư ở tầng ba.
Класс|klas|Lớp học (phòng)|Classroom|Де́ти сидя́т в кла́ссе.|Bọn trẻ ngồi trong lớp.
Па́рта|pár-ta|Bàn học|Desk|Он сиди́т за па́ртой.|Cậu ấy ngồi ở bàn học.
Доска́|đa-ská|Cái bảng|Board|Напиши́ сло́во на доске́.|Hãy viết từ lên bảng.
Мел|myêl|Phấn|Chalk|У меня́ нет ме́ла.|Tôi không có phấn.
Ма́ркер|már-kyêr|Bút lông bảng|Marker|Возьми́ ма́ркер со стола́.|Lấy bút lông ở trên bàn.
Прое́ктор|pra-yêk-tar|Máy chiếu|Projector|Прое́ктор не включа́ется.|Máy chiếu không bật được.
Слайд|xlait|Trang trình chiếu|Slide|На сла́йде три пу́нкта.|Trên slide có ba ý.
Блокно́т|blak-nôt|Sổ tay|Notepad|Запиши́ в блокно́т но́мер телефо́на.|Hãy ghi số điện thoại vào sổ tay.
Ру́чка|rúch-ka|Cái bút bi|Pen|У тебя́ есть ру́чка?|Bạn có bút không?
Каранда́ш|ka-ran-dásh|Bút chì|Pencil|Нарису́й карандашо́м.|Hãy vẽ bằng bút chì.
Лине́йка|li-nyế-ka|Thước kẻ|Ruler|Нужна́ лине́йка для чертежа́.|Cần thước kẻ để vẽ bản vẽ.
Ла́стик|lá-xtik|Cục tẩy|Eraser|Где мой ла́стик?|Cục tẩy của tôi đâu rồi?
Калькуля́тор|kal-ku-lyá-tar|Máy tính bỏ túi|Calculator|На экза́мене нельзя́ по́льзоваться калькуля́тором.|Trong kỳ thi không được dùng máy tính.
Посо́бие|pa-xô-bi-yê|Giáo trình / tài liệu hỗ trợ|Study aid|Э́то посо́бие для начина́ющих.|Đây là giáo trình dành cho người mới bắt đầu.
Страни́ца|xtra-ní-tsa|Trang sách|Page|Прочита́й страни́цу пять.|Hãy đọc trang năm.
Зада́ние|za-đá-ni-yê|Nhiệm vụ / bài được giao|Assignment|Зада́ние ну́жно сдать за́втра.|Bài được giao phải nộp vào ngày mai.
Скре́пка|xkryêp-ka|Cái kẹp giấy|Paper clip|Скрепи́ листы́ скре́пкой.|Hãy kẹp các tờ giấy bằng kẹp giấy.
Зада́ча|za-đá-cha|Bài toán / nhiệm vụ|Problem / Task|Реши́те зада́чу по фи́зике.|Hãy giải bài toán vật lý.
Вопро́с|vap-rôs|Câu hỏi|Question|У вас есть вопро́сы?|Bạn có câu hỏi nào không?
Отве́т|at-vyét|Câu trả lời|Answer|Како́й пра́вильный отве́т?|Câu trả lời đúng là gì?
Пра́вильно|prá-vil-nơ|Đúng|Correct|Всё пра́вильно!|Mọi thứ đều đúng!
Непра́вильно|ni-prá-vil-nơ|Sai|Incorrect|Э́то непра́вильно, повтори́ ещё раз.|Cái này sai, hãy làm lại lần nữa.
Оши́бка|a-shíp-ka|Lỗi|Mistake|В э́том предложе́нии есть оши́бка.|Trong câu này có một lỗi.
Предложе́ние|pri-dla-zhyê-ni-yê|Câu|Sentence|Соста́вьте предложе́ние с э́тим сло́вом.|Hãy đặt câu với từ này.
Сло́во|xlô-va|Từ|Word|Како́е э́то сло́во?|Đây là từ gì?
Бу́ква|búk-va|Chữ cái|Letter|В ру́сском алфави́те три́дцать три бу́квы.|Bảng chữ cái tiếng Nga có ba mươi ba chữ cái.
Чита́ть вслух|chi-tát vxlukh|Đọc to|To read aloud|Прочита́йте текст вслух.|Hãy đọc to đoạn văn.
Переводи́ть — перевести́|pi-ri-va-đít — pi-ri-vix-tí|Dịch (НСВ — СВ)|To translate|Переведи́те э́тот текст на вьетна́мский.|Hãy dịch đoạn văn này sang tiếng Việt.
Запи́сывать — записа́ть|za-pí-xư-vat — za-pi-xát|Ghi chép (НСВ — СВ)|To write down|Запиши́те но́вые слова́.|Hãy ghi lại các từ mới.
Понима́ть — поня́ть|pa-ni-mát — pa-nyát|Hiểu (НСВ — СВ)|To understand|Я по́нял тему́.|Tôi đã hiểu chủ đề này.
Учи́ть — вы́учить|u-chít — vứ-u-chit|Học thuộc (НСВ — СВ)|To learn by heart|Я вы́учил пять слов.|Tôi đã học thuộc năm từ.
Конспекти́ровать|kan-xpyêk-tí-ra-vat|Ghi tóm tắt bài|To take lecture notes|Студе́нты конспекти́руют ле́кцию.|Sinh viên ghi chép bài giảng.
Запомина́ть — запо́мнить|za-pa-mi-nát — za-pôm-nit|Ghi nhớ (НСВ — СВ)|To memorize|Как лу́чше запо́мнить слова́?|Làm sao để nhớ từ tốt hơn?
"""))

DECKS_RAW.append(("34. Thi cử & Điểm số (Экзамены и оценки)", "A2", """
Сесси́я|xi-xí-ya|Kỳ thi (đợt thi)|Exam session|Зи́мняя сесси́я начина́ется в январе́.|Kỳ thi mùa đông bắt đầu vào tháng Một.
Оце́нка|a-tsên-ka|Điểm số|Grade|Кака́я у тебя́ оце́нка?|Điểm của bạn là bao nhiêu?
Пятёрка|pi-tyôr-ka|Điểm 5 (xuất sắc)|Top grade (5)|Я получи́л пятёрку по ру́сскому.|Tôi được điểm 5 môn tiếng Nga.
Четвёрка|chit-vyôr-ka|Điểm 4 (tốt)|Grade 4 (good)|У него́ четвёрка по матема́тике.|Anh ấy được điểm 4 môn toán.
Тро́йка|trôi-ka|Điểm 3 (đạt)|Grade 3 (pass)|Тро́йка — э́то про́ходной балл.|Điểm 3 là mức đủ đạt.
Дво́йка|đvôi-ka|Điểm 2 (không đạt)|Grade 2 (fail)|Дво́йка зна́чит, что нужна́ пересда́ча.|Điểm 2 nghĩa là phải thi lại.
Балл|bal|Điểm (thang điểm)|Point / Score|За тест он набра́л девяно́сто ба́ллов.|Bài trắc nghiệm anh ấy được chín mươi điểm.
Тест|têxt|Bài trắc nghiệm|Test|За́втра у нас тест по грамма́тике.|Ngày mai chúng tôi có bài trắc nghiệm ngữ pháp.
Контро́льная|kan-trôl-na-ya|Bài kiểm tra viết|Written test|Контро́льная начина́ется в де́сять.|Bài kiểm tra bắt đầu lúc mười giờ.
Экзамена́тор|ik-za-ma-ná-tar|Giám khảo|Examiner|Экзамена́тор задаёт доба́вочные вопро́сы.|Giám khảo hỏi thêm các câu hỏi phụ.
Сда́ть экза́мен|zdat ig-zá-min|Thi đỗ / thi xong|To pass an exam|Я сдал экза́мен на пятёрку.|Tôi đã thi đỗ với điểm 5.
Провали́ть экза́мен|pra-va-lít ig-zá-min|Trượt kỳ thi|To fail an exam|Он провали́л экза́мен по фи́зике.|Anh ấy trượt môn vật lý.
Пересда́ча|pi-ri-zđá-cha|Thi lại|Retake|Пересда́ча экза́мена — в сентябре́.|Kỳ thi lại vào tháng Chín.
Задо́лженность|za-đôl-zhin-nôxt|Nợ môn|Academic debt|У меня́ нет академи́ческих задо́лженностей.|Tôi không nợ môn nào.|B1
Подгото́вка|pad-ga-tôf-ka|Sự chuẩn bị|Preparation|На подгото́вку ушла́ неде́ля.|Việc chuẩn bị mất một tuần.
Гото́виться — подгото́виться|ga-tô-vi-txa — pad-ga-tô-vi-txa|Chuẩn bị (НСВ — СВ)|To prepare|Я гото́влюсь к экза́мену.|Tôi đang chuẩn bị cho kỳ thi.
Шпарга́лка|shpar-gál-ka|Phao thi|Cheat sheet|Шпарга́лки на экза́мене запрещены́.|Phao bị cấm trong kỳ thi.
Спи́сывать — списа́ть|xpí-xư-vat — xpi-xát|Chép bài / quay cóp (НСВ — СВ)|To copy / cheat|Нельзя́ спи́сывать у сосе́да.|Không được chép bài của bạn bên cạnh.
Пра́вила экза́мена|prá-vi-la ig-zá-mi-na|Quy chế thi|Exam rules|Прочита́йте пра́вила экза́мена.|Hãy đọc quy chế thi.
Бланк|blank|Phiếu làm bài|Form / Answer sheet|Запо́лните бланк отве́тов.|Hãy điền vào phiếu trả lời.
Вре́мя вы́шло|vrê-mya vứ-shla|Hết giờ|Time is up|Вре́мя вы́шло, сдава́йте рабо́ты.|Hết giờ, hãy nộp bài.
Результа́т|ri-zul-tát|Kết quả|Result|Результа́ты бу́дут за́втра.|Kết quả sẽ có vào ngày mai.
Зачётная кни́жка|za-chyốt-na-ya knízh-ka|Sổ điểm|Grade book|Зачётная кни́жка есть у ка́ждого студе́нта.|Mỗi sinh viên đều có một cuốn sổ điểm.
Дипло́м|đip-lôm|Bằng tốt nghiệp|Diploma|Он защити́л дипло́м.|Anh ấy đã bảo vệ đồ án tốt nghiệp.
Защи́та|za-schí-ta|Bảo vệ (đề tài)|Defense|Защи́та дипло́ма — в ию́не.|Buổi bảo vệ đồ án vào tháng Sáu.
Кра́сный дипло́м|krás-nưi đip-lôm|Bằng xuất sắc|Red diploma (with honors)|Он хо́чет получи́ть кра́сный дипло́м.|Anh ấy muốn nhận bằng xuất sắc.|B1
Отли́чно|at-lích-nơ|Xuất sắc|Excellent|Отли́чно! Ты молоде́ц.|Xuất sắc! Bạn giỏi lắm.
Удовлетвори́тельно|u-da-vlit-va-rí-tyêl-nơ|Đạt / trung bình|Satisfactory|Оце́нка «удовлетвори́тельно» — э́то тро́йка.|Điểm "đạt" là điểm 3.|B1
Неудовлетвори́тельно|ni-u-da-vlit-va-rí-tyêl-nơ|Không đạt|Unsatisfactory|«Неудовлетвори́тельно» — э́то дво́йка.|"Không đạt" là điểm 2.|B1
Сдава́ть — сдать|zda-vát — zdat|Thi / nộp (НСВ — СВ)|To take / hand in|Мы сдаём экза́мен в ию́не.|Chúng tôi thi vào tháng Sáu.
Опозда́ние|a-paz-đá-ni-yê|Sự đến muộn|Lateness|Опозда́ние на экза́мен недопусти́мо.|Đến muộn kỳ thi là không được chấp nhận.
Посеща́емость|pa-xi-shá-i-môxt|Chuyên cần|Attendance|Посеща́емость влия́ет на оце́нку.|Chuyên cần ảnh hưởng đến điểm số.|B1
"""))

DECKS_RAW.append(("35. Thư viện & Tài liệu (Библиотека и источники)", "A2", """
Библиоте́ка|bib-li-a-tyê-ka|Thư viện|Library|Я занима́юсь в библиоте́ке.|Tôi học ở thư viện.
Чита́льный зал|chi-tál-nưi zal|Phòng đọc|Reading room|В чита́льном за́ле нужна́ тишина́.|Trong phòng đọc cần giữ yên lặng.
Чита́тельский биле́т|chi-tá-tyêl-xki bi-lyét|Thẻ thư viện|Library card|Предъяви́те чита́тельский биле́т.|Xin xuất trình thẻ thư viện.
Абонеме́нт|a-ba-ni-myênt|Quầy mượn sách|Lending desk|Кни́ги выдаю́т на абонеме́нте.|Sách được phát ở quầy mượn.
Брать — взять|brat — vzyat|Lấy / mượn (НСВ — СВ)|To take / borrow|Я возьму́ э́ту кни́гу на неде́лю.|Tôi sẽ mượn cuốn sách này một tuần.
Возвраща́ть — верну́ть|vaz-vra-schát — vir-nút|Trả lại (НСВ — СВ)|To return|Верни́те кни́гу до пя́тницы.|Hãy trả sách trước thứ Sáu.
Продли́ть|prad-lít|Gia hạn|To extend|Мо́жно продли́ть срок?|Có thể gia hạn thời hạn không?
Срок возвра́та|xrôk vaz-vrá-ta|Hạn trả|Due date|Срок возвра́та — че́рез две неде́ли.|Hạn trả là hai tuần nữa.
Катало́г|ka-ta-lôk|Danh mục (thư viện)|Catalog|Найди́ кни́гу в катало́ге.|Hãy tìm sách trong danh mục.
Шифр|shiphr|Mã sách|Call number|Запиши́ шифр кни́ги.|Hãy ghi lại mã sách.
А́втор|áf-tar|Tác giả|Author|Кто а́втор э́той кни́ги?|Ai là tác giả cuốn sách này?
Заголо́вок|za-ga-lô-vak|Tiêu đề|Title / Heading|Заголо́вок статьи́ — «Кораблестрое́ние».|Tiêu đề bài báo là «Đóng tàu».
Изда́ние|iz-đá-ni-yê|Ấn bản|Edition|Ну́жно после́днее изда́ние уче́бника.|Cần ấn bản mới nhất của sách giáo khoa.
Оглавле́ние|a-gla-vlyê-ni-yê|Mục lục|Table of contents|Посмотри́ оглавле́ние.|Hãy xem mục lục.
Глава́|gla-vá|Chương|Chapter|Прочита́й тре́тью главу́.|Hãy đọc chương ba.
Статья́|xta-tyá|Bài báo|Article|Я чита́ю нау́чную статью́.|Tôi đang đọc một bài báo khoa học.
Журна́л|zhur-nál|Tạp chí|Journal / Magazine|Журна́л вы́ходит раз в ме́сяц.|Tạp chí ra mỗi tháng một lần.
Справо́чник|xpra-vôch-nik|Sổ tay tra cứu|Handbook|Справо́чник по судострое́нию лежи́т на по́лке.|Sổ tay về đóng tàu nằm trên kệ.
Энциклопе́дия|ên-tsi-kla-pyế-đi-ya|Bách khoa toàn thư|Encyclopedia|Энциклопе́дия есть в чита́льном за́ле.|Bách khoa toàn thư có trong phòng đọc.
Конспе́кт|kan-xpyêkt|Bản ghi chép bài|Lecture notes|Дай мне свой конспе́кт, пожа́луйста.|Cho tôi mượn bản ghi chép của bạn.
Ксеро́кс|kxi-rôks|Bản photocopy|Photocopy|Сде́лайте ксеро́кс э́той страни́цы.|Hãy photo trang này giúp tôi.
Скане́р|xka-nyêr|Máy quét|Scanner|Отскани́руйте докуме́нт на скане́ре.|Hãy quét tài liệu bằng máy scan.
Печа́ть|pi-chát|In ấn|Printing|Печа́ть одно́й страни́цы — рубль.|In một trang giá một rúp.
Распеча́тать|ras-pi-chá-tat|In ra|To print out|Распеча́тайте рефера́т.|Hãy in bài tiểu luận ra.
Электро́нная библиоте́ка|ê-lyêk-trôn-na-ya bib-li-a-tyê-ka|Thư viện điện tử|Digital library|В электро́нной библиоте́ке мно́го уче́бников.|Thư viện điện tử có nhiều sách giáo khoa.
До́ступ|đôx-tup|Quyền truy cập|Access|У студе́нтов есть до́ступ к ба́зам да́нных.|Sinh viên có quyền truy cập các cơ sở dữ liệu.
Ссы́лка|xxứl-ka|Đường dẫn / tài liệu viện dẫn|Link / Reference|Пришли́ мне ссы́лку на статью́.|Gửi cho tôi đường dẫn đến bài báo.
Цита́та|tsi-tá-ta|Trích dẫn|Quotation|Приведи́ цита́ту из кни́ги.|Hãy đưa một trích dẫn từ cuốn sách.
Исто́чник|i-xtôch-nik|Nguồn tài liệu|Source|Укажи́те исто́чники в конце́ рабо́ты.|Hãy ghi các nguồn ở cuối bài.
Спи́сок литерату́ры|xpí-xak li-ti-ra-tú-rư|Danh mục tài liệu tham khảo|Bibliography|Спи́сок литерату́ры — на после́дней страни́це.|Danh mục tài liệu tham khảo ở trang cuối.
Тишина́|ti-shi-ná|Sự yên lặng|Silence|В библиоте́ке нужна́ тишина́!|Trong thư viện cần yên lặng!
Свобо́дное ме́сто|xva-bôđ-na-yê myêx-ta|Chỗ trống|Free seat|Здесь есть свобо́дное ме́сто?|Ở đây còn chỗ trống không?
Закла́дка|za-klát-ka|Thẻ đánh dấu sách|Bookmark|Положи́ закла́дку в кни́гу.|Hãy đặt thẻ đánh dấu vào sách.
"""))

DECKS_RAW.append(("36. Thuyết trình & Báo cáo (Презентация и доклад)", "B1", """
Презента́ция|pri-zin-tá-tsi-ya|Bài thuyết trình|Presentation|Я гото́влю презента́цию на за́втра.|Tôi chuẩn bị bài thuyết trình cho ngày mai.|A2
Докла́д|dak-lát|Báo cáo|Report / Talk|Мой докла́д о судострое́нии.|Báo cáo của tôi về ngành đóng tàu.
Докла́дчик|dak-lát-chik|Người trình bày|Speaker|Докла́дчик отвеча́ет на вопро́сы.|Người trình bày trả lời các câu hỏi.
Слу́шатель|xlú-sha-tyêl|Người nghe|Listener|Слу́шатели задаю́т вопро́сы.|Những người nghe đặt câu hỏi.
Те́ма|tyê-ma|Chủ đề|Topic|Те́ма докла́да — гидродина́мика.|Chủ đề báo cáo là thủy động lực học.|A2
План|plan|Dàn ý / kế hoạch|Outline / Plan|Снача́ла я расскажу́ план.|Đầu tiên tôi sẽ nói về dàn ý.|A2
Введе́ние|vvi-đyê-ni-yê|Phần mở đầu|Introduction|Во введе́нии я опишу́ пробле́му.|Trong phần mở đầu tôi sẽ mô tả vấn đề.
Основна́я часть|as-nav-ná-ya chaxt|Phần chính|Main part|В основно́й ча́сти — результа́ты.|Phần chính trình bày các kết quả.
Заключе́ние|za-klyu-chyê-ni-yê|Phần kết luận|Conclusion|В заключе́нии скажу́ о перспекти́вах.|Ở phần kết luận tôi sẽ nói về triển vọng.
Вы́вод|vứ-vat|Kết luận rút ra|Conclusion (drawn)|Како́й вы́вод мы мо́жем сде́лать?|Chúng ta có thể rút ra kết luận gì?
Пробле́ма|prab-lyê-ma|Vấn đề|Problem|Гла́вная пробле́ма — вес констру́кции.|Vấn đề chính là khối lượng của kết cấu.
Цель|tsyêl|Mục tiêu|Goal|Цель рабо́ты — сни́зить расхо́д то́плива.|Mục tiêu của đề tài là giảm tiêu hao nhiên liệu.
Ме́тод|myê-tat|Phương pháp|Method|Мы испо́льзуем числе́нный ме́тод.|Chúng tôi dùng phương pháp số.
Да́нные|đán-nư-yê|Dữ liệu|Data|Да́нные получены́ в экспериме́нте.|Dữ liệu thu được từ thí nghiệm.
Табли́ца|tab-lí-tsa|Bảng số liệu|Table|На сла́йде — табли́ца результа́тов.|Trên slide là bảng kết quả.
Тенде́нция|tin-đyên-tsi-ya|Xu hướng|Trend|Тенде́нция положи́тельная.|Xu hướng là tích cực.|B1
Диагра́мма|đi-a-grám-ma|Biểu đồ|Chart|Диагра́мма пока́зывает рост спро́са.|Biểu đồ cho thấy nhu cầu tăng.
Рису́нок|ri-sú-nak|Hình vẽ|Figure|На рису́нке ви́ден ко́рпус су́дна.|Trong hình có thể thấy thân tàu.
Отмеча́ть — отме́тить|at-mi-chát — at-myê-chit|Lưu ý / đánh dấu (НСВ — СВ)|To note|Отме́тим гла́вное.|Chúng ta hãy lưu ý điều chính.
Отвеча́ть на вопро́сы|at-vi-chát na vap-rô-xư|Trả lời câu hỏi|To answer questions|Докла́дчик отвеча́ет на вопро́сы по́сле докла́да.|Người trình bày trả lời câu hỏi sau báo cáo.
Опи́сывать — описа́ть|a-pí-xư-vat — a-pi-xát|Mô tả (НСВ — СВ)|To describe|Опиши́те проце́сс подро́бно.|Hãy mô tả quy trình chi tiết.
Сра́внивать — сравни́ть|xráv-ni-vat — xrav-nít|So sánh (НСВ — СВ)|To compare|Сравни́те два ме́тода.|Hãy so sánh hai phương pháp.
Дока́зывать — доказа́ть|da-ká-zư-vat — da-ka-zát|Chứng minh (НСВ — СВ)|To prove|Мы до́лжны доказа́ть э́ту гипо́тезу.|Chúng ta phải chứng minh giả thuyết này.
Гипо́теза|gi-pô-ti-za|Giả thuyết|Hypothesis|Гипо́теза не подтверди́лась.|Giả thuyết đã không được xác nhận.
Аргуме́нт|ar-gu-myênt|Lập luận|Argument|У меня́ три аргуме́нта.|Tôi có ba lập luận.
Приме́р|pri-myêr|Ví dụ|Example|Приведи́те приме́р из пра́ктики.|Hãy đưa một ví dụ từ thực tế.|A2
Предста́вить|prit-xtá-vit|Trình bày / giới thiệu|To present|Позво́льте предста́вить мой про́ект.|Xin cho phép tôi trình bày dự án của mình.
Прое́кт|pra-yêkt|Dự án|Project|Наш прое́кт — па́русное су́дно.|Dự án của chúng tôi là một con tàu buồm.
Есть вопро́сы?|yêxt vap-rô-xư|Có câu hỏi không?|Any questions?|Спаси́бо за вни́мание. Есть вопро́сы?|Cảm ơn đã lắng nghe. Có câu hỏi nào không?|A2
Хоте́л бы доба́вить|kha-tyêl bư da-bá-vit|Tôi muốn bổ sung|I'd like to add|Хоте́л бы доба́вить не́сколько слов.|Tôi muốn nói thêm vài lời.
Подчеркну́ть|pat-chirk-nút|Nhấn mạnh|To emphasize|Хочу́ подчеркну́ть ва́жный моме́нт.|Tôi muốn nhấn mạnh một điểm quan trọng.
Ва́жный|vázh-nưi|Quan trọng|Important|Э́то о́чень ва́жный вопро́с.|Đây là một vấn đề rất quan trọng.|A2
"""))

DECKS_RAW.append(("37. Viết luận văn & Nghiên cứu (Научная работа)", "B1", """
Курсова́я рабо́та|kur-xô-va-ya ra-bô-ta|Bài tập lớn (đồ án môn)|Term paper|Моя́ курсова́я рабо́та — о про́чности ко́рпуса.|Bài tập lớn của tôi nói về độ bền của thân tàu.
Дипло́мная рабо́та|đip-lôm-na-ya ra-bô-ta|Đồ án tốt nghiệp|Diploma thesis|Дипло́мная рабо́та — на после́днем ку́рсе.|Đồ án tốt nghiệp làm ở năm cuối.
Диссерта́ция|đi-xir-tá-tsi-ya|Luận án|Dissertation|Диссерта́ция состои́т из трёх глав.|Luận án gồm ba chương.
Рецензе́нт|ri-tsin-zyênt|Người phản biện|Reviewer|Рецензе́нт прочита́л дипло́м.|Người phản biện đã đọc đồ án.
Нау́чный|na-úch-nưi|Thuộc khoa học|Scientific|Э́то нау́чная статья́.|Đây là một bài báo khoa học.
Иссле́дование|is-slyế-đa-va-ni-yê|Nghiên cứu|Research|Иссле́дование заня́ло год.|Cuộc nghiên cứu kéo dài một năm.
Исследова́ть|is-slyi-đa-vát|Nghiên cứu (động từ)|To research|Мы иссле́дуем вопро́с про́чности.|Chúng tôi nghiên cứu vấn đề độ bền.
Экспериме́нт|iks-pi-ri-myênt|Thí nghiệm|Experiment|Экспериме́нт прошёл успе́шно.|Thí nghiệm đã diễn ra thành công.
Наблюде́ние|nab-lyu-đyê-ni-yê|Sự quan sát|Observation|По результа́там наблюде́ния мы сде́лали вы́вод.|Dựa vào kết quả quan sát, chúng tôi rút ra kết luận.
Измере́ние|iz-mi-ryê-ni-yê|Phép đo|Measurement|Измере́ние проводи́ли три ра́за.|Phép đo được thực hiện ba lần.
Аппарату́ра|a-pa-ra-tú-ra|Thiết bị|Equipment|Нужна́ то́чная аппарату́ра.|Cần thiết bị chính xác.
Образе́ц|ab-ra-zyéts|Mẫu vật|Sample|Образцы́ испыта́ли на про́чность.|Các mẫu đã được thử độ bền.
Испыта́ние|is-pư-tá-ni-yê|Thử nghiệm|Test (trial)|Испыта́ния проходи́ли в бассе́йне.|Các thử nghiệm diễn ra trong bể thử.
Моде́ль|ma-đyêl|Mô hình|Model|Мы постро́или моде́ль су́дна.|Chúng tôi đã dựng mô hình con tàu.
Расчёт|ras-chyôt|Tính toán|Calculation|Расчёт пока́зывает запа́с про́чности.|Phép tính cho thấy hệ số dự trữ độ bền.
Фо́рмула|fôr-mu-la|Công thức|Formula|Испо́льзуйте фо́рмулу Э́йлера.|Hãy dùng công thức Euler.
Значе́ние|zna-chyê-ni-yê|Giá trị / ý nghĩa|Value / Meaning|Како́е значе́ние получи́лось?|Kết quả ra giá trị bao nhiêu?
Неопределённость|ni-a-pri-di-lyôn-nôxt|Độ bất định|Uncertainty|Оцени́те неопределённость измере́ния.|Hãy đánh giá độ bất định của phép đo.
Зави́симость|za-ví-xi-môxt|Sự phụ thuộc|Dependence|Зави́симость ли́нейная.|Sự phụ thuộc là tuyến tính.
Влия́ть — повлия́ть|vli-yát — pav-li-yát|Ảnh hưởng (НСВ — СВ)|To influence|Температу́ра влия́ет на про́чность.|Nhiệt độ ảnh hưởng đến độ bền.
Исхо́дные да́нные|is-khôđ-nư-yê đán-nư-yê|Dữ liệu ban đầu|Initial data|Исхо́дные да́нные ука́заны в табли́це.|Dữ liệu ban đầu được ghi trong bảng.
Рефера́т|ri-phi-rát|Bài tiểu luận / tóm tắt|Essay / Abstract|Я пишу́ рефера́т по исто́рии.|Tôi viết bài tiểu luận môn lịch sử.|A2
Аннота́ция|a-na-tá-tsi-ya|Tóm tắt đề tài|Abstract|Аннота́ция — на пе́рвой страни́це.|Phần tóm tắt ở trang đầu.
Ключевы́е слова́|klyu-chi-vứ-yê xla-vá|Từ khóa|Keywords|Укажи́те ключевы́е слова́.|Hãy ghi các từ khóa.
Тео́рия|ti-ô-ri-ya|Lý thuyết|Theory|Тео́рия подтвержда́ется пра́ктикой.|Lý thuyết được thực tiễn xác nhận.
Пра́ктика|prák-ti-ka|Thực hành / thực tập|Practice / Internship|Пра́ктика на заво́де — в ию́ле.|Đợt thực tập ở nhà máy vào tháng Bảy.
Публика́ция|pub-li-ká-tsi-ya|Bài đã công bố|Publication|У него́ три публика́ции в журна́ле.|Anh ấy có ba bài đăng trên tạp chí.
Конфере́нция|kan-phi-ryên-tsi-ya|Hội nghị|Conference|Студе́нты уча́ствуют в конфере́нции.|Sinh viên tham dự hội nghị.
Грант|grant|Khoản tài trợ nghiên cứu|Grant|Мы получи́ли грант на иссле́дование.|Chúng tôi nhận được khoản tài trợ cho nghiên cứu.
Лаборато́рия|la-ba-ra-tô-ri-ya|Phòng thí nghiệm|Laboratory|Он рабо́тает в лаборато́рии.|Anh ấy làm việc trong phòng thí nghiệm.
Оригина́льный|a-ri-gi-nál-nưi|Độc đáo / nguyên bản|Original|Э́то оригина́льная иде́я.|Đây là một ý tưởng độc đáo.
Иде́я|i-đyê-ya|Ý tưởng|Idea|У меня́ есть иде́я для прое́кта.|Tôi có một ý tưởng cho dự án.|A2
"""))

DECKS_RAW.append(("38. Hoạt động sinh viên (Студенческая жизнь)", "A2", """
Студе́нческая жизнь|xtu-đyêch-xka-ya zhizn|Đời sống sinh viên|Student life|Студе́нческая жизнь о́чень весёлая.|Đời sống sinh viên rất vui.
Стипендиа́т|xti-pin-đi-át|Sinh viên nhận học bổng|Scholarship holder|Он стал стипендиа́том университе́та.|Anh ấy trở thành sinh viên nhận học bổng của trường.
Профсою́з|prof-xa-yúx|Công đoàn sinh viên|Student union|Профсою́з организу́ет пое́здки.|Công đoàn tổ chức các chuyến đi.
Клуб|klup|Câu lạc bộ|Club|Я хожу́ в клуб ша́хмат.|Tôi tham gia câu lạc bộ cờ vua.|A1
Кружо́к|kru-zhôk|Nhóm sở thích|Interest group|Я записа́лся в кружо́к рисова́ния.|Tôi đã đăng ký nhóm vẽ.
Се́кция|xyêk-tsi-ya|Câu lạc bộ thể thao|Sports section|Я хожу́ в се́кцию пла́вания.|Tôi tham gia câu lạc bộ bơi.
Волонтёр|va-lan-tyôr|Tình nguyện viên|Volunteer|Он рабо́тает волонтёром на фестива́ле.|Anh ấy làm tình nguyện viên ở lễ hội.
Фестива́ль|phi-xti-vál|Lễ hội|Festival|На фестива́ле выступа́ют студе́нты.|Sinh viên biểu diễn tại lễ hội.
Выступле́ние|vư-xtup-lyê-ni-yê|Màn biểu diễn / bài phát biểu|Performance|Её выступле́ние всем понра́вилось.|Màn biểu diễn của cô ấy ai cũng thích.
Вечери́нка|vi-chi-rín-ka|Bữa tiệc|Party|В суббо́ту вечери́нка в общежи́тии.|Thứ Bảy có tiệc ở ký túc xá.
Пое́здка|pa-yêx-tka|Chuyến đi|Trip|Пое́здка в Москву́ — на выходны́е.|Chuyến đi Moskva vào cuối tuần.
Собра́ние|xa-brá-ni-yê|Cuộc họp|Meeting|Собра́ние ста́ростов в пя́тницу.|Cuộc họp các lớp trưởng vào thứ Sáu.
Объявле́ние|ab-yiv-lyê-ni-yê|Thông báo|Announcement|Прочита́йте объявле́ние на доске́.|Hãy đọc thông báo trên bảng.
Заявле́ние|za-yiv-lyê-ni-yê|Đơn xin|Application|Напиши́те заявле́ние в декана́т.|Hãy viết đơn gửi phòng giáo vụ.
Анке́та|an-kyê-ta|Phiếu khảo sát / bản khai|Questionnaire|Запо́лните анке́ту.|Hãy điền vào phiếu khảo sát.
Подрабо́тка|pad-ra-bôt-ka|Việc làm thêm|Part-time job|Мно́гие студе́нты ищу́т подрабо́тку.|Nhiều sinh viên tìm việc làm thêm.
Стажиро́вка|xta-zhi-rôf-ka|Đợt thực tập|Internship|Он прошёл стажиро́вку на ве́рфи.|Anh ấy đã thực tập ở xưởng đóng tàu.|B1
Рабо́тодатель|ra-bô-ta-đa-tyêl|Nhà tuyển dụng|Employer|Рабо́тодатель и́щет инжене́ра.|Nhà tuyển dụng đang tìm một kỹ sư.|B1
Резюме́|ri-zyu-mê|Sơ yếu lý lịch (CV)|CV|Отпра́вь своё резюме́ на по́чту.|Gửi CV của bạn qua email nhé.|B1
Собесе́дование|xa-bi-xyế-đa-va-ni-yê|Buổi phỏng vấn|Interview|За́втра у меня́ собесе́дование.|Ngày mai tôi có buổi phỏng vấn.|B1
Вака́нсия|va-kán-xi-ya|Vị trí tuyển dụng|Vacancy|На са́йте есть вака́нсия инжене́ра.|Trên trang web có vị trí tuyển kỹ sư.|B1
Зараба́тывать — зарабо́тать|za-ra-bá-tư-vat — za-ra-bô-tat|Kiếm tiền (НСВ — СВ)|To earn|Он зараба́тывает на подрабо́тке.|Anh ấy kiếm tiền từ việc làm thêm.
Вы́бор|vứ-bar|Sự lựa chọn|Choice|Вы́бор профе́ссии — ва́жный шаг.|Chọn nghề là một bước quan trọng.
Профе́ссия|pra-phyê-xi-ya|Nghề nghiệp|Profession|Моя́ профе́ссия — судострои́тель.|Nghề của tôi là kỹ sư đóng tàu.
Карье́ра|ka-ryê-ra|Sự nghiệp|Career|Он де́лает карье́ру в судострое́нии.|Anh ấy xây dựng sự nghiệp trong ngành đóng tàu.|B1
О́пыт|ô-pưt|Kinh nghiệm|Experience|У него́ большо́й о́пыт рабо́ты.|Anh ấy có nhiều kinh nghiệm làm việc.
На́вык|ná-vưk|Kỹ năng|Skill|Нужны́ на́выки кома́ндной рабо́ты.|Cần có kỹ năng làm việc nhóm.|B1
Сотру́дничать|xa-trúđ-ni-chat|Hợp tác|To cooperate|Мы сотру́дничаем с росси́йскими студе́нтами.|Chúng tôi hợp tác với sinh viên Nga.|B1
Взаимопо́мощь|vza-i-ma-pô-mash|Sự giúp đỡ lẫn nhau|Mutual help|Взаимопо́мощь важна́ в обща́ге.|Giúp đỡ lẫn nhau rất quan trọng ở ký túc xá.|B1
Земля́чество|zim-lyá-chix-tva|Hội đồng hương|Compatriots' association|Вьетна́мское земля́чество организу́ет встре́чи.|Hội đồng hương Việt Nam tổ chức các buổi gặp mặt.|B1
Культу́ра|kul-tú-ra|Văn hóa|Culture|Я изуча́ю ру́сскую культу́ру.|Tôi tìm hiểu văn hóa Nga.
Тради́ция|tra-đí-tsi-ya|Truyền thống|Tradition|Ма́сленица — дре́вняя тради́ция.|Maslenitsa là một truyền thống cổ xưa.
Обы́чай|a-bứ-chai|Phong tục|Custom|У ка́ждого наро́да свои́ обы́чаи.|Mỗi dân tộc có những phong tục riêng.
"""))
