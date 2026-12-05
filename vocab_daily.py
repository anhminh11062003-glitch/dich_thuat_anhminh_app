"""Nhóm "Đời sống hằng ngày": bộ 13–24. Định dạng xem trong vocab_decks.py."""
from typing import List, Tuple

DECKS_RAW: List[Tuple[str, str, str]] = []

DECKS_RAW.append(("13. Ăn uống & Nhà hàng (Еда и ресторан)", "A1", """
Рестора́н|rê-xta-rán|Nhà hàng|Restaurant|Мы у́жинаем в рестора́не.|Chúng tôi ăn tối ở nhà hàng.
Кафе́|ka-phê|Quán cà phê / quán ăn nhẹ|Café|Встре́тимся в кафе́ в пять.|Chúng ta gặp nhau ở quán cà phê lúc năm giờ.
Столо́вая|xta-lô-va-ya|Căng-tin / nhà ăn|Canteen|В столо́вой университе́та вку́сно и дёшево.|Căng-tin trường đại học vừa ngon vừa rẻ.
Меню́|mê-nhu|Thực đơn|Menu|Покажи́те, пожа́луйста, меню́.|Làm ơn cho tôi xem thực đơn.
Официа́нт|a-phi-xi-ánt|Nhân viên phục vụ (nam)|Waiter|Официа́нт принёс меню́.|Nhân viên phục vụ đã mang thực đơn đến.
Сто́лик|xtô-lik|Bàn (trong quán)|Table (in a restaurant)|Заброни́руйте сто́лик на двои́х.|Hãy đặt một bàn cho hai người.
Зака́з|za-kás|Món đã gọi / đơn gọi món|Order|Мо́жно сде́лать зака́з?|Tôi gọi món được không?
Счёт|shốt|Hóa đơn (nhà hàng)|Bill|Счёт, пожа́луйста!|Cho tôi hóa đơn!
Чаевы́е|cha-i-vứ-yê|Tiền boa|Tip|Мы оста́вили чаевы́е.|Chúng tôi đã để lại tiền boa.
Заку́ска|za-kú-xka|Món khai vị|Appetizer|На заку́ску возьмём сала́т.|Món khai vị chúng tôi gọi salad.
Пе́рвое блю́до|pyér-va-yê blyú-đa|Món nước (món đầu tiên)|First course (soup)|На пе́рвое — борщ.|Món đầu tiên là súp borscht.
Второ́е блю́до|fta-rô-yê blyú-đa|Món chính|Main course|На второ́е — котле́ты с пюре́.|Món chính là thịt viên chiên với khoai tây nghiền.
Десе́рт|đi-xért|Món tráng miệng|Dessert|Что у вас на десе́рт?|Món tráng miệng của quán là gì?
Суп|xúp|Súp / canh|Soup|Суп сего́дня о́чень горя́чий.|Hôm nay súp rất nóng.
Борщ|borsh|Súp củ cải đỏ (borscht)|Borscht|Ма́ма гото́вит вку́сный борщ.|Mẹ nấu món borscht rất ngon.
Ка́ша|ká-sha|Cháo ngũ cốc|Porridge|На за́втрак я ем ка́шу.|Bữa sáng tôi ăn cháo ngũ cốc.
Пельме́ни|pyêl-mế-nhi|Sủi cảo kiểu Nga|Pelmeni (dumplings)|Пельме́ни — люби́мое блю́до студе́нтов.|Pelmeni là món ưa thích của sinh viên.
Блины́|bli-nứ|Bánh kếp mỏng kiểu Nga|Pancakes (blini)|На Ма́сленицу пеку́т блины́.|Vào lễ Maslenitsa người ta làm bánh blini.
Хлеб|khlép|Bánh mì|Bread|Купи́ хлеб и молоко́.|Mua bánh mì và sữa nhé.
Мя́со|mýa-xa|Thịt|Meat|Я не ем мя́со.|Tôi không ăn thịt.
Ры́ба|rứ-ba|Cá|Fish|Ры́ба с рисо́м — лёгкий обе́д.|Cá với cơm là bữa trưa nhẹ.
Ку́рица|kú-ri-tsa|Thịt gà|Chicken|Ку́рица с карто́шкой о́чень вку́сная.|Gà với khoai tây rất ngon.
Рис|ris|Cơm / gạo|Rice|Я люблю́ рис с овоща́ми.|Tôi thích cơm với rau.
Сала́т|xa-lát|Salad / rau trộn|Salad|Сала́т из помидо́ров и огурцо́в.|Salad cà chua và dưa chuột.
Чай|chai|Trà|Tea|Мне, пожа́луйста, чай с лимо́ном.|Cho tôi trà chanh.
Ко́фе|kô-phê|Cà phê|Coffee|Ко́фе с молоко́м, пожа́луйста.|Cho tôi cà phê sữa.
Сок|xôk|Nước ép|Juice|Стака́н я́блочного со́ка, пожа́луйста.|Cho tôi một ly nước ép táo.
Вку́сно|vúx-nơ|Ngon|Tasty / Delicious|Здесь о́чень вку́сно!|Ở đây rất ngon!
Хочу́ есть|kha-chú yêxt|Tôi đói|I'm hungry|Хочу́ есть, пойдём в столо́вую.|Tôi đói rồi, đi vào căng-tin thôi.
Хочу́ пить|kha-chú pít|Tôi khát|I'm thirsty|Хочу́ пить, да́йте воды́.|Tôi khát, làm ơn cho tôi nước.
Прия́тного аппети́та!|pri-yát-na-vơ a-pi-tí-ta|Chúc ngon miệng!|Enjoy your meal!|Прия́тного аппети́та, друзья́!|Chúc các bạn ngon miệng!
Ви́лка|ví-lka|Cái nĩa|Fork|Положи́те ви́лку сле́ва.|Hãy đặt nĩa ở bên trái.
Нож|nôsh|Con dao|Knife|Нож о́чень о́стрый.|Con dao rất sắc.
Таре́лка|ta-rél-ka|Cái đĩa|Plate|Чи́стая таре́лка, пожа́луйста.|Cho tôi cái đĩa sạch.
Ча́шка|chásh-ka|Cái tách|Cup|Ча́шка ко́фе стои́т на столе́.|Tách cà phê đặt trên bàn.
Стака́н|xta-kán|Cái cốc|Glass|Стака́н воды́, пожа́луйста.|Cho tôi một cốc nước.
"""))

