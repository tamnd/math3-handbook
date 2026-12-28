---
title: "Mở rộng hàm Hamilton"
source: content/G16-symplectic-geometry/10-non-squeezing/06-nsqz-extension.md
source_hash: "181d4585"
translator: agent
reviewed_by: ""
---

Ta muốn có một điểm tới hạn của tác dụng với giá trị dương. Hàm $H$ có giá compact, nên ở xa gốc tọa độ ta không kiểm soát được tác dụng của nó. Mục này thay $H$ bằng một hàm $K$ tăng như một dạng toàn phương. Sau đó mục này chứng minh hai ước lượng làm lộ ra một yên ngựa.

Trong mục này và hai mục tiếp theo, $n \ge 1$, $m > \pi$ và $H$ là như trong @thm:nsqz-periodic. Ta thực hiện các lựa chọn lần lượt, và mỗi lựa chọn chỉ phụ thuộc vào các lựa chọn trước đó. Danh sách ở cuối mục nhắc lại chúng theo thứ tự.

## Chuẩn bị

*Số $\varepsilon$.* Chọn $\varepsilon$ với $0 < \varepsilon < \pi$ và $\pi + \varepsilon < m$. Điều này làm được vì $m > \pi$.

*Điểm.* Cho $H = m$ ở gần điểm $z_0$. Hình trụ $Z(1)$ liên thông và chứa $0$ và $z_0$. Theo @thm:darb-transitive, có một vi phôi symplectic $\psi$ của $Z(1)$ với $\psi(0) = z_0$. Nó là ánh xạ đồng nhất bên ngoài một tập con compact của $Z(1)$, nên nó mở rộng được lên $\mathbb{R}^{2n}$ bằng ánh xạ đồng nhất. Hàm $H \circ \psi$ có mọi tính chất của $H$, và nó bằng $m$ ở gần $0$. Theo phép tính trong @eq:nsqz-carry, ánh xạ $\psi$ đưa các quỹ đạo của $H \circ \psi$ đến các quỹ đạo của $H$, với cùng thời gian. Vậy chỉ cần chứng minh @thm:nsqz-periodic cho $H \circ \psi$. Từ đây ta viết $H$ cho hàm này. Lấy $\delta$ với $0 < \delta \le 1$ và $H = m$ khi $|z| < \delta$.

