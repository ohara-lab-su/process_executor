# process-executor

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://ohara-lab-su.github.io/process_executor/en/)
[![ja](https://img.shields.io/badge/lang-ja-blue.svg)](https://ohara-lab-su.github.io/process_executor/ja/)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Fprocess_executor-181717?logo=github)](https://github.com/ohara-lab-su/process_executor/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/process_executor/ja/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/)

各ワーカープロセスはPythonクラスのインスタンスを保持します。`submit()` にメソッド名と引数を渡すと、
ジョブIDが返ります。完了を待つには `wait()`、完了済みの結果を読むには `result()` を使います。

```{toctree}
:maxdepth: 3
:caption: ドキュメント

manual/quickstart
manual/guide
変更履歴 <https://github.com/ohara-lab-su/process_executor/blob/main/CHANGELOG.jp.md>
api/index
```
