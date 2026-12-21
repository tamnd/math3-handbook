---
title: Tôpô compact-mở
source: content/G1-topology/12-function-spaces/03-fsp-compact-open.md
source_hash: "0173b550"
translator: agent
reviewed_by: ""
---

Tôpô hội tụ compact dùng mêtric của $Y$. Trên tập $C(X, Y)$ các ánh xạ liên tục có một tôpô với cùng các tập mở, và tôpô đó chỉ dùng tôpô của $X$ và của $Y$.

::: definition def:fsp-compact-open (Tôpô compact-mở)
Cho $X$ và $Y$ là các không gian tôpô. Với $K \subseteq X$ compact và $U \subseteq Y$ mở, đặt
$$ V(K, U) = \{ f \in C(X, Y) : f(K) \subseteq U \} . $$
**Tôpô compact-mở** trên $C(X, Y)$ là tôpô có các tập này làm một tiền cơ sở.
:::

::: lean def:fsp-compact-open
:::

Từ đây về sau, $C(X, Y)$ mang tôpô compact-mở, trừ khi ta nói khác. Một tập một điểm là compact, nên các tập $V(\{ x \}, U)$ là mở, và tôpô compact-mở mịn hơn tôpô hội tụ điểm trên $C(X, Y)$. @fig:fsp-opening vẽ một tập $V(K, U)$.

::: theorem thm:fsp-compact-open-metric (Tôpô compact-mở khi không gian đích là không gian mêtric)
Cho $X$ là một không gian tôpô và $(Y, d)$ là một không gian mêtric. Trên $C(X, Y)$, tôpô compact-mở là tôpô hội tụ compact.
:::

::: proof
Trước hết, mỗi $V(K, U)$ là mở theo tôpô hội tụ compact. Cho $f \in V(K, U)$. Tập $f(K)$ compact và nằm trong $U$, nên khoảng cách $\varepsilon$ từ nó đến tập đóng $Y \setminus U$ là dương, hoặc $U = Y$. Khi đó $B_K(f, \varepsilon) \subseteq V(K, U)$.

Tiếp theo, mỗi $B_K(f, \varepsilon)$ với $f$ liên tục chứa một lân cận compact-mở của $f$. Với $x \in K$, do tính liên tục, có một tập mở $W_x \ni x$ với $f(W_x) \subseteq B(f(x), \varepsilon/4)$. Khi đó $f(\overline{W_x}) \subseteq \overline{B}(f(x), \varepsilon/4) \subseteq U_x$, trong đó $U_x = B(f(x), \varepsilon/3)$. Tập $K_x = \overline{W_x} \cap K$ là compact. Hữu hạn tập $W_{x_1}, \dots, W_{x_m}$ phủ $K$, và $f$ thuộc
$$ W = V(K_{x_1}, U_{x_1}) \cap \dots \cap V(K_{x_m}, U_{x_m}) . $$
Cho $g \in W$ và $y \in K$. Khi đó $y \in K_{x_i}$ với một $i$ nào đó, và cả $f(y)$ lẫn $g(y)$ đều nằm trong hình cầu $U_{x_i}$ bán kính $\varepsilon/3$. Vậy $d(f(y), g(y)) < 2 \varepsilon/3$, và $\sup_K d(f, g) \le 2 \varepsilon/3 < \varepsilon$. Vậy $W \subseteq B_K(f, \varepsilon)$.

Vậy mỗi tập mở của tôpô này là mở trong tôpô kia. Bước thứ nhất chỉ ra điều đó cho tiền cơ sở của tôpô compact-mở, và bước thứ hai cho một tập cơ sở quanh mỗi điểm của nó.
:::

Vậy tôpô compact-mở không phụ thuộc vào mêtric của $Y$, và hai mêtric có cùng tôpô cho cùng một tôpô hội tụ compact. Khi $X$ compact, nó là tôpô của mêtric đều, theo @prop:fsp-comparison. Khi $X$ rời rạc, nó là tôpô hội tụ điểm, vì các tập compact là hữu hạn (@exr:fsp-discrete).

::: proposition prop:fsp-hausdorff (Không gian đích Hausdorff)
Nếu $Y$ là một không gian Hausdorff thì $C(X, Y)$ là một không gian Hausdorff.
:::

::: proof
Cho $f \ne g$, chẳng hạn $f(x) \ne g(x)$. Lấy các tập mở rời nhau $U \ni f(x)$ và $U' \ni g(x)$. Khi đó $V(\{ x \}, U)$ và $V(\{ x \}, U')$ là các tập mở rời nhau chứa $f$ và $g$.
:::

::: lean prop:fsp-hausdorff
:::

Theo cùng chứng minh đó, tôpô hội tụ điểm trên $C(X, Y)$ cũng là Hausdorff. Tôpô compact-mở giữ lại nhiều hơn cấu trúc của $Y$: nếu $Y$ chính quy thì $C(X, Y)$ cũng chính quy (@exr:fsp-regular).

::: check chk:fsp-compact-open
1. Trong $C([0, 1], \mathbb{R})$, hãy mô tả tập $V([0, 1], (0, \infty))$. Nó có mở theo mêtric đều không? Vì sao?
2. Chứng minh rằng $V(K, U) \cap V(K', U) = V(K \cup K', U)$.
3. Trong $C(\mathbb{R}, \mathbb{R})$, tập các ánh xạ có $f(0) = 0$ có đóng không?
:::
