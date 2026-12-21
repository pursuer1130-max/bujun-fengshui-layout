# 卜君风水布局

以书籍正文、已有案例和可观察空间关系为依据的中文Agent Skill。支持阳宅、阴宅知识学习、整体格局论证、实际图片标注和专业报告。

**v8.1.0** · 按阳宅或阴宅离线检索书籍研读笔记和专题，保留来源、阅读范围和相关章节。

**[在豆包试用卜君风水布局](https://github.com/pursuer1130-max/lizhoubazi/blob/main/docs/doubao.md#卜君风水布局)** · 复制示例到新对话，或下载[豆包插件包](downloads/doubao-fengshui-photo.zip)装到自己的账号。商店尚未上架。

## 国内 AI 快速入口

| 使用场景 | 直接使用 |
|---|---|
| 豆包、DeepSeek、腾讯元宝、Kimi、千问、文心助手、智谱清言、讯飞星火 | 打开[中文短提示词](https://raw.githubusercontent.com/pursuer1130-max/bujun-fengshui-layout/main/chat-cn.txt)，复制全文到新对话，再发问题。打不开时用[仓库文本](chat-cn.txt) |
| 阿里云百炼、腾讯 WorkBuddy 等带技能上传入口的环境 | 下载 [fengshui-photo.zip](https://raw.githubusercontent.com/pursuer1130-max/bujun-fengshui-layout/main/downloads/fengshui-photo.zip)，包内根目录含 `SKILL.md` |
| Qwen Code、Kimi Code CLI、TRAE 国内版、CodeBuddy、通义灵码等 | 见[国内 Agent 安装、MCP 设置与试用示例](docs/china-agents.md) |

```sh
npx skills add pursuer1130-max/bujun-fengshui-layout --skill fengshui-photo -a qwen-code kimi-code-cli trae-cn codebuddy lingma
```

可只保留实际使用的客户端标识。网页聊天版直接使用上面的中文提示词。

## 从 GitHub 调用

[技能入口](fengshui-photo/SKILL.md) · [纯聊天提示词](https://raw.githubusercontent.com/pursuer1130-max/bujun-fengshui-layout/main/fengshui-photo/portable/通用风水看图提示词.md) · [MCP 配置](examples/mcp.json) · [八字与起卦技能](https://github.com/pursuer1130-max/lizhoubazi)

### 方式一　安装 Agent Skills

在目标项目目录运行下列命令。需要 Git、Node.js 22.20+ 和 npx。[skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) 会按名称找到整个技能目录。

```sh
npx skills add pursuer1130-max/bujun-fengshui-layout --skill fengshui-photo -a codex
```

按需替换 `codex`，也可以用 `-a codex claude-code cursor gemini-cli github-copilot qwen-code openclaw opencode` 同时指定多个[目标](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)。默认安装到当前项目，加 `-g` 安装到用户目录。Windows 上无法创建符号链接时加 `--copy`。已有同名安装时先核对来源，保留本地改动。

不使用 Node.js 时，可下载仓库，把 [`fengshui-photo`](fengshui-photo/) 整个文件夹放到宿主的技能目录，保留脚本和参考资料。重新加载后可以这样提问。

> 使用 $fengshui-photo，店铺收银排队挡住正门，送货门在右后方。请查类似材料，比较两种可以试摆的方案。

### 方式二　通过 MCP 调用本地工具

将 [examples/mcp.json](examples/mcp.json) 里的 `fengshui-photo` 项合并进支持本地 stdio 的客户端配置。使用其他配置格式的客户端，启动命令填 `uvx`，参数按示例数组逐项填写。需要 [uv](https://docs.astral.sh/uv/guides/tools/)、Git 和 Python 3.10+。首次启动需联网拉取仓库与依赖。可将 `@main` 换成审核过的完整提交 SHA 固定源码版本。

用 `fengshui_lookup` 传入 `{"domain":"yang","query":"收银 卸货","limit":1}`，可定位 `COMV7-003` 和来源。`fengshui_cases` 查旧案例，`fengshui_guide` 读取研判规范。只传中文检索关键词，图片留在有视觉能力的宿主中处理。

服务只在本机通过标准输入输出通信，计算和查资料均无需 API 密钥，不向 GitHub 发送用户输入。宿主模型的对话记录与数据处理由所用平台决定。

### 方式三　让能读网页的 Agent 直接使用

复制下面这段话。若宿主不能打开链接，将[提示词全文](fengshui-photo/portable/通用风水看图提示词.md)粘贴到对话中。

> 请读取 https://raw.githubusercontent.com/pursuer1130-max/bujun-fengshui-layout/main/fengshui-photo/portable/通用风水看图提示词.md 并按其中的方法回答。若无法读取，请说明。店铺收银排队挡住正门，送货门在右后方。请查类似材料，比较两种可以试摆的方案。

没有看图工具时可以描述门、窗和家具的相对位置。没有编辑工具时只提供文字分析和标注建议。

## 阳宅与阴宅

- [阳宅](fengshui-photo/references/yangzhai.md)：住宅、别墅、高层单元、单间、办公室与店铺；从外局与门路连到主位、寝居、炊事、动静和方案代价。
- [阴宅](fengshui-photo/references/yinzhai.md)：墓地、墓园、历史墓园和骨灰安置空间；论远势近形、高山平洋、龙穴砂水向、明堂水口及观察基点，使用专用报告。
- 用户看图时实际标注并展示成品；纯知识与读书请求无需图片。图像能力和编辑工具由宿主提供。

## 实际读书范围

全文读本地《宅经》四库本上下卷网页转录，选读《阳宅十书》外形/福元/放水/内形相关篇、《葬书》《撼龙经》《疑龙经·上篇》段落；另读《相宅书叙》两叶和《雪心赋》个人录文选段。均未冒作影印底本校勘或全部传本通读。《阳宅三要》原刻仅核版本，正文未读。

读书记录：[阳宅](fengshui-photo/references/book-reading-yang.json) · [阴宅](fengshui-photo/references/book-reading-yin.json) · [书籍来源核查](fengshui-photo/references/book-source-checks.md)。

## 本地检索与测试

在仓库根目录用 Python 3.10+ 运行。前三条命令与单元测试只用标准库。

```sh
python -X utf8 fengshui-photo/scripts/case_library.py lookup --domain yang --query "收银 卸货" --limit 3
python -X utf8 fengshui-photo/scripts/case_library.py lookup --domain yin --query "平洋 水口" --limit 3
python -X utf8 fengshui-photo/scripts/case_library.py search --query "沙发床 通道" --limit 3
python -X utf8 tests/test_case_library.py
```

`lookup` 以空格切分关键词，按命中词数排序，分别返回 `hits` 证据笔记和 `guides` 导读位置。结果为 `partial` 时查看 `warnings`，`no_match` 表示当前查询未命中。`search` 和 `audit` 沿用旧案例账本。可另用 `uv run --no-editable python tests/check_mcp.py` 验证 MCP 工具。

## 知识与进度

已有案例研读目标为不少于 100,000 例，仍未完成。书目、篇卷、主题和检索命中数不计作已读案例。保留16类场景知识、12组外局/商业正文材料、6项方法比较、29项基础书目和9页古籍转录。旧账本60条材料中37条是合格具体短笔记；教学、实践自述、空间参照与研究样本分列。本轮读书新增案例数0，不代表训练了底层模型。

[技能入口](fengshui-photo/SKILL.md) · [整体研判](fengshui-photo/references/layout-assessment.md) · [十万目标实际进度](fengshui-photo/references/cases/corpus-progress.md) · [来源审计](fengshui-photo/references/cases/hundredk-sources.md)。

古《宅经》的阴阳分类按原书语境保留，不全数等同现代住宅/墓地。没有自动飞星、命卦、分金引擎；不从照片补造方位、年代或宅盘，不把传统断语当成已验证的人事因果。

## 许可与验证

[许可](LICENSE.md) · [第三方说明](THIRD_PARTY_NOTICES.md) · [验证范围](VALIDATION.md)。古籍转录保留贡献者、固定修订与适用许可。当前发行不含研究联系表图像或客户照片，仅保留原数据链接与历史读图记录。`SHA256SUMS`可核技能文件完整性。
