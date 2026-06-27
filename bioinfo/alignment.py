class NeedlemanWunsch:
    """
    Needleman-Wunsch 经典全局序列比对算法。
    
    使用恒定 Gap 罚分 (Linear Gap Penalty)。
    时间复杂度: O(M * N)，空间复杂度: O(M * N)。
    """
    def __init__(self, match: int = 2, mismatch: int = -1, gap: int = -2):
        """
        初始化比对得分参数。
        
        参数:
            match: 碱基匹配得分 (如 2)
            mismatch: 碱基错配罚分 (如 -1)
            gap: 空位罚分 (如 -2)
        """
        self.match = match
        self.mismatch = mismatch
        self.gap = gap

    def align(self, seq1: str, seq2: str) -> tuple:
        """
        执行全局比对。
        
        参数:
            seq1: 第一个序列字符串 (如 "GCATGCG")
            seq2: 第二个序列字符串 (如 "GATTACA")
            
        返回:
            tuple: (best_score, aligned_seq1, aligned_seq2)
                best_score: 最高比对得分 (int)
                aligned_seq1: 对齐后的第一个序列，含 '-' (str)
                aligned_seq2: 对齐后的第二个序列，含 '-' (str)
        """
        m, n = len(seq1), len(seq2)
        
        # 1. 初始化 (m+1) x (n+1) 的得分矩阵 score_matrix，可用列表推导式或零矩阵
        # 提示: score_matrix[i][j] 代表 seq1[0..i-1] 与 seq2[0..j-1] 的全局比对得分
        # TODO: 初始化矩阵并将首行、首列按 gap 罚分递增初始化
        score_matrix = [[0] * (n + 1) for _ in range(m + 1)]
        
        # 2. 填充得分矩阵
        # TODO: 使用双重循环遍历 i (1..m) 和 j (1..n)
        # 递推公式: score_matrix[i][j] = max(
        #     score_matrix[i-1][j-1] + (match_score if seq1[i-1] == seq2[j-1] else mismatch_score),
        #     score_matrix[i-1][j] + gap_score,  # seq1[i-1] 对空位
        #     score_matrix[i][j-1] + gap_score   # seq2[j-1] 对空位
        # )
        
        # 3. 回溯 (Backtracking) 寻找比对路径
        # TODO: 从右下角 (m, n) 开始向左上角 (0, 0) 回溯，还原比对序列
        # 在每一步中，判断当前单元格的值是由左上方、上方还是左方单元格转移而来。
        # 注意: 逆序拼接对齐后的字符串，最后需要翻转。
        aligned_seq1 = ""
        aligned_seq2 = ""
        best_score = 0
        
        return best_score, aligned_seq1, aligned_seq2


class SmithWaterman:
    """
    Smith-Waterman 经典局部序列比对算法。
    
    用于寻找两条序列中最相似的局部片段。
    时间复杂度: O(M * N)，空间复杂度: O(M * N)。
    """
    def __init__(self, match: int = 2, mismatch: int = -1, gap: int = -2):
        """
        初始化局部比对得分参数。
        """
        self.match = match
        self.mismatch = mismatch
        self.gap = gap

    def align(self, seq1: str, seq2: str) -> tuple:
        """
        执行局部比对。
        
        参数:
            seq1: 第一个序列字符串
            seq2: 第二个序列字符串
            
        返回:
            tuple: (best_score, aligned_seq1, aligned_seq2)
                best_score: 局部比对的最高得分 (int)
                aligned_seq1: 局部对齐后的第一个序列片段 (str)
                aligned_seq2: 局部对齐后的第二个序列片段 (str)
        """
        m, n = len(seq1), len(seq2)
        
        # 1. 初始化 (m+1) x (n+1) 的得分矩阵，首行和首列全部初始化为 0 (局部比对得分不能小于 0)
        # TODO: 创建得分矩阵，并维护一个变量记录矩阵中最大值及其坐标 (max_score, max_i, max_j)
        score_matrix = [[0] * (n + 1) for _ in range(m + 1)]
        
        # 2. 递推填充得分矩阵
        # TODO: 递推公式与 Needleman-Wunsch 类似，但必须与 0 取 max：
        # score_matrix[i][j] = max(
        #     0,
        #     score_matrix[i-1][j-1] + score,
        #     score_matrix[i-1][j] + gap,
        #     score_matrix[i][j-1] + gap
        # )
        
        # 3. 回溯 (Backtracking)
        # TODO: 局部比对的回溯从“矩阵中得分最高”的单元格 (max_i, max_j) 开始，
        # 一直回溯到“得分降为 0”的单元格为止。
        aligned_seq1 = ""
        aligned_seq2 = ""
        best_score = 0
        
        return best_score, aligned_seq1, aligned_seq2
