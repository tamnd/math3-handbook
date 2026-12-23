---
title: "Lời giải"
source: content/N11-elliptic-equations/12-elliptic-systems/solutions.md
source_hash: "fe360019"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:esy-opening
1. $-\mu \, \Delta u^1 - (\lambda + \mu) \, \partial_1 (\partial_1 u^1 + \partial_2 u^2) = f^1$ và $-\mu \, \Delta u^2 - (\lambda + \mu) \, \partial_2 (\partial_1 u^1 + \partial_2 u^2) = f^2$.
2. Với phép tịnh tiến, cả hai bằng $0$. Với $u = \varepsilon x$ ta có $e(u) = \varepsilon I$ và $\sigma(u) = (3\lambda + 2\mu) \, \varepsilon I$, tức là một lực nén hoặc lực kéo như nhau theo mọi hướng.
3. $-\Delta u^1 = f^1 - \operatorname{div} F^1$ và $-\Delta u^2 = f^2 - \operatorname{div} F^2$. Hai phương trình này không ghép với nhau.
:::

::: answer chk:esy-ellipticity
1. Với $|t| < 4$. Trên $p \otimes q$, số hạng thứ hai là $t \, p^1 q_1 p^2 q_2$, và $|p^1 p^2| \le \frac12 |p|^2$, $|q_1 q_2| \le \frac12 |q|^2$. Điều kiện Legendre cần $|t| < 2$. Với định thức, điều kiện Legendre-Hadamard đúng với mọi $t$.
2. Trong $\sum_k |\nabla (\zeta_k u)|^2$, các số hạng hỗn hợp chứa $\sum_k \zeta_k \nabla \zeta_k$, bằng một nửa gradient của $\sum_k \zeta_k^2$. Tổng này bằng $0$.
3. Không. Với $u = (x_1, -x_2)$ và $t = 3$, dạng này bằng $2 - 3 = -1$ tại mỗi điểm. Điều kiện về giá trị biên là không thể thiếu.
:::

::: answer chk:esy-elasticity
1. Vì $\nabla u = D^2 \psi$ đối xứng, ta có $e(u) = \nabla u$. Đồng nhất thức nói rằng $\int |D^2 \psi|^2 \, dx$ bằng $\frac12 \int |D^2 \psi|^2 \, dx + \frac12 \int (\Delta \psi)^2 \, dx$. Thương bằng $1$.
2. Các giá trị biên không bằng $0$.
3. $\nu = \frac14$ và $E = \frac52 \mu$ khi $\lambda = \mu$. Khi $\lambda = 0$, ta được $\nu = 0$ và $E = 2\mu$: thanh không mỏng đi.
:::

::: answer chk:esy-linear
1. Trong trường hợp (a) thì không ở đâu cả, vì @eq:esy-legendre đúng tại từng điểm. Trong trường hợp (b), nó được dùng cho cận dưới của $\int A G : G \, dx$: @eq:esy-garding-constant chỉ đúng với các hàm thuộc $H_0^1$, và $G$ là gradient của $\zeta w$.
2. Ước lượng toàn cục @thm:esc-global ở dạng dành cho $c \ge 0$, trong đó $\sup |u|$ không có mặt ở vế phải. Nó dùng @prop:emx-bound. Với hệ, một chuẩn của $u$ vẫn ở lại vế phải, trừ khi ta biết tính duy nhất.
3. Divergence của một ma trận hằng bằng $0$. Ở dạng yếu, $\int M : \nabla \varphi \, dx = 0$ với $\varphi \in H_0^1(B_R; \mathbb{R}^N)$.
4. Nó có $n - 2\delta$ thay cho $n$. Như vậy là đủ để chứng tỏ trong Bước 2 rằng $\nabla u$ bị chặn, và khi đó Bước 3 có số mũ $n$.
:::

::: answer chk:esy-counterexample
1. $1.1362 \cdot 1.8638 = 2.1176$, và $2.1176 \cdot 17 = 36.0 = 3^2 \cdot 2^2$.
2. Gradient của nó có cỡ $r^{-(n - \gamma)}$, và $2(n - \gamma) > n$. Vậy năng lượng vô hạn, và hàm này không thuộc lớp hàm trong @eq:esy-dg-energy.
3. Không. Trên tia theo hướng $\omega$, ma trận $B$ là hằng, và hằng này phụ thuộc vào $\omega$.
4. Với $p \gamma < 3$, tức là $p < 2.64$. Theo @lem:esy-meyers, định lý Meyers đúng cho hệ, và nó cho một $p > 2$ nào đó. Ở đây ta thấy rằng nó không thể cho mọi $p$.
:::

