<p align="center">
  <img src="assets/readme/hero.png" alt="Exam Prep：散落的课程笔记汇成知识总结、模拟卷和答案解析三本复习册" width="100%" />
</p>

<h1 align="center">Exam Prep · 期末复习助手</h1>

<p align="center">用 Codex 或 Claude Code 把课件和往年卷整理成复习讲义与模拟卷。<br />做完可以按题批改，再练一遍出错的步骤。</p>

<p align="center">
  <a href="https://github.com/CuiLikun/exam-prep-skill/actions/workflows/validate.yml"><img src="https://github.com/CuiLikun/exam-prep-skill/actions/workflows/validate.yml/badge.svg" alt="辅助脚本自动检查" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-23483F" alt="MIT License" /></a>
</p>

<p align="center">
  <a href="#outputs">看一套样卷</a> ·
  <a href="#quick-start">安装试用</a> ·
  <a href="#review">交卷批改</a> ·
  <a href="#study-modes">选择复习模式</a> ·
  <a href="#formats">资料格式</a> ·
  <a href="#faq">常见问题</a>
</p>

<a id="outputs"></a>

## 看一套样卷

这套线性代数练习取材于仓库里的课程笔记和两份虚构往年卷。想试试难度，可以直接打开中间的模拟卷，留出 **25 分钟**，做完再看右侧的评分点。

<table>
  <tr>
    <td width="33%" valign="top">
      <a href="examples/mini-course/preview/knowledge-summary.pdf"><strong>知识总结 PDF</strong></a><br />
      <sub>公式条件、例题、自测与来源</sub><br /><br />
      <a href="examples/mini-course/preview/knowledge-summary.pdf"><img src="assets/readme/summary-preview.png" alt="真实样例 PDF：知识总结，含公式条件、完整例题和来源" width="100%" /></a>
    </td>
    <td width="33%" valign="top">
      <a href="examples/mini-course/preview/mock-exam-01.pdf"><strong>模拟试卷 PDF</strong></a><br />
      <sub>两道大题，共 20 分</sub><br /><br />
      <a href="examples/mini-course/preview/mock-exam-01.pdf"><img src="assets/readme/exam-preview.png" alt="真实样例 PDF：模拟试卷第一页，含题目、分值与作答空间" width="100%" /></a>
    </td>
    <td width="33%" valign="top">
      <a href="examples/mini-course/preview/mock-exam-01-answers.pdf"><strong>答案解析 PDF</strong></a><br />
      <sub>推导过程、分步评分与易错点</sub><br /><br />
      <a href="examples/mini-course/preview/mock-exam-01-answers.pdf"><img src="assets/readme/answers-preview.png" alt="真实样例 PDF：独立答案，含推导、评分点与易错提醒" width="100%" /></a>
    </td>
  </tr>
</table>

为什么考方程组？两份样卷各有一道相关题。考点分析保留了原卷题号，方便回查选题依据。[查看考点分析](examples/mini-course/preview/exam-analysis.md) · [查看课程笔记和原卷](examples/mini-course/materials/)

<a id="quick-start"></a>

## 安装与试用

### 1. 在终端安装技能

**安装环境**　Git、Python 3.10 或更高版本，以及能读取本地文件的 Codex 或 Claude Code。

```bash
git clone https://github.com/CuiLikun/exam-prep-skill.git
cd exam-prep-skill
python scripts/install.py --tool codex
```

使用 Claude Code 时，把最后一行的 `codex` 换成 `claude`。两种工具都用时，换成 `both`。

**导出 PDF**　可使用带 CTeX 和 Fandol 字体的 XeLaTeX，或助手环境中已有的 PDF 导出工具。

### 2. 在助手对话中试跑示例

安装后，在仓库根目录打开一个新的 Codex 会话，发送下方请求。使用 Claude Code 时，将第一行换成 `/exam-prep`。仓库已附课程笔记和两份虚构样卷，可以直接试用。

```text
$exam-prep
请读取 examples/mini-course/materials，以课程笔记为考试范围。
参考两份样卷的形式，出一套 20 分、25 分钟的新题。
把知识总结、模拟卷和独立答案解析导出为 PDF，保存到 exam-prep-output/demo。
```

完成后，在 `exam-prep-output/demo/` 打开 `mock-exam-01.pdf` 作答，再用 `mock-exam-01-answers.pdf` 核分。[示例材料](examples/mini-course/materials/) · [完整请求与核对要点](examples/mini-course/request.md)

### 3. 换成自己的课程资料

