---
title: "Lời giải"
source: content/A14-lattices-universal-algebra/08-malcev-conditions/solutions.md
source_hash: "75b816d4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mlc-opening

1. $d = a - b + c$.
2. Không: $2 \mathrel{\theta} b$ buộc $b = 2$, và $2$ và $0$ nằm trong hai lớp khác nhau của $\varphi$. Có: $2 \mathrel{\varphi} 1 \mathrel{\theta} 0$.
:::

::: answer chk:mlc-permuting

1. Cả hai đều là $\varphi$. Từ $a \mathrel{\theta} a \mathrel{\varphi} c$ ta có $\varphi \subseteq \theta \circ \varphi$, và $\theta \circ \varphi \subseteq \varphi \circ \varphi = \varphi$. Lập luận tương tự cũng đúng với $\varphi \circ \theta$.
2. $\theta \vee \varphi = \nabla$, vì $0 \mathrel{\theta} 1 \mathrel{\varphi} 2$. Nó không bằng $\theta \circ \varphi$, vì $(2, 0) \notin \theta \circ \varphi$ theo @chk:mlc-opening (2).
:::

::: answer chk:mlc-malcev

1. Chỉ với các đa tạp thỏa mãn $x \approx y$; các thành viên của chúng có nhiều nhất một phần tử. Thật vậy, $p = x$ cho $p(x, x, y) = x$, và giá trị này phải là $y$. Ngược lại, trong một đa tạp như vậy, $x$ là một hạng thức Mal'cev, vì ở đó $x \approx y$.
2. $d = a - b + c = 7$. Thật vậy, $7 - 1 = 6$ và $11 - 7 = 4$.
:::

::: answer chk:mlc-n-permutable

1. Ta có $(a, c) \in \theta \circ_3 \varphi$ khi $a \mathrel{\theta} a_1 \mathrel{\varphi} a_2 \mathrel{\theta} c$ với ít nhất một cặp $a_1, a_2$. Ta có $(a, c) \in \varphi \circ_3 \theta$ khi $a \mathrel{\varphi} a_1 \mathrel{\theta} a_2 \mathrel{\varphi} c$ với ít nhất một cặp $a_1, a_2$.
2. Với $p_0 = x$ và $p_3 = z$: $p_0(x, x, y) = x = xy^{-1}y = p_1(x, y, y)$, sau đó $p_1(x, x, y) = xx^{-1}y = y = p_2(x, y, y)$, và $p_2(x, x, y) = y = p_3(x, y, y)$.
:::

::: answer chk:mlc-conditions

1. $r = 1$, $n_1 = 3$ và $k = 2$, với $\Sigma = \{ f_1(x_1, x_1, x_2) \approx x_2, \ f_1(x_1, x_2, x_2) \approx x_1 \}$.
2. Giả sử $\mathsf{V}(A)$ có tương đẳng giao hoán. Theo @thm:mlc-malcev, nó có một hạng thức Mal'cev $p$, và $p^A$ bảo toàn thứ tự. Ta có $(b, a, a) \leq (b, b, a)$ tại mỗi vị trí, nên $b = p^A(b, a, a) \leq p^A(b, b, a) = a$. Điều này mâu thuẫn với $a < b$.
:::

::: answer chk:mlc-modular

1. Chỉ các đa tạp thỏa mãn $x \approx u$. Với $n = 1$, đồng nhất thức với $i = 0$ có dạng $x \approx m_0(x, x, u, u) \approx m_1(x, x, u, u) \approx u$. Ngược lại, trong một đa tạp như vậy, $m_0 = x$ và $m_1 = u$ là các hạng thức Day.
2. Nếu $b = d$, thì $a \mathrel{\theta} b = d \mathrel{\theta} c$, nên $a \mathrel{\theta} c$. Cùng với $a \mathrel{\varphi} c$, điều này cho $(a, c) \in \theta \wedge \varphi \subseteq \psi$.
:::

::: answer chk:mlc-abelian

