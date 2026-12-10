# Lindenbank demo walkthrough

## One repository asset

1. Use the source scan and publish steps in the [README](../README.md). To open the inventory guide from Discovery, click **Start discovery** and choose the same asset. In the guide select **Source code → Continue → Use saved evidence → No tools yet / unsure → Add to assessment**.
2. Under **Discovery → Import asset list**, choose the same repository asset and upload [estate.csv](../evidence/cmdb/estate.csv). Wait for the import to publish.
3. Under **Sources → Add a tool → SSLyze**, choose the same asset and upload [estate.tls.json](../evidence/tenable/estate.tls.json). The desktop upload form named SSLyze submits the TLS observations source family (`cryptograph.tls.v1`), which also accepts these already-normalized records. There is no need to run a scanner or connect a Tenable account.
4. Wait for **Published** before reopening your workspace views.

The CMDB import uses the asset inventory family `cryptograph.inventory.v1`. The source scan defaults to the selected Git ref, then pins the snapshot to a commit. Each completed scan can be saved and published independently.

## Six service assets

Use a fresh project for the six-asset rollout to keep the scan counts aligned with the expected-results table. Register one inventory asset per row with its listed owner. In **Discovery → Scan GitHub repository**, use the same repo URL with the branch below and select the matching asset. Save and publish each scan, then upload the corresponding asset files. Wait for each import to publish before submitting the next. After the CBOM is published, return to the scan in Discovery and choose **Discard temporary scan** to free its slot. The Python scanner keeps at most three temporary runs per user. The saved CBOM and published assessment remain available.

| Inventory asset | Owner | Git ref | Calls | CMDB CSV | Normalized TLS |
| --- | --- | --- | ---: | --- | --- |
| Digital Banking Gateway | Digital Channels | `scan/digital-gateway` | 6 | [Gateway](../evidence/cmdb/digital_gateway.csv) | [Gateway](../evidence/tenable/digital_gateway.tls.json) |
| Payment Switch | Payments Engineering | `scan/payment-switch` | 7 | [Payments](../evidence/cmdb/payment_switch.csv) | [Payments](../evidence/tenable/payment_switch.tls.json) |
| Customer Identity | Identity Engineering | `scan/customer-identity` | 5 | [Identity](../evidence/cmdb/customer_identity.csv) | [Identity](../evidence/tenable/customer_identity.tls.json) |
| Statement Vault | Records and Data | `scan/statement-vault` | 7 | [Vault](../evidence/cmdb/statement_vault.csv) | |
| Card Network Adapter | Card Platforms | `scan/card-network-adapter` | 5 | [Card adapter](../evidence/cmdb/card_network_adapter.csv) | [Card adapter](../evidence/tenable/card_network_adapter.tls.json) |
| Release Integrity | Platform Security | `scan/release-integrity` | 6 | [Release signing](../evidence/cmdb/release_integrity.csv) | |

For a review exercise, also import [payment_switch-draft.csv](../evidence/cmdb/payment_switch-draft.csv) into the **Payment Switch** asset. It represents a conflicting draft export for the same CMDB ID, with a different owner and a three-year confidentiality horizon. The primary export records seven years. This should add one owner conflict and one protection-horizon conflict. Use the two locators to explain why a reviewer should reconcile the record with the data owner before relying on either assertion.

## Show the evidence and the plan

1. **Findings.** Open an RSA or elliptic-curve entry and follow its source location. Compare a key-establishment use with a signing use. The first needs an assessment of the protected data and confidentiality horizon. The second needs verification of the signers, verifiers, and authenticity requirements.
2. **Review queue → Questions.** Open a missing symmetric key-length question and inspect what the scanner could determine from the code. Explain what evidence would resolve it, such as a provider configuration or a key inventory. Use the optional Payment Switch draft to show a conflict between two retained source records.
3. **Graph.** Follow a source file to its algorithm and compare the graph with the TLS observation records. The CMDB's declared service dependencies describe intended ownership and interfaces. Treat them as leads for evidence collection when looking for actual deployment paths.
4. **Plan.** Compare partner TLS work, public artifact signing, and archive key wrapping. The card processor's release window and TLS interoperability govern one pilot. CI verifier support governs the release-signing pilot. Archive restore compatibility and key custody govern the vault work. Open a proposed change and assign the named owner to show how evidence collection and compatibility checks feed the pilot.
5. **Dashboard and Reports.** Show how added source evidence changes the inventory and what is still awaiting confirmation. The release fixture includes ML-KEM-768 and ML-DSA-65 to show the contrast between an algorithm seen in a pilot and evidence that it is deployed.

The [raw mock Tenable export chunk](../evidence/tenable/vm-export-chunk.json) contains eight simulated Tenable VM records for plugin IDs 21643 and 10863. Use the `.tls.json` files for desktop import. They contain twelve normalized TLS observations from the same raw input. For TLS 1.3 records, cipher-suite support leaves the negotiated key-exchange group open.

Use the reserved hosts as identity labels. Runtime validation or rehearsals that require a live endpoint need a separately provisioned test environment. The sample retention horizons and refresh windows are scenario assumptions.
