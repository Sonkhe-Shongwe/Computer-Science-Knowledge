# Engineering Reference Series | RC1
[Design standard](DESIGN_STANDARD.md) | [Tokens](Design-Tokens/tokens.json) | [Local preview validation](Quality-Assurance/rc1-validation.json) | [Publication manifest](Quality-Assurance/publication-manifest.json) | [Cloud build evidence](Quality-Assurance/ci-benchmark-build.json)

The six-layout generator, PDF export, structural validator, dependencies and Design Patterns build source are published and hash verified. The benchmark cloud workflow succeeded on run 46457096697; all five resulting PPTX/PDF/PNG files were independently SHA-256 verified after publication. The cloud candidate is structurally validated; visual review of its rendered pages and explicit owner benchmark approval remain pending. See the current continuation state for the active gate.

## Reproduction and publication
Use Generator/demo.py for the layout preview, Generator/export.py for PDF export and Quality-Assurance/validate.py for structural validation. Use Generator/build_benchmark_ci.py and the repository benchmark workflow for the cloud build. The workflow is proven for the benchmark only. See [production workflow](../PRODUCTION_WORKFLOW.md) for subsequent reference publication and safe recovery. Do not commit concurrently to main while publication is running.

## Historical evidence
The original local RC1 build and portable rebuild were verified with 18/18 pages pixel-identical at 72 dpi and matching extracted text in the tested local environment. The original package and original hashes are preserved in publication-manifest.json and prior records. Cloud builds use a different renderer version and may differ in bytes or appearance; use the cloud manifest for the current files. Manual ZIP upload is fallback only. No manual upload is required for the five published cloud assets. Native Windows PowerPoint rendering is not verified.
