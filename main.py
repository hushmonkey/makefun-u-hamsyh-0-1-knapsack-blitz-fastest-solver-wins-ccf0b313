import os
import sys
from bisect import bisect_right


def solve_one(items, W):
    # items: usable (weight <= W), value > 0
    if not items or W <= 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    n = len(items)
    if n <= 36:
        return mitm(items, W)
    cost_cap = n * (W + 1) if W <= 4_000_000 else 1 << 62
    cost_val = n * (total_v + 1) if total_v <= 4_000_000 else 1 << 62
    if cost_cap <= cost_val:
        return dp_cap(items, W)
    return dp_val(items, W, total_v)


def mitm(items, W):
    mid = len(items) // 2

    def subsets(part):
        pts = [(0, 0)]
        for w, v in part:
            pts += [(a + w, b + v) for a, b in pts]
        pts = [(w, v) for w, v in pts if w <= W]
        pts.sort()
        kept_w = []
        kept_v = []
        best = -1
        for w, v in pts:
            if v > best:
                kept_w.append(w)
                kept_v.append(v)
                best = v
        return kept_w, kept_v

    wa, va = subsets(items[:mid])
    wb, vb = subsets(items[mid:])
    ans = 0
    for w, v in zip(wa, va):
        i = bisect_right(wb, W - w) - 1
        if i >= 0:
            s = v + vb[i]
            if s > ans:
                ans = s
    return ans


def dp_cap(items, W):
    # ponytail: list-slice map/max in C loops; add list-comp loop only if profile says so
    dp = [0] * (W + 1)
    for w, v in items:
        add = v.__add__
        dp[w:] = list(map(max, dp[w:], map(add, dp[:-w])))
    return dp[W]


def dp_val(items, W, total_v):
    inf = 1 << 62
    dp = [inf] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        add = w.__add__
        dp[v:] = list(map(min, dp[v:], map(add, dp[:-v])))
    for val in range(total_v, 0, -1):
        if dp[val] <= W:
            return val
    return 0


def solve_bytes(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    t = nums[0]
    idx = 1
    out = []
    for _ in range(t):
        if idx >= len(nums):
            break
        n = nums[idx]
        W = nums[idx + 1]
        idx += 2
        items = []
        free = 0
        for _ in range(n):
            w = nums[idx]
            v = nums[idx + 1]
            idx += 2
            if w == 0:
                if v > 0:
                    free += v
            elif v > 0 and w <= W:
                items.append((w, v))
        out.append(str(free + solve_one(items, W)))
    return ("\n".join(out) + ("\n" if out else "")).encode()


def main():
    in_dir = sys.argv[1] if len(sys.argv) > 1 else "/input"
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "/output"
    if os.path.isdir(in_dir):
        os.makedirs(out_dir, exist_ok=True)
        for name in sorted(os.listdir(in_dir)):
            if not name.endswith(".in"):
                continue
            with open(os.path.join(in_dir, name), "rb") as f:
                data = f.read()
            res = solve_bytes(data)
            with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
                f.write(res)
    else:
        sys.stdout.buffer.write(solve_bytes(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