1. Cho $B$ là một đại số con của một đại số abel $A$. Theo @prop:hsp-term-preserved (4), mỗi $t^B$ là thu hẹp của $t^A$. Vậy @eq:mlc-term-condition cho các phần tử của $B$ là một trường hợp riêng của điều kiện cho $A$.
2. Không. Bằng quy nạp theo hạng thức, mỗi phép toán hạng thức của $(\mathbb{Z}/3, x - y + z)$ có dạng $k_1 x_1 + \dots + k_n x_n$ với $k_1 + \dots + k_n \equiv 1 \pmod 3$. Với $x + y$, tổng này là $2$.
:::

::: answer chk:mlc-next

1. Có, với mỗi $n \geq 2$. Đa tạp này có tương đẳng giao hoán (@ex:mlc-boolean), và @exr:mlc-n-plus-one đi từ $n$ đến $n + 1$.
2. Đa tạp các dàn (@sec:mlc-modular).
:::

::: solution exr:mlc-ideals
Nếu $a - b \in I$ và $b - c \in J$, thì $a - c = (a - b) + (b - c) \in I + J$. Ngược lại, cho $a - c = i + j$ với $i \in I$ và $j \in J$. Đặt $b = a - i$. Khi đó $a - b = i \in I$ và $b - c = j \in J$. Vậy $\theta_I \circ \theta_J = \theta_{I+J}$. Vì $I + J = J + I$, điều tương tự cũng đúng với $\theta_J \circ \theta_I$. Theo @prop:mlc-join, $\theta_I \vee \theta_J = \theta_I \circ \theta_J = \theta_{I+J}$.
:::

::: solution exr:mlc-unary
Cho $\theta \in \operatorname{Con} A$. Áp dụng $\lambda$ nhiều lần, ta được $a + k \mathrel{\theta} b + k$ với mọi $k$ khi $a \mathrel{\theta} b$. Vậy $a \mathrel{\theta} b$ khi và chỉ khi $a - b \mathrel{\theta} 0$. Cho $H$ là lớp $\theta$ chứa $0$. Nếu $a, b \in H$, thì $a + b \mathrel{\theta} 0 + b = b \mathrel{\theta} 0$, và $0 = a - a \mathrel{\theta} -a$. Vậy $H$ là một nhóm con, và $\theta$ là tương đẳng của nhóm $\mathbb{Z}/n$ nhận $H$ làm lớp chứa $0$ (@exr:alc-group-class). Ngược lại, mỗi tương đẳng của nhóm đều tương thích với $a \mapsto a + 1$. Vậy $\operatorname{Con} A$ là dàn tương đẳng của nhóm $\mathbb{Z}/n$, và các thành viên của dàn này giao hoán với nhau theo @ex:mlc-groups-rings.

Bằng quy nạp theo hạng thức, một hạng thức theo $x, y, z$ là một biến mà $\lambda$ được áp dụng lên nó đúng $k$ lần. Giả sử $p^A$ là một phép toán Mal'cev. Nếu $p^A = \lambda^k(x)$, thì $p^A(0, 0, y) = k$ với mọi $y$, nhưng giá trị này phải là $y$. Nếu $p^A$ là $\lambda^k(y)$ hoặc $\lambda^k(z)$, thì $p^A(x, 0, 0) = k$ với mọi $x$, nhưng giá trị này phải là $x$. Vì $n \geq 2$, cả hai trường hợp đều không xảy ra. Một hạng thức Mal'cev của $\mathsf{V}(A)$ sẽ cho một phép toán hạng thức Mal'cev của $A$, nên $\mathsf{V}(A)$ không có tương đẳng giao hoán theo @thm:mlc-malcev.
:::

::: solution exr:mlc-n5
Cho $\theta \subseteq \varphi$. Như trong @chk:mlc-permuting (1), $\theta \circ \varphi = \varphi = \varphi \circ \theta$.

