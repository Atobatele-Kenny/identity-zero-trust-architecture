"""Offline reference authorisation policy for human access."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Context:
    authenticated: bool
    mfa: bool
    managed_device: bool
    risk: str
    roles: frozenset[str]

@dataclass(frozen=True)
class Request:
    resource: str
    action: str

GRANTS = {
    "reader": frozenset({("documents", "read")}),
    "editor": frozenset({("documents", "read"), ("documents", "write")}),
    "auditor": frozenset({("audit", "read")}),
}

def decide(context: Context, request: Request) -> tuple[bool, str]:
    if context.authenticated is not True:
        return False, "authentication_required"
    if context.risk != "low":
        return False, "risk_not_accepted"
    if context.mfa is not True or context.managed_device is not True:
        return False, "context_requirements_not_met"
    if not any((request.resource, request.action) in GRANTS.get(role, ()) for role in context.roles):
        return False, "no_explicit_grant"
    return True, "explicit_grant"
