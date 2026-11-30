"""家計簿2027 Excelテンプレートを生成する。

使い方: python3 make_kakeibo.py
  dist/家計簿2027.xlsx          … 販売用（空欄）
  dist/家計簿2027_記入例.xlsx   … 記入例（サンプルデータ入り）
"""
import datetime as dt
import random
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference, Series
from openpyxl.formatting.rule import CellIsRule, DataBarRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation

YEAR = 2027
FONT = "游ゴシック"
OUT = Path(__file__).resolve().parent.parent / "dist"

# 色
C_MAIN = "2E7D5B"
C_SUB = "E8F3EC"
C_INPUT = "FFFFFF"
C_CALC = "F4F6F5"
C_INCOME = "2F6FB0"
C_EXPENSE = "C0504D"
C_LINE = "C9D6CE"

INCOME_SLOTS = 5     # 設定!B6:B10
EXPENSE_SLOTS = 25   # 設定!B11:B35
CAT_FIRST = 6
CAT_LAST = CAT_FIRST + INCOME_SLOTS + EXPENSE_SLOTS - 1  # 35
N_CAT = CAT_LAST - CAT_FIRST + 1  # 30
IN_FIRST, IN_LAST = 5, 304  # 月シートの入力行

INCOME_CATS = ["給与", "賞与", "副業", "その他収入"]
EXPENSE_CATS = [
    "食費", "外食", "日用品", "住居費", "水道光熱費", "通信費", "交通費",
    "医療費", "保険", "教育", "趣味・娯楽", "交際費", "衣服・美容",
    "車関連", "サブスク", "特別費", "その他",
]
PAYMENTS = ["現金", "クレジットカード", "電子マネー", "QRコード決済", "口座引落", "銀行振込"]

SAMPLE_BUDGET = {
    "給与": 280000, "副業": 20000,
    "食費": 50000, "外食": 12000, "日用品": 8000, "住居費": 85000,
    "水道光熱費": 15000, "通信費": 8000, "交通費": 6000, "医療費": 3000,
    "保険": 12000, "教育": 5000, "趣味・娯楽": 10000, "交際費": 8000,
    "衣服・美容": 8000, "車関連": 0, "サブスク": 3000, "特別費": 10000, "その他": 5000,
}

thin = Side(style="thin", color=C_LINE)
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
NUM = '#,##0;[Red]-#,##0'


def font(size=10, bold=False, color="333333"):
    return Font(name=FONT, size=size, bold=bold, color=color)


def fill(c):
    return PatternFill("solid", start_color=c, end_color=c)


def header(ws, row, col, text, color=C_MAIN):
    c = ws.cell(row=row, column=col, value=text)
    c.font = font(10, True, "FFFFFF")
    c.fill = fill(color)
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.border = BORDER
    return c


def boxed(c, bg=None, num=None, align=None):
    c.border = BORDER
    c.font = font()
    if bg:
        c.fill = fill(bg)
    if num:
        c.number_format = num
    if align:
        c.alignment = Alignment(horizontal=align, vertical="center")
    return c


def title(ws, text, sub=None):
    ws["A1"] = text
    ws["A1"].font = font(16, True, C_MAIN)
    if sub:
        ws["A2"] = sub
        ws["A2"].font = font(9, color="777777")
    ws.sheet_view.showGridLines = False


