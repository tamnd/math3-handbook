---
title: "Hàm tựa"
source: content/G26-convex-geometry/02-convex-bodies/03-cbod-support.md
source_hash: "aaa8449e"
translator: agent
reviewed_by: ""
---

## Hàm tựa, tổng và bề rộng

Trong mục này $K$ và $L$ là các vật thể lồi trong $\mathbb{R}^n$. Một vật thể là tập compact, nên mỗi hàm tuyến tính đạt giá trị lớn nhất trên nó.

::: definition def:cbod-support-function (Hàm tựa) {lean="none: Mathlib không có hàm tựa của vật thể lồi"}
**Hàm tựa của vật thể lồi** $K$ là hàm $h_K : \mathbb{R}^n \to \mathbb{R}$ với
$$ h_K(x) = \max_{y \in K} \langle y, x \rangle . $$
Với $u \ne 0$, tập $F(K, u) = \{ y \in K : \langle y, u \rangle = h_K(u) \}$ là *mặt* của $K$ theo hướng $u$.
:::

Với một vectơ đơn vị $u$, siêu phẳng $\{ y : \langle y, u \rangle = h_K(u) \}$ tựa vào $K$, và $F(K, u)$ là tập nơi nó chạm vào $K$ (@fig:cbod-support). Số $h_K(u)$ là khoảng cách có dấu từ siêu phẳng này đến gốc tọa độ. Nó âm khi $K$ nằm trong nửa không gian mở $\{ y : \langle y, u \rangle < 0 \}$.

::: figure fig:cbod-support {fig=g26-cbod-support width=0.8}
Một vật thể phẳng $K$, một vectơ đơn vị $u$ và hai đường thẳng tựa vuông góc với $u$. Đường thẳng trên là $\langle y, u \rangle = h_K(u)$ và chạm vào $K$ theo mặt $F(K, u)$. Đường thẳng dưới là $\langle y, u \rangle = -h_K(-u)$. Khoảng cách giữa hai đường thẳng là bề rộng $w_K(u)$.
:::

