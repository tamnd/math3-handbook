---
title: "Biến phân bậc hai của diện tích"
source: content/N20-geometric-measure-theory/12-simons-cone-bernstein/02-scon-second-variation.md
source_hash: "a293aa0c"
translator: agent
reviewed_by: ""
---

Một mặt có diện tích nhỏ nhất ở trạng thái cân bằng: đạo hàm bậc nhất của diện tích bằng $0$ với mọi biến đổi nhỏ. Khi đó đạo hàm bậc hai cho biết các biến đổi nhỏ có thể làm diện tích nhỏ đi hay không. Ta tính cả hai đạo hàm cho một siêu mặt trong $\mathbb{R}^n$, trong đó $n \ge 2$.

## Siêu mặt và độ cong của chúng

Trong chương này, một *siêu mặt* $M$ của $\mathbb{R}^n$ là một đa tạp con thuộc lớp $C^\infty$ có số chiều $n - 1$, cùng với một trường pháp tuyến đơn vị $\nu$ thuộc lớp $C^\infty$ trên $M$. Nó không nhất thiết là một tập con đóng của $\mathbb{R}^n$. Các tích phân trên $M$ được lấy theo $\mathcal{H}^{n-1}$. Với các vectơ tiếp xúc $\sigma$ và $\tau$ của $M$ tại một điểm, đặt

$$ A(\sigma, \tau) = D_\sigma \nu \cdot \tau . $$

Dạng song tuyến tính này là *dạng cơ bản thứ hai* của $M$. Nó đối xứng, vì $\partial_i \nu \cdot \partial_j X = -\nu \cdot \partial_i \partial_j X$ trong một tham số hóa $X$ của $M$. Và $D_\sigma \nu$ tiếp xúc với $M$, vì $\lvert \nu \rvert = 1$. Các trị riêng $\kappa_1, \dots, \kappa_{n-1}$ của nó là các độ cong chính. Ta viết

$$ H = \kappa_1 + \dots + \kappa_{n-1}, \qquad \lvert A \rvert^2 = \kappa_1^2 + \dots + \kappa_{n-1}^2 . $$

Số $H$ là độ cong trung bình, và $M$ là *cực tiểu* nếu $H = 0$ trên $M$. Với một mặt cầu bán kính $R$ có pháp tuyến ngoài, mọi $\kappa_i$ đều bằng $1/R$. Việc đổi $\nu$ thành $-\nu$ đổi dấu của $A$ và $H$, nhưng không đổi $\lvert A \rvert^2$.

Với một hàm $f$ thuộc lớp $C^1$ trên $M$, gọi $\nabla f$ là gradient của nó dọc theo $M$, một vectơ tiếp xúc. Với một trường $T$ các vectơ tiếp xúc, đặt $\operatorname{div}_M T = \sum_i D_{\tau_i} T \cdot \tau_i$ với một cơ sở trực chuẩn $\tau_i$ của không gian tiếp xúc. Nếu $T$ thuộc lớp $C^1$ và có giá compact trong $M$, thì

