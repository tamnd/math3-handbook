---
title: "Hàm chắn cho nón"
source: content/C17-convex-analysis/11-self-concordant-barriers/05-scbr-cones.md
source_hash: "aa8df9b2"
translator: agent
reviewed_by: ""
---

Hàm chắn $-\sum_i \log x_i$ của $\mathbb{R}^n_+$ có một dạng đặc biệt: $\phi(tx) = \phi(x) - n \log t$ với $t > 0$. Gradient $-\phi'(x) = (1/x_1, \dots, 1/x_n)$ của nó lại là một điểm của góc tọa độ mở, nên ánh xạ gradient biến nón thành nón đối ngẫu của nó. [[conic-program|Các quy hoạch nón]] (Chương 8) cần hàm chắn cho một nón $K$ và cho $K^*$ cùng một lúc. Có phải mọi hàm chắn với tính thuần nhất này đều cho một hàm chắn của $K^*$ không?

Trong mục này $K \subseteq \mathbb{R}^n$ là một nón chính thường (@def:cprg-proper-cone), và $K^* = \{ s : \langle s, y \rangle \ge 0 \text{ với mọi } y \in K \}$ là [[dual-cone|nón đối ngẫu]] của nó. Theo [[bipolar-theorem|định lý song cực]] (@thm:csep-bipolar), $K^{**} = K$.

::: lemma lem:scbr-dual-cone (Phần trong của nón đối ngẫu) {lean="none: Mathlib có ProperCone và đối ngẫu của nó, nhưng không có mô tả này của phần trong"}
Nón $K^*$ là chính thường. Với $s \in \mathbb{R}^n$, các khẳng định sau tương đương: (a) $s \in \operatorname{int} K^*$; (b) $\langle s, y \rangle > 0$ với mọi $y \in K \setminus \{0\}$; (c) có $c > 0$ sao cho $\langle s, y \rangle \ge c \lVert y \rVert$ với mọi $y \in K$. Điều tương tự đúng khi đổi chỗ $K$ và $K^*$.
:::

::: proof
$K^*$ là một [[convex-cone|nón lồi]] đóng. Nếu $\pm s \in K^*$ thì $\langle s, \cdot \rangle = 0$ trên $K$, do đó trên bao tuyến tính của $K$, và bao này là $\mathbb{R}^n$ vì $K$ có điểm trong. Vậy $s = 0$. Nếu $K^*$ không có điểm trong thì bao afin của nó là một không gian con thực sự, vì $n + 1$ điểm độc lập afin căng một đơn hình có điểm trong. Vậy $K^* \subseteq \{ s : \langle v, s \rangle = 0 \}$ với một $v \ne 0$ nào đó. Khi đó $\pm v \in K^{**} = K$, trái với tính nhọn.