::: answer chk:esy-giusti-miranda
1. $|\nabla u|^2 = \frac{1}{r^2} |I - \omega \otimes \omega|^2 = \frac{n-1}{r^2}$. Tích phân $\int_0^1 r^{n-3} \, dr$ hữu hạn khi $n \ge 3$.
2. Với $p = 1$ và $q = \frac{2}{n-2}$, cả hai vế bằng $2$.
3. $|B(z)| \le \sqrt n + \frac{4}{n-2}$, vì $\frac{|z \otimes z|}{1 + |z|^2} \le 1$. Vậy ta có thể lấy $a_1 = 1 + \big( \sqrt n + \frac{4}{n-2} \big)^2$.
:::

::: answer chk:esy-partial
1. Một đường cong có độ dài dương có $\mathcal{H}^1(S) > 0$, nên nó không thể là tập $S$. Với một tập Cantor có số chiều $\frac12$, ta có $\mathcal{H}^1(S) = 0$. Định lý không loại trừ tập này.
2. $E(0, r) = r^{2-n} \, \omega_n r^n \, |M|^2 = \omega_n |M|^2 r^2$.
3. Trong bất đẳng thức Hölder cho $\int \chi(g)^2 |\nabla u|^2 \, dx$. Với $p = 2$, ta sẽ cần cận trên đúng của $\chi(g)$, và số này không nhỏ.
4. Các hệ số được đóng băng tại giá trị trung bình $m$, mà ta không có cận nào cho $m$. Khi có một môđun chung cho mọi $z$, các số $\varepsilon$ và $R_0$ không phụ thuộc vào $m$.
:::

::: answer chk:esy-plane
1. $|u| = r^{1 - \gamma} = r^{0.4472}$, nên số mũ là $0.4472$. Ở đây $\nabla u \in L^p$ với $p < \frac2\gamma = 3.62$, và $1 - \frac2p$ tiến tới $1 - \gamma$ khi $p \to \frac2\gamma$.
2. $\Delta u = \Delta v \, (-\sin v, \cos v) - |\nabla v|^2 \, u$, và $|\nabla u|^2 = |\nabla v|^2$. Vậy $-\Delta u = |\nabla u|^2 u$ khi và chỉ khi $\Delta v = 0$.
3. Đó là một bội của $r^{2 - 2\gamma}$, nên nó giảm. Công thức đúng với các ánh xạ làm cho $\int |\nabla u|^2 \, dx$ nhỏ nhất với điều kiện $|u| = 1$. Trường của De Giorgi làm cho một năng lượng khác nhỏ nhất, và các hệ số của năng lượng đó phụ thuộc vào $x$.
:::

::: answer chk:esy-computing
1. Các đạo hàm của $u$ lớn lên ở gần $0$: mỗi lần lấy đạo hàm thêm một thừa số $\frac{1}{|x|}$. Với $h = 10^{-3} |x|$, sai số tương đối là như nhau với mọi $x$, và các điểm của quy tắc không tới gần $0$.
2. Với $n = 3$, đạo hàm của $4 (3 - 2p)^2 - p (3 - p)$ theo $p$ là $-16 (3 - 2p) - (3 - 2p) = -17 \, (3 - 2p)$. Tại $\gamma$, nó bằng $-17 \cdot 0.7276 = -12.37$. Bảng cho $\frac{0.2542 + 0.2406}{0.04} = 12.37$.
3. Thừa số là $2^{2\gamma - 2} = 2^{0.2724} = 1.208$, và $1.208 \cdot 61.43 = 74.2$.
:::

## Bài tập

::: solution exr:esy-count
*Phần 1.* $3^4 = 81$. *Phần 2.* Một ánh xạ đối xứng của một không gian có số chiều $9$ có $\frac{9 \cdot 10}{2} = 45$ phần tử tự do. *Phần 3.* Không gian các ma trận đối xứng có số chiều $6$, nên có $\frac{6 \cdot 7}{2} = 21$ số. Nếu không có hướng ưu tiên nào, thì còn lại hai số, là $\lambda$ và $\mu$.
:::

::: solution exr:esy-rotation-part
*Phần 1.* Từ $u = (w_2 x_3 - w_3 x_2, \ w_3 x_1 - w_1 x_3, \ w_1 x_2 - w_2 x_1)$ ta được
$$ \nabla u = \begin{pmatrix} 0 & -w_3 & w_2 \\ w_3 & 0 & -w_1 \\ -w_2 & w_1 & 0 \end{pmatrix} . $$
Ma trận này phản đối xứng. Vậy $e(u) = 0$, $\operatorname{div} u = 0$ và $\sigma(u) = 0$.

*Phần 2.* Ta có $\nabla u = R - I$ và $e(u) = (\cos\theta - 1) I$. Với $\theta = 0.01$, đó là $-0.00005 \, I$, và với $\theta = \frac\pi2$, đó là $-I$. Một phép quay thật sự không thay đổi độ dài nào, nên biến dạng phải bằng $0$. Sai số có cấp hai theo $\theta$. Công thức @eq:esy-strain chỉ dành cho gradient nhỏ.
:::

::: solution exr:esy-rank-one
*Phần 1.* $\det(p \otimes q) = p^1 q_1 \, p^2 q_2 - p^1 q_2 \, p^2 q_1 = 0$.

