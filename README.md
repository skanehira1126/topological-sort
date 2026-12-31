# topological-sort

トポロジカルソートを勉強がてら実装してみる

## アルゴリズムの種類

- DFS法: 深さ優先探索.それぞれのnodeの依存を解決していく
- Kahn法: 依存しているnodeがないところから依存を解決していく

## DFS

どのノードから開始してもいいけど、全てのnodeから探索を行う.

循環参照を見つけるために

- 未探索
- 探索中
- 探索完了
  の状態をnodeごとに管理する。

それぞれのnodeから依存に沿ってnodeをたどり、依存関係がなくなったところからlistに追加していく。

その過程で探索中のnodeに当たると循環参照。

素直に実装すると再帰呼び出しになるので、深さの限界はある。

## Kahn法

DFSの逆のような処理を行う。

- dependsの逆のsuccessorsを作成しておく。そのnodeが依存として登録されているnode
- dependsが存在しないnode( in_degree = 0のnode)を処理できるnodeになる. => queueに登録する
- queueごとに結果に追加していく。結果追加するたびに successorsから依存先のin_degreeの数を減らし、in_degreeが0になるとqueueに追加する

## graphlib

pythonのgraphlibにTopologicalSorterが実装されている。
逐次実行など自由度も高いので基本これを使うので良さそう
