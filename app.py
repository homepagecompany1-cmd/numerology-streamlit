"""
トラせんせい 数秘術 - Streamlit 版（無料プレゼント）
"""
from pathlib import Path

import pandas as pd
import streamlit as st

from numerology import (
    calculate_life_path,
    is_master_number,
    is_valid_birth_date,
)

DATA_DIR = Path(__file__).parent / "data"

st.set_page_config(
    page_title="トラせんせい 数秘術",
    page_icon="✦",
    layout="centered",
)


@st.cache_data
def load_lifepath_master() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "numerology_master.tsv", sep="\t")


@st.cache_data
def load_birthday_master() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "birthday_master.tsv", sep="\t")


# --- セッション状態 ---
if "agreed" not in st.session_state:
    st.session_state.agreed = False
if "result" not in st.session_state:
    st.session_state.result = None


# --- スタイル ---
st.markdown(
    """
    <style>
      .main-title {
          color: #6B46C1;
          font-size: 2rem;
          font-weight: bold;
          text-align: center;
          margin-bottom: 0.5rem;
      }
      .lifepath-num {
          font-size: 2.5rem;
          color: #DC2626;
          font-weight: bold;
          text-align: center;
          margin: 1rem 0;
      }
      .birth-info {
          text-align: center;
          color: #6B7280;
          margin-bottom: 1.5rem;
      }
      .section-title {
          color: #6B46C1;
          font-weight: bold;
          font-size: 1.1rem;
          margin-top: 1.2rem;
          margin-bottom: 0.3rem;
          border-left: 4px solid #6B46C1;
          padding-left: 0.6rem;
      }
    </style>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    '<div class="main-title">トラせんせい 数秘術</div>',
    unsafe_allow_html=True,
)
st.markdown("---")


# ========== 規約画面 ==========
if not st.session_state.agreed:
    st.subheader("利用規約")
    st.markdown(
        """
**【トラせんせい 数秘術 無料版 利用規約】**

本ツールはココナラ「トラせんせい」より配布された正規品です。
転売・再配布・複製を禁止します。

本診断はエンターテインメント目的であり、医療・法律・投資その他
専門的判断の代替を提供するものではありません。

同意いただける場合のみ、下のボタンを押してください。
        """
    )
    if st.button("同意して診断を始める", type="primary", use_container_width=True):
        st.session_state.agreed = True
        st.rerun()
    st.stop()


# ========== 入力画面 ==========
if st.session_state.result is None:
    st.subheader("生年月日を入力してください")
    col_y, col_m, col_d = st.columns(3)
    with col_y:
        year = st.number_input(
            "年（西暦）", min_value=1900, max_value=2100, value=1990, step=1
        )
    with col_m:
        month = st.number_input("月", min_value=1, max_value=12, value=5, step=1)
    with col_d:
        day = st.number_input("日", min_value=1, max_value=31, value=15, step=1)

    btn_diag, btn_reset = st.columns([3, 1])
    with btn_diag:
        if st.button("診断する", type="primary", use_container_width=True):
            if not is_valid_birth_date(year, month, day):
                st.error(
                    "正しい日付を入力してください。"
                    "年は1900〜2100、月は1〜12、日はその月の末日までです。"
                )
            else:
                lp = calculate_life_path(year, month, day)
                st.session_state.result = {
                    "year": int(year),
                    "month": int(month),
                    "day": int(day),
                    "lifepath": int(lp),
                }
                st.rerun()
    with btn_reset:
        st.button("リセット", use_container_width=True)
    st.stop()


# ========== 結果画面 ==========
result = st.session_state.result
lifepath_df = load_lifepath_master()
birthday_df = load_birthday_master()

master_label = "（マスターナンバー）" if is_master_number(result["lifepath"]) else ""
st.markdown(
    f'<div class="lifepath-num">'
    f'ライフパスナンバー：{result["lifepath"]} {master_label}</div>',
    unsafe_allow_html=True,
)
st.markdown(
    f'<div class="birth-info">'
    f'生年月日：{result["year"]}年 {result["month"]}月 {result["day"]}日'
    f'　／　バースデーナンバー：{result["day"]}</div>',
    unsafe_allow_html=True,
)

lp_rows = lifepath_df[lifepath_df["番号"] == result["lifepath"]]
if len(lp_rows) > 0:
    lp = lp_rows.iloc[0]
    for col_name in ["性格", "強み", "注意点", "アドバイス", "対人関係"]:
        st.markdown(
            f'<div class="section-title">{col_name}</div>',
            unsafe_allow_html=True,
        )
        st.write(lp[col_name])
else:
    st.error("ライフパスナンバーの解説データが見つかりませんでした。")

bd_rows = birthday_df[birthday_df["日"] == result["day"]]
if len(bd_rows) > 0:
    bd = bd_rows.iloc[0]
    st.markdown(
        f'<div class="section-title">'
        f'バースデーナンバー：{result["day"]}日生まれの個性</div>',
        unsafe_allow_html=True,
    )
    st.write(bd["バースデー解説"])

st.markdown("---")
st.caption("※ 本診断はエンターテインメント目的のものです。")
st.caption("※ Copyright (c) トラせんせい — 転売・再配布禁止")

if st.button("もう一度診断する", type="primary", use_container_width=True):
    st.session_state.result = None
    st.rerun()
