from graphlib import TopologicalSorter

from common import read


def main(file_path: str):

    inputs = read(file_path)

    # graphlib用の入力を作る
    graph = {node.name: node.depends for node in inputs.values()}

    sorter = TopologicalSorter(graph)

    # static_orderの結果はiteratorなので、listで取り出す
    result = list(sorter.static_order())

    print(result)


if __name__ == "__main__":
    file_path = "graph.yaml"
    main(file_path)
