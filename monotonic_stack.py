from collections import deque

"""
link : https://github.com/marth-1729/kyopro/blob/main/monotonic_stack.py
ここのコードを改変・コピペで使用．
"""

"""
・単調スタック
コスト :O(len(ls))
input : list
output: 問題によって変わる
スタックの中身が単調増加になるようにpopを駆使する．

参考：
https://qiita.com/Midori_M/items/d5611d83c1b4237f412b#1%E5%8D%98%E8%AA%BF%E3%82%B9%E3%82%BF%E3%83%83%E3%82%AFmonotonic-stack%E3%81%A8%E3%81%AF%E4%BD%95%E3%81%8B

コメント：
また，ヒストグラム処理にも使える．

以下のコードは一例である．
問題によって，改変する必要がある．
問題：https://atcoder.jp/contests/abc372/tasks/abc372_d
"""

def monotonic_stack(ls):
    stack = deque([ls[0]])
    ans = [0] * len(ls)
    for i in range(1, len(ls)):
        ans[-i - 1] = len(stack)
        while stack:
            if stack[-1] <= ls[i]:
                stack.pop()
            else:
                break
        stack.append(ls[i])
    return ans


N = int(input())
H = list(map(int, input().split()))
H.reverse()
print(*monotonic_stack(H))
