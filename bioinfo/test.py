def sieve_of_eratosthenes(n):
    """高效批量找素数：埃拉托斯特尼筛法"""
    # 1. 初始化布尔账本，0 到 n 统统先设为 True
    prime_booleans = [True] * (n + 1)
    prime_booleans[0] = prime_booleans[1] = False # 0 和 1 不是素数
    
    # 2. 开始过筛子
    p = 2
    while p * p <= n:
        # 如果 p 还没有被划掉，那它就是一个素数
        if prime_booleans[p]:
            # 把 p 的所有倍数都划掉（设为 False）
            # 从 p*p 开始划，每次跳 p 步（即 2p, 3p...）
            for i in range(p * p, n + 1, p):
                prime_booleans[i] = False
        p += 1
        
    # 3. 把布尔账本转化为真正的数字列表
    primes = []
    for num in range(0, n + 1):
        if prime_booleans[num]:  # 如果账本上是 True
            primes.append(num)   # 把这个下标数字追加到列表中
            
    return primes

# --- 测试运行 ---
print(sieve_of_eratosthenes(9098))  # 输出 9098 以内的所有素数
