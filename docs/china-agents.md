# 卜君风水布局 · 国内 AI 接入

[中文短提示词](../chat-cn.txt) · [完整版](../fengshui-photo/portable/通用风水看图提示词.md) · [下载技能包](https://raw.githubusercontent.com/pursuer1130-max/bujun-fengshui-layout/main/downloads/fengshui-photo.zip) · [另一项技能](https://github.com/pursuer1130-max/lizhoubazi/blob/main/docs/china-agents.md)

## 网页和手机聊天

可在 [DeepSeek](https://chat.deepseek.com/)、[豆包](https://www.doubao.com/chat/)、[腾讯元宝](https://yuanbao.tencent.com/)、[Kimi](https://www.kimi.com/zh/)、[千问](https://www.qianwen.com/)、[百度文心助手](https://wenxin.baidu.com/)、[智谱清言](https://www.chatglm.cn/) 或 [讯飞星火](https://xinghuo.xfyun.cn/) 尝试。

1. 复制[中文短提示词](https://raw.githubusercontent.com/pursuer1130-max/bujun-fengshui-layout/main/chat-cn.txt)全文到新对话。若平台支持附件，也可上传保存的 TXT，并请它先读取文件。
2. 发送问题，例如“小店进门左侧是收银台，顾客排队时会挡正门，右后方要卸货。请给两种先试摆再决定的方案。”
3. 能看图时再附遮去人名、门牌与地址的照片。无图也能从文字分析动线。只读提示词时没有随包案例库，不能声称检索过原案。

能访问 GitHub 的聊天助手也可直接使用以下请求。

> 请先读取 https://raw.githubusercontent.com/pursuer1130-max/bujun-fengshui-layout/main/chat-cn.txt 。读不到时请告诉我，读到后按文中约定回答。小店进门左侧是收银台，顾客排队时会挡正门，右后方要卸货。请给两种先试摆再决定的方案。

平台能否读链接、长文本或图片取决于具体版本和账号。也可在扣子、Dify 等自建应用的角色指令区粘贴提示词，把个人资料留在当次会话。不要把私宅照片、生日或 API 密钥写进公开仓库。

## 上传技能包

使用[独立技能 ZIP](https://raw.githubusercontent.com/pursuer1130-max/bujun-fengshui-layout/main/downloads/fengshui-photo.zip)，不要上传整个仓库的源码压缩包。下载的文件里直接包含 `SKILL.md`、`scripts/` 和 `references/`。如果网络限制了 GitHub Raw，可打开[仓库中的 ZIP](../downloads/fengshui-photo.zip)再下载，或在能联网的设备上下载后离线转移。

- [阿里云百炼](https://help.aliyun.com/zh/model-studio/skill-create) 的技能创建接口要求 ZIP 根目录直接包含 `SKILL.md`。按平台说明上传文件、创建技能，待审核通过后再挂载。
- [腾讯 WorkBuddy](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) 在技能页选择“添加技能 → 上传技能”，选择本地技能包。
- 平台若只接受文件夹，解压到名为 `fengshui-photo` 的目录，确认其下一层就是 `SKILL.md`。命令行工具用 Python 3.10+，不需要启动 MCP。云端运行时资料处理以所选平台为准。

## 从 GitHub 安装到编程 Agent

安装 Git 和 Node.js 22.20+ 后，在需要使用技能的项目目录执行。只选一种客户端时，保留 `-a` 后对应的一项即可。

```sh
npx skills add pursuer1130-max/bujun-fengshui-layout --skill fengshui-photo -a qwen-code kimi-code-cli trae-cn codebuddy lingma qoder-cn minimax-code iflow-cli zcode codearts-agent --copy
```

| 客户端 | [skills CLI 标识](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) | 项目技能目录 |
|---|---|---|
| 千问 Qwen Code | `qwen-code` | `.qwen/skills/` |
| Kimi Code CLI | `kimi-code-cli` | `.agents/skills/` |
| TRAE 国内版 | `trae-cn` | `.trae/skills/` |
| 腾讯 CodeBuddy | `codebuddy` | `.codebuddy/skills/` |
| 通义灵码 | `lingma` | `.lingma/skills/` |
| Qoder 国内版 | `qoder-cn` | `.qoder/skills/` |
| MiniMax Code | `minimax-code` | `.minimax/skills/` |
| iFlow CLI | `iflow-cli` | `.iflow/skills/` |
| ZCode | `zcode` | `.zcode/skills/` |
| 华为 CodeArts Agent | `codearts-agent` | `.codeartsdoer/skills/` |

安装后在目标目录确认 `fengshui-photo/SKILL.md` 存在，重新加载技能。可直接说“请用 fengshui-photo 处理下面的问题”。只有聊天框时无需安装 CLI。

## 本地 MCP

已有 [uv](https://docs.astral.sh/uv/guides/tools/) 和 Git 时，支持本地 stdio 的工具客户端可用 [MCP 配置](../examples/mcp.json)。已有配置请保留，只合并 `mcpServers` 下的 `fengshui-photo` 服务项。首次启动需要下载代码与依赖。

| 客户端 | 设置位置 |
|---|---|
| [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/developers/tools/mcp-server/) | 项目 `.qwen/settings.json` |
| [Kimi Code CLI](https://moonshotai.github.io/kimi-code/en/customization/mcp.html) | 项目 `.kimi-code/mcp.json`，用 `/mcp` 检查 |
| [TRAE 国内版](https://docs.trae.cn/ide_add-mcp-servers?_lang=zh) | 启用项目级 MCP 后使用 `.trae/mcp.json` |
| [CodeBuddy IDE](https://www.codebuddy.ai/docs/ide/User-guide/MCP) | 在设置中添加 MCP，服务项选择 `stdio`，需要时增加 `"type": "stdio"` |
| [Qoder](https://docs.qoder.com/user-guide/chat/model-context-protocol) | 在 MCP 设置选择 STDIO，按示例分别填命令和参数 |

用虚构数据验证连接。调用 `fengshui_lookup`，参数 `{"domain":"yang","query":"收银 卸货","limit":1}`。应返回 `COMV7-003` 及出处。阴宅可尝试 `{"domain":"yin","query":"平洋 水口"}`。图片不传给检索服务。

本项目验证了 skills CLI 的目标目录安装、技能文件和本地 MCP 协议调用。未逐一登录这些产品、提交平台审核或实测各模型的回答质量。

## 维护上传包

更新技能后，先提交所需源文件，再从该提交重新打包。这样不会误收未跟踪的个人资料。以下命令在仓库根目录运行。

```sh
git -c core.autocrlf=false archive --format=zip -9 --output=downloads/fengshui-photo.zip HEAD:fengshui-photo
python -X utf8 tests/test_skill_zip.py
```
