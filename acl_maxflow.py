from atcoder.maxflow import MFGraph

"""
link : https://github.com/marth-1729/kyopro/blob/main/acl_maxflow.py
ここのコードを改変・コピペで使用．
"""

"""
MaxFlow問題のイメージ:
水道管のネットワークにおいて，
頂点Sから頂点Tまで最大でどれだけ水を流せるか．

参考：https://www.momoyama-usagi.com/entry/math-risan15
コメント:何となくわかった気がする．
        ただ，どう応用できるか？とかどう実装するか？とかはちゃんと分かっていない．

アプローチとして，

Ford-Fulkerson法，O(EF)，(Eは辺の数，Fはフローの最大容量)
Dinic法， O(V^2 E), (Eは辺の数，Vは頂点数)

の2つあるけど，aclでは後者が使われているみたい．
容量が1のものだったら，O(sqrt{V} E)で動作するみたいなので，
意外と用途はありそう．

2部マッチング問題などと相性がいいらしい．

どういうメソッドがあるかは，
https://scrapbox.io/isee-AlgorithmMemo/ACL_%E3%82%B0%E3%83%A9%E3%83%95
にまとめられてるけど，コンテスト中このサイトまで見に行くのめんどいのでここにもまとめておく．

・初期化   : 
    MFGraph(N), Nは頂点数 O(n)
・辺の追加 : 
    add_edge(u, v, m), uからvの辺を張る，最大でmまで水を流せる．O(1)
・最大流  : 
    flow(s, t, flow_limit=oo)，sからtにおける最大フローを求める．O(V^2E)
    flow_limit=None はmin(flow(s, t), inf)で，
    ここに数字をいれるとその数字と最大フローの最小値が返ってくる．
・最小カット:
    min_cut(s), グラフを2分(最小カット, 後述)したとき，sと同じのものがTrue
    となるような長さnのlistを返す．O(n + m), mは辺の総数
    前にflowがあるか否かで結果が変わる．
・1辺取得:
    get_edge(i), i番目の辺を取得．O(1)
・全辺取得:
    edges(), 全部の辺を取得．O(m), m:辺の数
・辺更新:
    change_edges(i, new_cap, new_flow).
    i番目の辺の容量をnew_capに，フローをnew_flowに更新．O(1)
    よほどのことがない限り，new_flowは0で良さそう．

・カット/最小カットについて
    ・カット : 
        グラフをsのグループとtのグループに2分すること．
    ・カット容量:
        グラフをカットすることにより，sのグループとそうでないグループが生まれる．
        sのグループをS, それ以外のグループをTとしたとき，
        SからTに流せる最大容量をカット容量という．
        つまり，sum_{u in S, v in T} c_{u, v} 
                            (c_{u, v}はuからvへの辺の容量)がカット容量．
    ・最小カット:
        グラフの2分の仕方は2 ^ (n - 2)通りあるが，
        その中でカット容量が最小となるようなカットの仕方が最小カット
"""

# 頂点数 N のグラフを作成
N = 4
g = MFGraph(N)

# 辺の追加: add_edge(始点 u, 終点 v, 容量 cap)
g.add_edge(0, 1, 10)
g.add_edge(0, 2, 5)
g.add_edge(1, 2, 15)
g.add_edge(1, 3, 10)
g.add_edge(2, 3, 10)
g.change_edge(1, 1000, 0)
# print(g.edges())

# 頂点 0 から 頂点 3 へ流せる最大流量を計算
max_f = g.flow(0, 3)
# print(g.edges())
print(max_f)  # -> 20
# print(g.min_cut(0))
# print(g.min_cut(1))
# print(g.min_cut(2))
# print(g.min_cut(3))

"""
具体例：
2部マッチング問題を最大フロー問題に置き換える．

https://atcoder.jp/contests/practice2/tasks/practice2_d

・step0: 問題の整理
    N×Mの盤面が与えられて，そこに1×2 or 2×1のタイルを置く．
    #の部分にはおけないし，はみ出してもいけないし，タイルが重なってもいけない．

・step1: 二部マッチングに言い換える．(今回はグリッド問題なので，二部グラフで表現する)
    市松模様のように，マス(i, j)をi+jの偶奇で分類する．(i+jが偶数のとき白，そうでないとき黒)

・step2: 最大フローに落とし込む
    まず，NM+2個の頂点を用意する．
    HW個の頂点は盤面に対応していて，残りの2個はスタートとゴールに対応する．
    そして，
    ・スタートから全ての白頂点に容量1の辺を張る．
    ・全ての白頂点に対し，隣接する障害物の無い黒頂点に容量1の辺を張る．
                (タイルが重なってはいけないので，逆向きの辺はつけてはいけない)
    ・全ての黒頂点から，ゴールに容量1の辺を張る．

・step3: 盤面に変更を加える．(問題による)
    edge()メソッドで，全ての白頂点からの辺のflow状態を確認し，flowが1だったら変更．

以上でこの問題はAC．
"""

N, M = map(int, input().split())
S = []
for _ in range(N):
    t = input()
    tmp = []
    for tt in t:
        tmp.append(tt)
    S.append(tmp)

g = MFGraph(N * M + 2)
d = [(0, 1), (0, -1), (1, 0), (-1, 0)]
for i in range(N):
    for j in range(M):
        if S[i][j] == "#":
            continue
        if (i + j) % 2 == 0:
            g.add_edge(N * M, i * M + j, 1)
            for di, dj in d:
                if 0 <= i + di < N and 0 <= j + dj < M and S[i + di][j + dj] != "#":
                    g.add_edge(i * M + j, (i + di) * M + j + dj, 1)
        if (i + j) % 2 == 1:
            g.add_edge(i * M + j, N * M + 1, 1)

print(g.flow(N * M, N * M + 1))
for e in g.edges():
    if (e.src // M + e.src % M) % 2 == 0 and e.src < N * M and e.flow == 1:
        if e.src + M == e.dst:
            S[e.src // M][e.src % M] = "v"
            S[e.dst // M][e.dst % M] = "^"
        elif e.src - M == e.dst:
            S[e.src // M][e.src % M] = "^"
            S[e.dst // M][e.dst % M] = "v"
        elif e.src - 1 == e.dst:
            S[e.src // M][e.src % M] = "<"
            S[e.dst // M][e.dst % M] = ">"
        elif e.src + 1 == e.dst:
            S[e.src // M][e.src % M] = ">"
            S[e.dst // M][e.dst % M] = "<"
for i in range(N):
    print("".join(S[i]))
