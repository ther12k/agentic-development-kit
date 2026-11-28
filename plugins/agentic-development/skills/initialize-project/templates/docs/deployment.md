# Deployment design — [project]
Status / revision / approval: [actual]; distinguish proposed, provisioned and verified.

## Development
[Mermaid deployment diagram: Docker Compose services, bind mounts, ports, private network, persistent dev DB, setup and hot reload.]

## Test / CI
[Mermaid diagram: isolated run identity/network/volumes, runners, test DB, mandatory checks and artifacts.]

## Proposed production
[Mermaid diagram: ingress/TLS, application image, private networks, DB/storage, migration identity, secret store, registry, backup, external systems. No invented deployed resources.]

## Release and recovery
[Build and verify accepted image, SBOM/provenance as supported, promote immutable digest, approvals, migration order, readiness/smoke, monitoring, rollback compatibility, backup/restore.]

## Owner actions and verification
[Actual hosting, registry, plan and permission constraints, environment approvals; manual items and evidence links.]
