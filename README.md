# Tsyss Standard 2.7

[Читать стандарт](Tsyss_Standard_RU.md) · [Релиз v2.7](https://github.com/sergeytsyss-cmd/Tsyss-Standard/releases/tag/v2.7) · [CC BY 4.0](LICENSE.md)

**Сергей Цысс (Sergey Tsyss)** · 18 декабря 2026 г.

Tsyss Standard описывает, как рисовать физическую разводку электронных схем с учётом размеров компонентов, расположения выводов и документации производителей.

## DIY-проект «Из двоичной системы в десятичную»

Этот хобби-проект я разработал для крупной компании, чтобы показать, как из нулей и единиц складывается число. На лицевой панели **слева** восемью тумблерами задаёте двоичный код. **Справа** три семисегментных индикатора показывают его десятичное значение от 0 до 255.

Например, выставьте `00101010`. Единицы стоят в разрядах со значениями 32, 8 и 2. Сложите их и получите **42** — это число и должны показать индикаторы.

### Физическая разводка

На монтажном чертеже показан **вид сзади**, поэтому левая и правая стороны меняются местами. Здесь можно проследить путь каждого провода от одного контакта до другого. Справа видны восемь тумблеров, в центре — Arduino Nano, слева — три узла индикации.

[![Физическая разводка преобразователя с тремя индикаторами слева и восемью тумблерами справа](examples/binary-to-decimal/wiring.png)](examples/binary-to-decimal/wiring.svg)

[Открыть векторный чертёж (SVG)](examples/binary-to-decimal/wiring.svg) · [PNG в полном размере](examples/binary-to-decimal/wiring.png)

### Принципиальная схема

Здесь то же устройство показано по функциональным узлам. Чтобы проследить соединение между ними, найдите одинаковые обозначения цепей у выводов компонентов.

[![Принципиальная схема входных переключателей, контроллера, выходных каскадов и питания](examples/binary-to-decimal/schematic.png)](examples/binary-to-decimal/schematic.svg)

[Открыть векторную схему (SVG)](examples/binary-to-decimal/schematic.svg) · [PNG в полном размере](examples/binary-to-decimal/schematic.png)

> **Перед сборкой** прочитайте [заметки о проверке схем](examples/binary-to-decimal/AUDIT.md). Это черновой пример применения стандарта. Испытания на оборудовании не проводились. В частности, нужно проверить ориентацию и распиновку индикаторов, контакты тумблеров и расположение клемм платы.

## Использование материалов

Пользуйтесь на здоровье! Стандарт и [материалы проекта](examples/binary-to-decimal/) можно копировать, изменять и распространять, в том числе в коммерческих целях. Укажите автора Sergey Tsyss (Сергей Цысс), дайте ссылку на [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) и отметьте внесённые изменения.

Технические требования утверждённой редакции 2.7 сохранены без изменений. Исторические дополнения и проектные примеры оставлены для прослеживаемости. Это не заявление о сертификации IEC или ГОСТ.

## English summary

Tsyss Standard 2.7 is an open specification for physical wiring diagrams based on manufacturer datasheets, component geometry and actual pin locations. The DIY example uses eight switches on the left of the front panel to set a binary number and three seven-segment displays on the right to show its decimal value. The wiring diagram shows the rear view. The drawings are untested drafts. See the [verification notes](examples/binary-to-decimal/AUDIT.md) before building. The full standard is in Russian.
