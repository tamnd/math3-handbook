---
title: "Các vòng có trung bình cho trước"
source: content/G9-differential-topology/11-immersions-h-principle/04-hpri-loops.md
source_hash: "b449b956"
translator: agent
reviewed_by: ""
---

Giả sử một đạo hàm phải luôn nằm trong một tập $\Omega$, và ta muốn về trung bình nó trông giống một vectơ $g$ ở ngoài $\Omega$. Khi đó ta cần một vòng trong $\Omega$ có trung bình $g$. Khi nào có một vòng như thế, và nó có thể phụ thuộc trơn vào các tham số hay không?

## Trung bình của một vòng

Một *vòng* trong $\mathbb{R}^n$ là một ánh xạ liên tục $\gamma \colon \mathbb{R} \to \mathbb{R}^n$ với $\gamma(s + 1) = \gamma(s)$. Nó bắt đầu tại $\gamma(0)$, và *trung bình* của nó là $\overline{\gamma} = \int_0^1 \gamma(s) \, ds$. Với một tập $S \subseteq \mathbb{R}^n$, ta viết $\operatorname{conv} S$ cho bao lồi của nó.

Trung bình của một vòng trong một tập mở $\Omega$ nằm trong $\operatorname{conv} \Omega$. Nếu không, một siêu phẳng tách nó khỏi tập lồi mở $\operatorname{conv} \Omega$. Vậy có một hàm tuyến tính $\ell$ sao cho $\ell(\overline{\gamma}) \geq \ell(w)$ với mọi $w \in \operatorname{conv} \Omega$, và dấu ở đây là $>$ vì tập này mở. Khi đó $\ell(\overline{\gamma}) - \ell(\gamma(s)) > 0$ với mọi $s$, nên tích phân của hàm này trên $[0, 1]$ là dương. Nhưng tích phân đó bằng $0$, và đây là một mâu thuẫn. Một vòng cũng luôn nằm trong một thành phần của $\Omega$. Kết quả của mục này là không có điều kiện nào khác.

::: example ex:hpri-line-complement (Quanh một đường thẳng)
Cho $\Omega \subset \mathbb{R}^3$ là phần bù của trục thứ ba. Vòng
$$ \gamma(s) = (\cos 2\pi s, \ \sin 2\pi s, \ 5 \cos 2\pi s) $$
nằm trong $\Omega$, vì hai tọa độ đầu nằm trên đường tròn đơn vị. Nó bắt đầu tại $(1, 0, 5)$ và có trung bình là $\mathbf{0}$, một điểm của trục. Bao lồi của $\Omega$ là $\mathbb{R}^3$. Theo bổ đề dưới đây, mỗi điểm của $\mathbb{R}^3$ là trung bình của một vòng trong $\Omega$ bắt đầu từ $(1, 0, 5)$.

Phần bù của một mặt phẳng trong $\mathbb{R}^3$ thì khác. Nó có hai thành phần, và mỗi thành phần đều lồi. Vậy không có vòng nào trong đó có trung bình nằm trên mặt phẳng. @fig:hpri-loop cho thấy một tập có các lỗ trong mặt phẳng.
:::

::: figure fig:hpri-loop {fig=g9-hpri-loop width=0.95}
Một tập $\Omega$ trong mặt phẳng với hai lỗ, và một điểm $g$ trong một lỗ. (a) Một đường đi từ $b$ qua ba điểm của $\Omega$, và $g$ nằm trong phần trong của tam giác có các đỉnh là ba điểm này. Vòng chạy dọc theo đường này rồi trở về. (b) Tốc độ của vòng được thay đổi: ở các phần dày, vòng chạy chậm. Bây giờ trung bình của vòng là $g$.
:::

Hình vẽ cho thấy kế hoạch. Trước hết ta tìm một vòng đi quanh $g$. Sau đó ta thay đổi tốc độ của nó: nếu vòng ở lâu hơn gần một điểm thì trung bình di chuyển về phía điểm này. Ta nói một vòng $\gamma$ *bao quanh* $g$ nếu $g$ nằm trong phần trong của $\operatorname{conv} \gamma(\mathbb{R})$. Nếu một phần của một vòng là một vòng bao quanh $g$ thì cả vòng cũng bao quanh $g$. Đó là lý do tại sao có thể dán các vòng ứng với các tham số khác nhau.

