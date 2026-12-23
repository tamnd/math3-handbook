---
title: Các hệ quả trong không gian định chuẩn
source: content/N7-functional-analysis/04-hahn-banach/03-hahn-normed.md
source_hash: "a68ffa89"
translator: agent
reviewed_by: ""
---

Trong một không gian định chuẩn, ta áp dụng @thm:hahn-dominated với một bội của chuẩn làm phiếm hàm dưới tuyến tính. Điều này cho các mở rộng có cùng chuẩn, và các phiếm hàm đạt chuẩn của một vectơ cho trước.

## Mở rộng với cùng chuẩn

::: theorem thm:hahn-norming (Mở rộng và phiếm hàm đạt chuẩn)
Cho $X$ là một không gian định chuẩn.

1. Cho $M$ là một không gian con của $X$, và cho $f \in M^*$. Khi đó có một $F \in X^*$ với $F = f$ trên $M$ và $\lVert F \rVert = \lVert f \rVert$.
2. Cho $x_0 \in X$ với $x_0 \ne 0$. Khi đó có một $f \in X^*$ với $\lVert f \rVert = 1$ và $f(x_0) = \lVert x_0 \rVert$.
:::

::: proof
1. Đặt $p(x) = \lVert f \rVert \lVert x \rVert$. Khi đó $p$ dưới tuyến tính, và $f(m) \le |f(m)| \le p(m)$ với $m \in M$. Theo @thm:hahn-dominated, có một phiếm hàm tuyến tính $F$ trên $X$ với $F = f$ trên $M$ và $F \le p$. Khi đó $-p(-x) \le F(x) \le p(x)$, nên $|F(x)| \le \lVert f \rVert \lVert x \rVert$. Vậy $F$ bị chặn, với $\lVert F \rVert \le \lVert f \rVert$. Ngoài ra $\lVert F \rVert \ge \lVert f \rVert$, vì $F$ mở rộng $f$.
2. Đặt $M = \mathbb{R} x_0$ và $g(t x_0) = t \lVert x_0 \rVert$. Khi đó $|g(t x_0)| = \lVert t x_0 \rVert$, nên $\lVert g \rVert = 1$. Phần 1 mở rộng $g$ thành một $f \in X^*$ với $\lVert f \rVert = 1$, và $f(x_0) = g(x_0) = \lVert x_0 \rVert$.
:::

::: lean thm:hahn-norming
:::

Một phiếm hàm $f$ như trong phần 2 là một phiếm hàm đạt chuẩn cho $x_0$. Về mặt hình học, siêu phẳng $f = \lVert x_0 \rVert$ tiếp xúc với hình cầu đóng bán kính $\lVert x_0 \rVert$ tâm $0$ tại $x_0$, và hình cầu nằm trong nửa không gian $f \le \lVert x_0 \rVert$. @fig:hahn-supporting minh họa một trường hợp trong $\mathbb{R}^2$.

::: figure fig:hahn-supporting {fig=n7-hahn-supporting width=0.55}
Hình cầu của $\lVert \cdot \rVert_3$ trong $\mathbb{R}^2$ với bán kính $\lVert x \rVert_3$, cho $x = (1, 0.8)$, và đường thẳng $f = \lVert x \rVert_3$ cho phiếm hàm đạt chuẩn $f(y) = (x_1^2 y_1 + x_2^2 y_2)/\lVert x \rVert_3^2$. Đường thẳng tiếp xúc với hình cầu tại $x$ và để hình cầu nằm về một phía.
:::

Phiếm hàm của @fig:hahn-supporting đến từ vectơ thử trong chứng minh của @thm:bop-dual-ellp. Trong $\ell^p$ với $1 < p < \infty$, một vectơ $x \ne 0$ có phiếm hàm đạt chuẩn
$$ f(y) = \frac{1}{\lVert x \rVert_p^{p-1}} \sum_k \operatorname{sgn}(x_k) |x_k|^{p-1} y_k . $$
Thật vậy $f(x) = \lVert x \rVert_p^p / \lVert x \rVert_p^{p-1} = \lVert x \rVert_p$, và dãy các hệ số có chuẩn $1$ trong $\ell^q$, vì $(p - 1) q = p$. Trong một không gian tổng quát, người ta không biết công thức nào như vậy, và @thm:hahn-norming cho phiếm hàm đạt chuẩn.

## Đủ phiếm hàm

::: corollary cor:hahn-separates-points (Đối ngẫu tách điểm)
Cho $X \ne \{0\}$ là một không gian định chuẩn.

1. Đối ngẫu $X^*$ không phải là $\{0\}$.
2. Nếu $x, y \in X$ và $x \ne y$, thì có một $f \in X^*$ với $f(x) \ne f(y)$.
3. Với mỗi $x \in X$,
$$ \lVert x \rVert = \max \{ |f(x)| : f \in X^*, \ \lVert f \rVert \le 1 \} , $$
và giá trị lớn nhất đạt được.
:::

