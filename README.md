# アフィン三空間の log Calabi–Yau 開部分の HMS

2026-12-22 / v0.1　研究計画と日本語草稿

[研究方針](00_research_plan.md) → [主原稿](papers/a3-logcy-hms.tex) → [研究ノート・文献比較](01_research_notes.md) · [作業指示](AGENTS.md)

**三変数の積が一となる超曲面の補空間から、座標軸を一本除くと、鏡では何を取り去るのか。** 直線を除いても正則函数環は同じである。この違いを一つの Weinstein ハンドル、余芯の台、切断の三重積から検出する。さらに、三つの座標軸を同じミラー上で同時に区別することを目指す。

| 主稿 | 状態 |
|---|---|
| 予想1.1 | 直線を除く関手と部分領域への制限の標識付き比較。未証明 |
| 命題2.2、系2.3 | 商圏の同定を仮定すると余芯の台を自己同型を除き復元できる。余芯自身の同定には次数零環の追加条件がある |
| 第2節、命題2.4 | 三軸間の Yoneda 積と、制限した構造層での非零 Massey 積を計算 |
| 命題3.1、補題3.2 | 下位領域の上に指数3の臨界点を一つだけ隔離。十分高いレベルで外側の Liouville 変形を構成。下位領域の同定は未解決 |

各端点の HMS は既知。下位領域の完備化が既存の二射線模型と一致すること、余芯の具体的な像、関手の比較はこれからの課題である。[分類側の第30節](https://github.com/uedakazushi/a3-logcy/blob/f3b85034d9973d2821f1c7e505ffece82e556092/papers/sections/torus.tex)を用いる第二の計画では、開トーラスを持たない D 型を二曲線に沿う退化から扱う。最初の例の全域を覆う二つの座標表示をノートに置いた。

## 再現

日本語フォントと LuaTeX-ja を含む TeX Live または MacTeX、BibTeX、latexmk、Python 3、SymPy（確認版1.14.0）を用いる。repo 直下で実行する。

```sh
latexmk -norc -r "$PWD/.latexmkrc" "$PWD/papers/a3-logcy-hms.tex"
python -B checks/coordinates.py
```

VS Code では repo 直下を開き LaTeX Workshop の既定レシピを用いる。PDF と SyncTeX は build/ に出力し、Git では追跡しない。正本は main。外部の計算入力は不要。

v0.1 で6頁を組版し、引用12件、相互参照、SyncTeX を確認した。検算は Koszul 複体の六通りの積と往復、実 Hessian の合同変換、Čech 複体の三重積の定義系、D 型の最初の例の座標恒等式を対象とする。Floer 計算や領域同定、形式証明、VS Code UI の操作、査読、独立の新規性の確認は未実施。
