---
title: Môđun sinh xạ ảnh
source: content/A6-modules/14-morita-equivalence/03-mrt-progenerators.md
source_hash: "73c91208"
translator: agent
reviewed_by: ""
---

Trong @thm:mrt-matrix, môđun $S E_{11}$ của $S = M_n(R)$ đã làm nên mọi việc: $E_{11}N$ là $\operatorname{Hom}_S(SE_{11}, N)$.

## Môđun sinh

::: definition def:mrt-generator (Môđun sinh)
Một $R$-môđun trái $P$ là một **môđun sinh của phạm trù môđun**, ở đây là của $R\text{-Mod}$, khi $R$ đẳng cấu với một hạng tử trực tiếp của $P^n$ với một $n \geq 1$ nào đó. Khi đó ta gọi $P$ là một môđun sinh.
:::

::: lean def:mrt-generator
:::

::: lemma lem:mrt-generator (Môđun sinh và thương) {lean="none: ba dạng của một môđun sinh cần các tổng trực tiếp của các bản sao của một môđun và một phép nâng phần tử đơn vị, một lập luận dài mà Lean chưa có"}
Với một $R$-môđun trái $P$, các điều sau tương đương.

1. $P$ là một môđun sinh.
2. Mỗi $R$-môđun trái là một thương của một tổng trực tiếp các bản sao của $P$.
3. $R$ là một thương của $P^n$ với một $n \geq 1$ nào đó.
:::

::: proof
1 kéo theo 3, nhờ phép chiếu lên hạng tử. 3 kéo theo 2: mỗi môđun $M$ là một thương của một môđun tự do $R^{(I)}$, và do đó là thương của $(P^n)^{(I)}$. Nếu 2 đúng, có một ánh xạ toàn ánh $g \colon P^{(I)} \to R$. Phần tử $1$ là ảnh của một phần tử chỉ có hữu hạn thành phần khác không, nên thu hẹp của $g$ lên một $P^n$ nào đó là toàn ánh, và 3 đúng. Nếu 3 đúng, ánh xạ toàn ánh $P^n \to R$ chẻ ra, vì $R$ xạ ảnh, và $R$ là một hạng tử của $P^n$.
:::

Mỗi môđun tự do khác không $R^m$ là một môđun sinh. Trên $\mathbb{Z}$, một môđun xạ ảnh hữu hạn sinh là tự do theo @thm:proj-pid-free, nên các môđun sinh xạ ảnh hữu hạn sinh là các $\mathbb{Z}^m$ với $m \geq 1$. Các môđun $\mathbb{Q}$ và $\mathbb{Z}/2$ không là môđun sinh, vì mỗi ánh xạ từ $\mathbb{Q}^n$ hay $(\mathbb{Z}/2)^n$ vào $\mathbb{Z}$ đều là $0$.

::: definition def:mrt-progenerator (Môđun sinh xạ ảnh)
Một **môđun sinh xạ ảnh** là một môđun sinh xạ ảnh hữu hạn sinh.
:::

::: lean def:mrt-progenerator
:::

## Môđun sinh bởi một lũy đẳng

Cho $e$ là một lũy đẳng của $R$. Iđêan trái $Re$ là một hạng tử của $R$, vì $R = Re \oplus R(1 - e)$, nên nó hữu hạn sinh và xạ ảnh. Iđêan hai phía $ReR$ là tập các tổng $\sum_i a_i e b_i$. Ta gọi $e$ là đầy đủ khi $ReR = R$.

::: proposition prop:mrt-full-idempotent (Môđun $Re$) {lean="none: thư viện này mới chỉ phát biểu phần 1, về các ánh xạ đi ra từ môđun"}
Cho $e$ là một lũy đẳng của một vành $R$ và $M$ là một $R$-môđun trái.

1. Ánh xạ $f \mapsto f(e)$ là một đẳng cấu nhóm $\operatorname{Hom}_R(Re, M) \to eM$.
2. $\operatorname{End}_R(Re) \cong (eRe)^{\mathrm{op}}$; phần tử $ebe$ tác động bởi $x \mapsto xebe$.
3. $Re$ là một môđun sinh khi và chỉ khi $e$ đầy đủ.
:::

