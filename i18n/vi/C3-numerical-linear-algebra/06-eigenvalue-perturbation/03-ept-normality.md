---
title: Ma trận chuẩn tắc và không chuẩn tắc
source: content/C3-numerical-linear-algebra/06-eigenvalue-perturbation/03-ept-normality.md
source_hash: "d26e7ddd"
translator: agent
reviewed_by: ""
---

Một ma trận là [[normal-operator|chuẩn tắc]] khi $A^{*} A = A A^{*}$, hay một cách tương đương, khi nó có một cơ sở trực chuẩn gồm các vectơ riêng. Mục này đo xem một ma trận cách tính chuẩn tắc bao xa.

## Định lý Bauer-Fike

A2 đã chứng minh định lý Bauer-Fike (@prop:man-bauer-fike). Nếu $A = V \Lambda V^{-1}$, mọi trị riêng $\mu$ của $A + E$ thỏa mãn
$$ \min_i \lvert \mu - \lambda_i \rvert \le \kappa(V) \lVert E \rVert . $$ {#eq:ept-bauer-fike}
Với một ma trận chuẩn tắc, $V$ có thể chọn là unita, và mọi trị riêng của $A + E$ nằm trong khoảng cách $\lVert E \rVert$ tới một trị riêng của $A$. Không cận nào có thể tốt hơn, vì $E = \varepsilon I$ dời mọi trị riêng đi $\varepsilon$.

Trong @fig:ept-bauer-fike, với các cột đơn vị trong $V$, các trị riêng của $A + E$ nằm trong khoảng cách $0.165$ tới 1, 2 và 3, nằm sâu bên trong các đĩa.

::: figure fig:ept-bauer-fike {fig=c3-ept-bauer-fike width=0.9}
Ma trận $A$ có các hàng $(1, 1, 0)$, $(0, 2, 1)$ và $(0, 0, 3)$, với $\kappa(V) = 3.78$, và các trị riêng của nó (màu đen). Các chấm xám là các trị riêng của $A + E$ với 200 ma trận phức ngẫu nhiên $E$ có $\lVert E \rVert = 0.1$, nằm bên trong các đĩa Bauer-Fike bán kính $0.378$ (nét đứt). Các đường tròn màu nhấn là các đĩa Gershgorin của $V^{-1} (A + E_0) V$ với một $E_0$, có bán kính $0.066$, $0.164$ và $0.205$, mỗi đĩa chứa một trị riêng của $A + E_0$.
:::

Định lý Gershgorin (@thm:man-gershgorin) áp dụng cho $V^{-1} (A + E) V = \Lambda + V^{-1} E V$ cho các đĩa có tâm gần các $\lambda_i$. Khi chúng rời nhau, mỗi đĩa chứa đúng một trị riêng, nên các trị riêng có thể được ghép cặp một đối một (@exr:ept-gershgorin).

## Độ lệch khỏi tính chuẩn tắc

Theo định lý Schur (@thm:spec-schur), mọi $A$ có một phân tích $A = Q (D + N) Q^{*}$ với $Q$ unita, $D$ đường chéo và $N$ tam giác trên ngặt. $A$ chuẩn tắc khi và chỉ khi $N = 0$.

::: definition def:ept-departure (Độ lệch khỏi tính chuẩn tắc)
**Độ lệch khỏi tính chuẩn tắc** của $A$ là $\operatorname{dep}(A) = \lVert N \rVert_F$, trong đó $A = Q (D + N) Q^{*}$ là một dạng Schur.
:::

::: lean def:ept-departure
:::

Chuẩn Frobenius bất biến unita, và $D$ và $N$ có các phần tử khác không ở những vị trí khác nhau, nên $\lVert A \rVert_F^{2} = \lVert D \rVert_F^{2} + \lVert N \rVert_F^{2}$. Do đó
$$ \operatorname{dep}(A)^{2} = \lVert A \rVert_F^{2} - \sum_{i = 1}^{n} \lvert \lambda_i \rvert^{2} , $$ {#eq:ept-dep}
đại lượng này không phụ thuộc vào dạng Schur. Với các hàng $(1, c)$ và $(0, 2)$, nó cho $\lvert c \rvert$, và với $J_n$ nó cho $\sqrt{n - 1}$.

::: theorem thm:ept-henrici (Henrici) {lean="none: cận so sánh các giá trị riêng của A + E với các giá trị riêng của A qua một dạng Schur và nghịch đảo của một ma trận tam giác có phần lũy linh, và Mathlib không có cận nhiễu loạn như vậy"}
Cho $A = Q (D + N) Q^{*}$ là một dạng Schur, cho $\nu \ge \lVert N \rVert$, chẳng hạn $\nu = \operatorname{dep}(A)$, và đặt
$$ \theta = \lVert E \rVert \sum_{k = 0}^{n - 1} \nu^{k} . $$
Mọi trị riêng $\mu$ của $A + E$ thỏa mãn $\min_i \lvert \mu - \lambda_i \rvert \le \max(\theta, \theta^{1/n})$. Nếu $A$ chuẩn tắc thì $\min_i \lvert \mu - \lambda_i \rvert \le \lVert E \rVert$.
:::

::: proof
Cho $\delta = \min_i \lvert \mu - \lambda_i \rvert > 0$. Vì $\mu I - A - E = (\mu I - A) \bigl( I - (\mu I - A)^{-1} E \bigr)$ suy biến, $1 \le \lVert (\mu I - A)^{-1} \rVert \lVert E \rVert$.

Viết $D_\mu = \mu I - D$, với $\lVert D_\mu^{-1} \rVert = 1 / \delta$. Khi đó $\mu I - A = Q D_\mu (I - D_\mu^{-1} N) Q^{*}$, và $D_\mu^{-1} N$ lũy linh, nên chuỗi Neumann dừng lại:
$$ (\mu I - A)^{-1} = Q \Bigl( \sum_{k = 0}^{n - 1} (D_\mu^{-1} N)^{k} \Bigr) D_\mu^{-1} Q^{*} . $$ {#eq:ept-henrici-series}
Lấy chuẩn cho $\lVert (\mu I - A)^{-1} \rVert \le \sum_{k = 0}^{n - 1} \nu^{k} / \delta^{k + 1}$, và do đó
$$ 1 \le \lVert E \rVert \sum_{k = 0}^{n - 1} \frac{\nu^{k}}{\delta^{k + 1}} . $$
Nếu $\delta \ge 1$ thì mỗi $\delta^{k + 1} \ge \delta$, nên $1 \le \theta / \delta$ và $\delta \le \theta$. Nếu $\delta < 1$ thì mỗi $\delta^{k + 1} \ge \delta^{n}$, nên $\delta^{n} \le \theta$. Nếu $A$ chuẩn tắc thì $N = 0$ và tổng trong @eq:ept-henrici-series chỉ có một số hạng $D_\mu^{-1}$. Khi đó $1 \le \lVert E \rVert / \delta$.
:::

Vậy với một ma trận chuẩn tắc, các trị riêng dịch chuyển nhiều nhất $\lVert E \rVert$, nhưng với một độ lệch khỏi tính chuẩn tắc lớn, chúng dịch chuyển như $\lVert E \rVert^{1/n}$. Với $J_{16}$, cách chọn $\nu = \operatorname{dep}(J_{16}) = \sqrt{15}$ cho $\theta = 8.9 \cdot 10^{-8}$ với nhiễu của @fig:ept-opening, và cận $\theta^{1/16} = 0.36$. Cách chọn $\nu = \lVert N \rVert = 1$ cho $\theta = 1.6 \cdot 10^{-15}$ và cận $0.119$ của @sec:ept-opening, gần với giá trị đúng $0.1$.

Ma trận có các hàng $(0, \eta)$ và $(0, 0)$ là khiếm khuyết, nên định lý Bauer-Fike không nói gì. Độ lệch khỏi tính chuẩn tắc của nó là $\eta$, và chứng minh cho $\delta \le \lVert E \rVert + (\eta \lVert E \rVert)^{1/2}$ (@exr:ept-henrici-2x2). Vậy khi $\eta$ nhiều nhất cùng cỡ với $\lVert E \rVert$, một ma trận gần chuẩn tắc ổn định gần như một ma trận chuẩn tắc.

::: check chk:ept-normality
1. Tính $\operatorname{dep}(A)$ với ma trận có các hàng $(1, 1, 0)$, $(0, 2, 1)$ và $(0, 0, 3)$ của @fig:ept-bauer-fike.
2. Vì sao $\operatorname{dep}(A) = 0$ kéo theo $A$ chuẩn tắc?
3. Với $n = 2$, $\nu = 1$ và $\lVert E \rVert = 10^{-8}$, @thm:ept-henrici cho kết quả gì?
:::
