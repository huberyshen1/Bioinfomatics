# 经典序列比对与索引算法手写项目 (Bioinformatics Algorithms Scratch)

这是一个专为生物学/计算机科学背景学生设计的高级算法挑战项目。在这个项目中，你将不使用任何第三方比对库，纯手写实现生物信息学中最基础的**序列比对（DP）**与**基因组索引（BWT/FM-Index）**算法。

---

## 📂 项目结构

```text
.
├── alignment.py        # 🧪 双序列比对算法 (Needleman-Wunsch & Smith-Waterman) - 待你实现
├── indexing.py         # 🧬 基因组索引算法 (BWT & FM-Index) - 待你实现
├── utils.py            # 🛠️ 辅助工具 (FASTA解析、对齐结果美化、模拟Reads生成) - 已实现
├── test_project.py     # 🚥 单元测试脚本 (使用 unittest) - 已实现
├── profile_project.py  # 📊 性能与内存开销分析脚本 - 已实现
└── README.md           # 📖 项目指南文档 - 本文档
```

---

## 🚀 挑战指南

请按照以下顺序逐步完成代码实现与验证：

### 第一阶段：双序列比对 (Dynamic Programming)
1. **打开 [alignment.py](file:///C:/Users/Administrator/Desktop/Bioinformatics/alignment.py)**。
2. **实现 `NeedlemanWunsch` 类**：
   * 在 `align` 方法中，初始化一个二位得分矩阵。
   * 编写双重循环填充矩阵（根据 Match, Mismatch, Gap 得分规则）。
   * 编写回溯算法从右下角向左上角移动，拼接比对字符串。
3. **实现 `SmithWaterman` 类**：
   * 逻辑与 NW 类似，但首行首列初始化为 0。
   * 递推公式中与 0 取 `max`，矩阵值不能小于 0。
   * 回溯从矩阵中的**最大值坐标**开始，回溯到值为 0 时终止。
4. **验证**：
   * 在控制台运行测试：`python -m unittest test_project.TestAlignmentAlgorithms`
   * 你也可以自己写几行脚本，调用 `utils.pretty_print_alignment` 来可视化比对出的序列对齐图。

### 第二阶段：基因组 BWT 索引 (FM-Index)
1. **打开 [indexing.py](file:///C:/Users/Administrator/Desktop/Bioinformatics/indexing.py)**。
2. **实现后缀数组 `_build_suffix_array`**：
   * 简单实现可以直接用 Python 的 `sorted` 函数对后缀进行排序，保存每个后缀在原字符串中的起始位置。
3. **实现 BWT 变换 `_build_bwt`**：
   * 遍历后缀数组的值，依次取每个后缀前一个位置的碱基字符（若越界则为 `$`），拼接成 BWT 串。
4. **实现字典序计数 `_build_C_array`**：
   * 统计参考序列中每个字符（`$`, `A`, `C`, `G`, `T`）的出现频数，计算出小于该碱基的累加字符数。
5. **实现 Occ 表 `_build_occ_table`**：
   * 这是一个包含各碱基列表的字典。第 `i` 项记录该碱基在 BWT 前 `i` 个位置里的累计次数。
6. **实现后向查找 `backward_search` 与定位 `locate`**：
   * 实现从 pattern 尾部碱基开始倒序的区间更新公式。
   * 利用 `self.sa` 后缀数组直接取出基因组中的起始坐标。
7. **验证**：
   * 运行索引测试：`python -m unittest test_project.TestIndexingAlgorithms`
   * 全部通过：`python -m unittest test_project.py`

---

## 📊 性能分析与基准测试

当你实现了上述所有的 `# TODO` 代码并成功通过了单元测试后，可以运行：
```bash
python profile_project.py
```
这会显示：
* 随着比对序列长度 $N$（如 50、100、200bp）的增长，手写比对的运行耗时与峰值内存占用情况（理论上呈 $O(N^2)$ 指数级上涨）。
* 不同基因组大小（100bp - 5000bp）下构建 FM-Index 的耗时与内存开销。
* 利用手写 FM-Index 检索 50 条短 Reads 的极速比对耗时（理论上检索时间只与 Read 长度有关，与参考基因组大小无关，检索效率极高！）。

---

## 💡 挑战与思考题（进阶加分项）
当你通关后，可以尝试挑战我们“技术难点”里的高阶写法：
1. **如何降低比对内存？** 尝试手写 **Hirschberg 算法**，将全局比对的空间复杂度从 $O(MN)$ 降至 $O(M)$。
2. **如何降低索引内存？** 尝试在 Occ 表中引入采样（例如每隔 32 个位置记录一次），并修改 `get_occ` 通过前后区间扫描补齐数值。
3. **如何加速后缀排序？** 尝试将 `_build_suffix_array` 的暴力排序替换为 $O(N \log N)$ 字典序倍增法排序。
