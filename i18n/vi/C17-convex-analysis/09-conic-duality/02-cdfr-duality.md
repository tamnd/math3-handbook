---
title: "Định lý đối ngẫu nón"
source: content/C17-convex-analysis/09-conic-duality/02-cdfr-duality.md
source_hash: "7736a160"
translator: agent
reviewed_by: ""
---

Với $K = \mathbb{R}^n_+$, cặp @eq:cprg-pair là một quy hoạch tuyến tính ở dạng chuẩn cùng quy hoạch đối ngẫu của nó. Ở đó, chỉ cần cả hai phía chấp nhận được là đủ để hai giá trị bằng nhau. Với một nón tổng quát ta cần nhiều hơn: một điểm chấp nhận được trong [[relative-interior|phần trong tương đối]] của nón. Một nón có điểm trong thì có $\operatorname{ri} K = \operatorname{int} K$, và khi đó điều kiện này là [[slater-condition|điều kiện Slater]]. Nhưng một nón như $\mathbb{R}^2_+ \times \{ 0 \}$ không có điểm trong mà vẫn có phần trong tương đối.

::: theorem thm:cdfr-conic-duality (Định lý đối ngẫu nón) {lean="none: Mathlib không có phần trong tương đối của một nón lồi và không có các quy hoạch nón"}
Cho $K \subseteq E$ là một nón lồi đóng, và cho $A$, $b$, $c$ và (P), (D) như trong @eq:cprg-pair.

1. Nếu (P) có một điểm chấp nhận được trong $\operatorname{ri} K$, thì $p = d$. Nếu $p$ hữu hạn, thì (D) có nghiệm. Nếu $p = -\infty$, thì (D) không có điểm chấp nhận được.
2. Nếu có $y$ với $c - A^* y \in \operatorname{ri} K^*$, thì $p = d$. Nếu $d$ hữu hạn, thì (P) có nghiệm. Nếu $d = +\infty$, thì (P) không có điểm chấp nhận được.
:::

Nón $K$ không cần nhọn hay có điểm trong, và $A$ không cần là toàn ánh. Đây là **định lý đối ngẫu nón**.

::: proof
Phần 1. Đặt $V = \{ x : A x = b \}$, $f = \langle c, \cdot \rangle + \iota_K$ và $g = \iota_V$. Đây là các hàm lồi chính thường trên $E$, và $p = \inf (f + g)$. Hàm $g$ là hàm đa diện, vì $V$ được cho bởi hữu hạn phương trình tuyến tính. Ngoài ra $\operatorname{dom} f = K$, nên một điểm của $V \cap \operatorname{ri} K$ là một điểm của $\operatorname{ri} \operatorname{dom} f \cap \operatorname{dom} g$. Theo phần 2 của @prop:frdl-relative-interior,
$$ p = \max_u \big( -f^*(u) - g^*(-u) \big) . $$
Ta tính hai hàm liên hợp. Vì $K$ là một nón, $f^*(u) = \sup_{x \in K} \langle u - c, x \rangle$ bằng $0$ nếu $c - u \in K^*$ và bằng $+\infty$ trong trường hợp còn lại. Cố định $x_0 \in V$. Khi đó $V = x_0 + \ker A$, nên $g^*(-u) = -\langle u, x_0 \rangle + \sup_{h \in \ker A} \langle -u, h \rangle$. Đại lượng này bằng $-\langle u, x_0 \rangle$ nếu $u \in (\ker A)^\perp = \operatorname{range} A^*$, và bằng $+\infty$ trong trường hợp còn lại. Với $u = A^* y$ ta có $\langle u, x_0 \rangle = \langle y, A x_0 \rangle = \langle b, y \rangle$. Vậy $-f^*(u) - g^*(-u)$ bằng $\langle b, y \rangle$ khi $u = A^* y$ với $c - A^* y \in K^*$, và bằng $-\infty$ với mọi $u$ khác. Do đó supremum theo $u$ là $d$, và $p = d$. Nếu $p$ hữu hạn, thì cực đại đạt được tại một $u = A^* y$ nào đó, và $y$ này là nghiệm của (D). Nếu $p = -\infty$, thì mỗi $u$ cho giá trị $-\infty$, nên không có $y$ nào chấp nhận được cho (D).

Phần 2. Ta viết (D) dưới dạng (P). Đặt $E' = E \times F$, $K' = K^* \times F$, $A'(s, y) = s + A^* y$, $b' = c$ và $c' = (0, -b)$. Khi đó (D) là $-\inf \{ \langle c', x' \rangle : A' x' = b', \ x' \in K' \}$, nên quy hoạch (P$'$) này có giá trị $p' = -d$. Toán tử liên hợp là $A'^* x = (x, A x)$, và $(K')^* = K^{**} \times \{ 0 \} = K \times \{ 0 \}$, vì $K$ đóng (@prop:cvxs-bidual-cone). Vậy quy hoạch đối ngẫu (D$'$) tìm $x$ với $(-x, -b - A x) \in K \times \{ 0 \}$ và cực đại hóa $\langle c, x \rangle$. Với $w = -x$, đây là $\sup \{ -\langle c, w \rangle : w \in K, \ A w = b \} = -p$. Điểm $(c - A^* y, y)$ chấp nhận được cho (P$'$) và nằm trong $\operatorname{ri} K' = \operatorname{ri} K^* \times F$. Phần 1 cho $-d = -p$. Nếu $d$ hữu hạn, thì (D$'$) có nghiệm, và nghiệm đó cho một nghiệm của (P). Nếu $d = +\infty$, thì $p' = -\infty$, nên (D$'$) và (P) không có điểm chấp nhận được.
:::