Với mỗi $y$, hàm $x \mapsto \langle y, x \rangle$ là tuyến tính. Hàm bằng giá trị lớn nhất của các hàm như vậy tại từng điểm có hai tính chất. Với $\lambda \ge 0$ ta có $h_K(\lambda x) = \lambda h_K(x)$. Với mọi $x$, $z$ và mỗi $y \in K$ ta có $\langle y, x + z \rangle \le h_K(x) + h_K(z)$, nên $h_K(x + z) \le h_K(x) + h_K(z)$. Vậy $h_K$ là hàm dưới tuyến tính (@def:cbod-sublinear). Nếu $K \subseteq RB$, thì $\langle y, x \rangle \le \langle y, z \rangle + R|x - z|$ với $y \in K$, nên
$$ |h_K(x) - h_K(z)| \le R \, |x - z| \qquad \text{với mọi } x, z \in \mathbb{R}^n . $$ {#eq:cbod-support-lipschitz}

::: definition def:cbod-minkowski-sum (Tổng Minkowski) {lean="none: Mathlib viết nó là A + B với phép cộng từng điểm của các tập"}
**Tổng Minkowski** của hai tập $A, C \subseteq \mathbb{R}^n$ là $A + C = \{ a + c : a \in A, \ c \in C \}$. Với $\lambda \in \mathbb{R}$ ta đặt $\lambda A = \{ \lambda a : a \in A \}$ và $-A = (-1)A$.
:::

Tổng $K + L$ là ảnh của tập compact $K \times L$ qua ánh xạ liên tục $(y, z) \mapsto y + z$, nên nó là tập compact. Nếu $y, y' \in K$ và $z, z' \in L$, thì $(1 - t)(y + z) + t(y' + z')$ là tổng của một điểm của $K$ và một điểm của $L$. Vậy $K + L$ là một vật thể lồi, và $\lambda K$ cũng vậy. Hình cầu $B(x, r)$ là $x + rB$, và $K + rB$ là tập các điểm cách $K$ không quá $r$.

::: definition def:cbod-width (Bề rộng và bề rộng trung bình) {lean="none: Mathlib không có bề rộng của vật thể lồi"}
Cho $u$ là một vectơ đơn vị. **Bề rộng của vật thể lồi** $K$ theo hướng $u$ là $w_K(u) = h_K(u) + h_K(-u)$. **Bề rộng trung bình** của $K$ là giá trị trung bình của $w_K$ trên mặt cầu,
$$ w(K) = \frac{1}{\omega_n} \int_{S^{n-1}} w_K \, d\sigma = \frac{2}{\omega_n} \int_{S^{n-1}} h_K \, d\sigma , $$ {#eq:cbod-mean-width}
với độ đo mặt $\sigma$ của @def:cvar-surface-measure.
:::

Dạng thứ hai trong @eq:cbod-mean-width đúng vì $u \mapsto -u$ giữ nguyên $\sigma$. Một hình cầu bán kính $r$ có bề rộng $2r$ theo mọi hướng, nên bề rộng trung bình của nó là $2r$. Trong mặt phẳng, $\omega_2 = 2\pi$, và ta viết $h_K(\theta)$ cho $h_K(\cos\theta, \sin\theta)$. Khi đó $w(K) = \frac{1}{\pi} \int_0^{2\pi} h_K(\theta) \, d\theta$, và @sec:cbod-width chứng minh rằng đây là chu vi của $K$ chia cho $\pi$.

## Hàm tựa của một số vật thể

::: example ex:cbod-support-examples (Sáu hàm tựa)

1. Một điểm: $h_{\{a\}}(x) = \langle a, x \rangle$.
2. Một đoạn thẳng $[-a, a]$: giá trị lớn nhất của $\langle ta, x \rangle$ với $-1 \le t \le 1$ là $|\langle a, x \rangle|$.
3. Hình lập phương $C = [-1, 1]^n$: $\langle y, x \rangle = \sum_i y_i x_i$ lớn nhất khi $y_i$ là dấu của $x_i$, nên $h_C(x) = \sum_i |x_i|$.
4. Đa diện chữ thập (cross-polytope) $O = \operatorname{conv}\{\pm e_1, \dots, \pm e_n\}$: một hàm tuyến tính có cùng giá trị lớn nhất trên một tập hữu hạn và trên bao lồi của tập đó. Vậy $h_O(x) = \max_i |x_i|$.
5. Ellipsoid $E = \{ y : \sum_i y_i^2 / a_i^2 \le 1 \}$ với $a_i > 0$: nó là $AB$ với ma trận chéo $A$ có các phần tử $a_i$, và @prop:cbod-support-rules ở dưới cho $h_E(x) = h_B(Ax) = \big(\sum_i a_i^2 x_i^2\big)^{1/2}$.
6. Nửa hình tròn $D^+ = \{ y \in \mathbb{R}^2 : |y| \le 1, \ y_2 \ge 0 \}$: nếu $u_2 \ge 0$ và $u \ne 0$, thì $u / |u| \in D^+$ cho giá trị lớn nhất $|u|$ của $\langle y, u \rangle$ trên hình tròn. Nếu $u_2 < 0$, thì $\langle y, u \rangle \le y_1 u_1 \le |u_1|$ trên $D^+$, với dấu bằng tại $y = (\pm 1, 0)$. Vậy $h_{D^+}(u) = |u|$ với $u_2 \ge 0$ và $h_{D^+}(u) = |u_1|$ với $u_2 < 0$.
:::

Hình lập phương có bề rộng $w_C(u) = 2 \sum_i |u_i|$, bằng $2$ theo hướng của các trục và bằng $2\sqrt{n}$ theo hướng của các đường chéo.

## Hàm dưới tuyến tính là hàm tựa

::: theorem thm:cbod-support (Hàm dưới tuyến tính là hàm tựa) {lean="none: Mathlib không có hàm tựa của vật thể lồi"}
Một hàm $h : \mathbb{R}^n \to \mathbb{R}$ là hàm tựa của một vật thể lồi khi và chỉ khi nó là hàm dưới tuyến tính. Vật thể này là duy nhất, và nó là
$$ K = \{ x \in \mathbb{R}^n : \langle x, v \rangle \le h(v) \text{ với mọi } v \in \mathbb{R}^n \} . $$ {#eq:cbod-body-of-h}
:::

::: proof
Ở trên ta đã thấy rằng một hàm tựa là hàm dưới tuyến tính. Cho $h$ là hàm dưới tuyến tính, và định nghĩa $K$ bởi @eq:cbod-body-of-h. Một hàm dưới tuyến tính là hàm lồi (@sec:cbod-functions). Theo @thm:cbod-lipschitz nó liên tục, và nó đạt giá trị lớn nhất $M$ trên mặt cầu compact.

Tập $K$ là một giao của các nửa không gian đóng, nên nó đóng và lồi. Với $x \in K$ và $x \ne 0$ ta có $|x| = \langle x, x/|x| \rangle \le h(x/|x|) \le M$. Vậy $K \subseteq MB$, và $K$ bị chặn.

Cố định $u \in \mathbb{R}^n$. Theo @thm:cbod-subgradient có một vectơ $a$ sao cho $h(y) \ge h(u) + \langle a, y - u \rangle$ với mọi $y$. Với $y = 0$, điều này cho $\langle a, u \rangle \ge h(u)$. Với $y = 2u$, nó cho $2h(u) \ge h(u) + \langle a, u \rangle$, nên $\langle a, u \rangle \le h(u)$. Vậy $\langle a, u \rangle = h(u)$, và bất đẳng thức trở thành $h(y) \ge \langle a, y \rangle$ với mọi $y$. Vậy $a \in K$. Do đó $K$ khác rỗng, $K$ là một vật thể lồi, và $h_K(u) \ge \langle a, u \rangle = h(u)$. Định nghĩa của $K$ cho $h_K(u) \le h(u)$, nên $h_K = h$.

Về tính duy nhất, cho $L$ là một vật thể lồi với $h_L = h$. Mỗi điểm $x \in L$ thỏa $\langle x, v \rangle \le h_L(v)$ với mọi $v$, nên $L \subseteq K$. Nếu $x \notin L$, thì theo @thm:cvxh-separation có một siêu phẳng tách ngặt $x$ khỏi $L$. Vậy có một vectơ $v$ với $\langle x, v \rangle > h_L(v)$, và $x \notin K$. Do đó $L = K$.
:::

::: proposition prop:cbod-support-rules (Các quy tắc cho hàm tựa) {lean="none: Mathlib không có hàm tựa của vật thể lồi"}
Cho $K$ và $L$ là các vật thể lồi trong $\mathbb{R}^n$, cho $\lambda \ge 0$, cho $t \in \mathbb{R}^n$, và cho $A$ là một ma trận thực cỡ $m \times n$. Khi đó với mọi $x \in \mathbb{R}^n$ và $z \in \mathbb{R}^m$:

1. $h_{K + L}(x) = h_K(x) + h_L(x)$, $h_{\lambda K}(x) = \lambda h_K(x)$ và $h_{-K}(x) = h_K(-x)$.
2. $h_{K + t}(x) = h_K(x) + \langle t, x \rangle$.
3. $h_{AK}(z) = h_K(A^{\mathsf T} z)$.
4. $K \subseteq L$ khi và chỉ khi $h_K \le h_L$.
5. Nếu $E$ là một không gian con tuyến tính và $K|E$ là hình chiếu trực giao của $K$ lên $E$, thì $h_{K|E}(x) = h_K(x)$ với $x \in E$.
:::

::: proof

1. Với $y \in K$ và $y' \in L$ ta có $\langle y + y', x \rangle \le h_K(x) + h_L(x)$, với dấu bằng khi $y$ và $y'$ là các điểm đạt giá trị lớn nhất. Hai quy tắc kia suy ra từ $\langle \lambda y, x \rangle = \lambda \langle y, x \rangle$ và $\langle -y, x \rangle = \langle y, -x \rangle$.
2. Đây là phần 1 với $L = \{t\}$ và ví dụ thứ nhất của @ex:cbod-support-examples.
3. Tập $AK$ là ảnh của $K$ qua $y \mapsto Ay$, và $\langle Ay, z \rangle = \langle y, A^{\mathsf T} z \rangle$.
4. Nếu $K \subseteq L$, thì giá trị lớn nhất trên $K$ không vượt quá giá trị lớn nhất trên $L$. Nếu $h_K \le h_L$, thì mỗi điểm của $K$ nằm trong vật thể @eq:cbod-body-of-h với $h = h_L$, và theo @thm:cbod-support vật thể này là $L$.
5. Cho $P$ là ma trận của phép chiếu trực giao lên $E$. Khi đó $P^{\mathsf T} = P$ và $Px = x$ với $x \in E$, nên phần 3 cho $h_{K|E}(x) = h_K(Px) = h_K(x)$.
:::

::: corollary cor:cbod-cancellation (Luật giản ước) {lean="none: Mathlib không có hàm tựa của vật thể lồi"}
Cho $K$, $L$ và $M$ là các vật thể lồi. Nếu $K + M \subseteq L + M$, thì $K \subseteq L$. Nói riêng, $K + M = L + M$ kéo theo $K = L$.
:::

::: proof
Theo @prop:cbod-support-rules, $h_K + h_M \le h_L + h_M$. Mọi giá trị đều hữu hạn, nên $h_K \le h_L$, và phần 4 cho $K \subseteq L$.
:::

::: pitfall pit:cbod-cancellation-convex
Luật giản ước cần các tập lồi. Trong $\mathbb{R}$ ta có $\{0, 1\} + [0, 1] = [0, 2] = [0, 1] + [0, 1]$, nhưng $\{0, 1\} \ne [0, 1]$. Chứng minh không còn đúng vì một hàm tựa không xác định một tập không lồi: $\{0, 1\}$ và $[0, 1]$ có cùng một hàm tựa.
:::

## Hai tổng trong mặt phẳng

::: example ex:cbod-square-disc (Một hình vuông cộng một hình tròn)
Cho $Q = [0, 1]^2$ và $r > 0$. Tổng $Q + rB$ là tập các điểm cách $Q$ không quá $r$ (@fig:cbod-sum). Nó là hợp của $Q$, bốn hình chữ nhật cỡ $1 \times r$ trên các cạnh, và bốn phần tư hình tròn bán kính $r$ tại các đỉnh. Các mảnh này chỉ gặp nhau trên biên của chúng, nên
$$ \operatorname{vol}(Q + rB) = 1 + 4r + \pi r^2 . $$ {#eq:cbod-square-disc}
Hàm tựa của nó là $h_Q(u) + r|u|$, với $h_Q(u) = \max(u_1, 0) + \max(u_2, 0)$. Hệ số $4$ của $r$ là chu vi của $Q$.
:::

::: example ex:cbod-triangle-hexagon (Một tam giác cộng ảnh đối xứng của nó)
Cho $T = \operatorname{conv}\{0, e_1, e_2\}$ trong $\mathbb{R}^2$. Mỗi điểm của $T - T = T + (-T)$ là một hiệu $y - y'$ của hai điểm của $T$, và $\langle y - y', x \rangle$ lớn nhất khi $y$ và $y'$ là các đỉnh. Vậy $T - T$ là bao lồi của các hiệu giữa các đỉnh, tức là lục giác có các đỉnh $\pm(1, 0)$, $\pm(0, 1)$ và $\pm(1, -1)$. Sáu cạnh của nó là ba cạnh của $T$ và ba cạnh của $-T$, mỗi cạnh một lần, theo thứ tự của các hướng của chúng. Lục giác có diện tích $3$, gấp $6$ lần diện tích $1/2$ của $T$.
:::

::: figure fig:cbod-sum {fig=g26-cbod-sum width=0.95}
Trái: hình vuông đơn vị $Q$, một ảnh tịnh tiến của hình tròn $rB$ với $r = 0.3$, và tổng $Q + rB$, một hình vuông bo tròn ở các đỉnh, có diện tích $1 + 4r + \pi r^2$. Phải: tam giác $T$, ảnh đối xứng $-T$ của nó và lục giác $T - T$. Mỗi cạnh của lục giác song song với một cạnh của $T$ hoặc của $-T$ và có cùng độ dài với cạnh đó.
:::

Với hai đa giác lồi, các cạnh của tổng đến từ các cạnh của các số hạng theo cách này. @cor:cbod-face-sum cho lý do: mặt của $K + L$ theo một hướng là tổng của các mặt của $K$ và $L$ theo hướng đó. Hàm `Sum` trong `examples/G26/support/support.go` cộng hai đa giác theo quy tắc này. Các kiểm thử của nó kiểm tra diện tích $3$ của lục giác và diện tích @eq:cbod-square-disc, với các đa giác có nhiều cạnh thay cho hình tròn.

::: check chk:cbod-support

1. Tìm $h_C(u)$ với hình vuông $C = [-1, 1]^2$ và $u = (3/5, 4/5)$.
2. Hàm $h(x) = |x_1| + 2|x_2|$ là hàm tựa của vật thể nào?
3. Tìm các bề rộng của nửa hình tròn $D^+$ theo các hướng $e_1$ và $e_2$.
:::
