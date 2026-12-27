---
title: "Biến đổi Hankel"
source: content/N23-special-functions-asymptotics-approximation/11-mellin-and-hankel/07-melh-hankel.md
source_hash: "fa23c583"
translator: agent
reviewed_by: ""
---

## Một phép biến đổi với một hàm Bessel

Theo @thm:bsfn-radial-fourier, biến đổi Fourier của một hàm của $|x|$ trong $\mathbb{R}^d$ là một tích phân trên $(0, \infty)$ với nhân $J_{d/2-1}$. Bây giờ ta nghiên cứu nhân này với mọi cấp $\nu > -1$, mà không có một số chiều nào đứng sau.

::: definition def:melh-hankel (Biến đổi Hankel) {lean="none: Mathlib có các hàm Bessel phức nhưng không có biến đổi Hankel"}
Cho $\nu > -1$ thực, và cho $f \colon (0, \infty) \to \mathbb{C}$ liên tục với giá compact trong $(0, \infty)$. **Biến đổi Hankel** cấp $\nu$ của $f$ là
$$ \mathcal{H}_\nu f(y) = \int_0^\infty f(x) \, J_\nu(xy) \, x \, dx \qquad (y > 0) . $$ {#eq:melh-hankel}
:::

Ta dùng cùng công thức này cho các hàm khác nếu tích phân hội tụ tuyệt đối. Không gian tự nhiên là $L^2((0, \infty), x \, dx)$ với $\langle f, g \rangle = \int_0^\infty \overline{f(x)} \, g(x) \, x \, dx$. Với $\nu = \frac d2 - 1$, thừa số $x$ là phần còn lại của thể tích trong $\mathbb{R}^d$. Một số sách lấy nhân $\sqrt{xy} \, J_\nu(xy)$ và độ đo $dx$; đó cũng là toán tử ấy, viết cho hàm $\sqrt x \, f(x)$.

Ta cần một cận cho mọi $\nu > -1$: có một $C_\nu$ sao cho
$$ |J_\nu(x)| \le C_\nu \, x^\nu (1 + x^2) \qquad (x > 0) . $$ {#eq:melh-bessel-bound}
Với $\nu > -\frac12$ ta còn có $|J_\nu(x)| \le C_\nu x^\nu$, vì côsin trong tích phân Poisson @eq:bsfn-poisson không vượt quá 1. Với $-1 < \nu \le -\frac12$, hệ thức truy hồi @eq:frob-bessel-three-term cho $J_\nu(x) = \frac{2(\nu + 1)}{x} J_{\nu+1}(x) - J_{\nu+2}(x)$. Các cấp ở vế phải đều dương, và từ đó suy ra cận.

## Biến đổi Hankel là unita

Với $n \ge 0$, gọi $L_n^{(\nu)}$ là đa thức Laguerre (@def:opol-classical) và đặt
$$ \phi_n(x) = x^\nu e^{-x^2/2} L_n^{(\nu)}(x^2) \qquad (x > 0) . $$ {#eq:melh-eigenfunctions}

::: theorem thm:melh-hankel-plancherel (Định lý Plancherel cho biến đổi Hankel) {lean="none: Mathlib không có biến đổi Hankel"}
Cho $\nu > -1$ thực.

1. Các hàm $\phi_n$, $n \ge 0$, lập thành một cơ sở trực giao của $L^2((0, \infty), x \, dx)$. Tích phân @eq:melh-hankel hội tụ tuyệt đối đối với các hàm này, và $\mathcal{H}_\nu \phi_n = (-1)^n \phi_n$.
2. Từ các hàm liên tục có giá compact trong $(0, \infty)$, $\mathcal{H}_\nu$ mở rộng được theo đúng một cách thành một toán tử bị chặn trên $L^2((0, \infty), x \, dx)$. Toán tử này là unita và là nghịch đảo của chính nó. Nói riêng
$$ \int_0^\infty |\mathcal{H}_\nu f(y)|^2 \, y \, dy = \int_0^\infty |f(x)|^2 \, x \, dx . $$ {#eq:melh-hankel-plancherel}
3. Với $f \in L^2((0, \infty), x \, dx)$, các hàm $y \mapsto \int_{1/N}^N f(x) J_\nu(xy) \, x \, dx$ tiến tới $\mathcal{H}_\nu f$ trong không gian này. Nếu tích phân @eq:melh-hankel hội tụ tuyệt đối với hầu hết mọi $y$, thì tích phân ấy bằng $\mathcal{H}_\nu f(y)$ với hầu hết mọi $y$.
:::

Chứng minh có bốn bước.

1. Ta tính $\mathcal{H}_\nu$ trên không gian $V_n$ gồm các hàm $x^\nu e^{-x^2/2} q(x^2)$ với $q$ là một đa thức có bậc không vượt quá $n$. Toán tử này biến $V_n$ vào chính $V_n$.
2. Toán tử $\mathcal{H}_\nu$ đối xứng. Vì $\phi_n \in V_n$ trực giao với $V_{n-1}$, hàm này phải là một hàm riêng.
3. Họ $\phi_n$ đầy đủ, theo định lý về các đa thức trong Chương 8. Vậy có một toán tử unita $U$ với $U \phi_n = (-1)^n \phi_n$.
4. Với $f$ liên tục có giá compact, $U f$ là tích phân @eq:melh-hankel. Khẳng định này không hiển nhiên, vì $U$ được định nghĩa bằng một chuỗi trong $L^2$.

::: proof
*Bước 1.* Đặt $\psi_m(x) = x^{\nu + 2m} e^{-x^2/2}$ với số nguyên $m \ge 0$, nên $V_n$ được sinh bởi $\psi_0, \dots, \psi_n$. Ta thay chuỗi của $J_\nu(xy)$ (@def:frob-bessel) vào và lấy tích phân theo từng số hạng. Với $w = \frac{x^2}{2}$ ta có $\int_0^\infty x^{2\nu + 2m + 2k + 1} e^{-x^2/2} \, dx = 2^{\nu + m + k} \, \Gamma(\nu + m + k + 1)$. Với $z = \frac{y^2}{2}$, ta được
$$ \mathcal{H}_\nu \psi_m(y) = \sum_{k=0}^\infty \frac{(-1)^k (y/2)^{\nu + 2k}}{k! \, \Gamma(\nu + k + 1)} \, 2^{\nu + m + k} \, \Gamma(\nu + m + k + 1) = 2^m y^\nu \sum_{k=0}^\infty \frac{(-z)^k}{k!} \, (\nu + k + 1)_m . $$
Chuỗi cuối cùng hội tụ tuyệt đối. Vậy tổng các tích phân của các môđun hữu hạn, và việc đổi thứ tự là hợp lệ theo @thm:fub-tonelli và @thm:fub-fubini. Ký hiệu Pochhammer $(\nu + k + 1)_m$ là một đa thức theo $k$ có bậc $m$ và hệ số đầu bằng 1. Vậy ta viết được ký hiệu ấy thành $\sum_{j=0}^m b_j \, k (k - 1) \cdots (k - j + 1)$ với $b_m = 1$. Vì $\sum_k \frac{(-z)^k}{k!} \, k (k-1) \cdots (k - j + 1) = (-z)^j e^{-z}$, ta được
$$ \mathcal{H}_\nu \psi_m(y) = 2^m \, y^\nu e^{-y^2/2} \sum_{j=0}^m b_j \Big( {-\frac{y^2}{2}} \Big)^j . $$ {#eq:melh-hankel-gaussian}
Hàm này thuộc $V_m$, và số hạng cao nhất của hàm là $(-1)^m y^{\nu + 2m} e^{-y^2/2}$. Vậy $\mathcal{H}_\nu$ biến $V_n$ vào $V_n$, và với mỗi $f \in V_n$ ta có $\mathcal{H}_\nu f - (-1)^n f \in V_{n-1}$, trong đó $V_{-1} = \{0\}$.

*Bước 2.* Cho $g \in V_n$ với một $n$ nào đó, và cho $f$ thuộc một $V_m$ nào đó hoặc liên tục với giá compact trong $(0, \infty)$. Khi đó
$$ \int_0^\infty \mathcal{H}_\nu f(y) \, g(y) \, y \, dy = \int_0^\infty f(x) \, \mathcal{H}_\nu g(x) \, x \, dx . $$ {#eq:melh-hankel-symmetric}
Đây là @thm:fub-fubini. Thật vậy, $|f(x)|$ và $|g(x)|$ không vượt quá $C x^\nu (1 + x)^L e^{-x^2/2}$ với $C$ và $L$ nào đó, và $1 + x^2 y^2 \le (1 + x^2)(1 + y^2)$. Vậy theo @eq:melh-bessel-bound, $|f(x) \, g(y) \, J_\nu(xy) \, xy|$ không vượt quá một tích của hai hàm có dạng $C' x^{2\nu + 1} (1 + x)^{L+2} e^{-x^2/2}$, một hàm theo $x$ và một hàm theo $y$. Hai hàm này khả tích vì $2\nu + 1 > -1$.

Với $u = x^2$, tích vô hướng của $\phi_n$ và $\psi_m$ là $\frac12 \int_0^\infty L_n^{(\nu)}(u) \, u^m \, u^\nu e^{-u} \, du$. Tích này bằng 0 với $m < n$ theo @def:opol-classical. Vậy $\phi_n$ trực giao với $V_{n-1}$, và các $\phi_n$ đôi một trực giao. Đặt $h = \mathcal{H}_\nu \phi_n - (-1)^n \phi_n$, hàm này thuộc $V_{n-1}$. Với $g \in V_{n-1}$ thực ta cũng có $\mathcal{H}_\nu g \in V_{n-1}$, nên
$$ \langle h, g \rangle = \langle \phi_n, \mathcal{H}_\nu g \rangle - (-1)^n \langle \phi_n, g \rangle = 0 . $$
Với $g = h$ ta được $h = 0$.

*Bước 3.* Cho $f \in L^2((0, \infty), x \, dx)$ trực giao với mọi $\phi_n$, và do đó với mọi $\psi_m$. Đặt $F(u) = f(\sqrt u) \, u^{-\nu/2} e^{u/2}$ và $w(u) = u^\nu e^{-u}$ với $u > 0$, và $w = 0$ trên $(-\infty, 0]$. Khi đó $\int |F|^2 w \, du = 2 \int_0^\infty |f(x)|^2 x \, dx < \infty$, và $\int F(u) \, u^m \, w(u) \, du = 2 \int_0^\infty f(x) \, \psi_m(x) \, x \, dx = 0$ với mọi $m \ge 0$. Theo @thm:opol-complete, các đa thức trù mật trong $L^2(w \, du)$, nên $F = 0$ và $f = 0$ hầu khắp nơi. Do đó các hàm $e_n = \phi_n / \lVert \phi_n \rVert$ lập thành một cơ sở trực chuẩn. Ta định nghĩa $U f = \sum_n (-1)^n \langle e_n, f \rangle \, e_n$. Theo đẳng thức Parseval (@thm:hilb-parseval), $U$ là unita, và $U^2$ là toán tử đồng nhất.

*Bước 4.* Cho $f$ liên tục có giá trong $[\alpha, \beta] \subset (0, \infty)$. Theo @eq:melh-bessel-bound, $|\mathcal{H}_\nu f(y)| \le C y^\nu (1 + y^2)$. Đặt $h = \mathcal{H}_\nu f - U f$. Theo @eq:melh-hankel-symmetric và bước 2, với mọi $n$
$$ \int_0^\infty \mathcal{H}_\nu f \; \phi_n \, y \, dy = \int_0^\infty f \; \mathcal{H}_\nu \phi_n \, x \, dx = (-1)^n \int_0^\infty f \, \phi_n \, x \, dx = \int_0^\infty U f \; \phi_n \, y \, dy . $$
Vậy $\int_0^\infty h(y) \, \psi_m(y) \, y \, dy = 0$ với mọi $m$. Ta chưa biết $h$ có thuộc $L^2(y \, dy)$ hay không. Nhưng $h(y) e^{-y^2/4}$ thì thuộc không gian này, vì $U f$ thuộc không gian này và $y^{2\nu + 1} (1 + y^2)^2 e^{-y^2/2}$ khả tích. Đặt $H(u) = h(\sqrt u) \, u^{-\nu/2}$ và $w_1(u) = u^\nu e^{-u/2}$. Khi đó
$$ \int_0^\infty |H|^2 \, w_1 \, du = 2 \int_0^\infty |h(y)|^2 e^{-y^2/2} \, y \, dy < \infty , \qquad \int_0^\infty H(u) \, u^m \, w_1(u) \, du = 2 \int_0^\infty h \, \psi_m \, y \, dy = 0 . $$
Lại theo @thm:opol-complete, $H = 0$ hầu khắp nơi. Vậy $\mathcal{H}_\nu f = U f$ hầu khắp nơi.

*Kết thúc.* Như vậy phần 1 được chứng minh. Các hàm liên tục có giá compact trong $(0, \infty)$ trù mật trong $L^2((0, \infty), x \, dx)$. Đối với $\sqrt x \, f(x)$ và độ đo $dx$, đây là @thm:lsp-dense cùng với một phép cắt ở gần 0. Vậy $U$ là mở rộng bị chặn duy nhất, và phần 2 được chứng minh.

Đối với phần 3, trước hết cho $f$ có giá trong $[\frac1N, N]$. Có các hàm liên tục $f_j$ có giá trong $[\frac{1}{2N}, 2N]$ với $f_j \to f$ trong $L^2(x \, dx)$. Với $y$ cố định, hàm $J_\nu(xy)$ bị chặn trên $[\frac{1}{2N}, 2N]$. Vậy theo bất đẳng thức Cauchy-Schwarz, các tích phân của $f_j(x) J_\nu(xy) x$ tiến tới tích phân ứng với $f$. Các tích phân ấy cũng tiến tới $U f$ trong $L^2$, nên tích phân ứng với $f$ bằng $U f(y)$ với hầu hết mọi $y$. Với $f$ tổng quát, các hàm $f \cdot 1_{[1/N, N]}$ tiến tới $f$ trong $L^2(x \, dx)$, và $U$ liên tục. Nếu tích phân ứng với $f$ hội tụ tuyệt đối tại $y$, thì tích phân ấy là giới hạn của các tích phân trên $[\frac1N, N]$. Một dãy hội tụ trong $L^2$ có một dãy con hội tụ hầu khắp nơi đến cùng một hàm. Vậy hai giới hạn trùng nhau.
:::

@fig:melh-eigen cho thấy các hàm riêng đầu tiên với $\nu = 0$. Bình phương của các chuẩn là $\int_0^\infty \phi_n(x)^2 \, x \, dx = \frac{\Gamma(n + \nu + 1)}{2 \, n!}$, theo @prop:opol-norms.

::: figure fig:melh-eigen {fig=n23-melh-eigen width=0.85}
Các hàm riêng $\phi_n(x) = e^{-x^2/2} L_n(x^2)$ của $\mathcal{H}_0$ với $n = 0, 1, 2, 3$ và $0 \le x \le 5$. Tất cả đều có giá trị 1 tại 0, và $\phi_n$ có $n$ không điểm. Phép biến đổi giữ nguyên $\phi_0$ và $\phi_2$ (nét liền), và đổi dấu $\phi_1$ và $\phi_3$ (nét đứt).
:::

::: example ex:melh-indicator (Biến đổi của một đĩa)
Cho $\nu = 0$, và cho $f = 1$ trên $(0, 1]$ và $f = 0$ trên $(1, \infty)$. Tích phân hội tụ tuyệt đối, và $(x J_1(x))' = x J_0(x)$ theo @eq:frob-bessel-derivative. Vậy
$$ \mathcal{H}_0 f(y) = \int_0^1 J_0(xy) \, x \, dx = \frac{1}{y^2} \int_0^y v \, J_0(v) \, dv = \frac{J_1(y)}{y} . $$ {#eq:melh-indicator}
Từ @eq:melh-hankel-plancherel ta được $\int_0^\infty \frac{J_1(y)^2}{y} \, dy = \int_0^1 x \, dx = \frac12$, như trong @exr:bsfn-ball. Hàm $\frac{J_1(y)}{y}$ giảm như $y^{-3/2}$, nên tích phân Hankel của chính hàm này không hội tụ tuyệt đối. Tuy vậy $\mathcal{H}_0 \big( \frac{J_1(y)}{y} \big) = f$ trong $L^2$. Một hàm có bước nhảy thì có biến đổi giảm chậm, cũng như đối với biến đổi Fourier.
:::

## Các hàm xuyên tâm

::: corollary cor:melh-radial (Biến đổi Fourier của một hàm xuyên tâm trong $L^2$) {lean="none: Mathlib không có biến đổi Hankel"}
Cho $d \ge 2$ và $\nu = \frac d2 - 1$. Cho $f \in L^2(\mathbb{R}^d)$ có dạng $f(x) = F(|x|)$ với một hàm Borel $F$, và đặt $f_0(r) = r^\nu F(r)$. Khi đó $f_0 \in L^2((0, \infty), r \, dr)$, và với hầu hết mọi $\xi \in \mathbb{R}^d$
$$ \hat f(\xi) = 2\pi \, |\xi|^{-\nu} \, (\mathcal{H}_\nu f_0)(2\pi |\xi|) . $$ {#eq:melh-radial}
Nếu $f$ cũng thuộc $L^1(\mathbb{R}^d)$ thì tích phân cho $\mathcal{H}_\nu f_0(y)$ hội tụ tuyệt đối với mỗi $y > 0$.
:::

::: proof
Gọi $\omega_{d-1}$ là diện tích của mặt cầu đơn vị. Trong tọa độ cực, $\int |f|^2 \, dx = \omega_{d-1} \int_0^\infty |F(r)|^2 r^{d-1} \, dr = \omega_{d-1} \int_0^\infty |f_0(r)|^2 \, r \, dr$, vì $r^{d-1} = r^{2\nu} \cdot r$.

Trước hết cho $f \in L^1 \cap L^2$. Khi đó @eq:bsfn-radial-fourier đúng với $\xi \ne 0$, với một tích phân hội tụ tuyệt đối. Do $r^{d/2} F(r) = f_0(r) \, r$ và $1 - \frac d2 = -\nu$, vế phải của công thức ấy là $2\pi |\xi|^{-\nu} \int_0^\infty f_0(r) \, J_\nu(2\pi|\xi| r) \, r \, dr$. Theo phần 3 của @thm:melh-hankel-plancherel, đây là vế phải của @eq:melh-radial với hầu hết mọi $\xi$.

Với $f$ tổng quát, đặt $f_N(x) = f(x)$ với $|x| \le N$, còn với $|x| > N$ thì $f_N$ bằng 0. Hàm này thuộc $L^1 \cap L^2$, và $f_N \to f$ trong $L^2$. Vậy $\hat f_N \to \hat f$ trong $L^2(\mathbb{R}^d)$ theo @thm:plch-plancherel. Các vế phải cũng hội tụ: theo tọa độ cực và @eq:melh-hankel-plancherel, ánh xạ $f_0 \mapsto 2\pi |\xi|^{-\nu} (\mathcal{H}_\nu f_0)(2\pi|\xi|)$ là $\sqrt{\omega_{d-1}}$ nhân với một phép đẳng cự từ $L^2((0, \infty), r \, dr)$ vào $L^2(\mathbb{R}^d)$. Do đó các giới hạn trùng nhau hầu khắp nơi.
:::

Vậy đối với các hàm xuyên tâm, phép nghịch đảo của biến đổi Fourier là phát biểu $\mathcal{H}_\nu^2 = 1$. Các thừa số $2\pi$ thuộc về cách chuẩn hóa $e^{-2\pi i x \cdot \xi}$, còn bản thân $\mathcal{H}_\nu$ không có thừa số nào.

::: check chk:melh-hankel
1. Với $\nu = \frac12$ và $\nu = -\frac12$, viết $\mathcal{H}_\nu$ thành một tích phân với sin hoặc côsin. Dùng $J_{1/2}(x) = \sqrt{\frac{2}{\pi x}} \sin x$ và $J_{-1/2}(x) = \sqrt{\frac{2}{\pi x}} \cos x$.
2. Đặt $f_a(x) = f(ax)$ với $a > 0$. Biểu diễn $\mathcal{H}_\nu f_a$ qua $\mathcal{H}_\nu f$.
3. Biến đổi $\mathcal{H}_0$ của $e^{-x^2/2} (1 - x^2)$ là gì?
:::
