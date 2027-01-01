def f(p, q):
    t = p * q
    t = t + t * 0.17
    return t


if __name__ == "__main__":
    print(f(100, 2), f(0, 5), f(50, 1))
