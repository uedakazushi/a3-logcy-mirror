# アフィン三空間の log Calabi–Yau 開部分の HMS

2026-12-25 / v0.10　Fermat 主稿 v0.6・座標軸の独立稿 v0.3

[研究方針](00_research_plan.md) → [主原稿](papers/a3-logcy-mirror.tex) → [研究ノート・文献比較](01_research_notes.md) · [作業指示](AGENTS.md)

## 最優先課題　Fermat 三次曲面の補集合と Hesse 族

[Fermat 主稿](papers/a3-logcy-mirror.tex)では (4) の $X=\{1+x_1^3+x_2^3+x_3^3\ne0\}$ を **A 側**に置く。被覆上の次数の障害から、$a^3+b^3+c^3+hzabc=0$ の商スタックを検討する。以下は草稿の証明案で、主張1.2の全 wrapped HMS は幾何的比較を独立検証中である。

- 定理1.3は巻数付きの環同型。[$SH$ の分裂と面の制限](papers/sections/fermat-sh.tex)、[節点での変形と $HH$ の積](papers/sections/fermat-hh.tex)から、六つの捩れ成分とその積まで同定する。
- [命題4.1–4.2、4.4](papers/sections/fermat-glue.tex)は Gammage–Le による代数側の押し出し、Keating の曲面との比較、[Doran–Kostiuk–You §6.1](https://arxiv.org/abs/2112.12891) の階数二の模型の商スタックによるコンパクト化。
- [定理5.1・命題5.2・系5.3](papers/sections/fermat-slag.tex)は Collins–Li 計量での局所特殊 Lagrange トーラス束、周期格子の指数九と被覆変換の制約。
- [定理6.1・系6.2](papers/sections/fermat-end.tex)は平衡領域のトーラス束と半平坦なミラーの端との滑らかな双対性。モノドロミーの係数は両側とも 3, 9 となる。元のファイバーはどの原始形式に対しても非完全。
- [定理7.1・命題7.4](papers/sections/fermat-affine.tex)は二方向で別々の底写像を構成し、各方向で定数倍を除き整アフィン構造を合わせる。同じ底写像による同時交換は、この二つの束を固定する限り、指定した体積を持つ任意のミラー Kähler 形式で不可能。大域 SYZ は未解決。
- [定理7.5・系7.6](papers/sections/fermat-moved.tex)ではミラーの角トーラスを変形し、端上に Ricci 平坦計量と特殊 Lagrange 束を構成する。[定理7.7–7.13](papers/sections/fermat-precision.tex)では解を選び直し、同じ写像で一方向の周期は厳密に、逆方向は一階まで $O(e^{-c\sqrt{r_H}})$ で一致。底の周期計量の相対誤差も同じ。平均方程式の誤差の最適指数は $4\pi$。厳密な交換には楕円曲線上の Hessian の振動が必要となる。実際の交換の可否と完備延長は未決定。
- [第8節の McKay 対応](papers/sections/fermat-arms.tex)と[補助束の路](papers/sections/fermat-paths.tex)、[第9節の旗](papers/sections/fermat-cup.tex)、[第10節の穿孔とハンドル](papers/sections/fermat-sector.tex)を経て、[第11節](papers/sections/fermat-single.tex)で一臨界点の挿入の右随伴を回収する。[第12節](papers/sections/fermat-marked.tex)で八球面の像を一つの同値で決定し、[第13節](papers/sections/fermat-order.tex)で巡回順を復元する。**定理13.3は追加仮定を外した全 wrapped HMS の証明案**。公表前の独立検証の中心は命題10.1、命題11.2、補題11.5、補題12.2の幾何的な標識。
- **定理12.3・系12.4は全同値から独立した曲面上の分類**。境界への制限が零で、固定した例外濾過の各係数の総次元が一以下の球面的対象は、三点の配置に応じシフトを除き9、36、90個。Fermat の90個を matching sphere で実現する系12.6は補助束の比較を使う。全ての球面的対象や Hamilton 同位類の分類は主張しない。

## 独立論文　[座標軸の除去と Weinstein ハンドルの余芯](papers/coordinate-axes.tex)

$x_1x_2x_3\ne1$ から座標軸を一本除いても正則函数環は変わらない。鏡 $uv=1+x+y$（$xy\ne0$）で指数3のハンドルを一つ除くと、どの軸を除いたかが余芯から分かる。さらに除去後の領域は、体積形式が正の単純正規交叉コンパクト化で高々単純極を持つ滑らかなアフィン多様体としては実現できない。

| 座標軸の独立稿 | 証明を収録した内容 |
|---|---|
| 定理1.1、§2 | 三つの余芯と三軸の構造層の同時対応。制限の図式、Massey 積、三軸の Yoneda 積 |
| §3、[定理4.1、系4.3](papers/sections/handles.tex) | 数値レベルでの切出し、下位領域の二射線模型と巻数が全射のトーラス |
| [命題5.2、5.5](papers/sections/restriction.tex) | 商関手の一意性の範囲と局所系による三座標の整数重み |
| [定理6.1、命題6.3、補題6.4](papers/sections/cocores.tex) | 正の巻き、二交点の次数と最小自由分解。相対シフトは全て零 |
| 定理1.2、[§7](papers/sections/quotient.tex) | 下位の HMS の導出、全次数の SH の加群表示。Hu–Shende の有限性仮定の必要性と次数の選択に依存しないアフィン実現への障害 |

外側の HMS、GPS の商定理などに依存する。三包含では原始形式をコンパクト台の完全形式だけ変更し、標的の同値は各商から選ぶ。独立に固定した両端の同値の単元倍とシフト、および極の条件を外したアフィン実現は未決定。先取権を断定しない。開トーラスのない D 型は[方針](00_research_plan.md)と[ノート §4](01_research_notes.md)の研究計画である。

## 再現

日本語フォントと LuaTeX-ja を含む TeX Live または MacTeX、BibTeX、latexmk、Python 3、SymPy（確認版1.14.0）を用いる。repo 直下で実行する。

```sh
latexmk -norc -r "$PWD/.latexmkrc" "$PWD/papers/a3-logcy-mirror.tex"
latexmk -norc -r "$PWD/.latexmkrc" "$PWD/papers/coordinate-axes.tex"
python -B checks/coordinates.py
python -B checks/fermat.py
```

VS Code では repo 直下を開き LaTeX Workshop の既定レシピを用いる。PDF と SyncTeX は build/ に出力し、Git では追跡しない。正本は main。外部の計算入力は不要。

Fermat 稿 v0.6 は61頁、引用39件、相互参照、SyncTeX を確認した。検算は SymPy 1.14 の Smith 分解と外積代数で、整数不変格子、式 (3.4) の微分と基底、整数モノドロミー、第一 Fourier 係数、作用微分の方程式、部分 Legendre 変換・障壁・周期計量の主項、重みの共役・第一余弦成分の消去に使う作用素・平均行列式の恒等式、八対象の Euler 行列と十二係数での整数核、符号を除く候補の全列挙、三点と直線・二次曲線の条件を確認する。Floer 理論や収束評価は計算の対象外である。

座標軸の独立稿 v0.3 で22頁を組版し、引用36件、相互参照、SyncTeX を確認した。検算は三軸の Koszul 複体、上下の Hessian、Čech の定義系、座標の巡回・符号、整数重みと逆写像の番号付け、円板上の流、巻きの恒等式、二交点の横断性と接平面の回転、D 型の初例の遷移を対象とする。解析的評価・継続写像・圏同値は原稿中で数学的に論じた。計算機による Floer 理論の検証、形式証明、VS Code UI の操作は行っていない。
