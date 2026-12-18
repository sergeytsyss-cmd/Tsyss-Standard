# Tsyss Standard · ChatGPT & Codex

**[Download the skills-only ZIP](tsyss-standard-1.0.0.zip)** · [Manifest and listing](plugin.json) · [Test cases](TESTS.md) · [License](skills/tsyss-wiring/references/LICENSE.md)

Sergey Tsyss · CC BY 4.0 · Free · English and Russian · Developer Tools

### English

Version 1.0.0 packages [English](skills/tsyss-wiring/references/Tsyss_Standard_EN.md) and [Russian](skills/tsyss-wiring/references/Tsyss_Standard_RU.md) editions of standard 2.7. The [wiring skill](skills/tsyss-wiring/SKILL.md) guides drawing, PNG export and a [documented audit](skills/tsyss-wiring/references/audit.md). No MCP server, hooks, account with the author, subscription or API key. The plugin adds no network service or renderer. File access, datasheet retrieval, code execution and PNG export depend on the host. Supply manufacturer documents where browsing is unavailable. The plugin does not certify hardware.

Attach the approved schematic, netlist, exact parts, datasheets, panel photos and drawing revision. Try “Audit my rear-view wiring drawing against the attached netlist. List every unverified connection before suggesting changes.”

### Русский

Бесплатный плагин версии 1.0.0 содержит обе полные редакции стандарта 2.7. Навык помогает подготовить монтажный чертёж, экспортировать PNG и составить технический отчёт. Плагин не требует отдельной регистрации, подписки или ключа API. Доступ к файлам, сайтам производителей, выполнению кода и экспорту зависит от среды. Сертификация устройства не проводится.

Приложите утверждённую схему, нетлист, точные обозначения деталей, даташиты, фото панели и проверяемую редакцию. Пример запроса — «Проверь вид со стороны монтажа по нетлисту. Перечисли все неподтверждённые соединения до внесения правок».

### Build and test / Сборка и проверка

From this directory with Python 3.10+, PyYAML and jsonschema installed, run the commands below. The optional CLI smoke test uses a temporary Codex profile and requires Bash, unzip and Codex CLI.

Запускайте из папки plugin. Сборка проверяет манифест по схеме, основные ограничения каталога, ссылки, размеры значков и побайтовое совпадение обеих редакций и лицензии. Тест установки использует временный профиль Codex. Проверка поведения по сценариям выполняется отдельно.

```sh
curl -fsSL https://agent-plugins.org/schemas/1.0.0/plugin.schema.json -o /tmp/tsyss-schema.json
python3 build.py /tmp/tsyss-schema.json
sha256sum -c SHA256SUMS
bash smoke.sh
```

### Directory submission / Подача в каталог

Release notes for 1.0.0 — initial bilingual skill, both standard texts, evidence ledger, SVG/PNG workflow and mandatory audit. Package metadata is in plugin.json. Only upload the linked ZIP, with plugin.json at its root. The build and test files stay outside it.

В [портале OpenAI](https://platform.openai.com/plugins) выберите проект и подтверждённую личность разработчика Sergey Tsyss. Загрузите ZIP через **Upload new or existing plugin**. Проверьте раздел **Metadata & Skills**, дождитесь сканирования, устраните замечания, подтвердите применимые заявления и отправьте на проверку. После одобрения выберите публикацию. Размещение на GitHub само по себе не означает одобрения каталогом.

[Packaging](https://developers.openai.com/plugins/build/plugins/) · [Validation](https://developers.openai.com/plugins/deploy/submission-errors/) · [Submission](https://developers.openai.com/plugins/deploy/submission/) · [Guidelines](https://developers.openai.com/plugins/plugin-guidelines/)
