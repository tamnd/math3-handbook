---
title: Ánh xạ xuống thang
source: content/T4-elliptic-curves/05-two-descent/01-tdsc-map.md
source_hash: "72b24f04"
translator: agent
reviewed_by: ""
---

Nhân đôi một điểm thì dễ. Chia đôi một điểm mới là chiều khó: cho $P$, có một điểm hữu tỉ $Q$ với $2Q = P$ hay không? Mục này dựng một ánh xạ trả lời câu hỏi đó chỉ bằng căn bậc hai.

## Các lớp bình phương

Cho $K$ là một trường với $2 \neq 0$. Các bình phương của $K^\times$ lập thành một nhóm con $K^{\times 2}$, và $K^\times/K^{\times 2}$ là nhóm các lớp bình phương. Mọi phần tử của nó có cấp 1 hoặc 2. Ta viết một lớp bằng một phần tử bất kỳ của nó, nên $a = b$ trong $K^\times/K^{\times 2}$ có nghĩa là $a/b$ là một bình phương.

Trên $\mathbb{Q}$, mỗi lớp chứa đúng một số nguyên không có ước chính phương. Một số hữu tỉ $a = \pm \prod p^{v_p(a)}$ nằm trong lớp của $\pm \prod p$, với tích lấy trên các số nguyên tố có $v_p(a)$ lẻ. Vậy $12 = 3$, $-18 = -2$ và $25/4 = 1$ trong $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$. Trên $\mathbb{R}$ có hai lớp, là các dấu $1$ và $-1$.

## Ánh xạ

