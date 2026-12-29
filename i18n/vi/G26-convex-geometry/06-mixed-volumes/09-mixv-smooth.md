---
title: "Các vật thể trơn"
source: content/G26-convex-geometry/06-mixed-volumes/09-mixv-smooth.md
source_hash: "7a8ce6c1"
translator: agent
reviewed_by: ""
---

Khi hàm tựa có đạo hàm cấp hai, các độ đo diện tích hỗn hợp có mật độ, và thể tích là một tích phân trên mặt cầu. Ta dùng các sự kiện nêu sau @def:cbod-smooth-body: nếu $h$ là hàm tựa của một vật thể và thuộc lớp $C^2$ trên $\mathbb{R}^n \setminus \{0\}$, thì $D^2 h(u) u = 0$. Vì $D^2 h(u)$ đối xứng, ta có $\langle D^2 h(u) w, u \rangle = \langle w, D^2 h(u) u \rangle = 0$, nên $D^2 h(u)$ biến $u^\perp$ vào $u^\perp$. Ta viết $H_K(u)$ cho thu hẹp của $D^2 h_K(u)$ lên $u^\perp$, một ánh xạ tuyến tính đối xứng của $u^\perp$. Vì $h_K$ lồi, $H_K(u)$ nửa xác định dương.

Với hình cầu $rB$, ta có $h = r|x|$ và $H(u) = rI$, nên $\det H(u) = r^{n-1}$. Khi đó $\frac{1}{n} \int_{S^{n-1}} h \det H \, d\sigma = \frac{1}{n} \, r^n \, \sigma(S^{n-1}) = \kappa_n r^n$, thể tích của $rB$. Định lý dưới đây nói rằng đây là một quy tắc chung.

## Các biệt thức hỗn hợp

Cho $A_1 = \operatorname{diag}(a_1, a_2)$ và $A_2 = \operatorname{diag}(b_1, b_2)$. Khi đó
$$ \det(\lambda_1 A_1 + \lambda_2 A_2) = a_1 a_2 \lambda_1^2 + (a_1 b_2 + a_2 b_1) \lambda_1 \lambda_2 + b_1 b_2 \lambda_2^2 . $$
Hệ số ở giữa, chia đều làm hai nửa cho $\lambda_1 \lambda_2$ và $\lambda_2 \lambda_1$, cho $(a_1 b_2 + a_2 b_1)/2$. Đây là vĩnh thức của ma trận các phần tử chia cho $2!$, như với các hộp trong @prop:mixv-boxes.

::: definition def:mixv-mixed-discriminant (Biệt thức hỗn hợp) {lean="none: Mathlib không có biệt thức hỗn hợp"}
Cho $E$ là một không gian vectơ thực có số chiều $k$, và cho $A_1, \dots, A_m$ là các ánh xạ tuyến tính của $E$. Hàm $\det(\lambda_1 A_1 + \dots + \lambda_m A_m)$ là một đa thức thuần nhất bậc $k$ theo $\lambda$, nên nó có đúng một khai triển
$$ \det\Big( \sum_{i=1}^m \lambda_i A_i \Big) = \sum_{i_1, \dots, i_k = 1}^m \lambda_{i_1} \cdots \lambda_{i_k} \, D(A_{i_1}, \dots, A_{i_k}) $$
với các hệ số không đổi khi hoán vị các chỉ số. Số $D(A_1, \dots, A_k)$ là **biệt thức hỗn hợp** của $A_1, \dots, A_k$.
:::

Chứng minh của @prop:mixv-alternating chỉ dùng một đa thức thuần nhất có các hệ số đối xứng. Với $\det$ thay cho $\operatorname{vol}$, nó cho $D(A, \dots, A) = \det A$, nó cho thấy $D(A_1, \dots, A_k)$ không phụ thuộc vào các ánh xạ khác trong danh sách, và nó cho
$$ k! \, D(A_1, \dots, A_k) = \sum_{\varnothing \ne J \subseteq \{1, \dots, k\}} (-1)^{k - |J|} \det\Big( \sum_{j \in J} A_j \Big) . $$

## Thể tích từ các đạo hàm cấp hai

::: theorem thm:mixv-smooth (Thể tích hỗn hợp của các vật thể trơn) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $n \ge 2$, và cho $K$ là một vật thể lồi trong $\mathbb{R}^n$ sao cho $h_K$ thuộc lớp $C^2$ trên $\mathbb{R}^n \setminus \{0\}$.

