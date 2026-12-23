---
title: "Nhiều biến"
source: content/N13-harmonic-analysis/10-oscillatory-integrals/05-hos-several-variables.md
source_hash: "26b07125"
translator: agent
reviewed_by: ""
---

## Pha là tổng các bình phương

Trong $\mathbb{R}^n$ pha mẫu là một tổng các bình phương có dấu. Với $0 \le p \le n$ đặt
$$ Q(y) = y_1^2 + \dots + y_p^2 - y_{p+1}^2 - \dots - y_n^2 . $$ {#eq:hos-model}
Số $s = p - (n - p)$ là *ký số* của $Q$: số các dấu cộng trừ đi số các dấu trừ.

::: lemma lem:hos-quadratic (Pha $Q$) {lean="none: new; Mathlib has the Gaussian integrals but not this expansion"}
Cho $b$ là một hàm Schwartz trên $\mathbb{R}^n$. Khi đó có một hằng số $C$ sao cho
$$ \Big| \int e^{i\lambda Q(y)} \, b(y) \, dy - \Big( \frac\pi\lambda \Big)^{n/2} e^{i\pi s/4} \, b(0) \Big| \le C \lambda^{-n/2 - 1} \qquad (\lambda \ge 1) . $$ {#eq:hos-quadratic}
Cho $b$ chạy trong một tập các hàm thuộc $C_c^\infty(\mathbb{R}^n)$ có giá nằm trong cùng một hình cầu, và giả sử các đạo hàm mỗi cấp của chúng có một cận chung. Khi đó cùng một hằng số $C$ dùng được cho tất cả chúng.
:::

::: proof
Chứng minh có các bước của @lem:hos-quadratic-line. Tích phân của $e^{i\lambda Q(y) - |y|^2}$ là một tích của $n$ tích phân @eq:hos-gauss và các liên hợp của chúng. Vậy nó bằng $(\frac\pi\lambda)^{n/2} \, e^{i\pi s/4} \, (1 + O(\frac1\lambda))$.

*Một phép phân tích.* Cho $f$ là một hàm Schwartz với $f(0) = 0$. Ta khẳng định rằng $f = \sum_j y_j g_j$ với các hàm Schwartz $g_j$. Ta có
$$ f(y) = \int_0^1 \frac{d}{dt} f(ty) \, dt = \sum_{j=1}^n y_j \int_0^1 \partial_j f(ty) \, dt , \qquad f(y) = \sum_{j=1}^n y_j \, \frac{y_j \, f(y)}{|y|^2} \quad (y \ne 0) . $$
Các thừa số của công thức thứ nhất trơn nhưng giảm chậm. Công thức thứ hai tốt ở xa $0$. Vì vậy ta lấy $\eta \in C_c^\infty(\mathbb{R}^n)$ với $\eta = 1$ ở gần $0$, nhân công thức thứ nhất với $\eta$ và công thức thứ hai với $1 - \eta$, rồi cộng lại.

*Một bước.* Ta áp dụng điều này cho $f(y) = b(y) - b(0) e^{-|y|^2}$. Vì $\partial_j Q = \pm 2 y_j$, tích phân từng phần theo biến $y_j$ cho $\int e^{i\lambda Q} \, y_j \, g_j \, dy = \mp \frac{1}{2i\lambda} \int e^{i\lambda Q} \, \partial_j g_j \, dy$. Vậy tích phân của $e^{i\lambda Q} b$ là số hạng chính với sai số $O(\lambda^{-n/2-1})$, cộng với $\frac1\lambda$ nhân các tích phân cùng loại ứng với các hàm Schwartz $\partial_j g_j$. Còn phải chứng minh rằng các tích phân này là $O(\lambda^{-n/2})$. Ta lặp lại bước trên với $\partial_j g_j$ thay cho $b$, tất cả $N \ge \frac n2$ lần. Các số hạng Gauss có các cấp $\lambda^{-n/2}, \lambda^{-n/2 - 1}, \dots$, còn các tích phân cuối cùng có thừa số $\lambda^{-N}$ và bị chặn bởi chuẩn $L^1$ của các biên độ của chúng. Điều này chứng minh @eq:hos-quadratic.

*Các hằng số đều.* Các hàm $g_j$ phụ thuộc tuyến tính vào $b$. Các đạo hàm của chúng, nhân với các lũy thừa của $1 + |y|$, bị chặn theo hữu hạn đạo hàm của $b$ và bán kính của hình cầu. Sau mỗi bước điều đó vẫn đúng. Vậy hằng số chỉ phụ thuộc vào các cận chung của hữu hạn đạo hàm và vào hình cầu.
:::

## Bổ đề Morse

Một điểm tới hạn $x_0$ của $\varphi$ là *không suy biến* nếu ma trận Hesse $D^2 \varphi(x_0)$ khả nghịch. Ký số $\operatorname{sgn} H$ của một ma trận đối xứng khả nghịch $H$ là số các trị riêng dương của nó trừ đi số các trị riêng âm. Ở gần một điểm như vậy, một phép đổi biến đưa $\varphi$ về pha mẫu. Trong mục sau pha phụ thuộc vào một hướng, nên ta cần các tham số.

::: lemma lem:hos-morse (Bổ đề Morse với tham số) {lean="none: new; Mathlib has no lemma of Morse"}
Cho $\varphi(x, z)$ thực và trơn ở gần $(x_0, z_0) \in \mathbb{R}^n \times \mathbb{R}^m$, với $\nabla_x \varphi(x_0, z_0) = 0$ và ma trận Hesse khả nghịch $H = D_x^2 \varphi(x_0, z_0)$. Khi đó có các hình cầu mở $V \ni x_0$ và $Z \ni z_0$ và các ánh xạ trơn $x_c \colon Z \to V$ và $y \colon V \times Z \to \mathbb{R}^n$ có các tính chất sau với mỗi $z \in Z$.

1. Điểm $x_c(z)$ là điểm tới hạn duy nhất của $\varphi(\cdot, z)$ trong $V$, và $x_c(z_0) = x_0$.
2. Ánh xạ $y(\cdot, z)$ là đơn ánh trên $V$, và ánh xạ ngược của nó trơn theo cả hai biến trên tập mở $\{(y(x, z), z) : x \in V, z \in Z\}$.
3. Với các dấu của $H$ trong @eq:hos-model, $\varphi(x, z) = \varphi(x_c(z), z) + Q(y(x, z))$ với $x \in V$. Nói riêng $y(x_c(z), z) = 0$.
4. Tại $x = x_c(z)$ ta có $|{\det D_x y}| = 2^{-n/2} \, |{\det D_x^2 \varphi}|^{1/2}$.
:::

Chứng minh là @exr:hos-morse, và lời giải của bài này đầy đủ. Bước chính là một căn bậc hai của ma trận. Công thức Taylor cho $\varphi = \varphi(x_c) + (x - x_c) \cdot B (x - x_c)$ với một ma trận đối xứng $B(x, z)$ trơn. Đặt $B_0 = B(x_0, z_0) = \frac12 H$. Với $B$ gần $B_0$ chuỗi lũy thừa của căn bậc hai cho một ma trận trơn
$$ R = (B_0^{-1} B)^{1/2} = \sum_{k \ge 0} \binom{1/2}{k} (B_0^{-1} B - 1)^k , \qquad R^{\mathsf T} B_0 R = B . $$ {#eq:hos-root}
Vậy $R (x - x_c)$ là các tọa độ mà trong đó $\varphi - \varphi(x_c)$ là dạng toàn phương cố định của $B_0$. Một ánh xạ tuyến tính đưa dạng này về $Q$.

## Số hạng chính

::: theorem thm:hos-stationary-phase (Pha dừng trong trường hợp nhiều biến) {lean="none: new; Mathlib has no method of stationary phase"}
1. Cho $\varphi$ thực và trơn trên một tập mở $U \subseteq \mathbb{R}^n$, và cho $a \in C_c^\infty(U)$. Giả sử $x_0$ là điểm tới hạn duy nhất của $\varphi$ trong $\operatorname{supp} a$, với ma trận Hesse khả nghịch $H = D^2 \varphi(x_0)$. Khi đó có một hằng số $C$ sao cho
$$ \Big| I(\lambda) - e^{i\lambda\varphi(x_0)} \, e^{i\pi \operatorname{sgn}(H)/4} \Big( \frac{2\pi}{\lambda} \Big)^{n/2} \frac{a(x_0)}{|{\det H}|^{1/2}} \Big| \le C \lambda^{-n/2 - 1} \qquad (\lambda \ge 1) . $$ {#eq:hos-stationary-phase}
2. Cho $\varphi(x, z)$ như trong @lem:hos-morse. Khi đó có các hình cầu mở $V \ni x_0$ và $Z \ni z_0$ có tính chất sau. Với mỗi $a \in C_c^\infty(V)$ cùng một hằng số $C$ trong @eq:hos-stationary-phase dùng được cho mọi pha $\varphi(\cdot, z)$ với $z \in Z$ và các điểm tới hạn $x_c(z)$ của chúng. Nói riêng, với mọi $z \in Z$ và $\lambda \ge 1$
$$ \Big| \int e^{i\lambda\varphi(x, z)} \, a(x) \, dx \Big| \le C \lambda^{-n/2} . $$ {#eq:hos-uniform}
:::

Dấu trong thừa số pha ứng với $e^{+i\lambda\varphi}$. Với $e^{-i\lambda\varphi}$ thừa số đó là $e^{-i\pi \operatorname{sgn}(H)/4}$. Khi $n = 1$ ký số là số $s$ của @thm:hos-one-variable.

::: proof
*Phần 2.* Gọi $V'$ và $Z'$ là các hình cầu của @lem:hos-morse, và gọi $V$ và $Z$ là các hình cầu có cùng tâm và có bán kính bằng một nửa. Với $a \in C_c^\infty(V)$ và $z \in Z$ ta đặt $y = y(x, z)$. Với ánh xạ ngược $x(y, z)$
$$ \int e^{i\lambda\varphi(x, z)} \, a(x) \, dx = e^{i\lambda\varphi(x_c(z), z)} \int e^{i\lambda Q(y)} \, b_z(y) \, dy , \qquad b_z(y) = a(x(y, z)) \, |{\det D_y x(y, z)}| . $$
Hàm $b_z$, thác triển bằng $0$, thuộc $C_c^\infty(\mathbb{R}^n)$. Tập các điểm $(y(x, z), z)$ với $x \in \operatorname{supp} a$ và $z \in \bar Z$ là compact. Vậy giá của các $b_z$ nằm trong cùng một hình cầu, và các đạo hàm mỗi cấp theo $y$ có một cận chung với $z \in Z$. Theo @lem:hos-quadratic cùng một hằng số dùng được cho mọi $z$. Số hạng chính chứa
$$ \Big( \frac\pi\lambda \Big)^{n/2} b_z(0) = \Big( \frac\pi\lambda \Big)^{n/2} \frac{a(x_c(z))}{|{\det D_x y(x_c(z), z)}|} = \Big( \frac{2\pi}{\lambda} \Big)^{n/2} \frac{a(x_c(z))}{|{\det D_x^2 \varphi(x_c(z), z)}|^{1/2}} $$
theo phần 4 của @lem:hos-morse. Điều này chứng minh phần 2, vì số hạng chính bị chặn bởi $C\lambda^{-n/2}$.

*Phần 1.* Ta dùng phần 2 khi không có tham số. Cho $\eta \in C_c^\infty(V)$ bằng $1$ ở gần $x_0$. Biên độ $\eta a$ cho số hạng chính theo phần 2. Giá của $(1 - \eta) a$ không chứa điểm tới hạn nào, và @thm:hos-nonstationary với $N \ge \frac n2 + 1$ chặn tích phân của nó bởi $C\lambda^{-n/2-1}$.
:::

::: remark rem:hos-series (Chuỗi đầy đủ)
Trong phần 1 của định lý có các số $c_0, c_1, \dots$ sao cho với mỗi $N$
$$ I(\lambda) = e^{i\lambda\varphi(x_0)} \, \lambda^{-n/2} \Big( \sum_{j=0}^{N-1} c_j \lambda^{-j} + O(\lambda^{-N}) \Big) \qquad (\lambda \ge 1) . $$
Số $c_j$ phụ thuộc tuyến tính vào các đạo hàm của $a$ tại $x_0$ đến cấp $2j$, với các hệ số tính từ các đạo hàm của $\varphi$ [@hormander1983, Theorem 7.7.5]. Ta không dùng chuỗi này.
:::

Nếu ma trận Hesse không khả nghịch, cấp có thể lớn hơn. Với $\varphi(x) = x_1^2 + x_2^4$ và $a(x) = a_1(x_1) \, a_2(x_2)$ sao cho $a(0) \ne 0$, tích phân là một tích, và nó có cấp $\lambda^{-1/2 - 1/4}$ thay cho $\lambda^{-1}$.

::: check chk:hos-several-variables
1. Tính số hạng chính với $\varphi(x) = |x|^2$ trên $\mathbb{R}^n$ và với $\varphi(x) = -|x|^2$.
2. Trong @eq:hos-root hãy kiểm tra rằng $R^{\mathsf T} B_0 = B_0 R$. Từ đó suy ra $R^{\mathsf T} B_0 R = B$ như thế nào?
3. Trong phần 2 của định lý, vì sao hằng số không phụ thuộc vào $z$, mặc dù $x_c(z)$ di chuyển?
:::