*Phần 2.* Nếu định thức bằng $0$, thì các hàng phụ thuộc tuyến tính. Vậy cả hai là bội của cùng một vectơ $q$, với các hệ số $p^1$ và $p^2$.

*Phần 3.* Dạng này không phụ thuộc vào $t$ khi và chỉ khi ma trận có định thức bằng $0$, tức là khi ma trận có dạng $p \otimes q$. Tại đó giá trị của nó là $|p|^2 |q|^2$. Vậy điều kiện Legendre-Hadamard không nhìn thấy $t$.
:::

::: solution exr:esy-hedgehog-power
Như trong @chk:esy-giusti-miranda, $|\nabla u|^2 = \frac{n-1}{s^2}$ trên mặt cầu bán kính $s$, và diện tích của mặt cầu này là $n \omega_n s^{n-1}$. Vậy
$$ \int_{B_r} |\nabla u|^2 \, dx = (n - 1) \, n \omega_n \int_0^r s^{n-3} \, ds = \frac{(n-1) n \omega_n}{n - 2} \, r^{n-2} , \qquad E(0, r) = \frac{(n-1) n \omega_n}{n - 2} . $$
Với $n = 3$, tích phân này bằng $2 \cdot 3 \cdot \frac{4\pi}{3} \, r = 8\pi r$. Với $n = 4$, nó bằng $\frac{3 \cdot 4}{2} \cdot \frac{\pi^2}{2} \, r^2 = 3\pi^2 r^2$.
:::

::: solution exr:esy-separate-proof
*Phần 1.* Ta có $\pm 2 \det \xi = \pm 2 (\xi_1^1 \xi_2^2 - \xi_2^1 \xi_1^2) \le |\xi|^2$, vì hiệu là
$$ |\xi|^2 \mp 2 \det \xi = (\xi_1^1 \mp \xi_2^2)^2 + (\xi_2^1 \pm \xi_1^2)^2 \ge 0 . $$
Với dấu trên, đẳng thức xảy ra khi $\xi_1^1 = \xi_2^2$, $\xi_2^1 = -\xi_1^2$, tức là với các bội của phép quay. Với dấu dưới, ta được các bội của phép phản xạ.

*Phần 2.* Theo phần 1, giá trị nhỏ nhất của $|\xi|^2 + t \det \xi$ khi $|\xi| = 1$ là $1 - \frac{|t|}{2}$, và giá trị này đạt được. Đây là khẳng định thứ nhất. Trên $p \otimes q$, dạng này bằng $|p \otimes q|^2 = |p|^2 |q|^2$ theo @exr:esy-rank-one, và đây là khẳng định thứ hai. Với khẳng định thứ ba, lấy $u \in C_c^\infty(U; \mathbb{R}^2)$. Khi đó
$$ \det \nabla u = \partial_1 u^1 \, \partial_2 u^2 - \partial_2 u^1 \, \partial_1 u^2 = \partial_1 (u^1 \, \partial_2 u^2) - \partial_2 (u^1 \, \partial_1 u^2) , $$
và tích phân của đạo hàm của một hàm có giá compact bằng $0$. Hai vế liên tục trong $H^1$, vì $|\det \xi - \det \eta| \le |\xi - \eta| (|\xi| + |\eta|)$. Vậy khẳng định đúng trong $H_0^1(U; \mathbb{R}^2)$.
:::

::: solution exr:esy-rigid
*Phần 1.* Ta có $\nabla u = W$ và $W + W^T = 0$.

*Phần 2.* Vế phải là $\frac12 (\partial_i \partial_j u^k + \partial_i \partial_k u^j) + \frac12 (\partial_j \partial_i u^k + \partial_j \partial_k u^i) - \frac12 (\partial_k \partial_i u^j + \partial_k \partial_j u^i)$. Bốn số hạng triệt tiêu nhau.

*Phần 3.* Trên một hình cầu $B \Subset U$, gọi $u_\delta$ là hàm có được khi làm trơn $u$. Khi đó $e(u_\delta) = 0$, và theo phần 2, mọi đạo hàm cấp hai của $u_\delta$ bằng $0$ trên $B$. Vậy $\nabla u_\delta$ là hằng trên $B$, và khi $\delta \to 0$ thì $\nabla u$ cũng vậy. Do đó mỗi $\partial_i u^k$ có gradient yếu bằng $0$ trong $U$. Theo @prop:esb-constant, $\nabla u = W$ là hằng trong $U$. Từ $e(u) = 0$ suy ra ma trận $W$ phản đối xứng, và $u - Wx$ có gradient bằng $0$, nên nó là một hằng $b$.

*Phần 4.* $n + \frac{n(n-1)}{2} = \frac{n(n+1)}{2}$. Số này bằng $3$ trong mặt phẳng và bằng $6$ trong không gian.
:::