Theo @ex:alc-n5-congruences, $\operatorname{Con} N_5 = \{\Delta, \alpha, \beta, \gamma, \nabla\}$ với $\alpha \subseteq \beta$ và $\alpha \subseteq \gamma$. Chỉ có $\beta$ và $\gamma$ là không so sánh được. Mỗi lớp của $\beta$ có phần chung với mỗi lớp của $\gamma$. Lớp $\{0, a, b\}$ có phần chung với $\{0, c\}$ là $0$ và có phần chung với $\{a, b, 1\}$ là $\{a, b\}$, còn $\{c, 1\}$ có phần chung với hai lớp đó là $c$ và $1$. Vậy với mọi $u, w$ có một $v$ với $u \mathrel{\beta} v \mathrel{\gamma} w$, và cũng có một $v'$ với $u \mathrel{\gamma} v' \mathrel{\beta} w$. Do đó $\beta \circ \gamma = \nabla = \gamma \circ \beta$.

Dàn con $\{0, a, 1\}$ là một xích có ba phần tử, và không phải mọi tương đẳng của nó đều giao hoán với nhau (@ex:mlc-chain-three). Dàn con này nằm trong $\mathsf{S}(N_5) \subseteq \mathsf{V}(N_5)$.
:::

::: solution exr:mlc-partitions
Cho $\alpha_1 = \{1, 2\}\{3\}$ và $\alpha_2 = \{1, 3\}\{2\}$. Khi đó $2 \mathrel{\alpha_1} 1 \mathrel{\alpha_2} 3$, nên $(2, 3) \in \alpha_1 \circ \alpha_2$. Một đường đi $2 \mathrel{\alpha_2} v \mathrel{\alpha_1} 3$ cần $v = 2$, vì $\{2\}$ là một lớp của $\alpha_2$. Nhưng $(2, 3) \notin \alpha_1$. Với một đại số không có phép toán nào, mỗi quan hệ tương đương là một tương đẳng. Vậy tập $\{1, 2, 3\}$ là một thành viên của đa tạp các tập và không có tương đẳng giao hoán.
:::

::: solution exr:mlc-semilattice
Cho $\theta = \{0, 1\}\{2\}$ và $\varphi = \{0\}\{1, 2\}$. Mỗi quan hệ đó là hạt nhân của một toàn ánh lên $(\{0, 1\}, \min)$ bảo toàn thứ tự, và một ánh xạ như vậy bảo toàn $\min$. Như trong @ex:mlc-chain-three, $(0, 2) \in \theta \circ \varphi$ và $(0, 2) \notin \varphi \circ \theta$.

Giả sử đa tạp các nửa dàn là $n$-giao hoán. Lấy các hạng thức $p_0, \dots, p_n$ như trong @thm:mlc-hagemann-mitschke, và xét chúng trong $S = (\{0, 1\}, \min)$, là một nửa dàn. Bằng quy nạp theo hạng thức, mỗi phép toán hạng thức của $S$ bảo toàn thứ tự. Ta chứng minh $p_i(1, 1, 0) = 1$ bằng quy nạp theo $i$. Với $i = 0$, $p_0 = x$. Nếu $p_i(1, 1, 0) = 1$, thì @eq:mlc-hm với $x = 1$ và $y = 0$ cho $p_{i+1}(1, 0, 0) = p_i(1, 1, 0) = 1$. Vậy $p_{i+1}(1, 1, 0) \geq p_{i+1}(1, 0, 0) = 1$. Với $i = n$, điều này mâu thuẫn với $p_n(1, 1, 0) = 0$, vì $p_n = z$. Kearnes và Kiss phát biểu sự kiện này [@kearneskiss2013, p. 166].
:::

