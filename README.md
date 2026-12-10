# Lindenbank crypto estate

Lindenbank is a fictional retail bank built to demonstrate QCipher's cryptographic discovery, evidence review, and migration planning. Six Python source fixtures represent a customer gateway, payment switch, identity service, statement vault, card processor adapter, and release-signing pipeline. The CMDB and Tenable-style exports use fictional owners, reserved hostnames, and documentation addresses.

## Scan it in QCipher Desktop

1. Create a **Lindenbank Demo** project and register a repository asset named **Lindenbank Demo**.
2. Open **Discovery → Scan GitHub repository**. Enter `FerjaniMY/lindenbank-crypto-estate`, select the asset, and scan `main`.
3. Click **Save scan CBOM**, then **Start discovery**. Select the same asset in the Inventory Guide and choose **Source code → Continue → Use saved evidence → No tools yet / unsure → Add to assessment**. Wait for **Published**.
4. Open **Findings**, **Review queue → Questions**, **Graph**, and **Plan**. To add the CMDB and Tenable-style records, follow the [walkthrough](docs/demo.md).

## Expected results

These counts came from replaying the current QCipher ingestion worker and published view logic with an in-memory repository. Review counts are open issues. Plan changes are the entries shown in the migration programme and are grouped from the underlying work items.

| Scope | Python calls | Findings rows | Review issues | Plan work items | Plan changes |
| --- | ---: | ---: | ---: | ---: | ---: |
| One repository asset, source only | 36 | 31 | 3 | 26 | 8 |
| One repository asset + CMDB + TLS evidence | 36 | 43 | 3 | 42 | 16 |
| Six service assets + CMDB + TLS evidence | 36 | 46 | 4 | 49 | 16 |
| Six assets + the optional conflicting CMDB export | 36 | 46 | 6 | 49 | 16 |

The demo starts with unresolved deployment and business evidence. The source scan detects code references, while the TLS files reproduce synthetic scanner observations. The findings begin in **Needs evidence** and the planner identifies what to verify before migration. The Python files are isolated examples for static analysis and provide no deployed service. Use a demo project for these inputs.

- [Demo walkthrough and service branches](docs/demo.md)
- [Synthetic CMDB exports](evidence/cmdb)
- [Synthetic Tenable-style inventory and normalized TLS records](evidence/tenable)
