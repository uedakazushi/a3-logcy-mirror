# 直線、余芯、開トーラスを持たない族

2026-12-22 / v0.2

[方針](00_research_plan.md) · [主原稿](papers/a3-logcy-hms.tex) · [書誌](papers/references.bib)

## 1. 二つの証明と確認箇所

**幾何から商へ**　[主稿 §3](papers/a3-logcy-hms.tex) の $L=10$ で $\Phi\le150$ の外には指数3の一点があり、余芯は $v=-\bar u,\ y=\bar x$ で与えられる。[§4](papers/sections/handles.tex) は大きい $L$ へ移し、$\delta=e^{-L/10}$ より小さい項を方程式から消す。非正則な切替帯の $d\Phi(Z)$ は $L^2$ の正の定数倍以上である。両側の充填は計量の選択に依存する絵を介さず、積パラメータと入射襟付きで取り出す。完備化の完全同型を主張する。変形全体の Weinstein ホモトピーは不要。GL の貼合せを使う箇所は [§5](papers/sections/restriction.tex) 定理5.3。各片での背景類の消滅だけから全体での消滅は言えず、両方で同じ円板の枠を使う。

**余芯から商へ**　[§6](papers/sections/cocores.tex) は下位の HMS を要しない。§3、§4 の芯と巻数、§5 の自己同値・符号指標と外側の HMS を使う。$\Theta_i$ 単独は固有でない。対称平滑最大値を使うと、無限遠の各余芯だけを他の二つから離して回転できる。別々の平方根の枝で同じ回転を定義でき、周期は $4\pi$ で十分。GPS Lemma 2.2 と Lemma-Definition 2.28(ii) から共終列の全段で二交点の Floer 群が保たれる。有限位数の捻りにより台がトーラス不変となり、三組の有限交叉から軸または原点に絞る。原点の Betti 数の等号が非被約構造を、非零点の無限軌道が軸の途中の余分な成分を排除する。厚閉包だけから特定の対象は決まらない。

**独立の検証で見る箇所**　共通領域への三つの移送は同時に同じ原始形式を保つ写像ではない。各々で実部分を保つ Moser 移送を使う。$\Theta$ の平滑化を半代数的と仮定しない。曲線選択は微分の凸包条件に使う。符号局所系による捻りがスピン構造の変更と対応する規約、自己同値の中心の向き、選んだ grading の引戻しを点検する。§6 の対象決定では混合 Floer 群の全次元しか使わず、二交点の個々の次数と積の直接の円板計数は未実施である。

## 2. 標識と残る計算

$R=\mathbb C[x_1,x_2,x_3,t^{-1}]$、$t=x_1x_2x_3-1$ とし、$a,b$ を消える二座標とする。

| 検査対象 | 主稿の結果 |
|---|---|
| 余芯の厚閉包 | $\operatorname{Perf}_{V(a,b)}(X)$。三つの符号で軸を区別する |
| 余芯自身 | シフトを除き構造層。自己環は $\mathbb C[x_i]\otimes\bigwedge^*\mathbb C^2$ |
| 構造層の制限像 | $R_a\oplus R_b\longrightarrow R_{ab}$ の Čech 代数、$\langle a,[1/(ab)],b\rangle=1\bmod(a,b)$ |
| 異なる余芯の積 | 正規化後、次数1と2が各一次元。異なる三軸を通る次数1二本の積は非零、往復は零 |

**未解決の標識**　AS と GL を独立に固定したときの $x_j\mapsto c_jt^{n_j}x_{\pi(j)}$、$t\mapsto t^{\pm1}$ とシフトを求める。候補は共通の芯の小余接束への制限。両側でトーラスへの制限が $R\to R[1/(x_1x_2)]$ を与えることを示せば単射性が使える。必要なのは GPS の入れ子の制限と停止除去が両方のチャートで対応する証明である。GPS §11.1 が予想として述べる他の制限関手との比較は前提にしない。原点に台を持つ二核の交わりと、三つの商の標識を両立させる問題を区別する。

### 二項式中心から外れる最小例

$t=pAB-1+p$、$q=AB+1$ とする。アフィン化は $pq=t+1$ と $AB=q-1$ で二項式中心を持つ。$p=A=0$ を除くと、$(p,A,t)$ で二中心 $p=0,t=-1$ と $A=0,t=p-1$ を用いる。後者は $p=0,1,\infty$ を除いた射影直線。分類稿定理30.2より中心の穿孔数は総計5で、どの模型でも二項式だけには戻せない。この例では開トーラスの像も四つから三つに減る。まず三点穿孔球面を中心とする押出しで二つの貼合せ関手を決める。中心単体の圏を置き換えただけでは結論は出ない。

## 3. D 型の全域を覆う二つの開集合

