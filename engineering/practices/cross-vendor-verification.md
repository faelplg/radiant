# Cross-vendor verification

- Id: `cross-vendor-verification`
- Serves: [EB-03](../engineering-baseline.md#5-eb-03---risk-driven-verification-and-tests), [EB-02](../engineering-baseline.md#4-eb-02---correctness-and-explicit-contracts)

A Build is verified, and a plan or Task Contract gets its second opinion, by a model from a vendor different from every vendor whose model wrote or changed it.

## Applies when

Model-written work is accepted on the strength of a model-based critique or
second opinion, through a Verifier unit or a plan second opinion. Vendor
means the organization whose models the adapter maps, not the CLI or harness
that runs them. A Build co-written through an escalation counts every
contributing vendor. Plans and Task Contracts include docs-only ones.

Work written by a human alone is outside this rule: there is no author vendor
to differ from. Its review follows Article VIII by the owner or a human
reviewer. For work co-written by a human and a model, count the model authors.

When no model from a different vendor can run, either resolution returns
`HOLD` because no viable candidate of another vendor is declared, or dispatch
fails at run time because of quota or an outage. The orchestrator does not
dispatch a same-vendor critic or change a route on its own. It takes the case
to the owner with the resolver's reasons or the dispatch error. The owner may
choose a human critique, waiting for another vendor, or a new route.

A model critique from an author's vendor is allowed only when the owner approves it for one contract, recorded in that contract with the reason.

The owner names the harness, the contract and the reason before dispatch; the orchestrator dispatches that harness for that contract only, outside routing resolution, and its provenance line carries `owner-exception:` naming that contract and the owner-decision entry that records the harness and the reason.

The exception uses the required capability, never below the author's. The
Completion report records the same-vendor critique as a limitation. No routing
rule or adapter file changes for the exception; the next contract resolves as
before. Resolution itself grants no override.

## Does not apply when

The check is deterministic, such as tests or validators, or the critic is a
human. Both are forms of Article VIII independence involving no model critique.

## Violation signals

A verdict or second opinion has provenance from a harness whose adapter facts
declare the same vendor as an author's, without the valid exception above.
An `owner-exception:` marker points to no recorded decision, to another
contract, or to an entry naming another harness. An independent rule is
resolved without authors, or a critique rule lacks `independent`.

## Verification

Compare the author and critic provenance harnesses through their adapter
`vendor` facts: the critic must differ from every author. Confirm that the
routing rule is marked `independent` and was resolved with every contributing
model author, including authors from escalation rounds.

For a same-vendor critic, require both the provenance marker naming the
contract being verified and the named owner-decision entry in that contract,
with its reason and the harness that the provenance records. Neither alone
suffices; a missing decision, mismatched contract or mismatched harness fails
the check.

## Source

[Constitution Article VIII](../../constitution/CONSTITUTION.md#article-viii---creation-and-critique-must-be-separated-when-that-increases-confidence)
requires separation of creation and critique when it increases confidence.

Algirdas Avizienis, [The N-Version Approach to Fault-Tolerant
Software](https://doi.org/10.1109/TSE.1985.231893), IEEE Transactions on Software
Engineering SE-11(12), 1491-1501 (1985), motivates diverse implementations.
John C. Knight and Nancy G. Leveson, [An Experimental Evaluation of the
Assumption of Independence in Multiversion
Programming](https://doi.org/10.1109/TSE.1986.6312924), IEEE Transactions on
Software Engineering SE-12(1), 96-109 (1986), cautions that diversity alone
does not establish independent failures.

Lianmin Zheng et al., [Judging LLM-as-a-Judge with MT-Bench and Chatbot
Arena](https://arxiv.org/abs/2306.05685), NeurIPS Datasets and Benchmarks Track
(2023), examines model judging and its biases. Arjun Panickssery, Samuel R.
Bowman and Shi Feng, [LLM Evaluators Recognize and Favor Their Own
Generations](https://arxiv.org/abs/2404.13076), NeurIPS (2024), provides evidence
of self-preference. Vendor diversity is a practical safeguard against
correlated judgment, not a guarantee of correctness or statistical independence.