::: proof
1. $f(e) = f(ee) = ef(e)$ nằm trong $eM$. Ánh xạ này đơn ánh, vì $f(ae) = af(e)$ với mọi $a$. Với $m \in eM$, ánh xạ $ae \mapsto aem = am$ xác định tốt, vì $ae = 0$ cho $aem = 0$, và nó gửi $e$ tới $em = m$.

2. Lấy $M = Re$ trong 1: một tự đồng cấu $f$ là $x \mapsto xf(e)$ với $f(e) \in eRe$. Ánh xạ $f \mapsto f(e)$ gửi $f \circ g$ tới $g(e)f(e)$, vì $(f \circ g)(e) = f(g(e)) = g(e)f(e)$. Vậy nó là một đẳng cấu lên $(eRe)^{\mathrm{op}}$.

3. Theo 1, các ánh xạ $Re \to R$ là $x \mapsto xc$ với $c \in eR$, nên ảnh của mỗi ánh xạ $(Re)^n \to R$ nằm trong $ReR$. Nếu $Re$ là một môđun sinh, một ánh xạ như vậy là toàn ánh theo @lem:mrt-generator, nên $ReR = R$. Ngược lại, nếu $1 = \sum_{i=1}^n a_i e b_i$, thì ánh xạ $(x_i) \mapsto \sum_i x_i e b_i$ từ $(Re)^n$ vào $R$ gửi $(a_1e, \dots, a_ne)$ tới $1$. Vậy nó là toàn ánh, và $Re$ là một môđun sinh.
:::

::: example ex:mrt-matrix-progenerator (Một lũy đẳng đầy đủ của một vành ma trận)
Trong $S = M_n(R)$, đặt $e = E_{11}$. Mỗi ma trận đơn vị cơ sở là $E_{ij} = E_{i1}E_{11}E_{1j}$, và các $rE_{ij}$ sinh ra $S$, nên $E_{11}$ đầy đủ. Vành $E_{11}SE_{11}$ là tập các ma trận $rE_{11}$, đẳng cấu với $R$. Vậy $SE_{11}$, gồm các ma trận có phần tử bằng $0$ ngoài cột thứ nhất, là một môđun sinh xạ ảnh với vành tự đồng cấu $R^{\mathrm{op}}$, và $\operatorname{Hom}_S(SE_{11}, N) \cong E_{11}N$.
:::

::: example ex:mrt-triangular-not-full (Các lũy đẳng của một vành tam giác không đầy đủ)
Cho $\Lambda = T_2(k)$ là vành các ma trận tam giác trên cỡ $2 \times 2$ trên một trường $k$, với cơ sở $E_{11}$, $E_{12}$, $E_{22}$. Các tích khác không $aE_{11}b$ của các phần tử cơ sở là $E_{11}$ và $E_{11}E_{11}E_{12} = E_{12}$, nên $\Lambda E_{11}\Lambda = kE_{11} + kE_{12}$. Các tích khác không $aE_{22}b$ là $E_{22}$ và $E_{12}E_{22}E_{22} = E_{12}$, nên $\Lambda E_{22}\Lambda = kE_{12} + kE_{22}$. Không iđêan nào chứa $1$. Vậy các môđun xạ ảnh $\Lambda E_{11} = kE_{11}$ và $\Lambda E_{22} = kE_{12} + kE_{22}$ không là môđun sinh.
:::

Với $R = M_2(k)$ và $P = RE_{11}$, @fig:mrt-progenerator cho thấy $R$ là một hạng tử của $P^n$, ở đây với $n = 2$.

::: figure fig:mrt-progenerator {fig=a6-mrt-progenerator width=0.9}
Môđun sinh $P = RE_{11}$ của $R = M_2(k)$, vẽ thành các tập vị trí trong ma trận. Bên trái: $P$ là cột thứ nhất. Ở giữa: $x \mapsto xE_{12}$ ánh xạ $P$ lên cột thứ hai $RE_{22}$, và nó đơn ánh, nên $RE_{22} \cong P$. Bên phải: $R = RE_{11} \oplus RE_{22} \cong P^2$.
:::

::: check chk:mrt-progenerators
1. $\mathbb{Z}/3$ có là một môđun sinh trên $\mathbb{Z}$ không? Nêu lý do.
2. Lũy đẳng $E_{22}$ của $M_2(k)$ có đầy đủ không?
3. $\operatorname{End}_R(R)$ là gì, theo @prop:mrt-full-idempotent với $e = 1$?
:::