*Dạng toàn phương.* Với $M > 0$, cho
$$ q(z) = |z_1|^2 + \frac1{M^2}\sum_{j = 2}^n|z_j|^2 = \sum_{j = 1}^n\mu_j|z_j|^2 , \qquad \mu_1 = 1 , \quad \mu_2 = \dots = \mu_n = \frac1{M^2} . $$ {#eq:nsqz-q}
Trên giá compact của $H$, số $|z_1|^2$ có một giá trị lớn nhất nhỏ hơn $1$, và các tọa độ khác bị chặn. Vậy ta có thể chọn $M \ge 2$ sao cho giá của $H$ nằm trong $\{ q < 1 \}$. Tập $\{ q < 1 \}$ là một ellipsoid dài trong $Z(1)$. Theo ký hiệu của @eq:slin-ellipsoid, nó là $E(\pi, \pi M^2, \dots, \pi M^2)$.

## Hàm mới

*Hàm $f$.* Cho $h$ là hàm bậc thang trơn của @lem:pou-step, và cho
$$ f(s) = m + (\pi + \varepsilon)\int_1^s h\Bigl(\frac{v - 1}{\ell}\Bigr)dv , \qquad \ell = 2\Bigl(\frac m{\pi + \varepsilon} - 1\Bigr) > 0 . $$ {#eq:nsqz-f}
Nó là trơn, với $f = m$ khi $s \le 1$ và $0 \le f' \le \pi + \varepsilon$. Với $s \ge 1 + \ell$, độ dốc là $\pi + \varepsilon$. Vì $h(t) + h(1 - t) = 1$, tích phân của $h(\frac{v - 1}\ell)$ từ $1$ đến $1 + \ell$ là $\frac\ell2$. Vậy $f(1 + \ell) = m + (\pi + \varepsilon)\frac\ell2 = (\pi + \varepsilon)(1 + \ell)$, theo cách chọn $\ell$. Hiệu $f(s) - (\pi + \varepsilon)s$ không tăng, và nó bằng $0$ với $s \ge 1 + \ell$. Vậy
$$ f(s) \ge (\pi + \varepsilon)s \ \text{ với } s \ge 1 , \qquad f(s) = (\pi + \varepsilon)s \ \text{ với } s \ge 1 + \ell . $$ {#eq:nsqz-f-bounds}
Ở đây điều kiện $m > \pi + \varepsilon$ là cần thiết. Nếu $m < \pi + \varepsilon$, thì một hàm với $f(1) = m$ và $f' \le \pi + \varepsilon$ nằm dưới đường thẳng $(\pi + \varepsilon)s$ với mọi $s \ge 1$. @fig:nsqz-extension cho thấy $f$ và đường thẳng này.

::: figure fig:nsqz-extension {fig=g16-nsqz-extension width=0.95}
Hàm đã mở rộng với $m = 3.5$ và $\varepsilon = .2$. (a) Đồ thị của $K$ theo $q$ dọc theo trục của $z_1$. Với $q < 1$ nó là $m - H$, màu xanh lam, và với $q > 1$ nó là $f(q)$, màu cam. Đường nét đứt là $\pi q$. (b) Phần ở gần $q = 1$. Ở đó $f$ nằm phía trên đường thẳng $(\pi + \varepsilon)q$, nét mảnh, và nhập vào đường thẳng này tại $q = 1 + \ell$.
:::

*Hàm $K$.* Đặt
$$ K(z) = \begin{cases} m - H(z) & \text{nếu } q(z) \le 1 , \\ f(q(z)) & \text{nếu } q(z) \ge 1 . \end{cases} $$ {#eq:nsqz-extended-function}
Ở gần tập $\{ q = 1 \}$ ta có $H = 0$. Vậy trên một lân cận mở của $\{ q \ge 1 \}$, hai hàm $f(q)$ và $K$ trùng nhau, và $K$ là trơn.

::: lemma lem:nsqz-bounds (Bốn tính chất của $K$) {lean="none: depends on the smooth step and the cutoff functions of this volume"}
Cho $C = m/\delta^4 + 2\pi$. Với mọi $z \in \mathbb{R}^{2n}$:

1. $K(z) \ge 0$;
2. $K(z) \le C|z|^4$;
3. $K(z) \ge (\pi + \varepsilon)(q(z) - 1)$;
4. $\nabla K(z) = 2(\pi + \varepsilon)(\mu_1z_1, \dots, \mu_nz_n) + b(z)$, trong đó $b$ là một ánh xạ trơn có giá compact.
:::

::: proof
*Phần 1.* Với $q \le 1$, đây là $H \le m$. Với $q \ge 1$ ta có $f \ge m > 0$.

*Phần 2.* Nếu $|z| < \delta$, thì $q(z) \le |z|^2 < 1$ và $K(z) = m - m = 0$. Nếu $|z| \ge \delta$ và $q(z) \le 1$, thì $K(z) \le m \le m|z|^4/\delta^4$, vì $H \ge 0$. Nếu $q(z) \ge 1$, thì $|z|^2 \ge q(z) \ge 1$. Từ $f' \le \pi + \varepsilon < 2\pi$ ta được $K(z) \le m + 2\pi q(z) \le m|z|^4 + 2\pi|z|^4 \le C|z|^4$.

*Phần 3.* Với $q \le 1$, vế phải nhiều nhất là $0$, và ta dùng phần 1. Với $q \ge 1$, điều này suy ra từ @eq:nsqz-f-bounds.

*Phần 4.* Với $q \ge 1 + \ell$ ta có $K = (\pi + \varepsilon)q$, và gradient của nó là số hạng thứ nhất. Vậy $b$ bằng $0$ bên ngoài tập compact $\{ q \le 1 + \ell \}$.
:::

## Các quỹ đạo ở bên ngoài không có tác dụng dương

::: lemma lem:nsqz-outside (Tác dụng ở bên ngoài) {lean="none: Mathlib has no action functional on loops"}
Cho $x$ là một vòng trơn với $x' = X_K(x)$. Nếu $x$ là hằng, hoặc nếu $q(x(t)) \ge 1$ với một $t$ nào đó, thì $\Phi(x) \le 0$.
:::

::: proof
Nếu $x$ là hằng, thì $\Phi(x) = -K(x) \le 0$ theo @lem:nsqz-bounds.

Trong trường hợp còn lại, ta có thể dời thời gian sao cho $q_0 = q(x(0)) \ge 1$. Trên một tập mở chứa $\{ q \ge 1 \}$ ta có $K = f(q)$. Ở đó phương trình $x' = -i\nabla K(x)$ nói rằng $x_j' = -2if'(q(x))\mu_jx_j$ với mỗi $j$. Đặt
$$ y_j(t) = e^{-2if'(q_0)\mu_jt}\,x_j(0) . $$ {#eq:nsqz-outside-orbits}
Các tọa độ quay với các tốc độ khác nhau, nhưng không $|y_j|$ nào thay đổi. Vậy $q(y(t)) = q_0 \ge 1$ với mọi $t$, và $y$ là nghiệm của cùng phương trình đó. Theo tính duy nhất, $x = y$. Bây giờ $\langle ix', x\rangle = \sum_j2f'(q_0)\mu_j|x_j|^2 = 2f'(q_0)q_0$. Theo @lem:nsqz-action
$$ \Phi(x) = f'(q_0)q_0 - f(q_0) \le (\pi + \varepsilon)q_0 - f(q_0) \le 0 . $$
Bước cuối cùng là @eq:nsqz-f-bounds.
:::

::: corollary cor:nsqz-enough (Những gì còn phải chứng minh) {lean="none: Mathlib has no action functional on loops"}
Nếu có một vòng trơn $x$ với $x' = X_K(x)$ và $\Phi(x) > 0$, thì @thm:nsqz-periodic đúng với $H$.
:::

::: proof
Theo @lem:nsqz-outside, $x$ không là hằng, và $q(x(t)) < 1$ với mọi $t$. Trên tập mở $\{ q < 1 \}$ ta có $K = m - H$, nên $X_K = -X_H$. Cho $y(t) = x(-t)$. Khi đó $y'(t) = -X_K(x(-t)) = X_H(y(t))$. Vậy $y$ là một quỹ đạo của $H$ có chu kỳ $1$, và nó không là hằng.
:::

## Hai ước lượng

Cho $e(t) = (e^{-2\pi it}, 0, \dots, 0)$. Nó nằm trong $E_N^+$ với mỗi $N \ge 1$, và $\lVert e \rVert^2 = 2\pi$. Cho
$$ S_0 = \frac{\pi}{2C} , \qquad \beta = \frac{\pi^2}{4C} , \qquad \nu = \min\Bigl(\varepsilon, \frac12, \frac{\pi + \varepsilon}{M^2}\Bigr) , \qquad \rho = \sqrt{\frac{\pi + \varepsilon}{\nu}} . $$ {#eq:nsqz-constants}
Mặt cầu $\Gamma_N$ và nửa hình cầu $\Sigma_N$ là các tập
$$ \begin{aligned} \Gamma_N &= \Bigl\{ x \in E_N^+ : \sum_{k = 1}^{N}k|x_k|^2 = S_0 \Bigr\} , \\ \Sigma_N &= \bigl\{ y + se : y \in E_N^- \oplus E^0 ,\ \lVert y \rVert \le \rho ,\ 0 \le s \le \rho \bigr\} . \end{aligned} $$ {#eq:nsqz-gamma-sigma}
Tập thứ nhất là mặt cầu bán kính $\sqrt{2\pi S_0}$ trong $E_N^+$. Tập thứ hai nằm trong không gian $E_N^- \oplus E^0 \oplus \mathbb{R}e$. Biên $\partial\Sigma_N$ của nó trong không gian này gồm các điểm với $s = 0$, $s = \rho$ hoặc $\lVert y \rVert = \rho$. Cụm từ *nửa hình cầu* là một cách nói hình ảnh để chỉ tích này của một hình cầu và một đoạn.

::: lemma lem:nsqz-linking-values (Các giá trị trên mặt cầu và trên nửa hình cầu) {lean="none: depends on the extended function of this section"}
Với mỗi $N \ge 1$:

1. $\Phi \ge \beta > 0$ trên $\Gamma_N$;
2. $\Phi \le 0$ trên $\partial\Sigma_N$;
3. $\Phi \le \pi\rho^2$ trên $\Sigma_N$.
:::

::: proof
*Phần 1.* Cho $x \in \Gamma_N$. Theo @eq:nsqz-quadratic-part, theo phần 2 của @lem:nsqz-bounds và theo @lem:nsqz-l4,
$$ \Phi(x) \ge \pi S_0 - C\int|x|^4\,dt \ge \pi S_0 - CS_0^2 = \frac{\pi^2}{2C} - \frac{\pi^2}{4C} = \beta . $$

*Phần 2 và 3.* Cho $x = y + se \in \Sigma_N$ với $y = y^- + y_0$. Phần bậc hai của $\Phi$ là $\pi s^2 - \frac12\lVert y^- \rVert^2$. Vì $K \ge 0$, ta được $\Phi(x) \le \pi s^2 \le \pi\rho^2$, và đó là phần 3. Nếu $s = 0$, cùng ước lượng đó cho $\Phi(x) \le 0$.

Còn phải xét các điểm với $s = \rho$ hoặc $\lVert y \rVert = \rho$. Dạng $q$ là một tổng theo các tọa độ $z_j$ với các trọng số $\mu_j$. Các số hạng có $k$ khác nhau trực giao với nhau trong mỗi tọa độ, nên không có số hạng hỗn hợp nào:
$$ \int q(x(t))\,dt = \sum_{k}q(x_k) \ge s^2 + q(y_0) \ge s^2 + \frac{|y_0|^2}{M^2} . $$ {#eq:nsqz-no-mixed}
Cùng với phần 3 của @lem:nsqz-bounds,
$$ \begin{aligned} \Phi(x) &\le \pi s^2 - \tfrac12\lVert y^- \rVert^2 - (\pi + \varepsilon)\Bigl(s^2 + \frac{|y_0|^2}{M^2} - 1\Bigr) \\ &= -\varepsilon s^2 - \tfrac12\lVert y^- \rVert^2 - \frac{\pi + \varepsilon}{M^2}|y_0|^2 + (\pi + \varepsilon) \\ &\le -\nu\bigl(s^2 + \lVert y \rVert^2\bigr) + (\pi + \varepsilon) . \end{aligned} $$ {#eq:nsqz-far-part}
Nếu $s = \rho$ hoặc $\lVert y \rVert = \rho$, thì dòng cuối nhiều nhất là $-\nu\rho^2 + (\pi + \varepsilon) = 0$.
:::

Độ dốc $\pi + \varepsilon$ được dùng ở đây: một dạng toàn phương có độ dốc $\pi$ sẽ chỉ triệt tiêu số hạng $\pi s^2$, và không gì đẩy $\Phi$ xuống dưới $0$ khi $s$ lớn. Vậy $m > \pi$ cho chỗ để có một hàm thắng được tác dụng của vòng $e$.

::: example ex:nsqz-constants (Các hằng số cho một hàm)
Cho $n = 2$ và $m = 3.5$. Cho $H$ là một hàm của $|z|$ bằng $3.5$ với $|z| \le \frac12$ và bằng $0$ với $|z|^2 \ge .9$, và giảm ở giữa. Lấy $\varepsilon = .2$, $\delta = \frac12$ và $M = 2$. Khi đó $\pi + \varepsilon = 3.3416$ và $\ell = .0948$. Tiếp theo, $C = 56 + 2\pi = 62.28$, $S_0 = .0252$ và $\beta = .0396$. Số nhỏ nhất trong ba số trong $\nu$ là $\varepsilon = .2$, nên $\rho^2 = 16.71$ và $\pi\rho^2 = 52.49$. Vậy ta tìm một giá trị tới hạn nằm giữa $.0396$ và $52.49$. Các ước lượng khá rộng rãi. Chúng chỉ cần dương và hữu hạn, và không chứa $N$.
:::

## Thứ tự của các lựa chọn

Các đối tượng cho trước là $n$, $m$ và $H$. Các lựa chọn là:

1. $\varepsilon$ với $0 < \varepsilon < \pi$ và $\pi + \varepsilon < m$;
2. ánh xạ $\psi$, rồi $\delta \le 1$ với $H = m$ khi $|z| < \delta$;
3. $M \ge 2$, sao cho giá của $H$ nằm trong $\{ q < 1 \}$;
4. $\ell$ và $f$ theo @eq:nsqz-f, chúng xác định $K$ và ánh xạ $b$;
5. $C$ từ $m$ và $\delta$, rồi $S_0$ và $\beta$ từ $C$;
6. $\rho$ từ $\varepsilon$ và $M$;
7. các số $\kappa$ và $B_0$ của @sec:nsqz-linking, từ $\varepsilon$, $M$ và $b$;
8. $N \ge 1$, là tùy ý, và tiến tới vô cực trong @sec:nsqz-limit.

Không số nào trong bảy dòng đầu phụ thuộc vào $N$. Không ước lượng nào cần $N$ lớn.

::: check chk:nsqz-extension
1. Phần nào của @lem:nsqz-bounds dùng $H \ge 0$, và phần nào dùng $H \le m$?
2. Cho $n = 1$. Những vòng nào là các quỹ đạo có chu kỳ $1$ của $K$ với $q \ge 1 + \ell$?
3. Vì sao bất đẳng thức $\Phi \le 0$ không đúng trên toàn bộ $\Sigma_N$?
4. Tìm $\beta$ nếu $m = 4$ và $\delta = 1$. $\delta = 1$ có thể xảy ra với một hàm $H$ như trong @thm:nsqz-periodic hay không?
:::
