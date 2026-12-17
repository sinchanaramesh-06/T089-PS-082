# Design Decision Log

**Project:** PS-082 Carbon Exchange Registry and Settlement Engine  
**Scope:** Week 2 repository baseline  
**Status:** Decisions recorded from the current implementation and its project documentation. Items under *Open questions* remain subject to mentor/evaluator confirmation.

This log records the principal design choices reflected in the repository. It is intended to explain what was chosen and why, rather than replace the business-rule specification.

## Decisions

### D-01 — Implement the engine as a command-file-driven Python application

**Decision:** Use Python 3.10+ with a command-line entry point. Read the supplied CSV data pack and process `commands.txt` in file order; write reports to a caller-selected output directory.

**Rationale:** This matches the supplied evaluation data format and makes execution reproducible without requiring a user interface or external service.

**Consequences:** The command stream is the source of execution order. The CLI accepts data and output directory arguments, so test runs can write to temporary directories.

### D-02 — Separate the command-line interface from the domain engine

**Decision:** Keep CLI argument handling in `src/carbon_exchange/cli.py` and registry, trading, settlement, issuance, retirement, compliance, and reporting logic in `src/carbon_exchange/engine.py`.

**Rationale:** Separating invocation from domain logic makes the engine easier to test directly and avoids coupling business rules to command-line parsing.

### D-03 — Use `Decimal` for monetary calculations

**Decision:** Represent monetary values and fee calculations with Python's `decimal.Decimal`, with explicit two-decimal-place rounding for money.

**Rationale:** Binary floating-point arithmetic can introduce representation errors in currency calculations. Decimal arithmetic provides predictable financial calculations and comparisons.

**Consequences:** Monetary inputs should be converted to `Decimal` before calculation; tests should compare decimal values rather than binary floats.

### D-04 — Preserve deterministic command processing and source identifiers

**Decision:** Process nonblank, noncomment command lines in their supplied order and preserve the identifiers and values from the input CSV files.

**Rationale:** Deterministic processing makes results reproducible and allows the evaluation team to trace output rows back to source records.

### D-05 — Consume certificate lots using vintage-first FIFO

**Decision:** When certificates are transferred, prioritize older vintages first, retaining lot-level vintage and expiry information.

**Rationale:** FIFO provides a consistent and auditable rule for selecting certificates when a holder owns multiple vintages. Preserving lot attributes supports expiry and registry reporting.

### D-06 — Treat the expiry date as a valid day

**Decision:** A certificate remains eligible through its stated expiry date and is expired only when the processing date is later than that date.

**Rationale:** This gives an unambiguous boundary condition for trading, retirement, and expiry processing and avoids prematurely excluding certificates on their final valid day.

### D-07 — Allocate marginal auction quantities using integer floor division

**Decision:** Allocate marginal-price quantities proportionally using integer floor division. Do not redistribute fractional remainders; report residual units.

**Rationale:** Certificates are indivisible whole units. Floor allocation avoids creating fractional certificates and makes any unallocated remainder visible in session reporting.

### D-08 — Resolve equal-volume clearing-price ties in favour of the lower price

**Decision:** When multiple candidate prices produce the same maximum executable volume, select the lower price.

**Rationale:** A deterministic tie-break avoids ambiguous session outcomes and makes repeated runs consistent.

### D-09 — Apply the stated fee components separately by trade side

**Decision:** Calculate the exchange fee on both buyer and seller trade value, apply the registry fee to the seller, and calculate GST on applicable fees. Use explicit fee components in the settlement output.

**Rationale:** Separate fee components make the settlement calculation auditable and allow tests to verify buyer and seller cash flows independently.

### D-10 — Enforce the full buy-order limit value as margin

**Decision:** Block 100% of `quantity × limit_price` when a buy order is entered; release or convert that margin according to the order outcome and settlement lifecycle.

**Rationale:** Reserving the full limit value prevents an accepted order from committing funds beyond the member's available balance.

### D-11 — Generate the six evaluation CSV reports from the ledger

**Decision:** Write issuance results, session results, session summaries, registry balances, compliance reports, and member accounts as separate CSV outputs.

**Rationale:** Separate reports expose the major business outcomes to evaluators and downstream review without requiring them to inspect internal Python objects.

## Open questions and assumptions to confirm

1. **ENT-08 margin conflict:** The supplied data-pack narrative describes a 300-unit buy at Rs 2,400 with opening funds of Rs 719,540. The order value is Rs 720,000, which is Rs 460 greater than the available opening funds. The implementation follows the 100% margin rule and rejects the order for insufficient margin. Confirm the intended treatment with the mentor/evaluator.
2. **Carbon buffer rounding:** The implementation rounds the 5% buffer withholding down to whole credits. Confirm that this is the evaluator's intended treatment for fractional results.
3. **Auction price discovery:** The implementation maximizes executable volume and chooses the lower price when maximum volume is tied. Confirm this interpretation against any official evaluation oracle.
4. **Carry-forward calculation:** The current documented assumption applies the 90% threshold to the combined solar and non-solar target. Confirm whether the evaluator expects an aggregate or category-specific calculation.
5. **Expected-output baseline:** The supplied materials do not include an official complete expected-output set. Generated reports can be checked for schema and internal consistency, but exact row-by-row equivalence to an official oracle cannot yet be established.

## Change history

| Version | Change |
|---|---|
| 1.0 | Initial decision log added to document the design choices and unresolved assumptions in the Week 2 repository baseline. |