# ---------------------------------------------------------------- 使い方
def sheet_howto(wb):
    ws = wb.active
    ws.title = "使い方"
    ws.sheet_properties.tabColor = C_MAIN
    title(ws, f"家計簿 {YEAR}  使い方", "Excel 2016以降 / Microsoft 365 / Googleスプレッドシート / Numbers(一部) 対応")
    ws.column_dimensions["A"].width = 4
    ws.column_dimensions["B"].width = 100
    steps = [
        ("STEP 1　設定シート", "「設定」シートで年・費目・月の予算・支払方法を自分用に書き換えます。費目は収入5個・支出25個まで自由に追加/変更できます。"),
        ("STEP 2　毎日の入力", "「1月」〜「12月」シートの左側に、日付・費目（プルダウン）・内容・金額・支払方法を入力するだけ。1か月300行まで入力できます。"),
        ("STEP 3　自動で集計", "各月シートの右側に、収入・支出・収支・貯蓄率と、費目ごとの予算／実績／差額が自動で表示されます。予算オーバーは赤くなります。"),
        ("STEP 4　1年をふり返る", "「年間集計」で費目×12か月の一覧と累計収支、「グラフ」で月ごとの収支と支出の内訳をひと目で確認できます。"),
        ("ヒント", "金額はすべてプラスの数字で入力します（収入か支出かは費目で自動判定）。灰色のセルは自動計算なので触らないでください。"),
        ("ヒント", "日付は 1/15 のように入力すると自動で今年の日付になります。費目名を変えると、過去の入力も新しい名前で選び直す必要があります。"),
        ("Googleスプレッドシートで使う", "Googleドライブにアップロード → 右クリック「アプリで開く」→「Googleスプレッドシート」。スマホからも入力できます。"),
    ]
    r = 4
    for head, body in steps:
        c = ws.cell(row=r, column=2, value=head)
        c.font = font(11, True, "FFFFFF")
        c.fill = fill(C_MAIN)
        c.alignment = Alignment(vertical="center", indent=1)
        ws.row_dimensions[r].height = 22
        c = ws.cell(row=r + 1, column=2, value=body)
        c.font = font(10)
        c.alignment = Alignment(wrap_text=True, vertical="top", indent=1)
        c.fill = fill(C_SUB)
        ws.row_dimensions[r + 1].height = 36
        r += 3
    ws.cell(row=r, column=2, value="本テンプレートは個人・家庭での利用に限ります。再配布・転売はご遠慮ください。").font = font(9, color="777777")


