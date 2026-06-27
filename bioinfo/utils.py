import random

def read_fasta(file_path: str) -> dict:
    """
    解析 FASTA 格式的基因组序列文件。
    
    参数:
        file_path: FASTA 文件的路径。
        
    返回:
        dict: 键为序列标识符 (Header)，值为序列字符串 (Sequence)。
    """
    sequences = {}
    current_header = None
    current_seq = []
    
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith('>'):
                if current_header:
                    sequences[current_header] = "".join(current_seq)
                current_header = line[1:].split()[0]  # 只取第一个空格前的 ID
                current_seq = []
            else:
                current_seq.append(line.upper())
                
        if current_header:
            sequences[current_header] = "".join(current_seq)
            
    return sequences

def pretty_print_alignment(align1: str, align2: str, line_width: int = 60):
    """
    美化打印两个对齐后序列的比较图，方便直观查看匹配、错配和 Gap。
    
    参数:
        align1: 对齐后的第一个序列 (包含 '-')。
        align2: 对齐后的第二个序列 (包含 '-')。
        line_width: 每行显示的碱基数。
    """
    assert len(align1) == len(align2), "对齐后的两个序列长度必须一致！"
    
    print("\n" + "="*line_width)
    print("序列比对可视化结果:")
    print("="*line_width)
    
    length = len(align1)
    for i in range(0, length, line_width):
        chunk1 = align1[i:i+line_width]
        chunk2 = align2[i:i+line_width]
        
        # 构造匹配线: '|' 代表匹配，'.' 代表错配，' ' 代表空位
        match_line = []
        for c1, c2 in zip(chunk1, chunk2):
            if c1 == '-' or c2 == '-':
                match_line.append(' ')
            elif c1 == c2:
                match_line.append('|')
            else:
                match_line.append('.')
        match_str = "".join(match_line)
        
        print(f"Ref:  {chunk1}")
        print(f"      {match_str}")
        print(f"Query:{chunk2}")
        print("-" * min(line_width, len(chunk1) + 6))
    print("="*line_width + "\n")

def generate_mock_reads(reference: str, num_reads: int = 10, read_len: int = 50, mutation_rate: float = 0.02) -> list:
    """
    基于参考基因组生成模拟的单端 reads，并引入一定的错配碱基。
    
    参数:
        reference: 参考基因组字符串。
        num_reads: 生成的 reads 数量。
        read_len: 每条 read 的长度。
        mutation_rate: 错配突变率 (e.g. 0.02 代表 2% 的碱基会发生随机替换)。
        
    返回:
        list of dict: 每个元素包含 {"read": str, "start_pos": int, "original": str}
    """
    ref_len = len(reference)
    if ref_len < read_len:
        raise ValueError("参考序列长度不能小于 Read 长度！")
        
    bases = ['A', 'C', 'G', 'T']
    mock_data = []
    
    for _ in range(num_reads):
        # 随机选择起始位置
        start_pos = random.randint(0, ref_len - read_len)
        original_seq = reference[start_pos : start_pos + read_len]
        
        # 引入突变
        read_seq_list = list(original_seq)
        for i in range(read_len):
            if random.random() < mutation_rate:
                # 随机替换成不同的碱基
                current_base = read_seq_list[i]
                choices = [b for b in bases if b != current_base]
                read_seq_list[i] = random.choice(choices)
                
        mock_data.append({
            "read": "".join(read_seq_list),
            "start_pos": start_pos,
            "original": original_seq
        })
        
    return mock_data