::: solution exr:mlc-finite-quasigroup
Với $a \in Q$, đặt $L_a(y) = a \cdot y$. Các luật $a \backslash (a \cdot y) = y$ và $a \cdot (a \backslash y) = y$ cho thấy $L_a$ là một hoán vị của $Q$, có nghịch đảo $y \mapsto a \backslash y$. Các hoán vị của $Q$ lập thành một nhóm cấp $N!$, nên $L_a^{N!}$ là ánh xạ đồng nhất theo định lý Lagrange. Vậy $a \backslash b = L_a^{-1}(b) = L_a^{N! - 1}(b)$. Tương tự, $R_a(y) = y \cdot a$ có nghịch đảo $y \mapsto y / a$, nên $b / a = (\cdots ((b \cdot a) \cdot a) \cdots ) \cdot a$, với $N! - 1$ bản sao của $a$.

Thay các hạng thức này cho $\backslash$ và $/$ vào hạng thức $p$ của @prop:mlc-quasigroup. Bằng quy nạp theo hạng thức, kết quả là một hạng thức $q$ có ký hiệu phép toán duy nhất là $\cdot$, với $q^{(Q, \cdot)} = p^Q$. Đây là một phép toán Mal'cev. Freese và McKenzie đưa ra bài tập này [@freesemckenzie1987, Exercise 1, p. 19].
:::

::: solution exr:mlc-compatible
Cho $p$ là một hạng thức sao cho $p^A$ là một phép toán Mal'cev. Một tập con đóng của $A^2$ đóng đối với $p^{A^2}$, và phép toán này tác động trên từng tọa độ theo @prop:hsp-term-preserved (3) và (4). Cho $(a, b) \in R$. Vì $(a, a), (b, b) \in R$,
$$ \bigl( p^A(a, a, b), \ p^A(a, b, b) \bigr) = (b, a) \in R . $$
Cho $(a, b), (b, c) \in R$. Vì $(b, b) \in R$,
$$ \bigl( p^A(a, b, b), \ p^A(b, b, c) \bigr) = (a, c) \in R . $$
Vậy $R$ có tính phản xạ, đối xứng và bắc cầu. Nó tương thích với các phép toán, vì nó là một tập con đóng của $A^2$. Vậy $R \in \operatorname{Con} A$.
:::

::: solution exr:mlc-boolean-four
Một phép toán Mal'cev $f$ có $f(a, a, b) = b$ và $f(a, b, b) = a$. Điều này xác định $f$ tại sáu điểm $000, 001, 110, 111, 011, 100$, với các giá trị $0, 1, 0, 1, 0, 1$. Hai điểm $010$ và $101$ có $x \neq y$ và $y \neq z$, nên các giá trị tại đó là tùy ý. Ta được bốn phép toán.

Một hội của các giao của các chữ $x, y, z$ và các phần bù của chúng nhận giá trị $1$ tại đúng những điểm mà một trong các giao đó mô tả. Đặt $q = (x' \wedge y' \wedge z) \vee (x \wedge y' \wedge z') \vee (x \wedge y \wedge z)$, có giá trị đúng tại $001$, $100$ và $111$. Khi đó bốn phép toán là $q$, $q \vee (x \wedge y' \wedge z)$, $q \vee (x' \wedge y \wedge z')$, và $q \vee (x \wedge y' \wedge z) \vee (x' \wedge y \wedge z')$. Hạng thức của @ex:mlc-boolean là phép toán thứ hai, theo bảng của nó: nó nhận giá trị $1$ tại $101$ và $0$ tại $010$.
:::

::: solution exr:mlc-latin-squares
Chương trình trong `examples/A14/malcev` làm việc này. Một hình vuông Latinh cấp $3$ có hàng đầu là một trong $6$ hoán vị của $0, 1, 2$. Trong hàng thứ hai, không có ô nào bằng ô ngay trên nó, nên hàng này là một trong $2$ phép dịch vòng của hàng đầu. Khi đó hàng thứ ba được xác định. Vậy có $6 \cdot 2 = 12$ hình vuông Latinh, và chương trình tìm được cùng số đó.

Với mỗi hình vuông, chương trình tính các phép toán hạng thức ba ngôi như là đại số con của $A^{A^3}$ sinh bởi các phép chiếu (@prop:hsp-locally-finite). Trong mỗi trường hợp, nó tìm được một phép toán Mal'cev trong số đó, như @exr:mlc-finite-quasigroup dự đoán.
:::

