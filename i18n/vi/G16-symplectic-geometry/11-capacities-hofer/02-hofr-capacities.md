---
title: "Các dung lượng symplectic"
source: content/G16-symplectic-geometry/11-capacities-hofer/02-hofr-capacities.md
source_hash: "e8deac1d"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa các dung lượng trên các tập con của $\mathbb{R}^{2n}$. Nó chứng tỏ rằng chúng tồn tại chính là nhờ định lý của Gromov, rằng hai trong số chúng chặn mọi dung lượng khác, và rằng tất cả chúng bằng nhau trên các ellipsoid.

## Định nghĩa

Các ánh xạ symplectic trong mục này được xác định trên các tập mở, còn các tập mà ta đo là tùy ý. Vì vậy trước hết ta nói thế nào là một tập đặt vừa vào một tập khác.

::: definition def:hofr-embeds (Phép nhúng symplectic của một tập) {lean="none: Mathlib has no symplectic embeddings"}
Cho $A, B \subseteq \mathbb{R}^{2n}$. Tập $A$ *nhúng symplectic được* vào $B$ nếu có một tập mở $U \supseteq A$ và một phép nhúng symplectic $\varphi \colon U \to \mathbb{R}^{2n}$, như trong @def:nsqz-embedding, với $\varphi(A) \subseteq B$.
:::

Nếu $A \subseteq B$, thì $A$ nhúng được vào $B$ bằng ánh xạ đồng nhất của $\mathbb{R}^{2n}$. Quan hệ này có tính bắc cầu. Cho $\varphi \colon U \to \mathbb{R}^{2n}$ đặt $A$ vào $B$, và cho $\psi \colon V \to \mathbb{R}^{2n}$ đặt $B$ vào $C$. Khi đó $\psi \circ \varphi$ xác định trên tập mở $U \cap \varphi^{-1}(V)$, tập này chứa $A$, và ánh xạ hợp này là đơn ánh và symplectic. Với một tập mở $A$ ta có thể lấy $U = A$.

::: definition def:hofr-capacity (Dung lượng symplectic) {lean="none: Mathlib has no symplectic embeddings"}
Một **dung lượng symplectic** trên $\mathbb{R}^{2n}$ là một ánh xạ $c$ từ các tập con của $\mathbb{R}^{2n}$ vào $[0, \infty]$ với ba tính chất sau.

1. *Đơn điệu.* Nếu $A$ nhúng symplectic được vào $B$, thì $c(A) \le c(B)$.
2. *Bảo giác.* $c(\lambda A) = \lambda^2c(A)$ với mỗi $\lambda > 0$.
3. *Chuẩn hóa.* $c(B^{2n}(1)) = c(Z(1)) = \pi$.
:::

Hai tập mà một phép nhúng symplectic biến tập này thành tập kia thì nhúng được vào nhau, nên chúng có cùng dung lượng. Các phép tịnh tiến và các ánh xạ symplectic tuyến tính là các phép nhúng symplectic của $\mathbb{R}^{2n}$, nên chúng giữ nguyên mỗi dung lượng. Theo quy tắc thứ hai $c(B^{2n}(r)) = c(Z(r)) = \pi r^2$. Vậy một dung lượng đo một tập bằng diện tích của một đĩa.

## Dung lượng nhỏ nhất và dung lượng lớn nhất

