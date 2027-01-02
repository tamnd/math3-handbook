---
title: Thứ tự của các tổng riêng
source: content/A17-matrix-analysis/03-majorization/02-majz-order.md
source_hash: "2cf8510b"
translator: agent
reviewed_by: ""
---

Hình của @fig:majz-opening trở thành một định nghĩa. Ta dùng các ký hiệu $x^\downarrow$ và $S_k(x)$ của @eq:majz-partial-sum.

::: definition def:majz-majorization (Tính trội) {lean="none: Mathlib có các danh sách được sắp thứ tự, nhưng không có thứ tự của các tổng riêng trên các danh sách thực"}
Cho $x, y \in \mathbb{R}^n$. Ta nói rằng $x$ **bị trội bởi** $y$, và viết $x \prec y$, khi
$$ S_k(x) \le S_k(y) \quad (k = 1, \dots, n - 1) \qquad \text{và} \qquad S_n(x) = S_n(y) . $$ {#eq:majz-majorization}
Quan hệ này là **tính trội**. Ta cũng nói rằng $y$ trội $x$.
:::

Với $n = 1$, điều kiện nói rằng $x_1 = y_1$. Các tổng của các phần tử nhỏ nhất cho cùng thứ tự này. Vì $x^\uparrow_1 + \dots + x^\uparrow_{n - k} = S_n(x) - S_k(x)$, quan hệ $x \prec y$ đúng khi và chỉ khi $S_n(x) = S_n(y)$ và
$$ x^\uparrow_1 + \dots + x^\uparrow_m \ge y^\uparrow_1 + \dots + y^\uparrow_m \qquad (m = 1, \dots, n - 1) . $$ {#eq:majz-smallest}

Trong cuốn sách này, hai dấu trông giống nhau. Giữa hai danh sách, $x \prec y$ là tính trội. Giữa hai ma trận Hermite, cuốn sách viết $A \preceq B$, thứ tự Loewner của Chương 2: $B - A$ là nửa xác định dương. Dấu $\prec$ không bao giờ đứng giữa hai ma trận, và trong chương này các chữ $x$, $y$, $u$, $a$, $b$ luôn chỉ các danh sách.

Tổng $S_k(x)$ cũng là một giá trị lớn nhất. Với mỗi tập $I \subseteq \{1, \dots, n\}$ có $k$ phần tử, tổng $\sum_{i \in I} x_i$ nhiều nhất bằng $S_k(x)$, vì $k$ số hạng của tổng này là các phần tử của $x$ và $k$ phần tử lớn nhất cho tổng lớn nhất. Tập các vị trí của $x^\downarrow_1, \dots, x^\downarrow_k$ đạt được $S_k(x)$. Vậy
$$ S_k(x) = \max \Big\{ \sum_{i \in I} x_i : I \subseteq \{1, \dots, n\}, \ |I| = k \Big\} . $$ {#eq:majz-max-form}

::: proposition prop:majz-order (Các tính chất đầu tiên) {lean="none: Mathlib không có tính trội"}
Cho $x, y, z \in \mathbb{R}^n$.

1. $x \prec x$, và nếu $x \prec y$ và $y \prec z$ thì $x \prec z$.
2. Nếu $P$ là một ma trận hoán vị thì $Px \prec x$ và $x \prec Px$.
3. Nếu $x \prec y$ thì $y^\downarrow_n \le x_i \le y^\downarrow_1$ với mỗi $i$.
4. Nếu $x \prec y$ thì $cx + d\mathbf{1} \prec cy + d\mathbf{1}$ với mọi số thực $c$ và $d$, trong đó $\mathbf{1} = (1, \dots, 1)$.
5. Gọi $m = S_n(x)/n$ là trung bình của các phần tử. Khi đó $m\mathbf{1} \prec x$.
:::

::: proof
Phần 1 suy ra từ định nghĩa, vì $\le$ và $=$ có tính phản xạ và tính bắc cầu. Với phần 2, các phần tử của $Px$ là các phần tử của $x$ theo một thứ tự khác, nên $(Px)^\downarrow = x^\downarrow$ và mọi tổng riêng đều bằng nhau. Với phần 3, $S_1(x) \le S_1(y)$ nói rằng $x^\downarrow_1 \le y^\downarrow_1$, và @eq:majz-smallest với $m = 1$ nói rằng $x^\uparrow_1 \ge y^\uparrow_1$. Mỗi phần tử của $x$ nằm giữa $x^\uparrow_1$ và $x^\downarrow_1$.

Với phần 4, việc cộng $d\mathbf{1}$ cộng thêm $kd$ vào $S_k$ của cả hai danh sách. Với $c \ge 0$, thứ tự của các phần tử được giữ nguyên, nên $S_k(cx) = cS_k(x)$. Với $c < 0$, thứ tự bị đảo ngược, nên $S_k(cx) = c\,(x^\uparrow_1 + \dots + x^\uparrow_k)$, và @eq:majz-smallest cho $S_k(cx) \le S_k(cy)$.

Với phần 5, đặt $a = x^\downarrow$. Vì $a$ giảm, trung bình của $k$ phần tử đầu tiên của nó ít nhất bằng trung bình của mọi phần tử của nó. Thật vậy, mỗi số $a_1, \dots, a_k$ ít nhất bằng $a_k$, và mỗi số $a_{k + 1}, \dots, a_n$ nhiều nhất bằng $a_k$, nên
$$ (n - k)(a_1 + \dots + a_k) \ge k(n - k)a_k \ge k(a_{k + 1} + \dots + a_n) . $$
Cộng $k(a_1 + \dots + a_k)$ vào cả hai vế và chia cho $n$. Ta được $S_k(x) \ge km = S_k(m\mathbf{1})$, và cả hai tổng toàn bộ đều bằng $nm$.
:::

Theo phần 2, $x \prec Px \prec x$ với mỗi ma trận hoán vị $P$, nên quan hệ này không phản đối xứng trên $\mathbb{R}^n$. @exr:majz-antisymmetric chỉ ra rằng $x \prec y$ và $y \prec x$ cùng đúng chỉ khi $y$ là $x$ theo một thứ tự khác. Vậy $\prec$ là một thứ tự bộ phận trên các danh sách giảm.

## Vectơ xác suất

Một vectơ xác suất là một danh sách $p$ với $p_i \ge 0$ và $p_1 + \dots + p_n = 1$. Phần 5 của mệnh đề cho $(1/n, \dots, 1/n) \prec p$. Ở đầu kia, $p \prec (1, 0, \dots, 0)$, vì $S_k(p) \le 1 = S_k(1, 0, \dots, 0)$ với mỗi $k \ge 1$. Vậy trong các vectơ xác suất, danh sách đều là phần tử nhỏ nhất, và vectơ dồn toàn bộ khối lượng vào một điểm là phần tử lớn nhất. Thứ tự này còn rất xa một thứ tự toàn phần. Với $u = (6, 1, 1)$ và $v = (5, 3, 0)$, ta có $S_1(u) = 6 > 5 = S_1(v)$ nhưng $S_2(u) = 7 < 8 = S_2(v)$, nên không danh sách nào trội danh sách kia.

::: check chk:majz-order
1. Quyết định xem $(3, 3, 0) \prec (4, 1, 1)$, hay $(4, 1, 1) \prec (3, 3, 0)$, hay không điều nào đúng.
2. Tìm mọi $t$ với $(t, 2 - t) \prec (2, 0)$.
3. Chỉ ra rằng $x \prec y$ kéo theo $-x \prec -y$.
:::
