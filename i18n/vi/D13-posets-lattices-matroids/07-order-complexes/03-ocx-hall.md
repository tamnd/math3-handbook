---
title: "Phức thứ tự và định lý Hall"
source: content/D13-posets-lattices-matroids/07-order-complexes/03-ocx-hall.md
source_hash: "e560b35e"
translator: agent
reviewed_by: ""
---

Mỗi tập sắp thứ tự cho một phức: các mặt là các xích. Mục này chứng minh rằng hàm Möbius của một đoạn là đặc trưng Euler rút gọn của phức của phần mở của đoạn đó. Chứng minh là một bản dịch phép đếm các xích của Hall từ Chương 9 của D2.

::: definition def:ocx-order-complex (Phức thứ tự) {lean="none: Mathlib has chains as `IsChain` and maximal chains as `Flag`, but no complex of chains; planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn. **Phức thứ tự** $\Delta(P)$ là phức trên $P$ có các mặt là các xích của $P$, kể cả xích rỗng. Với $s < t$ trong $P$, ta viết $\Delta(s, t)$ cho phức thứ tự của đoạn mở $(s, t)$.
:::

Một tập con của một xích là một xích, nên $\Delta(P)$ là một phức. Các đỉnh của nó là các phần tử của $P$, và các mặt tối đa của nó là các xích tối đại. Một xích có $k + 1$ phần tử có độ dài $k$ và số chiều $k$, nên trên các xích, hai từ này cho cùng một số. Tập sắp thứ tự rỗng có $\Delta(\varnothing) = \{\varnothing\}$. Nếu $P$ là một xích có $n \ge 1$ phần tử, thì $\Delta(P)$ là đơn hình $2^P$.

::: theorem thm:ocx-hall (Định lý Hall cho các phức) {lean="none: Mathlib has the Möbius function as `IncidenceAlgebra.mu`, and `IncidenceAlgebra.eulerChar` is the value of mu at the bottom and the top, with no complex; planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Cho $s < t$ trong một tập sắp thứ tự hữu hạn $P$. Khi đó
$$ \mu(s, t) = \tilde{\chi}\bigl( \Delta(s, t) \bigr) . $$ {#eq:ocx-hall}
:::

::: proof
Với $i \ge 1$, gọi $c_i$ là số các xích $s = u_0 < u_1 < \dots < u_i = t$. Theo @thm:mob-hall, $\mu(s, t) = \sum_{i \ge 1} (-1)^i c_i$. Một xích như vậy được xác định bởi các phần tử bên trong $u_1 < \dots < u_{i-1}$ của nó, và các phần tử này tạo thành một xích $C$ của đoạn mở $(s, t)$. Ngược lại, mỗi xích $C$ có $i - 1$ phần tử của $(s, t)$ cho một xích như vậy, với $s$ ở dưới và $t$ ở trên. Vậy $c_i$ là số các mặt có $i - 1$ phần tử của $\Delta(s, t)$. Một mặt như vậy có số chiều $i - 2$, và $(-1)^{i-2} = (-1)^i$. Vậy
$$ \sum_{i \ge 1} (-1)^i c_i = \sum_{C \in \Delta(s, t)} (-1)^{\dim C} = \tilde{\chi}\bigl( \Delta(s, t) \bigr) . $$
Hạng tử $i = 1$ là xích $s < t$, và nó ứng với mặt rỗng.
:::

Hai trường hợp đặc biệt cho thấy vai trò của mặt rỗng. Nếu $t$ phủ $s$, thì $(s, t)$ rỗng và $\Delta(s, t) = \{\varnothing\}$. Định lý cho $\mu(s, t) = -1$, như trong @prop:mob-recursion. Với $s = t$ thì không có đoạn mở nào, và định lý không nói gì: $\mu(s, s) = 1$ là điểm khởi đầu của hệ thức truy hồi. Trong một tập sắp thứ tự bị chặn với $\hat{0} < \hat{1}$, @eq:ocx-hall trở thành $\mu(\hat{0}, \hat{1}) = \tilde{\chi}(\Delta(\overline{P}))$.

Vậy giá trị của $\mu(s, t)$ chỉ phụ thuộc vào phức $\Delta(s, t)$. Hai đoạn trông khác nhau cho cùng một giá trị của hàm Möbius khi các phức của chúng có cùng số đếm. Bây giờ các quy tắc của @sec:ocx-complexes cho các giá trị của $\mu$ mà không cần hệ thức truy hồi.

::: corollary cor:ocx-cone-point (Một phần tử so sánh được với mọi phần tử) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Cho $s < t$, và cho $z$ là một phần tử của $(s, t)$ so sánh được với mọi phần tử của $(s, t)$. Khi đó $\mu(s, t) = 0$.
:::

::: proof
Đặt $Q = (s, t) \setminus \{z\}$. Với mỗi xích $C$ của $Q$, tập $C \cup \{z\}$ lại là một xích, vì $z$ so sánh được với mỗi phần tử của $C$. Vậy $\Delta(s, t)$ là nón $z * \Delta(Q)$. Theo @prop:ocx-cone và @thm:ocx-hall, $\mu(s, t) = 0$.
:::

Ví dụ, lấy dàn ước $D_{12}$. Phức thứ tự của $(1, 12)$ có bốn đỉnh $2$, $3$, $4$, $6$ và ba đoạn thẳng $\{2, 4\}$, $\{2, 6\}$, $\{3, 6\}$. Nó không có tam giác nào, vì $4$ và $6$ không so sánh được. Nó là đường đi $4, 2, 6, 3$, và
$$ \tilde{\chi} = -1 + 4 - 3 = 0 = \mu(1, 12) , $$
như @thm:mob-divisor khẳng định, vì $12$ có một ước chính phương lớn hơn $1$. Không phần tử nào của $(1, 12)$ so sánh được với mọi phần tử khác, nên @cor:ocx-cone-point không áp dụng được. Nhưng đường đi này là một nón với đỉnh nón $2$ trên hai điểm $4$, $6$, được dán tại điểm $6$ với đoạn thẳng $\{3, 6\}$. Theo @prop:ocx-gluing, $\tilde{\chi} = 0 + 0 - 0 = 0$.

Ví dụ thứ hai có nhiều đỉnh hơn. Các không gian con thực sự khác không của $\mathbb{F}_2^3$ là $7$ đường thẳng và $7$ mặt phẳng đi qua $0$. Mỗi mặt phẳng chứa ba đường thẳng, nên phức thứ tự là một đồ thị có $14$ đỉnh và $21$ đoạn thẳng. Số đếm của nó là $-1 + 14 - 21 = -8$, và @thm:mob-subspace cho $\mu = (-1)^3 2^{\binom{3}{2}} = -8$. @exr:ocx-fano yêu cầu bạn tìm các chu trình của đồ thị này.

::: check chk:ocx-hall

1. Vẽ $\Delta(1, 30)$ trong $D_{30}$ và kiểm tra rằng nó là lục giác.
2. Cho $P$ là xích $0 < 1 < 2 < 3$. Tìm $\Delta(0, 3)$ và $\mu(0, 3)$.
3. Trong $\Pi_3$, $\Delta(\hat{0}, \hat{1})$ là gì? So sánh với @thm:mob-partition-lattice.
:::
