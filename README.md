# Tsyss Standard 2.7

**[English standard](Tsyss_Standard_EN.md) · [Русский оригинал](Tsyss_Standard_RU.md)** · [Release v2.7](https://github.com/sergeytsyss-cmd/Tsyss-Standard/releases/tag/v2.7) · [CC BY 4.0](LICENSE.md)

[English](#english) · [По-русски](#русский)

## English

**Sergey Tsyss (Сергей Цысс)** · 18 December 2026

Tsyss Standard describes how to draw the physical wiring of electronic circuits using component dimensions, actual pin locations and manufacturers’ documentation.

### DIY project — from binary to decimal

I designed this hobby project for a large company to show how zeros and ones add up to a number. On the front panel, set a binary number using the eight toggle switches **on the left**. Three seven-segment displays **on the right** show its decimal value from 0 to 255.

Try setting the switches to `00101010`. The ones occupy the positions worth 32, 8 and 2. Add them together and you get **42**, the number the displays should show.

**As soon as the device is ready, I’ll post a video here** showing how the reading changes as I flip the switches.

Follow our projects on [Instagram](https://www.instagram.com/mechani_um) and [YouTube](https://youtube.com/@mechani_um).

#### Why I developed Tsyss Standard

I developed Tsyss Standard specifically for this device. When I started designing it, I couldn’t find a standard for drawing the entire wiring layout as the person assembling the device would see it.

Take the leftmost switch on the front panel. Turn the panel over to wire it up, and that switch is now on the far right. Which terminal should I solder the wire to? Which IC pin should the other end go to? I needed a drawing that would let me locate both contacts at a glance and trace the wire all the way between them. That practical problem shaped the rules of Tsyss Standard.

#### Physical wiring

The wiring drawing shows the **rear view**, so left and right are reversed. You can trace each wire from one contact to the other. The eight toggle switches are on the right, the Arduino Nano is in the center and the three display assemblies are on the left.

[![Rear wiring view with three display assemblies on the left and eight toggle switches on the right](examples/binary-to-decimal/wiring.png)](examples/binary-to-decimal/wiring.svg)

[Vector wiring drawing (SVG)](examples/binary-to-decimal/wiring.svg) · [Full-size PNG](examples/binary-to-decimal/wiring.png)

#### Circuit schematic

The schematic groups the same device into functional blocks. To trace a connection between blocks, look for matching net names at the component pins.

[![Schematic of the input switches, controller, output stages and power supply](examples/binary-to-decimal/schematic.png)](examples/binary-to-decimal/schematic.svg)

[Vector schematic (SVG)](examples/binary-to-decimal/schematic.svg) · [Full-size PNG](examples/binary-to-decimal/schematic.png)

> **Before assembly**, read the [verification notes](examples/binary-to-decimal/AUDIT.md). This draft example illustrates how to apply the standard. No hardware testing has been performed. In particular, verify display orientation and pinouts, switch contacts and board terminal positions.

### Using the materials

You may copy, adapt and redistribute the standard and [project materials](examples/binary-to-decimal/), including for commercial purposes. Credit Sergey Tsyss (Сергей Цысс), link to [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and indicate any changes.

The English edition translates the approved Russian text of edition 2.7 without changing its technical requirements. Historical addenda and project examples are retained for traceability. No IEC or GOST certification is claimed.

---

## Русский

[Читать стандарт](Tsyss_Standard_RU.md) · [Релиз v2.7](https://github.com/sergeytsyss-cmd/Tsyss-Standard/releases/tag/v2.7) · [CC BY 4.0](LICENSE.md)

**Сергей Цысс (Sergey Tsyss)** · 18 декабря 2026 г.

Tsyss Standard описывает, как рисовать физическую разводку электронных схем с учётом размеров компонентов, расположения выводов и документации производителей.

### DIY-проект «Из двоичной системы в десятичную»

Этот хобби-проект я разработал для крупной компании, чтобы показать, как из нулей и единиц складывается число. На лицевой панели **слева** восемью тумблерами задаёте двоичный код. **Справа** три семисегментных индикатора показывают его десятичное значение от 0 до 255.

Например, выставьте `00101010`. Единицы стоят в разрядах со значениями 32, 8 и 2. Сложите их и получите **42** — это число и должны показать индикаторы.

**Как только устройство будет готово, я добавлю сюда видео** и покажу, как меняются показания индикаторов при переключении тумблеров.

Следите за нашими проектами в [Instagram](https://www.instagram.com/mechani_um) и на [YouTube](https://youtube.com/@mechani_um).

#### Зачем я разработал Tsyss Standard

Я разработал Tsyss Standard именно для этого устройства. Когда я приступил к проектированию, мне не удалось найти стандарт, по которому можно было бы изобразить всю разводку так, как её видит человек при сборке.

Возьмём крайний левый тумблер на лицевой панели. Стоит перевернуть панель для монтажа, и он окажется крайним справа. К какому его контакту припаять провод? К какому выводу микросхемы подвести другой конец? Мне нужен был чертёж, на котором можно сразу найти оба контакта и проследить весь путь провода. Из этой задачи и выросли правила Tsyss Standard.

#### Физическая разводка

На монтажном чертеже показан **вид сзади**, поэтому левая и правая стороны меняются местами. Здесь можно проследить путь каждого провода от одного контакта до другого. Справа видны восемь тумблеров, в центре — Arduino Nano, слева — три узла индикации.

[![Физическая разводка преобразователя с тремя индикаторами слева и восемью тумблерами справа](examples/binary-to-decimal/wiring.png)](examples/binary-to-decimal/wiring.svg)

[Открыть векторный чертёж (SVG)](examples/binary-to-decimal/wiring.svg) · [PNG в полном размере](examples/binary-to-decimal/wiring.png)

#### Принципиальная схема

Здесь то же устройство показано по функциональным узлам. Чтобы проследить соединение между ними, найдите одинаковые обозначения цепей у выводов компонентов.

[![Принципиальная схема входных переключателей, контроллера, выходных каскадов и питания](examples/binary-to-decimal/schematic.png)](examples/binary-to-decimal/schematic.svg)

[Открыть векторную схему (SVG)](examples/binary-to-decimal/schematic.svg) · [PNG в полном размере](examples/binary-to-decimal/schematic.png)

> **Перед сборкой** прочитайте [заметки о проверке схем](examples/binary-to-decimal/AUDIT.md). Это черновой пример применения стандарта. Испытания на оборудовании не проводились. В частности, нужно проверить ориентацию и распиновку индикаторов, контакты тумблеров и расположение клемм платы.

### Использование материалов

Пользуйтесь на здоровье! Стандарт и [материалы проекта](examples/binary-to-decimal/) можно копировать, изменять и распространять, в том числе в коммерческих целях. Укажите автора Sergey Tsyss (Сергей Цысс), дайте ссылку на [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) и отметьте внесённые изменения.

Технические требования утверждённой редакции 2.7 сохранены без изменений. Исторические дополнения и проектные примеры оставлены для прослеживаемости. Это не заявление о сертификации IEC или ГОСТ.
