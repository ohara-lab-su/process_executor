# Process Executor

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://ohara-lab-su.github.io/process_executor/en/)
[![ja](https://img.shields.io/badge/lang-ja-blue.svg)](https://ohara-lab-su.github.io/process_executor/ja/)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Fprocess_executor-181717?logo=github)](https://github.com/ohara-lab-su/process_executor/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/process_executor/en/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/index.en.html)


Each worker process holds an instance of a Python class. Pass a method name
and arguments to `submit()` to get a job ID. Use `wait()` to wait for completion
or `result()` to read a completed job.

```{toctree}
:maxdepth: 3
:caption: Documentation

manual/quickstart
manual/guide
Changelog <https://github.com/ohara-lab-su/process_executor/blob/main/CHANGELOG.md>
api/index
```
