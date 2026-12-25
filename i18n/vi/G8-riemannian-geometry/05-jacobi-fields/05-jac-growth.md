---
title: "Độ cong và sự tăng"
source: content/G8-riemannian-geometry/05-jacobi-fields/05-jac-growth.md
source_hash: "dadf85a5"
translator: agent
reviewed_by: ""
---

## Đường trắc địa ngắn

::: proposition prop:jac-taylor (Số hạng hiệu chỉnh đầu tiên)
Cho $v, w \in T_pM$ trực chuẩn và $K = K(v, w)$. Trường Jacobi dọc theo $\gamma_v$ với $J(0) = 0$ và $J'(0) = w$ thỏa mãn
$$ |J(t)|^2 = t^2 - \tfrac{1}{3} K t^4 + O(t^5) , \qquad |J(t)| = t - \tfrac{1}{6} K t^3 + O(t^4) . $$ {#eq:jac-taylor}
:::

::: proof
Viết $J$ trong một khung song song, để các đạo hàm của $J$ là các đạo hàm của các thành phần của nó. Theo @eq:jac-equation, $J''(0) = -R_\gamma J(0) = 0$. Lấy đạo hàm một lần nữa, ta được $J''' = -R_\gamma' J - R_\gamma J'$, trong đó $R_\gamma'$ là đạo hàm của ma trận. Vậy $J'''(0) = -R_\gamma w$, với $R_\gamma$ tại $t = 0$. Công thức Taylor là $J(t) = tw - \frac{t^3}{6} R_\gamma w + O(t^4)$, và
$$ |J(t)|^2 = t^2 - \tfrac{2}{6} \, t^4 \langle R_\gamma w, w \rangle + O(t^5) . $$
Ở đây $\langle R_\gamma w, w \rangle = \langle R(w, v)v, w \rangle = K$. Công thức thứ hai là căn bậc hai.
:::

Vậy $K(v, w)$ là số hạng đầu tiên cho thấy hai đường trắc địa trong mặt phẳng của $v, w$ tỏa ra khác với các đường thẳng. @fig:jac-growth so sánh điều này với các hàm chính xác. Ta lại được @eq:rcur-circle khi lấy tích phân trên một đường tròn.

::: figure fig:jac-growth {fig=g8-jac-growth width=1.0}
(a) Độ dài $|J| = \mathrm{sn}_k(t)$ với các độ cong hằng $k = -1, -\frac{1}{2}, 0, \frac{1}{2}, 1$, từ đường cong cao nhất đến đường cong thấp nhất. (b) Số $6(t - |J|)/t^3$ cho cùng các đường cong đó. Khi $t \to 0$, nó có giới hạn $k$, đúng như @eq:jac-taylor nói.
:::

## Độ cong không dương

::: proposition prop:jac-nonpositive (Không có điểm liên hợp nếu $K \le 0$)
Cho $\gamma \colon [0, b] \to M$ là một đường trắc địa không phải là đường cong hằng, và giả sử $K(\sigma) \le 0$ với mỗi mặt phẳng $\sigma$ chứa một $\gamma'(t)$ nào đó. Khi đó $\gamma(0)$ không có điểm liên hợp nào dọc theo $\gamma$. Nếu $J$ là một trường Jacobi với $J(0) = 0$ và $J'(0) = w$, thì $|J|$ là một hàm lồi và
$$ |J(t)| \ge t \, |w| \qquad \text{với } 0 \le t \le b . $$ {#eq:jac-growth}
:::

::: proof
Cho $w \ne 0$. Với mỗi $t$, số $\langle R_\gamma J, J \rangle$ bằng $K(J, \gamma')$ nhân với bình phương diện tích của hình bình hành dựng trên $J, \gamma'$, hoặc bằng $0$ nếu hai vectơ này phụ thuộc tuyến tính. Vậy $\langle R_\gamma J, J \rangle \le 0$, và
$$ \tfrac{1}{2} \big( |J|^2 \big)'' = |J'|^2 + \langle J, J'' \rangle = |J'|^2 - \langle R_\gamma J, J \rangle \ge 0 . $$
Do đó $(|J|^2)'$ không bao giờ giảm. Với $t > 0$ nhỏ, nó dương, vì $J = tw + O(t^2)$ trong một khung song song. Vậy $|J|^2$ tăng ngặt, và $J \ne 0$ trên $(0, b]$. Không có điểm liên hợp nào.

Trên $(0, b]$, hàm $|J|$ trơn với $|J|' = \langle J, J' \rangle / |J|$, và
$$ |J|'' = \frac{|J'|^2 - \langle R_\gamma J, J \rangle}{|J|} - \frac{\langle J, J' \rangle^2}{|J|^3} \ge -\frac{\langle R_\gamma J, J \rangle}{|J|} \ge 0 $$ {#eq:jac-convex}
theo bất đẳng thức Cauchy-Schwarz. Vậy $|J|$ lồi. Một hàm lồi nằm phía trên tiếp tuyến của nó tại $0$. Vì $|J|(0) = 0$ và $|J|/t \to |w|$ khi $t \to 0$, đây là @eq:jac-growth.
:::

Vậy nếu $K \le 0$, thì $\exp_p$ không bao giờ làm ngắn một vectơ. Với $v \in \mathcal{E}_p$ và $J(1) = d(\exp_p)_v(w)$, bất đẳng thức là
$$ | d(\exp_p)_v(w) | \ge |w| . $$ {#eq:jac-expanding}
Từ đó Chương 8 suy ra rằng $\exp_p$ là một phủ nếu $M$ đầy đủ với $K \le 0$.

*Giả thiết là chặt.* Trong $\mathbb{R}^n$, đẳng thức xảy ra với mọi $t$. Trên một mặt cầu có bán kính $a$ đủ lớn, độ cong $\frac{1}{a^2}$ nhỏ tùy ý, nhưng $|J| = a \sin\frac{t}{a} < t$, và tại $a\pi$ có một điểm liên hợp. Nếu đẳng thức xảy ra trong @eq:jac-growth tại $t = b$, thì hàm lồi $|J|$ là $t|w|$ trên $[0, b]$. Theo @eq:jac-convex, ở đó $\langle R_\gamma J, J \rangle = 0$. Nhưng độ cong có thể âm ở những điểm gần $\gamma$ tùy ý (@exr:jac-linear-growth).

Với một hằng số $k$ khác thay cho $0$, có các cận tương tự theo $\mathrm{sn}_k$, cả cận trên và cận dưới (Chương 9).

::: check chk:jac-growth
1. Ước lượng khoảng cách tại $t = \frac{1}{2}$ giữa hai đường trắc địa có tốc độ đơn vị tạo với nhau góc $0.01$, nếu $K = 4$ tại điểm xuất phát.
2. Cho $K \le 0$ và cho $J$ là một trường Jacobi với $J(0) = 0$ và $|J(1)| = 3$. Tính lồi nói gì về $|J(2)|$?
3. Chứng minh của @prop:jac-nonpositive dùng $J(0) = 0$ ở đâu?
:::