::: solution exr:mlc-n-plus-one
Tích quan hệ có tính kết hợp, và $\theta \circ \theta = \theta$. Tích $\theta \circ_{n+1} \varphi$ có thừa số $\theta$, theo sau là $\varphi \circ_n \theta$. Vậy
$$ \theta \circ_{n+1} \varphi = \theta \circ (\varphi \circ_n \theta) = \theta \circ (\theta \circ_n \varphi) = \theta \circ_n \varphi . $$
Tương tự, $\varphi \circ_{n+1} \theta = \varphi \circ_n \theta$. Hai tích này bằng nhau, nên $A$ là $(n+1)$-giao hoán. Bằng quy nạp, $\theta \circ_k \varphi = \theta \circ_n \varphi$ với mọi $k \geq n$. Ngoài ra $\theta \circ_k \varphi \subseteq \theta \circ_{k+1} \varphi$ với mọi $k$: hãy lặp lại điểm cuối của một đường đi. Vậy hợp của mọi $\theta \circ_k \varphi$ là $\theta \circ_n \varphi$, và hợp này là $\theta \vee \varphi$ theo @sec:mlc-n-permutable.

Cho $p_0, \dots, p_n$ thỏa mãn @eq:mlc-hm. Đặt $q_i = p_i$ với $i \leq n$ và $q_{n+1} = z$. Với $i < n$, các đồng nhất thức là các đồng nhất thức của các $p_i$. Với $i = n$, $q_n(x, x, y) = y = q_{n+1}(x, y, y)$, vì $p_n = z$.
:::

::: solution exr:mlc-implication
Theo @ex:mlc-implication, bốn vế là $p_1(x, y, y) = x$, $p_1(x, x, y) = p_2(x, y, y) = x \vee y$ và $p_2(x, x, y) = y$. Tính trực tiếp với $a \to b = a' \vee b$, ta được:

| $x y$ | $p_1(x, y, y)$ | $p_1(x, x, y)$ | $p_2(x, y, y)$ | $p_2(x, x, y)$ |
|---|---|---|---|---|
| $00$ | $0$ | $0$ | $0$ | $0$ |
| $01$ | $0$ | $1$ | $1$ | $1$ |
| $10$ | $1$ | $1$ | $1$ | $0$ |
| $11$ | $1$ | $1$ | $1$ | $1$ |

Vậy $x \approx p_1(x, y, y)$, $p_1(x, x, y) \approx p_2(x, y, y)$ và $p_2(x, x, y) \approx y$ đều đúng.

Trong $(\mathbf{2}_\to)^2$, ta có $a_1 \to a_2 = a_2$, $a_2 \to a_1 = a_1$, $a_i \to a_i = a_3$, $v \to a_3 = a_3$ và $a_3 \to v = v$. Vậy $B = \{a_1, a_2, a_3\}$ là một tập con đóng. Cho $\theta$ và $\varphi$ là các hạt nhân của hai phép chiếu, thu hẹp trên $B$. Các lớp của chúng là $\{a_1, a_3\}, \{a_2\}$ và $\{a_2, a_3\}, \{a_1\}$. Khi đó $a_1 \mathrel{\theta} a_3 \mathrel{\varphi} a_2$. Một đường đi $a_1 \mathrel{\varphi} v \mathrel{\theta} a_2$ cần $v = a_1$, nhưng $(a_1, a_2) \notin \theta$. Vậy $B \in \mathsf{V}(\mathbf{2}_\to)$ không có tương đẳng giao hoán, trong khi $\mathsf{V}(\mathbf{2}_\to)$ là $3$-giao hoán theo @thm:mlc-hagemann-mitschke.
:::

::: solution exr:mlc-reflexive
($\Rightarrow$) Theo @thm:mlc-malcev, $\mathcal{V}$ có một hạng thức Mal'cev $p$, nên $p^A$ là một phép toán Mal'cev trên mỗi $A \in \mathcal{V}$. Theo @exr:mlc-compatible, mỗi tập con đóng như vậy là một tương đẳng, nên nó có tính đối xứng.