分類稿系30.5の具体化。$D=s^2-1$、$H=s^2-4$、$L=0$ なら
$f=p^2-Dy^2+H$、$\Delta=D(D-3)$。切断 $p_0=\sqrt3,\ y_0=1$ を固定する。
$(p-p_0,y-y_0)=\lambda(Q,R)$、$V=Q^2-DR^2,\ b=2(\sqrt3 Q-DR)$ と書くと
$f=\lambda(\lambda V+b)$ であり、$V=b=0$ の上は空なので次の二開集合で全域を覆う。

**$b\ne0$ の側。** $z=R/b,\ l=\lambda b$ で $Q/b=(1/2+Dz)/\sqrt3$ となる。従って
\[
 P(s,z)=V/b^2=1/12+Dz/3+D(D-3)z^2/3,\qquad
 U_b=\operatorname{Spec}\mathbb C[s,z,l^{\pm1},(1+lP)^{-1}].
\]
**$V\ne0$ の側。** $V=1$ に規格化する二重被覆で
\[
 Q'^2-DR'^2=1,\quad b'=2(\sqrt3 Q'-DR'),\quad
 l'\ne0,\quad l'+b'\ne0.
\]
$U_V$ は $(Q',R',l')$ の同時符号反転による自由商。重なりは $b'\ne0$ で、
$z=R'/b',\ l=l'b'$、$P=1/b'^2$。逆は $b'^2=1/P$ の二根の選択で、商では一意。
両表示とも $f=l(1+lP)=l'(l'+b')$ となる。二曲線の交点の数だけではこの遷移は復元できない。

したがって完全複体の Zariski 降下で
\[
 \operatorname{Perf}(U)\simeq\operatorname{Perf}(U_b)
 \times^h_{\operatorname{Perf}(U_b[P^{-1}])}\operatorname{Perf}(U_V).
\]
ここで $U_b[P^{-1}]$ は $P$ の非消滅開集合。第二の制限は上の二重被覆で同変構造を伴う。これは B 側の計算である。A 側の sectorial descent は一般に余極限を与えるため、対応する制限の随伴や加群圏を使う際にはコンパクト性の保存と降下を証明する必要がある。最初は両側を別々にミラー化する前に、交わりでの符号反転と座標環への作用を固定する。切断を変えた表示との比較がモデルの選択依存性を検出する。

## 4. 文献との境界

- [Chan–Pomerleano–Ueda, Theorems 1.2, 1.6](https://arxiv.org/abs/1602.07075) と [Abouzaid–Sylvan, Theorem 1.2](https://arxiv.org/abs/2107.05068) が外側の比較の出発点。後者の Theorem 1.4 の点対象も台の試験に使える。点層の実現から直線の余芯の幾何的同定は出ない。
- [Gammage–Le, Constructions 2.6, 2.12, 4.7, Theorem 4.12](https://arxiv.org/abs/2103.12232) は二射線の端点。[2026年8月5日改訂版](https://sigma-journal.com/2022/055/)で削除された旧第5節は使わない。[Gammage 単著の掲載ページ](https://doi.org/10.1112/blms.13126) に2026年7月の訂正がある。訂正文の詳細は未照合なので同論文から骨格の同定を仮定しない。
- [Hlavinka, Theorem 1.5](https://arxiv.org/abs/2611.12751) は really full rank の cluster model と freezing・deletion・contraction 等の関手性。[Hu–Shende](https://arxiv.org/abs/2611.11660) の主対象は full rank sink recurrent の場合。今回の二射線の表示は二方向の像が一致する。この表示での非適用は、先行研究が同じ関手を他の構成で扱っていないことの証明にはならない。
- [Sylvan, Example 1.4](https://arxiv.org/abs/1908.02317) は平面の原点の除去を扱う先例。[Ganatra–Pardon–Shende, Proposition 11.2](https://arxiv.org/abs/1809.03427) は Weinstein の内側と差に対する制限の商表示。一般の Liouville 包含への拡張は用いない。
- [Hacking–Keating, Theorem 1.1](https://arxiv.org/abs/2005.05010) は最大境界を持つ曲面の distinguished complex structure を扱う。一般点の曲面の HMS を各点で選んでも、三次元の家族のモノドロミーや特異ファイバーの関手は定まらない。

- [Kartal](https://arxiv.org/abs/2109.12256) の局所系作用と Lemma 5.7、[GPS §5.3](https://arxiv.org/abs/1809.08807) の偏極由来の次数・向き、[Fang–Sun–Zhou](https://arxiv.org/abs/2605.16040) の骨格上の同値と sector 構成の留保を参照。\n\n現段階で優先権を主張しない。三本を同時に扱う標識付きの比較と、非二項式の中心、開トーラスを持たない族との関係を公表前に再調査する。