::: solution exr:esy-korn-sharp
*Phần 1.* Lấy $\psi \in C_c^\infty(U)$ là một hàm khác $0$. Trường $w = (\partial_2 \psi, -\partial_1 \psi, 0, \dots, 0)$ có $\operatorname{div} w = 0$. Nó khác $0$: nếu không, $\psi$ sẽ không phụ thuộc vào $x_1$, trong khi nó có giá compact.

*Phần 2.* Theo @eq:esy-korn-identity, thương này không vượt quá $2$, và nó ít nhất là $1$ vì $|\operatorname{sym} \xi| \le |\xi|$. Lấy $w$ như trong phần 1 với giá nằm trong một hình cầu nhỏ, và $v = \nabla \chi$ với $\chi \in C_c^\infty$, $\chi \ne 0$, trong một hình cầu khác. Các trường $u_s = (1 - s) v + s w$, $0 \le s \le 1$, đều khác $0$. Thương này liên tục theo $s$. Nó bằng $1$ khi $s = 0$ theo @chk:esy-elasticity, và bằng $2$ khi $s = 1$.
:::

::: solution exr:esy-triangular
*Phần 1.* Theo @cor:esy-existence với $N = 1$, phương trình thứ nhất có đúng một nghiệm $u^1 \in H_0^1(U)$. Khi đó $F = -c \nabla u^1$ thuộc $L^2$, và $-\operatorname{div}(b \nabla u^2) = f^2 - \operatorname{div} F$ có đúng một nghiệm $u^2$.

*Phần 2.* Gọi $c_1$ là một cận của $|c|$ với $c_1 \ge a_0$, và đặt $w = \frac1K u^2$. Chia phương trình thứ hai cho $K$. Dạng của hệ mới là
$$ a \xi^1 \cdot \xi^1 + b \xi^2 \cdot \xi^2 + \tfrac1K c \xi^1 \cdot \xi^2 \ge a_0 |\xi|^2 - \frac{c_1}{K} |\xi^1| |\xi^2| \ge \Big( a_0 - \frac{c_1}{2K} \Big) |\xi|^2 . $$
Khi chọn $K = \frac{c_1}{a_0}$, ta được hằng số $\frac{a_0}{2}$. Vậy điều kiện này phụ thuộc vào đơn vị mà ta dùng để đo các ẩn.

*Phần 3.* Với $u^1$, đây là @thm:edg-holder. Nếu $a$ liên tục Hölder, thì theo @thm:esc-divergence, dùng trong các hình cầu nhỏ, $\nabla u^1$ bị chặn trên các tập con compact. Vậy trên mỗi hình cầu $B \Subset U$ ta có $F = -c \nabla u^1 \in L^\infty(B)$, và @thm:edg-holder áp dụng được cho $-\operatorname{div}(b \nabla u^2) = -\operatorname{div} F$ trong $B$.
:::

::: solution exr:esy-density-curve
*Phần 1.* Với $x \ne 0$, hàm $g$ bị chặn ở gần $x$, và tích phân không vượt quá $C r^n$. Vậy $x \notin S$ với mọi $s < n$. Tại $0$ ta có $r^{-s} \int_{B_r} g \, dy = \frac{n \omega_n}{n - a} \, r^{n - a - s}$. Vậy $S = \{0\}$ khi $n - a \le s < n$, và $S$ rỗng với $s$ nhỏ hơn. Ở đây $s > 0$, nên $\mathcal{H}^s(\{0\}) = 0$, đúng như bổ đề nói.

*Phần 2.* Như trong phần 1, các điểm ở ngoài đoạn không thuộc $S$. Tại một điểm $x$ của đoạn, hình cầu chứa một hình vuông cạnh $\sqrt2 \, r$ và nằm trong một hình vuông cạnh $2r$. Vậy $\int_{B_r(x)} g \, dy$ nằm giữa hai bội của $r \int_0^r t^{-a} \, dt = \frac{r^{2-a}}{1 - a}$. Do đó $S$ là đoạn này khi $2 - a \le s < 2$. Các số $s$ này lớn hơn $1$, và khi đó $\mathcal{H}^s$ của một đoạn thẳng bằng $0$.

*Phần 3.* Theo bổ đề với $s = 1 < n$, tập $S$ có $\mathcal{H}^1(S) = 0$. Một đường cong có độ dài dương có $\mathcal{H}^1(\Gamma) > 0$, nên nó không phải là tập con của $S$.
:::

::: solution exr:esy-giusti-miranda-proof
*Phần 1.* Ta có $\nabla u = \frac1r (I - \omega \otimes \omega)$. Tích của ma trận này với $\omega \otimes \omega$ bằng $0$, và tích với $I$ bằng $\frac{n-1}{r}$. Vậy $B : \nabla u = \frac{(n-1) p}{r}$, và thông lượng là $r^{-1} (a I + b \, \omega \otimes \omega)$ với
$$ a = 1 + (n - 1) p^2 , \qquad b = (n - 1) pq - 1 . $$
Theo @eq:esy-dg-divergence với $\gamma = 1$, divergence là $r^{-2} \big( -a + (n - 2) b \big) \omega$, và
$$ -a + (n - 2) b = (n - 1) \big( (n - 2) pq - p^2 - 1 \big) . $$
Nó bằng $0$ khi và chỉ khi @eq:esy-gm-condition đúng.