DECKS_RAW.append(("14. Mua sắm & Tiền bạc (Покупки и деньги)", "A1", """
Це́на|tsê-na|Giá cả|Price|Кака́я це́на у э́той су́мки?|Chiếc túi này giá bao nhiêu?
Рубль|rúp|Đồng rúp|Ruble|Э́то сто́ит три́ста рубле́й.|Cái này giá ba trăm rúp.
Копе́йка|ka-pyếi-ka|Kopek (xu)|Kopeck|У меня́ нет ни копе́йки.|Tôi không còn một kopek nào.
Де́ньги|đên-gi|Tiền|Money|У меня́ ма́ло де́нег.|Tôi có ít tiền.
Нали́чные|na-lí-chnư-yê|Tiền mặt|Cash|Плати́те нали́чными и́ли ка́ртой?|Bạn trả tiền mặt hay bằng thẻ?
Ка́рта|kár-ta|Thẻ ngân hàng|Bank card|Мо́жно плати́ть ка́ртой?|Có thể trả bằng thẻ không?
Сда́ча|xđá-cha|Tiền thừa|Change|Вот ва́ша сда́ча.|Đây là tiền thừa của bạn.
Кошелёк|ka-shi-lyók|Cái ví|Wallet|Я забы́л кошелёк до́ма.|Tôi để quên ví ở nhà.
Ски́дка|xkít-ka|Giảm giá|Discount|У вас есть ски́дка для студе́нтов?|Quán có giảm giá cho sinh viên không?
Распрода́жа|ra-xpra-đá-zha|Đợt xả hàng giảm giá|Sale|В январе́ нача́лась распрода́жа.|Tháng Một đợt giảm giá bắt đầu.
Дорого́й|đa-ra-gôi|Đắt|Expensive|Э́тот телефо́н сли́шком дорого́й.|Chiếc điện thoại này đắt quá.
Дешёвый|đi-shố-vưi|Rẻ|Cheap|Здесь проду́кты дешёвые.|Ở đây thực phẩm rẻ.
Сто́ить|xtô-it|Có giá / đáng giá|To cost|Ско́лько сто́ит биле́т?|Vé giá bao nhiêu?
Покупа́ть — купи́ть|pa-ku-pát — ku-pít|Mua (НСВ — СВ)|To buy|Я хочу́ купи́ть нау́шники.|Tôi muốn mua tai nghe.
Продава́ть — прода́ть|pra-đa-vát — pra-đát|Bán (НСВ — СВ)|To sell|Здесь продаю́т сувени́ры.|Ở đây bán đồ lưu niệm.
Плати́ть — заплати́ть|pla-tít — za-pla-tít|Trả tiền (НСВ — СВ)|To pay|Я плачу́ ка́ртой.|Tôi trả bằng thẻ.
Касси́р|ka-xír|Nhân viên thu ngân|Cashier|Касси́р дал мне чек.|Nhân viên thu ngân đưa tôi hóa đơn.
Продаве́ц|pra-đa-vyéts|Người bán hàng|Shop assistant|Продаве́ц помо́г мне вы́брать.|Người bán hàng đã giúp tôi chọn.
Покупа́тель|pa-ku-pá-tyêl|Người mua / khách hàng|Customer|Покупа́тели стоя́т в о́череди.|Khách hàng đang xếp hàng.
О́чередь|ô-chi-ryêt|Hàng người chờ|Queue|Здесь больша́я о́чередь.|Ở đây hàng chờ rất dài.
Разме́р|raz-mér|Cỡ / kích cỡ|Size|Како́й у вас разме́р?|Bạn mặc cỡ nào?
Приме́рить|pri-mê-rit|Mặc thử|To try on|Мо́жно приме́рить э́ту ку́ртку?|Tôi mặc thử chiếc áo khoác này được không?
Подходи́ть — подойти́|pat-kha-đít — pa-dai-tí|Vừa / hợp (НСВ — СВ)|To fit / suit|Э́та руба́шка мне подхо́дит.|Chiếc áo sơ mi này vừa với tôi.|A2
Возвра́т|vaz-vrát|Trả hàng / hoàn tiền|Return / Refund|Хочу́ сде́лать возвра́т това́ра.|Tôi muốn trả lại hàng.|A2
Гара́нтия|ga-rán-ti-ya|Bảo hành|Warranty|На телефо́н есть гара́нтия на год.|Điện thoại có bảo hành một năm.|A2
Ры́нок|rứ-nak|Chợ|Market|На ры́нке фру́кты свежи́е.|Ở chợ trái cây tươi.
Торгова́ться|tar-ga-vá-txa|Mặc cả|To haggle|На ры́нке мо́жно торгова́ться.|Ở chợ có thể mặc cả.|A2
Пода́рок|pa-đá-rak|Quà tặng|Gift|Я купи́л пода́рок дру́гу.|Tôi đã mua quà cho bạn.
Сувени́р|xu-vi-nír|Quà lưu niệm|Souvenir|Я купи́л сувени́р из Петербу́рга.|Tôi đã mua quà lưu niệm từ Sankt-Peterburg.
Ску́пой|xku-pôi|Keo kiệt|Stingy|Не будь ску́пым, угости́ нас!|Đừng keo kiệt, mời chúng tôi đi!|A2
"""))

DECKS_RAW.append(("15. Siêu thị & Thực phẩm (Продукты)", "A1", """
Проду́кты|pra-đúk-tư|Thực phẩm|Groceries|Я покупа́ю проду́кты в суперма́ркете.|Tôi mua thực phẩm ở siêu thị.
Молоко́|ma-la-kô|Sữa|Milk|Молоко́ стои́т в холоди́льнике.|Sữa để trong tủ lạnh.
Яйцо́ / я́йца|yi-tsô / yái-tsa|Trứng|Egg|Купи́ де́сять я́иц.|Mua mười quả trứng nhé.
Сыр|xưr|Phô mai|Cheese|Бутербро́д с сы́ром — мой за́втрак.|Bánh mì kẹp phô mai là bữa sáng của tôi.
Ма́сло|má-xla|Bơ / dầu ăn|Butter / Oil|Ма́сло лежи́т на столе́.|Bơ nằm trên bàn.
Са́хар|xá-khar|Đường|Sugar|Мне чай без са́хара.|Cho tôi trà không đường.
Пе́рец|pyê-ryêts|Hạt tiêu / ớt|Pepper|Доба́вьте немно́го пе́рца.|Hãy thêm một chút tiêu.
Мука́|mu-ká|Bột mì|Flour|Для блино́в нужна́ мука́.|Làm bánh blini cần bột mì.
Макаро́ны|ma-ka-rô-nư|Mì ống|Pasta|Макаро́ны с сы́ром — бы́строе блю́до.|Mì ống phô mai là món nấu nhanh.
Карто́шка|kar-tô-shka|Khoai tây|Potato|Карто́шка дешёвая и сы́тная.|Khoai tây rẻ và no bụng.
Помидо́р|pa-mi-đôr|Cà chua|Tomato|Помидо́ры сего́дня све́жие.|Hôm nay cà chua tươi.
Огуре́ц|a-gu-ryéts|Dưa chuột|Cucumber|Наре́жьте огуре́ц ломтика́ми.|Hãy thái dưa chuột thành từng lát.
Лук|luk|Hành tây|Onion|Лук на́до мелко́ наре́зать.|Hành tây cần thái nhỏ.
Морко́вь|mar-kôf|Cà rốt|Carrot|Морко́вь поле́зна для зре́ния.|Cà rốt tốt cho thị lực.
Капу́ста|ka-pú-xta|Bắp cải|Cabbage|Щи вару́т из капу́сты.|Súp shchi được nấu từ bắp cải.
Я́блоко|yá-bla-ka|Quả táo|Apple|Я ем я́блоко ка́ждое у́тро.|Mỗi sáng tôi ăn một quả táo.
Бана́н|ba-nán|Chuối|Banana|Бана́ны продаю́тся на вес.|Chuối bán theo cân.
Апельси́н|a-pyêl-xín|Cam|Orange|Апельси́ны бога́ты витами́нами.|Cam giàu vitamin.
Лимо́н|li-môn|Chanh vàng|Lemon|Чай с лимо́ном помога́ет при просту́де.|Trà chanh giúp khi bị cảm.
Виногра́д|vi-na-grát|Nho|Grapes|Виногра́д сла́дкий и со́чный.|Nho ngọt và mọng nước.
Клубни́ка|klub-ní-ka|Dâu tây|Strawberry|Клубни́ка продаётся ле́том.|Dâu tây bán vào mùa hè.
Колбаса́|kal-ba-xá|Xúc xích / giò (ăn nguội)|Sausage (cold cut)|Колбаса́ лежи́т в холоди́льнике.|Xúc xích để trong tủ lạnh.
Соси́ски|xa-xí-xki|Xúc xích (nấu chín)|Frankfurters|На у́жин я сварю́ соси́ски.|Bữa tối tôi sẽ luộc xúc xích.
Йо́гурт|yô-gurt|Sữa chua|Yogurt|Йо́гурт без са́хара поле́знее.|Sữa chua không đường tốt hơn.
Тво́рог|tvô-rak|Phô mai tươi (tvorog)|Cottage cheese|Тво́рог с я́годами — лёгкий за́втрак.|Tvorog với quả mọng là bữa sáng nhẹ.
Ке́фир|kyê-phir|Kefir (sữa chua uống)|Kefir|Ке́фир поле́зен для пищеваре́ния.|Kefir tốt cho tiêu hóa.
Шокола́д|sha-ka-lát|Sô-cô-la|Chocolate|Я люблю́ го́рький шокола́д.|Tôi thích sô-cô-la đắng.
Пече́нье|pi-chế-nhi-yê|Bánh quy|Cookies|К ча́ю — пече́нье.|Uống trà kèm bánh quy.
Моро́женое|ma-rô-zhi-na-yê|Kem|Ice cream|Моро́женое та́ет на со́лнце.|Kem tan chảy dưới nắng.
Мёд|myốt|Mật ong|Honey|Мёд поле́зен при ка́шле.|Mật ong tốt khi bị ho.
Оре́хи|a-rế-khi|Các loại hạt|Nuts|Оре́хи — поле́зный переку́с.|Các loại hạt là món ăn vặt bổ dưỡng.
Срок го́дности|xrôk gôđ-nax-ti|Hạn sử dụng|Expiry date|Прове́рьте срок го́дности.|Hãy kiểm tra hạn sử dụng.|A2
Све́жий|xvyế-zhi|Tươi / mới|Fresh|Хлеб ещё све́жий.|Bánh mì vẫn còn tươi.
Взве́сить|vzvyế-xit|Cân (hàng)|To weigh|Взве́сьте, пожа́луйста, килогра́мм я́блок.|Làm ơn cân giúp tôi một ký táo.|A2
"""))

