# Changelog

## [1.0.0] - 2026-05-05
### Features
- Initial release of Apex MCP Server
- 5 MCP tools: apex_think, apex_plan, apex_verify, apex_learn, apex_rules
- 2 MCP prompts: apex_think_prompt, apex_verify_prompt
- System 2 cognitive framework: Think -> Plan -> Verify -> Learn
- MECE problem decomposition (5 analytical dimensions)
- Adversarial verification with Red/Yellow/Green rating system
- Cognitive rule extraction and cross-session persistence
- Integration with Synapse for shared memory layer

### Design Rationale
- Framework-not-fill-in approach: provides analytical structure, AI fills in content
- Immutable specifications prevent scope creep during execution
- Adversarial check catches blind spots that self-review typically misses
- Shared storage with Synapse enables cross-session learning

### Notes & Caveats
- apex_verify is a structured analysis tool, not an automated code runner
- Adversarial mode requires careful prompting for best results
- Cognitive rules accumulate over time — initial sessions will have limited rules
