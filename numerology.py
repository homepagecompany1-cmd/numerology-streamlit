"""
数秘術 計算エンジン

Hans Decoz 方式（標準的な現代数秘術）による Life Path Number 算出。

VBA modNumerology.bas からの移植時に、月・日の入力が 11/22 の場合に
マスターナンバーが失われる不具合があったため、Streamlit版で修正済み。

参考：
  https://www.worldnumerology.com/numerology-life-path/
  https://www.numerology.com/articles/your-numerology-chart/life-path-number-meanings/
  https://tsuduri-illust.com/nodashikata
"""
from datetime import date

MASTER_NUMBERS = (11, 22, 33)


def sum_digits(n: int) -> int:
    return sum(int(c) for c in str(abs(n)))


def reduce_keep_master(n: int) -> int:
    """単一桁またはマスターナンバー(11/22/33)になるまで桁和を繰り返す。

    入力が既に 11/22/33 の場合はそのまま返す（マスター保持）。
    """
    while n > 9 and n not in MASTER_NUMBERS:
        n = sum_digits(n)
    return n


def calculate_life_path(year: int, month: int, day: int) -> int:
    """生年月日からライフパスナンバーを算出する。

    Decoz 式：年・月・日それぞれをマスター保持で還元してから合計し、
    最終合計もマスター保持で還元する。
    """
    return reduce_keep_master(
        reduce_keep_master(year)
        + reduce_keep_master(month)
        + reduce_keep_master(day)
    )


def is_master_number(n: int) -> bool:
    return n in MASTER_NUMBERS


def is_valid_birth_date(year: int, month: int, day: int) -> bool:
    if not (1900 <= year <= 2100):
        return False
    try:
        date(year, month, day)
        return True
    except ValueError:
        return False