::: example ex:hpri-slow (Thay đổi tốc độ)
Vòng $\gamma(s) = e^{2\pi i s}$ bao quanh mỗi $g$ trong đĩa đơn vị mở. Cho $0 \leq a < 1$ và $\varphi(s) = 1 + a \cos 2\pi s$. Đây là một mật độ dương trên $[0, 1]$ có tích phân $1$, và
$$ \int_0^1 \gamma \varphi \, ds = \int_0^1 (\cos 2\pi s + i \sin 2\pi s)(1 + a \cos 2\pi s) \, ds = \frac{a}{2} . $$
Đặt $F(s) = \int_0^s \varphi$. Vòng $\gamma \circ F^{-1}$ chạy qua cùng các điểm đó, và phép đổi biến $s = F(\sigma)$ cho thấy trung bình của nó là $a/2$. Với các mật độ khác, ta đạt đến mọi điểm khác của đĩa.
:::

## Bổ đề

Với $\Omega \subseteq X \times \mathbb{R}^n$ và $x \in X$, gọi $\Omega_x = \{w : (x, w) \in \Omega\}$ là *lát cắt* tại $x$.

::: lemma lem:hpri-loop (Các vòng có trung bình cho trước) {lean="none: Mathlib có bao lồi và tích phân trên một khoảng, nhưng không có bổ đề nào về các họ vòng; dự án Lean về phép lộn mặt cầu có một bổ đề như thế ở ngoài Mathlib"}
Cho $X$ là một đa tạp không có biên và cho $\Omega \subseteq X \times \mathbb{R}^n$ là một tập mở. Cho $b, g \colon X \to \mathbb{R}^n$ là các ánh xạ trơn. Với mỗi $x \in X$, giả sử $b(x) \in \Omega_x$ và $g(x) \in \operatorname{conv} \Omega_x^b$, trong đó $\Omega_x^b$ là thành phần của $\Omega_x$ chứa $b(x)$. Cho $C \subseteq X$ là một tập đóng với $g = b$ trên một lân cận của $C$.

Khi đó có một ánh xạ trơn $\gamma \colon X \times \mathbb{R} \to \mathbb{R}^n$, viết là $\gamma_x(s)$, sao cho với mỗi $x$

1. ánh xạ $\gamma_x$ là một vòng trong $\Omega_x^b$ với $\gamma_x(0) = b(x)$ và $\overline{\gamma_x} = g(x)$;
2. vòng $\gamma_x$ là hằng, bằng $b(x)$, với mọi $x$ trong một lân cận của $C$.
:::

::: proof
*Kế hoạch.* Ở gần mỗi điểm, ta dựng một vòng bao quanh $g(x)$ (Bước 1). Một phép dán cho một họ trên $X$ (Bước 2). Một phép thay đổi tốc độ sửa lại trung bình (Bước 3). Ở gần $C$ các vòng đều nhỏ, và cuối cùng ta co chúng lại (Bước 4).

*Chuẩn bị ở gần $C$.* Cho $V$ là một lân cận mở của $C$ với $g = b$ trên $V$. Chọn một lân cận đóng $C' \subseteq V$ của $C$.

*Bước 1, ở gần một điểm.* Cho $x_0 \in X$. Ta dựng một lân cận mở $U$ của $x_0$ và một ánh xạ trơn $\Gamma \colon U \times [0, 1] \times \mathbb{R} \to \mathbb{R}^n$ sao cho $\Gamma_x^\tau = \Gamma(x, \tau, \cdot)$ là một vòng trong $\Omega_x^b$, bằng $b(x)$ ở gần $\mathbb{Z}$. Vòng $\Gamma_x^0$ là hằng, và $\Gamma_x^1$ bao quanh $g(x)$.