DECKS_RAW.append(("16. Giao thông & Metro (Транспорт и метро)", "A1", """
Тра́нспорт|trán-xpart|Giao thông / phương tiện|Transport|Обще́ственный тра́нспорт удо́бен.|Giao thông công cộng rất tiện.
Тролле́йбус|tra-lyếi-bux|Xe điện bánh hơi|Trolleybus|Тролле́йбус хо́дит по це́нтру.|Xe trolleybus chạy trong trung tâm.
Трамва́й|tram-vái|Xe điện (tram)|Tram|Трамва́й идёт до вокза́ла.|Xe điện đi đến nhà ga.
Маршру́тка|mar-shrút-ka|Xe buýt nhỏ (marshrutka)|Minibus taxi|Маршру́тка быстре́е авто́буса.|Xe marshrutka nhanh hơn xe buýt.
Такси́|tak-xí|Taxi|Taxi|Вы́зови такси́ к обща́ге.|Hãy gọi taxi đến ký túc xá.
По́езд|pô-yêxt|Tàu hỏa|Train|По́езд отправля́ется в де́вять.|Tàu hỏa khởi hành lúc chín giờ.
Вокза́л|vak-zál|Nhà ga|Railway station|Встре́тимся на вокза́ле.|Hẹn gặp nhau ở nhà ga.
Самолёт|xa-ma-lyốt|Máy bay|Plane|Самолёт вылета́ет в семь утра́.|Máy bay cất cánh lúc bảy giờ sáng.
Аэропо́рт|a-ê-ra-pốrt|Sân bay|Airport|Аэропо́рт далеко́ от це́нтра.|Sân bay xa trung tâm.
Биле́т|bi-lyét|Vé|Ticket|Где мо́жно купи́ть биле́т?|Mua vé ở đâu được?
Проездно́й|pra-yêzđ-nôi|Thẻ đi lại / vé tháng|Travel pass|Мне ну́жен проездно́й на ме́сяц.|Tôi cần thẻ đi lại một tháng.
Заде́ржка|za-đếrzh-ka|Sự chậm trễ|Delay|Из-за тума́на нача́лась заде́ржка ре́йса.|Vì sương mù mà chuyến bay bị chậm.|A2
Переса́дка|pi-ri-xát-ka|Chuyển tuyến|Transfer|У нас переса́дка на «Пло́щади Восста́ния».|Chúng ta đổi tuyến ở ga «Ploshchad Vosstaniya».|A2
Ли́ния|lí-ni-ya|Tuyến (tàu điện ngầm)|Line|Зелёная ли́ния идёт к университе́ту.|Tuyến màu xanh lá đi đến trường đại học.
Ста́нция|xtán-tsi-ya|Ga / trạm|Station|Сле́дующая ста́нция — «Гости́ный двор».|Ga tiếp theo là «Gostiny Dvor».
Вход|vkhôt|Lối vào|Entrance|Вход со двора́.|Lối vào từ sân trong.
Вы́ход|vứ-khat|Lối ra|Exit|Вы́ход в го́род — нале́во.|Lối ra thành phố ở bên trái.
Эскала́тор|ê-xka-lá-tar|Thang cuốn|Escalator|На эскала́торе сто́йте спра́ва.|Trên thang cuốn hãy đứng bên phải.
Турнике́т|tur-ni-kyét|Cổng soát vé|Turnstile|Прило́жите ка́рту к турнике́ту.|Hãy áp thẻ vào cổng soát vé.|A2
Пассажи́р|pa-xa-zhír|Hành khách|Passenger|Пассажи́ры выхо́дят на э́той ста́нции.|Hành khách xuống ở ga này.
Води́тель|va-đí-tyêl|Tài xế|Driver|Води́тель останови́л авто́бус.|Tài xế đã dừng xe buýt.
Выходи́ть — вы́йти|vư-kha-đít — vứi-ti|Đi ra / xuống xe (НСВ — СВ)|To get off / go out|Вы сейча́с выхо́дите?|Bạn xuống xe bây giờ không?
Опа́здывать — опозда́ть|a-pá-zđư-vat — a-paz-đát|Đến trễ (НСВ — СВ)|To be late|Я опозда́л на пе́рвую па́ру.|Tôi đã trễ tiết học đầu tiên.
Успева́ть — успе́ть|u-xpi-vát — u-xpyét|Kịp giờ (НСВ — СВ)|To make it in time|Мы ещё успе́ем на по́езд.|Chúng ta vẫn kịp chuyến tàu.|A2
Е́хать — пое́хать|yê-khat — pa-yê-khat|Đi bằng phương tiện (НСВ — СВ)|To go (by vehicle)|Я е́ду в университе́т на метро́.|Tôi đi đến trường bằng tàu điện ngầm.
Идти́ — пойти́|it-tí — pai-tí|Đi bộ (НСВ — СВ)|To go on foot|Я иду́ на остано́вку.|Tôi đang đi ra trạm xe.
Пешко́м|pish-kôm|Đi bộ (trạng từ)|On foot|До университе́та де́сять мину́т пешко́м.|Đến trường mất mười phút đi bộ.
Про́бка|prôp-ka|Kẹt xe|Traffic jam|В пя́тницу всегда́ больши́е про́бки.|Thứ Sáu luôn kẹt xe nặng.
Велосипе́д|vi-la-xi-pyét|Xe đạp|Bicycle|Я е́зжу на велосипе́де.|Tôi đi xe đạp.
Самока́т|xa-ma-kát|Xe scooter|Scooter|Электросамока́ты мо́жно взять напрока́т.|Có thể thuê xe scooter điện.|A2
Парко́вка|par-kôf-ka|Bãi đỗ xe|Parking|Здесь пла́тная парко́вка.|Ở đây là bãi đỗ xe có phí.
Светофо́р|xvi-ta-phôr|Đèn giao thông|Traffic light|Мы перехо́дим доро́гу на зелёный свет.|Chúng tôi sang đường khi đèn xanh.|A2
Тротуа́р|tra-tu-ár|Vỉa hè|Sidewalk|Иди́те по тротуа́ру.|Hãy đi trên vỉa hè.|A2
Пешехо́дный перехо́д|pi-shi-khôđ-nưi pi-ri-khôt|Vạch qua đường|Pedestrian crossing|Переходи́те то́лько по пешехо́дному перехо́ду.|Chỉ sang đường ở vạch dành cho người đi bộ.|A2
"""))

DECKS_RAW.append(("17. Sức khỏe & Nhà thuốc (Здоровье и аптека)", "A2", """
Здоро́вье|zđa-rô-vi-yê|Sức khỏe|Health|Береги́ здоро́вье!|Giữ gìn sức khỏe nhé!|A1
Врач|vrach|Bác sĩ|Doctor|Мне ну́жно к врачу́.|Tôi cần đi khám bác sĩ.|A1
Поликли́ника|pa-li-klí-ni-ka|Phòng khám đa khoa|Clinic|Студе́нты прикрепля́ются к поликли́нике.|Sinh viên đăng ký vào một phòng khám.
Больни́ца|bal-ní-tsa|Bệnh viện|Hospital|Больно́го отвезли́ в больни́цу.|Bệnh nhân được đưa vào bệnh viện.|A1
Апте́ка|ap-tyê-ka|Hiệu thuốc|Pharmacy|Апте́ка рабо́тает кру́глосуточно.|Hiệu thuốc mở cửa 24 giờ.|A1
Лека́рство|li-kárx-tva|Thuốc|Medicine|Принима́йте лека́рство три ра́за в день.|Hãy uống thuốc ba lần một ngày.
Табле́тка|tab-lyêt-ka|Viên thuốc|Pill|Одна́ табле́тка по́сле еды́.|Một viên sau bữa ăn.
Реце́пт|ri-tsépt|Đơn thuốc|Prescription|Э́то лека́рство отпуска́ется по реце́пту.|Thuốc này chỉ bán theo đơn.
Температу́ра|tim-pi-ra-tú-ra|Nhiệt độ / sốt|Temperature / Fever|У меня́ высо́кая температу́ра.|Tôi bị sốt cao.|A1
Боле́ть|ba-lyét|Bị ốm|To be ill|Я боле́ю уже́ три дня.|Tôi đã ốm ba ngày rồi.
Боли́т|ba-lít|Đau (chỗ nào đó)|It hurts|У меня́ боли́т спина́.|Tôi bị đau lưng.|A1
Просту́да|pra-xtú-đa|Cảm lạnh|Cold|У меня́ просту́да и ка́шель.|Tôi bị cảm lạnh và ho.
Ка́шель|ká-shyêl|Ho|Cough|Ка́шель не проходи́т уже́ неде́лю.|Cơn ho đã kéo dài cả tuần rồi.
На́сморк|ná-xmark|Sổ mũi|Runny nose|У ребёнка на́сморк.|Đứa trẻ bị sổ mũi.
Грипп|grip|Cúm|Flu|В го́роде эпиде́мия гри́ппа.|Thành phố đang có dịch cúm.
Го́рло|gôr-la|Họng|Throat|Го́рло боли́т, тру́дно глота́ть.|Họng đau, khó nuốt.|A1
Ана́лиз|a-ná-lix|Xét nghiệm|Test (lab)|Врач назна́чил ана́лиз кро́ви.|Bác sĩ chỉ định xét nghiệm máu.
Приём|pri-yốm|Buổi khám / lịch hẹn|Appointment|Я записа́лся на приём к врачу́.|Tôi đã đăng ký lịch khám bác sĩ.
Запи́сываться — записа́ться|za-pí-xư-va-txa — za-pi-xá-txa|Đăng ký / đặt lịch (НСВ — СВ)|To make an appointment|Как записа́ться к терапе́вту?|Đăng ký khám bác sĩ nội khoa như thế nào?
Пласты́рь|plax-tứr|Băng dán cá nhân|Plaster|Накле́йте пласты́рь на ра́ну.|Hãy dán băng cá nhân lên vết thương.
Аллерги́я|a-lir-gí-ya|Dị ứng|Allergy|У меня́ аллерги́я на оре́хи.|Tôi bị dị ứng với các loại hạt.
Бинт|bint|Băng gạc|Bandage|Ну́жны бинт и йод.|Cần băng gạc và iốt.
Витами́н|vi-ta-mín|Vitamin|Vitamin|Зимо́й поле́зно принима́ть витами́ны.|Mùa đông nên uống vitamin.
Уко́л|u-kôl|Mũi tiêm|Injection|Мне сде́лали уко́л.|Tôi đã được tiêm một mũi.
Пульс|pulx|Mạch|Pulse|Медсестра́ проверя́ет пульс.|Y tá đang kiểm tra mạch.
Больни́чный|bal-nít-chnưi|Giấy nghỉ ốm|Sick leave|Врач вы́дал больни́чный на три дня.|Bác sĩ đã cấp giấy nghỉ ốm ba ngày.
Выздора́вливать — вы́здороветь|vưz-đa-ra-vlí-vat — vứz-đa-ra-vyêt|Khỏi bệnh (НСВ — СВ)|To recover|Выздора́вливай ско́рее!|Mau khỏe lại nhé!
Лечи́ться — вы́лечиться|li-chít-txa — vứ-li-chi-txa|Điều trị / chữa bệnh (НСВ — СВ)|To get treated|Он лечи́тся в больни́це.|Anh ấy đang điều trị trong bệnh viện.
Дежу́рный врач|đi-zhúr-nưi vrach|Bác sĩ trực|Doctor on duty|Дежу́рный врач принима́ет до ве́чера.|Bác sĩ trực khám đến chiều tối.|B1
Ско́рая по́мощь|xkô-ra-ya pô-mash|Cấp cứu|Ambulance|Вы́зовите ско́рую по́мощь!|Hãy gọi cấp cứu!|A1
Здоро́вый|zđa-rô-vưi|Khỏe mạnh|Healthy|Спорт де́лает челове́ка здоро́вым.|Thể thao giúp con người khỏe mạnh.|A1
Больно́й|bal-nôi|Bị ốm / người bệnh|Sick|Сестра́ больна́ и лежи́т до́ма.|Em gái bị ốm và đang nằm ở nhà.|A1
Отдыха́ть — отдохну́ть|at-đư-khát — at-đakh-nút|Nghỉ ngơi (НСВ — СВ)|To rest|Вам ну́жно отдохну́ть.|Bạn cần nghỉ ngơi.|A1
"""))

