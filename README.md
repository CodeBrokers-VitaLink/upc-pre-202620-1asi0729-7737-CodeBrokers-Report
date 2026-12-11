# VitaLink | Architecture and verification report

VitaLink is a UPC team project for care coordination. This report captures the architecture, implementation, and verification of the landing page, Angular frontend, and Spring Boot API.

## Evidence and contribution

- [Architecture and bounded contexts](report/40-chapter-four/46-domain-driven-software-architecture.md)
- [OpenAPI snapshots and recorded API checks](docs/api/)
- [Swagger screenshot from the TB2 checkpoint](assets/tb2-api-swagger.png)
- [Public link audit](docs/link-audit.md)
- [Contribution history](report/01-front-matter/03-collaboration-insights.md)

Kirk Quiliano contributed [Sprint 4 execution and service documentation](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Report/commit/a88557651da36acee3f9fd404b83b883011fb8f1), including API check results and deployment references, and worked on the report’s portable PDF build. The evidence is tied to the report’s academic checkpoints.

## Build the report

Install Make, Pandoc, and a TeX distribution with XeLaTeX. From the repository root:

```sh
make pdf
```

The [build configuration](config/defaults.yaml) defines chapter order and writes the PDF to `build/`.

```mermaid
flowchart LR
    A["Markdown chapters"] --> C["Pandoc and XeLaTeX"]
    B["Diagrams and evidence assets"] --> C
    C --> D["PDF report"]
```

Browse the [report source](report/) to read chapters on GitHub. The [backend](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Backend) and [frontend](https://github.com/CodeBrokers-VitaLink/upc-pre-202620-1asi0729-7737-CodeBrokers-Frontend) live in separate repositories.
