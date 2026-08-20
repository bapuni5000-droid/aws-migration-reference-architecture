# AWS migration reference

Terraform starter files for a simple AWS migration layout.

The example creates a VPC and two public subnets. The accompanying notes describe how the
rest of an application migration could be approached.

## Before applying

Install Terraform and configure your AWS credentials through the normal AWS CLI mechanism.
Do not put credentials in this repository.

Check the plan first:

```bash
cd terraform
terraform init
terraform plan
```

Only run `terraform apply` after reviewing the resources and changing the defaults for the
environment you actually intend to use.

## Why this repository exists

The configuration is intentionally small. It is easier to start with a readable network
foundation and add ECS, RDS, logging and security controls as the application requirements
become clear.

## Project layout

- `terraform/` contains the Terraform network foundation
- `docs/` contains migration notes
- `ui/` contains the architecture viewer

## Architecture viewer

```bash
python ui/app.py
```

## Terraform

```bash
cd terraform
terraform init
terraform plan
```

Review the plan before applying anything to an AWS account. No credentials
are stored in the repository.