::: definition def:hofr-gromov-width (Bề rộng Gromov và dung lượng trụ) {lean="none: Mathlib has no symplectic embeddings"}
Với $A \subseteq \mathbb{R}^{2n}$, **bề rộng Gromov** (Gromov width) và *dung lượng trụ* (cylindrical capacity) là
$$ w_G(A) = \sup\{ \pi r^2 : B^{2n}(r) \text{ nhúng được vào } A \} , \qquad c_Z(A) = \inf\{ \pi R^2 : A \text{ nhúng được vào } Z(R) \} , $$ {#eq:hofr-width}
với $\sup \emptyset = 0$ và $\inf \emptyset = \infty$.
:::

Cùng công thức đó định nghĩa bề rộng Gromov của một đa tạp symplectic $(M, \omega)$ có số chiều $2n$, với các phép nhúng $B^{2n}(r) \to M$ của @def:nsqz-embedding. Đây là hình cầu lớn nhất trong $M$ mà Chương 7 đã hỏi đến.

::: proposition prop:hofr-equivalent (Các dung lượng tồn tại) {lean="none: Mathlib has no symplectic embeddings"}
Bề rộng Gromov và dung lượng trụ là các dung lượng symplectic trên $\mathbb{R}^{2n}$. Ngược lại, nếu có một dung lượng symplectic nào đó trên $\mathbb{R}^{2n}$, thì @thm:nsqz-gromov đúng trong $\mathbb{R}^{2n}$.
:::

::: proof
*Đơn điệu.* Cho $A$ nhúng được vào $B$. Nếu $B^{2n}(r)$ nhúng được vào $A$, thì nó nhúng được vào $B$, vì quan hệ này có tính bắc cầu. Vậy $w_G(A) \le w_G(B)$. Nếu $B$ nhúng được vào $Z(R)$, thì $A$ nhúng được vào $Z(R)$. Vậy $c_Z(A) \le c_Z(B)$.

*Bảo giác.* Cho $\lambda > 0$ và cho $\varphi \colon U \to \mathbb{R}^{2n}$ là một phép nhúng symplectic. Khi đó $\varphi_\lambda(z) = \lambda\varphi(z/\lambda)$ là một phép nhúng symplectic của $\lambda U$, vì $\omega_0$ được nhân với $\lambda^{-2}$ rồi với $\lambda^2$. Nếu $\varphi$ đặt $B^{2n}(r)$ vào $A$, thì $\varphi_\lambda$ đặt $B^{2n}(\lambda r)$ vào $\lambda A$. Nếu $\varphi$ đặt $A$ vào $Z(R)$, thì $\varphi_\lambda$ đặt $\lambda A$ vào $Z(\lambda R)$. Với $1/\lambda$ thay cho $\lambda$, điều này cho các bất đẳng thức ngược lại.

*Chuẩn hóa.* Hình cầu $B^{2n}(1)$ nằm trong chính nó và trong $Z(1)$, nên $w_G(Z(1)) \ge w_G(B^{2n}(1)) \ge \pi$. Nếu $B^{2n}(r)$ nhúng được vào $Z(1)$, thì $r \le 1$ theo @thm:nsqz-gromov. Vậy $w_G(Z(1)) \le \pi$. Tương tự $c_Z(B^{2n}(1)) \le c_Z(Z(1)) \le \pi$, và nếu $B^{2n}(1)$ nhúng được vào $Z(R)$, thì $1 \le R$ theo @thm:nsqz-gromov. Vậy $c_Z(B^{2n}(1)) \ge \pi$.

*Ngược lại.* Cho $c$ là một dung lượng, và cho $B^{2n}(r)$ nhúng được vào $Z(R)$. Khi đó $\pi r^2 = c(B^{2n}(r)) \le c(Z(R)) = \pi R^2$, vậy $r \le R$.
:::

Vậy sự tồn tại của các dung lượng và định lý không nén được là cùng một phát biểu. Các quy tắc của một dung lượng chỉ cần định lý này cho phần chuẩn hóa. Nếu không có nó, bề rộng Gromov có thể cho hình cầu giá trị $\pi$ và cho hình trụ một giá trị lớn hơn.

::: proposition prop:hofr-extremal (Hai dung lượng cực biên) {lean="none: Mathlib has no symplectic embeddings"}
Cho $c$ là một dung lượng symplectic trên $\mathbb{R}^{2n}$. Khi đó $w_G(A) \le c(A) \le c_Z(A)$ với mỗi $A \subseteq \mathbb{R}^{2n}$.
:::

::: proof
Nếu $B^{2n}(r)$ nhúng được vào $A$, thì $\pi r^2 = c(B^{2n}(r)) \le c(A)$. Cận trên đúng theo các $r$ này cho $w_G(A) \le c(A)$, kể cả khi không có $r$ nào như vậy. Nếu $A$ nhúng được vào $Z(R)$, thì $c(A) \le c(Z(R)) = \pi R^2$. Cận dưới đúng theo các $R$ này cho $c(A) \le c_Z(A)$, kể cả khi không có $R$ nào như vậy.
:::

## Ellipsoid và đa đĩa

Với $a_1, \dots, a_n > 0$, cho $E(a_1, \dots, a_n)$ là ellipsoid của @eq:slin-ellipsoid, và cho
$$ P(a_1, \dots, a_n) = \{ z \in \mathbb{C}^n : \pi|z_j|^2 < a_j \text{ với } j = 1, \dots, n \} $$ {#eq:hofr-polydisc}
là *đa đĩa*, tức là tích của các đĩa có diện tích $a_j$.

::: proposition prop:hofr-ellipsoid (Dung lượng của các ellipsoid) {lean="none: Mathlib has no symplectic embeddings"}
Cho $c$ là một dung lượng symplectic trên $\mathbb{R}^{2n}$, và cho $a_1, \dots, a_n > 0$ với số nhỏ nhất là $a_k$. Khi đó $c$ có giá trị $a_k$ trên $E(a_1, \dots, a_n)$, trên $P(a_1, \dots, a_n)$ và trên các bao đóng của chúng.
:::

::: proof
Cho $\pi r^2 = a_k$. Với $z \in B^{2n}(r)$ ta có $\sum_j \pi|z_j|^2/a_j \le \pi|z|^2/a_k < 1$. Vậy
$$ B^{2n}(r) \subseteq E(a) \subseteq P(a) \subseteq \{ \pi|z_k|^2 < a_k \} . $$ {#eq:hofr-ellipsoid-chain}
Tập cuối cùng là ảnh của $Z(r)$ dưới ánh xạ symplectic tuyến tính đổi chỗ hai cặp $(q_1, p_1)$ và $(q_k, p_k)$. Theo quy tắc đơn điệu $a_k = c(B^{2n}(r)) \le c(E(a)) \le c(P(a)) \le c(Z(r)) = a_k$.

Với các bao đóng, cho $\delta > 0$. Khi đó $E(a) \subseteq \overline{E(a)} \subseteq E((1 + \delta)a)$, và điều tương tự đúng với $P$. Vậy $a_k \le c(\overline{E(a)}) \le (1 + \delta)a_k$ theo phần thứ nhất. Cho $\delta \to 0$.
:::

::: corollary cor:hofr-ellipsoid-width (Mọi dung lượng bằng nhau trên các ellipsoid) {lean="none: rests on the theorem of Williamson"}
Cho $Q$ là một dạng toàn phương xác định dương trên $\mathbb{R}^{2n}$, cho $v \in \mathbb{R}^{2n}$, và cho $E = \{ Q(z - v) < 1 \}$. Cho $r_1$ là số nhỏ nhất trong các số mà @thm:slin-williamson cho với $Q$. Khi đó $c(E) = \pi r_1^2 = w_L(E)$ với mỗi dung lượng symplectic $c$.
:::

::: proof
Cho $P \in \operatorname{Sp}(2n)$ là ma trận của @thm:slin-williamson. Ánh xạ symplectic $z \mapsto P^{-1}(z - v)$ biến $E$ thành $\{ Q(Pz) < 1 \} = E(\pi r_1^2, \dots, \pi r_n^2)$. Vậy $c(E) = \pi r_1^2$ theo @prop:hofr-ellipsoid. Theo @thm:slin-width-ellipsoid ta cũng có $w_L(E) = \pi r_1^2$.
:::

Vậy trên các ellipsoid, bề rộng tuyến tính của Chương 1 là giá trị của mọi dung lượng. Điều này trả lời câu hỏi của @sec:hofr-opening. Với ellipsoid $E(a, b)$ trong đó $a \le b$, giá trị chung là $a$, và theo @sec:cntc-weinstein đây cũng là chu kỳ ngắn nhất của một quỹ đạo Reeb đóng trên biên của nó. @sec:hofr-hofer-zehnder giải thích sự trùng hợp này bằng một dung lượng được dựng từ các quỹ đạo đóng.

::: example ex:hofr-ellipsoid-2-12 (Một ellipsoid trong một hình cầu)
Cho $E = E(2, 12) \subset \mathbb{R}^4$. Mỗi dung lượng cho $c(E) = 2$. Giả sử $E$ nhúng được vào $B^4(r)$. Thể tích của $E(a, b)$ là $ab/2$, nên thể tích cho $(\pi r^2)^2 \ge 24$, tức là $\pi r^2 \ge 4.899$. Các dung lượng chỉ cho $\pi r^2 \ge 2$. Quan hệ bao hàm $E \subseteq B^4(r)$ đúng khi và chỉ khi $\pi r^2 \ge 12$. @sec:hofr-staircase cho thấy cận dưới đúng của $\pi r^2$ trên các hình cầu mà $E$ nhúng được vào là $5$. Vậy với câu hỏi này thể tích tốt hơn mọi dung lượng, và cả thể tích lẫn các dung lượng đều không cho câu trả lời.
:::

@fig:hofr-ellipsoid vẽ các tập này theo hai diện tích $u_j = \pi|z_j|^2$. Trong hình này một ellipsoid là một tam giác, một đa đĩa là một hình chữ nhật, và dung lượng của cả hai là cạnh ngắn hơn.

::: figure fig:hofr-ellipsoid {fig=g16-hofr-ellipsoid width=0.95}
Các tập của $\mathbb{R}^4$ được vẽ theo các diện tích $u_1 = \pi|z_1|^2$ và $u_2 = \pi|z_2|^2$. (a) Ellipsoid $E(2, 12)$, hình cầu $B^4(r)$ với $\pi r^2 = 2$ ở bên trong nó, nét đứt, và hình trụ $\{ u_1 < 2 \}$ bao quanh nó, màu xám. (b) Đa đĩa $P(1, 1)$, hình cầu với $\pi r^2 = 1$ ở bên trong nó, nét đứt, và hình cầu với $\pi r^2 = 2$ bao quanh nó.
:::

::: check chk:hofr-capacities
1. Tính $w_G$ và $c_Z$ của đa đĩa $P(3, 5, 2)$ trong $\mathbb{R}^6$.
2. Chứng tỏ rằng $c(\{ 0 \}) = 0$ với mỗi dung lượng $c$.
3. Cho $c$ là một dung lượng trên $\mathbb{R}^4$. Tìm $c(\{ \pi|z_1|^2 + \frac14\pi|z_2|^2 < 3 \})$.
:::
