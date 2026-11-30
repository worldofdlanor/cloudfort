# CloudFort

An AWS network foundation defined in Terraform JSON. Two private subnets share an isolated route table; no internet gateway or public IP assignment is configured. A small Python policy check catches several common configuration mistakes.

## Run

```sh
python policy.py
python -m unittest -v
terraform init -backend=false
terraform validate
```

Python 3.10+ and Terraform 1.5+ are required for the respective checks. No AWS resources are created by these commands. An actual plan or deployment requires an authorized account and cost review.

## Design notes

The isolated network intentionally has no outbound internet route. This is a starting point for private workloads, not a complete production environment. The policy script checks this specific configuration shape; it does not replace a full IaC scanner.

The Python checks were run locally. Terraform validation is configured in CI but live AWS deployment has not been performed.

Development note: AI-assisted implementation; reproducible examples and tests are included.
