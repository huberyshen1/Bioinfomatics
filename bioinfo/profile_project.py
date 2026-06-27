import time
import tracemalloc
import random
from bioinfo.utils import generate_mock_reads
from bioinfo.alignment import NeedlemanWunsch, SmithWaterman
from bioinfo.indexing import FMIndex

def profile_function(func, *args, **kwargs):
    """
    测量单个函数的运行时间和峰值内存消耗。
    
    返回:
        tuple: (result, duration_ms, peak_mem_kb)
    """
    tracemalloc.start()
    start_time = time.perf_counter()
    
    try:
        result = func(*args, **kwargs)
        success = True
    except Exception as e:
        result = e
        success = False
        
    end_time = time.perf_counter()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    duration_ms = (end_time - start_time) * 1000
    peak_mem_kb = peak / 1024
    
    return result, duration_ms, peak_mem_kb, success

def generate_random_dna(length):
    return "".join(random.choice(['A', 'C', 'G', 'T']) for _ in range(length))

def run_profiling():
    print("="*60)
    print(" 经典生信算法性能分析工具 (Profiling Tool) ")
    print("="*60)
    
    # ------------------ 1. 序列比对算法性能测试 ------------------
    print("\n[1] 序列比对算法基准测试 (Scoring: Match=2, Mismatch=-1, Gap=-2)")
    print(f"{'算法':<18} | {'长度 (N)':<10} | {'耗时 (ms)':<12} | {'峰值内存 (KB)':<15}")
    print("-" * 65)
    
    align_lengths = [50, 100, 200]
    
    for size in align_lengths:
        seq1 = generate_random_dna(size)
        seq2 = generate_random_dna(size)
        
        # 测试 NW
        nw = NeedlemanWunsch()
        _, t_nw, m_nw, ok_nw = profile_function(nw.align, seq1, seq2)
        status_nw = f"{t_nw:.2f} ms" if ok_nw else "未实现/报错"
        mem_nw_str = f"{m_nw:.2f} KB" if ok_nw else "N/A"
        print(f"{'Needleman-Wunsch':<18} | {size:<10} | {status_nw:<12} | {mem_nw_str:<15}")
        
        # 测试 SW
        sw = SmithWaterman()
        _, t_sw, m_sw, ok_sw = profile_function(sw.align, seq1, seq2)
        status_sw = f"{t_sw:.2f} ms" if ok_sw else "未实现/报错"
        mem_sw_str = f"{m_sw:.2f} KB" if ok_sw else "N/A"
        print(f"{'Smith-Waterman':<18} | {size:<10} | {status_sw:<12} | {mem_sw_str:<15}")
        print("-" * 65)

    # ------------------ 2. FM-Index 算法性能测试 ------------------
    print("\n[2] FM-Index 索引构建与后向检索测试")
    print(f"{'操作步骤':<22} | {'参考基组长度':<12} | {'耗时 (ms)':<12} | {'峰值内存 (KB)':<15}")
    print("-" * 68)
    
    ref_lengths = [100, 1000, 5000]
    for size in ref_lengths:
        ref_seq = generate_random_dna(size)
        
        # 测试索引构建
        fm_instance, t_idx, m_idx, ok_idx = profile_function(FMIndex, ref_seq)
        
        if ok_idx:
            print(f"{'FMIndex 索引构建':<22} | {size:<12} | {t_idx:.2f} ms | {m_idx:.2f} KB")
            
            # 生成 50 条模拟 Reads (长度为 20) 进行检索测试
            mock_reads = [r['read'] for r in generate_mock_reads(ref_seq, num_reads=50, read_len=20, mutation_rate=0.0)]
            
            # 批量测试检索
            def search_all(fm, queries):
                for q in queries:
                    top, bottom = fm.backward_search(q)
                    fm.locate(top, bottom)
            
            _, t_seq, m_seq, ok_seq = profile_function(search_all, fm_instance, mock_reads)
            if ok_seq:
                print(f"{'后向检索 (50 Reads)':<22} | {size:<12} | {t_seq:.2f} ms | {m_seq:.2f} KB")
            else:
                print(f"{'后向检索 (50 Reads)':<22} | {size:<12} | {'检索执行失败':<12} | {'N/A':<15}")
        else:
            print(f"{'FMIndex 索引构建':<22} | {size:<12} | {'未实现/报错':<12} | {'N/A':<15}")
        print("-" * 68)
        
    print("\n提示: 当你完成 alignment.py 和 indexing.py 中的核心算法后，")
    print("运行此脚本可以直观感受到随着序列长度 N 的增加，时间与内存的变化趋势。")

if __name__ == "__main__":
    run_profiling()
