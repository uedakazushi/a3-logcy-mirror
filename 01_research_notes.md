# 座標軸の除去と D 型

2026-12-25 / v0.11

[方針](00_research_plan.md) · [主原稿](papers/a3-logcy-mirror.tex) · [共通書誌](papers/references.bib)

## 1. 座標軸稿の主定理の依存関係と検証点

**外側の幾何**　[座標軸稿 §3](papers/a3-logcy-mirror.tex) で $L=10$ の $\Phi\le150$ の外には指数3の一点があり、余芯は $v=-\bar u,\ y=\bar x$。[§4](papers/sections/handles.tex) で $L$ を大きくし、$\delta=e^{-L/10}$ より小さい項を消す。非正則な切替帯で $d\Phi(Z)$ の正の下界を示す。定理4.1の二つの付着写像の比較は入射襟と積パラメータを保つ。両側で同じ円板の枠と回転を選ぶ。各片の背景類が零というだけでは全体での消滅は出ない。主結果に必要なのは系4.3のトーラスと巻数であり、GL の貼合せの HMS や切替中の Weinstein ホモトピーは不要。

**中心の作用**　[§5](papers/sections/restriction.tex)。GPS の生成定理は一般位置の固有に埋め込まれた余芯に使う。局所係数で捻ったトーラスは米田加群で扱い、自明なトーラスだけを生成する。符号で三軸を番号付けし、生成対象の自己準同型への単射と巻数の直和から全重みを決定する。双対局所系に取り替える一斉反転を許す。§6 の移送 $f_i$ の巻数は表示変換 $F_i$ の逆である。

**余芯の像**　[§6](papers/sections/cocores.tex)。$\Theta_i$ 一つでは固有でない。平滑最大値自体の半代数性は不要で、曲線選択は微分の凸包条件に使う。三つの移送ごとに実部分を保つ Moser 同型を構成する。各余芯の端の正の回転は平方根の枝によらず、接触流の周期 $4\pi$ で十分。GPS Lemma 2.2 と Lemma-Definition 2.28(ii) による継続同型が二交点の非零性を保証する。次元の上界だけでは台の有限交叉の証明に足りない。原点の Betti 数の等号で冪零肥厚を排除し、二乗位相の同一の持ち上げによる二次数を用いて相対シフトを決定。積は同値と Koszul 分解から得る。擬正則三角形の直接計数はしていない。

**アフィン実現**　[§7](papers/sections/quotient.tex)。$SH^j$ の表示は加群としてのもの。$Q=R_{ab}/(R_a+R_b)$ が次数1–4の全てに現れる。一つの次数での非有限性だけで次数を指定しない実現を否定してはいけない。全代数の冪零イデアル $J$ は内在的で、$J/J^2$ の部分加群 $Q$ は $a$ 倍が全射かつ局所冪零。この二性質と $t+1=x_1x_2x_3$ が補題7.5の核心。Hu–Shende Lemma 4.4 が与える各次数有限性と、対数スペクトル系列の次数の非負性の両方が必要である。極が二位以上のときにこれを適用しない。

## 2. 標識と残る計算

$R=\mathbb C[x_1,x_2,x_3,t^{-1}]$、$t=x_1x_2x_3-1$ とし、$a,b$ を消える二座標とする。

| 検査対象 | 座標軸稿の結果 |
|---|---|
| 余芯の厚閉包 | $\operatorname{Perf}_{V(a,b)}(X)$。三つの符号で軸を区別する |
| 余芯自身 | 全体を一度シフトして構造層。自己環は $\mathbb C[x_i]\otimes\bigwedge^*\mathbb C^2$ |
| 構造層の制限像 | $R_a\oplus R_b\longrightarrow R_{ab}$ の Čech 代数、$\langle a,[1/(ab)],b\rangle=1\bmod(a,b)$ |
| 異なる余芯の積 | 正規化後、次数1と2が各一次元。異なる三軸を通る次数1二本の積は非零、往復は零 |