Vì $\Omega_{x_0}^b$ mở, bao lồi của nó cũng mở. Vậy một khối lập phương nhỏ có tâm $g(x_0)$ nằm trong bao lồi này. Mỗi đỉnh của khối lập phương là một tổ hợp lồi của hữu hạn điểm của $\Omega_{x_0}^b$. Gọi $q_1, \dots, q_r$ là tất cả các điểm này. Khi đó $g(x_0)$ nằm trong phần trong của $\operatorname{conv}\{q_1, \dots, q_r\}$. Tập $\Omega_{x_0}^b$ mở và liên thông, nên một đường gấp khúc nằm trong nó dẫn từ $b(x_0)$ qua $q_1, \dots, q_r$. Nếu ta dừng lại một cách trơn tại mỗi đỉnh, bằng hàm bậc thang trơn $h$ của @eq:pou-step, thì đường gấp khúc trở thành một đường trơn $\kappa \colon [0, 1] \to \Omega_{x_0}^b$. Cho $\beta \colon \mathbb{R} \to [0, 1]$ là một hàm trơn có chu kỳ $1$, bằng $0$ ở gần $\mathbb{Z}$, và với $\beta(1/2) = 1$. Đặt
$$ \Gamma_x^\tau(s) = \kappa(\tau \beta(s)) + b(x) - b(x_0) . $$ {#eq:hpri-there-and-back}
Với $x = x_0$ và $\tau = 1$, vòng này chạy dọc theo $\kappa$ rồi trở về. Tập các giá trị $\kappa(\tau\beta(s))$ là compact, và $\Omega$ mở. Vậy với $x$ trong một lân cận nhỏ $U$, mọi giá trị của $\Gamma_x^\tau$ nằm trong $\Omega_x$. Chúng nằm trong $\Omega_x^b$, vì khi giảm $\tau$ về $0$ ta nối chúng với $b(x)$. Vòng $\Gamma_x^1$ đi qua các điểm $q_i + b(x) - b(x_0)$, và $g(x)$ nằm trong phần trong của bao lồi của các điểm này khi $x$ ở gần $x_0$.

Ta chọn $U$ như sau. Nếu $x_0 \notin V$, ta yêu cầu $U \cap C' = \varnothing$. Nếu $x_0 \in V$, ta yêu cầu $U \subseteq V$. Trong trường hợp này $g(x_0) = b(x_0)$, và ta lấy $\kappa$ ở bên trong một quả cầu nhỏ quanh $b(x_0)$. Khi đó, với $U$ nhỏ, mọi vòng $\Gamma_x^\tau$ nằm trong một quả cầu có tâm $b(x)$, và quả cầu này nằm trong $\Omega_x$. Ta gọi các vòng này là *nhỏ*.

*Bước 2, một họ trên $X$.* Các lân cận $U$ của Bước 1 phủ $X$. Cho $(\psi_i)$ là một [[smooth-partition-of-unity|phân hoạch đơn vị]] trơn phụ thuộc phủ này. Các giá là hữu hạn địa phương, nên chỉ có đếm được hàm $\psi_i$ khác $0$, và ta đánh số chúng bằng $i = 1, 2, \dots$. Các tập $W_i = \{x : \psi_i(x) = \max_j \psi_j(x)\}$ là đóng, chúng phủ $X$, và $\psi_i > 0$ trên $W_i$. Theo @prop:pou-cutoff, có các hàm trơn $\chi_i \colon X \to [0, 1]$ với $\chi_i = 1$ trên $W_i$ và có giá nằm trong tập mở $\{\psi_i > 0\} \subseteq U_i$. Các giá này cũng hữu hạn địa phương. Gọi $\Gamma_{i,x}^\tau$ là các vòng trên $U_i$. Đặt $\gamma_x(0) = b(x)$ và
$$ \gamma_x(s) = \Gamma_{i,x}^{\chi_i(x)}(2^i s - 1) \qquad \text{với } 2^{-i} \leq s \leq 2^{1 - i} \text{ và } x \in U_i , $$ {#eq:hpri-concatenation}
và $\gamma_x(s) = b(x)$ với các $s$ này nếu $x \notin U_i$. Vậy vòng $\gamma_x$ trước hết đứng chờ, rồi chạy qua vô hạn vòng, trong đó chỉ có hữu hạn vòng không phải là hằng. Hãy mở rộng nó với chu kỳ $1$. Mọi mảnh đều bằng $b(x)$ ở gần hai đầu của mảnh. Trong một lân cận của một điểm của $X$, chỉ có hữu hạn hàm $\chi_i$ khác $0$, nên ở đó $\gamma_x(s) = b(x)$ khi $0 \leq s \leq \varepsilon$. Vậy $\gamma$ trơn. Nếu $x \in W_i$ thì $\chi_i(x) = 1$, và $\Gamma_{i,x}^1$ là một phần của vòng $\gamma_x$. Vậy $\gamma_x$ bao quanh $g(x)$.

*Bước 3, trung bình đúng.* Ta tìm một hàm trơn $\varphi \colon X \times \mathbb{R} \to (0, \infty)$ có chu kỳ $1$ theo $s$ sao cho
$$ \int_0^1 \varphi_x(s) \, ds = 1 \quad \text{và} \quad \int_0^1 \gamma_x(s) \varphi_x(s) \, ds = g(x) \qquad \text{với mỗi } x . $$ {#eq:hpri-density}
Giả sử ta đã có hàm đó. Đặt $F_x(s) = \int_0^s \varphi_x$. Khi đó $(x, s) \mapsto (x, F_x(s))$ là một vi phôi của $X \times \mathbb{R}$, với $F_x(s + 1) = F_x(s) + 1$ và $F_x(0) = 0$. Thay $\gamma_x$ bằng $\gamma_x \circ F_x^{-1}$. Đây là một vòng có cùng các điểm và cùng điểm bắt đầu, và trung bình của nó là $\int_0^1 \gamma_x \varphi_x = g(x)$.

*Mật độ ở gần một điểm $x_0$.* Như trong Bước 1, có hữu hạn số $s_1, \dots, s_r$ sao cho $g(x_0)$ nằm trong phần trong của bao lồi của các điểm $\gamma_{x_0}(s_i)$. Với mỗi $i$, lấy một mật độ trơn $\varphi_i > 0$ có chu kỳ $1$ và $\int_0^1 \varphi_i = 1$, có gần như toàn bộ khối lượng ở gần $s_i$. Đặt $z_i(x) = \int_0^1 \gamma_x \varphi_i$. Nếu các khối lượng đủ tập trung thì $g(x_0)$ vẫn nằm trong phần trong của $\operatorname{conv}\{z_1(x_0), \dots, z_r(x_0)\}$. Ta cần các hàm trơn $\lambda_i > 0$ ở gần $x_0$ với $\sum \lambda_i = 1$ và $\sum \lambda_i z_i = g$. Khi đó $\varphi_x = \sum \lambda_i(x) \varphi_i$ có các tính chất @eq:hpri-density.

Tại $x_0$ có các số như thế. Gọi $e$ là trung bình của các $z_i(x_0)$. Với $\varepsilon > 0$ nhỏ, điểm $g(x_0) + \varepsilon (g(x_0) - e)$ vẫn nằm trong bao lồi. Vậy $g(x_0)$ bằng $\frac{1}{1 + \varepsilon}$ lần điểm này cộng với $\frac{\varepsilon}{1 + \varepsilon} e$, và mọi trọng số $\lambda_i^0$ của tổ hợp này đều dương. Bây giờ gọi $L(x)$ là ma trận có $r$ cột $(z_i(x), 1) \in \mathbb{R}^{n+1}$. Các điểm $z_i(x_0)$ không cùng nằm trong một siêu phẳng, nên $L(x_0)$ có hạng $n + 1$, và $L(x)L(x)^{\mathsf{T}}$ khả nghịch khi $x$ ở gần $x_0$. Vectơ
$$ \lambda(x) = \lambda^0 + L(x)^{\mathsf{T}} \bigl( L(x) L(x)^{\mathsf{T}} \bigr)^{-1} \Bigl( \bigl( g(x), 1 \bigr) - L(x) \lambda^0 \Bigr) $$ {#eq:hpri-weights}
trơn theo $x$, thỏa mãn $L(x)\lambda(x) = (g(x), 1)$, và $\lambda(x_0) = \lambda^0$. Vậy các thành phần của nó dương ở gần $x_0$.

*Mật độ trên $X$.* Các điều kiện @eq:hpri-density và $\varphi_x > 0$ là lồi: nếu hai mật độ thỏa mãn chúng tại $x$ thì mọi tổ hợp lồi của hai mật độ đó cũng vậy. Do đó ta dán các mật độ địa phương bằng một phân hoạch đơn vị trơn trên $X$.

*Bước 4, ở gần $C$.* Các lân cận $U_i$ gặp $C'$ đều nằm trong $V$. Vậy với $x \in C'$, mọi mảnh của $\gamma_x$ là các vòng nhỏ, và mỗi điểm của $\gamma_x$ nằm trong một quả cầu có tâm $b(x)$ ở bên trong $\Omega_x$. Cho $\theta \colon X \to [0, 1]$ là một hàm trơn, bằng $1$ ở gần $C$ và có giá nằm trong phần trong của $C'$. Thay $\gamma_x$ bằng $b(x) + (1 - \theta(x)) (\gamma_x - b(x))$. Với $x \notin C'$, không có gì thay đổi. Với $x \in C'$, vòng mới vẫn ở trong các quả cầu, nên nằm trong $\Omega_x^b$. Trung bình của nó là $b(x) + (1 - \theta(x))(g(x) - b(x)) = b(x) = g(x)$. Ở gần $C$, nó là hằng.
:::

Hãy để ý vai trò của các điều kiện lồi. Trong Bước 2 ta không thể lấy các tổ hợp lồi của các vòng, vì $\Omega_x$ không lồi. Vậy ta đặt các vòng nối tiếp nhau. Trong Bước 3 các vòng là cố định và chỉ có tốc độ thay đổi, và ở bước đó ta được phép lấy trung bình.

::: check chk:hpri-loops
1. Có vòng nào trong $\Omega = \mathbb{C} \setminus \{0\}$ bắt đầu từ $1$ và có trung bình $10$ không? Hãy cho một vòng như thế.
2. Cho $\Omega = \{w \in \mathbb{R}^2 : |w| > 1\}$. Những điểm nào là trung bình của các vòng trong $\Omega$?
3. Trong Bước 2, tại sao vòng @eq:hpri-concatenation dùng các số $\chi_i(x)$ mà không chỉ dùng các vòng $\Gamma_{i,x}^1$?
:::
