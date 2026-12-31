from dataclasses import dataclass, field
from pathlib import Path

import yaml


@dataclass
class Node:
    name: str
    depends: list[str] = field(default_factory=list)


def read(file_path: Path | str) -> dict[str, Node]:

    with open(file_path, "r") as f:
        inputs = yaml.safe_load(f)

    output = {item["name"]: Node(**item) for item in inputs}
    if len(inputs) != len(output):
        raise ValueError("Node名に重複がある")

    for node in output.values():
        for dependency in node.depends:
            if dependency not in output.keys():
                raise ValueError(
                    f"{node.name}の依存しているNode '{dependency}' が存在しない"
                )

    return output