*Phần 2.* Các phần tử của $\frac{z \otimes z}{1 + |z|^2}$ trơn và có giá trị tuyệt đối không vượt quá $1$, nên các hệ số trơn và bị chặn. Dạng toàn phương là $|\xi|^2 + (B(z) : \xi)^2 \ge |\xi|^2$. Tại $z = u(x)$ ta có $p = 1$ và $q = \frac{2}{n-2}$, và phần 1 cho $\operatorname{div}(A(u) \nabla u) = 0$ với $x \ne 0$. Theo @exr:esy-hedgehog-power, và như trong chứng minh của @prop:esb-powers, $u$ thuộc $H^1(B_1; \mathbb{R}^n)$. Điểm $0$ được xử lý như trong chứng minh của @thm:esy-de-giorgi: các hàm thử bằng $0$ ở gần $0$ trù mật trong $H_0^1(B_1; \mathbb{R}^n)$.
:::

::: solution exr:esy-plancherel
*Phần 1.* Lấy $\zeta \in C_c^\infty(U)$, $\zeta \ne 0$, và gọi $u$ là hàm trong bài tập. Khi đó
$$ \nabla u = -k \, \zeta \sin(k q \cdot x) \, p \otimes q + \cos(k q \cdot x) \, p \otimes \nabla \zeta . $$
Thay hàm này vào @eq:esy-garding-constant, chia cho $k^2$ và cho $k \to \infty$. Mọi số hạng có $\nabla \zeta$ tiến tới $0$. Với $I_k = \int \zeta^2 \sin^2 (k q \cdot x) \, dx$, phần còn lại là $I_k \, A(p \otimes q) : (p \otimes q) \ge a_0 I_k |p|^2 |q|^2 - \frac{C}{k}$. Với $q \ne 0$ ta có $\sin^2 s = \frac12 - \frac12 \cos 2s$, và hai lần tích phân từng phần cho thấy $\int \zeta^2 \cos(2k q \cdot x) \, dx \to 0$. Vậy $I_k \to \frac12 \int \zeta^2 \, dx > 0$.

*Phần 2.* Từ $\widehat{\partial_j u^\beta} = 2\pi i \xi_j \hat u^\beta$ và $A \nabla u : \nabla u = \lambda (\operatorname{div} u)^2 + 2\mu |e(u)|^2$, ta được
$$ \int A \nabla u : \nabla u \, dx = 4\pi^2 \int \big( \mu |\xi|^2 |\hat u|^2 + (\lambda + \mu) |\xi \cdot \hat u|^2 \big) \, d\xi , $$
vì $2 |\operatorname{sym}(\hat u \otimes \xi)|^2 = |\hat u|^2 |\xi|^2 + |\xi \cdot \hat u|^2$, cả khi $\hat u$ là phức. Theo bất đẳng thức Cauchy-Schwarz, $|\xi \cdot \hat u|^2 \le |\xi|^2 |\hat u|^2$. Vậy biểu thức trong ngoặc ít nhất là $\min(\mu, \lambda + 2\mu) \, |\xi|^2 |\hat u|^2$, và $4\pi^2 \int |\xi|^2 |\hat u|^2 \, d\xi = \int |\nabla u|^2 \, dx$.
:::

::: solution exr:esy-no-maximum
*Phần 1.* Các hàm $x_1 x_j$, $j \ge 2$, là điều hòa, nên $\Delta u = -2n \, e_1$. Ngoài ra $\operatorname{div} u = -2x_1 + k (n - 1) x_1$. Phương trình trở thành $2n\mu - (\lambda + \mu) \big( k (n - 1) - 2 \big) = 0$, nên
$$ k = \frac{d}{n - 1} , \qquad d = 2 + \frac{2n\mu}{\lambda + \mu} = \frac{2 \big( (n + 1) \mu + \lambda \big)}{\lambda + \mu} . $$

*Phần 2.* Hàm $u^1 = 1 - |x|^2$ bằng $0$ trên $\partial B_1$ và bằng $1$ tại $0$.

*Phần 3.* Trên $\partial B_1$ ta có $|u|^2 = k^2 x_1^2 (1 - x_1^2)$. Giá trị lớn nhất là $\frac{k^2}{4}$, đạt được khi $x_1^2 = \frac12$. Theo giả thiết, $\lambda > 0$, nên $d > 0$. Khi đó $\frac k2 < 1$ có nghĩa là $d < 2 (n - 1)$, tức là $(n + 1) \mu + \lambda < (n - 1)(\lambda + \mu)$, và điều này có nghĩa là $2\mu < (n - 2) \lambda$. Vậy $\max_{\partial B_1} |u| < 1 = |u(0)|$. Với $n = 3$ và $\lambda = 8\mu$, ta có $d = \frac83$ và giá trị lớn nhất trên mặt cầu là $\frac23$.