DECKS_RAW.append(("18. Thời tiết & Mùa (Погода и времена года)", "A1", """
Пого́да|pa-gô-đa|Thời tiết|Weather|Кака́я сего́дня пого́да?|Hôm nay thời tiết thế nào?
Хо́лодно|khô-lơđ-nơ|Lạnh|Cold|Зимо́й в Петербу́рге о́чень хо́лодно.|Mùa đông ở Sankt-Peterburg rất lạnh.
Тепло́|tip-lô|Ấm|Warm|Сего́дня тепло́ и со́лнечно.|Hôm nay trời ấm và nắng.
Жа́рко|zhár-ka|Nóng|Hot|Ле́том во Вьетна́ме жа́рко.|Mùa hè ở Việt Nam nóng.
Прохла́дно|pra-khlát-na|Mát mẻ|Cool|Ве́чером ста́ло прохла́дно.|Buổi tối trời trở nên mát mẻ.
Со́лнце|xôn-tsê|Mặt trời|Sun|Со́лнце свети́т я́рко.|Mặt trời chiếu sáng rực rỡ.
Со́лнечно|xôn-chnơ|Trời nắng|Sunny|Сего́дня со́лнечно, идём гуля́ть.|Hôm nay trời nắng, mình đi dạo nhé.
О́блачно|ôb-lach-nơ|Nhiều mây|Cloudy|За́втра бу́дет о́блачно.|Ngày mai trời nhiều mây.
Я́сный|yá-xnưi|Quang đãng|Clear|Я́сный день, но хо́лодно.|Ngày trời quang nhưng lạnh.
Не́бо|nyê-ba|Bầu trời|Sky|Не́бо сего́дня голубо́е.|Hôm nay bầu trời xanh.
О́блако|ô-bla-ka|Đám mây|Cloud|На не́бе нет ни одного́ о́блака.|Trên trời không một gợn mây.
Дождь|đôzht|Mưa|Rain|За окно́м идёт дождь.|Ngoài cửa sổ trời đang mưa.
Снег|xnyék|Tuyết|Snow|Но́чью пошёл снег.|Ban đêm tuyết bắt đầu rơi.
Ве́тер|vyê-tyêr|Gió|Wind|Сего́дня си́льный ве́тер.|Hôm nay gió mạnh.
Тума́н|tu-mán|Sương mù|Fog|У́тром был густо́й тума́н.|Buổi sáng sương mù dày đặc.
Гро́за|grô-za|Giông bão|Thunderstorm|Ве́чером бу́дет гро́за.|Tối nay sẽ có giông.
Моро́з|ma-rôx|Giá rét|Frost|На у́лице моро́з.|Ngoài trời giá rét.
Лёд|lyốt|Băng|Ice|На реке́ то́нкий лёд.|Trên sông có lớp băng mỏng.
Гра́дус|grá-đus|Độ (nhiệt độ)|Degree|Сего́дня ми́нус пять гра́дусов.|Hôm nay âm năm độ.
Зо́нтик|zôn-tik|Cái ô|Umbrella|Возьми́ зо́нтик, бу́дет дождь.|Mang ô theo đi, trời sẽ mưa.
Времена́ го́да|vri-mi-ná gô-đa|Các mùa trong năm|Seasons|Четы́ре времена́ го́да в Росси́и.|Nước Nga có bốn mùa.
Весна́|vi-xná|Mùa xuân|Spring|Весно́й всё цветёт.|Mùa xuân mọi thứ đều nở hoa.
Ле́то|lyê-ta|Mùa hè|Summer|Ле́то я провожу́ до́ма.|Mùa hè tôi ở nhà.
О́сень|ô-xyên|Mùa thu|Autumn|О́сенью иду́т дожди́.|Mùa thu hay có mưa.
Зима́|zi-má|Mùa đông|Winter|Зима́ в Росси́и дли́нная.|Mùa đông ở Nga dài.
Дуть|dút|Thổi (gió)|To blow|Ве́тер ду́ет с мо́ря.|Gió thổi từ biển vào.|A2
Та́ять|tá-yat|Tan chảy|To melt|Снег та́ет весно́й.|Tuyết tan vào mùa xuân.|A2
Замерза́ть — замёрзнуть|za-mir-zát — za-myốrz-nut|Đóng băng / lạnh cóng (НСВ — СВ)|To freeze|Река́ замерза́ет в декабре́.|Sông đóng băng vào tháng Mười Hai.|A2
Одева́ться — оде́ться|a-đi-vá-txa — a-đyê-txa|Mặc quần áo (НСВ — СВ)|To get dressed|Одева́йся тепле́е!|Mặc ấm hơn đi!
Прогно́з пого́ды|prag-nôx pa-gô-đư|Dự báo thời tiết|Weather forecast|Посмотри́ прогно́з пого́ды на неде́лю.|Xem dự báo thời tiết cả tuần đi.|A2
Мо́крый|mô-kruy|Ướt|Wet|У меня́ мо́крые носки́.|Tất của tôi bị ướt.
Сухо́й|xu-khôi|Khô|Dry|Сего́дня су́хо и я́сно.|Hôm nay trời khô ráo và quang đãng.
"""))

