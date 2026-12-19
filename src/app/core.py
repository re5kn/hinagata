"""業務ロジックのサンプル。"""


def greet(name: str) -> str:
    """名前にあいさつを返す。空白だけの名前は受け付けない。"""
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("name must not be empty")
    return f"Hello, {cleaned}!"
