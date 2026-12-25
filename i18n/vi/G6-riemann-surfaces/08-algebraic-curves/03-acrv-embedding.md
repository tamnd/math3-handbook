---
title: "Phép nhúng bằng các ước có bậc lớn"
source: content/G6-riemann-surfaces/08-algebraic-curves/03-acrv-embedding.md
source_hash: "f31aca42"
translator: agent
reviewed_by: ""
---

Theo @thm:divl-linear-system-map, một ước $D$ với $l(D) = n + 1 \geq 1$ cho một ánh xạ chỉnh hình $\varphi_D \colon X \to \mathbb{P}^n$. Theo phần 3 của định lý đó, nếu hệ không có điểm cơ sở thì kéo lui của một siêu phẳng là một ước trong $|D|$. Vậy hình học của $\varphi_D$ có thể đọc ra từ các số chiều.

::: definition def:acrv-very-ample (Ước rất dồi dào) {lean="none: một phép nhúng chỉnh hình vào không gian xạ ảnh cần một cấu trúc đa tạp phức trên không gian xạ ảnh, mà Mathlib không có"}
Một ước $D$ trên một mặt Riemann compact là một **ước rất dồi dào** nếu $l(D) \geq 1$, $|D|$ không có điểm cơ sở, và $\varphi_D$ là một phép nhúng.
:::

Không thể bỏ điều kiện về điểm cơ sở. Nếu $p$ là một điểm cơ sở của $|D|$ thì $\varphi_D = \varphi_{D - p}$, nên $\varphi_D$ có thể là một phép nhúng trong khi các siêu phẳng không cắt ra các ước trong $|D|$.

