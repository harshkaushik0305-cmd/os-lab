import random

fs = {
    "/": {
        "type": "dir",
        "children": {
            "home": {
                "type": "dir",
                "children": {
                    "user": {
                        "type": "dir",
                        "children": {
                            "docs": {
                                "type": "dir",
                                "children": {
                                    "file.txt": {"type": "file"}
                                }
                            }
                        }
                    }
                }
            },
            "etc": {
                "type": "dir",
                "children": {
                    "config": {"type": "file"}
                }
            }
        }
    }
}

def resolve_path(path):
    parts = [p for p in path.split("/") if p]
    cur = fs["/"]

    for p in parts:
        if cur["type"] != "dir" or p not in cur["children"]:
            return False
        cur = cur["children"][p]

    return True


def list_dir(path):
    parts = [p for p in path.split("/") if p]
    cur = fs["/"]

    for p in parts:
        if p not in cur["children"]:
            return None
        cur = cur["children"][p]

    if cur["type"] != "dir":
        return None

    return list(cur["children"].keys())


def add_path(path, name, node_type):
    parts = [p for p in path.split("/") if p]
    cur = fs["/"]

    for p in parts:
        if p not in cur["children"]:
            return False
        cur = cur["children"][p]

    if cur["type"] != "dir":
        return False

    cur["children"][name] = {"type": node_type, "children": {} if node_type == "dir" else None}
    return True


def simulate():
    print(resolve_path("/home/user/docs/file.txt"))
    print(resolve_path("/home/user/music"))

    print(list_dir("/home/user"))

    add_path("/home/user", "music", "dir")
    add_path("/home/user/music", "song.mp3", "file")

    print(resolve_path("/home/user/music/song.mp3"))
    print(list_dir("/home/user/music"))


simulate()