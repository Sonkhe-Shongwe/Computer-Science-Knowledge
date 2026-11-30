# Y1-07 | Development Tools
Status: QA accepted under D14. RC2 approved framework; 11 slides.
## Coverage and reference basis
| Slides | Coverage |
|---|---|
| 1–2 | Terminal, shell, Linux paths, commands, permissions and processes |
| 3–4 | Standard streams, pipelines, redirection, shell scripting, arguments and exit status |
| 5–7 | Git working tree, index, commits, remotes, branches, merges, conflicts and revert |
| 8 | Isolated Python environments, dependency declarations, pins and lockfiles |
| 9 | Build tools, Make, CMake and controlled build inputs |
| 10–11 | Documentation, project hygiene, licensing and reuse |
References checked: [GNU Bash manual](https://www.gnu.org/software/bash/manual/bash.html), [Pro Git](https://git-scm.com/book/en/v2.html), [gitignore documentation](https://git-scm.com/docs/gitignore), [Python virtual environments](https://docs.python.org/3/tutorial/venv.html), [GNU Make rules](https://www.gnu.org/software/make/manual/html_node/Rules.html), [CMake manual](https://cmake.org/cmake/help/latest/manual/cmake.1.html), [Choose a License](https://choosealicense.com/licenses/) and [no licence](https://choosealicense.com/no-license/).
Examples assume Linux/Bash, Git with switch support and Python 3. File paths and sample filenames are illustrative; the files and directories must exist where needed. PID and COMMIT are placeholders, not literal arguments. The Git graph shows chronology from older to newer, with a separate main reference arrow pointing to the merge commit. Actual Git commit objects reference parents. Conflict resolution commands assume an in-progress merge. Dependency pinning alone does not guarantee identical builds; lockfile behaviour is tool-specific. Licence summaries are general educational descriptions, not legal advice; consult actual terms and applicable law. No licence has been chosen or changed for this repository. Shell and Git tests run in an isolated temporary directory; package installation and real build tools are illustrated rather than executed. Native Windows PowerPoint rendering remains untested. Cloud run 46477761437 succeeded; all 11 renders inspected and all 13 hashes independently verified. [PDF](Development-Tools.pdf) | [PPTX](Development-Tools.pptx) | [Build](build-evidence.json) | [Review](visual-review.json).
