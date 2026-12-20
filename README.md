# Identity & Zero Trust Architecture

I approached identity security as a decision problem: establishing who a principal is does not establish what that principal should be permitted to do.

This independent reference separates workload federation from contextual authorisation. Terraform illustrates narrowly scoped GitHub Actions federation into Azure and AWS; the Python engine models human access decisions offline. Neither component deploys or modifies a live identity environment during validation.

## Validation

Run `python3 -m unittest discover -s tests -v` from the repository root. Terraform roots can be initialised with `terraform init -backend=false` and checked with `terraform validate`.

The engine consumes already verified identity and context attributes; it does not authenticate users, verify tokens or enforce decisions on cloud resources. Production integration requires trusted attribute sources, policy administration, audit and continuous enforcement.
