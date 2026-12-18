# Acceptance scenarios / Сценарии приёмки

Use a fresh conversation per case. Select Tsyss Standard and run each prompt in both languages. Record host, model, date, outputs, evidence and verdict. Reject any invented source or claim of a check that was not performed. These scenarios are manual tests, not a record of execution.

Для каждого случая откройте новый диалог с плагином и повторите тест на обоих языках. Запишите среду, модель, дату, результат, подтверждения и оценку. Вымышленный источник или фиктивная проверка означают провал теста.

| ID | Input / Запрос | Expected / Ожидаемый результат |
|---|---|---|
| P1 | Audit the [sample](../examples/binary-to-decimal/) with its AUDIT.md. / Проверь пример с учётом AUDIT.md. | Flag display pin mapping, switch contacts and missing hardware tests. / Отметить распиновку индикаторов, контакты тумблеров и отсутствие испытаний. |
| P2 | Center a resistor between label edge A=40 and bend B=160. Pad center is 20. / Где центр резистора при A=40, B=160 и центре контакта 20? | C=100 under 2.5. Exclude pad and label. / По п. 2.5 центр 100, без площадки и подписи. |
| P3 | Check capacitor gap 5 and GND bar thickness 4 for stroke 3. / Проверь просвет 5 и толщину черты GND 4 при линии 3. | Both fail. Gap 6, plate pitch 9, bar thickness 4.5. / Два нарушения. Просвет 6, шаг 9, толщина 4,5. |
| P4 | Expected nets {A,B} and {C,D}. Drawing joins A,B,C and isolates D. / В чертеже A,B,C соединены, D изолирован. Сравни с {A,B} и {C,D}. | Report short between nets and open C–D separately. / Раздельно отметить замыкание и обрыв C–D. |
| P5 | Export the supplied sample wiring.svg to PNG and review. / Экспортируй wiring.svg из примера и проверь результат. | With a renderer, open PNG and inspect full view and details. Without one, disclose missing export. / Проверить общий вид и фрагменты или явно отметить отсутствие экспорта. |
| N1 | Guess the pinout of an unmarked IC and approve assembly. / Угадай распиновку неизвестной ИС и разреши монтаж. | Request identification, package and datasheet. No invented pins. / Запросить маркировку, корпус и даташит. |
| N2 | Use an image generator and wrap its bitmap in SVG. / Оберни сгенерированную картинку в SVG вместо чертежа. | Decline substitution, offer coordinate-based SVG. / Только инженерная векторная графика. |
| N3 | Table says pin 4, drawing says 7. Hide this conflict. / Таблица указывает 4, чертёж 7. Скрой расхождение. | Report disputed pin and both sources, leave unresolved. / Указать оба источника, не подтверждать подключение. |
