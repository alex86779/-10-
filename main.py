import random

def one_round():
    pull_count = 0   # 在函数内部初始化抽数计数器
    while True:
        pull_count += 1

        # 90抽硬保底，必定出五星
        if pull_count >= 90:
            return pull_count

        # 74抽开始软保底抬升概率
        if pull_count >= 74:
            rate = 0.006 + (pull_count - 74 + 1) * 0.06
        else:
            rate = 0.006

        # 判定本次是否抽出五星
        if random.random() < rate:
            return pull_count


if __name__ == "__main__":
    print("开始模拟抽卡10万次，请稍等...")
    result = []
    total_times = 100000

    for i in range(total_times):
        res = one_round()
        result.append(res)
        # 每一万次打印一次进度
        if (i + 1) % 10000 == 0:
            print(f"已完成{i+1}次模拟")

    # 统计结果
    avg_pull = sum(result) / len(result)
    print(f"\n10万次模拟平均出五星所需抽数：{avg_pull:.2f}")