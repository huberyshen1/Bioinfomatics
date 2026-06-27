import unittest
from bioinfo.alignment import NeedlemanWunsch, SmithWaterman
from bioinfo.indexing import FMIndex

class TestAlignmentAlgorithms(unittest.TestCase):
    """测试双序列比对算法"""
    
    def test_needleman_wunsch_basic(self):
        """测试 Needleman-Wunsch 全局比对的得分与回溯一致性"""
        aligner = NeedlemanWunsch(match=1, mismatch=-1, gap=-1)
        seq1 = "GCATGCG"
        seq2 = "GATTACA"
        
        score, al1, al2 = aligner.align(seq1, seq2)
        
        # 验证对齐后长度一致
        self.assertEqual(len(al1), len(al2))
        
        # 验证去除了 Gap 后能还原原始序列
        self.assertEqual(al1.replace("-", ""), seq1)
        self.assertEqual(al2.replace("-", ""), seq2)
        
        # 验证得分计算是否符合逻辑 (通过得分矩阵比对计算得出)
        # GCATGCG vs GATTACA 用标准参数比对，得分应为 0
        # 对齐图：
        # G-CATGCG
        # GATTAC-A
        # 得分：1(G-G) -1(gap-A) -1(C-T) +1(A-T? mismatch) ...
        self.assertEqual(score, 0)

    def test_smith_waterman_basic(self):
        """测试 Smith-Waterman 局部比对"""
        aligner = SmithWaterman(match=2, mismatch=-1, gap=-2)
        seq1 = "GGGGCCGATTACACGGGG"
        seq2 = "TTTTGATTACATTTT"
        
        score, al1, al2 = aligner.align(seq1, seq2)
        
        # 应成功匹配到最长公共局部子串 "GATTACA" / "GATTACA" 附近
        self.assertIn("GATTACA", al1.replace("-", ""))
        self.assertIn("GATTACA", al2.replace("-", ""))
        # 局部比对最高得分应大于 10 (GATTACA 匹配得分 = 7 * 2 = 14)
        self.assertGreaterEqual(score, 12)
        self.assertEqual(len(al1), len(al2))


class TestIndexingAlgorithms(unittest.TestCase):
    """测试 FM-Index 索引与比对"""

    def setUp(self):
        # 经典参考基因组示例
        self.ref = "GATTACA"
        self.fm = FMIndex(self.ref)

    def test_suffix_array(self):
        """测试后缀数组构建"""
        # "GATTACA$" 的后缀按字典序排列:
        # 7: $
        # 6: A$
        # 4: ACA$
        # 1: ATTACA$
        # 5: CA$
        # 0: GATTACA$
        # 3: TACA$
        # 2: TTACA$
        expected_sa = [7, 6, 4, 1, 5, 0, 3, 2]
        self.assertEqual(list(self.fm.sa), expected_sa)

    def test_bwt(self):
        """测试 BWT 串构建"""
        # 根据 sa = [7, 6, 4, 1, 5, 0, 3, 2]
        # BWT 串应为: "ACTGA$TA"
        expected_bwt = "ACTGA$TA"
        self.assertEqual(self.fm.bwt, expected_bwt)

    def test_c_array(self):
        """测试 C 数组统计"""
        # 碱基字典序: $, A, C, G, T
        # 数量: $:1, A:3, C:1, G:1, T:2
        # C[c] 是小于该字符的累加数:
        # $: 0
        # A: 1
        # C: 4
        # G: 5
        # T: 6
        expected_C = {
            '$': 0,
            'A': 1,
            'C': 4,
            'G': 5,
            'T': 6
        }
        self.assertEqual(self.fm.C, expected_C)

    def test_occ_table(self):
        """测试 Occ 表统计正确性"""
        # BWT: "ACTGA$TA"
        # BWT[0]: 'A' -> Occ['A'][0] = 1, 其他为 0
        # BWT[1]: 'C' -> Occ['C'][1] = 1, Occ['A'][1] = 1
        self.assertEqual(self.fm.get_occ('A', 0), 1)
        self.assertEqual(self.fm.get_occ('C', 0), 0)
        self.assertEqual(self.fm.get_occ('C', 1), 1)
        self.assertEqual(self.fm.get_occ('$', 5), 1)
        self.assertEqual(self.fm.get_occ('T', 7), 2)

    def test_backward_search_and_locate(self):
        """测试后向查找和定位"""
        # 在 "GATTACA" 中查 "AT"
        # "AT" 起始于坐标 1 (G[A]TTACA)
        top, bottom = self.fm.backward_search("AT")
        positions = self.fm.locate(top, bottom)
        self.assertEqual(positions, [1])

        # 在 "GATTACA" 中查 "A"
        # "A" 起始于坐标 1, 4, 6
        top, bottom = self.fm.backward_search("A")
        positions = sorted(self.fm.locate(top, bottom))
        self.assertEqual(positions, [1, 4, 6])

        # 查找不存在的子串
        top, bottom = self.fm.backward_search("GG")
        self.assertTrue(top > bottom or bottom < 0)
        positions = self.fm.locate(top, bottom)
        self.assertEqual(positions, [])

if __name__ == '__main__':
    unittest.main()