**未解決の標識**　AS と GL を独立に固定したときの $x_j\mapsto c_jt^{n_j}x_{\pi(j)}$、$t\mapsto t^{\pm1}$ とシフトを求める。候補は共通の芯の小余接束への制限。両側でトーラスへの制限が $R\to R[1/(x_1x_2)]$ を与えることを示せば単射性が使える。必要なのは GPS の入れ子の制限と停止除去が両方のチャートで対応する証明である。座標軸稿は GPS §11.1 式 (11.5) の制限を用い、別の構成との比較は前提にしない。原点に台を持つ二核の交わりと、三つの商の標識を両立させる問題を区別する。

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

## 4. 座標軸稿の文献との境界

- [Chan–Pomerleano–Ueda, Theorems 1.2, 1.6](https://arxiv.org/abs/1602.07075) と [Abouzaid–Sylvan, Theorem 1.2](https://arxiv.org/abs/2107.05068) が外側の比較の出発点。後者の Theorem 1.4 の点対象も台の試験に使える。点層の実現から直線の余芯の幾何的同定は出ない。
- [Gammage–Le, Constructions 2.6, 2.12, 4.7, Theorem 4.12](https://arxiv.org/abs/2103.12232) は二射線の端点。[2026年8月5日改訂版](https://sigma-journal.com/2022/055/)で削除された旧第5節は使わない。[Gammage](https://doi.org/10.1112/blms.13126) Theorem 1.6、§3、Example 3.17 と [訂正文](https://doi.org/10.1112/blms.70463) を併読する。Lemma 3.3 前の Kähler 性の修正後の函数が本稿の $\Phi_L$。トーラスと円板の構想に先行記述がある。本稿では未変形の方程式、数値レベル、三つの余芯の同時比較に重点を置く。
- [Hlavinka, Theorem 1.5](https://arxiv.org/abs/2611.12751) は really full rank の cluster model と freezing・deletion・contraction 等の関手性。[Hu–Shende](https://arxiv.org/abs/2611.11660) の主対象は full rank sink recurrent の場合。今回の二射線の表示は二方向の像が一致する。この表示での非適用は、先行研究が同じ関手を他の構成で扱っていないことの証明にはならない。
- [Sylvan, Example 1.4](https://arxiv.org/abs/1908.02317) は平面の原点の除去を扱う先例。[Ganatra–Pardon–Shende, Proposition 11.2](https://arxiv.org/abs/1809.03427) は Weinstein の内側と差に対する制限の商表示。一般の Liouville 包含への拡張は用いない。
- [Hacking–Keating, Theorem 1.1](https://arxiv.org/abs/2005.05010) は最大境界を持つ曲面の distinguished complex structure を扱う。一般点の曲面の HMS を各点で選んでも、三次元の家族のモノドロミーや特異ファイバーの関手は定まらない。
- [Kartal](https://arxiv.org/abs/2109.12256) の局所系作用と Lemma 5.7、[GPS §5.3](https://arxiv.org/abs/1809.08807) の偏極由来の次数・向き、[Fang–Sun–Zhou](https://arxiv.org/abs/2605.16040) の骨格上の同値と sector 構成の留保を参照。
- [Hu–Shende, Ice and mirrors](https://arxiv.org/abs/2611.21484) Example 3.10 は平面の原点を除く Čech 非有限性、Theorem 3.11 は圏の局所化、Theorem 4.1 は Viterbo 関手を環の局所化として認識する十分条件。今回 $S=\{1\}$ と二つの主開で (H1),(H2) は成立し (H3) だけが破れる。Lemma 4.4 と [Ganatra–Pomerleano](https://arxiv.org/abs/1811.03609) Theorem 1.1、式 (3.30)、[Pomerleano](https://arxiv.org/abs/2103.01200) Corollary 4.22 がアフィン実現の障害に必要な外部入力。
- [Pascaleff](https://arxiv.org/abs/2611.14310) Theorems 1.1–1.2 と [Gao–Varolgunes](https://arxiv.org/abs/2612.19327) §5 は開制限を使う降下の比較先。一般の被覆に対する降下の成立は本稿で使わない。

2026-12-22 照合。先行研究の扱う幾何、主張する関手性、今回の証明での用途は座標軸稿 §1 と各使用箇所に記す。文献の全証明の追検証、優先権の確定、形式証明はしていない。
