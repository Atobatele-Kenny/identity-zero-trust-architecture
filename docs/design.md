# Design and trust boundaries

Human access and workload access are separate paths. Human access requires verified authentication, MFA, managed device state, low risk and an explicit resource/action grant. Unknown risk and unknown grants deny access. This is an illustrative policy, not an Entra Conditional Access deployment.

Workloads use GitHub OIDC with exact repository and environment subjects. AWS assumes an existing GitHub OIDC provider and grants object reads under an artifacts prefix. Azure creates a managed identity and federated credential with container-scoped read access (the caller must supply an actual container scope). Neither configuration creates GitHub environment protection rules; require approved deployment branches and reviewers separately.

Threats include stolen sessions, untrusted context attributes, excessive grants, compromised workflows and environment misconfiguration. Short-lived federation removes the need for stored cloud access keys but does not eliminate credential theft or workflow compromise.

Validate issuer, audience, subject, expiry and signature through the cloud identity provider. Review effective permissions, environment protections and audit logs before deployment. No live authentication or access enforcement is tested here.
