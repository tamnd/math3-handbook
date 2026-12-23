---
title: "Các ví dụ"
source: content/N12-spectral-theory/04-unbounded-spectral-theorem/06-spub-examples.md
source_hash: "df11adcf"
translator: agent
reviewed_by: ""
---

## Toán tử Laplace trên toàn không gian

::: proposition prop:spub-laplacian (Toán tử Laplace)
Cho $A = -\Delta$ trên $H^2(\mathbb{R}^n)$. Với mọi hàm Borel $f$ trên $[0, \infty)$,
$$ E_A(\Omega) = \mathcal{F}^{-1} M_{\chi_\Omega(4\pi^2 |\xi|^2)} \mathcal{F} , \qquad f(A) = \mathcal{F}^{-1} M_{f(4\pi^2 |\xi|^2)} \mathcal{F} , $$ {#eq:spub-laplacian-calculus}
độ đo phổ của $u$ là $\mu_u(\Omega) = \int_{\{ 4\pi^2 |\xi|^2 \in \Omega \}} |\hat u(\xi)|^2 \, d\xi$, và phổ $[0, \infty)$ là liên tục tuyệt đối thuần túy: $\mathcal{H}_{ac} = L^2(\mathbb{R}^n)$.
:::

::: proof
Theo phép chứng minh của @prop:sadj-laplacian, $A = \mathcal{F}^{-1} M_g \mathcal{F}$ với $g(\xi) = 4\pi^2 |\xi|^2$, và @eq:spub-laplacian-calculus suy ra từ @ex:spub-multiplication-pvm và @eq:spub-unitary-invariance. Công thức cho $\mu_u$ là định lý Plancherel. Cho $N \subseteq [0, \infty)$ là một tập có độ đo Lebesgue không. Trong tọa độ cực (@thm:cvar-polar), độ đo của $\{ \xi : 4\pi^2 |\xi|^2 \in N \}$ là một hằng số nhân với $\int_0^\infty \chi_N(4\pi^2 r^2) r^{n-1} \, dr$, và phép đổi biến $s = 4\pi^2 r^2$, một song ánh trơn của $(0, \infty)$, biến nó thành một tích phân trên tập có độ đo không $N$. Vậy $E_A(N) = 0$, và mọi $\mu_u$ liên tục tuyệt đối.
:::

Với $f(\lambda) = e^{-t\lambda}$, $e^{-it\lambda}$ và $(\lambda + 1)^{-1}$, @eq:spub-laplacian-calculus cho nửa nhóm nhiệt $e^{t\Delta}$ của @thm:fpde-heat, nhóm Schrödinger $e^{it\Delta}$ của @thm:fpde-schrodinger và giải thức $(1 - \Delta)^{-1}$, với các nhân tử $e^{-4\pi^2 t |\xi|^2}$, $e^{-4\pi^2 i t |\xi|^2}$ và $(1 + 4\pi^2 |\xi|^2)^{-1}$.

::: example ex:spub-gaussian (Độ đo phổ của một hàm Gauss)
Cho $n = 1$ và $u(x) = e^{-\pi x^2}$, nên $\hat u(\xi) = e^{-\pi \xi^2}$ theo @thm:ftr-gaussian. Với $0 \le a < b$, tập $\{ \xi : a < 4\pi^2 \xi^2 < b \}$ gồm hai khoảng đối xứng qua $0$, và phép đổi biến $\lambda = 4\pi^2 \xi^2$, $d\xi = d\lambda / (4\pi \sqrt \lambda)$ trên $\xi > 0$ cho
$$ \mu_u((a, b)) = 2 \int_{\sqrt a / 2\pi}^{\sqrt b / 2\pi} e^{-2\pi \xi^2} \, d\xi = \int_a^b \frac{e^{-\lambda / 2\pi}}{2\pi \sqrt \lambda} \, d\lambda . $$ {#eq:spub-gaussian-density}
Vậy $\mu_u$ có mật độ $e^{-\lambda/2\pi} / (2\pi \sqrt\lambda)$ trên $(0, \infty)$ (@fig:spub-gaussian). Với $\lambda = 2\pi s$, khối lượng toàn phần của nó là $(2\pi)^{-1/2} \int_0^\infty s^{-1/2} e^{-s} \, ds = (2\pi)^{-1/2} \sqrt\pi = 1/\sqrt 2$, và đó là $\lVert u \rVert^2 = \int e^{-2\pi x^2} \, dx$. Các mômen của nó là $\int \lambda^k \, d\mu_u = (2\pi)^{k - 1/2} \, \Gamma(k + \frac12)$, tất cả đều hữu hạn, nên $u \in D(A^k)$ với mọi $k$. Mật độ tiến ra vô cùng tại $0$ như $\lambda^{-1/2}$: trong một chiều, các năng lượng thấp mang nhiều trọng lượng.
:::

::: figure fig:spub-gaussian {fig=n12-spub-gaussian width=0.95}
Độ đo phổ của $u = e^{-\pi x^2}$ đối với $-\frac{d^2}{dx^2}$. (a) Mật độ $e^{-\lambda/2\pi}/(2\pi\sqrt\lambda)$, và một biểu đồ tần suất của cùng độ đo đó, tính từ phép biến đổi Fourier rời rạc của $u$ trên $[-20, 20)$ với $512$ điểm. (b) Hàm phân phối $\mu_u([0, \lambda])$, tăng lên tới $1/\sqrt 2$.
:::

## Nửa đường thẳng

Trên $L^2(0, \infty)$ toán tử $-\frac{d^2}{dx^2}$ cần một điều kiện biên tại $0$. Mở rộng lẻ $(J u)(x) = 2^{-1/2} \operatorname{sgn}(x) \, u(|x|)$ là một ánh xạ unita từ $L^2(0, \infty)$ lên các hàm lẻ trong $L^2(\mathbb{R})$. Nhân tử $4\pi^2 \xi^2$ là chẵn, nên $-\frac{d^2}{dx^2}$ trên $H^2(\mathbb{R})$ đưa các hàm lẻ vào các hàm lẻ, và phần của nó trong các hàm lẻ là tự liên hợp. Cho $A_D^{+} = J^{-1} (-\frac{d^2}{dx^2}) J$ trên $D(A_D^{+}) = J^{-1} (H^2(\mathbb{R}) \cap \{ \text{lẻ} \})$, tức là toán tử $-u''$ với điều kiện Dirichlet $u(0) = 0$, vì một hàm lẻ trong $H^2(\mathbb{R})$ liên tục và triệt tiêu tại $0$. Với $v = J u$ lẻ, $\hat v(\xi) = -2^{1/2} i \int_0^\infty u(x) \sin(2\pi x \xi) \, dx$, nên với $k = 2\pi \xi$ phép biến đổi là phép biến đổi sin
$$ (S u)(k) = \sqrt{\frac{2}{\pi}} \int_0^\infty u(x) \sin(k x) \, dx , \qquad k > 0 . $$ {#eq:spub-sine-transform}
Định lý Plancherel cho $v$ làm cho $S$ unita trên $L^2(0, \infty)$, và @eq:spub-unitary-invariance cho $A_D^{+} = S^{-1} M_{k^2} S$ và $f(A_D^{+}) = S^{-1} M_{f(k^2)} S$. Vậy $\sigma(A_D^{+}) = [0, \infty)$ là liên tục tuyệt đối thuần túy, và các hàm $\sin(k x)$ đóng vai trò của các hàm riêng (@fig:spub-halfline): chúng giải $-u'' = k^2 u$ với $u(0) = 0$ nhưng không nằm trong $L^2(0, \infty)$.

::: figure fig:spub-halfline {fig=n12-spub-halfline width=0.95}
Nửa đường thẳng với điều kiện Dirichlet. (a) Các hàm $\sin(kx)$ với $k = \frac12, 1, 2$: mỗi hàm triệt tiêu tại $0$ và giải $-u'' = k^2 u$, nhưng không hàm nào bình phương khả tích. (b) $u(x) = x e^{-x^2/2}$ và phép biến đổi sin của nó $(S u)(k) = k e^{-k^2/2}$, cùng một hàm.
:::

Mọi $u \in L^2(0, \infty)$ là một chồng chất của các hàm này, $u(x) = \sqrt{2/\pi} \int_0^\infty (S u)(k) \sin(k x) \, dk$, và $e^{-tA_D^{+}} u$ là cùng chồng chất đó với các thừa số $e^{-t k^2}$. Chẳng hạn $S u = u$ với $u(x) = x e^{-x^2/2}$: lấy đạo hàm $\int_0^\infty e^{-x^2/2} \cos(k x) \, dx = \sqrt{\pi/2} \, e^{-k^2/2}$ theo $k$. Điều kiện Neumann $u'(0) = 0$ đến từ các hàm chẵn và phép biến đổi cosin (@exr:spub-neumann).

## Dao động tử

::: proposition prop:spub-oscillator (Dao động tử)
Cho $H = -\frac{d^2}{dx^2} + 4\pi^2 x^2$ trên $\mathcal{S}(\mathbb{R})$, và cho $e_n$ là các hàm Hermite chuẩn hóa của @thm:plch-hermite-basis. Khi đó $H$ tự liên hợp cốt yếu, và bao đóng $\bar H$ của nó có các vectơ riêng $e_n$ với các trị riêng $\lambda_n = 2\pi(2n + 1)$. Phổ $\sigma(\bar H) = \{ 2\pi(2n + 1) : n \ge 0 \}$ của nó là điểm thuần túy, và $f(\bar H) u = \sum_{n \ge 0} f(\lambda_n) \langle e_n, u \rangle e_n$ trên $D(f(\bar H)) = \{ u : \sum |f(\lambda_n)|^2 |\langle e_n, u \rangle|^2 < \infty \}$.
:::

::: proof
$H$ đối xứng trên $\mathcal{S}(\mathbb{R})$, nhờ hai lần tích phân từng phần, và $H e_n = \lambda_n e_n$ theo @prop:uncp-oscillator. Cho $U u = (\langle e_n, u \rangle)_{n \ge 0}$, một ánh xạ unita từ $L^2(\mathbb{R})$ lên $\ell^2$ theo @thm:plch-hermite-basis, và cho $T = U^{-1} M U$, với $M$ là phép nhân với $\lambda_n$ trên miền xác định cực đại của nó trong $\ell^2$. $T$ tự liên hợp. Với $u \in \mathcal{S}(\mathbb{R})$, $\langle e_n, H u \rangle = \langle H e_n, u \rangle = \lambda_n \langle e_n, u \rangle$, nên $U u \in D(M)$ và $U H u = M U u$. Do đó $\bar H \subset T$. Đảo lại, cho $u \in D(T)$ và $u_N = \sum_{n < N} \langle e_n, u \rangle e_n \in \mathcal{S}(\mathbb{R})$. Khi đó $u_N \to u$ và $H u_N = \sum_{n < N} \lambda_n \langle e_n, u \rangle e_n \to T u$, nên $u \in D(\bar H)$ và $\bar H u = T u$. Vậy $\bar H = T$ tự liên hợp. Theo @ex:spub-diagonal và @eq:spub-unitary-invariance, $E_{\bar H}(\Omega) u = \sum_{\lambda_n \in \Omega} \langle e_n, u \rangle e_n$, và điều này cho công thức của $f(\bar H)$. Giá của độ đo này là tập đóng $\{ \lambda_n \}$, và theo @prop:spub-spectrum-support mỗi $\lambda_n$ là một trị riêng.
:::

Độ đo phổ của $u$ là $\sum_n |\langle e_n, u \rangle|^2 \delta_{\lambda_n}$. Với hàm Gauss $u = e^{-\pi x^2} = 2^{-1/4} e_0$, nó là một nguyên tử duy nhất $2^{-1/2} \delta_{2\pi}$, còn đối với $-\frac{d^2}{dx^2}$ cùng hàm $u$ đó có độ đo trải rộng của @eq:spub-gaussian-density. @fig:spub-oscillator cho thấy các mức. Toán tử $-\frac{d^2}{dx^2} + x^2$ của @ex:sadj-oscillator là $(2\pi)^{-1}$ lần $\bar H$ sau phép đổi tỉ lệ $x \mapsto x / \sqrt{2\pi}$, với các trị riêng $2n + 1$.

::: figure fig:spub-oscillator {fig=n12-spub-oscillator width=0.8}
Dao động tử $-\frac{d^2}{dx^2} + 4\pi^2 x^2$. Thế năng $4\pi^2 x^2$, các mức $2\pi(2n + 1)$ với $n = 0, \dots, 4$, và trên mỗi mức là hàm Hermite $e_n$, với biên độ được phóng to bốn lần. Các mức cách đều nhau, mỗi khoảng cách là $4\pi$.
:::

::: check chk:spub-examples
1. Viết $e^{-tA_D^{+}}$ của toán tử Dirichlet trên nửa đường thẳng dưới dạng một toán tử tích phân, dùng $\sin a \sin b = \frac12 (\cos(a - b) - \cos(a + b))$ và $\int_0^\infty e^{-tk^2} \cos(k y) \, dk = \frac12 \sqrt{\pi / t} \, e^{-y^2/4t}$.
2. Tìm $e^{-t \bar H} u$ và $\lVert e^{-t \bar H} \rVert$ cho dao động tử, và giới hạn của $e^{2\pi t} e^{-t \bar H} u$ khi $t \to \infty$.
:::
