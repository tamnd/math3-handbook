---
title: "Liên kết: bài toán Sturm-Liouville"
source: content/N7-functional-analysis/10-compact-spectral-theorem/08-cst-link-n4.md
source_hash: "e6ff7b81"
translator: agent
reviewed_by: ""
---

N4, Chương 8 đã nghiên cứu các bài toán Sturm-Liouville chính quy (@def:strm-regular)
$$ L y = -(p y')' + q y = \lambda w y \quad \text{trên } [a, b] , $$
với các điều kiện tách @eq:strm-conditions, và đã chứng minh rằng các hàm riêng là đầy đủ (@thm:strm-expansion). N4 đã hứa một chứng minh qua định lý phổ. Mục này đưa ra chứng minh đó, và chứng minh công thức min-max @eq:strm-minmax. Trong mục này mọi hàm đều là hàm thực. Các chương sau không phụ thuộc vào mục này.

## Toán tử Green {#sec:cst-green-operator link=N4}

Như trong N4, giả sử $\lambda_1 > 0$, điều mà ta đạt được bằng cách dịch $q$ một lượng $c w$. Khi đó $0$ không phải là một trị riêng, và bài toán $L y = w f$ với các điều kiện có hàm Green $G(t, s) = G(s, t)$, liên tục trên $[a, b]^2$. N4 đã viết $K$ cho toán tử Green @eq:strm-green-operator. Ở đây ta viết $T_G f(t) = \int_a^b G(t, s) f(s) w(s) \, ds$, vì $K$ là toán tử của sợi dây.

Cho $L^2_w$ là $L^2[a, b]$ với tích trong $\langle f, g \rangle_w = \int_a^b f g w$. Vì $w > 0$ liên tục, $L^2_w$ là một không gian Hilbert. Ánh xạ $f \mapsto \sqrt{w} f$ là một toán tử unita từ $L^2_w$ lên $L^2[a, b]$, và nó chuyển $T_G$ thành toán tử tích phân với nhân liên tục $\sqrt{w(t)} G(t, s) \sqrt{w(s)}$. Vậy $T_G$ compact trên $L^2_w$ (@prop:cst-hs-compact), và nó tự liên hợp vì $G$ đối xứng (@prop:strm-green-compact). Cũng theo mệnh đề đó, $T_G \varphi = \mu \varphi$ với $\mu \ne 0$ khi và chỉ khi $\varphi$ là một hàm riêng ứng với $\lambda = 1/\mu$. Các hàm riêng trong $L^2_w$ là liên tục, vì $T_G f$ liên tục với mỗi $f$.

Hạt nhân của $T_G$ là $\{0\}$. Cho $T_G f = 0$, và cho $y$ thuộc lớp $C^2$ thỏa các điều kiện @eq:strm-conditions. Khi đó $g = L y / w$ liên tục và $y = T_G g$, nên $\langle y, f \rangle_w = \langle g, T_G f \rangle_w = 0$. Các hàm $y$ này bao gồm các hàm thuộc lớp $C^2$ triệt tiêu gần $a$ và $b$, và các hàm đó trù mật trong $L^2_w$. Vậy $f = 0$.

::: proposition prop:cst-sturm-liouville (Bài toán Sturm-Liouville và định lý phổ) {lean="none: Mathlib has no regular Sturm-Liouville problems and no Green function for them"}
Cho bài toán Sturm-Liouville chính quy có $\lambda_1 > 0$, với các trị riêng $\lambda_1 < \lambda_2 < \cdots$ và các hàm riêng $\varphi_k$ với $\lVert \varphi_k \rVert_w = 1$. Khi đó:

1. các $\varphi_k$ tạo thành một hệ trực chuẩn đầy đủ của $L^2_w$, và $\lambda_k \to \infty$;
2. nếu $y$ thuộc lớp $C^2$ và thỏa @eq:strm-conditions thì $\sum_k \langle \varphi_k, y \rangle_w \varphi_k$ hội tụ tuyệt đối và đều về $y$ trên $[a, b]$.
:::

::: proof
Với phần 1, áp dụng @cor:cst-eigenbasis cho $T_G$ trên $L^2_w$, với $\ker T_G = \{0\}$. Các trị riêng của nó là các $\mu_k = 1/\lambda_k$, mỗi trị riêng là đơn theo N4, và $\mu_k \to 0$. Với phần 2, đặt $g = L y / w$, sao cho $y = T_G g$ và $\langle \varphi_k, y \rangle_w = \mu_k \langle \varphi_k, g \rangle_w$. Với $g_t = G(t, \cdot)$, ta có $\langle \varphi_k, g_t \rangle_w = (T_G \varphi_k)(t) = \mu_k \varphi_k(t)$. Vậy chứng minh phần 1 của @thm:cst-hilbert-schmidt-solution áp dụng được nguyên văn trong $L^2_w$, và cho sự hội tụ tuyệt đối và đều của $\sum_k \mu_k \langle \varphi_k, g \rangle_w \varphi_k$ về $T_G g = y$.
:::

Đây là @thm:strm-expansion, giờ đây đúng với mỗi $f \in L^2_w$ ở phần 1. Bài toán $L y - \lambda w y = w f$ chính là $y - \lambda T_G y = T_G f$, và theo @thm:cst-spectral trong $L^2_w$, nó có một nghiệm nếu $\lambda$ không phải là một trị riêng. Nếu $\lambda = \lambda_k$ thì nó có nghiệm khi và chỉ khi $\langle \varphi_k, T_G f \rangle_w = \mu_k \langle \varphi_k, f \rangle_w$ bằng $0$, tức là khi $f$ trực giao với $\varphi_k$ trong $L^2_w$. Đây là @prop:bvp-solvability, trường hợp của @thm:bvp-alternative, được đọc như @prop:fred-solvability.

## Một ví dụ

Với $-y'' + y = \lambda y$ trên $[0, 1]$ với $y(0) = y(1) = 0$, hàm Green là
$$ G(t, s) = \frac{\sinh(\min(t, s)) \, \sinh(1 - \max(t, s))}{\sinh 1} $$
theo @exr:bvp-green-helmholtz. Các hàm riêng vẫn là $\sqrt2 \sin(n \pi t)$, với $\lambda_n = 1 + n^2 \pi^2$, nên $T_G$ có các trị riêng $1/(1 + n^2 \pi^2)$. @fig:cst-green vẽ $G(\cdot, s)$ với ba giá trị của $s$.

::: figure fig:cst-green {fig=n7-cst-green width=0.6}
Hàm Green $G(t, s)$ của $-y'' + y$ trên $[0, 1]$ với $y(0) = y(1) = 0$, như một hàm của $t$ với $s = 0.25, 0.5, 0.75$ (nét liền), và nhân $\min(t, s) - t s$ của $K$ với $s = 0.5$ (nét đứt). Mỗi đường cong có một điểm gãy tại $t = s$.
:::

## Công thức min-max

Bây giờ cho các điều kiện là $y(a) = y(b) = 0$, và cho $\mathcal{D}$ là không gian các hàm liên tục, thuộc lớp $C^1$ từng khúc trên $[a, b]$ và triệt tiêu tại $a$ và $b$. Thương Rayleigh của N4 (@thm:strm-rayleigh) là $R[y] = D(y, y) / \langle y, y \rangle_w$, trong đó
$$ D(y, z) = \int_a^b (p y' z' + q y z) . $$
Với $y \in \mathcal{D}$, một phép tích phân từng phần cho $D(\varphi_k, y) = \lambda_k \langle \varphi_k, y \rangle_w$. Vậy các hàm $\varphi_k / \sqrt{\lambda_k}$ trực chuẩn đối với $D$, và bất đẳng thức Bessel cho $D$ cho
$$ \sum_k \lambda_k \, \langle \varphi_k, y \rangle_w^2 \le D(y, y) , \qquad y \in \mathcal{D} . $$ {#eq:cst-energy-bessel}
Ở đây $D$ là một tích trong trên $\mathcal{D}$, vì $D(y, y) \ge \lambda_1 \lVert y \rVert_w^2 > 0$ với $y \ne 0$ theo @thm:strm-rayleigh. Phép dịch $q \to q + c w$ dịch $R$ và mỗi $\lambda_k$ đi $c$, nên @eq:strm-minmax không phụ thuộc vào nó.

::: proposition prop:cst-strm-minmax (Công thức min-max của N4) {lean="none: Mathlib has no regular Sturm-Liouville problems, so their eigenvalues are not in Lean"}
Cho bài toán có các điều kiện $y(a) = y(b) = 0$. Khi đó @eq:strm-minmax đúng: $\lambda_k$ là cực tiểu, trên các không gian con $E \subseteq \mathcal{D}$ có số chiều $k$, của cực đại của $R[y]$ trên $E \setminus \{0\}$.
:::

::: proof
Cho $E \subseteq \mathcal{D}$ có số chiều $k$. $k - 1$ điều kiện tuyến tính $\langle \varphi_j, y \rangle_w = 0$, $j < k$, vẫn để lại một $y \in E$ với $y \ne 0$. Với vectơ đó, @eq:cst-energy-bessel và đẳng thức Parseval trong $L^2_w$ cho $D(y, y) \ge \lambda_k \sum_{j \ge k} \langle \varphi_j, y \rangle_w^2 = \lambda_k \lVert y \rVert_w^2$. Vậy cực đại trên $E$ ít nhất bằng $\lambda_k$. Trên bao tuyến tính của $\varphi_1, \dots, \varphi_k$, ta có $R[y] = \sum_{j \le k} \lambda_j c_j^2 / \sum_{j \le k} c_j^2 \le \lambda_k$ với $c_j = \langle \varphi_j, y \rangle_w$, và dấu bằng xảy ra tại $\varphi_k$.
:::

Vậy các lời hứa của N4, Chương 7 và 8, đã được thực hiện.

::: check chk:cst-link-n4
1. Tìm các trị riêng của $T_G$ cho $-y'' = \lambda y$ trên $[0, 2]$ với $y(0) = y(2) = 0$.
2. Lấy $E$ sinh bởi $y = t (1 - t)$ trong @prop:cst-strm-minmax cho $-y'' + y = \lambda y$ trên $[0, 1]$. Ta được cận nào cho $\lambda_1$, và nó so với $1 + \pi^2$ thế nào?
:::
