# アフィン三空間の log Calabi–Yau 開部分の HMS

2026-12-25 / v0.11　座標軸稿 v0.3

[研究方針](00_research_plan.md) → [主原稿](papers/a3-logcy-mirror.tex) → [研究ノート・文献比較](01_research_notes.md) · [作業指示](AGENTS.md)

Fermat 補集合を A 側に置く研究は [楕円境界の Fermat 稿](https://github.com/uedakazushi/elliptic-logcy/blob/main/papers/fermat.tex) を参照。

## 主論文　[座標軸の除去と Weinstein ハンドルの余芯](papers/a3-logcy-mirror.tex)

$x_1x_2x_3\ne1$ から座標軸を一本除いても正則函数環は変わらない。鏡 $uv=1+x+y$（$xy\ne0$）で指数3のハンドルを一つ除くと、どの軸を除いたかが余芯から分かる。さらに除去後の領域は、体積形式が正の単純正規交叉コンパクト化で高々単純極を持つ滑らかなアフィン多様体としては実現できない。

| 座標軸の主稿 | 証明を収録した内容 |
|---|---|
| 定理1.1、§2 | 三つの余芯と三軸の構造層の同時対応。制限の図式、Massey 積、三軸の Yoneda 積 |
| §3、[定理4.1、系4.3](papers/sections/handles.tex) | 数値レベルでの切出し、下位領域の二射線模型と巻数が全射のトーラス |
| [命題5.2、5.5](papers/sections/restriction.tex) | 商関手の一意性の範囲と局所系による三座標の整数重み |
| [定理6.1、命題6.3、補題6.4](papers/sections/cocores.tex) | 正の巻き、二交点の次数と最小自由分解。相対シフトは全て零 |
| 定理1.2、[§7](papers/sections/quotient.tex) | 下位の HMS の導出、全次数の SH の加群表示。Hu–Shende の有限性仮定の必要性と次数の選択に依存しないアフィン実現への障害 |

外側の HMS、GPS の商定理などに依存する。三包含では原始形式をコンパクト台の完全形式だけ変更し、標的の同値は各商から選ぶ。独立に固定した両端の同値の単元倍とシフト、および極の条件を外したアフィン実現は未決定。先取権を断定しない。開トーラスのない D 型は[方針](00_research_plan.md)と[ノート §3](01_research_notes.md)の研究計画である。

## 再現

日本語フォントと LuaTeX-ja を含む TeX Live または MacTeX、BibTeX、latexmk、Python 3、SymPy（確認版1.14.0）を用いる。repo 直下で実行する。

```sh
latexmk -norc -r "$PWD/.latexmkrc" "$PWD/papers/a3-logcy-mirror.tex"
python -B checks/coordinates.py
```

VS Code では repo 直下を開き LaTeX Workshop の既定レシピを用いる。PDF と SyncTeX は build/ に出力し、Git では追跡しない。正本は main。外部の計算入力は不要。

座標軸の主稿 v0.3 で22頁を組版し、引用36件、相互参照、SyncTeX を確認した。検算は三軸の Koszul 複体、上下の Hessian、Čech の定義系、座標の巡回・符号、整数重みと逆写像の番号付け、円板上の流、巻きの恒等式、二交点の横断性と接平面の回転、D 型の初例の遷移を対象とする。解析的評価・継続写像・圏同値は原稿中で数学的に論じた。計算機による Floer 理論の検証、形式証明、VS Code UI の操作は行っていない。