把大纲、课件、笔记和已有的往年卷放在助手能读取的目录里，保留原有文件名和子目录即可。把下方请求中的路径换成你的资料目录，再按实际情况调整考试范围、时长和薄弱章节。

```text
$exam-prep
请读取 ./materials/线性代数 里的资料和往年卷。
范围是第 1–5 章，闭卷，100 分，120 分钟。
我还有 5 天，特征值和二次型比较薄弱。

使用系统复习模式，讲解详细一些，模拟卷贴近往年难度。
生成知识总结、一套模拟卷和单独的答案解析，均为 PDF。
输出到 ./exam-prep-output/线性代数。
```

没给出分值或时长时，助手会先查课程材料和有效样卷，并在考点分析中注明仍需采用的练习设定。

<details>
<summary><strong>安装路径、旧版 Codex 与更新方式</strong></summary>

| 工具 | 默认用户目录 | 调用 |
| --- | --- | --- |
| Codex | `~/.agents/skills/exam-prep/` | `$exam-prep` |
| Claude Code | `~/.claude/skills/exam-prep/` | `/exam-prep` |

路径说明参见 [Codex 官方文档](https://learn.chatgpt.com/docs/build-skills) 与 [Claude Code 官方文档](https://code.claude.com/docs/en/skills)。若版本使用 `~/.codex/skills` 或自定义目录，可指定技能的父目录：

```bash
python scripts/install.py --tool codex --dest "~/.codex/skills"
```

项目级安装将 `--dest` 设为课程项目的 `.agents/skills` 或 `.claude/skills`；自定义目录一次仅对应一个工具。也可直接复制整个 `skills/exam-prep` 文件夹。

**更新已安装的技能**　在仓库根目录运行以下命令。按原来的安装方式选择 `codex`、`claude` 或 `both`，自定义目录也沿用原来的 `--dest`。

```bash
git pull --ff-only
python scripts/install.py --tool codex --update
```

安装器将旧版本和本地修改一起备份到与技能父目录同级的 `exam-prep-backups/`，并打印备份位置。例如默认 Codex 安装的备份位于 `~/.agents/exam-prep-backups/`。新版本使用仓库中的文件。需要沿用的个人修改可以从备份取回。更新后重新打开会话。

</details>

<a id="review"></a>

## 交卷批改与错题复练

在出卷的对话中贴上题号和作答。只做了一题也可以交。

> 我只交第 1 题。请按原卷的评分点给分，指出我从哪一步开始出错，再给一道复练题。等我做完再给答案。

用上面的线性代数样卷试一次，就能看到分次交卷时怎样计算成绩。

| 作答进度 | 成绩 | 反馈 |
| --- | --- | --- |
| 只交第 1 题 | **7/10**，另有 10 分待评 | 从行列式为零直接推出无解，漏掉了相容性判断 |
| 补交第 2 题 | 本题 **9/10**，全卷 **16/20** | 特征向量取法不同也能得分，通式还缺一次代入检验 |
| 看完解析后订正 | 原成绩保留 | 记录已补上的步骤，再换一道题检验能否独立完成 |

可以继续说“今晚有 35 分钟，明天有 20 分钟，按我刚才丢的 4 分安排复习，把核对答案的时间也算进去”。[复制两次作答试一遍](examples/mini-course/request.md#review)

<details>
<summary><strong>分数和考试时长怎样核对？</strong></summary>

助手根据解题过程判分。对逐题加分的试卷，内置脚本还能核对步骤分、小问分、全卷总分和预留时间，并合计同一次作答的得分。同题同分重复提交只计一次，分数冲突或混入另一套卷时会提示核对。

在仓库根目录运行这条命令即可复核第一批成绩，只需 Python 3.10 或更高版本。

```bash
python skills/exam-prep/scripts/check_exam.py examples/mini-course/preview/mock-exam-01.rubric.json --scores examples/mini-course/preview/partial-scores.json
```

[样卷核对表](examples/mini-course/preview/mock-exam-01.rubric.json) · [分值和时间核对规则](skills/exam-prep/references/scoring.md)

</details>

<a id="study-modes"></a>

## 选择复习模式

在对话里说“我想系统复习”或“给我一套限时练习”即可。默认采用系统复习，也可以只要其中一种成果。

| 模式 | 适合此刻的你 | 总结与练习的侧重点 |
| --- | --- | --- |
| **系统复习** `balanced` | 想把课程完整串起来 | 章节依赖 → 概念与条件 → 方法与例题 → 综合自测 |
| **考前速记** `sprint` | 基础已学过，需要快速回顾 | 速查表、适用条件、容易混淆的点；保留范围缺口说明 |
| **限时自测** `practice` | 希望用一套卷检查掌握程度 | 标准题面、充足作答空间、分离的解析与错因分类 |

<details>
<summary><strong>调整讲解深度、试卷难度与套数</strong></summary>

可以把下面几行加到请求里。示例列出默认值。

```yaml
STUDY_MODE: balanced          # balanced | sprint | practice
EXPLANATION_DEPTH: standard   # compact | standard | detailed
EXAM_DIFFICULTY: aligned      # aligned | foundation | challenge
MOCK_COUNT: 1
```

`aligned` 优先参考有效真题；资料不足时明确采用练习设定。`challenge` 增加推理与迁移要求，仍遵守考试范围。所有模式都保留来源、公式条件和答案核验。

</details>

<details>
<summary><strong>三个可以直接套用的请求</strong></summary>

**高数 · 查缺补漏**

> 我还有一周。按大纲整理积分部分，重点解释换元与分部积分的选择依据；给出完整例题，再出一套中等难度综合卷。

**数据结构 · 限时自测**

> 根据课件和近三年试卷出两套卷。保留算法题和复杂度分析，写明输入规模与边界条件。样例能运行时请验证，答案单独保存。

**管理学 · 论述训练**

> 按教师范围整理概念辨析和案例分析。给出论点、依据、推理及评分维度，接受有依据的替代观点，避免只给一份范文。

</details>

<a id="formats"></a>

## 支持的资料格式

| 材料 | 处理方式 | 依赖或注意事项 |
| --- | --- | --- |
| PDF、扫描卷、照片、手写笔记 | 文字提取、视觉识别或 OCR | 公式、负号、上下标和图表须核对 |
| Word、PPT、Excel | 结构解析，必要时转换副本 | 兼顾备注、嵌入图、公式和单元格 |
| Markdown、TXT、HTML、CSV、代码 | 按编码和结构读取 | 保留章节、行号与表格语义 |
| 音频、视频 | 转录并关联时间戳、画面 | 需要环境中可用的转录与视频工具 |
| 压缩包、EPUB、未知格式 | 检查、分类，选择可用解析器 | 加密、损坏或不支持时列入未读清单 |

可以接收混合格式；每种格式是否能可靠解析，取决于宿主能力。安装技能不会安装所有解析器，不可读内容也不会被当成已经掌握的材料。详见 [文件处理规则](skills/exam-prep/references/ingestion.md)。

<a id="workflow"></a>

## 资料如何变成复习题

| 阶段 | 助手做什么 | 留下什么依据 |
| --- | --- | --- |
| **01 清点** | 识别文件类型、重复件与缺页 | 文件清单与读取状态 |
| **02 提取** | 按需解析、OCR 或转录，保留原始定位 | 页码、题号、幻灯片或时间戳 |
| **03 分析** | 对齐当前范围，映射知识点与独立试卷 | 考点表、统计分母、冲突与假设 |
| **04 总结** | 把知识写成可回忆、可应用的学习单元 | 概念、条件、方法、例题、自测 |
| **05 命题** | 先定蓝图，再出新题并完整求解 | 分值分配、答案、评分与核验记录 |
| **06 交付** | 排版、导出、查看页面并修正 | 三类 PDF 与编辑源文件 |

<details>
<summary><strong>输出目录与辅助脚本</strong></summary>

```text
exam-prep-output/<课程名>-<时间>/
├── knowledge-summary.pdf
├── mock-exam-01.pdf
├── mock-exam-01-answers.pdf
├── sources.json
├── exam-analysis.md
└── source/
```

从仓库根目录运行以下可选命令。第一条按文件路径和内容哈希建立清单，文件的初始状态为 `pending`。

```bash
python skills/exam-prep/scripts/inventory.py examples/mini-course/materials --output exam-prep-output/sources.json
```

补充资料后，可接续同一资料目录上次的阅读进度。把新清单写到另一位置，上次标为 `extracted` 或 `partial` 且路径、内容均未变化的原件会保留状态、已读范围、定位和问题记录。新增或修改的可读原件从 `pending` 开始，副本关系按本次扫描重新计算。

```bash
python skills/exam-prep/scripts/inventory.py examples/mini-course/materials --reuse-from exam-prep-output/sources.json --output exam-prep-output/round-2/sources.json
```

新清单的 `changes` 会列出本次新增、内容有变、此次未列出，以及因缺少哈希而待确认的路径。例如老师替换了同名大纲，可从 `content_changed` 找到它，复核受影响章节和题目。

编译已编写的 TeX（需要 XeLaTeX）：

```bash
python skills/exam-prep/scripts/build_pdf.py examples/mini-course/preview/knowledge-summary.tex --output exam-prep-output/knowledge-summary.pdf
```

</details>

<a id="quality"></a>

## 怎样核对结果

| 检查 | 具体要求 |
| --- | --- |
| **来源** | 重要结论能定位到文件与页、节或题号；外部补充单独标明 |
| **概念与公式** | 公式有条件，概念有边界，模糊 OCR 有待确认标记 |
| **真题统计** | 同卷副本合并，残卷不当作完整样本，频次有明确分母 |
| **试题与评分** | 新题先完整求解；步骤分、小问分与全卷总分一致 |
| **排版** | 中文和公式清晰，长题分页合理，题面与答案分开 |

例如，“某考点出现在 3/4 份可评估试卷”是可回查的统计；“今年必考”不是它能够给出的结论。行列式为零时，还需要判断方程组是否相容，不能省略条件直接写成“无解”。这些要求已写进技能的执行规则。

[技能说明](skills/exam-prep/SKILL.md) · [学习设计](skills/exam-prep/references/study-design.md) · [命题与核验](skills/exam-prep/references/assessment.md) · [批改与复练](skills/exam-prep/references/review.md) · [PDF 排版](skills/exam-prep/references/pdf-delivery.md)

<a id="faq"></a>

## 常见问题

<details>
<summary><strong>没有往年试卷，能用吗？</strong></summary>

可以。按大纲和课程资料设计练习，明确标为“按课程范围编制”，不会虚构历年频次或学校命题习惯。

</details>

<details>
<summary><strong>只需要一份总结，或者只需要试卷呢？</strong></summary>

直接说明交付范围。复习模式调整组织方式，用户的明确要求决定最终生成哪些文件。

</details>

<details>
<summary><strong>为什么还需要 PDF、OCR 等工具？</strong></summary>

Skill 告诉助手怎样做事，实际读取与导出仍由可用工具执行。缺少 PDF 引擎时，助手应保留源文件并明确“PDF 未生成”；不会把改后缀文件当作 PDF。若 Poppler 报 Missing language pack，需配置中文编码数据或使用其他可靠阅读器检查。

</details>

<details>
<summary><strong>我的资料会被额外上传吗？</strong></summary>

辅助脚本在本地运行。技能要求：未经授权，不额外上传到第三方 OCR 或转换服务。资料交给 Codex / Claude 本身时，仍受该产品的数据处理方式约束。实际课程资料和产物应放在被 Git 忽略的目录，分享前检查提交内容。

</details>

<details>
<summary><strong>能保证预测考题或提高多少分吗？</strong></summary>

不能。它帮助整理、练习和核验。历史频次、难度和学习建议有各自的证据边界，用户仍需核对关键内容并完成练习。

</details>

## 参与完善

欢迎带着脱敏后的真实失败案例提 [Issue](https://github.com/CuiLikun/exam-prep-skill/issues)：哪类资料读漏了、哪道题有歧义、哪个公式条件没写清，或者哪一页打印出了问题。

```bash
python -m unittest discover -s tests -v
```

测试覆盖资料清点、分值与时长核对、分次交卷、安装更新和 PDF 编译。缺少相应环境时会明确标记跳过的 PDF 或符号链接检查。

<details>
<summary><strong>项目地图</strong></summary>

```text
skills/exam-prep/       助手实际加载的技能与参考规则
scripts/install.py     Codex / Claude Code 安装器
examples/mini-course/   原创课程材料、分析、TeX 和 PDF
tests/                 辅助脚本行为测试
assets/readme/         原创封面与实际 PDF 预览
docs/visual-assets.md  插图生成提示词与视觉素材说明
```

</details>

---

文档呈现与可调参数的组织方式受到 [Taste Skill](https://github.com/Leonxlnx/taste-skill) 启发。本项目的课程复习规则、文字与封面均独立创作，与参考项目无隶属关系。封面插图由 AI 生成，三张成品预览取自仓库里的实际 PDF。[视觉素材与生成提示词](docs/visual-assets.md)

[MIT License](LICENSE) · 代码、技能说明与原创样例适用此许可；用户提供的教材、课件和试卷不在许可范围内。

## Contributors

- [CuiLikun](https://github.com/CuiLikun) 创建并维护本项目。
- OpenAI Codex 参与微型课程试用、资料清单续读、PDF 缺字检查及回归测试。