DECKS_RAW.append(("19. Ngân hàng & Bưu điện (Банк и почта)", "A2", """
Банк|bank|Ngân hàng|Bank|Банк рабо́тает с девяти́ до шести́.|Ngân hàng làm việc từ chín đến sáu giờ.|A1
Банкома́т|ban-ka-mát|Máy ATM|ATM|Где бли́жайший банкома́т?|Máy ATM gần nhất ở đâu?|A1
Банко́вский счёт|ban-kôf-xki shốt|Tài khoản ngân hàng|Bank account|Я откры́л банко́вский счёт.|Tôi đã mở tài khoản ngân hàng.
Перево́д|pi-ri-vôt|Chuyển khoản / tiền chuyển|Transfer|Роди́тели сде́лали перево́д на мою́ ка́рту.|Bố mẹ đã chuyển tiền vào thẻ của tôi.
Снима́ть де́ньги|xni-mát đên-gi|Rút tiền|To withdraw cash|Я сниму́ нали́чные в банкома́те.|Tôi sẽ rút tiền mặt ở máy ATM.
Пополни́ть|pa-pal-nít|Nạp tiền / bổ sung|To top up|Пополни́те счёт телефо́на.|Hãy nạp tiền vào điện thoại.
Пин-код|pin-kôt|Mã PIN|PIN code|Введи́те пин-код ка́рты.|Hãy nhập mã PIN của thẻ.
Паро́ль|pa-rôl|Mật khẩu|Password|Не говори́ никому́ свой паро́ль.|Đừng nói mật khẩu của bạn cho ai.
Курс валю́т|kurs va-lyút|Tỷ giá ngoại tệ|Exchange rate|Како́й сего́дня курс до́ллара?|Hôm nay tỷ giá đô la là bao nhiêu?
Обме́н валю́ты|ab-myên va-lyú-tư|Đổi ngoại tệ|Currency exchange|Пункт обме́на валю́ты у вокза́ла.|Điểm đổi ngoại tệ ở gần nhà ga.
До́ллар|đô-lar|Đô la|Dollar|Сто до́лларов — э́то мно́го?|Một trăm đô la có nhiều không?
Е́вро|yê-vra|Euro|Euro|Биле́т стои́т де́сять е́вро.|Vé giá mười euro.
Юа́нь|yu-án|Nhân dân tệ|Yuan|Здесь принима́ют юа́ни.|Ở đây nhận nhân dân tệ.
Зарпла́та|zar-plá-ta|Lương|Salary|Зарпла́та прихо́дит пятна́дцатого числа́.|Lương về vào ngày mười lăm.
Стипе́ндия|xti-pên-đi-ya|Học bổng|Scholarship|Стипе́ндия перечисля́ется на ка́рту.|Học bổng được chuyển vào thẻ.
Платёж|pla-tyốsh|Khoản thanh toán|Payment|Платёж прошёл успе́шно.|Khoản thanh toán đã thành công.
Вклад|vklat|Tiền gửi tiết kiệm|Deposit|Я положи́л де́ньги на вклад.|Tôi đã gửi tiền vào tài khoản tiết kiệm.|B1
Пла́та за обуче́ние|plá-ta za a-bu-chyế-ni-yê|Học phí|Tuition fee|Пла́та за обуче́ние — в нача́ле семе́стра.|Học phí đóng vào đầu học kỳ.
Долг|đôlk|Khoản nợ|Debt|У меня́ нет долго́в.|Tôi không có nợ.
Занима́ть — заня́ть|za-ni-mát — za-niát|Vay / mượn tạm (НСВ — СВ)|To borrow|Мо́жно заня́ть у тебя́ сто рубле́й?|Cho tôi mượn một trăm rúp được không?
Креди́т|kri-đít|Khoản vay / tín dụng|Loan / Credit|Студе́нты ре́дко беру́т креди́т.|Sinh viên hiếm khi vay tiền ngân hàng.|B1
Коми́ссия|ka-mí-xi-ya|Phí dịch vụ|Fee / Commission|Банк берёт коми́ссию за перево́д.|Ngân hàng thu phí khi chuyển khoản.|B1
Реквизи́ты|ri-kvi-zí-tư|Thông tin tài khoản|Bank details|Пришли́ мне реквизи́ты ка́рты.|Gửi cho tôi thông tin thẻ nhé.|B1
По́чта|pôch-ta|Bưu điện|Post office|По́чта открыва́ется в во́семь.|Bưu điện mở cửa lúc tám giờ.|A1
Письмо́|pi-xmô|Lá thư|Letter|Я получи́л письмо́ из до́ма.|Tôi nhận được thư từ nhà.|A1
Откры́тка|at-krứt-ka|Bưu thiếp|Postcard|Отпра́вь откры́тку роди́телям.|Gửi bưu thiếp cho bố mẹ nhé.
Посы́лка|pa-xứl-ka|Bưu kiện|Parcel|Мне пришла́ посы́лка из Вьетна́ма.|Tôi nhận được bưu kiện từ Việt Nam.
Конве́рт|kan-vyért|Phong bì|Envelope|Купи́ конве́рт и ма́рку.|Mua phong bì và tem nhé.
Ма́рка|már-ka|Con tem|Stamp|Ско́лько сто́ит ма́рка за грани́цу?|Tem gửi ra nước ngoài giá bao nhiêu?
А́дрес|á-đrix|Địa chỉ|Address|Напиши́те а́дрес разбо́рчиво.|Hãy viết địa chỉ cho rõ ràng.|A1
И́ндекс|ín-đêks|Mã bưu chính|Postal code|И́ндекс по́чты — шесть цифр.|Mã bưu chính gồm sáu chữ số.
Отправля́ть — отпра́вить|at-prav-lyát — at-prá-vit|Gửi (НСВ — СВ)|To send|Я отпра́влю посы́лку за́втра.|Ngày mai tôi sẽ gửi bưu kiện.
Забира́ть — забра́ть|za-bi-rát — zab-rát|Đến lấy / nhận về (НСВ — СВ)|To pick up|Я забе́ру посы́лку в пя́тницу.|Thứ Sáu tôi sẽ đến lấy bưu kiện.
"""))

DECKS_RAW.append(("20. Nhà ở & Đồ dùng (Жильё и быт)", "A1", """
Кварти́ра|kvar-tí-ra|Căn hộ|Apartment|Мы снима́ем кварти́ру вдвоём.|Hai chúng tôi thuê chung một căn hộ.
Спа́льня|xpál-nhya|Phòng ngủ|Bedroom|В спа́льне стои́т шкаф.|Trong phòng ngủ có một cái tủ quần áo.
Дом|đôm|Ngôi nhà / tòa nhà|House / Building|Наш дом недалеко́ от метро́.|Nhà chúng tôi gần tàu điện ngầm.
Подъе́зд|pad-yêxt|Lối vào chung cư|Entrance (of a block)|Наш подъе́зд закрыва́ется на код.|Lối vào chung cư của chúng tôi khóa bằng mã.|A2
Ле́стница|lyếx-ni-tsa|Cầu thang|Stairs|Ле́стница нахо́дится спра́ва.|Cầu thang ở bên phải.
Лифт|lift|Thang máy|Elevator|Лифт не рабо́тает.|Thang máy không hoạt động.
Дверь|đvyêr|Cửa ra vào|Door|Закро́йте дверь, пожа́луйста.|Làm ơn đóng cửa lại.
Окно́|ak-nô|Cửa sổ|Window|Откро́й окно́, ду́шно.|Mở cửa sổ ra đi, ngột ngạt quá.
Стена́|xtyi-ná|Bức tường|Wall|На стене́ виси́т ка́рта ми́ра.|Trên tường treo bản đồ thế giới.
Пол|pôl|Sàn nhà|Floor (ground)|На полу́ лежи́т ковёр.|Trên sàn có tấm thảm.
Потоло́к|pa-ta-lôk|Trần nhà|Ceiling|Потоло́к о́чень высо́кий.|Trần nhà rất cao.
Крова́ть|kra-vát|Giường|Bed|Моя́ крова́ть у окна́.|Giường của tôi ở cạnh cửa sổ.
Поду́шка|pa-đúsh-ka|Cái gối|Pillow|Мне ну́жна ещё одна́ поду́шка.|Tôi cần thêm một cái gối nữa.
Одея́ло|a-đi-yá-la|Chăn|Blanket|Но́чью хо́лодно, возьми́ одея́ло.|Ban đêm lạnh, lấy thêm chăn đi.
Стол|xtôl|Cái bàn|Table|Стол стои́т у окна́.|Cái bàn đặt cạnh cửa sổ.
Стул|xtul|Cái ghế|Chair|Принеси́ ещё оди́н стул.|Mang thêm một cái ghế nữa nhé.
Шкаф|shkáf|Tủ quần áo|Wardrobe|Оде́жда виси́т в шкафу́.|Quần áo treo trong tủ.
По́лка|pôl-ka|Cái kệ|Shelf|Кни́ги стоя́т на по́лке.|Sách đặt trên kệ.
Микроволно́вка|mik-ra-val-nôf-ka|Lò vi sóng|Microwave|Разогре́й суп в микроволно́вке.|Hãy hâm súp trong lò vi sóng.
Плита́|pli-tá|Bếp nấu|Stove|Вы́ключи плиту́, пожа́луйста.|Làm ơn tắt bếp đi.
Ча́йник|chái-nik|Ấm đun nước|Kettle|Ча́йник уже́ закипа́ет.|Ấm nước sắp sôi rồi.
Сковорода́|xka-va-ra-đá|Cái chảo|Frying pan|Пожа́рь я́йца на сковороде́.|Hãy rán trứng trên chảo.
Ва́нная|ván-na-ya|Phòng tắm|Bathroom|Ва́нная свобо́дна?|Phòng tắm có trống không?
Туале́т|tu-a-lyét|Nhà vệ sinh|Toilet|Где туале́т?|Nhà vệ sinh ở đâu?
Душ|dush|Vòi sen / tắm|Shower|Я принима́ю душ ка́ждое у́тро.|Sáng nào tôi cũng tắm.
Полоте́нце|pa-la-tyến-tsê|Khăn tắm|Towel|Возьми́ чи́стое полоте́нце.|Lấy khăn sạch mà dùng.
Мы́ло|mứ-la|Xà phòng|Soap|Купи́ мы́ло и шампу́нь.|Mua xà phòng và dầu gội nhé.
Стира́льная маши́на|xti-rál-na-ya ma-shí-na|Máy giặt|Washing machine|Стира́льная маши́на в подва́ле.|Máy giặt ở dưới tầng hầm.
Кастрю́ля|ka-xtryú-lya|Cái nồi|Pot|Свари́ суп в большо́й кастрю́ле.|Nấu súp trong cái nồi lớn nhé.
Замо́к|za-môk|Ổ khóa|Lock|Замо́к сло́мался.|Ổ khóa bị hỏng.
Ла́мпа|lám-pa|Cái đèn|Lamp|Включи́ ла́мпу, здесь темно́.|Bật đèn lên, ở đây tối quá.
Розе́тка|ra-zyét-ka|Ổ cắm điện|Socket|Где здесь розе́тка для телефо́на?|Ở đây có ổ cắm để sạc điện thoại không?
Заря́дка|za-ryát-ka|Bộ sạc|Charger|У тебя́ есть заря́дка?|Bạn có sạc không?
Сосе́д|xa-xyét|Hàng xóm / bạn cùng phòng|Neighbor / Roommate|Мой сосе́д о́чень ти́хий.|Bạn cùng phòng của tôi rất yên tĩnh.
Аре́нда|a-ryên-đa|Tiền thuê nhà|Rent|Аре́нда включа́ет коммуна́льные услу́ги.|Tiền thuê đã bao gồm các khoản dịch vụ.|A2
Убира́ться — убра́ться|u-bi-rát-txa — ub-rát-txa|Dọn dẹp (НСВ — СВ)|To tidy up|Сего́дня моя́ о́чередь убира́ться.|Hôm nay đến lượt tôi dọn dẹp.|A2
"""))

