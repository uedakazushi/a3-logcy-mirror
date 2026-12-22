# アフィン三空間の log Calabi–Yau 開部分の HMS

2026-12-22 / v0.2　日本語研究草稿

[研究方針](00_research_plan.md) → [主原稿](papers/a3-logcy-hms.tex) → [研究ノート・文献比較](01_research_notes.md) · [作業指示](AGENTS.md)

**三変数の積が一となる超曲面の補空間から座標軸を一本除くと、鏡では何を取り去るのか。** $M=\{uv=1+x+y,\ xy\ne0\}$ の指数3のハンドル一つを除く。上側の余芯の像は軸の構造層のシフトになり、制限は開制限になる。異なる二つの余芯の間で正に巻いても交点が二つしかないことが、対象の決定に効く。

| 主稿 | 証明を収録した内容 |
|---|---|
| 定理1.1、§2 | 直線の除去と制限の図式。制限した構造層の非零 Massey 積と三軸の Yoneda 積 |
| §3、[定理4.1](papers/sections/handles.tex) | 下位領域の完備化を Gammage–Le の二射線模型に同定。正の余法線二つと共通の充填方向を決定 |
| [定理5.3、5.6](papers/sections/restriction.tex) | GPS の商と中心作用。符号局所系を使って外側の同値を一度選び、三軸の核を区別 |
| [定理6.1、命題6.3、系6.6](papers/sections/cocores.tex) | 二交点の wrapped Floer 群と最小自由分解から余芯自身を決定。下位の HMS も独立に導出 |

主結果は既知の外側の HMS と GPS の商定理等に依存する。三つの包含では同じ完全シンプレクティック多様体上で原始形式の完全微分だけの変更を許し、標的の同値を商から選ぶ。両端の既存の同値を別々に固定した場合の座標の単元倍とシフトは未決定。公表前の独立検証と新規性の確認は残る。開トーラスのない D 型の計画は[方針](00_research_plan.md)と[ノート §3](01_research_notes.md)に分けた。

## 再現

日本語フォントと LuaTeX-ja を含む TeX Live または MacTeX、BibTeX、latexmk、Python 3、SymPy（確認版1.14.0）を用いる。repo 直下で実行する。

```sh
latexmk -norc -r "$PWD/.latexmkrc" "$PWD/papers/a3-logcy-hms.tex"
python -B checks/coordinates.py
```

VS Code では repo 直下を開き LaTeX Workshop の既定レシピを用いる。PDF と SyncTeX は build/ に出力し、Git では追跡しない。正本は main。外部の計算入力は不要。

v0.2 で17頁を組版し、引用17件、相互参照、SyncTeX を確認した。検算は三軸の Koszul 複体、上下の Hessian、Čech の定義系、座標の巡回・符号、巻きの恒等式、二交点の横断性、D 型の初例の遷移を対象とする。解析的評価・継続写像・圏同値は原稿中で数学的に論じた。計算機による Floer 理論の検証、形式証明、VS Code UI の操作は行っていない。
