class FMIndex:
    """
    FM-Index (Burrows-Wheeler Transform) 基因组短序列快速比对索引。
    
    支持在 O(Length_of_Pattern) 时间内判断一个 Pattern 是否存在于基因组中，
    并通过 Suffix Array 定位其精确的染色体坐标。
    """
    def __init__(self, reference: str):
        """
        初始化并构建 FM-Index 索引。
        
        参数:
            reference: 参考基因组字符串 (例如 "GATTACA")
        """
        # 注意: 必须在末尾补上未在基因组中出现的最小字符 '$' 作为哨兵，
        # 这对于唯一确定后缀顺序以及 BWT 变换至关重要。
        self.ref = reference + "$"
        
        # 1. 构建后缀数组 (Suffix Array)
        # TODO: 完成 self._build_suffix_array()
        self.sa = self._build_suffix_array()
        
        # 2. 构建 BWT 变换字符串
        # BWT 字符串是原字符串根据后缀数组中每个后缀起始位置的前一个字符拼接而成
        # TODO: 完成 self._build_bwt()
        self.bwt = self._build_bwt()
        
        # 3. 构建 C 数组 (字典序计数数组)
        # C[c] 存储 BWT 中字典序小于字符 c 的字符的总出现频数
        # TODO: 完成 self._build_C_array()
        self.C = self._build_C_array()
        
        # 4. 构建 Occurrence 计数矩阵 (Occ 表)
        # Occ[c][i] 记录字符 c 在 BWT[0..i] 子串中的出现次数
        # TODO: 完成 self._build_occ_table()
        self.occ_table = self._build_occ_table()

    def _build_suffix_array(self) -> list:
        """
        构建后缀数组 (Suffix Array)。
        
        返回:
            list: 包含后缀起始下标的整数列表，按后缀的字典序升序排列。
            例如：对于 "GATTACA$"，它的后缀数组 sa = [8, 7, 5, 3, 1, 6, 4, 0, 2]
        """
        # 提示：初学者可直接使用 Python 自带排序：
        # return sorted(range(len(self.ref)), key=lambda i: self.ref[i:])
        # TODO: 填入后缀数组构建逻辑 (可选: 尝试实现 O(N log N) 的前缀加倍倍增算法)
        sa = []
        return sa

    def _build_bwt(self) -> str:
        """
        利用后缀数组构建 Burrows-Wheeler 变换串 (BWT)。
        
        返回:
            str: BWT 字符串。
        """
        # 提示: 如果后排数组 sa[i] 指向后缀 self.ref[sa[i]:]，
        # 则该后缀的前一个字符是 self.ref[sa[i] - 1] (若 sa[i] == 0，则前一个字符是 self.ref[-1]，即 '$')
        # TODO: 填入 BWT 构建逻辑
        bwt_str = ""
        return bwt_str

    def _build_C_array(self) -> dict:
        """
        构建 C 数组。
        
        返回:
            dict: 键为碱基字符 (A, C, G, T, $)，值为小于该字符的累加频数。
        """
        # TODO: 统计 self.ref 中每个字符的个数，按字典序累计，返回映射字典。
        C = {}
        return C

    def _build_occ_table(self) -> dict:
        """
        构建 Occurrence (Occ) 表。
        为了简化经典版实现，此处可使用全量存储 (即每一行都存，不进行采样)。
        
        返回:
            dict: 键为碱基字符，值为一个长度为 len(bwt) 的列表，
                  列表的第 i 个元素记录了该字符在 BWT[0..i] 中出现的累计次数。
        """
        # TODO: 初始化并填充 Occ 表。
        occ = {}
        return occ

    def get_occ(self, char: str, index: int) -> int:
        """
        安全获取字符 char 在 BWT[0..index] 中的累计出现频数。
        
        参数:
            char: 待查碱基字符
            index: BWT 中的截止下标
        返回:
            int: 累计频数。若 index < 0，应返回 0。
        """
        # TODO: 实现获取 Occ 值的逻辑
        return 0

    def backward_search(self, pattern: str) -> tuple:
        """
        执行后向检索 (Backward Search) 寻找 Pattern 的匹配范围。
        
        参数:
            pattern: 待匹配的 Reads 序列字符串 (如 "AT")
            
        返回:
            tuple: (top, bottom) 代表 pattern 在 Suffix Array 中的匹配区间 [top, bottom]。
                   若未匹配到，返回 (0, -1) 或 top > bottom。
        """
        # 提示：从 pattern 的最后一个字符开始，自右向左逐个碱基更新区间：
        # 初始化:
        # char = pattern[-1]
        # top = C[char]
        # bottom = C[char] + Occ(char, len(bwt)-1) - 1
        # 然后遍历前一个字符 char_prev = pattern[i]:
        # top = C[char_prev] + Occ(char_prev, top - 1)
        # bottom = C[char_prev] + Occ(char_prev, bottom) - 1
        
        # TODO: 填入后向搜索的代码
        top = 0
        bottom = -1
        return top, bottom

    def locate(self, top: int, bottom: int) -> list:
        """
        根据匹配区间在 Suffix Array 中的 [top, bottom] 索引，映射回其在原始基因组上的起始位置。
        
        参数:
            top: 匹配区间上界
            bottom: 匹配区间下界
            
        返回:
            list: 包含匹配在原参考基因组上的所有起始下标的列表。
        """
        if top > bottom or bottom < 0:
            return []
        
        # TODO: 利用后缀数组 self.sa，取出对应区间的基因组起始位置
        # 提示: 匹配的起始坐标列表就是 [self.sa[i] for i in range(top, bottom + 1)]
        positions = []
        return positions
