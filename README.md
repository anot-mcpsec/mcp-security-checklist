# MCP Security Checklist

A practical checklist for securing Model Context Protocol servers before they touch production systems.

MCP servers connect AI agents to tools like databases, files, APIs, shell commands, CRMs, and internal systems. That creates a new security surface: model-controlled tool calls reaching real infrastructure.

I maintain a public checklist for common MCP risks:

- missing authentication
- command injection
- SSRF
- path traversal
- unsafe credential handling
- tool poisoning
- weak human-confirmation boundaries
- poor audit logging

## Checklist

Read the checklist here:

https://gist.github.com/anot-mcpsec/29d561354e6b91aae3a0a8c32f76629e

## What I review

For an authorized MCP Security Triage, I review:

- MCP server authentication and token handling
- tool argument validation
- file and network boundaries
- SSRF protections
- shell / command execution risks
- path traversal risks
- credential exposure
- tool poisoning exposure
- human confirmation gates
- audit logging

## Scope

I only do authorized, read-only reviews.

No production access.  
No unauthorized scanning.  
No exploit testing without written permission.  
No end-user data.  

## Contact

Anot  
MCP Security & AI Integration  
Email: anot.mcpsec@gmail.com  
GitHub: https://github.com/anot-mcpsec