(a) suy ra (b): nếu $s - \varepsilon y \in K^*$ thì $\langle s, y \rangle \ge \varepsilon \lVert y \rVert^2$. (b) suy ra (c) với $c$ là giá trị nhỏ nhất của $\langle s, \cdot \rangle$ trên tập compact gồm các vectơ đơn vị của $K$. (c) suy ra (a): nếu $\lVert s' - s \rVert < c$ thì $\langle s', y \rangle \ge (c - \lVert s' - s \rVert) \lVert y \rVert \ge 0$ trên $K$. Vì $K^{**} = K$, ta có thể đổi vai trò của hai nón.
:::

::: definition def:scbr-log-homogeneous (Hàm chắn thuần nhất lôgarit) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $\nu > 0$. Một hàm tự tương hợp đóng $\phi$ trên $\operatorname{int} K$ là một **hàm chắn thuần nhất lôgarit** với tham số $\nu$ cho $K$ nếu
$$ \phi(tx) = \phi(x) - \nu \log t \qquad \text{với mọi } x \in \operatorname{int} K , \ t > 0 . $$
:::

Tên gọi này báo trước kết quả tiếp theo: một hàm $\phi$ như vậy là một $\nu$-hàm chắn.

::: proposition prop:scbr-homogeneous (Các đẳng thức cho hàm chắn thuần nhất) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $\phi$ là một hàm chắn thuần nhất lôgarit với tham số $\nu$ cho $K$, và $x \in \operatorname{int} K$.

1. $\langle \phi'(x), x \rangle = -\nu$, $\phi''(x) x = -\phi'(x)$, và $\lVert x \rVert_x^2 = \nu$.
2. $\phi$ là một $\nu$-hàm chắn không suy biến, và $\lambda(x) = \sqrt\nu$.
3. $\langle -\phi'(x), y \rangle \ge \lVert y \rVert_x$ với mọi $y \in K$, và $-\phi'(x) \in \operatorname{int} K^*$.
:::

::: proof
Phần 1. Lấy đạo hàm của $\phi(tx) = \phi(x) - \nu \log t$ theo $t$ tại $t = 1$. Ta được $\langle \phi'(x), x \rangle = -\nu$. Gradient theo $x$ của hai vế cho $t \phi'(tx) = \phi'(x)$. Lấy đạo hàm đẳng thức này theo $t$ tại $t = 1$: $\phi'(x) + \phi''(x) x = 0$. Khi đó $\lVert x \rVert_x^2 = \langle \phi''(x) x, x \rangle = -\langle \phi'(x), x \rangle = \nu$.

Phần 2. Theo phần 1 và bất đẳng thức Cauchy-Schwarz cho dạng $\langle \phi''(x) u, v \rangle$, ta được $\lvert \langle \phi'(x), h \rangle \rvert = \lvert \langle \phi''(x) x, h \rangle \rvert \le \lVert x \rVert_x \lVert h \rVert_x = \sqrt\nu \, \lVert h \rVert_x$. Vậy $\phi$ là một $\nu$-hàm chắn. Nếu $\phi''(x) h = 0$ với $h \ne 0$, bước 2 của chứng minh của @thm:scbr-dikin cho thấy đường thẳng $x + \mathbb{R} h$ nằm trong $K$. Khi đó $\pm h = \lim_{t \to \infty} (x \pm th)/t \in K$, trái với tính nhọn. Cuối cùng $\phi''(x)^{-1} \phi'(x) = -x$, nên $\lambda(x)^2 = -\langle \phi'(x), x \rangle = \nu$.

Phần 3. Cho $y \in K$ và $r = \lVert y \rVert_x$. Với $t > 0$, điểm $z = x + ty$ nằm trong $\operatorname{int} K$, và $z + sy$ cũng vậy với mọi $s > 0$. Tính nửa bị chặn (@prop:scbr-semiboundedness) tại $z$ cho $s \langle \phi'(z), y \rangle \le \nu$ với mọi $s > 0$, nên $\langle \phi'(z), y \rangle \le 0$. Phần 3 của @thm:scbr-dikin áp dụng cho cặp $x, z$ cho ta
$$ \langle \phi'(z) - \phi'(x), y \rangle \ge \frac1t \cdot \frac{t^2 r^2}{1 + tr} = r - \frac{r}{1 + tr} . $$
Do đó $\langle -\phi'(x), y \rangle \ge r - r/(1 + tr)$ với mọi $t > 0$, và cho $t \to \infty$ ta được cận cần tìm. Vì $\phi''(x) \succ 0$, có $c > 0$ sao cho $\lVert y \rVert_x \ge c \lVert y \rVert$. Vậy (c) của @lem:scbr-dual-cone đúng cho $-\phi'(x)$.
:::

## Hàm chắn liên hợp

Với $s \in \mathbb{R}^n$, đặt
$$ \phi_*(s) = \sup \{ -\langle s, x \rangle - \phi(x) : x \in \operatorname{int} K \} . $$
Đây là [[convex-conjugate|hàm liên hợp]] của $\phi$ (@def:lcvf-conjugate) tại $-s$. Dấu trừ làm cho $\phi_*$ sống trên $K^*$ chứ không phải trên $-K^*$.

::: theorem thm:scbr-conjugate (Hàm chắn liên hợp) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $\phi$ là một hàm chắn thuần nhất lôgarit với tham số $\nu$ cho $K$. Khi đó $\phi_*$ hữu hạn tại đúng các điểm của $\operatorname{int} K^*$, và trên đó nó là một hàm chắn thuần nhất lôgarit với tham số $\nu$ cho $K^*$. Ánh xạ $x \mapsto -\phi'(x)$ là một song ánh từ $\operatorname{int} K$ lên $\operatorname{int} K^*$, với ánh xạ ngược $s \mapsto -\phi_*'(s)$, và $\phi_*''(-\phi'(x)) = \phi''(x)^{-1}$.
:::

Ta gọi $\phi_*$ là **hàm chắn liên hợp** của $\phi$.

::: proof
*Bước 1: $s \in \operatorname{int} K^*$.* Theo @lem:scbr-dual-cone, có $c > 0$ sao cho $\langle s, y \rangle \ge c \lVert y \rVert$ trên $K$. Đặt $g(x) = \langle s, x \rangle + \phi(x)$. Cố định $\hat x \in \operatorname{int} K$. Với một vectơ đơn vị $u \in \operatorname{int} K$, tính lồi cho $\phi(u) \ge \phi(\hat x) - \lVert \phi'(\hat x) \rVert (1 + \lVert \hat x \rVert) = m$. Cùng với tính thuần nhất, $g(tu) \ge ct - \nu \log t + m$. Vậy $g(x) \to \infty$ khi $\lVert x \rVert \to \infty$, và tập $\{ g \le g(\hat x) \}$ bị chặn. Tập này đóng trong $\mathbb{R}^n$ vì $g$ đóng. Vậy $g$ có một điểm cực tiểu $x$, với $\phi'(x) = -s$. Điểm này là duy nhất, vì $\phi'' \succ 0$ (@prop:scbr-homogeneous). Do đó $\phi_*(s) = -\langle s, x \rangle - \phi(x)$ hữu hạn.

*Bước 2: $s \notin K^*$.* Có một $y \in K$ với $\langle s, y \rangle < 0$. Trong chứng minh của @prop:scbr-homogeneous ta đã thấy $\langle \phi'(\hat x + ty), y \rangle \le 0$, nên $\phi(\hat x + ty) \le \phi(\hat x)$ với $t \ge 0$. Khi đó $-\langle s, \hat x + ty \rangle - \phi(\hat x + ty) \to \infty$, và $\phi_*(s) = \infty$.

*Bước 3: $s \in K^* \setminus \operatorname{int} K^*$.* Theo @lem:scbr-dual-cone, có một $y \in K \setminus \{0\}$ với $\langle s, y \rangle = 0$. Cố định $e \in \operatorname{int} K$. Theo tính thuần nhất, $\phi(e + ty) = H(1/t)$, với $H(\varepsilon) = \phi(y + \varepsilon e) + \nu \log \varepsilon$ khi $\varepsilon > 0$. Với $z = y + \varepsilon e$ và $\varepsilon \langle \phi'(z), e \rangle = \langle \phi'(z), z - y \rangle = -\nu - \langle \phi'(z), y \rangle$,
$$ H'(\varepsilon) = \langle \phi'(z), e \rangle + \frac{\nu}{\varepsilon} = \frac{1}{\varepsilon} \langle -\phi'(z), y \rangle \ge \frac{\lVert y \rVert_z}{\varepsilon} $$
theo phần 3 của @prop:scbr-homogeneous. Vì $K$ đóng và $-y \notin K$, ta cũng có $\varepsilon e - y = z - 2y \notin K$ với $\varepsilon$ nhỏ, chẳng hạn $\varepsilon \le \varepsilon_0$. Khi đó $\lVert 2y \rVert_z \ge 1$ theo @thm:scbr-dikin. Vậy $H' \ge 1/(2\varepsilon)$ trên $(0, \varepsilon_0]$, và $H(\varepsilon) \le H(\varepsilon_0) - \frac12 \log (\varepsilon_0/\varepsilon) \to -\infty$ khi $\varepsilon \to 0$. Do đó $-\langle s, e + ty \rangle - \phi(e + ty) = -\langle s, e \rangle - H(1/t) \to \infty$.

*Bước 4: tính trơn.* Theo phần 3 của @prop:scbr-homogeneous và bước 1, $\Phi(x) = -\phi'(x)$ ánh xạ $\operatorname{int} K$ lên $\operatorname{int} K^*$, và nó đơn ánh do tính duy nhất trong bước 1. Đạo hàm $-\phi''(x)$ của nó khả nghịch. Theo định lý hàm ngược (@thm:bder-inverse-function), ánh xạ ngược $x(s)$ thuộc lớp $C^1$ với $D x(s) = -\phi''(x(s))^{-1}$. Vế phải thuộc lớp $C^1$, nên $x(s)$ thuộc lớp $C^2$. Từ $\phi_*(s) = -\langle s, x(s) \rangle - \phi(x(s))$ và $\phi'(x(s)) = -s$ ta được $\phi_*'(s) = -x(s)$. Vậy $\phi_*$ thuộc lớp $C^3$, với $\phi_*''(s) = \phi''(x(s))^{-1} \succ 0$.

*Bước 5: tính tự tương hợp.* Đặt $H = \phi''(x)$ tại $x = x(s)$, cho $k \in \mathbb{R}^n$ và $h = H^{-1} k$. Đạo hàm của $A^{-1}$ theo một hướng là $-A^{-1} (DA) A^{-1}$, và $D x(s) k = -h$. Vậy
$$ D^3 \phi_*(s)[k, k, k] = -\big\langle H^{-1} \big( D^3 \phi(x)[-h, \cdot , \cdot] \big) H^{-1} k, k \big\rangle = D^3 \phi(x)[h, h, h] . $$
Ngoài ra $\langle \phi_*''(s) k, k \rangle = \langle H^{-1} k, k \rangle = \langle H h, h \rangle = \lVert h \rVert_x^2$. Vậy cận $\lvert D^3 \phi(x)[h, h, h] \rvert \le 2 \lVert h \rVert_x^3$ chính là tính tự tương hợp của $\phi_*$ theo hướng $k$.

*Bước 6: tính thuần nhất và tính đóng.* Với $x = x'/t$ ta được $-\langle ts, x \rangle - \phi(x) = -\langle s, x' \rangle - \phi(x') - \nu \log t$, nên $\phi_*(ts) = \phi_*(s) - \nu \log t$. Vì $\phi_*$ là supremum của các hàm afin theo $s$, nó là một hàm lồi đóng trên $\mathbb{R}^n$. Theo các bước từ 1 đến 3, nó hữu hạn tại đúng các điểm của $\operatorname{int} K^*$. Trên đồ thị của nó đóng, và nó trùng với trên đồ thị của thu hẹp lên $\operatorname{int} K^*$.
:::

::: example ex:scbr-orthant-conjugate (Hàm chắn liên hợp của góc tọa độ)
Với $\phi(x) = -\sum_i \log x_i$ và $s > 0$, supremum của $\sum_i (-s_i x_i + \log x_i)$ tách thành $n$ bài toán một biến. Mỗi bài toán đạt giá trị lớn nhất tại $x_i = 1/s_i$, với giá trị $-1 - \log s_i$. Vậy $\phi_*(s) = -\sum_i \log s_i - n$. Sai khác một hằng số, hàm chắn của $\mathbb{R}^n_+$ là liên hợp của chính nó, và song ánh là $x \mapsto (1/x_1, \dots, 1/x_n)$.
:::

## Nón Lorentz và nón nửa xác định

Với [[lorentz-cone|nón Lorentz]] và nón các ma trận nửa xác định dương, C4 chứng minh rằng $-\log(t^2 - \lVert x \rVert^2)$ và $-\log \det X$ lồi và thuần nhất (@prop:ipm-socp-barrier). Ta thêm tính tự tương hợp và tham số.

::: proposition prop:scbr-standard-cones (Hàm chắn của các nón chuẩn) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
1. $\phi(x, t) = -\log(t^2 - \lVert x \rVert^2)$ là một hàm chắn thuần nhất lôgarit với tham số $2$ cho $\mathbb{L}^{n+1}$.
2. $\phi(X) = -\log \det X$ là một hàm chắn thuần nhất lôgarit với tham số $n$ cho $\mathbb{S}^n_+$.
:::

::: proof
Cả hai chứng minh dùng một khuôn mẫu. Giả sử dọc theo mỗi đường thẳng $\phi(z + \tau h) = \phi(z) - \sum_{i=1}^m \log (1 + \mu_i \tau)$ với các $\mu_i$ thực. Khi đó tại $\tau = 0$
$$ \psi' = -\sum_i \mu_i , \qquad \psi'' = \sum_i \mu_i^2 , \qquad \psi''' = -2 \sum_i \mu_i^3 . $$
Vì $\lvert \mu_i \rvert^3 \le (\sum_j \mu_j^2)^{1/2} \mu_i^2$, ta được $\lvert \psi''' \rvert \le 2 \psi''^{3/2}$. Theo bất đẳng thức Cauchy-Schwarz, $\psi'^2 \le m \psi''$.

Phần 1. Cho $z = (x, t)$ với $t > \lVert x \rVert$ và $h = (x_h, t_h)$. Khi đó $q(\tau) = (t + \tau t_h)^2 - \lVert x + \tau x_h \rVert^2 = q_0 + 2b\tau + c\tau^2$ với $q_0 = t^2 - \lVert x \rVert^2 > 0$, $b = t t_h - \langle x, x_h \rangle$ và $c = t_h^2 - \lVert x_h \rVert^2$. Ta khẳng định $b^2 \ge q_0 c$. Đa thức $P(\sigma) = q(\sigma z - h)$, với $q(w) = w_t^2 - \lVert w_x \rVert^2$, bằng $q_0 \sigma^2 - 2b\sigma + c$. Tại $\sigma = t_h/t$, tọa độ cuối của $\sigma z - h$ bằng $0$, nên $P(\sigma) \le 0$. Vì $q_0 > 0$, $P$ có một nghiệm thực, và biệt thức $4b^2 - 4q_0 c$ của nó $\ge 0$. Vậy $q(\tau) = q_0 (1 + \mu_1 \tau)(1 + \mu_2 \tau)$ với $\mu_1, \mu_2$ thực, và khuôn mẫu trên cho tính tự tương hợp và $\nu = 2$. Tại một điểm biên của $\mathbb{L}^{n+1}$ ta có $t = \lVert x \rVert$, nên $q \to 0$ và $\phi \to \infty$. Cuối cùng $q(sz) = s^2 q(z)$ cho $\phi(sz) = \phi(z) - 2 \log s$.

Phần 2. Với $X \succ 0$ và $H$ đối xứng, gọi $\mu_1, \dots, \mu_n$ là các trị riêng của $X^{-1/2} H X^{-1/2}$. Khi đó $\det(X + \tau H) = \det X \prod_i (1 + \mu_i \tau)$, và khuôn mẫu trên cho tính tự tương hợp và $\nu = n$. Tại một điểm biên, $X$ suy biến, nên $\det \to 0$. Cuối cùng $\det(sX) = s^n \det X$.
:::

Tham số của nón Lorentz bằng $2$ trong mọi số chiều. Một ràng buộc nón bậc hai tốn ngang hai bất đẳng thức tuyến tính.

::: example ex:scbr-lorentz-hessian (Ma trận Hesse tại trục)
Cho $\phi = -\log q$ với $q(x, t) = t^2 - \lVert x \rVert^2$, tại $e = (0, 1)$. Ở đây $q(e) = 1$, $q'(e) = (0, 2)$ và $q''(e) = \operatorname{diag}(-2, \dots, -2, 2)$. Từ $\phi'' = -q''/q + q' q'^{\mathsf T}/q^2$,
$$ \phi'(e) = (0, \dots, 0, -2) , \qquad \phi''(e) = \operatorname{diag}(2, \dots, 2, -2) + \operatorname{diag}(0, \dots, 0, 4) = 2I . $$
Vậy $\phi''(e) e = (0, 2) = -\phi'(e)$ và $\lVert e \rVert_e^2 = 2 = \nu$, đúng như @prop:scbr-homogeneous nói. Ellipsoid Dikin $W(e)$ là quả cầu bán kính $1/\sqrt2$ quanh $e$. Nó chạm nón, vì khoảng cách từ $e$ đến đường biên $t = \lVert x \rVert$ là $1/\sqrt2$.
:::

## Nón mũ

Bổ đề tiếp theo xây dựng hàm chắn cho các tập $\{ t < f(u) \}$ nằm dưới một hàm lõm $f$.

::: lemma lem:scbr-hypograph (Hàm chắn cho dưới đồ thị) {lean="none: Mathlib không có các hàm chắn tự tương hợp"}
Cho $\psi$ là một $\mu$-hàm chắn trên một tập lồi mở $U \subseteq \mathbb{R}^m$, với chuẩn địa phương $\lVert \cdot \rVert_{u}$. Cho $f \colon U \to \mathbb{R}$ lõm, thuộc lớp $C^3$ và thỏa mãn
$$ \lvert D^3 f(u)[h, h, h] \rvert \le 3 \big( -D^2 f(u)[h, h] \big) \lVert h \rVert_u \qquad \text{với mọi } u \in U , \ h \in \mathbb{R}^m . $$
Khi đó $\phi(u, t) = -\log(f(u) - t) + \psi(u)$ là một $(\mu + 1)$-hàm chắn trên $Q = \{ (u, t) : u \in U , \ t < f(u) \}$.
:::

::: proof
Tập $Q$ mở và lồi. Cố định một điểm của $Q$ và một hướng $(h, \tau)$. Dọc theo đường thẳng, đặt $w(s) = f(u + sh) - t - s\tau > 0$, và tại $s = 0$ đặt $A = w'/w$, $B = -w''/w \ge 0$, $a = \lvert A \rvert$ và $\sigma = \lVert h \rVert_u$. Khi đó $w''' = D^3 f[h, h, h]$, nên $\lvert w'''/w \rvert \le 3B\sigma$. Với $-\log w$, các đạo hàm là
$$ (-\log w)'' = A^2 + B , \qquad (-\log w)''' = -\frac{w'''}{w} - 3AB - 2A^3 . $$
Vậy $m = \phi'' = a^2 + B + \sigma^2$, và với $\lvert \psi''' \rvert \le 2\sigma^3$,
$$ \lvert \phi''' \rvert \le 2a^3 + 2\sigma^3 + 3B(a + \sigma) . $$
Đặt $S = a + \sigma$. Khi đó $2a^3 + 2\sigma^3 = 2S(a^2 + \sigma^2 - a\sigma)$ và $3BS = 3S(m - a^2 - \sigma^2)$. Tổng là $S(3m - (a^2 + \sigma^2) - 2a\sigma) = 3mS - S^3$. Trên $S \ge 0$, biểu thức này lớn nhất tại $S = \sqrt m$, với giá trị $2 m^{3/2}$. Vậy $\phi$ tự tương hợp; nó lồi vì $\phi'' \ge 0$.

Độ dốc là $\phi' = -A + \psi'$ với $\psi'^2 \le \mu \sigma^2$, nên theo bất đẳng thức Cauchy-Schwarz, $\phi'^2 \le (a + \sqrt\mu \, \sigma)^2 \le (1 + \mu)(a^2 + \sigma^2) \le (1 + \mu) \phi''$.

Về tính đóng, giả sử $(u_k, t_k) \to (\bar u, \bar t) \in \partial Q$. Nếu $\bar u \in \partial U$ thì $\psi(u_k) \to \infty$. Hàm lõm $f$ bị chặn trên trên các tập bị chặn, vì $f(u) \le f(u_0) + \langle f'(u_0), u - u_0 \rangle$, nên $-\log(f(u_k) - t_k)$ bị chặn dưới. Nếu $\bar u \in U$ thì $\bar t = f(\bar u)$, nên $-\log(f(u_k) - t_k) \to \infty$, trong khi $\psi(u_k) \to \psi(\bar u)$.
:::

::: proposition prop:scbr-exponential (Một hàm chắn cho nón mũ) {lean="none: Mathlib không có nón mũ"}
Hàm $\phi(x, y, z) = -\log\big( y \log(z/y) - x \big) - \log y - \log z$ là một hàm chắn thuần nhất lôgarit với tham số $3$ cho $K_{\exp}$.
:::

::: proof
Trước hết ta tìm $\operatorname{int} K_{\exp}$; nhắc lại rằng $K_{\exp}$ là bao đóng của $\{ y > 0 , \ y e^{x/y} \le z \}$ (@sec:cprg-cones). Các điểm của $K_{\exp}$ có $y \ge 0$, nên các điểm trong có $y > 0$. Theo tính liên tục, các điểm của $K_{\exp}$ có $y > 0$ thỏa mãn $y e^{x/y} \le z$. Nếu $(x, y, z)$ là điểm trong thì $(x, y, z - \delta) \in K_{\exp}$ với $\delta > 0$ nhỏ, nên $y e^{x/y} < z$. Ngược lại, tập $\{ y > 0 , \ y e^{x/y} < z \}$ mở và nằm trong $K_{\exp}$. Vậy
$$ \operatorname{int} K_{\exp} = \{ (x, y, z) : y > 0 , \ z > 0 , \ x < y \log(z/y) \} . $$
Áp dụng @lem:scbr-hypograph với $U = \{ (y, z) : y, z > 0 \}$, $2$-hàm chắn $\psi = -\log y - \log z$, $f(y, z) = y \log z - y \log y$, và $x$ đóng vai trò của $t$. Với một hướng $(b, c)$, đặt $p = b/y$ và $q = c/z$, nên $\sigma^2 = p^2 + q^2$. Các đạo hàm riêng cho
$$ D^2 f = -\frac{b^2}{y} + \frac{2bc}{z} - \frac{y c^2}{z^2} = -y (p - q)^2 , \qquad D^3 f = \frac{b^3}{y^2} - \frac{3 b c^2}{z^2} + \frac{2 y c^3}{z^3} = y (p - q)^2 (p + 2q) . $$
Vậy $f$ lõm, và $\lvert D^3 f \rvert = (-D^2 f) \lvert p + 2q \rvert \le \sqrt5 \, \sigma (-D^2 f) \le 3 \sigma (-D^2 f)$. Bổ đề cho một $3$-hàm chắn. Mỗi lôgarit trong ba lôgarit có đối số thuần nhất bậc $1$, nên $\phi(t \cdot) = \phi - 3 \log t$.
:::

Vậy một quy hoạch nón trên $K_{\exp}$ trả $\nu = 3$ cho mỗi nón, và bài toán đối ngẫu của nó trên $K_{\exp}^*$ trả cùng mức đó với hàm chắn liên hợp.

::: check chk:scbr-cones
1. Kiểm tra $\langle \phi'(x), x \rangle = -n$ với $\phi = -\sum_i \log x_i$.
2. Hàm $-\log(t^2 - \lVert x \rVert^2) + t$ có thuần nhất lôgarit không? Nó có phải là một hàm chắn không?
3. Trong bước 3 của chứng minh của @thm:scbr-conjugate, lấy $K = \mathbb{R}^2_+$, $s = (1, 0)$, $y = (0, 1)$ và $e = (1, 1)$. Tính $\phi(e + ty)$ và quan sát nó tiến tới $-\infty$.
:::
