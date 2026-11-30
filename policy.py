import json
from pathlib import Path

def violations(config):
    errors = []
    resources = config.get("resource", {})
    for name, subnet in resources.get("aws_subnet", {}).items():
        if subnet.get("map_public_ip_on_launch") is not False:
            errors.append(f"{name}: public IP assignment")
    for name, group in resources.get("aws_security_group", {}).items():
        for rule in group.get("ingress", []):
            if "0.0.0.0/0" in rule.get("cidr_blocks", []) or "::/0" in rule.get("ipv6_cidr_blocks", []):
                errors.append(f"{name}: open ingress")
    if resources.get("aws_internet_gateway"):
        errors.append("Unexpected internet gateway")
    return errors

if __name__ == "__main__":
    errors = violations(json.loads(Path("main.tf.json").read_text()))
    print("\n".join(errors) if errors else "Static guardrails passed")
    raise SystemExit(bool(errors))
