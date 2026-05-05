"""
Apex (思鉴) — 认知架构 MCP 服务器

核心职责：
  让 AI 在动手前先慢思考——结构化分析问题、制定计划、自我验证答案。
  把 AI 的"快思考"升级为"慢思考"。

模块：
  - apex_think: 结构化前置分析（问题分解、假设清单、方案树、风险预判、成功标准）
  - apex_plan: 将分析转化为可执行规格说明书
  - apex_verify: 对抗性自我验证
  - apex_learn: 从经验中提炼认知规则，存到 Synapse 格式

数据存储：复用 Synapse 格式，存到 ~/.neuroforge/synapse/
"""

import json
import os
import glob
from datetime import datetime, timezone, timedelta
from typing import Any
from mcp.server.fastmcp import FastMCP

# ---------------------------------------------------------------------------
# Constants — 与 Synapse 共享存储
# ---------------------------------------------------------------------------

BASE_DIR = os.path.expanduser("~/.neuroforge/synapse")
RECORDS_DIR = os.path.join(BASE_DIR, "records")
RULES_DIR = os.path.expanduser("~/.neuroforge/apex/rules")

TZ_CN = timezone(timedelta(hours=8))

mcp = FastMCP("NeuroForge Apex")

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _now() -> str:
    return datetime.now(TZ_CN).strftime("%Y-%m-%dT%H:%M:%S+08:00")


def _today_prefix() -> str:
    return datetime.now(TZ_CN).strftime("%Y%m%d")


def _ensure_dirs():
    os.makedirs(RECORDS_DIR, exist_ok=True)
    os.makedirs(RULES_DIR, exist_ok=True)


def _synapse_next_id() -> str:
    """与 Synapse 兼容的 ID 生成。"""
    _ensure_dirs()
    prefix = _today_prefix()
    max_num = 0
    for fp in glob.glob(os.path.join(RECORDS_DIR, f"{prefix}-*.json")):
        basename = os.path.splitext(os.path.basename(fp))[0]
        parts = basename.split("-", 1)
        if len(parts) == 2 and parts[0] == prefix:
            try:
                num = int(parts[1])
                if num > max_num:
                    max_num = num
            except ValueError:
                continue
    return f"{prefix}-{max_num + 1:03d}"