$$ \int_M \operatorname{div}_M T = 0 . $$ {#eq:scon-divergence}

Đây là định lý Stokes (@thm:stk-stokes) cho dạng $\iota_T \operatorname{vol}_M$ trên đa tạp có định hướng $M$. Toán tử Laplace của $M$ là $\Delta f = \operatorname{div}_M \nabla f$. Vậy $\int_M g \, \Delta f = - \int_M \nabla f \cdot \nabla g$ nếu $f$ thuộc lớp $C^2$, $g$ thuộc lớp $C^1$ và một trong hai hàm có giá compact.

::: example ex:scon-cone-curvature (Các độ cong của một mặt trên một đường cong)
Cho $\gamma$ là một đường cong trong góc phần tư mở, được tham số hóa theo độ dài cung với hướng $(u', v') = (\cos\theta, \sin\theta)$. Ta lấy trường pháp tuyến đơn vị $\nu = (\sin\theta \, \frac{x}{\lvert x \rvert}, \, -\cos\theta \, \frac{y}{\lvert y \rvert})$ trên siêu mặt $M_\gamma$ của @eq:scon-rotation. Theo hướng của đường cong, đạo hàm của $\nu$ là $\theta'$ nhân với vectơ tiếp xúc đơn vị. Theo $k$ hướng của mặt cầu thứ nhất, nó nhân với $\frac{\sin\theta}{u}$, và theo $k$ hướng của mặt cầu thứ hai, nó nhân với $-\frac{\cos\theta}{v}$. Vậy đây là các độ cong chính, và $M_\gamma$ là cực tiểu khi và chỉ khi

$$ \theta' = k \Bigl( \frac{\cos\theta}{v} - \frac{\sin\theta}{u} \Bigr) . $$ {#eq:scon-profile}

Trên đường chéo, $\theta = \pi/4$ và $u = v = r / \sqrt2$, trong đó $r = \lvert z \rvert$. Các độ cong chính là $0$ một lần, $\frac1r$ với bội $k$, và $-\frac1r$ với bội $k$. Vậy nón bỏ đi đỉnh là cực tiểu, và với $n = 2k + 2$

$$ \lvert A \rvert^2 = \frac{2k}{r^2} = \frac{n - 2}{r^2} . $$ {#eq:scon-cone-curvature}
:::

## Công thức

Cho $\varphi \in C_c^1(M)$. Ta dời mỗi điểm $x$ của $M$ dọc theo đường pháp tuyến tới $F_t(x) = x + t \varphi(x) \nu(x)$. Chỉ các điểm trong tập compact $\operatorname{supp} \varphi$ dịch chuyển, xem @fig:scon-variation. Chọn một tập mở $M' \subset M$ có bao đóng compact trong $M$ và chứa $\operatorname{supp} \varphi$. Với $\lvert t \rvert$ nhỏ, ánh xạ $F_t$ là đơn ánh trên $M'$. Vậy công thức diện tích (@thm:arco-area) cho diện tích của $F_t(M')$ là

$$ a(t) = \int_{M'} J F_t . $$

::: figure fig:scon-variation {fig=n20-scon-variation width=0.95}
(a) Biên dạng của một mảnh mặt dây xích và một biến đổi nhỏ của nó theo pháp tuyến. (b) Phần thay đổi của diện tích tới bậc hai, $\frac{t^2}{2} Q(\varphi)$, với một bướu hẹp và với một bướu rộng. Cả hai parabol có hệ số góc $0$ tại $t = 0$.
:::

::: theorem thm:scon-second-variation (Biến phân bậc nhất và bậc hai) {lean="none: Mathlib has no second fundamental form of a hypersurface"}
Cho $M$ là một siêu mặt của $\mathbb{R}^n$ và $\varphi \in C_c^1(M)$. Hàm $a$ thuộc lớp $C^2$ ở gần $t = 0$, và $a'(0) = \int_M H \varphi$. Nếu $M$ là cực tiểu, thì

$$ a''(0) = \int_M \lvert \nabla \varphi \rvert^2 - \lvert A \rvert^2 \varphi^2 . $$ {#eq:scon-second-variation}
:::

::: proof
Cố định một điểm của $M$ và một cơ sở trực chuẩn $\tau_1, \dots, \tau_{n-1}$ gồm các phương chính tại đó. Đạo hàm của $F_t$ theo hướng $\tau_i$ là

$$ (1 + t \varphi \kappa_i) \tau_i + t \, (\nabla \varphi \cdot \tau_i) \, \nu . $$

Ma trận các tích vô hướng của các vectơ này là $D + t^2 b b^{\mathsf T}$, trong đó $D$ là ma trận đường chéo với các phần tử $(1 + t \varphi \kappa_i)^2$ và $b_i = \nabla \varphi \cdot \tau_i$. Định thức của nó là $\det D \cdot (1 + t^2 \, b \cdot D^{-1} b)$, và $b \cdot D^{-1} b = \lvert \nabla \varphi \rvert^2 + O(t)$. Jacobi $JF_t$ là căn bậc hai:

$$ JF_t = \prod_i (1 + t \varphi \kappa_i) \cdot \Bigl( 1 + \frac{t^2}{2} \lvert \nabla \varphi \rvert^2 + O(t^3) \Bigr) = 1 + t \varphi H + t^2 \Bigl( \varphi^2 \sum_{i < j} \kappa_i \kappa_j + \frac12 \lvert \nabla \varphi \rvert^2 \Bigr) + O(t^3) . $$

Định thức là một đa thức theo $t$ có các hệ số liên tục với giá nằm trong $\operatorname{supp} \varphi$, trừ hạng tử hằng $1$. Vậy với $\lvert t \rvert$ nhỏ, ta được phép lấy đạo hàm dưới dấu tích phân. Điều này cho $a'(0) = \int_M H \varphi$. Vì $2 \sum_{i<j} \kappa_i \kappa_j = H^2 - \lvert A \rvert^2$, ta có $a''(0) = \int_M \lvert \nabla \varphi \rvert^2 + (H^2 - \lvert A \rvert^2) \varphi^2$. Với $H = 0$, đây là khẳng định.
:::

Vế phải của @eq:scon-second-variation là **biến phân bậc hai của diện tích** tại $M$ theo hướng $\varphi$. Ta viết $Q(\varphi)$ cho nó. Hạng tử thứ nhất là giá phải trả cho việc uốn mặt, và hạng tử thứ hai là phần lợi ích từ độ cong vốn đã có ở đó.

::: definition def:scon-stable (Siêu mặt cực tiểu ổn định) {lean="none: Mathlib has no second fundamental form of a hypersurface"}
Một siêu mặt cực tiểu $M$ là một **siêu mặt cực tiểu ổn định** nếu

$$ \int_M \lvert A \rvert^2 \varphi^2 \le \int_M \lvert \nabla \varphi \rvert^2 \qquad \text{với mọi } \varphi \in C_c^1(M) . $$ {#eq:scon-stability}
:::

Khi đó bất đẳng thức cũng đúng với mọi hàm Lipschitz $\varphi$ có giá compact trong $M$, trong đó $\nabla \varphi$ tồn tại hầu khắp nơi. Để thấy điều này, hãy làm trơn $\varphi$ trong các bản đồ địa phương với một phân hoạch đơn vị. Các hàm được làm trơn hội tụ đều, giá của chúng nằm trong cùng một tập compact, và gradient của chúng hội tụ trong $L^2(M)$.

Ta áp dụng điều này cho các tập cực tiểu hóa. Chương 11 định nghĩa khi nào một tập $E$ là một *tập cực tiểu hóa chu vi* trong một tập mở $U$ (@def:mnsr-minimizer). Phần chính quy $\operatorname{reg} E$ gồm các điểm của biên trong $U$ mà ở gần chúng biên là một siêu mặt trơn với $E$ nằm ở một phía. Phần còn lại là $\operatorname{sing} E$. Đại diện của $E$ được chọn sao cho biên của nó là giá của $\lvert D 1_E \rvert$.

::: proposition prop:scon-minimizer-stable (Các tập cực tiểu hóa thì ổn định) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $E$ là một tập cực tiểu hóa chu vi trong một tập mở $U \subset \mathbb{R}^n$. Khi đó $\operatorname{reg} E$, với pháp tuyến ngoài $\nu_E$, là rỗng hoặc là một siêu mặt cực tiểu ổn định.
:::

::: proof
Đặt $M = \operatorname{reg} E$ và cho $\varphi \in C_c^1(M)$. Tập $U \setminus \operatorname{sing} E$ là mở theo @cor:mnsr-reduced-regular. Vậy có một trường $X \in C_c^1(U \setminus \operatorname{sing} E; \mathbb{R}^n)$ với $X = \varphi \nu_E$ trên $M$. Ta được nó khi cho $\varphi \nu_E$ là hằng dọc theo các đường pháp tuyến ở gần $\operatorname{supp} \varphi$ rồi nhân với một hàm cắt.

Với $\lvert t \rvert$ nhỏ, ánh xạ $\Phi_t(z) = z + t X(z)$ là một vi phôi của $\mathbb{R}^n$ thuộc lớp $C^1$ và là ánh xạ đồng nhất ở ngoài tập compact $K = \operatorname{supp} X$. Tập $\Phi_t(E)$ chỉ khác $E$ trong $K$. Chọn một tập mở $W$ với $K \subset W$ và có bao đóng compact trong $U \setminus \operatorname{sing} E$. Trong $W$, biên của $E$ là $M \cap W$, và biên của $\Phi_t(E)$ là $\Phi_t(M \cap W)$. Theo @prop:fper-lipschitz, áp dụng ở gần mỗi điểm, các chu vi trong $W$ là diện tích của các siêu mặt này. Vậy

$$ P(\Phi_t(E); W) - P(E; W) = a(t) - a(0) $$

với hàm $a$ của @thm:scon-second-variation. Vế trái ít nhất bằng $0$ vì $E$ là một tập cực tiểu hóa. Do đó $a'(0) = 0$, tức là $\int_M H \varphi = 0$. Điều này đúng với mọi $\varphi$, nên $H = 0$. Khi đó $a''(0) \ge 0$ chính là @eq:scon-stability.
:::

Giá của $\varphi$ là một tập con compact của $\operatorname{reg} E$. Vậy các hàm thử bằng không ở gần tập kỳ dị, và ta không nói gì về các biến đổi ở gần một điểm kỳ dị. Như vậy là đủ cho tất cả những gì tiếp theo.

## Phép thử tính ổn định cho các nón

Một *nón* có đỉnh $0$ là một tập $S$ thỏa mãn $\lambda S = S$ với mọi $\lambda > 0$. Cho $\Sigma$ là một siêu mặt compact khác rỗng, không có biên, của mặt cầu đơn vị $S^{n-1}$. Nón trên nó, bỏ đi đỉnh, là $M = \{ r \sigma : r > 0, \sigma \in \Sigma \}$. Pháp tuyến $\nu$ là hằng dọc theo mỗi tia, nên hướng bán kính có độ cong chính $0$, và $\lvert A \rvert^2$ là $r^{-2}$ nhân với một hàm của $\sigma$. Trong tọa độ cực, độ đo của $M$ là $r^{n-2} \, dr \, d\sigma$.

::: proposition prop:scon-cone-stability (Tính ổn định của các nón có độ cong hằng) {lean="none: Mathlib has no second fundamental form of a hypersurface"}
Cho $n \ge 3$, và cho $M \subset \mathbb{R}^n$ là một nón cực tiểu trên $\Sigma$ như ở trên, trong đó $\lvert A \rvert^2 = \frac{c}{r^2}$ với một hằng số $c \ge 0$. Khi đó $M$ là ổn định khi và chỉ khi

$$ c \le \Bigl( \frac{n - 3}{2} \Bigr)^2 . $$ {#eq:scon-hardy}
:::

::: proof
Cho $\psi$ là một hàm thuộc lớp $C_c^1$ trên $\mathbb{R}$, và đặt $\varphi = r^{(3-n)/2} \, \psi(\log r)$. Thừa số $r^{(3-n)/2}$ làm cho cả hai vế của phép thử bất biến khi đổi tỉ lệ. Với $s = \log r$, ta có $\varphi_r = r^{(1-n)/2} \bigl( \psi' - \frac{n-3}{2} \psi \bigr)$ và $r^{n-2} dr = r^{n-1} ds$. Hạng tử hỗn hợp $\int \psi \psi' \, ds$ bằng $0$, nên

$$ Q(\varphi) = \mathcal{H}^{n-2}(\Sigma) \int_{\mathbb{R}} \psi'^2 + \Bigl( \frac{(n-3)^2}{4} - c \Bigr) \psi^2 \, ds . $$ {#eq:scon-radial}

*Điều kiện cần.* Thay $\psi(s)$ bằng $\psi(s / L)$ với một $L$ lớn. Tích phân của $\psi'^2$ trở thành $L^{-1} \int \psi'^2$, và tích phân của $\psi^2$ trở thành $L \int \psi^2$. Nếu $c > \frac{(n-3)^2}{4}$, thì $Q(\varphi) < 0$ với $L$ lớn.

*Điều kiện đủ.* Cho $\varphi \in C_c^1(M)$ là tùy ý. Trên mỗi tia, ta viết $\varphi = r^{(3-n)/2} \psi(\log r)$, trong đó $\psi$ phụ thuộc vào $\sigma$. Ta có $\lvert \nabla \varphi \rvert^2 \ge \varphi_r^2$. Phép tính ở trên, thực hiện trên mỗi tia, cho $\int \varphi_r^2 \, r^{n-2} \, dr \ge \frac{(n-3)^2}{4} \int \varphi^2 \, r^{n-4} \, dr$. Lấy tích phân trên $\Sigma$, ta được $Q(\varphi) \ge 0$ nếu @eq:scon-hardy đúng.
:::

::: example ex:scon-test (Phép thử cho các nón trên tích của các mặt cầu)
Với nón trên $S^k \times S^k$, hằng số là $c = n - 2$, xem @eq:scon-cone-curvature. Cùng hằng số đó ứng với nón trên $S^p \times S^q$ với $p + q = n - 2$ và các bán kính thích hợp (@exr:scon-product-curvature). Phép thử so sánh $n - 2$ với $\frac{(n-3)^2}{4}$. Nó cho $2$ so với $\frac14$ khi $n = 4$, $4$ so với $\frac94$ khi $n = 6$, $5$ so với $4$ khi $n = 7$, và $6$ so với $\frac{25}{4}$ khi $n = 8$. Vậy các nón này không ổn định với $4 \le n \le 7$, và chúng ổn định với $n \ge 8$. @fig:scon-test cho thấy cả hai vế.
:::

::: figure fig:scon-test {fig=n20-scon-test width=0.85}
Hai vế của phép thử tính ổn định. Các chấm là các giá trị ứng với $n$ nguyên. Đường thẳng $n - 2$ và parabol $\frac{(n-3)^2}{4}$ gặp nhau tại $n = 5 + 2\sqrt2 = 7.83$.
:::

Cùng với @prop:scon-minimizer-stable, điều này cho thấy các nón với $k = 1$ và $k = 2$ không phải là biên của tập cực tiểu hóa. Với $k = 2$, hàm $\varphi$ phải rộng, và đây là lý do vì sao phần lợi ích ở Mục 12.1 lại nhỏ như vậy.

::: check chk:scon-second-variation
1. Tìm $H$ và $\lvert A \rvert^2$ của một mặt trụ bán kính $R$ trong $\mathbb{R}^3$ với pháp tuyến ngoài.
2. Vì sao một siêu phẳng là ổn định?
3. Một nón cực tiểu trong $\mathbb{R}^6$ có $\lvert A \rvert^2 = c / r^2$ với một hằng số $c$. Với những $c$ nào nó ổn định?
:::