($\Leftarrow$) Cho $F = F_{\mathcal{V}}(\{x, y\})$; đại số này nằm trong $\mathcal{V}$ (@thm:hsp-free-universal (1)). Cho $R$ là tập con đóng của $F^2$ sinh bởi $(\bar{x}, \bar{x})$, $(\bar{x}, \bar{y})$ và $(\bar{y}, \bar{y})$. Mỗi phần tử của $F$ là $\bar{t} = t^F(\bar{x}, \bar{y})$ với một hạng thức $t$ nào đó theo $x, y$. Theo @prop:hsp-term-preserved (3), $(\bar{t}, \bar{t}) = t^{F^2}((\bar{x}, \bar{x}), (\bar{y}, \bar{y})) \in R$. Vậy $R$ chứa mọi cặp $(a, a)$, và theo giả thiết, nó có tính đối xứng. Do đó $(\bar{y}, \bar{x}) \in R$.

Theo @prop:hsp-term-preserved (5), $(\bar{y}, \bar{x}) = h(t)$ với một hạng thức $t$ và một đồng cấu $h$ biến mỗi biến thành một trong ba phần tử sinh. Đổi tên mỗi biến thành $x$, $y$ hoặc $z$, theo phần tử sinh của nó. Ta được $p \in T(\{x, y, z\})$ với
$$ (\bar{y}, \bar{x}) = p^{F^2}\bigl( (\bar{x}, \bar{x}), (\bar{x}, \bar{y}), (\bar{y}, \bar{y}) \bigr) = \bigl( p^F(\bar{x}, \bar{x}, \bar{y}), \ p^F(\bar{x}, \bar{y}, \bar{y}) \bigr) . $$
Theo @eq:mlc-substitute, các hạng thức $p(x, x, y)$ và $y$ có cùng ảnh trong $F$, và $p(x, y, y)$ và $x$ cũng vậy. Theo @prop:hsp-free-identities, $\mathcal{V} \models p(x, x, y) \approx y$ và $\mathcal{V} \models p(x, y, y) \approx x$. Vậy $p$ là một hạng thức Mal'cev, và $\mathcal{V}$ có tương đẳng giao hoán theo @thm:mlc-malcev.
:::

::: solution exr:mlc-goursat
(1) Theo @thm:mlc-malcev, $\mathcal{V}$ có một hạng thức Mal'cev $p$. Vì $R$ là một tập con đóng của $A \times B$, nó chứa
$$ p^{A \times B}\bigl( (a, b), (a, c), (a', c) \bigr) = \bigl( p^A(a, a, a'), \ p^B(b, c, c) \bigr) = (a', b) . $$

(2) Quan hệ $\alpha$ có tính phản xạ, vì với mỗi $a$ có ít nhất một $b$ với $(a, b) \in R$. Nó có tính đối xứng theo định nghĩa. Cho $a \mathrel{\alpha} a' \mathrel{\alpha} a''$, với $(a, b), (a', b) \in R$ và $(a', c), (a'', c) \in R$. Áp dụng (1) cho $(a', b), (a', c), (a'', c)$, ta được $(a'', b) \in R$, nên $a \mathrel{\alpha} a''$. Cho $f$ là một phép toán cơ bản $k$ ngôi, và cho $a_i \mathrel{\alpha} a'_i$ với $(a_i, b_i), (a'_i, b_i) \in R$. Vì $R$ là một tập con đóng, $(f(a), f(b))$ và $(f(a'), f(b))$ nằm trong $R$, ở đây $a$, $a'$ và $b$ là các bộ. Vậy $f(a) \mathrel{\alpha} f(a')$, và $\alpha \in \operatorname{Con} A$. Với $\beta$, lập luận tương tự cũng đúng. Về tính bắc cầu, cho $(a, b), (a, b'), (a', b'), (a', b'') \in R$. Khi đó áp dụng (1) cho $(a, b), (a, b'), (a', b')$, ta được $(a', b) \in R$, nên $b \mathrel{\beta} b''$.