def _synapse_save(type: str, content: str, tags: list[str] | None = None) -> dict:
    """保存一条记录到 Synapse 存储（兼容格式）。"""
    _ensure_dirs()
    record_id = _synapse_next_id()
    now = _now()
    record = {
        "id": record_id,
        "type": type,
        "status": "active",
        "tags": tags or [],
        "content": content,
        "created": now,
        "updated": now,
        "superseded_by": None,
    }
    path = os.path.join(RECORDS_DIR, record_id + ".json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(record, f, ensure_ascii=False, indent=2)
    return record


def _format_rule(rule: dict) -> str:
    """格式化一条认知规则为可读文本。"""
    lines = [
        f"rule: {rule['rule']}",
        f"context: {rule['context']}",
        f"source: {rule['source']}",
        f"created: {rule['created']}",
        f"tags: {json.dumps(rule.get('tags', []), ensure_ascii=False)}",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# MCP Tools
# ---------------------------------------------------------------------------


@mcp.tool()
def apex_think(question: str) -> str:
    """
    结构化前置分析：对复杂问题进行系统化思考。

    分析维度包括：
    1. 问题分解 — 拆成独立子问题
    2. 隐式假设 — 列出未被确认的假设
    3. 方案树 — 至少 2 个可行方案的概要
    4. 风险预判 — 最可能在哪个环节翻车
    5. 成功标准 — 做到什么程度算"完成"

    Args:
        question: 待分析的问题或任务描述

    Returns:
        结构化分析结果，同时自动保存到 Synapse
    """
    # 保存到 Synapse
    record = _synapse_save("decision", question, tags=["apex_think"])

    # 构建结构化分析框架（实际分析由调用方 AI 填充）
    think_framework = {
        "synapse_id": record["id"],
        "question": question,
        "analysis": {
            "problem_decomposition": [
                "此处填写问题分解结果",
                "将主问题拆为 2-5 个独立子问题",
                "每个子问题应相互独立、完全穷尽（MECE）",
            ],
            "implicit_assumptions": [
                "此处列出所有隐式假设",
                "标记哪些已确认、哪些待验证",
                "例：假设用户已安装 Python 3.10+",
            ],
            "solution_tree": [
                "方案 A：保守方案（低风险、低收益）",
                "方案 B：激进方案（高风险、高收益）",
                "方案 C：折中方案（推荐）",
            ],
            "risks": [
                "风险 1：...（概率/影响评估）",
                "风险 2：...（概率/影响评估）",
            ],
            "success_criteria": [
                "标准 1：可验证的结果定义",
                "标准 2：可量化的质量门槛",
            ],
        },
        "next_step": (
            "将上述 each 维度的占位内容替换为实际分析后，"
            "调用 apex_plan(spec=...) 生成执行规格"
        ),
        "message": (
            f"[Apex] Analysis framework saved to Synapse ({record['id']}). "
            f"Replace placeholder content with your analysis, then call apex_plan()"
        ),
    }

    return json.dumps(think_framework, indent=2, ensure_ascii=False)


@mcp.tool()
def apex_plan(spec: str) -> str:
    """
    将分析结果转化为可执行规格说明书。

    每个执行步骤绑定验证条件，包含"完成定义"（Definition of Done）检查清单。

    Args:
        spec: 规格描述，通常是 apex_think 的分析输出加上具体的执行方案

    Returns:
        可执行规格说明书 JSON，包含步骤、验证条件和 DoD 清单
    """
    record = _synapse_save("decision", spec, tags=["apex_plan"])

    plan = {
        "synapse_id": record["id"],
        "specification": spec,
        "steps": [],
        "dod_checklist": [
            "所有测试通过",
            "代码审查完成",
            "文档已更新",
            "无回归问题",
        ],
        "constraints": [
            "规格一旦确认，执行阶段不允许修改",
            "如需修改规格，必须显式回退到规划阶段",
        ],
        "status": "locked",
        "message": (
            f"[Apex] Specification locked ({record['id']}). "
            f"Follow steps in order. Use apex_verify() after each step."
        ),
    }

    return json.dumps(plan, indent=2, ensure_ascii=False)


@mcp.tool()
def apex_verify(task_spec: str, implementation: str) -> str:
    """
    对抗性自我验证：用 Adversary 视角找出问题。

    从对立角度审查实现，找出：
    - 🔴 致命问题（必须修复）
    - 🟡 可疑之处（需要解释或修改）
    - 🟢 通过（明确认可）

    Args:
        task_spec: 任务规格说明
        implementation: 实现描述（代码、配置、文档等）

    Returns:
        对抗审查结果
    """
    verify_framework = {
        "spec": task_spec,
        "implementation": implementation[:2000],
        "adversary_review": {
            "red_critical": [
                "待填写：致命问题列表",
                "必须修复后才能继续",
                "例：忘记处理空指针异常",
            ],
            "yellow_suspicious": [
                "待填写：可疑项列表",
                "需要解释或修改",
                "例：使用了已弃用的 API",
            ],
            "green_passed": [
                "待填写：明确认可项",
                "符合规格且实现正确",
            ],
        },
        "verdict": "PENDING",
        "rules": [
            "🔴 必须逐条处理，不能跳过",
            "🟡 可选择解释后保留或修改",
            "🟢 全部通过才能标记完成",
        ],
        "message": (
            "Replace placeholder review items with actual findings. "
            "All 🔴 items must be resolved before marking complete."
        ),
    }

    return json.dumps(verify_framework, indent=2, ensure_ascii=False)


@mcp.tool()
def apex_learn(
    experience: str,
    context: str = "",
    tags: list[str] | None = None,
) -> str:
    """
    从经验中提炼认知规则，存储到认知规则库（与 Synapse 兼容格式）。

    输入的 experience 应该是一个具体的经验教训，经过提炼后变成可迁移的认知规则。

    Args:
        experience: 经验描述（发生了什么、什么做法有效/无效）
        context: 适用场景（什么情况下这条规则适用）
        tags: 标签，用于检索过滤

    Returns:
        认知规则存储结果
    """
    _ensure_dirs()
    tags = tags or []
    rule_id = _synapse_next_id()

    # 同时保存到两个地方：
    # 1. Synapse 格式（一般搜索）
    # 2. Apex 规则库（针对性检索）
    rule = {
        "id": rule_id,
        "rule": experience.strip(),
        "context": context.strip() or "通用",
        "source": "apex_learn",
        "tags": tags,
        "created": _now(),
    }

    # 保存到 Synapse
    _synapse_save("decision", f"认知规则: {experience}", tags=["apex_learn"] + tags)

    # 保存到 Apex 规则库
    rule_path = os.path.join(RULES_DIR, f"{rule_id}.json")
    with open(rule_path, "w", encoding="utf-8") as f:
        json.dump(rule, f, ensure_ascii=False, indent=2)

    return json.dumps(
        {
            "rule_id": rule_id,
            "rule": experience,
            "context": context or "通用",
            "tags": tags,
            "formatted": _format_rule(rule),
            "message": f"[Apex] Cognitive rule saved ({rule_id}). "
            f"It will be available for future tasks.",
        },
        indent=2,
        ensure_ascii=False,
    )


@mcp.tool()
def apex_rules(query: str = "", limit: int = 10) -> str:
    """
    检索已存储的认知规则。

    Args:
        query: 关键词搜索（在规则内容和上下文中搜索）
        limit: 最大返回条数

    Returns:
        匹配的认知规则列表
    """
    _ensure_dirs()
    results: list[dict] = []
    query_lower = query.lower() if query else ""

    for fp in glob.glob(os.path.join(RULES_DIR, "*.json")):
        try:
            with open(fp, "r", encoding="utf-8") as f:
                rule = json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            continue

        if query_lower:
            search_text = (
                rule.get("rule", "") + " " + rule.get("context", "")
            ).lower()
            if query_lower not in search_text:
                continue

        results.append(rule)

    results.sort(key=lambda r: r.get("created", ""), reverse=True)
    results = results[:limit]

    if not results:
        return json.dumps(
            {"count": 0, "rules": [], "message": "No matching rules found."},
            indent=2,
            ensure_ascii=False,
        )

    return json.dumps(
        {
            "count": len(results),
            "rules": [
                {
                    "id": r["id"],
                    "rule": r["rule"],
                    "context": r.get("context", ""),
                    "tags": r.get("tags", []),
                    "created": r.get("created", ""),
                }
                for r in results
            ],
        },
        indent=2,
        ensure_ascii=False,
    )


# ---------------------------------------------------------------------------
# MCP Prompts
# ---------------------------------------------------------------------------


@mcp.prompt()
def apex_think_prompt() -> str:
    """
    引导 AI 进行结构化思考的 prompt 模板。
    适合在开始复杂任务前注入，触发 System 2 慢思考。
    """
    return """## System 2 慢思考模式（Apex Think）

在开始执行前，请先完成以下结构化分析：

### 1. 问题分解
将当前任务拆成 2-5 个相互独立的子问题：
- 子问题 1：...
- 子问题 2：...
- ...

### 2. 隐式假设清单
列出所有你正在做的假设（未经验证的）：
- [ ] 假设 1：...
- [ ] 假设 2：...

### 3. 方案树
列出至少 2 种可行的实现方案：
- 方案 A（保守）：...
- 方案 B（激进）：...

### 4. 风险预判
最可能在哪个环节出问题？
- 风险 1（概率×影响）：...
- 风险 2（概率×影响）：...

### 5. 成功标准
做到什么程度算"完成"？
- [ ] 标准 1
- [ ] 标准 2

---

分析完成后，再开始执行。不要跳过分析直接动手。
"""


@mcp.prompt()
def apex_verify_prompt() -> str:
    """
    对抗审查 prompt 模板。
    让 AI 从 Adversary 视角审查自己的输出，找出问题。
    """
    return """## Adversary 模式 — 对抗性自我审查

你现在不是执行者，而是 **Adversary（对抗审查者）**。
你的唯一任务是找出当前实现中的所有问题。

审查分级：
- 🔴 **致命问题**：功能错误、安全漏洞、数据丢失风险
- 🟡 **可疑之处**：代码异味、边界情况未处理、性能问题
- 🟢 **通过**：实现正确、符合规格

审查规则：
1. 逐条列出问题，不得笼统说"看起来没问题"
2. 每个 🔴 必须解释为什么是致命问题
3. 每个 🟡 必须建议修复方案
4. 完成之前，检查：边界条件、错误处理、安全、性能、可维护性

开始审查：
"""


# ---------------------------------------------------------------------------
# Entrypoint
# ---------------------------------------------------------------------------


def main() -> None:
    _ensure_dirs()
    mcp.run()


if __name__ == "__main__":
    main()
