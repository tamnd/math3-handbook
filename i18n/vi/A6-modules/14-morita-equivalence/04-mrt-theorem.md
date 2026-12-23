---
title: Định lý Morita
source: content/A6-modules/14-morita-equivalence/04-mrt-theorem.md
source_hash: "ac15d075"
translator: agent
reviewed_by: ""
---

Một môđun sinh xạ ảnh $P$ cho một tương đương, và mỗi tương đương đều đến từ một môđun sinh xạ ảnh.

## Các hàm tử của một môđun

Cho $P$ là một $R$-môđun trái, $E = \operatorname{End}_R(P)$ và $S = E^{\mathrm{op}}$. Khi đó $P$ là một $(R, S)$-[[bimodule]] (@def:lmod-bimodule) với $p \cdot s = s(p)$: trong $S$, tích $st$ là ánh xạ $t \circ s$, nên $p \cdot (st) = t(s(p)) = (p \cdot s) \cdot t$. Với một $R$-môđun trái $M$, nhóm $\operatorname{Hom}_R(P, M)$ là một $S$-môđun trái với $(sf)(p) = f(s(p))$. Điều này cho hai hàm tử cộng tính
$$ H = \operatorname{Hom}_R(P, -) \colon R\text{-Mod} \to S\text{-Mod}, \qquad T = P \otimes_S - \colon S\text{-Mod} \to R\text{-Mod} , $$
và hai ánh xạ tự nhiên
$$ \mu_M \colon P \otimes_S \operatorname{Hom}_R(P, M) \to M, \ p \otimes f \mapsto f(p), \qquad \nu_N \colon N \to \operatorname{Hom}_R(P, P \otimes_S N), \ \nu_N(n)(p) = p \otimes n . $$ {#eq:mrt-unit-counit}
Ánh xạ $\mu_M$ xác định tốt, vì $(p \cdot s, f)$ và $(p, sf)$ đều đi tới $f(s(p))$. Ánh xạ $\nu_N$ là $S$-tuyến tính, vì $\nu_N(sn)$ và $s\nu_N(n)$ đều gửi $p$ tới $p \cdot s \otimes n$.

## Định lý

::: theorem thm:mrt-morita (Định lý Morita) {lean="none: định lý Morita cho một môđun sinh xạ ảnh không có trong Mathlib"}
Cho $P$ là một [[progenerator]] của $R\text{-Mod}$ và $S = \operatorname{End}_R(P)^{\mathrm{op}}$. Khi đó các ánh xạ $\mu$ và $\nu$ của @eq:mrt-unit-counit là các đẳng cấu tự nhiên $TH \to 1$ và $1 \to HT$. Vậy $H = \operatorname{Hom}_R(P, -)$ và $T = P \otimes_S -$ là các tương đương, với $\eta = \mu^{-1}$ và $\varepsilon = \nu^{-1}$ trong @def:mrt-equivalence. Vậy $R$ và $S$ tương đương Morita với nhau. Nếu $R$ là một đại số trên một vành giao hoán $k$, thì chúng tương đương Morita với nhau trên $k$.
:::

::: proof
**Bước 1: tính khớp.** Vì $P$ xạ ảnh, $H$ khớp: nó bảo toàn các dãy khớp. Vì $P$ hữu hạn sinh, $H$ giao hoán với tổng trực tiếp. Ánh xạ tự nhiên $\bigoplus_i \operatorname{Hom}_R(P, M_i) \to \operatorname{Hom}_R(P, \bigoplus_i M_i)$ là đơn ánh, và nó là toàn ánh vì ảnh của mỗi $f \colon P \to \bigoplus_i M_i$ được sinh bởi ảnh của các phần tử sinh của $P$, nên nó nằm trong một tổng con hữu hạn. Hàm tử $T$ khớp phải theo @thm:tnsm-right-exact và giao hoán với tổng trực tiếp theo @prop:tnsm-direct-sums. Vậy $TH$ và $HT$ khớp phải và giao hoán với tổng trực tiếp.

**Bước 2: các trường hợp tự do.** $S$-môđun trái $\operatorname{Hom}_R(P, P)$ chính là $S$, vì $(sf)(p) = f(s(p))$ nói rằng $sf = f \circ s$, tức là tích trong $S$. Vậy $\mu_P$ là ánh xạ $P \otimes_S S \to P$, $p \otimes s \mapsto p \cdot s$, một đẳng cấu theo @prop:tnsm-unit. Qua cùng đẳng cấu $P \otimes_S S \cong P$ đó, ánh xạ $\nu_S$ gửi $s$ tới ánh xạ $p \mapsto p \cdot s$, chính là $s$. Vậy $\nu_S$ là ánh xạ đồng nhất. Theo Bước 1 và tính tự nhiên, $\mu$ là một đẳng cấu trên mỗi tổng trực tiếp $P^{(I)}$, và $\nu$ là một đẳng cấu trên mỗi môđun tự do $S^{(I)}$.

**Bước 3: mọi môđun.** Cho $M$ là một $R$-môđun trái. Vì $P$ là một môđun sinh, có một ánh xạ toàn ánh $P^{(I)} \to M$ theo @lem:mrt-generator, và một ánh xạ toàn ánh từ $P^{(J)}$ lên hạt nhân của nó. Điều này cho một dãy khớp $P^{(J)} \to P^{(I)} \to M \to 0$. Áp dụng $TH$ và dùng $\mu$ để ánh xạ hàng mới xuống hàng cũ:
$$ \begin{array}{ccccccc} TH(P^{(J)}) & \to & TH(P^{(I)}) & \to & TH(M) & \to & 0 \\ \downarrow \mu & & \downarrow \mu & & \downarrow \mu_M & & \\ P^{(J)} & \to & P^{(I)} & \to & M & \to & 0 \end{array} $$
Các hình vuông giao hoán vì $\mu$ tự nhiên, và các hàng khớp theo Bước 1. Thêm hai môđun không vào bên phải mỗi hàng. Hai ánh xạ dọc đầu tiên là đẳng cấu theo Bước 2, nên $\mu_M$ là một đẳng cấu theo [[five-lemma]] (@thm:exsq-five). Với một $S$-môđun $N$, một trình bày $S^{(J)} \to S^{(I)} \to N \to 0$ và hàm tử khớp phải $HT$ cho thấy $\nu_N$ là một đẳng cấu theo cùng cách đó.

Nếu $R$ là một $k$-đại số, thì $E$ và $S$ là các $k$-đại số, và $H$ và $T$ là $k$-tuyến tính trên các ánh xạ.
:::

Với $P = Re$ cho một lũy đẳng đầy đủ $e$, @prop:mrt-full-idempotent cho $S = eRe$ và $H(M) \cong eM$.

::: corollary cor:mrt-corner (Vành góc) {lean="none: chứng minh dựa vào định lý Morita, mà Lean chưa có"}
Cho $e$ là một lũy đẳng đầy đủ của $R$. Khi đó $R$ và $eRe$ tương đương Morita với nhau, với $M \mapsto eM$ và $N \mapsto Re \otimes_{eRe} N$.
:::

Với $R = M_n(R')$ và $e = E_{11}$, điều này cho lại @thm:mrt-matrix. @fig:mrt-theorem vẽ hai hàm tử.

::: figure fig:mrt-theorem {fig=a6-mrt-theorem width=0.9}
Định lý Morita cho một môđun sinh xạ ảnh $P$ với $S = \operatorname{End}_R(P)^{\mathrm{op}}$. Hàm tử $\operatorname{Hom}_R(P, -)$ gửi $P$ tới $S$, và $P \otimes_S -$ gửi $S$ trở lại $P$.
:::

::: example ex:mrt-product (Một môđun sinh xạ ảnh của $k \times k$)
Cho $R = k \times k$ với $e_1 = (1, 0)$ và $e_2 = (0, 1)$, và cho $P = Re_1 \oplus Re_1 \oplus Re_2$. Nó hữu hạn sinh và xạ ảnh, và nó là một môđun sinh vì nó chứa $Re_1 \oplus Re_2 = R$ như một hạng tử. Ánh xạ duy nhất từ $Re_1$ vào $Re_2$ là $0$, vì $e_1x = x$ trên $Re_1$ và $e_1Re_2 = 0$, và chiều ngược lại cũng vậy. Vậy $\operatorname{End}_R(P) \cong \operatorname{End}_R(Re_1^2) \times \operatorname{End}_R(Re_2) \cong M_2(k) \times k$, và phép chuyển vị làm vành đối của nó lại đẳng cấu với $M_2(k) \times k$. Do đó $k \times k \sim M_2(k) \times k$.
:::

Điều ngược lại cũng đúng. Cho $F \colon R\text{-Mod} \to S\text{-Mod}$ là một tương đương cùng với $G$, và đặt $P = G(S)$. Khi đó $P$ là một môđun sinh xạ ảnh, $\operatorname{End}_R(P) \cong \operatorname{End}_S(S) \cong S^{\mathrm{op}}$, và $F \cong \operatorname{Hom}_R(P, -)$, vì $\operatorname{Hom}_R(P, M) \cong \operatorname{Hom}_S(S, FM) \cong FM$. @exr:mrt-converse yêu cầu bạn làm các chi tiết.

::: check chk:mrt-theorem
1. Môđun sinh xạ ảnh $R^2$ cho vành nào?
2. Bước nào của chứng minh cần $P$ hữu hạn sinh?
3. $e = (1, 0)$ có là một lũy đẳng đầy đủ của $k \times k$ không?
:::
