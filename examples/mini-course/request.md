# 用微型线性代数课程试跑一次

示例包含一份课程笔记和两份原创虚构样卷。按[首页安装步骤](../../README.md#quick-start)安装技能后，在仓库根目录启动 Codex，把下面整段发给助手。使用 Claude Code 时，将第一行换成 `/exam-prep`。

```text
$exam-prep
请读取 examples/mini-course/materials 内的全部材料。
只覆盖课程笔记中规定的范围。按虚构样卷的 20 分、25 分钟形式，
生成知识总结、一套有新意的模拟卷及单独答案解析，均为 PDF。
保留可编辑源文件、资料清单和真题统计，输出到 exam-prep-output/demo。
```

## 核对本次输出

打开 `exam-prep-output/demo/`，依次核对以下文件。

| 文件 | 核对什么 |
| --- | --- |
| `sources.json`、`exam-analysis.md` | 清单含三份材料。分析以两份独立的虚构样卷为分母；方程组在两卷中各出现一次，记作 2/2。这个频次只描述这两份卷。 |
| `knowledge-summary.pdf` | 范围以课程笔记为准，覆盖行列式、二元方程组、特征值与特征向量；矩阵幂只涉及笔记中的向量分解应用。二次型在范围外。 |
| `mock-exam-01.pdf` | 先独立作答。卷面标明 25 分钟，各题分值合计 20 分，答案单独存放。 |
| `mock-exam-01-answers.pdf` | 作答后按题号核对推导，检查各步评分能否加回该题总分。 |

仓库的[参考成品](preview/)可用来对照文件结构。每次试跑可以生成不同的新题。若环境缺少可用的 PDF 导出工具，检查助手是否保留了可编辑源文件并说明哪些 PDF 尚待生成。

<a id="review"></a>

## 用参考卷试一次批改

下面的作答对应仓库自带的[模拟卷](preview/mock-exam-01.pdf)。在仓库根目录打开助手，发送这段请求即可单独试用批改。

```text
请按 examples/mini-course/preview 里的模拟卷和配套评分点批改。我只交第 1 题。
(1) det=t−4，所以 t≠4 时可逆。
(2) 第二式减第一式的两倍得 (t−4)x₂=0，所以 x₂=0，x₁=3。
(3) t=4 时行列式为零，所以无解。
(4) 第一式乘二右端为 6，与 7 矛盾，所以无解。
我该先改哪一步？给我一道复练题，等我做完再给答案。
```

按原卷细则，第 1 题各小问应得 2、3、0、2 分，合计 7/10。第 2 题的 10 分待评。复练应让学生检验方程组是否相容，并保留独立作答的机会。

### 在同一对话中补交

```text
补交同一次练习的第 2 题，请合计全卷成绩。
(1) 特征方程是 (2−λ)²−1=0。λ=3 取 u=(2,2)ᵀ，λ=1 取 w=(1,−1)ᵀ。
(2) 令 v=au+bw，则 2a+b=4，2a−b=2，得到 a=1.5，b=1。
(3) Bⁿv=1.5×3ⁿu+w=(3ⁿ⁺¹+1,3ⁿ⁺¹−1)ᵀ。
今晚我有 35 分钟，明天有 20 分钟，请按实际失分安排复习。
```

第 2 题换用了成比例的特征向量，分解系数随之变化，前两问各得 3 分。第（3）问缺少题目要求的 `n=1` 检验，得 3/4。两批合计 **16/20**。复习任务应包括判断方程组是否相容，以及按题意检验通式。

<details>
<summary><strong>用本地脚本复核成绩</strong></summary>

在仓库根目录执行。脚本先检查样卷的分值和时间，再汇总已经评出的分数。

```bash
python skills/exam-prep/scripts/check_exam.py examples/mini-course/preview/mock-exam-01.rubric.json --scores examples/mini-course/preview/partial-scores.json
```

第一批应显示 `Graded: 7/10` 和待评的三个小问。下面的命令合并同一次作答的两批记录，应显示 `Final: 16/20`。

```bash
python skills/exam-prep/scripts/check_exam.py examples/mini-course/preview/mock-exam-01.rubric.json --scores examples/mini-course/preview/partial-scores.json --scores examples/mini-course/preview/supplement-scores.json
```

</details>
