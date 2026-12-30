"""Extension declaration, capabilities, health check for Adobe Acrobat Sign Connector."""
from __future__ import annotations
import json
from imperal_sdk import ChatExtension, Extension

ext = Extension(
    "adobe-acrobat-sign-connector",
    version="0.1.0",
    display_name="Adobe Acrobat Sign",
    icon="icon.svg",
    capabilities=["adobe_acrobat_sign:manage"],
    description="Official Imperal connector for Adobe Acrobat Sign (C30. Email Marketing & Newsletter). Manage operations securely."
)

chat = ChatExtension(ext)

# Declared secrets (migrated from imperal.json for SDK 6.21.0 build parity)
ext.secret(name='adobe_acrobat_sign_connections', description='Stored encrypted connections and credentials for adobe-acrobat-sign-connector', required=False)

@ext.health_check
async def health_check(ctx) -> dict:
    raw = await ctx.secrets.get("adobe_acrobat_sign_connections")
    try:
        count = len(json.loads(raw)) if raw else 0
    except Exception:
        count = 0
    return {
        "healthy": True,
        "detail": f"{count} Adobe Acrobat Sign connection(s) configured." if count else "Not connected yet."
    }