::: proposition prop:cdfr-slackness (Điều kiện bù) {lean="none: Mathlib không có các quy hoạch nón; bài tập Lean của chương này chứng minh bất đẳng thức"}
Cho $x$ chấp nhận được cho (P), và $y$ chấp nhận được cho (D).

1. $\langle c, x \rangle - \langle b, y \rangle = \langle c - A^* y, x \rangle \ge 0$. Nếu $\langle c - A^* y, x \rangle = 0$, thì $x$ là nghiệm của (P), $y$ là nghiệm của (D), và $p = d$.
2. Nếu $p = d$ hữu hạn, $x$ là nghiệm của (P) và $y$ là nghiệm của (D), thì $\langle c - A^* y, x \rangle = 0$.
3. Với $K = \mathbb{S}^n_+$ và $X, S \succeq 0$, ta có $\langle S, X \rangle = 0$ khi và chỉ khi $S X = 0$.
:::

::: proof
Phần 1 là @prop:cprg-weak-duality: nếu khe của một cặp bằng $0$, thì $\langle c, x' \rangle \ge \langle b, y \rangle = \langle c, x \rangle$ với mỗi $x'$ chấp nhận được, và với (D) cũng vậy. Với phần 2, $\langle c - A^* y, x \rangle = p - d = 0$. Với phần 3, viết $X = \sum_i \lambda_i v_i v_i^{\mathsf T}$ với $\lambda_i \ge 0$ và các $v_i$ trực chuẩn (@thm:spectral-real). Khi đó $\langle S, X \rangle = \sum_i \lambda_i v_i^{\mathsf T} S v_i$, và mỗi số hạng đều $\ge 0$. Nếu tổng bằng $0$, thì $v_i^{\mathsf T} S v_i = 0$ khi $\lambda_i > 0$. Với một $v = v_i$ như vậy, với mỗi $w$ và mỗi $t \in \mathbb{R}$, ta có $0 \le (v + t w)^{\mathsf T} S (v + t w) = 2 t \, w^{\mathsf T} S v + t^2 w^{\mathsf T} S w$, nên $w^{\mathsf T} S v = 0$. Vậy $S v_i = 0$ với các $i$ này, và $S X = \sum_i \lambda_i S v_i v_i^{\mathsf T} = 0$. Ngược lại, $S X = 0$ cho $\operatorname{tr}(S X) = 0$.
:::

Phần 2 cần cả hai giá trị đạt được và bằng nhau. Trong ví dụ mở đầu, $X = E_{33}$ và $y = 0$ là các nghiệm, nhưng $\langle M(0), E_{33} \rangle = 1$.

::: example ex:cdfr-not-attained (Một giá trị không đạt được)
Cực đại hóa $-y_1$ với ràng buộc
$$ \begin{bmatrix} y_1 & 1 \\ 1 & y_2 \end{bmatrix} \succeq 0 . $$
Đây là (D) với $C = E_{12} + E_{21}$, $A_1 = -E_{11}$, $A_2 = -E_{22}$ và $b = (-1, 0)$. Ma trận này nửa xác định dương khi và chỉ khi $y_1 > 0$ và $y_1 y_2 \ge 1$. Vậy $d = 0$, và giá trị này không đạt được. Điểm $y = (1, 2)$ cho một ma trận xác định dương, nên phần 2 của @thm:cdfr-conic-duality áp dụng được. Nó nói rằng $p = 0$ và (P) có nghiệm. Thật vậy, (P) là $\inf \{ 2 X_{12} : X_{11} = 1 , \ X_{22} = 0 , \ X \succeq 0 \}$. Điểm chấp nhận được duy nhất của nó là $E_{11}$, với giá trị $0$. Điểm ngặt nằm ở phía có giá trị không đạt được. Mỗi $X$ chấp nhận được đều suy biến, nên (P) không có điểm ngặt.
:::

::: check chk:cdfr-duality
1. Với $K = \mathbb{R}^n_+$, $\operatorname{ri} K$ là gì? Phần 1 của @thm:cdfr-conic-duality đòi hỏi điểm ngặt nào?
2. Trong @ex:cdfr-not-attained, hãy tìm một $y$ chấp nhận được với $-y_1 = -\frac{1}{100}$.
3. Vì sao không phần nào của @thm:cdfr-conic-duality áp dụng được cho quy hoạch của @sec:cdfr-opening?
:::