::: proof
Với phần 2, áp dụng @thm:hahn-norming cho $x_0 = x - y \ne 0$. Phiếm hàm $f$ thỏa $f(x) - f(y) = \lVert x - y \rVert \ne 0$. Phần 1 suy ra từ phần 2, vì $X$ có hai điểm khác nhau. Với phần 3, mỗi $f$ với $\lVert f \rVert \le 1$ thỏa $|f(x)| \le \lVert x \rVert$. Với $x \ne 0$, phiếm hàm đạt chuẩn của @thm:hahn-norming đạt cận này, và với $x = 0$, phiếm hàm $0$ đạt nó.
:::

::: lean cor:hahn-separates-points
:::

Phần 1 hoàn tất một lập luận của Chương 3. Ở đó ta cần một phiếm hàm $\varphi \ne 0$ trên $X$ để chứng minh rằng $B(X, Y)$ đầy đủ chỉ khi $Y$ đầy đủ. Phần 1 cho một phiếm hàm như vậy trên mỗi không gian định chuẩn $X \ne \{0\}$. Vậy với $X \ne \{0\}$, $B(X, Y)$ là một không gian Banach khi và chỉ khi $Y$ là một không gian Banach.

## Khoảng cách tới một không gian con

Linh hóa tử của một không gian con $M$ của một không gian định chuẩn $X$ là $M^0 = \{ f \in X^* : f = 0 \text{ trên } M \}$. Nó là linh hóa tử của A2 (@def:dual-annihilator), với đối ngẫu $X^*$ thay cho không gian đối ngẫu của mọi phiếm hàm tuyến tính.

::: proposition prop:hahn-distance (Khoảng cách tới một không gian con)
Cho $M$ là một không gian con của một không gian định chuẩn $X$, và cho $x_0 \in X$. Khi đó
$$ \operatorname{dist}(x_0, M) = \max \{ f(x_0) : f \in M^0, \ \lVert f \rVert \le 1 \} , $$
và giá trị lớn nhất đạt được.
:::

::: proof
Đặt $d = \operatorname{dist}(x_0, M)$. Với $f \in M^0$ có $\lVert f \rVert \le 1$ và mỗi $m \in M$, ta có $f(x_0) = f(x_0 - m) \le \lVert x_0 - m \rVert$. Lấy infimum theo $m$ để được $f(x_0) \le d$.

Nếu $d = 0$, thì $f = 0$ đạt giá trị $d$. Giả sử $d > 0$. Khi đó $x_0 \notin M$, nên mỗi vectơ của $N = M + \mathbb{R} x_0$ viết được duy nhất dưới dạng $m + t x_0$. Đặt $g(m + t x_0) = t d$ trên $N$. Với $t \ne 0$ ta có $-m/t \in M$, nên
$$ |g(m + t x_0)| = |t| \, d \le |t| \, \lVert x_0 + m/t \rVert = \lVert m + t x_0 \rVert . $$
Với $t = 0$, cận $|g(m)| \le \lVert m \rVert$ cũng đúng. Vậy $\lVert g \rVert \le 1$. Theo @thm:hahn-norming, $g$ có một mở rộng $f \in X^*$ với $\lVert f \rVert \le 1$. Khi đó $f = 0$ trên $M$ và $f(x_0) = d$.
:::

::: lean prop:hahn-distance
:::

Hai hệ quả sau hay được dùng. Một vectơ $x_0$ nằm trong bao đóng $\overline{M}$ khi và chỉ khi mỗi $f \in M^0$ thỏa $f(x_0) = 0$, vì cả hai đều nói rằng $\operatorname{dist}(x_0, M) = 0$. Đặc biệt $M$ trù mật trong $X$ khi và chỉ khi $M^0 = \{0\}$.

::: example ex:hahn-dist-c0 (Khoảng cách tới $c_0$)
Cho $X = \ell^\infty$, $M = c_0$ và $x \in c$, với giới hạn $L$. Dãy $x - L \mathbf{1}$ nằm trong $c_0$, nên $\operatorname{dist}(x, c_0) \le \lVert L \mathbf{1} \rVert_\infty = |L|$. Với cận còn lại, giới hạn là một phiếm hàm trên $c$ có chuẩn $1$, và nó bằng $0$ trên $c_0$. Theo @thm:hahn-norming, nó có một mở rộng $f \in (\ell^\infty)^*$ với $\lVert f \rVert = 1$. Khi đó $\pm f \in M^0$, và $\pm f(x) = \pm L$. Vậy $\operatorname{dist}(x, c_0) = |L|$ theo @prop:hahn-distance.
:::

## Các không gian con hữu hạn chiều thì bù được

Chương 1 đã định nghĩa không gian con bù được của một không gian Banach (@def:bsp-complemented), và đã chứng minh rằng một không gian con đóng có đối chiều hữu hạn thì bù được. Chương đó hứa điều tương tự cho một không gian con hữu hạn chiều.