DECKS_RAW.append(("21. Quần áo & Phụ kiện (Одежда и аксессуары)", "A1", """
Оде́жда|a-đyêzh-đa|Quần áo (nói chung)|Clothes|Мне нужна́ тёплая оде́жда.|Tôi cần quần áo ấm.
Футбо́лка|fud-bôl-ka|Áo phông|T-shirt|Ле́том я хожу́ в футбо́лке.|Mùa hè tôi hay mặc áo phông.
Руба́шка|ru-básh-ka|Áo sơ mi|Shirt|Бе́лая руба́шка подхо́дит к костю́му.|Áo sơ mi trắng hợp với bộ vest.
Сви́тер|xvi-tyêr|Áo len|Sweater|В э́том сви́тере о́чень тепло́.|Mặc áo len này rất ấm.
Ку́ртка|kúrt-ka|Áo khoác ngắn|Jacket|Наде́нь ку́ртку, на у́лице ве́тер.|Mặc áo khoác vào, ngoài trời có gió.
Пальто́|pal-tô|Áo khoác dài|Coat|Зимо́й я ношу́ тёплое пальто́.|Mùa đông tôi mặc áo khoác dài ấm.
Шу́ба|shú-ba|Áo lông|Fur coat|В моро́з нужна́ шу́ба.|Trời giá rét cần có áo lông.
Брю́ки|bryú-ki|Quần dài|Trousers|Э́ти брю́ки мне широки́.|Chiếc quần này rộng với tôi.
Джи́нсы|đzhín-xư|Quần jeans|Jeans|Я люблю́ джи́нсы и кроссо́вки.|Tôi thích quần jeans và giày thể thao.
Ю́бка|yúp-ka|Váy ngắn / chân váy|Skirt|Ю́бка до коле́на.|Chân váy dài đến đầu gối.
Пла́тье|plát-yê|Váy liền|Dress|На ве́чер она́ наде́ла кра́сное пла́тье.|Buổi tối cô ấy mặc chiếc váy đỏ.
Костю́м|ka-xtyúm|Bộ vest|Suit|Для экза́мена я наде́ну костю́м.|Đi thi tôi sẽ mặc vest.
Носки́|nax-kí|Tất|Socks|Купи́ три па́ры носко́в.|Mua ba đôi tất nhé.
Боти́нки|ba-tín-ki|Giày bốt / giày cổ cao|Boots|Зимо́й нужны́ тёплые боти́нки.|Mùa đông cần giày ấm.
Кроссо́вки|kra-xôf-ki|Giày thể thao|Sneakers|Я бе́гаю в кроссо́вках.|Tôi chạy bộ bằng giày thể thao.
Та́почки|tá-pach-ki|Dép đi trong nhà|Slippers|В общежи́тии я хожу́ в та́почках.|Ở ký túc xá tôi đi dép trong nhà.
Ша́пка|shap-ka|Mũ len|Hat|Я купи́л тёплую ша́пку на ры́нке.|Tôi mua một chiếc mũ len ấm ở chợ.
Шарф|sharf|Khăn quàng cổ|Scarf|Шарф гре́ет го́рло.|Khăn quàng giữ ấm cho cổ họng.
Перча́тки|pir-chát-ki|Găng tay|Gloves|Я потеря́л одну́ перча́тку.|Tôi làm mất một chiếc găng tay.
Су́мка|xúm-ka|Cái túi|Bag|В су́мке — ноутбу́к и кни́ги.|Trong túi có laptop và sách.
Рюкза́к|ryuk-zák|Ba lô|Backpack|Мой рюкза́к о́чень тяжёлый.|Ba lô của tôi rất nặng.
Очки́|ach-kí|Kính mắt|Glasses|Я не ви́жу без очко́в.|Tôi không nhìn thấy gì nếu không có kính.
Часы́|chi-xứ|Đồng hồ|Watch / Clock|Кото́рый час на твои́х часа́х?|Đồng hồ của bạn chỉ mấy giờ?
Реме́нь|ri-myénh|Thắt lưng|Belt|Мне ну́жен но́вый реме́нь.|Tôi cần một chiếc thắt lưng mới.|A2
Бельё|bi-lyô|Đồ lót / ga giường|Underwear / Linen|Смени́ посте́льное бельё.|Hãy thay ga giường đi.|A2
Мо́дный|môđ-nưi|Hợp thời trang|Fashionable|Э́та ку́ртка о́чень мо́дная.|Chiếc áo khoác này rất hợp thời trang.
Краси́вый|kra-xí-vưi|Đẹp|Beautiful|У тебя́ краси́вое пла́тье.|Bạn có chiếc váy đẹp quá.
Удо́бный|u-đôb-nưi|Thoải mái / tiện|Comfortable|Э́ти боти́нки о́чень удо́бные.|Đôi giày này rất thoải mái.
У́зкий|úz-ki|Chật / hẹp|Tight / Narrow|Э́ти боти́нки мне у́зкие.|Đôi giày này chật với tôi.
Надева́ть — наде́ть|na-đi-vát — na-đyét|Mặc / đội / đeo vào (НСВ — СВ)|To put on|Наде́нь ша́пку, на у́лице моро́з.|Hãy đội mũ vào, ngoài trời giá rét.
Снима́ть — снять|xni-mát — xniát|Cởi / tháo ra (НСВ — СВ)|To take off|Сними́ о́бувь у вхо́да.|Hãy cởi giày ở cửa ra vào.
Носи́ть|na-xít|Mặc / mang (thường xuyên)|To wear / carry|Он всегда́ но́сит ша́пку.|Anh ấy lúc nào cũng đội mũ.
Стира́ть — постира́ть|xti-rát — pa-xti-rát|Giặt (НСВ — СВ)|To wash (clothes)|Я постира́ю руба́шки в суббо́ту.|Thứ Bảy tôi sẽ giặt áo sơ mi.
Гла́дить — погла́дить|glá-đit — pa-glá-đit|Là / ủi|To iron|Ну́жно погла́дить костю́м.|Cần ủi bộ vest.|A2
"""))