1. $S_K$ có mật độ $\det H_K$ đối với $\sigma$. Nghĩa là, mọi vật thể lồi $L$ thỏa mãn
   $$ n V(K, \dots, K, L) = \int_{S^{n-1}} h_L(u) \det H_K(u) \, d\sigma(u) . $$ {#eq:mixv-smooth}
2. $\operatorname{vol}(K) = \frac{1}{n} \int_{S^{n-1}} h_K \det H_K \, d\sigma$.
3. Nếu $h_{K_1}, \dots, h_{K_{n-1}}$ thuộc lớp $C^2$ trên $\mathbb{R}^n \setminus \{0\}$, thì $S(K_1, \dots, K_{n-1}, \cdot)$ có mật độ $u \mapsto D(H_{K_1}(u), \dots, H_{K_{n-1}}(u))$ đối với $\sigma$.
:::

Trong mặt phẳng, viết $g(\theta) = h_K(\cos\theta, \sin\theta)$ và $u' = (-\sin\theta, \cos\theta)$. Khi đó $g' = \langle \nabla h_K(u), u' \rangle$ và $g'' = \langle D^2 h_K(u) u', u' \rangle - \langle \nabla h_K(u), u \rangle$. Theo quy tắc Euler (@prop:euler-homogeneous), số hạng cuối bằng $g$, nên $\det H_K(u) = g + g''$, và phần 2 có dạng $\operatorname{area}(K) = \frac{1}{2} \int_0^{2\pi} g (g + g'') \, d\theta$.

::: proof
Bước 1. Cho $H_K(u)$ xác định dương với mỗi $u$, cho $h_L$ thuộc lớp $C^2$ trên $\mathbb{R}^n \setminus \{0\}$, và cho $0 \in \operatorname{int} L$. Đặt $K_s = K + sL$ với $s \ge 0$. Khi đó $h_{K_s} = h_K + s h_L$, và $H_{K_s} = H_K + s H_L$ xác định dương. Đặt $\Phi(s, u) = \nabla h_{K_s}(u)$. Theo @cor:cbod-gradient, $F(K_s, u)$ chỉ gồm một điểm $\Phi(s, u)$.

Mỗi điểm biên $x$ của $K_s$ nằm trên một siêu phẳng tựa (@thm:cvxh-support), nên $x = \Phi(s, u)$ với một vectơ đơn vị $u$ nào đó. Ta chứng minh rằng $u$ được xác định duy nhất. Cho $x = \Phi(s, u) = \Phi(s, v)$ với $v \ne u$. Nếu $v = -u$, thì $K_s$ nằm trong một siêu phẳng, nên $K_s = F(K_s, u) = \{x\}$, và $h_{K_s}$ tuyến tính, điều này sai. Trong trường hợp còn lại, các vectơ đơn vị $w(\tau)$ trên cung từ $u$ đến $v$ nằm trong nón lồi $N(K_s, x)$, nên $\nabla h_{K_s}(w(\tau)) = x$ với mọi $\tau$. Lấy đạo hàm theo $\tau$, ta được $D^2 h_{K_s}(w) w' = 0$ với $0 \ne w' \perp w$, điều này sai.

Cho $\rho B \subseteq L$. Với $s < s'$, ta có $K_s + (s' - s) \rho B \subseteq K_{s'}$, nên $K_s \subseteq \operatorname{int} K_{s'}$. Cho $x \in \operatorname{int} K_t \setminus K$. Vì $h_L \ge 0$, hàm $h_{K_s} = h_K + s h_L$ tăng theo $s$, nên tập các $s$ có $x \in K_s$ là một khoảng $[s_0, \infty)$. Nếu $x + \varepsilon B \subseteq K_s$ và $L \subseteq RB$, thì $\langle x, \cdot \rangle + \varepsilon \le h_{K_{s'}} + (s - s') R$, nên $x \in K_{s'}$ khi $s - s' \le \varepsilon / R$, theo @prop:cbod-support-rules. Vậy $0 < s_0 < t$ và $x \in \partial K_{s_0}$. Theo bao hàm thức ở trên, không có hai giá trị $s$ khác nhau cùng cho $x \in \partial K_s$. Ngược lại, $\Phi(s, u) \in \partial K_s$ nằm trong $\operatorname{int} K_t$ và không nằm trong $K \subseteq \operatorname{int} K_s$. Tóm lại, $\Phi$ là một song ánh từ $(0, t) \times S^{n-1}$ lên tập mở $V = \operatorname{int} K_t \setminus K$.

Đặt $U = \{y : 1 < |y| < 1 + t\}$ và $\Psi(y) = \Phi(|y| - 1, y/|y|)$, một song ánh lớp $C^1$ từ $U$ lên $V$. Tại $y = ru$ với $r = 1 + s$, đạo hàm theo hướng $u$ là $\nabla h_L(u)$, và $\langle \nabla h_L(u), u \rangle = h_L(u)$ theo quy tắc Euler. Đạo hàm theo hướng $w \in u^\perp$ là $H_{K_s}(u) w / r \in u^\perp$. Trong một cơ sở trực chuẩn $u, w_2, \dots, w_n$, ma trận của $D\Psi(ru)$ là tam giác khối, và
$$ \det D\Psi(ru) = h_L(u) \, r^{1-n} \det H_{K_s}(u) > 0 . $$
Theo @thm:inverse-function, $\Psi$ là một vi phôi lớp $C^1$ từ $U$ lên $V$. Khi đó @thm:cvar-change-of-variables và @thm:cvar-polar cho
$$ \operatorname{vol}(V) = \int_1^{1+t} \!\! \int_{S^{n-1}} \det D\Psi(ru) \, r^{n-1} \, d\sigma \, dr = \int_0^t g(s) \, ds , $$
trong đó $g(s) = \int_{S^{n-1}} h_L \det(H_K + s H_L) \, d\sigma$. Vì $K_{t'} \subseteq \operatorname{int} K_t$ với $t' < t$ và thể tích liên tục (@prop:cbod-volume), ta có $\operatorname{vol}(V) = \operatorname{vol}(K_t) - \operatorname{vol}(K)$. Hàm $g$ là một đa thức theo $s$. Chia cho $t$ và cho $t \downarrow 0$. Theo @eq:mixv-binomial, vế trái dần tới $nV(K[n-1], L)$, và vế phải dần tới $g(0)$. Đây là @eq:mixv-smooth.

Bước 2. Ta bỏ các giả thiết thêm. Với $K$ tổng quát, áp dụng Bước 1 cho $K + \varepsilon B$, với $H_{K + \varepsilon B} = H_K + \varepsilon I$, và cho $\varepsilon \downarrow 0$. Cả hai vế đều hội tụ, theo phần 5 của @thm:mixv-rules và theo sự hội tụ đều trên mặt cầu. Với $L = B + x$ và $|x| < 1$, phần 3 của @thm:mixv-rules cho $\int \langle x, u \rangle \det H_K \, d\sigma = 0$, nên đẳng thức này đúng với mọi $x$. Với $c \in L$, vật thể $L - c + B$ có $0$ là điểm trong, và phần 2 và phần 3 của @thm:mixv-rules cho @eq:mixv-smooth đối với $L$. Với $L$ tổng quát, dùng @thm:cbod-smooth-approximation, @prop:cbod-metric và phần 5 của @thm:mixv-rules. Cuối cùng, $\det H_K \, \sigma$ là một độ đo Borel hữu hạn, nên nó là $S_K$ theo tính duy nhất trong @thm:mixv-area-measure. Phần 2 là phần 1 với $L = K$.

Bước 3. Cho $\lambda \in [0, \infty)^{n-1}$ và $K = \sum \lambda_i K_i$, nên $H_K = \sum \lambda_i H_{K_i}$. Với một tập Borel $\omega$, phần 4 của @thm:mixv-area-measure cho
$$ S_K(\omega) = \sum_{i_1, \dots, i_{n-1}} \lambda_{i_1} \cdots \lambda_{i_{n-1}} S(K_{i_1}, \dots, K_{i_{n-1}}, \omega) , $$
và phần 1 cho
$$ S_K(\omega) = \int_\omega \det(H_K) \, d\sigma = \sum_{i_1, \dots, i_{n-1}} \lambda_{i_1} \cdots \lambda_{i_{n-1}} \int_\omega D(H_{K_{i_1}}, \dots, H_{K_{i_{n-1}}}) \, d\sigma . $$
Hai đa thức này bằng nhau trên một tập mở và có các hệ số đối xứng, nên các hệ số bằng nhau. Hệ số của $\lambda_1 \cdots \lambda_{n-1}$ cho phần 3.
:::

Bước 3 dùng @eq:mixv-smooth cho mọi vật thể $L$, không chỉ dùng công thức thể tích của phần 2. Phần 3 với $K_2 = \dots = K_{n-1} = B$ và $n = 3$ cho mật độ $D(H_K, I) = \frac{1}{2} \operatorname{tr} H_K$ của $S(K, B, \cdot)$.

::: example ex:mixv-ellipse (Diện tích của một hình elip)
Cho $a, b > 0$, cho $A = \operatorname{diag}(a, b)$, và cho $E = A(B)$, hình elip có các bán trục $a$ và $b$ nằm trên các trục tọa độ. Vì $A$ đối xứng, ta có $h_E(x) = \max_{|y| \le 1} \langle Ay, x \rangle = \max_{|y| \le 1} \langle y, Ax \rangle = |Ax|$. Vậy
$$ h_E(x) = (a^2 x_1^2 + b^2 x_2^2)^{1/2} , \qquad \nabla h_E(x) = \frac{A^2 x}{|Ax|} , \qquad D^2 h_E(x) = \frac{A^2}{|Ax|} - \frac{(A^2 x)(A^2 x)^{\mathsf T}}{|Ax|^3} . $$
Biểu thức dưới dấu căn dương với $x \ne 0$, nên $h_E$ thuộc lớp $C^\infty$ trên $\mathbb{R}^2 \setminus \{0\}$, và @thm:mixv-smooth áp dụng được.

Đặt $u = (c, s) = (\cos\theta, \sin\theta)$ và $u' = (-s, c)$. Khi đó $g(\theta) = |Au| = (a^2 c^2 + b^2 s^2)^{1/2}$, $|Au'|^2 = a^2 s^2 + b^2 c^2$ và $\langle A^2 u, u' \rangle = (b^2 - a^2) sc$. Theo đoạn văn sau @thm:mixv-smooth, $\det H_E(u) = g + g'' = \langle D^2 h_E(u) u', u' \rangle$, nên
$$ g^3 \det H_E(u) = (a^2 s^2 + b^2 c^2)(a^2 c^2 + b^2 s^2) - (b^2 - a^2)^2 s^2 c^2 = a^2 b^2 (s^4 + 2 s^2 c^2 + c^4) = a^2 b^2 . $$
Khi đó phần 2 của @thm:mixv-smooth cho
$$ \operatorname{area}(E) = \frac{1}{2} \int_0^{2\pi} g \, \frac{a^2 b^2}{g^3} \, d\theta = \frac{a^2 b^2}{2} \int_0^{2\pi} \frac{d\theta}{a^2 \cos^2\theta + b^2 \sin^2\theta} . $$
Để tìm tích phân cuối, đặt $F = A^{-1}(B) = \{x : |Ax| \le 1\}$. Một điểm $r u$ với $r > 0$ nằm trong $F$ khi và chỉ khi $r \le 1/g(\theta)$. Vậy @thm:cvar-polar, áp dụng cho hàm chỉ thị của $F$, cho $\operatorname{area}(F) = \int_0^{2\pi} \int_0^{1/g} r \, dr \, d\theta = \frac{1}{2} \int_0^{2\pi} g^{-2} \, d\theta$. Theo @thm:cvar-linear, $\operatorname{area}(F) = \pi / (ab)$. Vậy tích phân bằng $2\pi/(ab)$, và $\operatorname{area}(E) = \pi ab$.

Giá trị này cũng bằng $|\det A| \operatorname{area}(B)$, giá trị mà @thm:cvar-linear cho đối với $E$. Vậy ví dụ này kiểm tra phần 2 của @thm:mixv-smooth; nó không phải là một cách mới để tìm diện tích. Mật độ $\det H_E = a^2 b^2 / g^3$ không là hằng số, nên $S_E$ không là một bội của $\sigma$, trừ khi $a = b$.
:::

::: check chk:mixv-smooth

1. Tính $D(A_1, A_2)$ với $A_1 = \operatorname{diag}(1, 2)$ và $A_2 = \operatorname{diag}(3, 5)$ bằng công thức tổng đan dấu.
2. Cho $K$ là hình tròn bán kính $r$ có tâm $c$. Tìm $g(\theta)$ và kiểm tra dạng phẳng của phần 2.
3. Chứng minh rằng $D(A, I) = \frac{1}{2} \operatorname{tr} A$ với các ma trận $A$ cỡ $2 \times 2$.
:::