*Phần 4.* Khi đó hệ là $-\mu \, \Delta u = 0$. Mỗi thành phần là điều hòa và thỏa mãn nguyên lý cực đại, và theo @exr:esy-diagonal, $|u|$ cũng vậy.
:::

::: solution exr:esy-diagonal
*Phần 1.* Đặt $t^\alpha = \frac{u^\alpha}{v}$, khi đó $\sum_\alpha (t^\alpha)^2 \le 1$. Hàm $s \mapsto \sqrt{\varepsilon^2 + |s|^2}$ trơn và có các đạo hàm bị chặn. Như trong @prop:esb-chain, với một hàm của $N$ biến, ta có $v \in H^1(U)$ và $\nabla v = \sum_\alpha t^\alpha \nabla u^\alpha$. Tương tự, $t^\alpha$ bị chặn và thuộc $H^1(U)$, với $\nabla t^\alpha = \frac1v (\nabla u^\alpha - t^\alpha \nabla v)$. Lấy $\varphi \in C_c^\infty(U)$, $\varphi \ge 0$. Lấy $\varphi t^\alpha$ làm hàm thử trong phương trình thứ $\alpha$ rồi cộng lại:
$$ 0 = \int a \nabla v \cdot \nabla \varphi \, dx + \int \frac{\varphi}{v} \Big( \sum_\alpha a \nabla u^\alpha \cdot \nabla u^\alpha - a \nabla v \cdot \nabla v \Big) \, dx . $$
Dạng $|w|_a^2 = a w \cdot w$ là bình phương của một chuẩn. Vậy $|\nabla v|_a \le \sum_\alpha |t^\alpha| \, |\nabla u^\alpha|_a \le \big( \sum_\alpha |\nabla u^\alpha|_a^2 \big)^{1/2}$, và biểu thức trong ngoặc cuối không âm. Do đó $\int a \nabla v \cdot \nabla \varphi \, dx \le 0$.

*Phần 2.* Khi $\varepsilon \to 0$, ta có $v \to |u|$ trong $L^2$, và $|\nabla v|$ bị chặn trong $L^2$. Vậy $\nabla v \to \nabla |u|$ yếu theo một dãy, và bất đẳng thức vẫn đúng khi lấy giới hạn. Cận cần tìm là @thm:edg-bounded cho nghiệm dưới $|u|$. Đây là một phát biểu về một hàm, nên $C$ chỉ phụ thuộc vào $n$, $a_0$ và $a_1$.

*Phần 3.* Đây là @thm:emx-weak-solutions cho nghiệm dưới $|u|$ và $k_0 = K$. Các giá trị của $u$ không thể ra khỏi hình cầu bán kính $K$, mặc dù từng phương trình riêng lẻ chỉ cho $|u^\alpha| \le K$.

*Phần 4.* Ở đẳng thức $\sum_\alpha t^\alpha a \nabla u^\alpha = a \nabla v$. Với các ma trận $a^\alpha$ khác nhau, tích phân thứ nhất không chỉ phụ thuộc vào $\nabla v$. Mỗi thành phần vẫn bị chặn, theo @thm:edg-bounded, nhưng $|u|$ không nhất thiết thỏa mãn nguyên lý cực đại.
:::

::: solution exr:esy-harmonic-map
*Phần 1.* Với $|t|$ nhỏ ta có $|u + t\varphi|^2 = 1 + 2t \, u \cdot \varphi + t^2 |\varphi|^2 \ge \frac14$, và $u_t$ là một hàm trơn của $u$, $\varphi$ và $t$. Vậy $\nabla u_t$ là một đa thức bậc $3$ theo $t$ chia cho các lũy thừa của $|u + t\varphi|$, với các hệ số không vượt quá $C (1 + |\nabla u|)$. Ta có thể lấy đạo hàm dưới dấu tích phân. Tại $t = 0$, đạo hàm của $u_t$ là $\psi = \varphi - (u \cdot \varphi) u$, nên đạo hàm của $|\nabla u_t|^2$ là $2 \, \nabla u : \nabla \psi$. Từ $|u|^2 = 1$ ta có $\sum_\alpha u^\alpha \nabla u^\alpha = 0$, và do đó
$$ \nabla u : \nabla \big( (u \cdot \varphi) u \big) = (u \cdot \varphi) |\nabla u|^2 + \sum_\alpha u^\alpha \, \nabla u^\alpha \cdot \nabla (u \cdot \varphi) = |\nabla u|^2 \, u \cdot \varphi . $$
Vậy $\int \nabla u : \nabla \psi \, dx = 0$ chính là @eq:esy-harmonic-map.

