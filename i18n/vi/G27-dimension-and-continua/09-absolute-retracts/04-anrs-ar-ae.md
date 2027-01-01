---
title: "Co rút và không gian mở rộng là như nhau"
source: content/G27-dimension-and-continua/09-absolute-retracts/04-anrs-ar-ae.md
source_hash: "4500ef9b"
translator: agent
reviewed_by: ""
---

Mỗi không gian mêtric nằm như một tập đóng trong một tập lồi của một không gian định chuẩn. Cùng với định lý Dugundji, phép nhúng này biến các phép co rút thành các phép mở rộng.

Với một tập $T$, cho $\ell^\infty(T)$ là không gian vectơ các hàm bị chặn $u \colon T \to \mathbb{R}$, với chuẩn $\lVert u \rVert = \sup_{t \in T} |u(t)|$. Cho $(Y, d)$ là một không gian mêtric khác rỗng và cố định một điểm $x_0 \in Y$. Với $x \in Y$, cho $j(x) \colon Y \to \mathbb{R}$ là hàm
$$ j(x)(z) = d(x, z) - d(x_0, z) \qquad (z \in Y) . $$
Theo bất đẳng thức tam giác, $|j(x)(z)| \le d(x, x_0)$, nên $j(x) \in \ell^\infty(Y)$. Ánh xạ $j \colon Y \to \ell^\infty(Y)$ là **phép nhúng Kuratowski-Wojdysławski**. Kuratowski dùng các hàm khoảng cách để nhúng đẳng cự các không gian mêtric [@kuratowski1935], và Wojdysławski thêm vào tập lồi [@wojdyslawski1939].

::: theorem thm:anrs-ar-ae (Co rút và không gian mở rộng) {lean="none: Mathlib has no absolute retracts or extensors; the tie waits for Math3/G27/Ch09Retracts.lean"}
Cho $(Y, d)$ là một không gian mêtric.

1. Nếu $Y$ khác rỗng thì $j$ là một phép nhúng đẳng cự của $Y$ vào $\ell^\infty(Y)$, và $j(Y)$ đóng trong tập lồi $\operatorname{conv} j(Y)$.
2. $Y$ là một AR khi và chỉ khi nó là một AE.
3. $Y$ là một ANR khi và chỉ khi nó là một ANE.
:::

::: proof
*Phần 1.* Cho $x, y \in Y$. Với mỗi $z$, $|j(x)(z) - j(y)(z)| = |d(x, z) - d(y, z)| \le d(x, y)$, và tại $z = y$ giá trị này bằng $d(x, y)$. Vậy $\lVert j(x) - j(y) \rVert = d(x, y)$, và $j$ là một phép đẳng cự lên ảnh của nó. Nói riêng, $j$ là một phép đồng phôi lên $j(Y)$.

Cho $u \in \operatorname{conv} j(Y)$ là giới hạn của các điểm $j(x_n)$. Viết $u = \sum_{i=1}^k \lambda_i j(y_i)$ với $\lambda_i > 0$ và $\sum_i \lambda_i = 1$. Tại điểm $z = x_n$ ta có $j(x_n)(x_n) = -d(x_0, x_n)$ và $u(x_n) = \sum_i \lambda_i d(y_i, x_n) - d(x_0, x_n)$. Vậy
$$ \sum_{i=1}^k \lambda_i \, d(y_i, x_n) = | u(x_n) - j(x_n)(x_n) | \le \lVert u - j(x_n) \rVert \to 0 . $$
Mỗi $\lambda_i$ đều dương, nên $x_n \to y_i$ với mỗi $i$. Một dãy có nhiều nhất một giới hạn, nên mọi $y_i$ là cùng một điểm $y$, và $u = j(y) \in j(Y)$. Vậy $j(Y)$ đóng trong $\operatorname{conv} j(Y)$.

*Phần 2.* Cho $Y$ là một AE. Cho $Y' \subseteq X$ là một tập đóng và cho $h \colon Y' \to Y$ là một phép đồng phôi. Khi đó $h$ mở rộng thành $H \colon X \to Y$, và $h^{-1} \circ H \colon X \to Y'$ là một phép co rút. Vậy $Y$ là một AR.

