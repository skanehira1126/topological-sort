from collections import defaultdict
from enum import Enum, auto

from common import Node, read


class State(Enum):
    UNVISITED = auto()
    VISITING = auto()
    VISITED = auto()


def main(file_path: str):

    inputs = read(file_path)

    states = defaultdict(lambda: State.UNVISITED)
    result = []

    def dfs(node: Node):
        # 探索済みのNodeは扱わない
        state = states[node.name]
        if state == State.VISITED:
            return

        if state == State.VISITING:
            raise RuntimeError("循環参照があるためのエラー")

        # 対象のNodeを探索中に変更
        states[node.name] = State.VISITING

        for dependency in node.depends:
            dfs(inputs[dependency])

        # 対象のNodeに探索終了に変更
        states[node.name] = State.VISITED

        result.append(node)

    for _, node in inputs.items():
        dfs(node)

    print(result)


if __name__ == "__main__":
    file_path = "graph.yaml"
    main(file_path)