*Phần 2.* $\Delta (x_\alpha r^{-1}) = x_\alpha \Delta r^{-1} + 2 \, \partial_\alpha r^{-1} = (3 - n) x_\alpha r^{-3} - 2 x_\alpha r^{-3} = -(n - 1) \, r^{-2} \, \frac{x_\alpha}{r}$, và $|\nabla u|^2 = (n - 1) r^{-2}$.

*Phần 3.* Theo @exr:esy-hedgehog-power, năng lượng hữu hạn, và $u \in H^1(B_1; \mathbb{R}^3)$. Với $\varphi \in C_c^\infty(B_1; \mathbb{R}^3)$ bằng $0$ ở gần $0$, phần 2 và một lần tích phân từng phần cho @eq:esy-harmonic-map. Với $\varphi$ tổng quát, lấy các hàm $\xi_k$ với $0 \le \xi_k \le 1$, $\xi_k = 1$ ở gần $0$, $\lVert \nabla \xi_k \rVert \to 0$ và $\xi_k \to 0$ hầu khắp nơi, như trong @exr:esb-point-capacity. Dùng phương trình cho $(1 - \xi_k) \varphi$, sau khi làm trơn. Vế trái hội tụ vì $\nabla(\xi_k \varphi) \to 0$ trong $L^2$, và vế phải hội tụ theo định lý hội tụ bị trội với hàm trội $|\nabla u|^2 \sup |\varphi|$.
:::

::: solution exr:esy-degiorgi
*Phần 1.* Như trong @eq:esy-dg-gradient, $B : \nabla u = c \, r^{-\gamma}$ với $c = p (n - \gamma) + q (1 - \gamma)$. Thông lượng có $a = 1 + cp$ và $b = cq - \gamma$. Theo @eq:esy-dg-divergence, divergence bằng $0$ khi và chỉ khi
$$ \big( p (n - \gamma) + q (1 - \gamma) \big) \, \big( (n - 1 - \gamma) q - \gamma p \big) = \gamma (n - \gamma) . $$
Với $\gamma < \frac n2$, năng lượng hữu hạn, và điểm $0$ được xử lý như trong chứng minh của @thm:esy-de-giorgi. Với $\gamma = 1$, đây là @eq:esy-gm-condition.

*Phần 2.* Với $B$ này, cả hai thừa số bằng $K (n - 1)(n - 2\gamma)$. Vậy
$$ K^2 = \frac{\gamma (n - \gamma)}{(n - 1)^2 (n - 2\gamma)^2} . $$
Vế phải tăng từ $0$ đến $\infty$ trên $(0, \frac n2)$, nên $\gamma$ và $K$ xác định lẫn nhau. Nghiệm không bị chặn khi $\gamma > 1$, tức là khi $K > \frac{1}{(n - 2) \sqrt{n - 1}}$. Hệ của De Giorgi có $K = 1$. Trong mặt phẳng, cận này là vô hạn, phù hợp với @cor:esy-plane.

*Phần 3.* Ở đây $a_0 = 1$ và $a_1 = 1 + K^2 n^2 (n - 1)$. Với các nghiệm không bị chặn, $\frac{a_1}{a_0} > 1 + \frac{n^2}{(n - 2)^2}$, và mọi số như vậy đều đạt được. Cận này là $10$ khi $n = 3$, và nó tiến tới $2$ khi $n \to \infty$. Theo @rem:esy-close, phải có một số lớn hơn $1$ mà khi tỉ số nhỏ hơn số đó thì điều này không thể xảy ra.

*Phần 4.* Hàm dưới dấu tích phân là một dạng toàn phương của gradient với các hệ số phụ thuộc vào $x$, như trong @eq:esy-dg-energy. Định lý dùng để so sánh là tính liên tục của các hàm cực trị trong trường hợp một hàm [@degiorgi1957]. Hãy so sánh số mũ trong bài báo với @eq:esy-dg-exponent, và để ý rằng bài báo chỉ có ba trang.
:::

::: solution exr:esy-giusti-miranda-paper
*Phần 1.* Với $A_k(y) = A \big( x_k + R_k y, \, m_k + \varepsilon_k v_k(y) \big)$ ta có $\operatorname{div}(A_k \nabla v_k) = 0$ trong $B_1$. Tích phân bằng $\frac{R_k^2}{\varepsilon_k^2} R_k^{-n} \int_{B_{R_k}(x_k)} |\nabla u_k|^2 \, dx = 1$.

*Phần 2.* Giá trị trung bình của $v_k$ bằng $0$, nên theo @eq:esy-poincare, dãy này bị chặn trong $H^1(B_1; \mathbb{R}^N)$. Theo @thm:esm-rellich-kondrachov, một dãy con hội tụ tới $v$ trong $L^2$ và hầu khắp nơi, và $\nabla v_k \to \nabla v$ yếu trong $L^2$. Các ánh xạ $A(x_k, m_k)$ bị chặn bởi $a_1$, nên theo một dãy con, chúng hội tụ tới một ánh xạ hằng $A_0$ với cùng các hằng số. Theo @eq:esy-modulus, $|A_k(y) - A(x_k, m_k)| \le \chi(R_k^2 + \varepsilon_k^2 |v_k(y)|^2) \to 0$ hầu khắp nơi. Với một hàm thử $\varphi$, các hàm $A_k^T \nabla \varphi$ hội tụ trong $L^2$ theo định lý hội tụ bị trội, và $\nabla v_k$ hội tụ yếu. Vậy $\int A_0 \nabla v : \nabla \varphi \, dy = 0$.