DECKS_RAW.append(("22. Thành phố & Chỉ đường (Город и ориентирование)", "A1", """
Го́род|gô-rat|Thành phố|City|Санкт-Петербу́рг — краси́вый го́род.|Sankt-Peterburg là một thành phố đẹp.
Центр|tsêntr|Trung tâm|Center|Мы живём недалеко́ от це́нтра.|Chúng tôi sống không xa trung tâm.
У́лица|ú-li-tsa|Đường phố|Street|Как называ́ется э́та у́лица?|Con phố này tên là gì?
Проспе́кт|pra-xpyêkt|Đại lộ|Avenue|Не́вский проспе́кт — гла́вная у́лица го́рода.|Đại lộ Nevsky là phố chính của thành phố.
Дворе́ц|đva-ryêts|Cung điện|Palace|Зи́мний дворе́ц — часть Эрмита́жа.|Cung điện Mùa Đông là một phần của Ermitazh.
Мост|môxt|Cây cầu|Bridge|Мосты́ разво́дят но́чью.|Các cây cầu được mở ra vào ban đêm.
Река́|ri-ká|Con sông|River|На реке́ Неве́ мно́го мосто́в.|Trên sông Neva có nhiều cầu.
Парк|park|Công viên|Park|В па́рке мно́го дере́вьев.|Trong công viên có nhiều cây.
Музе́й|mu-zyế|Bảo tàng|Museum|Эрмита́ж — знамени́тый музе́й.|Ermitazh là bảo tàng nổi tiếng.
Теа́тр|ti-átr|Nhà hát|Theatre|Вчера́ мы бы́ли в теа́тре.|Hôm qua chúng tôi đã ở nhà hát.
Кинотеа́тр|ki-na-ti-átr|Rạp chiếu phim|Cinema|Кинотеа́тр рабо́тает до полу́ночи.|Rạp chiếu phim mở đến nửa đêm.
Перекрёсток|pi-ri-krôx-tak|Ngã tư|Intersection|На перекрёстке поверни́те напра́во.|Ở ngã tư hãy rẽ phải.
Поворо́т|pa-va-rôt|Chỗ rẽ|Turn|Сле́дующий поворо́т — ваш.|Chỗ rẽ tiếp theo là của bạn.
Поверну́ть|pa-vir-nút|Rẽ|To turn|Поверни́те нале́во у апте́ки.|Hãy rẽ trái ở hiệu thuốc.
Перейти́ — переходи́ть|pi-rây-tí — pi-ri-kha-đít|Băng qua / đi sang (СВ — НСВ)|To cross|Перейди́те че́рез доро́гу и иди́те пря́мо.|Hãy băng qua đường rồi đi thẳng.
Далеко́|da-li-kô|Xa|Far|Э́то далеко́ отсю́да?|Chỗ đó có xa đây không?
Бли́зко|blí-zka|Gần|Close|Метро́ совсе́м бли́зко.|Tàu điện ngầm rất gần.
Ря́дом|ryá-dam|Bên cạnh|Next to|Апте́ка нахо́дится ря́дом с ба́нком.|Hiệu thuốc nằm cạnh ngân hàng.
Напро́тив|na-prô-tif|Đối diện|Opposite|Кафе́ напро́тив вокза́ла.|Quán cà phê đối diện nhà ga.
Ме́жду|myêzh-đu|Ở giữa|Between|Музе́й ме́жду па́рком и мосто́м.|Bảo tàng nằm giữa công viên và cây cầu.
За угло́м|za u-glôm|Ở góc phố|Around the corner|Кафе́ за угло́м.|Quán cà phê ở ngay góc phố.
До́лго|đôl-ga|Lâu|For a long time|До вокза́ла до́лго е́хать?|Đến nhà ga đi có lâu không?
Заблуди́ться|za-blu-đít-txa|Bị lạc đường|To get lost|Извини́те, я заблуди́лся.|Xin lỗi, tôi bị lạc đường.
Подсказа́ть|pat-xka-zát|Chỉ giúp / gợi ý|To tell / help out|Подскажи́те, как пройти́ к музе́ю?|Làm ơn chỉ giúp, đi đến bảo tàng thế nào?
Пройти́|prai-tí|Đi qua / đi tới|To get to / pass|Как пройти́ на Дворцо́вую пло́щадь?|Đi đến Quảng trường Cung điện thế nào?
Навига́тор|na-vi-gá-tar|Ứng dụng chỉ đường|Navigator|Включи́ навига́тор в телефо́не.|Bật ứng dụng chỉ đường trong điện thoại đi.
Достопримеча́тельность|da-xta-pri-mi-chá-tyêl-naxt|Thắng cảnh|Sight / Landmark|В Петербу́рге мно́го достопримеча́тельностей.|Ở Sankt-Peterburg có nhiều thắng cảnh.|B1
Экску́рсия|êk-xkúr-xi-ya|Chuyến tham quan|Excursion|Мы запи́сались на экску́рсию.|Chúng tôi đã đăng ký đi tham quan.|A2
Тури́ст|tu-ríxt|Khách du lịch|Tourist|Ле́том в го́роде мно́го тури́стов.|Mùa hè thành phố có nhiều khách du lịch.
На́бережная|ná-bi-rizh-na-ya|Bờ kè ven sông|Embankment|Мы гуля́ли по на́бережной Невы́.|Chúng tôi đi dạo dọc bờ kè sông Neva.|A2
Двор|đvôr|Sân trong|Courtyard|Во дворе́ игра́ют де́ти.|Trẻ em chơi ngoài sân.
Окра́ина|a-krái-na|Vùng ngoại ô|Outskirts|Мы живём на окра́ине го́рода.|Chúng tôi sống ở ngoại ô thành phố.|A2
"""))

DECKS_RAW.append(("23. Điện thoại & Internet (Телефон и интернет)", "A2", """
Телефо́н|ti-li-phôn|Điện thoại|Phone|Мой телефо́н разря́дился.|Điện thoại của tôi hết pin.|A1
Смартфо́н|xmart-phôn|Điện thoại thông minh|Smartphone|У меня́ но́вый смартфо́н.|Tôi có một chiếc điện thoại mới.|A1
Набра́ть но́мер|nab-rát nô-myêr|Bấm số / quay số|To dial|Набери́те но́мер с кодо́м го́рода.|Hãy bấm số cùng với mã vùng của thành phố.
Звоно́к|zva-nôk|Cuộc gọi / tiếng chuông|Call / Ring|У меня́ был пропу́щенный звоно́к.|Tôi có một cuộc gọi nhỡ.
Сообще́ние|xa-ap-shế-ni-yê|Tin nhắn|Message|Я отпра́вил тебе́ сообще́ние.|Tôi đã gửi tin nhắn cho bạn.|A1
Отве́тить|at-vyế-tit|Trả lời|To reply|Отве́ть мне, пожа́луйста, в ча́те.|Làm ơn trả lời tôi trong cuộc trò chuyện.
Интерне́т|in-tyêr-nét|Internet|Internet|В общежи́тии бы́стрый интерне́т.|Ở ký túc xá có internet nhanh.|A1
Ва́й-фай|vai-phai|Wi-Fi|Wi-Fi|Како́й паро́ль у ва́й-фай?|Mật khẩu Wi-Fi là gì?|A1
Сеть|xyêt|Mạng|Network|Сеть сего́дня ме́дленная.|Mạng hôm nay chậm.
Сайт|xait|Trang web|Website|Э́тот сайт на ру́сском языке́.|Trang web này bằng tiếng Nga.
Приложе́ние|pri-la-zhế-ni-yê|Ứng dụng|App|Скача́й приложе́ние для перево́дчика.|Hãy tải ứng dụng dịch thuật.
Скача́ть|xka-chát|Tải xuống|To download|Где мо́жно скача́ть уче́бник?|Tải sách giáo khoa ở đâu?
Загрузи́ть|za-gru-zít|Tải lên|To upload|Загрузи́те файл на порта́л.|Hãy tải tệp lên cổng thông tin.
Файл|phail|Tệp tin|File|Отпра́вь мне файл по по́чте.|Gửi tệp cho tôi qua thư nhé.
Па́пка|páp-ka|Thư mục|Folder|Сохрани́ файл в па́пку «Курсова́я».|Hãy lưu tệp vào thư mục «Bài tập lớn».
Электро́нная по́чта|ê-lyêk-trôn-na-ya pôch-ta|Email|Email|Напиши́ мне на электро́нную по́чту.|Viết thư cho tôi qua email nhé.
Логи́н|la-gín|Tên đăng nhập|Login|Введи́те логи́н и паро́ль.|Hãy nhập tên đăng nhập và mật khẩu.
Подписа́ться|pat-pi-xát-txa|Đăng ký theo dõi|To subscribe|Подпиши́сь на кана́л университе́та.|Hãy theo dõi kênh của trường đại học.
Войти́|vai-tí|Đăng nhập / đi vào|To log in / enter|Не могу́ войти́ в акка́унт.|Tôi không đăng nhập được vào tài khoản.
Акка́унт|a-ká-unt|Tài khoản (trực tuyến)|Account|Мой акка́унт заблоки́рован.|Tài khoản của tôi bị khóa.
Видеозвоно́к|vi-đê-a-zva-nôk|Cuộc gọi video|Video call|Мы ча́сто де́лаем видеозвоно́к домо́й.|Chúng tôi thường gọi video về nhà.
Мессе́нджер|mi-xên-đzhêr|Ứng dụng nhắn tin|Messenger|Свяжи́сь со мной в мессе́нджере.|Hãy liên lạc với tôi qua ứng dụng nhắn tin.
Чат|chat|Cuộc trò chuyện nhóm|Chat|Мы созда́ли чат гру́ппы.|Chúng tôi đã lập nhóm chat của lớp.
Заряди́ть|za-ri-đít|Sạc pin|To charge|Заряди́ телефо́н до утра́.|Hãy sạc điện thoại đến sáng.
Батаре́я|ba-ta-rế-ya|Pin|Battery|Батаре́я почти́ разря́жена.|Pin gần hết rồi.
Экра́н|êk-rán|Màn hình|Screen|Экра́н разби́т.|Màn hình bị vỡ.
Клавиату́ра|kla-vi-a-tú-ra|Bàn phím|Keyboard|Мне нужна́ ру́сская клавиату́ра.|Tôi cần một bàn phím tiếng Nga.
Компью́тер|kam-pyu-tyêr|Máy tính|Computer|Компью́тер сно́ва зави́с.|Máy tính lại bị treo.
Ноутбу́к|na-ut-búk|Máy tính xách tay|Laptop|Я пишу́ курсову́ю на ноутбу́ке.|Tôi viết bài tập lớn trên laptop.
Нау́шники|na-úsh-ni-ki|Tai nghe|Headphones|Забы́л нау́шники в обща́ге.|Tôi để quên tai nghe ở ký túc xá.
Фотогра́фия|pha-ta-grá-phi-ya|Bức ảnh|Photo|Присла́ть фотогра́фию?|Mình gửi ảnh cho bạn nhé?
Сни́мок экра́на|xní-mak êk-rá-na|Ảnh chụp màn hình|Screenshot|Сде́лай сни́мок экра́на.|Hãy chụp màn hình lại.
Подключи́ться|pat-klyu-chít-txa|Kết nối|To connect|Не удаётся подключи́ться к се́ти.|Không kết nối được vào mạng.
Связь|xvyas|Sóng / liên lạc|Signal|Здесь пло́хая связь.|Ở đây sóng yếu.
Обнови́ть|ab-na-vít|Cập nhật|To update|Обнови́те приложе́ние до после́дней ве́рсии.|Hãy cập nhật ứng dụng lên phiên bản mới nhất.
"""))