Từ đây trở đi, $E$ là một đường cong
$$ y^2 = f(x) = (x - e_1)(x - e_2)(x - e_3) $$ {#eq:tdsc-full-two}
với $e_1$, $e_2$, $e_3$ là các phần tử phân biệt của $K$. Các điểm cấp 2 của nó là $T_i = (e_i, 0)$, theo @prop:tors-order-two, và tất cả đều nằm trong $E(K)$. Một phép tịnh tiến $x$ biến phương trình này thành một dạng ngắn, và luật nhóm (@def:glaw-group) là quy tắc dây cung và tiếp tuyến trên dạng nào cũng được.

::: definition def:tdsc-descent-map (Ánh xạ xuống thang)
Với $i = 1, 2, 3$, định nghĩa $\phi_i : E(K) \to K^\times/K^{\times 2}$ bởi $\phi_i(O) = 1$ và
$$ \phi_i(x, y) = x - e_i \quad \text{if } x \neq e_i , \qquad \phi_i(T_i) = (e_i - e_j)(e_i - e_k) , $$
trong đó $\{i, j, k\} = \{1, 2, 3\}$. Ánh xạ xuống thang của $E$ là
$$ \delta = (\phi_1, \phi_2) : E(K) \to (K^\times/K^{\times 2})^2 . $$
:::

Giá trị tại $T_i$ trông lạ, nhưng nó là bắt buộc. Với $P = (x, y)$ không có cấp 2, $\phi_1(P)\phi_2(P)\phi_3(P) = f(x) = y^2$, tức là lớp 1. Giá trị tại $T_1$ là giá trị giữ được quy tắc này: $\phi_1(T_1) = (e_1 - e_2)(e_1 - e_3)$ nhân với $(e_1 - e_2)(e_1 - e_3)$ là một bình phương. Vậy $\phi_3 = \phi_1\phi_2$ trên toàn bộ $E(K)$, và $\delta$ không mất gì khi bỏ $\phi_3$ đi.

Với đường cong ở phần mở đầu, $y^2 = x^3 - 36x$, lấy $e_1 = 0$, $e_2 = 6$ và $e_3 = -6$. Khi đó
$$ \delta(T_1) = (-36, -6) = (-1, -6) , \quad \delta(T_2) = (6, 72) = (6, 2) , \quad \delta(T_3) = (-6, -12) = (-6, -3) , $$
và $\delta(-3, 9) = (-3, -9) = (-3, -1)$. Điểm $2P = (25/4, -35/8)$ có $\delta(2P) = (25/4, 1/4) = (1, 1)$. Đây không phải là ngẫu nhiên.

::: theorem thm:tdsc-descent-hom (Ánh xạ xuống thang là một đồng cấu)
Cho $K$ là một trường với $2 \neq 0$, và cho $E$ là đường cong @eq:tdsc-full-two trên $K$. Khi đó $\delta$ là một đồng cấu nhóm, và hạt nhân của nó là $2E(K)$. Vậy $\delta$ cảm sinh một đồng cấu đơn ánh $E(K)/2E(K) \to (K^\times/K^{\times 2})^2$.
:::

::: proof
*Đồng cấu.* Do tính đối xứng, chỉ cần xét $\phi = \phi_1$. Vì $\phi(-P) = \phi(P)$ và mọi lớp có cấp nhiều nhất là 2, chỉ cần chứng tỏ
$$ \phi(P_1)\phi(P_2)\phi(P_3) = 1 \quad \text{whenever } P_1 + P_2 + P_3 = O . $$
Khi đó $\phi(P_1 + P_2) = \phi(-P_3) = \phi(P_3) = \phi(P_1)\phi(P_2)$. Ba điểm có tổng $O$ là ba điểm của một đường thẳng trên $E$, tính cả bội, vì $P + Q = -(P * Q)$.

Nếu một trong các điểm là $O$, hai điểm còn lại là $P$ và $-P$, và tích là $\phi(P)^2 = 1$. Nếu không, đường thẳng là $y = \lambda x + \nu$, và các điểm của nó có hoành độ $x_1$, $x_2$, $x_3$ với
$$ f(x) - (\lambda x + \nu)^2 = (x - x_1)(x - x_2)(x - x_3) . $$
Trước hết giả sử không $P_i$ nào là $T_1$. Khi đó không $x_i$ nào bằng $e_1$, và $x = e_1$ cho $(x_1 - e_1)(x_2 - e_1)(x_3 - e_1) = (\lambda e_1 + \nu)^2$. Vế trái khác 0, nên đây là một bình phương khác không.

Tiếp theo giả sử $P_3 = T_1$. Một đường thẳng qua $T_1$ không thẳng đứng chỉ gặp $E$ tại đó một lần, nên $P_1, P_2 \neq T_1$. Bây giờ $\lambda e_1 + \nu = 0$, và chia cho $x - e_1$ ta được
$$ (x - e_2)(x - e_3) - \lambda^2(x - e_1) = (x - x_1)(x - x_2) . $$
Tại $x = e_1$ đẳng thức này thành $(e_1 - e_2)(e_1 - e_3) = (x_1 - e_1)(x_2 - e_1)$, nghĩa là $\phi(P_1)\phi(P_2) = \phi(T_1)$. Vậy tích của ba lớp là $\phi(T_1)^2 = 1$.

*Hạt nhân.* Nếu $P = 2Q$ thì $\delta(P) = \delta(Q)^2 = (1, 1)$. Ngược lại, cho $\delta(P) = (1, 1)$ với $P = (x, y)$. Khi đó $\phi_1$, $\phi_2$ và $\phi_3 = \phi_1\phi_2$ là các bình phương tại $P$. Vậy có $r_1, r_2, r_3 \in K$ với $x - e_i = r_i^2$. Nếu $P = T_i$, lấy $r_i = 0$, và lấy $r_j, r_k$ với $r_j^2 = e_i - e_j$, $r_k^2 = e_i - e_k$; đây là các bình phương vì $\phi_i(T_i)$ và $\phi_j(T_i)$ là bình phương. Các $r_i^2$ phân biệt, nên các $r_i$ phân biệt.

Ta tìm tiếp tuyến $y = \lambda x + \nu$ tại một điểm $Q = (x', y')$ với $2Q = \pm P$. Xét hệ tuyến tính
$$ \lambda e_i + \nu + r_i x' = r_i e_i , \qquad i = 1, 2, 3 , $$
với các ẩn $\lambda$, $\nu$, $x'$. Vì $e_i = x - r_i^2$, định thức của nó bằng $\pm (r_1 - r_2)(r_1 - r_3)(r_2 - r_3) \neq 0$, theo Vandermonde. Cho $(\lambda, \nu, x')$ là nghiệm, và đặt
$$ h(X) = f(X) - (\lambda X + \nu)^2 - (X - x')^2(X - x) . $$
Các số hạng bậc ba triệt tiêu nhau, nên $h$ có bậc nhiều nhất là 2. Tại $X = e_i$, hệ cho $\lambda e_i + \nu = r_i(e_i - x')$, và $e_i - x = -r_i^2$. Vậy $h(e_i) = -r_i^2(e_i - x')^2 + r_i^2(e_i - x')^2 = 0$. Một đa thức bậc nhiều nhất 2 có ba nghiệm thì bằng 0.

Vậy $f(X) - (\lambda X + \nu)^2 = (X - x')^2(X - x)$. Đặt $y' = \lambda x' + \nu$ và $Q = (x', y')$. Khi đó $Q \in E(K)$, và đường thẳng gặp $E$ tại $Q$ với bội 2 và tại $R = (x, \lambda x + \nu)$. Vì $(\lambda x + \nu)^2 = f(x) = y^2$, ta có $R = P$ hoặc $R = -P$. Từ $2Q + R = O$ ta được $P = 2(\pm Q)$, nên $P \in 2E(K)$.
:::

Chứng minh về hạt nhân là kiến thiết. Nó chia đôi $P$ bằng cách giải một hệ tuyến tính $3 \times 3$, khi đã biết các căn bậc hai $r_i$. @fig:tdsc-map cho thấy ánh xạ trên $y^2 = x^3 - 36x$.

::: figure fig:tdsc-map {fig=t4-tdsc-map width=0.95}
Ánh xạ xuống thang của $y^2 = x^3 - 36x$. Bên trái: các điểm $T_1$, $T_2$, $T_3$ và $P = (-3, 9)$, cùng với $2P$ và $P + T_1$. Bên phải: các điểm này và $O$, mỗi điểm kèm ảnh của nó trong các cặp số nguyên không có ước chính phương. Các điểm $O$ và $2P$ của $2E(\mathbb{Q})$ cùng rơi vào $(1, 1)$, và $P + T_1$ rơi vào tích $(3, 6)$ của các ảnh của $P$ và $T_1$.
:::

Ánh xạ $\delta$ quên đi ta đã bắt đầu từ bội nào của 2, và giữ lại phần còn lại. Với hạng, đó là tất cả những gì ta cần. Định lý đúng trên mọi trường $K$ với $2 \neq 0$, và @sec:tdsc-local cũng dùng nó cho $K = \mathbb{R}$ và $K = \mathbb{Q}_p$.

::: check chk:tdsc-map
1. Hãy viết $-12$, $50$ và $-1/8$ dưới dạng số nguyên không có ước chính phương trong $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$.
2. Trên $y^2 = x^3 - 36x$, hãy tính $\delta(T_1 + T_2)$ theo hai cách: từ $T_1 + T_2 = T_3$, và như $\delta(T_1)\delta(T_2)$.
3. Vì sao $\delta(P)$ không đổi khi thay $P$ bằng $-P$?
:::