*Phần 3.* Mọi hình cầu đều có tâm $0$, và $m$ là giá trị trung bình của $v$ trên $B_{2\tau}$. Theo @lem:esy-caccioppoli (a),
$$ \int_{B_\tau} |\nabla v_k|^2 \, dy \le \frac{C}{\tau^2} \int_{B_{2\tau}} |v_k - m|^2 \, dy \to \frac{C}{\tau^2} \int_{B_{2\tau}} |v - m|^2 \, dy \le C \int_{B_{2\tau}} |\nabla v|^2 \, dy \le C \tau^n . $$
Bước cuối là @eq:esy-decay, với $\int_{B_1} |\nabla v|^2 \, dy \le 1$. Giả thiết nói rằng $\tau^{2-n} \int_{B_\tau} |\nabla v_k|^2 \, dy > K \tau^2$. Cho $k \to \infty$, ta được $K \le C$. Vậy khi $K > C$, điều này vô lý: nếu $R$ và $E(x_0, R)$ đủ nhỏ, thì $E(x_0, \tau R) \le K \tau^2 E(x_0, R)$, và đây là bước mà chứng minh của @lem:esy-small-energy lặp lại.

*Phần 4.* Trước hết hãy viết ra các giả thiết của họ về các hệ số, và so sánh chúng với các giả thiết của @thm:esy-partial. Sau đó tìm đại lượng nhỏ trên một hình cầu ở đầu phép lặp, và tìm bổ đề đo tập mà ở đó đại lượng này không nhỏ. [@giaquinta1983, Các chương IV và VI] có phương pháp gián tiếp của bài tập này và phương pháp trực tiếp của @sec:esy-partial.
:::

::: solution exr:esy-residual-compute
*Phần 1.* Các giá trị với $p = \gamma \pm 0.02$ và $\gamma \pm 0.05$ có trong @ex:esy-residual-table. Thừa số trong @eq:esy-dg-polynomial có dấu dương khi $p < \gamma$, và khi đó phần dư hướng ra xa $0$. Khi $p > \gamma$, nó hướng về $0$.

*Phần 2.* Bắt đầu với khoảng $[0.1, \frac n2]$ và một điểm $x$, rồi chia đôi khoảng theo dấu của tích vô hướng của phần dư với $x$. Các kết quả nằm trong hàng của $B$.

*Phần 3.* Theo @exr:esy-degiorgi với $K = \frac12$, $1$ và $2$, các giá trị chính xác là $\frac n2 \Big( 1 - \frac{1}{\sqrt{4K^2 (n-1)^2 + 1}} \Big)$. Chương trình tìm được cùng các số đó:

| sự ghép | $n = 3$ | $n = 4$ | $n = 5$ |
| --- | --- | --- | --- |
| $\frac12 B$ | $0.8292$ | $1.3675$ | $1.8937$ |
| $B$ | $1.1362$ | $1.6712$ | $2.1899$ |
| $2B$ | $1.3139$ | $1.8339$ | $2.3441$ |

Mọi nghiệm đều không bị chặn, trừ nghiệm với $n = 3$ và $\frac12 B$. Khi đó $|u| = |x|^{0.1708}$, và nghiệm liên tục Hölder.
:::

::: solution exr:esy-lean-exponent
Với $\frac1s$ thay cho căn, ta có $\gamma (n - \gamma) = \frac{n^2}{4} \big( 1 - \frac{1}{s^2} \big)$. Nhân với $s^2$ rồi thay $s^2 - 1 = (2n - 2)^2$ vào.

```lean
import Mathlib

/-- The exponent of De Giorgi's example. -/
theorem de_giorgi_exponent (n s γ : ℝ) (hs : 0 < s) (h : s ^ 2 = (2 * n - 2) ^ 2 + 1)
    (hγ : γ = n / 2 * (1 - 1 / s)) :
    γ * (n - γ) * ((2 * n - 2) ^ 2 + 1) = n ^ 2 * (n - 1) ^ 2 := by
  have h1 : γ * (n - γ) * s ^ 2 = n ^ 2 / 4 * (s ^ 2 - 1) := by
    rw [hγ]
    field_simp
    ring
  rw [← h, h1, h]
  ring

/-- The number s of the text is a square root. -/
example (n : ℝ) : √((2 * n - 2) ^ 2 + 1) ^ 2 = (2 * n - 2) ^ 2 + 1 :=
  Real.sq_sqrt (by positivity)
```
:::