DECKS_RAW.append(("24. Thể thao & Giải trí (Спорт и досуг)", "A1", """
Спорт|xpôrt|Thể thao|Sport|Я занима́юсь спо́ртом ка́ждый день.|Ngày nào tôi cũng tập thể thao.
Футбо́л|phud-bôl|Bóng đá|Football|По суббо́там мы игра́ем в футбо́л.|Các thứ Bảy chúng tôi đá bóng.
Баскетбо́л|bax-kyêd-bôl|Bóng rổ|Basketball|Он хорошо́ игра́ет в баскетбо́л.|Anh ấy chơi bóng rổ giỏi.
Волейбо́л|va-lyêi-bôl|Bóng chuyền|Volleyball|Волейбо́льная площа́дка во дворе́.|Sân bóng chuyền ở ngoài sân trong.
Бадминто́н|bad-min-tôn|Cầu lông|Badminton|Во Вьетна́ме мно́гие игра́ют в бадминто́н.|Ở Việt Nam nhiều người chơi cầu lông.
Плава́ние|pla-vá-ni-yê|Bơi lội|Swimming|Плава́ние — отли́чное упражне́ние.|Bơi lội là bài tập tuyệt vời.
Бассе́йн|ba-xếin|Bể bơi|Swimming pool|Бассе́йн откры́т до девяти́.|Bể bơi mở cửa đến chín giờ.
Спортза́л|xpart-zál|Phòng tập gym|Gym|Я хожу́ в спортза́л три ра́за в неде́лю.|Tôi đi tập gym ba lần một tuần.
Трениро́вка|tri-ni-rôf-ka|Buổi tập luyện|Training session|Трениро́вка начина́ется в шесть.|Buổi tập bắt đầu lúc sáu giờ.
Бег|byék|Chạy bộ (môn)|Running|У́тренний бег — моя́ привы́чка.|Chạy bộ buổi sáng là thói quen của tôi.
Бе́гать|byê-gat|Chạy|To run|Я бе́гаю в па́рке по утра́м.|Tôi chạy bộ trong công viên vào buổi sáng.
Игра́ть — сыгра́ть|i-grát — xư-grát|Chơi (НСВ — СВ)|To play|Дава́й сыгра́ем в ша́хматы!|Mình chơi cờ vua nhé!
Ша́хматы|shákh-ma-tư|Cờ vua|Chess|Ша́хматы развива́ют мышле́ние.|Cờ vua rèn luyện tư duy.
Кома́нда|ka-mán-đa|Đội / nhóm|Team|На́ша кома́нда вы́играла матч.|Đội của chúng tôi đã thắng trận.
Матч|match|Trận đấu|Match|Матч начнётся в семь часо́в.|Trận đấu bắt đầu lúc bảy giờ.
Побе́да|pa-byê-đa|Chiến thắng|Victory|Побе́да доста́лась нам.|Chiến thắng thuộc về chúng tôi.|A2
Боле́льщик|ba-lyếl-shik|Cổ động viên|Fan|Я боле́льщик «Зени́та».|Tôi là cổ động viên của «Zenit».|A2
Боле́ть за|ba-lyét za|Cổ vũ / ủng hộ|To root for|За кого́ ты боле́ешь?|Bạn cổ vũ cho đội nào?|A2
Фильм|philm|Bộ phim|Film|Како́й фильм мы посмо́трим?|Chúng ta sẽ xem phim nào?
Кино́|ki-nô|Điện ảnh / rạp phim|Cinema|Пойдём в кино́ в пя́тницу.|Thứ Sáu mình đi xem phim nhé.
Му́зыка|mú-zư-ka|Âm nhạc|Music|Я слу́шаю му́зыку в нау́шниках.|Tôi nghe nhạc bằng tai nghe.
Пе́сня|pyê-xnhya|Bài hát|Song|Э́та пе́сня о́чень популя́рная.|Bài hát này rất nổi tiếng.
Конце́рт|kan-tsêrt|Buổi hòa nhạc|Concert|Мы идём на конце́рт в суббо́ту.|Thứ Bảy chúng tôi đi xem hòa nhạc.
Танцева́ть|tan-tsi-vát|Nhảy / khiêu vũ|To dance|Она́ о́чень хорошо́ танцу́ет.|Cô ấy nhảy rất giỏi.
Петь|pyêt|Hát|To sing|Я люблю́ петь в карао́ке.|Tôi thích hát karaoke.
Гита́ра|gi-tá-ra|Đàn ghi-ta|Guitar|Он игра́ет на гита́ре.|Anh ấy chơi đàn ghi-ta.
Кни́га|kní-ga|Quyển sách|Book|Я чита́ю интере́сную кни́гу.|Tôi đang đọc một cuốn sách hay.
Чита́ть — прочита́ть|chi-tát — pra-chi-tát|Đọc (НСВ — СВ)|To read|Я прочита́л э́ту кни́гу за неде́лю.|Tôi đọc xong cuốn sách này trong một tuần.
Игра́|i-grá|Trò chơi|Game|Э́та игра́ о́чень интере́сная.|Trò chơi này rất thú vị.
Видеоигра́|vi-đê-a-i-grá|Trò chơi điện tử|Video game|Он игра́ет в видеоигры́ но́чью.|Ban đêm anh ấy chơi game.
Хо́бби|khôb-bi|Sở thích|Hobby|У меня́ мно́го хо́бби.|Tôi có nhiều sở thích.
Свобо́дное вре́мя|xva-bôđ-na-yê vrê-mya|Thời gian rảnh|Free time|В свобо́дное вре́мя я смотрю́ фи́льмы.|Lúc rảnh tôi xem phim.
Гуля́ть — погуля́ть|gu-lyát — pa-gu-lyát|Đi dạo (НСВ — СВ)|To walk / stroll|По вечера́м мы гуля́ем по на́бережной.|Buổi tối chúng tôi đi dạo ở bờ kè.
Путеше́ствие|pu-ti-shếx-tvi-yê|Chuyến du lịch|Trip|Я мечта́ю о путеше́ствии по Росси́и.|Tôi mơ về một chuyến đi khắp nước Nga.|A2
Пляж|plyash|Bãi biển|Beach|Во Вьетна́ме мно́го краси́вых пля́жей.|Ở Việt Nam có nhiều bãi biển đẹp.
Кани́кулы|ka-ní-ku-lư|Kỳ nghỉ (của sinh viên)|Holidays (student break)|На кани́кулы я пое́ду домо́й.|Kỳ nghỉ tôi sẽ về nhà.
"""))
