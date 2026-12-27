---
title: "Từ 0 đến 1 và đến vô cùng"
source: content/N23-special-functions-asymptotics-approximation/07-hypergeometric-functions/05-hygf-connection.md
source_hash: "90e0e918"
translator: agent
reviewed_by: ""
---

## Sự nối giữa 0 và 1

Tại $z = 0.99$, chuỗi của $F$ hội tụ, nhưng cần hàng trăm số hạng. Ở gần 1, ta muốn có một chuỗi theo $1 - z$. Phương trình cho ta một chuỗi như vậy. Trong mục này, ta lại viết $D = \mathbb{C} \setminus \big( (-\infty, 0] \cup [1, \infty) \big)$. Nếu $z \in D$ thì $1 - z \in D$.

Với biến $v = 1 - z$, phương trình @eq:hygf-ode giữ nguyên dạng. Các tham số $a$ và $b$ không đổi, còn $c$ trở thành $c' = a + b - c + 1$. Vậy @prop:hygf-ode cho hai nghiệm có dáng điệu đơn giản tại 1:
$$ \begin{aligned} G_1(z) &= F(a, b; a + b - c + 1; 1 - z) , \\ G_2(z) &= (1 - z)^{c - a - b} F(c - a, c - b; c - a - b + 1; 1 - z) . \end{aligned} $$ {#eq:hygf-solutions-one}
@fig:hygf-connection cho thấy bốn nghiệm ứng với một cách chọn các tham số. Không gian nghiệm có số chiều bằng 2, nên $F$ là một tổ hợp tuyến tính của $G_1$ và $G_2$. Một công thức viết một nghiệm ứng với một điểm kỳ dị thành tổ hợp tuyến tính của các nghiệm ứng với một điểm kỳ dị khác là một **công thức nối** (connection formula).

::: figure fig:hygf-connection {fig=n23-hygf-connection width=1}
Các nghiệm của @eq:hygf-ode trên $(0, 1)$ với $a = \frac13$, $b = \frac14$, $c = \frac56$. Bên trái: hai nghiệm có dáng điệu đơn giản tại 0, là $F$ và $z^{1/6} F(\frac12, \frac{5}{12}; \frac76; z)$. Bên phải: $G_1$ và $G_2$, có dáng điệu đơn giản tại 1. Đường cong nét đậm $F$ có mặt trong cả hai hình, và bằng $C_1 G_1 + C_2 G_2$ với $C_1 = 1.5104$ và $C_2 = -0.5697$.
:::

::: theorem thm:hygf-connection-one (Sự nối giữa 0 và 1) {lean="none: Mathlib không có công thức nối nào"}
Cho $c \notin \{0, -1, -2, \dots\}$ và $c - a - b \notin \mathbb{Z}$. Với $z \in D$,
$$ F(a, b; c; z) = C_1 \, F(a, b; a + b - c + 1; 1 - z) + C_2 \, (1 - z)^{c - a - b} F(c - a, c - b; c - a - b + 1; 1 - z) $$ {#eq:hygf-connection-one}
trong đó
$$ C_1 = \frac{\Gamma(c) \, \Gamma(c - a - b)}{\Gamma(c - a) \, \Gamma(c - b)} , \qquad C_2 = \frac{\Gamma(c) \, \Gamma(a + b - c)}{\Gamma(a) \, \Gamma(b)} . $$ {#eq:hygf-connection-coefficients}
:::

::: proof
Các hệ số tồn tại do số chiều của không gian nghiệm. Ta tìm $C_1$ từ giới hạn tại 1 nếu $\operatorname{Re}(c - a - b) > 0$, và tìm $C_2$ từ độ tăng tại 1 nếu $\operatorname{Re}(c - a - b) < 0$. Sau đó định lý đồng nhất mở rộng cả hai kết quả.

*Sự tồn tại.* Vì $c' = a + b - c + 1$ không phải là số nguyên, $G_1$ và $G_2$ tạo thành một cơ sở của không gian nghiệm trên $D$ (phần 3 của @prop:hygf-ode, với $1 - z$ thay cho $z$). Vậy có các số $A_1$ và $A_2$, xác định duy nhất, sao cho $F = A_1 G_1 + A_2 G_2$.

*Trường hợp $\operatorname{Re}(c - a - b) > 0$.* Ta cho $z \to 1$ trên khoảng $(0, 1)$. Khi đó $G_1(z) \to 1$ và $G_2(z) \to 0$, còn $F(a, b; c; z)$ tiến tới giá trị trong @thm:hygf-gauss. Vậy $A_1 = C_1$.

*Trường hợp $\operatorname{Re}(c - a - b) < 0$.* Ta nhân với $(1 - z)^{a + b - c}$, một thừa số tiến tới 0. Khi đó số hạng chứa $G_1$ tiến tới 0, số hạng chứa $G_2$ tiến tới $A_2$, và vế trái tiến tới $C_2$, theo @eq:hygf-growth-one. Vậy $A_2 = C_2$.

*Mọi tham số.* Ta cố định $a$, $b$ và một điểm $z_0 \in D$. Gọi $\Omega$ là tập mọi $c$ mà định lý cho phép. Tập này là mặt phẳng bỏ đi một tập rời rạc, nên liên thông. Với $c \in \Omega$, các số $A_1(c)$ và $A_2(c)$ là nghiệm của hai phương trình tuyến tính
$$ A_1 G_1(z_0) + A_2 G_2(z_0) = F(a, b; c; z_0) , \qquad A_1 G_1'(z_0) + A_2 G_2'(z_0) = F'(a, b; c; z_0) . $$
Định thức của hệ khác 0. Nếu định thức bằng 0 thì có một tổ hợp tuyến tính của $G_1$ và $G_2$, với hai hệ số không đồng thời bằng 0, triệt tiêu tại $z_0$ cùng với đạo hàm, và tổ hợp này bằng 0 trên $D$ theo chứng minh của @prop:hygf-ode. Đây là một mâu thuẫn. Các giá trị của các hàm tại $z_0$ chỉnh hình theo $c$, theo @thm:hygf-continuation. Các đạo hàm cũng chỉnh hình theo $c$, vì $z F' = a F(a + 1) - a F$ theo @eq:hygf-neighbors. Vậy $A_1$ và $A_2$ chỉnh hình trên $\Omega$. Các hàm $C_1$ và $C_2$ của $c$ cũng chỉnh hình trên $\Omega$. Ta đã biết $A_1 = C_1$ trên phần của $\Omega$ trong một nửa mặt phẳng và $A_2 = C_2$ trên phần của $\Omega$ trong một nửa mặt phẳng khác. Theo định lý đồng nhất, cả hai đẳng thức đúng trên $\Omega$.
:::

Nếu $a$ hoặc $b$ thuộc $\{0, -1, -2, \dots\}$ thì $C_2 = 0$, đúng như phải có đối với một đa thức.

::: example ex:hygf-arcsin-connection (Hai góc của một tam giác)
Với $a = b = \frac12$ và $c = \frac32$, các hệ số là $C_1 = \frac{\Gamma(3/2) \Gamma(1/2)}{\Gamma(1)^2} = \frac\pi2$ và $C_2 = \frac{\Gamma(3/2) \Gamma(-1/2)}{\Gamma(1/2)^2} = -1$. Ở đây $G_1 = F(\frac12, \frac12; \frac12; 1 - z) = z^{-1/2}$. Phép biến đổi Euler cho
$$ G_2 = (1 - z)^{1/2} F \big( 1, 1; \tfrac32; 1 - z \big) = (1 - z)^{1/2} z^{-1/2} F \big( \tfrac12, \tfrac12; \tfrac32; 1 - z \big) = z^{-1/2} \arcsin \sqrt{1 - z} . $$
Ta nhân với $\sqrt z$ và được $\arcsin \sqrt z = \frac\pi2 - \arcsin \sqrt{1 - z}$. Với $z = \sin^2 \alpha$, công thức này nói rằng hai góc nhọn của một tam giác vuông có tổng bằng $\frac\pi2$.
:::

## Điểm vô cùng

::: theorem thm:hygf-connection-infinity (Sự nối giữa 0 và vô cùng) {lean="none: Mathlib không có công thức nối nào"}
Cho $c \notin \{0, -1, -2, \dots\}$ và $a - b \notin \mathbb{Z}$. Với $z \in \mathbb{C} \setminus [0, \infty)$,
$$ \begin{aligned} F(a, b; c; z) = {} & \frac{\Gamma(c) \, \Gamma(b - a)}{\Gamma(b) \, \Gamma(c - a)} \, (-z)^{-a} \, F \Big( a, a - c + 1; a - b + 1; \frac1z \Big) \\ & + \frac{\Gamma(c) \, \Gamma(a - b)}{\Gamma(a) \, \Gamma(c - b)} \, (-z)^{-b} \, F \Big( b, b - c + 1; b - a + 1; \frac1z \Big) . \end{aligned} $$ {#eq:hygf-connection-infinity}
:::

::: proof
Đặt $w = \frac{z}{z - 1}$ và $u = 1 - w = \frac{1}{1 - z}$. Với $z \notin [0, \infty)$, ta có $w \in D$, vì từ $w \in (-\infty, 0]$ sẽ suy ra $z \in [0, 1)$. Ta dùng phép biến đổi Pfaff, rồi dùng @thm:hygf-connection-one với các tham số $a$, $c - b$, $c$ tại $w$. Điều kiện ở đó là $c - a - (c - b) = b - a \notin \mathbb{Z}$. Kết quả là
$$ \begin{aligned} F(a, b; c; z) = {} & \frac{\Gamma(c) \, \Gamma(b - a)}{\Gamma(b) \, \Gamma(c - a)} \, (1 - z)^{-a} F(a, c - b; a - b + 1; u) \\ & + \frac{\Gamma(c) \, \Gamma(a - b)}{\Gamma(a) \, \Gamma(c - b)} \, (1 - z)^{-b} F(b, c - a; b - a + 1; u) . \end{aligned} $$ {#eq:hygf-connection-pfaff}
Bây giờ ta áp dụng phép biến đổi Pfaff cho hàm của $u$ trong dòng thứ nhất. Ta có $\frac{u}{u - 1} = \frac1z$ và $1 - u = \frac{-z}{1 - z}$, nên
$$ F(a, c - b; a - b + 1; u) = (1 - u)^{-a} F \Big( a, a - c + 1; a - b + 1; \frac1z \Big) . $$
Hàm $\operatorname{Log}(1 - z) + \operatorname{Log} \frac{-z}{1 - z} - \operatorname{Log}(-z)$ chỉnh hình trên $\mathbb{C} \setminus [0, \infty)$ và bằng 0 với $z < 0$. Vậy hàm này bằng 0, và $(1 - z)^{-a} (1 - u)^{-a} = (-z)^{-a}$. Đây là dòng thứ nhất của @eq:hygf-connection-infinity. Dòng thứ hai suy ra khi ta đổi chỗ $a$ và $b$.
:::

Riêng công thức @eq:hygf-connection-pfaff cũng có ích: biến của công thức này là $\frac{1}{1 - z}$. Với $a = b$, cả hai công thức đều có giới hạn chứa một lôgarit. Đây là lý do có thừa số $\ln u$ trong @ex:hygf-far-left.

::: example ex:hygf-arctan (Hàm arctang)
Chuỗi của $\arctan x$ cho $\arctan x = x \, F(\frac12, 1; \frac32; -x^2)$. Với $x > 0$, các hệ số trong @eq:hygf-connection-infinity là $\frac\pi2$ và $-1$. Hàm thứ nhất ở vế phải là $F(\frac12, 0; \frac12; -x^{-2}) = 1$. Vậy định lý nói rằng $\arctan x = \frac\pi2 - \frac1x F(\frac12, 1; \frac32; -\frac{1}{x^2}) = \frac\pi2 - \arctan \frac1x$.
:::

## Trường hợp có lôgarit

Nếu $c = a + b$ thì hai nghiệm $G_1$ và $G_2$ bằng nhau, và các hệ số $C_1$ và $C_2$ là vô hạn. Dù vậy, công thức vẫn có một giới hạn.

::: proposition prop:hygf-logarithm (Trường hợp có lôgarit) {lean="none: Mathlib không có công thức nối nào"}
Giả sử không số nào trong các số $a$, $b$, $a + b$ thuộc $\{0, -1, -2, \dots\}$. Với $z \in D$ thỏa mãn $|1 - z| < 1$,
$$ F(a, b; a + b; z) = \frac{\Gamma(a + b)}{\Gamma(a) \Gamma(b)} \sum_{n=0}^{\infty} \frac{(a)_n (b)_n}{(n!)^2} \big( d_n - \operatorname{Log}(1 - z) \big) (1 - z)^n , $$ {#eq:hygf-logarithm}
trong đó $d_n = 2 \psi(n + 1) - \psi(a + n) - \psi(b + n)$. Nói riêng, có một hằng số $C$, chỉ phụ thuộc vào $a$ và $b$, sao cho với $\frac12 \le x < 1$
$$ F(a, b; a + b; x) = -\frac{\Gamma(a + b)}{\Gamma(a) \Gamma(b)} \big( \ln(1 - x) + \psi(a) + \psi(b) + 2 \gamma \big) + R(x) , \quad |R(x)| \le C (1 - x) |\ln(1 - x)| . $$ {#eq:hygf-logarithm-leading}
:::

::: proof
Ta lấy $c = a + b + \varepsilon$ trong @thm:hygf-connection-one và cho $\varepsilon \to 0$. Hai số hạng vô hạn kết hợp thành một tỉ sai phân.

*Tổng với $\varepsilon \ne 0$.* Đặt $s = 1 - z$. Ta chọn $\rho$ với $0 < \rho < 1$ đủ nhỏ để $a + \varepsilon$, $b + \varepsilon$ và $a + b + \varepsilon$ không thuộc $\{0, -1, -2, \dots\}$ với mọi $|\varepsilon| \le \rho$. Công thức phản xạ cho
$$ \frac{\Gamma(\varepsilon)}{(1 - \varepsilon)_n} = \frac{\Gamma(\varepsilon) \Gamma(1 - \varepsilon)}{\Gamma(n + 1 - \varepsilon)} = \frac{\pi}{\sin \pi \varepsilon} \cdot \frac{1}{\Gamma(n + 1 - \varepsilon)} , \qquad \frac{\Gamma(-\varepsilon)}{(1 + \varepsilon)_n} = -\frac{\pi}{\sin \pi \varepsilon} \cdot \frac{1}{\Gamma(n + 1 + \varepsilon)} . $$
Ta thay các biểu thức này vào hai chuỗi trong @eq:hygf-connection-one và viết mọi ký hiệu Pochhammer theo $\Gamma$. Với $0 < |\varepsilon| \le \rho$, ta được
$$ F(a, b; a + b + \varepsilon; z) = \frac{\Gamma(a + b + \varepsilon)}{\Gamma(a) \Gamma(b) \Gamma(a + \varepsilon) \Gamma(b + \varepsilon)} \cdot \frac{\pi}{\sin \pi \varepsilon} \, S(\varepsilon) , \qquad S(\varepsilon) = \sum_{n=0}^{\infty} \frac{h_n(\varepsilon)}{n!} \, s^n , $$
$$ h_n(\varepsilon) = \frac{\Gamma(a + n) \, \Gamma(b + n)}{\Gamma(n + 1 - \varepsilon)} - s^{\varepsilon} \, \frac{\Gamma(a + \varepsilon + n) \, \Gamma(b + \varepsilon + n)}{\Gamma(n + 1 + \varepsilon)} . $$

*Tổng $S$ là hàm chỉnh hình.* Với $|\varepsilon| \le \rho$, ta có $|(a + \varepsilon)_n| \le (|a| + \rho)_n$ và $|(1 \pm \varepsilon)_n| \ge (1 - \rho)_n$. Vậy có một hằng số $C'$ sao cho
$$ \frac{|h_n(\varepsilon)|}{n!} \, |s|^n \le C' \, \frac{(|a| + \rho)_n (|b| + \rho)_n}{(1 - \rho)_n \, n!} \, |s|^n . $$
Tổng của các cận này hội tụ, vì $|s| < 1$. Theo @thm:cif-weierstrass, $S$ chỉnh hình với $|\varepsilon| < \rho$, và ta có thể lấy đạo hàm từng số hạng.

*Giới hạn.* Ta có $h_n(0) = 0$, nên $S(0) = 0$. Đạo hàm lôgarit của $\Gamma$ là $\psi$, và do đó
$$ h_n'(0) = \frac{\Gamma(a + n) \Gamma(b + n)}{n!} \big( \psi(n + 1) - \operatorname{Log} s - \psi(a + n) - \psi(b + n) + \psi(n + 1) \big) . $$
Khi $\varepsilon \to 0$, ta có $\frac{\pi}{\sin \pi \varepsilon} S(\varepsilon) \to S'(0) = \sum_n \frac{h_n'(0)}{n!} s^n$. Theo @thm:hygf-continuation, vế trái tiến tới $F(a, b; a + b; z)$. Đây là @eq:hygf-logarithm.

*Sai số.* Số hạng $n = 0$ là số hạng chính trong @eq:hygf-logarithm-leading, vì $\psi(1) = -\gamma$. Cho $\frac12 \le x < 1$ và $s = 1 - x \le \frac12$. Khi đó $|\ln s| \ge \ln 2$, nên $|d_n - \ln s| \le \big( \frac{|d_n|}{\ln 2} + 1 \big) |\ln s|$. Từ $\psi(w + 1) = \psi(w) + \frac1w$, ta thấy $|d_n| \le C'' (n + 1)$. Vậy tổng của các số hạng với $n \ge 1$ có giá trị tuyệt đối không vượt quá
$$ s \, |\ln s| \, \bigg| \frac{\Gamma(a + b)}{\Gamma(a) \Gamma(b)} \bigg| \sum_{n=1}^{\infty} \frac{|(a)_n (b)_n|}{(n!)^2} \Big( \frac{C'' (n + 1)}{\ln 2} + 1 \Big) 2^{1-n} , $$
và chuỗi này hội tụ.
:::

Với $a = b = \frac12$, ta có $\frac{\Gamma(1)}{\Gamma(1/2)^2} = \frac1\pi$ và $\psi(\frac12) = -\gamma - 2 \ln 2$. Với $x = k^2$ và $k' = \sqrt{1 - k^2}$, các số hạng $n = 0$ và $n = 1$ cho
$$ K(k) = \ln \frac{4}{k'} + \frac{k'^2}{4} \Big( \ln \frac{4}{k'} - 1 \Big) + O \big( k'^4 |\ln k'| \big) \qquad (k \to 1^-) . $$ {#eq:hygf-k-logarithm}
@fig:hygf-logarithm so sánh $K$ với số hạng thứ nhất.

::: figure fig:hygf-logarithm {fig=n23-hygf-logarithm width=0.85}
Hàm $K(k)$ (nét đậm), số hạng thứ nhất $\ln \frac{4}{k'}$, và tổng sáu số hạng của chuỗi @eq:hygf-k-series. Thang trên trục ngang là $-\log_{10}(1 - k)$, nên $k$ đi từ $0.5$ đến $0.99999$. Trong thang này, đồ thị của $K$ gần như là một đường thẳng khi $k$ gần 1.
:::

::: example ex:hygf-k-near-one (Tích phân K ở gần 1)
Cho $k = 0.999$. Khi đó $k'^2 = 0.001999$, và $\ln \frac{4}{k'} = 4.4938485$. Giá trị đúng là $K(0.999) = 4.4955964$, nên số hạng thứ nhất có sai số $-0.00175$. Khi thêm số hạng thứ hai, sai số là $-1.9 \cdot 10^{-6}$. Chuỗi theo $k^2$ cần hơn 5000 số hạng để đạt cùng độ chính xác.

Đối với con lắc của @sec:hygf-opening, $k' = \cos \frac{\theta_0}{2}$. Tại $\theta_0 = 175^\circ$, số hạng thứ nhất cho $T/T_0 \approx \frac2\pi \ln \frac{4}{k'} = 2.8766$, và giá trị đúng là $2.8777$. Tại $179^\circ$, chu kỳ là $3.9 \, T_0$. Chu kỳ tiến tới vô cùng khi biên độ tiến tới $180^\circ$, nhưng chỉ như một lôgarit. @fig:hygf-logarithm cho thấy độ tăng này.
:::

Nếu $c - a - b$ là một số nguyên khác 0 thì cùng phương pháp đó vẫn dùng được. Kết quả có một số hữu hạn các số hạng bổ sung, rồi đến một chuỗi có lôgarit.

::: check chk:hygf-connection
1. Tích phân $\int_0^{\pi/2} \sqrt{1 - k^2 \sin^2 \varphi} \, d\varphi$ bằng $\frac\pi2 F(-\frac12, \frac12; 1; k^2)$. Theo định lý Gauss, giá trị của tích phân tại $k = 1$ là bao nhiêu, và @thm:hygf-connection-one có áp dụng được không?
2. Hàm $F(\frac13, 1; 2; -x)$ có dáng điệu như thế nào khi $x \to \infty$? Nêu số hạng chính.
3. Tìm số hạng hằng của $F(1, 1; 2; x) + \ln(1 - x)$ khi $x \to 1^-$ từ @eq:hygf-logarithm-leading, và so sánh với dạng đóng.
:::
