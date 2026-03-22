def chef():
    print("开始做菜")
    yield "第一道菜"    # 厨师：菜好了，给你
                        # 暂停，等待下一次被叫
    print("继续做菜")
    yield "第二道菜"    # 厨师：第二道也好了
    print("收工")

waiter = chef()

dish = next(waiter)     # 服务员：叫厨师开始
print(f"上菜：{dish}")  # 服务员：把菜端走

dish = next(waiter)     # 服务员：再叫一次
print(f"上菜：{dish}")  # 服务员：再端走