# ---------------------------------------------------------------- 設定
def sheet_settings(wb, sample):
    ws = wb.create_sheet("設定")
    ws.sheet_properties.tabColor = "7F8C8D"
    title(ws, "設定", "白いセルは自由に変更できます")
    for col, w in zip("ABCDEFG", [3, 18, 8, 14, 3, 18, 3]):
        ws.column_dimensions[col].width = w
    ws["B3"] = "年"
    ws["B3"].font = font(10, True)
    ws["C3"] = YEAR
    boxed(ws["C3"], C_INPUT, "0", "center")
    ws["C3"].font = font(12, True, C_MAIN)
    ws.merge_cells("C3:D3")

    header(ws, 5, 2, "費目")
    header(ws, 5, 3, "区分")
    header(ws, 5, 4, "月の予算")
    header(ws, 5, 6, "支払方法")

    cats = ([("収入", n) for n in INCOME_CATS] + [("収入", None)] * (INCOME_SLOTS - len(INCOME_CATS))
            + [("支出", n) for n in EXPENSE_CATS] + [("支出", None)] * (EXPENSE_SLOTS - len(EXPENSE_CATS)))
    for i, (kind, name) in enumerate(cats):
        r = CAT_FIRST + i
        boxed(ws.cell(row=r, column=2, value=name), C_INPUT)
        k = boxed(ws.cell(row=r, column=3, value=kind), C_CALC, align="center")
        k.font = font(10, True, C_INCOME if kind == "収入" else C_EXPENSE)
        b = SAMPLE_BUDGET.get(name) if sample else None
        boxed(ws.cell(row=r, column=4, value=b), C_INPUT, NUM)
    for i in range(10):
        r = CAT_FIRST + i
        boxed(ws.cell(row=r, column=6, value=PAYMENTS[i] if i < len(PAYMENTS) else None), C_INPUT)

    ws["F18"] = "※ 費目の「区分」は行の位置で決まります\n　（上の5行＝収入、下の25行＝支出）"
    ws["F18"].font = font(9, color="777777")
    ws["F18"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells("F18:F21")
    ws.freeze_panes = "A6"

    wb.defined_names["費目リスト"] = DefinedName("費目リスト", attr_text=f"設定!$B${CAT_FIRST}:$B${CAT_LAST}")
    wb.defined_names["支払方法リスト"] = DefinedName("支払方法リスト", attr_text=f"設定!$F${CAT_FIRST}:$F${CAT_FIRST + 9}")


# ---------------------------------------------------------------- 月シート
def sheet_month(wb, m):
    ws = wb.create_sheet(f"{m}月")
    ws.sheet_properties.tabColor = "8BC3A3"
    ws["A1"] = f'=設定!$C$3&"年 {m}月"'
    ws["A1"].font = font(16, True, C_MAIN)
    ws["A2"] = "左の表に入力 → 右側が自動で集計されます"
    ws["A2"].font = font(9, color="777777")
    ws.sheet_view.showGridLines = False

    widths = {"A": 11, "B": 13, "C": 22, "D": 11, "E": 15, "F": 6, "G": 3,
              "H": 13, "I": 6, "J": 11, "K": 11, "L": 11, "M": 10}
    for k, v in widths.items():
        ws.column_dimensions[k].width = v

    for col, t in enumerate(["日付", "費目", "内容", "金額", "支払方法", "区分"], start=1):
        header(ws, 4, col, t)
    ws.cell(row=4, column=6).fill = fill("7F8C8D")

    rng = lambda c: f"${c}${IN_FIRST}:${c}${IN_LAST}"
    for r in range(IN_FIRST, IN_LAST + 1):
        bg = C_INPUT if r % 2 else "FAFCFB"
        boxed(ws.cell(row=r, column=1), bg, "m/d", "center")
        boxed(ws.cell(row=r, column=2), bg)
        boxed(ws.cell(row=r, column=3), bg)
        boxed(ws.cell(row=r, column=4), bg, NUM)
        boxed(ws.cell(row=r, column=5), bg)
        c = ws.cell(row=r, column=6,
                    value=f'=IF(B{r}="","",IFERROR(IF(MATCH(B{r},費目リスト,0)<={INCOME_SLOTS},"収入","支出"),"?"))')
        boxed(c, C_CALC, align="center")
        c.font = font(9, color="777777")

    dv_cat = DataValidation(type="list", formula1="=費目リスト", allow_blank=True,
                            showErrorMessage=True, errorTitle="費目",
                            error="「設定」シートにある費目から選んでください。")
    dv_pay = DataValidation(type="list", formula1="=支払方法リスト", allow_blank=True)
    dv_amt = DataValidation(type="decimal", operator="greaterThanOrEqual", formula1="0",
                            allow_blank=True, showErrorMessage=True, errorTitle="金額",
                            error="金額はプラスの数字で入力してください。")
    dv_date = DataValidation(type="date", operator="between",
                             formula1=f"DATE(設定!$C$3,{m},1)",
                             formula2=f"DATE(設定!$C$3,{m}+1,0)",
                             allow_blank=True, showErrorMessage=True, errorStyle="warning",
                             errorTitle="日付", error=f"{m}月以外の日付です。このまま入力しますか？")
    for dv, col in [(dv_cat, "B"), (dv_pay, "E"), (dv_amt, "D"), (dv_date, "A")]:
        ws.add_data_validation(dv)
        dv.add(f"{col}{IN_FIRST}:{col}{IN_LAST}")

    # KPI
    for col, t, colr in [(8, "収入", C_INCOME), (9, None, None), (10, "支出", C_EXPENSE),
                         (12, "収支", C_MAIN), (13, "貯蓄率", C_MAIN)]:
        if t:
            header(ws, 1, col, t, colr)
    ws.merge_cells("H1:I1")
    ws.merge_cells("J1:K1")
    ws["H2"] = f'=SUMIFS({rng("D")},{rng("F")},"収入")'
    ws["J2"] = f'=SUMIFS({rng("D")},{rng("F")},"支出")'
    ws["L2"] = "=H2-J2"
    ws["M2"] = '=IF(H2=0,"-",L2/H2)'
    ws.merge_cells("H2:I2")
    ws.merge_cells("J2:K2")
    for ref, nf in [("H2", NUM), ("I2", NUM), ("J2", NUM), ("K2", NUM), ("L2", NUM), ("M2", "0.0%")]:
        boxed(ws[ref], C_CALC, nf, "center")
        ws[ref].font = font(13, True)
    ws.row_dimensions[2].height = 26

    # 費目別
    for col, t in enumerate(["費目", "区分", "予算", "実績", "差額", "消化率"], start=8):
        header(ws, 4, col, t)
    for i in range(N_CAT):
        r = 5 + i
        s = CAT_FIRST + i
        ws.cell(row=r, column=8, value=f'=IF(設定!$B${s}="","",設定!$B${s})')
        ws.cell(row=r, column=9, value=f'=IF(H{r}="","",設定!$C${s})')
        ws.cell(row=r, column=10, value=f'=IF(OR(H{r}="",設定!$D${s}=""),"",設定!$D${s})')
        ws.cell(row=r, column=11, value=f'=IF(H{r}="","",SUMIFS({rng("D")},{rng("B")},H{r}))')
        ws.cell(row=r, column=12, value=f'=IF(J{r}="","",IF(I{r}="収入",K{r}-J{r},J{r}-K{r}))')
        ws.cell(row=r, column=13, value=f'=IF(OR(J{r}="",J{r}=0),"",K{r}/J{r})')
        for col, nf, al in [(8, None, None), (9, None, "center"), (10, NUM, None),
                            (11, NUM, None), (12, NUM, None), (13, "0%", "center")]:
            c = boxed(ws.cell(row=r, column=col), C_CALC, nf, al)
        ws.cell(row=r, column=9).font = font(9, color="777777")
        if i == INCOME_SLOTS:
            for col in range(8, 14):
                ws.cell(row=r, column=col).border = Border(left=thin, right=thin, bottom=thin,
                                                           top=Side(style="medium", color=C_MAIN))
    last = 4 + N_CAT
    red = PatternFill("solid", start_color="FDE2E1", end_color="FDE2E1")
    ws.conditional_formatting.add(f"L5:L{last}", CellIsRule(operator="lessThan", formula=["0"], fill=red,
                                                            font=Font(name=FONT, color="C00000", bold=True)))
    ws.conditional_formatting.add(f"M5:M{last}", DataBarRule(start_type="num", start_value=0,
                                                             end_type="num", end_value=1, color="8BC3A3"))

    ws.freeze_panes = "A5"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "4:4"


# ---------------------------------------------------------------- 年間集計
def sheet_year(wb):
    ws = wb.create_sheet("年間集計")
    ws.sheet_properties.tabColor = C_MAIN
    ws["A1"] = '=設定!$C$3&"年  年間集計"'
    ws["A1"].font = font(16, True, C_MAIN)
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 13
    ws.column_dimensions["B"].width = 6
    for col in range(3, 15):
        ws.column_dimensions[ws.cell(row=1, column=col).column_letter].width = 9.5
    for col, w in zip("OPQR", [11, 10, 11, 11]):
        ws.column_dimensions[col].width = w

    heads = ["費目", "区分"] + [f"{m}月" for m in range(1, 13)] + ["合計", "月平均", "年間予算", "差額"]
    for col, t in enumerate(heads, start=1):
        header(ws, 4, col, t)
    for i in range(N_CAT):
        r = 5 + i
        s = CAT_FIRST + i
        ws.cell(row=r, column=1, value=f'=IF(設定!$B${s}="","",設定!$B${s})')
        ws.cell(row=r, column=2, value=f'=IF(A{r}="","",設定!$C${s})')
        for m in range(1, 13):
            ws.cell(row=r, column=2 + m, value=f"=IF($A{r}=\"\",\"\",N('{m}月'!K{r}))")
        ws.cell(row=r, column=15, value=f'=IF(A{r}="","",SUM(C{r}:N{r}))')
        ws.cell(row=r, column=16, value=f'=IF(A{r}="","",O{r}/12)')
        ws.cell(row=r, column=17, value=f'=IF(OR(A{r}="",設定!$D${s}=""),"",設定!$D${s}*12)')
        ws.cell(row=r, column=18, value=f'=IF(Q{r}="","",IF(B{r}="収入",O{r}-Q{r},Q{r}-O{r}))')
        for col in range(1, 19):
            c = boxed(ws.cell(row=r, column=col), C_CALC if col != 15 else C_SUB,
                      NUM if col >= 3 else None, "center" if col == 2 else None)
        ws.cell(row=r, column=2).font = font(9, color="777777")
    last = 4 + N_CAT
    ws.conditional_formatting.add(f"R5:R{last}", CellIsRule(operator="lessThan", formula=["0"],
                                                            font=Font(name=FONT, color="C00000", bold=True)))

    # 合計行
    r0 = last + 2  # 36
    rows = [("収入合計", C_INCOME), ("支出合計", C_EXPENSE), ("収支", C_MAIN),
            ("貯蓄率", C_MAIN), ("累計収支", C_MAIN)]
    for k, (label, colr) in enumerate(rows):
        r = r0 + k
        c = ws.cell(row=r, column=1, value=label)
        c.font = font(10, True, "FFFFFF")
        c.fill = fill(colr)
        c.border = BORDER
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
        for col in range(3, 16):
            L = ws.cell(row=r, column=col).column_letter
            if label == "収入合計":
                f = f'=SUMIFS({L}$5:{L}${last},$B$5:$B${last},"収入")'
            elif label == "支出合計":
                f = f'=SUMIFS({L}$5:{L}${last},$B$5:$B${last},"支出")'
            elif label == "収支":
                f = f"={L}{r0}-{L}{r0 + 1}"
            elif label == "貯蓄率":
                f = f'=IF({L}{r0}=0,"-",{L}{r0 + 2}/{L}{r0})'
            else:
                if col == 15:
                    f = None
                elif col == 3:
                    f = f"=C{r0 + 2}"
                else:
                    prev = ws.cell(row=r, column=col - 1).column_letter
                    f = f"={prev}{r}+{L}{r0 + 2}"
            c = ws.cell(row=r, column=col, value=f)
            boxed(c, C_SUB, "0.0%" if label == "貯蓄率" else NUM)
            c.font = font(10, True)
    ws.freeze_panes = "C5"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    return ws, r0


# ---------------------------------------------------------------- グラフ
def sheet_chart(wb, ys, r0):
    ws = wb.create_sheet("グラフ")
    ws.sheet_properties.tabColor = C_MAIN
    ws["A1"] = '=設定!$C$3&"年  グラフ"'
    ws["A1"].font = font(16, True, C_MAIN)
    ws.sheet_view.showGridLines = False

    cats = Reference(ys, min_col=3, max_col=14, min_row=4)
    bar = BarChart()
    bar.type = "col"
    bar.title = "月ごとの収入と支出"
    bar.y_axis.title = "円"
    bar.y_axis.numFmt = "#,##0"
    for rr, name in [(r0, "収入"), (r0 + 1, "支出")]:
        bar.series.append(Series(Reference(ys, min_col=3, max_col=14, min_row=rr, max_row=rr), title=name))
    bar.set_categories(cats)
    bar.series[0].graphicalProperties.solidFill = C_INCOME
    bar.series[1].graphicalProperties.solidFill = C_EXPENSE
    line = LineChart()
    line.series.append(Series(Reference(ys, min_col=3, max_col=14, min_row=r0 + 4, max_row=r0 + 4), title="累計収支"))
    line.set_categories(cats)
    line.series[0].smooth = False
    line.series[0].graphicalProperties.line.solidFill = C_MAIN
    line.series[0].graphicalProperties.line.width = 28000
    line.y_axis.axId = 200
    line.y_axis.title = "累計収支"
    line.y_axis.numFmt = "#,##0"
    line.y_axis.crosses = "max"
    for ax in (bar.x_axis, bar.y_axis, line.y_axis):
        ax.delete = False
    bar += line
    bar.height, bar.width = 9, 22
    bar.legend.position = "b"
    ws.add_chart(bar, "A3")

    e_first = 5 + INCOME_SLOTS
    e_last = 4 + N_CAT
    hb = BarChart()
    hb.type = "bar"
    hb.title = "支出の内訳（年間）"
    hb.add_data(Reference(ys, min_col=15, min_row=e_first, max_row=e_last), titles_from_data=False)
    hb.set_categories(Reference(ys, min_col=1, min_row=e_first, max_row=e_last))
    hb.series[0].graphicalProperties.solidFill = C_EXPENSE
    hb.x_axis.scaling.orientation = "maxMin"
    hb.y_axis.numFmt = "#,##0"
    hb.legend = None
    hb.x_axis.delete = False
    hb.y_axis.delete = False
    hb.x_axis.tickLblSkip = 1
    hb.height, hb.width = 14, 22
    ws.add_chart(hb, "A22")


# ---------------------------------------------------------------- 記入例データ
def fill_sample(wb):
    rnd = random.Random(2027)
    shops = {
        "食費": ["スーパー", "コンビニ", "八百屋", "ドラッグストア(食品)", "パン屋"],
        "外食": ["ランチ", "カフェ", "回転寿司", "ラーメン", "ファミレス"],
        "日用品": ["洗剤・ティッシュ", "100円ショップ", "ドラッグストア"],
        "交通費": ["ICカードチャージ", "電車", "バス"],
        "趣味・娯楽": ["本", "映画", "ゲーム", "スポーツジム"],
        "交際費": ["飲み会", "プレゼント", "お祝い"],
        "衣服・美容": ["美容院", "服", "靴"],
        "医療費": ["内科", "歯医者", "薬局"],
    }
    for m in range(1, 13):
        ws = wb[f"{m}月"]
        days = (dt.date(YEAR + (m == 12), m % 12 + 1, 1) - dt.timedelta(days=1)).day
        ent = []
        ent.append((25, "給与", "会社", 280000 + (5000 if m >= 4 else 0), "銀行振込"))
        if m in (6, 12):
            ent.append((10, "賞与", "夏のボーナス" if m == 6 else "冬のボーナス", 420000, "銀行振込"))
        if rnd.random() < 0.6:
            ent.append((rnd.randint(5, 28), "副業", "Webライティング", rnd.randrange(8000, 40000, 1000), "銀行振込"))
        ent += [(27, "住居費", "家賃", 85000, "口座引落"),
                (20, "通信費", "スマホ・ネット", 7980, "クレジットカード"),
                (26, "保険", "生命保険", 12000, "口座引落"),
                (15, "サブスク", "動画・音楽", 2480, "クレジットカード"),
                (rnd.randint(10, 20), "水道光熱費", "電気", rnd.randrange(6000, 13000, 10) + (4000 if m in (1, 2, 8, 12) else 0), "クレジットカード"),
                (rnd.randint(10, 20), "水道光熱費", "ガス", rnd.randrange(3000, 6500, 10), "口座引落")]
        if m % 2 == 0:
            ent.append((18, "水道光熱費", "水道", 5200, "口座引落"))
        ent.append((rnd.randint(1, 10), "教育", "オンライン講座", 4000, "クレジットカード"))
        plan = [("食費", 14, 800, 6000), ("外食", 4, 900, 3500), ("日用品", 3, 300, 3000),
                ("交通費", 2, 1000, 3000), ("趣味・娯楽", 2, 800, 5000), ("交際費", 1, 3000, 6000),
                ("衣服・美容", 1, 3000, 9000), ("医療費", rnd.choice([0, 0, 1]), 1200, 4000)]
        for cat, n, lo, hi in plan:
            for _ in range(n):
                ent.append((rnd.randint(1, days), cat, rnd.choice(shops[cat]), rnd.randrange(lo, hi, 10),
                            rnd.choice(["現金", "クレジットカード", "電子マネー", "QRコード決済"])))
        if m in (3, 8, 12):
            ent.append((rnd.randint(1, days), "特別費", {3: "家電買い替え", 8: "帰省", 12: "年末年始"}[m],
                        {3: 38000, 8: 45000, 12: 30000}[m], "クレジットカード"))
        ent.sort(key=lambda e: e[0])
        for i, (d, cat, memo, amt, pay) in enumerate(ent):
            r = IN_FIRST + i
            ws.cell(row=r, column=1, value=dt.date(YEAR, m, d))
            ws.cell(row=r, column=2, value=cat)
            ws.cell(row=r, column=3, value=memo)
            ws.cell(row=r, column=4, value=amt)
            ws.cell(row=r, column=5, value=pay)


def build(sample):
    wb = Workbook()
    sheet_howto(wb)
    sheet_settings(wb, sample)
    for m in range(1, 13):
        sheet_month(wb, m)
    ys, r0 = sheet_year(wb)
    sheet_chart(wb, ys, r0)
    if sample:
        fill_sample(wb)
    wb.active = 0
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / (f"家計簿{YEAR}_記入例.xlsx" if sample else f"家計簿{YEAR}.xlsx")
    wb.save(path)
    print("saved", path)


if __name__ == "__main__":
    build(sample=False)
    build(sample=True)