(3) Đặt $h(a/\alpha) = b/\beta$ khi $(a, b) \in R$. Với mỗi $a$ có một $b$ như vậy. Giá trị này không phụ thuộc vào các lựa chọn. Cho $(a, b), (a', b') \in R$ và $a \mathrel{\alpha} a'$, với $(a, c), (a', c) \in R$. Áp dụng (1) cho $(a', b'), (a', c), (a, c)$, ta được $(a, b') \in R$. Cùng với $(a, b) \in R$, điều này cho $b \mathrel{\beta} b'$. Ánh xạ này là toàn ánh, vì với mỗi $b$ có ít nhất một $a$. Nó là đơn ánh: cho $(a, b), (a', b') \in R$ với $b \mathrel{\beta} b'$, chẳng hạn $(d, b), (d, b') \in R$. Áp dụng (1) cho $(d, b'), (d, b), (a, b)$, ta được $(a, b') \in R$, nên $a \mathrel{\alpha} a'$. Với một phép toán cơ bản $f$ và các cặp $(a_i, b_i) \in R$, ta cũng có $(f(a), f(b)) \in R$. Vậy $h$ là một đồng cấu, và một đồng cấu song ánh là một đẳng cấu.

Nếu $(a, b) \in R$, thì $h(a/\alpha) = b/\beta$ theo định nghĩa. Ngược lại, cho $h(a/\alpha) = b/\beta$. Lấy $b'$ với $(a, b') \in R$. Khi đó $b \mathrel{\beta} b'$, chẳng hạn $(d, b), (d, b') \in R$. Áp dụng (1) cho $(d, b), (d, b'), (a, b')$, ta được $(a, b) \in R$.
:::

::: solution exr:mlc-one-step
Cho $S$ là tập các cặp $(f(a), f(b))$. Các đa thức hằng cho $(c, c) \in S$ với mọi $c$. Cho $g$ là một phép toán cơ bản $k$ ngôi, và cho $f_1, \dots, f_k$ là các đa thức một ngôi. Khi đó $x \mapsto g(f_1(x), \dots, f_k(x))$ là một đa thức một ngôi: hãy thay các hạng thức của các $f_i$ vào $g$. Vậy $S$ là một tập con đóng của $A^2$ chứa mọi $(c, c)$. Theo @exr:mlc-compatible, $S \in \operatorname{Con} A$. Đa thức đồng nhất cho $(a, b) \in S$, nên $\operatorname{Cg}(a, b) \subseteq S$. Ngược lại, $S \subseteq \operatorname{Cg}(a, b)$ theo @lem:alc-polynomial.

Trong $C = (\{0, 1, 2\}, \min)$, mỗi đa thức một ngôi là $x$, một hằng, hoặc $\min(x, c)$ với ít nhất một $c$, bằng quy nạp theo hạng thức. Thật vậy, $\min(\min(x, c), d) = \min(x, \min(c, d))$ và $\min(x, x) = x$. Khi đó các cặp $(f(1), f(2))$ là $(1, 2)$, các cặp $(c, c)$, và $(\min(1, c), \min(2, c))$, tức là $(0, 0)$, $(1, 1)$ hoặc $(1, 2)$. Vậy $(2, 1)$ không có dạng này, nhưng nó nằm trong $\operatorname{Cg}(1, 2)$.
:::

::: solution exr:mlc-lean
Chiến thuật `group` chuẩn hóa các từ trong một nhóm.

```lean
import Mathlib.Tactic.Group

/-- The Mal'cev term of groups. -/
def malcev {α : Type*} [Group α] (x y z : α) : α := x * y⁻¹ * z

example {α : Type*} [Group α] (x y : α) : malcev x x y = y := by
  unfold malcev
  group

example {α : Type*} [Group α] (x y : α) : malcev x y y = x := by
  unfold malcev
  group
```
:::