Ngược lại, cho $Y$ là một AR. Khi đó $Y$ khác rỗng (@sec:anrs-definitions). Cho $C = \operatorname{conv} j(Y)$. Đây là một không gian mêtric, và theo phần 1, tập $j(Y)$ là một bản sao đóng của $Y$ trong $C$. Vậy có một phép co rút $r \colon C \to j(Y)$. Bây giờ cho $A \subseteq X$ là một tập đóng và cho $f \colon A \to Y$ là một ánh xạ. Nếu $A = \emptyset$, một ánh xạ hằng mở rộng $f$. Trái lại, @thm:anrs-dugundji cho một ánh xạ $G \colon X \to \ell^\infty(Y)$ với $G = j \circ f$ trên $A$ và $G(X) \subseteq \operatorname{conv} j(f(A)) \subseteq C$. Khi đó $F = j^{-1} \circ r \circ G$ là một ánh xạ $X \to Y$, và với $a \in A$ ta được $F(a) = j^{-1}(r(j(f(a)))) = f(a)$.

*Phần 3.* Cho $Y$ là một ANE, và cho $Y'$ và $h$ như trong phần 2. Khi đó $h$ mở rộng thành $H \colon U \to Y$ trên một tập mở $U \supseteq Y'$, và $h^{-1} \circ H$ là một phép co rút của $U$ lên $Y'$.

Ngược lại, cho $Y$ là một ANR, cho $A \subseteq X$ là một tập đóng và cho $f \colon A \to Y$ là một ánh xạ. Nếu $A$ rỗng, lấy $U = \emptyset$. Trái lại, $Y$ khác rỗng, và với $C$ như trong phần 2, có một tập mở $W$ của $C$ với $j(Y) \subseteq W$ và một phép co rút $r \colon W \to j(Y)$. Lấy $G \colon X \to C$ như trong phần 2. Tập $U = G^{-1}(W)$ mở trong $X$, và nó chứa $A$, vì $G(A) = j(f(A)) \subseteq W$. Trên $U$, ánh xạ $F = j^{-1} \circ r \circ G$ mở rộng $f$.
:::

::: example ex:anrs-two-points (Hai điểm)
Cho $Y = \{ p, q \}$ với $d(p, q) = 1$, và lấy $x_0 = p$. Một hàm trên $Y$ là cặp $(u(p), u(q))$, nên $\ell^\infty(Y)$ là mặt phẳng $\mathbb{R}^2$ với chuẩn $\max(|u_1|, |u_2|)$. Công thức cho
$$ j(p) = (0, 0) , \qquad j(q) = (d(q, p) - d(p, p), \, d(q, q) - d(p, q)) = (1, -1) . $$
Khoảng cách giữa hai điểm này là $\max(1, 1) = 1 = d(p, q)$. Bao lồi $\operatorname{conv} j(Y)$ là đoạn thẳng từ $(0, 0)$ tới $(1, -1)$, và $j(Y)$ gồm hai đầu mút của nó. Đoạn thẳng liên thông, nên không có phép co rút nào của nó lên hai đầu mút, và $Y$ không phải là một AR. Nó là một ANR: hai nửa của đoạn thẳng, mỗi nửa là một khoảng nửa mở, tạo thành một tập mở, và mỗi nửa có một phép co rút lên đầu mút của nó.
:::

Tập $j(Y)$ không nhất thiết đóng trong cả không gian $\ell^\infty(Y)$. Không gian $\ell^\infty(Y)$ đầy đủ, nên một tập đóng của nó là đầy đủ. Với $Y = (0, 1)$, ảnh $j(Y)$ là một bản sao đẳng cự của một không gian không đầy đủ. Đó là lý do định lý làm việc trong $\operatorname{conv} j(Y)$.

Chứng minh của phần 3 cho ta nhiều hơn thế. Mỗi ANR $Y$ đồng phôi với một co rút của một tập mở của một tập lồi của một không gian định chuẩn, cụ thể là $j(Y) \subseteq W \subseteq C$. @sec:anrs-examples chứng minh điều ngược lại, và các chứng minh về sau dùng tập mở $W$ nhiều lần. Từ đây trở đi, ta dùng tự do cả hai cách mô tả của mỗi lớp.

::: check chk:anrs-ar-ae
1. Trong @ex:anrs-two-points, lấy $x_0 = q$ thay cho $p$. Khi đó $j(p)$ và $j(q)$ là gì?
2. Tập compact $K = \{ 0 \} \cup \{ 1/n : n \ge 1 \}$ của $\mathbb{R}$ có phải là một AE không?
3. Trong chứng minh của phần 3, vì sao $U$ được phép rỗng khi $A$ rỗng?
:::