::: proposition prop:hahn-finite-complemented (Các không gian con hữu hạn chiều)
Cho $X$ là một không gian định chuẩn, và cho $M$ là một không gian con có số chiều hữu hạn $n$, với một cơ sở $e_1, \dots, e_n$. Có các $f_1, \dots, f_n \in X^*$ với $f_i(e_j) = 1$ khi $i = j$ và $0$ trong các trường hợp khác. Ánh xạ $P x = \sum_i f_i(x) e_i$ là một phép chiếu bị chặn từ $X$ lên $M$. Nếu $X$ là một không gian Banach, thì $M$ bù được.
:::

::: proof
Mỗi $m \in M$ viết được duy nhất dưới dạng $m = \sum_j t_j e_j$. Các phiếm hàm tọa độ $g_i(m) = t_i$ là tuyến tính trên $M$. Chúng bị chặn, vì mọi ánh xạ tuyến tính trên một không gian định chuẩn hữu hạn chiều đều bị chặn (@cor:nsp-finite-dim). Theo @thm:hahn-norming, mỗi $g_i$ có một mở rộng $f_i \in X^*$, và $f_i(e_j) = g_i(e_j)$ bằng $1$ khi $i = j$ và $0$ trong các trường hợp khác.

Ánh xạ $P$ tuyến tính, và $\lVert P x \rVert \le \big( \sum_i \lVert f_i \rVert \lVert e_i \rVert \big) \lVert x \rVert$. Ảnh của nó nằm trong $M$, và $P e_j = e_j$ với mỗi $j$, nên $P m = m$ với $m \in M$. Do đó $P^2 = P$ với ảnh $M$. Hạt nhân $N = \{ x : P x = 0 \}$ đóng, $M$ đóng theo @cor:nsp-finite-dim, và $x = P x + (x - P x)$ với $P x \in M$ và $x - P x \in N$. Nếu $x \in M \cap N$, thì $x = P x = 0$. Vậy $M$ bù được khi $X$ là một không gian Banach.
:::

::: lean prop:hahn-finite-complemented
:::

Chẳng hạn, cho $M$ là đường thẳng các hàm hằng trong $C[0, 1]$, với cơ sở $e_1 = \mathbf{1}$. Phiếm hàm $f_1(u) = u(0)$ thỏa $f_1(\mathbf{1}) = 1$, và $P u = u(0) \mathbf{1}$ là một phép chiếu có chuẩn $1$. Hạt nhân của nó là không gian con đóng gồm các $u$ với $u(0) = 0$.

## Đối ngẫu khả li

::: proposition prop:hahn-dual-separable (Một đối ngẫu khả li)
Cho $X$ là một không gian định chuẩn. Nếu $X^*$ khả li, thì $X$ khả li.
:::

::: proof
Ta có thể giả sử $X \ne \{0\}$. Mặt cầu đơn vị $S$ của $X^*$ là một tập con của một không gian mêtric khả li, nên nó có một dãy trù mật $(f_n)$. Với mỗi $n$, chọn $x_n \in X$ với $\lVert x_n \rVert \le 1$ và $f_n(x_n) \ge \frac12$. Điều này làm được, vì $\lVert f_n \rVert = 1$. Cho $M$ là bao đóng của bao tuyến tính của các $x_n$. Các tổ hợp hữu hạn của các $x_n$ với hệ số hữu tỉ trù mật trong $M$, nên $M$ khả li.

Giả sử $M \ne X$, và cho $x_0 \in X$ với $x_0 \notin M$. Khi đó $\operatorname{dist}(x_0, M) > 0$, vì $M$ đóng. Theo @prop:hahn-distance, có một $f \in M^0$ với $f(x_0) > 0$, nên $f \ne 0$, và $f/\lVert f \rVert$ nằm trong $S \cap M^0$. Vậy ta có thể giả sử $f \in S$. Chọn $n$ với $\lVert f - f_n \rVert < \frac12$. Khi đó $f(x_n) = 0$, và
$$ \tfrac12 \le f_n(x_n) = (f_n - f)(x_n) \le \lVert f_n - f \rVert \lVert x_n \rVert < \tfrac12 . $$
Điều này vô lý, nên $M = X$, và $X$ khả li.
:::

::: lean prop:hahn-dual-separable
:::

Điều ngược lại sai. Không gian $\ell^1$ khả li, nhưng đối ngẫu $\ell^\infty$ (@thm:bop-dual-ell1) của nó không khả li (@prop:bsp-ellinfty-nonseparable).

::: check chk:hahn-normed
1. Trong $\mathbb{R}^2$ với $\lVert \cdot \rVert_\infty$, tìm mọi phiếm hàm đạt chuẩn cho $x_0 = (1, 1)$ và cho $x_0 = (1, 0)$.
2. Với những $a \in \ell^1$ nào thì phiếm hàm $\varphi_a(x) = \sum_k a_k x_k$ trên $c_0$ đạt chuẩn của nó tại một $x$ nào đó với $\lVert x \rVert_\infty \le 1$?
3. Cho $M$ là một không gian con của một không gian định chuẩn $X$. Chứng minh rằng $M^0 = (\overline{M})^0$.
:::