::: proposition prop:acrv-separate (Tách điểm và tách tiếp tuyến) {lean="none: chứng minh dùng định lý Riemann-Roch, mà Mathlib không có"}
Cho $D$ là một ước với $l(D) \geq 1$ trên một mặt Riemann compact $X$. Khi đó $D$ rất dồi dào khi và chỉ khi
$$ l(D - p - q) = l(D) - 2 \quad \text{với mọi } p, q \in X, \text{ với } p = q \text{ cũng được} . $$ {#eq:acrv-separate}
:::

::: proof
Cho $f_0, \dots, f_n$ là một cơ sở của $L(D)$. Bỏ đi một điểm làm $l$ giảm $0$ hoặc $1$ (@thm:divl-dimension-bound).

*Giả sử có @eq:acrv-separate.* Khi đó mỗi bước trong dãy $D$, $D - p$, $D - p - q$ đều làm số chiều giảm $1$. Bước thứ nhất cho thấy $|D|$ không có điểm cơ sở (@eq:divl-base-point-free). Cho $p \neq q$. Có một $f = \sum_j a_j f_j$ trong $L(D - q)$ nhưng không nằm trong $L(D - p - q)$. Theo phần 3 của @thm:divl-linear-system-map, siêu phẳng $\sum_j a_j X_j = 0$ chứa $\varphi_D(q)$ và không chứa $\varphi_D(p)$. Vậy $\varphi_D$ đơn ánh. Cho $p = q$, cho $z$ là một bản đồ có tâm tại $p$, và đặt $F_j = z^{D(p)} f_j$. Các hàm này chỉnh hình gần $p$, và có một $F_k(p) \neq 0$, vì $p$ không là điểm cơ sở. Có một $f = \sum_j a_j f_j$ trong $L(D - p)$ nhưng không nằm trong $L(D - 2p)$. Vậy $\sum_j a_j F_j$ có một không điểm đơn tại $p$, và $\sum_j a_j F_j/F_k$ cũng vậy. Do đó có một $F_j/F_k$ có đạo hàm khác không tại $p$, và $\varphi_D$ là một phép dìm tại $p$.

*Giả sử $D$ rất dồi dào.* Khi đó $l(D - p) = l(D) - 1$ với mỗi $p$. Cho $p \neq q$. Có một siêu phẳng chứa $\varphi_D(q)$ và không chứa $\varphi_D(p)$. Siêu phẳng đó cho một hàm trong $L(D - q)$ nhưng không nằm trong $L(D - p - q)$, nên $l(D - p - q) = l(D) - 2$. Cho $p = q$, và cho $F_j/F_k$ có đạo hàm khác không tại $p$, với $F_k(p) \neq 0$. Với $c = F_j(p)/F_k(p)$, hàm $F_j - c F_k = F_k (F_j/F_k - c)$ có một không điểm đơn tại $p$. Vậy $f_j - c f_k$ nằm trong $L(D - p)$ và không nằm trong $L(D - 2p)$, và $l(D - 2p) = l(D) - 2$.
:::

@fig:acrv-separate cho thấy hai trường hợp. Với $p \neq q$, điều kiện tách hai điểm, và với $p = q$, nó tìm ra một siêu phẳng đi qua $\varphi_D(p)$ và không tiếp xúc với đường cong.

::: figure fig:acrv-separate {fig=g6-acrv-separate width=0.95}
Hai điều kiện của @prop:acrv-separate cho một đường cong trong mặt phẳng, với một đường thẳng nét đứt đóng vai siêu phẳng. (a) Một đường thẳng đi qua $\varphi(q)$ và không đi qua $\varphi(p)$ đến từ một hàm trong $L(D - q)$ nằm ngoài $L(D - p - q)$. (b) Một đường thẳng cắt ngang đường cong tại $\varphi(p)$ đến từ một hàm trong $L(D - p)$ nằm ngoài $L(D - 2p)$. Đường chấm chấm là tiếp tuyến.
:::

::: theorem thm:acrv-very-ample (Các ước có bậc ít nhất 2g + 1) {lean="none: chứng minh dùng định lý Riemann-Roch và các phép nhúng vào không gian xạ ảnh, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact giống $g$, và cho $D$ là một ước với $\deg D \geq 2g + 1$. Khi đó $D$ rất dồi dào, và $\varphi_D$ nhúng $X$ vào $\mathbb{P}^n$ với $n = \deg D - g$. Nói riêng, $X$ có một phép nhúng vào $\mathbb{P}^{g + 1}$.
:::

::: proof
Theo @prop:rroc-large-degree, $l(D) = \deg D + 1 - g \geq g + 2$, và @eq:acrv-separate đúng. Vậy $D$ rất dồi dào theo @prop:acrv-separate, và $n = l(D) - 1 = \deg D - g$. Ước $D = (2g + 1) p$ cho $n = g + 1$.
:::

Ánh xạ $\varphi_D$ liên tục và đơn ánh, và $X$ compact. Vậy $\varphi_D$ là một đồng phôi lên ảnh của nó, và ảnh này đóng trong $\mathbb{P}^n$. Với $g = 0$ và $\deg D = 1$, ánh xạ là một ánh xạ song chỉnh hình lên $\mathbb{P}^1$. Với $g = 1$ và $\deg D = 3$, đó là đường bậc ba phẳng của Mục 8.1.

Cận $2g + 1$ là cận tốt nhất chỉ phụ thuộc vào bậc. Cho $g \geq 1$ và $D = K + p + q$, có bậc $2g$. Khi đó $l(D) = g + 1$ và $l(D - p - q) = l(K) = g$ theo @prop:rroc-canonical, nên $D$ không rất dồi dào. Ánh xạ $\varphi_D$ đưa $p$ và $q$ về cùng một điểm, hoặc có đạo hàm $0$ tại $p$ nếu $p = q$.

::: proposition prop:acrv-genus-two-space (Giống 2 trong không gian) {lean="none: chứng minh dùng định lý rằng một ước bậc ít nhất 2g + 1 là rất dồi dào, điều này dựa trên định lý Riemann-Roch mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact giống $2$, và cho $\deg D = 5$. Khi đó $\varphi_D$ nhúng $X$ vào $\mathbb{P}^3$. Ảnh không nằm trong mặt phẳng nào, và mỗi mặt phẳng cắt nó tại $5$ điểm, tính theo các bội của ước @eq:divl-hyperplane-divisor.
:::

::: proof
Ở đây $2g + 1 = 5$ và $\deg D - g = 3$, nên khẳng định thứ nhất là @thm:acrv-very-ample. Các khẳng định còn lại là phần 3 của @thm:divl-linear-system-map, vì các ước trong $|D|$ có bậc $5$.
:::

Với $y^2 = x^5 - 1$ và $D = 5 \infty$, đây là ánh xạ $(1 : x : x^2 : y)$ của @ex:acrv-genus-two. Mặt phẳng $\alpha + \beta x + \gamma x^2 + \delta y = 0$ với $\delta \neq 0$ cắt ảnh tại các điểm có $\delta^2 (x^5 - 1) = (\alpha + \beta x + \gamma x^2)^2$, một phương trình đa thức bậc $5$ theo $x$.

::: check chk:acrv-embedding
1. Trên $\mathbb{P}^1$, với những $D$ nào thì $D$ rất dồi dào?
2. Trên một xuyến, cho $\deg D = 2$. Tìm $l(D - p - q)$ khi $D \sim p + q$, và suy ra rằng $D$ không rất dồi dào.
3. Tìm số $n$ nhỏ nhất mà @thm:acrv-very-ample cho với một mặt giống $3$, và bậc của đường cong trong $\mathbb{P}^n$.
:::
