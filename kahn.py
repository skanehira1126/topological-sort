from collections import defaultdict, deque

from common import read


def main(file_path: str):

    inputs = read(file_path)
    # degreeってエッジ数を表すのに使うらしい
    # nodeごとの入力の次数(未解決のものに限る)
    in_degree = {}
    # 後続のNode
    successors = defaultdict(list)
    # 処理可能なnode
    queue = deque()
    # 初期化
    for node in inputs.values():
        in_degree[node.name] = len(node.depends)
        for dependency in node.depends:
            successors[dependency].append(node.name)

        if in_degree[node.name] == 0:
            queue.append(node.name)

    # 処理本体
    # queueにあるものを処理しながら、in_degreeを修正し、in_degreeの条件に合わせてqueueを更新する
    result = []
    while queue:
        # FIFO: first in, first out
        # LIFO: last in, first out
        # 依存関係を解決したnodeに関連して処理していきたいので FIFOが自然らしい
        node_name = queue.popleft()
        node = inputs[node_name]

        for successor in successors[node_name]:
            in_degree[successor] -= 1
            if in_degree[successor] == 0:
                queue.append(successor)

        result.append(node)

    if len(result) != len(inputs):
        raise RuntimeError("循環依存が存在する")

    print(result)


if __name__ == "__main__":
    file_path = "graph.yaml"
    main(file_path)
