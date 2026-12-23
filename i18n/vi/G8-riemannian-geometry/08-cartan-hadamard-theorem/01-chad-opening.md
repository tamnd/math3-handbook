---
title: "Các đường trắc địa không bao giờ gặp lại nhau"
source: content/G8-riemannian-geometry/08-cartan-hadamard-theorem/01-chad-opening.md
source_hash: "8625533f"
translator: agent
reviewed_by: ""
---

Cho $M$ là một đa tạp đầy đủ trong đó mọi độ cong thiết diện đều không lớn hơn $0$. Ta viết điều này là $K \le 0$. Với $n = 1$ thì không có độ cong thiết diện nào, và điều kiện này luôn thỏa mãn.

## Độ cong cho ta điều gì

Cho $w, v \in T_pM$, và cho $J$ là trường Jacobi dọc theo $\gamma(t) = \exp_p(tv)$ với $J(0) = 0$ và $J'(0) = w$. Theo @prop:jac-nonpositive, hàm $|J|$ là lồi và $|J(t)| \ge t|w|$. Không có điểm liên hợp nào, và theo @eq:jac-expanding,
$$ |d(\exp_p)_v(w)| \ge |w| \qquad \text{với mọi } v, w \in T_pM . $$ {#eq:chad-expand}
Trong mặt phẳng, dấu bằng xảy ra. Vậy các đường trắc địa gần nhau từ $p$ tách ra xa nhau ít nhất cũng nhanh như trong mặt phẳng. Độ cong không bao giờ đưa chúng lại gần nhau.

## Vì sao các đường trắc địa vẫn có thể gặp nhau

Trên xuyến phẳng $\mathbb{R}^2/\mathbb{Z}^2$ ta có $K = 0$. Các đường trắc địa $t \mapsto (t, 0)$ và $t \mapsto (0, t)$ từ $p = (0, 0)$ tách ra theo một góc vuông, và chúng gặp lại nhau tại $p$ ở thời điểm $1$. Độ cong không uốn chúng. Chúng gặp nhau vì các điểm $(1, 0)$ và $(0, 1)$ của mặt phẳng là cùng một điểm của mặt xuyến.

Mặt hyperboloid $x^2 + y^2 - z^2 = 1$ thì đơn giản hơn. Nó có $K < 0$. Hai nửa của đường tròn hẹp nhất $z = 0$ là các đường trắc địa từ $(1, 0, 0)$, và chúng gặp nhau tại $(-1, 0, 0)$. Hợp lại, chúng đi một vòng quanh mặt, và không có đồng luân nào trong mặt đưa nửa này đến nửa kia với hai đầu cố định.

Trong cả hai trường hợp, các đường trắc địa gặp nhau trong $M$, nhưng các nâng của chúng lên phủ phổ dụng thì không. Không gian tiếp xúc $T_pM$ vẫn phân biệt các vectơ $v \ne w$, ngay cả khi $\exp_p v = \exp_p w$. Mục tiếp theo cho thấy rằng $T_pM$ với mêtric thích hợp *chính là* phủ phổ dụng.

::: check chk:chad-opening
1. Cho $M$ đầy đủ với $K \le 0$. Điểm $\exp_p(v)$ có thể liên hợp với $p$ dọc theo $t \mapsto \exp_p(tv)$ không?
2. Tìm hai đường trắc địa từ $(0, 0)$ trên mặt xuyến $\mathbb{R}^2/\mathbb{Z}^2$ gặp nhau lần đầu tại $(\frac{1}{2}, \frac{1}{2})$.
3. Mặt xuyến tròn xoay trong $\mathbb{R}^3$ có các điểm với $K > 0$ và các điểm với $K < 0$. Phần nào của mục này không còn đúng với nó?
:::
