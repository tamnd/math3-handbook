---
title: "Lời giải"
source: content/N12-spectral-theory/04-unbounded-spectral-theorem/solutions.md
source_hash: "bdbc22e9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spub-opening
1. $\lVert A u_a \rVert^2 = \int 16\pi^4 \xi^4 a^{-2} e^{-2\pi \xi^2/a^2} \, d\xi$ và $\lVert u_a \rVert^2 = \int a^{-2} e^{-2\pi \xi^2/a^2} \, d\xi$. Tỉ số là $16\pi^4$ nhân với mômen bậc bốn của một luật chuẩn có trung bình $0$ và phương sai $\sigma^2 = a^2/4\pi$, tức là $3\sigma^4 = 3a^4/16\pi^2$. Vậy tỉ số là $3\pi^2 a^4$, và nó không bị chặn theo $a$.
2. Ảnh gồm các $u \in L^2(\mathbb{R})$ với $\hat u = 0$ hầu khắp nơi bên ngoài $\{ 4\pi^2 \xi^2 \le 4\pi^2 \} = [-1, 1]$. Biến đổi $e^{-\pi \xi^2}$ của $e^{-\pi x^2}$ dương bên ngoài $[-1, 1]$, nên $e^{-\pi x^2}$ không nằm trong ảnh.
:::

::: answer chk:spub-integrals
1. Ở đây $\mu_x = \sum_n |x_n|^2 \delta_n$, nên $D_f = \{ x : \sum_n n^4 |x_n|^2 < \infty \}$ và $I(f) x = \sum_n n^2 x_n \delta_n$.
2. Nếu $|f| \le M$, thì $\int |f|^2 \, d\mu_x \le M^2 \lVert x \rVert^2$, nên $D_f = \mathcal{H}$. Với $n \ge M$, $f_n = f$, nên $I(f) = I(f_n)$ là tích phân bị chặn của @prop:spbd-pvm-integral.
:::

::: answer chk:spub-theorem
1. $\varphi(\sqrt 3) = (\sqrt 3 - i)^2 / 4 = (1 - \sqrt 3 i)/2 = e^{-i\pi/3}$. Với $w = e^{i\theta}$, $\frac{1 + w}{1 - w} = \frac{e^{-i\theta/2} + e^{i\theta/2}}{e^{-i\theta/2} - e^{i\theta/2}} = \frac{2 \cos(\theta/2)}{-2i \sin(\theta/2)}$, nên $\psi(e^{i\theta}) = -\cot(\theta/2)$, là một số thực.
2. $A$ bị chặn với $\sigma(A) = \{ -1, 1 \}$, và $\varphi(1) = (1 - i)/(1 + i) = -i$, $\varphi(-1) = i$. Vậy $F(\{ -i \})$ là phép chiếu $\frac12 (I + A)$ lên $\ker(A - 1)$, $F(\{ i \}) = \frac12 (I - A)$, và $E(\{ 1 \}) = \frac12 (I + A)$, $E(\{ -1 \}) = \frac12 (I - A)$.
:::

::: answer chk:spub-multiplication
1. Theo @ex:spub-multiplication-pvm và @eq:spub-unitary-invariance, $E_P(\Omega)$ là nhân tử $\chi_\Omega(2\pi\xi)$, nên $E_P([0, 2\pi])$ là nhân tử $\chi_{[0, 1]}(\xi)$. Toán tử $e^{isP}$ là nhân tử $e^{2\pi i s \xi}$, và vì biến đổi của $u(\cdot + s)$ là $e^{2\pi i s \xi} \hat u(\xi)$, $(e^{isP} u)(x) = u(x + s)$.
2. Giá của $E$ là $\{ 0 \}$, nên $\mu_x$ tập trung trên $\{ 0 \}$ với mọi $x$. Khi đó $\int \lambda^2 \, d\mu_x = 0$, nên $D(A) = \mathcal{H}$ và $A x = 0$.
:::

::: answer chk:spub-commuting
1. Theo @lem:spub-image, $f(A) = \int t \, d(f_* E_A)(t)$, nên theo tính duy nhất trong @thm:spub-spectral các phép chiếu của $f(A)$ là $E_A(f^{-1}(\Omega))$. Chúng giao hoán với mọi $E_A(\Omega')$, vì $E_A(\Omega_1) E_A(\Omega_2) = E_A(\Omega_1 \cap \Omega_2)$.
2. $e^{isA} = \int e^{is\lambda} \, dE_A$ là một giới hạn theo chuẩn của các tổ hợp của các phép chiếu $E_A(\Omega)$, vì $e^{is\lambda}$ là một giới hạn đều của các hàm đơn giản, và điều tương tự đúng với $e^{itB}$. Các phép chiếu giao hoán với nhau, nên các giới hạn giao hoán.
:::

::: answer chk:spub-examples
1. Với $u \in L^1 \cap L^2(0, \infty)$, định lý Fubini cho $e^{-tA_D^{+}} u(x) = \int_0^\infty p_t(x, y) u(y) \, dy$ với
$$ p_t(x, y) = \frac2\pi \int_0^\infty e^{-tk^2} \sin kx \sin ky \, dk = \frac{1}{\sqrt{4\pi t}} \Big( e^{-(x - y)^2/4t} - e^{-(x + y)^2/4t} \Big) , $$
và công thức mở rộng cho toàn bộ $L^2(0, \infty)$ theo tính liên tục. Đó là nhân của đường thẳng trừ đi ảnh gương của nó, phương pháp ảnh.
2. $e^{-t\bar H} u = \sum_n e^{-2\pi(2n + 1)t} \langle e_n, u \rangle e_n$, với chuẩn $e^{-2\pi t}$, đạt được tại $u = e_0$. Khi đó $e^{2\pi t} e^{-t\bar H} u = \langle e_0, u \rangle e_0 + \sum_{n \ge 1} e^{-4\pi n t} \langle e_n, u \rangle e_n$, và nó dần tới $\langle e_0, u \rangle e_0$ theo chuẩn.
:::

::: answer chk:spub-compact-resolvent
1. Nếu $A$ bị chặn và $R(z)$ compact, thì $I = (z - A) R(z)$ compact. Trong một không gian vô hạn chiều, ánh xạ đồng nhất không compact, vì một dãy trực chuẩn không có dãy con hội tụ.
2. Với $e_k = e^{2\pi i k x}$, $e^{t\Delta_{\mathrm{per}}} u = \sum_{k \in \mathbb{Z}} e^{-4\pi^2 k^2 t} \langle e_k, u \rangle e_k$. Khi $t \to \infty$ nó dần theo chuẩn tới $\langle e_0, u \rangle e_0$, hàm hằng $\int_0^1 u$.
:::

::: answer chk:spub-computing
1. $u_j = \frac12 (e^{2\pi i \cdot 3 x_j/L} + e^{-2\pi i \cdot 3 x_j/L})$ có biến đổi nằm tại $k = 3$ và $k = N - 3$, đại diện cho các tần số $\pm 3/L$ vì $3 < \frac N2$. Thuật toán trả về $e^{-36\pi^2 t/L^2} \cos(6\pi x_j/L)$, chính xác nếu bỏ qua sai số làm tròn.
2. Trên lưới, $e^{2\pi i j k/N}$ và $e^{2\pi i j (k - N)/N}$ trùng nhau, nên chỉ số $k \ge \frac N2$ là tần số $(k - N)/L$, tần số gần $0$ nhất. Với $u_j = \cos(2\pi x_j/L)$, biến đổi nằm tại $k = 1$ và $k = N - 1$. Nếu dùng $k/L$ với mọi $k$, chỉ số $N - 1$ nhận $f(4\pi^2 (N-1)^2/L^2)$, với toán tử nhiệt thực tế là $0$, và kết quả vào khoảng $\frac12 e^{-4\pi^2 t/L^2} e^{2\pi i x_j/L}$: một hàm phức, và chỉ có một nửa phần thực đúng.
:::

::: solution exr:spub-abs-momentum-domain
Theo @eq:spub-unitary-invariance và @ex:spub-multiplication-pvm, $|P| = \mathcal{F}^{-1} M_{2\pi|\xi|} \mathcal{F}$ trên $\{ u : \int |2\pi\xi|^2 |\hat u|^2 < \infty \} = D(P) = H^1(\mathbb{R})$, và $\lVert |P| u \rVert^2 = \int 4\pi^2 \xi^2 |\hat u|^2 = \lVert P u \rVert^2$. Khi đó $|P|^2$ và $P^2$ đều là nhân tử $4\pi^2 \xi^2$ trên $H^2(\mathbb{R})$, tức là $-\frac{d^2}{dx^2}$ theo @prop:spub-laplacian. Nếu $\hat u$ triệt tiêu trên $(0, \infty)$ và $u \ne 0$, thì $|P| u = -P u \ne P u$.

$|P|$ không địa phương. Cho $u \ne 0$ trơn với giá trong $(0, 1)$, và giả sử $|P| u = 0$ bên ngoài $[0, 1]$. Khi đó $u$ và $|P| u$ có giá compact, nên $\hat u$ và $g = 2\pi|\xi| \hat u$ mở rộng thành các hàm nguyên. Trên $(0, \infty)$, $g = 2\pi \xi \hat u$, và hai hàm nguyên trùng nhau trên một nửa đường thẳng thì trùng nhau ở mọi nơi, nên $g(\xi) = 2\pi \xi \hat u(\xi)$ với mọi $\xi$. Tương tự, $g(\xi) = -2\pi \xi \hat u(\xi)$ với mọi $\xi$. Vậy $\xi \hat u = 0$, $\hat u = 0$ và $u = 0$, mâu thuẫn. Thật ra $|P| u = \mathcal{H}(u')$ với phép biến đổi Hilbert $\mathcal{H}$, và với $x \notin [0, 1]$, tích phân từng phần cho $|P| u(x) = -\frac1\pi \int u(y) (x - y)^{-2} \, dy$, và giá trị này âm khi $u \ge 0$.
:::

::: solution exr:spub-zero-projection
Theo @prop:spub-laplacian, $f(-\Delta) = \mathcal{F}^{-1} M_{\chi_{\{0\}}(4\pi^2|\xi|^2)} \mathcal{F}$, và $\chi_{\{0\}}(4\pi^2|\xi|^2)$ là hàm chỉ thị của $\{ \xi = 0 \}$, một tập có độ đo không, nên $f(-\Delta) = 0$. Với $-\Delta_{\mathrm{per}}$, theo @thm:spub-compact-resolvent, $f(-\Delta_{\mathrm{per}}) u = \sum_k \chi_{\{0\}}(4\pi^2 k^2) \langle e_k, u \rangle e_k = \langle e_0, u \rangle e_0 = \int_0^1 u$. Theo phần 2 của @prop:spub-spectrum-support, $f(A) = E(\{0\})$ là phép chiếu lên $\ker A$. Hạt nhân của $-\Delta$ là $\{0\}$, vì $-\Delta$ không có trị riêng, còn hạt nhân của $\Delta_{\mathrm{per}}$ là các hằng số.
:::

::: solution exr:spub-hermite-measure
Theo phần 2 của @prop:spub-spectrum-support, $E(\{\lambda_n\}) e_n = e_n$, nên $\mu_{e_n} = \delta_{\lambda_n}$ với $\lambda_n = 2\pi(2n + 1)$. Với $u = e_0 + 2 e_1$, $\mu_u = \delta_{2\pi} + 4 \delta_{6\pi}$. Vậy $\lVert e^{-t\bar H} u \rVert^2 = \int e^{-2t\lambda} \, d\mu_u = e^{-4\pi t} + 4 e^{-12\pi t}$ và $\langle u, \bar H u \rangle = 2\pi + 24\pi = 26\pi$. Theo @lem:spub-image, độ đo của $e_n$ đối với $\bar H^2 - 1$ là ảnh của $\delta_{\lambda_n}$ qua $\lambda \mapsto \lambda^2 - 1$, tức là nguyên tử $\delta_{4\pi^2 (2n + 1)^2 - 1}$.
:::

::: solution exr:spub-resolvent
Cho $g(\lambda) = (\lambda - z)^{-1}$ trên $\sigma(A)$ và $g = 0$ ở các chỗ khác. Phần bù của $\sigma(A)$ có $E$ bằng $0$ theo @prop:spub-spectrum-support, và $|g| \le d^{-1}$ với $d = \operatorname{dist}(z, \sigma(A)) > 0$, nên $I(g)$ bị chặn. Theo phần 3 của @prop:spub-integral, $(A - z) I(g) = I((\lambda - z) g) = I$ và $I(g) (A - z) \subset I$, nên $I(g) = (A - z)^{-1}$, và $\lVert (A - z)^{-1} \rVert \le d^{-1}$. Vì $\sigma(A)$ đóng, có một $\lambda_0 \in \sigma(A)$ với $|\lambda_0 - z| = d$. Với $\varepsilon > 0$, một vectơ đơn vị $x$ trong ảnh của $E((\lambda_0 - \varepsilon, \lambda_0 + \varepsilon))$, vốn khác $0$, có $\lVert I(g) x \rVert^2 = \int |g|^2 \, d\mu_x \ge (d + \varepsilon)^{-2}$. Vậy chuẩn là $d^{-1}$. Với $z$ không thực, $d \ge |\operatorname{Im} z|$, vì $\sigma(A) \subset \mathbb{R}$.
:::

::: solution exr:spub-integral-rules
Với $x \in D_g$ và $\Omega$ Borel, phần 3 của @prop:spub-integral với hàm bị chặn $\chi_\Omega$ cho $E(\Omega) I(g) x = I(\chi_\Omega g) x$, nên $\mu_{I(g) x}(\Omega) = \lVert I(\chi_\Omega g) x \rVert^2 = \int_\Omega |g|^2 \, d\mu_x$ theo @eq:spub-unbounded-norm. Do đó $I(g) x \in D_f$ đúng khi $\int |f g|^2 \, d\mu_x < \infty$, và $D(I(f) I(g)) = D_g \cap D_{fg}$. Với $x$ như vậy, $I(f_n) I(g) x = I(f_n g) x$ theo phần 3, vì $f_n$ bị chặn, và $I(f_n g) x \to I(f g) x$ theo định lý hội tụ bị trội như trong phép chứng minh phần 3. Vậy $I(f) I(g) \subset I(f g)$.

Với tổng, cho $x \in D_f \cap D_g$ và $\Omega_n = \{ |f| \le n, |g| \le n \}$. Khi đó $I(f \chi_{\Omega_n}) x + I(g \chi_{\Omega_n}) x = I((f + g) \chi_{\Omega_n}) x$, và ba số hạng hội tụ tới $I(f) x$, $I(g) x$ và $I(f + g) x$ theo định lý hội tụ bị trội, vì $|f + g|^2 \le 2|f|^2 + 2|g|^2$ đặt $x$ vào $D_{f + g}$. Với tích trong, $\langle y, I(f_n) x \rangle = \int f_n \, d\mu_{y, x}$ theo @prop:spbd-pvm-integral. Biến phân toàn phần của $\mu_{y, x}$ thỏa $|\mu_{y, x}|(\Omega) \le \mu_y(\Omega)^{1/2} \mu_x(\Omega)^{1/2}$, nên $\int |f| \, d|\mu_{y, x}| \le \lVert y \rVert (\int |f|^2 \, d\mu_x)^{1/2}$ theo bất đẳng thức Cauchy-Schwarz, và định lý hội tụ bị trội ở cả hai vế cho $\langle y, I(f) x \rangle = \int f \, d\mu_{y, x}$.

Với các ví dụ, lấy $E(\Omega) = M_{\chi_\Omega}$ trên $L^2(\mathbb{R})$, để $I(f) = M_f$. Với $f(\lambda) = \lambda$ và $g(\lambda) = 1/\lambda$ khi $\lambda \ne 0$, $f(0) = g(0) = 1$, ta có $f g = 1$ và $I(f g) = I$, nhưng $D(I(f) I(g)) = D_g = \{ u : \int |u|^2 / x^2 < \infty \} \ne L^2(\mathbb{R})$. Với $g = -f$, $I(f + g) = 0$ trên $L^2(\mathbb{R})$, trong khi $I(f) + I(g)$ là $0$ trên $D_f \ne L^2(\mathbb{R})$.
:::

::: solution exr:spub-spectrum-support
Nếu $\lambda$ không nằm trong giá, có một $\varepsilon > 0$ với $E((\lambda - \varepsilon, \lambda + \varepsilon)) = 0$. Cho $g(t) = (\lambda - t)^{-1}$ khi $|t - \lambda| \ge \varepsilon$ và $g = 0$ trong trường hợp còn lại, nên $|g| \le \varepsilon^{-1}$. Theo phần 3 của @prop:spub-integral, $(\lambda - A) I(g) = I(\chi_{\{ |t - \lambda| \ge \varepsilon \}}) = I$ và $I(g) (\lambda - A) \subset I$, nên $\lambda \in \rho(A)$.

Nếu $\lambda$ nằm trong giá, cho $x_n$ là một vectơ đơn vị trong ảnh của $E(\Omega_n)$, $\Omega_n = (\lambda - \frac1n, \lambda + \frac1n)$. Khi đó $\mu_{x_n}$ tập trung trên $\Omega_n$, nên $x_n \in D(A)$ và $\lVert (A - \lambda) x_n \rVert^2 = \int (t - \lambda)^2 \, d\mu_{x_n} \le n^{-2}$. Nếu $\lambda \in \rho(A)$, thì $1 = \lVert x_n \rVert \le \lVert R(\lambda) \rVert \, \lVert (\lambda - A) x_n \rVert \to 0$, điều này sai. Vậy $\sigma(A) = \operatorname{supp} E$.
:::

::: solution exr:spub-bounded-support
Cho $\operatorname{supp} E \subset [-r, r]$. Phần bù của giá là một hợp đếm được của các khoảng mở có $E$ bằng $0$, nên mọi $\mu_x$ tập trung trên $[-r, r]$, $\int \lambda^2 \, d\mu_x \le r^2 \lVert x \rVert^2$, $D(A) = \mathcal{H}$ và $\lVert A \rVert \le r$. Đảo lại, cho $A$ bị chặn. Một toán tử tự liên hợp là đóng, nên $D(A)$ đóng và trù mật, $D(A) = \mathcal{H}$, và $\sigma(A)$ bị chặn bởi $\lVert A \rVert$. Theo @prop:spub-spectrum-support, giá của $E$ là $\sigma(A)$. Với chuẩn, cho $r_0 = \max \{ |\lambda| : \lambda \in \operatorname{supp} E \}$, đạt được tại $\lambda_0$. Một vectơ đơn vị $x$ trong ảnh của $E((\lambda_0 - \varepsilon, \lambda_0 + \varepsilon))$ có $\lVert A x \rVert \ge r_0 - \varepsilon$, nên $\lVert A \rVert = r_0$.

Nếu $A$ không bị chặn, thì $\sigma(A)$ không bị chặn, nên có các $\lambda_n \in \sigma(A)$ với $|\lambda_n| \to \infty$, và $\varphi(\lambda_n) \to 1$. Các điểm $\varphi(\lambda_n)$ nằm trong $\sigma(V)$ theo @thm:spub-spectral và @prop:spub-spectrum-support, và $\sigma(V)$ đóng, nên $1 \in \sigma(V)$. Nó không phải là một trị riêng, vì $1 - V$ là đơn ánh theo @prop:sadj-cayley.
:::

::: solution exr:spub-eigenvalue-sequence
Cho $(A x)_n = \lambda_n x_n$ trên $D(A) = \{ x : \sum_n \lambda_n^2 |x_n|^2 < \infty \}$. Nó tự liên hợp (@ex:spub-diagonal), $A \delta_n = \lambda_n \delta_n$, và mỗi giá trị xuất hiện với hữu hạn $n$ vì $|\lambda_n| \to \infty$. Theo @thm:spub-compact-resolvent, $A$ có giải thức compact. Nó không bị chặn, vì $\lVert A \delta_n \rVert = |\lambda_n| \to \infty$. Chọn $n_1 < n_2 < \cdots$ với $|\lambda_{n_j}| \ge j$, và cho $x_{n_j} = j^{-1/2} |\lambda_{n_j}|^{-1}$ và $x_n = 0$ trong các trường hợp còn lại. Khi đó $\sum |x_n|^2 \le \sum j^{-3} < \infty$, trong khi $\sum \lambda_n^2 |x_n|^2 = \sum j^{-1} = \infty$, nên $x \notin D(A)$. Với $\lambda_n = n$, $A^{1/2}$ là phép nhân với $\sqrt n$, và $x_n = n^{-6/5}$ có $\sum n \cdot n^{-12/5} < \infty$ và $\sum n^2 \cdot n^{-12/5} = \infty$.
:::

::: solution exr:spub-gaussian-rn
Theo @thm:ftr-gaussian, $\hat u(\xi) = e^{-\pi|\xi|^2}$, và theo @prop:spub-laplacian, $\mu_u(\Omega) = \int \chi_\Omega(4\pi^2 |\xi|^2) e^{-2\pi|\xi|^2} \, d\xi$. Trong tọa độ cực (@thm:cvar-polar) đây là $|S^{n-1}| \int_0^\infty \chi_\Omega(4\pi^2 r^2) e^{-2\pi r^2} r^{n-1} \, dr$, và phép đổi biến $r = \sqrt\lambda / 2\pi$, $dr = d\lambda / (4\pi \sqrt\lambda)$, cho mật độ. Khối lượng là $\int e^{-2\pi|\xi|^2} \, d\xi = (\int e^{-2\pi t^2} \, dt)^n = 2^{-n/2}$. Với $n = 1$, $|S^0| = 2$ và mật độ là $e^{-\lambda/2\pi}/(2\pi\sqrt\lambda)$. Cuối cùng, $\int \lambda \, d\mu_u = \int 4\pi^2 |\xi|^2 e^{-2\pi|\xi|^2} \, d\xi = n \cdot 4\pi^2 \cdot \frac{1}{4\pi\sqrt 2} \cdot 2^{-(n-1)/2} = n \pi \, 2^{-n/2}$, và $\lVert \nabla u \rVert^2 = \sum_j \int 4\pi^2 x_j^2 e^{-2\pi|x|^2} \, dx$ là cùng số đó.
:::

::: solution exr:spub-positive
Nếu $\sigma(A) \subset [0, \infty)$, thì mọi $\mu_x$ tập trung trên $[0, \infty)$ và $\langle x, A x \rangle = \int \lambda \, d\mu_x \ge 0$ với $x \in D(A)$. Nếu $\sigma(A)$ cắt $(-\infty, 0)$, thì $E((-\infty, 0)) \ne 0$, và vì $(-\infty, 0)$ là hợp của các khoảng $[-n, -\frac1n]$, có một $E([-b, -a]) \ne 0$ với $0 < a < b$. Một vectơ đơn vị $x$ trong ảnh của nó nằm trong $D(A)$ và có $\langle x, A x \rangle \le -a < 0$.

Cho $A \ge 0$ và $B = \int \sqrt\lambda \, dE$, với $\sqrt\lambda = 0$ khi $\lambda < 0$. Nó tự liên hợp và dương. Theo phần 4 của @prop:spub-integral, $B^2 \subset A$ với $D(B^2) = D_{\sqrt\lambda} \cap D_\lambda = D_\lambda$, vì $\sqrt\lambda \le 1 + \lambda$ trên $[0, \infty)$; nên $B^2 = A$. Nếu $C \ge 0$ tự liên hợp với $C^2 = A$, cho $q(t) = t^2$. Như với $B$, $C^2 = \int t^2 \, dE_C = \int s \, d(q_* E_C)$ theo @lem:spub-image, nên $q_* E_C = E$ theo tính duy nhất trong @thm:spub-spectral. Vì $E_C$ sống trên $[0, \infty)$, nơi $q$ có nghịch đảo Borel $\sqrt{\cdot}$, $E_C = (\sqrt{\cdot})_* E$ và $C = \int \sqrt s \, dE = B$.

Với $-\frac{d^2}{dx^2}$, $B = \mathcal{F}^{-1} M_{2\pi|\xi|} \mathcal{F} = |P|$, theo @exr:spub-abs-momentum-domain. Với $A = T^* T$ và $x \in D(A)$, $\lVert B x \rVert^2 = \langle x, A x \rangle = \langle T x, T x \rangle$. Tập $D(A)$ là một lõi của $B$, vì $E([0, n]) x \to x$ và $B E([0, n]) x = E([0, n]) B x \to B x$ với $x \in D(B)$, và nó là một lõi của $T$ theo giả thiết. Các chuẩn đồ thị của $B$ và $T$ trùng nhau trên $D(A)$, nên các bao đóng trùng nhau: $D(B) = D(T)$ và $\lVert B x \rVert = \lVert T x \rVert$.
:::

::: solution exr:spub-joint-two
Các hàm Borel bị chặn của $A_1$ và của $A_2$ giao hoán, vì mỗi hàm là một giới hạn theo chuẩn của các tổ hợp của các phép chiếu phổ, nên $B_1 B_2 = B_2 B_1$. Các $B_k$ tự liên hợp với chuẩn nhiều nhất $1$, và $N^* N = B_1^2 + B_2^2 = N N^*$. Theo @thm:spbd-normal, $N = \int z \, dG(z)$ với một độ đo giá trị phép chiếu $G$ trên $\mathbb{C} = \mathbb{R}^2$. Khi đó $B_1 = \int \operatorname{Re} z \, dG$ và $B_2 = \int \operatorname{Im} z \, dG$, nên theo @lem:spub-image và tính duy nhất trong @thm:spbd-spectral, các độ đo biên $(\operatorname{Re})_* G$ và $(\operatorname{Im})_* G$ là $E_{B_1}$ và $E_{B_2}$. Theo phép chứng minh của @thm:spub-multiplication-form, $E_{B_k} = h_* E_{A_k}$, và nó sống trên $(-1, 1)$. Vậy $G$ của phần bù của $(-1, 1)^2$ nhiều nhất là $E_{B_1}(\mathbb{R} \setminus (-1, 1)) + E_{B_2}(\mathbb{R} \setminus (-1, 1)) = 0$. Cho $H(z) = (\tilde h(\operatorname{Re} z), \tilde h(\operatorname{Im} z))$ và $E = H_* G$. Khi đó độ đo biên thứ $k$ của $E$ là $\tilde h_* E_{B_k} = (\tilde h \circ h)_* E_{A_k} = E_{A_k}$, nên $E$ là độ đo giá trị phép chiếu đồng thời. Tính duy nhất của nó suy ra như trong phép chứng minh của @thm:spub-joint, vì $E(\Omega_1 \times \Omega_2) = E_{A_1}(\Omega_1) E_{A_2}(\Omega_2)$ xác định $E$ trên các hình chữ nhật.
:::

::: solution exr:spub-heat-limit
$e^{-tA} = \int e^{-t\lambda} \, dE$, và $\lVert e^{-tA} x - E(\{0\}) x \rVert^2 = \int_{(0, \infty)} e^{-2t\lambda} \, d\mu_x \to 0$ theo định lý hội tụ bị trội. Theo phần 2 của @prop:spub-spectrum-support, $E(\{0\})$ là phép chiếu lên $\ker A$. Theo chuẩn, $\lVert e^{-tA} - E(\{0\}) \rVert = \sup \{ e^{-t\lambda} : \lambda \in \sigma(A) \setminus \{0\} \} = e^{-t\delta}$ với $\delta = \inf (\sigma(A) \setminus \{0\})$, theo lập luận của @exr:spub-resolvent. Nó dần tới $0$ khi và chỉ khi $\delta > 0$, tức là khi $0$ không phải là một điểm giới hạn của $\sigma(A)$. Với $-\Delta$ hạt nhân là $\{0\}$, nên $e^{t\Delta} u \to 0$, và $\lVert e^{t\Delta} \rVert = \sup_{\lambda \ge 0} e^{-t\lambda} = 1$. Với hàm Gauss, $\lVert e^{t\Delta} u \rVert^2 = \int e^{-2\pi(1 + 4\pi t)|\xi|^2} \, d\xi = (2 (1 + 4\pi t))^{-n/2}$, nên $\lVert e^{t\Delta} u \rVert$ giảm như $t^{-n/4}$.
:::

::: solution exr:spub-neumann
$\lVert J_+ u \rVert^2 = 2 \cdot \frac12 \int_0^\infty |u|^2$, và mọi hàm chẵn là $J_+$ của một bội của hạn chế của nó, nên $J_+$ là unita lên các hàm chẵn. Nhân tử $4\pi^2 \xi^2$ là chẵn, nên $-\frac{d^2}{dx^2}$ đưa các hàm chẵn trong $H^2(\mathbb{R})$ vào các hàm chẵn, và phần của nó ở đó là tự liên hợp, như với $A_D^{+}$. Với $v \in H^2(\mathbb{R})$ chẵn, $v'$ liên tục và lẻ, nên $v'(0) = 0$. Đảo lại, mở rộng chẵn của $u \in H^2(0, \infty)$ với $u'(0) = 0$ có đạo hàm liên tục qua $0$ và nằm trong $H^2(\mathbb{R})$. Vậy $A_N$ là $-u''$ với $u'(0) = 0$.

Với $v = J_+ u$ chẵn, $\hat v(\xi) = 2^{1/2} \int_0^\infty u(x) \cos(2\pi x \xi) \, dx$, và định lý Plancherel cho $\lVert u \rVert^2 = \lVert \hat v \rVert^2 = 4 \int_0^\infty |\int_0^\infty u \cos(2\pi x \xi) \, dx|^2 \, d\xi = \lVert C u \rVert^2$ với $k = 2\pi\xi$. Biến đổi của một hàm chẵn là chẵn, và mọi hàm chẵn trong $L^2$ là một biến đổi như vậy, nên $C$ là toàn ánh. Khi đó @eq:spub-unitary-invariance cho $A_N = C^{-1} M_{k^2} C$. Nhân nhiệt là
$$ \frac2\pi \int_0^\infty e^{-tk^2} \cos kx \cos ky \, dk = \frac{1}{\sqrt{4\pi t}} \Big( e^{-(x - y)^2/4t} + e^{-(x + y)^2/4t} \Big) , $$
nhân của đường thẳng cộng với ảnh gương của nó. Tích phân của nó theo $y \in (0, \infty)$ là $1$: nhiệt được giữ lại với điều kiện Neumann, còn với điều kiện Dirichlet nó thoát ra qua $0$.
:::

::: solution exr:spub-compact-resolvent-proof
Cho $g(\lambda) = (i - \lambda) \chi_{(-r, r)}(\lambda)$, một hàm bị chặn. Theo phần 3 của @prop:spub-integral, $R(i) g(A) = I(\chi_{(-r, r)}) = E((-r, r))$. Nếu $R(i)$ compact, thì phép chiếu này cũng vậy, và một phép chiếu compact có hạng hữu hạn, vì nó là ánh xạ đồng nhất trên ảnh của nó. Đảo lại, $R(i) E((-r, r))$ có hạng hữu hạn nếu $E((-r, r))$ có hạng hữu hạn, và
$$ \lVert R(i) - R(i) E((-r, r)) \rVert = \sup_{|\lambda| \ge r} |i - \lambda|^{-1} \le (1 + r^2)^{-1/2} \to 0 $$
theo lập luận của @exr:spub-resolvent, nên $R(i)$ là một giới hạn theo chuẩn của các toán tử hạng hữu hạn và là compact.

Bây giờ đến định lý. Nếu $A$ có giải thức compact, các ảnh của $E(\Omega_r)$, $\Omega_r = (-r, -r + 1] \cup [r - 1, r)$ với $r = 1, 2, \dots$, là hữu hạn chiều, trực giao với nhau, bất biến với $A$ và nằm trong $D(A)$, và tổng của chúng trù mật vì $E((-r, r)) x \to x$. Trên mỗi ảnh, $A$ là một ma trận tự liên hợp với một cơ sở trực chuẩn gồm các vectơ riêng. Cùng nhau, chúng tạo thành một dãy trực chuẩn đầy đủ, và chỉ có hữu hạn trị riêng, tính cả bội, nằm trong $(-r, r)$, nên $|\lambda_n| \to \infty$. Đảo lại, với điều kiện 2, $E((-r, r))$ là phép chiếu lên bao tuyến tính của các $e_n$ với $|\lambda_n| < r$, vốn hữu hạn chiều.
:::

::: solution exr:spub-nelson
Với $u \in D$ và $s$ nhỏ, $(e^{isA} u - u)/s - \partial_x u$ dần tới $0$ đều với các giá nằm trong một tập compact cố định, do đó trong $L^2(X)$. Vậy $u \in D(A)$ với $A u = -i \partial_x u$ theo định nghĩa của toán tử sinh qua phép biến đổi trên mỗi đường, và điều tương tự đúng với $B$. Đạo hàm của các hàm trong $D$ nằm trong $D$, và $\partial_x \partial_y u = \partial_y \partial_x u$, nên $D$ bất biến và $A B u = B A u$ trên $D$.

Cho $p = (-1, -\frac12)$ trên tờ 1 và $q = (1, \frac12)$. Vì $(e^{isA} v)(p) = v(p + s e_x)$, $(e^{2iA} e^{iB} u)(p)$ là giá trị của $u$ ở điểm cuối của đường đi từ $p$ sang phải $2$ rồi lên trên $1$. Đường đó cắt trục thực tại $x = 1 > 0$, cách xa vết cắt, và kết thúc tại $q$ trên tờ 1. Với $(e^{iB} e^{2iA} u)(p)$ đường đi lên trên $1$ trước, cắt vết cắt tại $x = -1$, và kết thúc tại $q$ trên tờ 2. Điều tương tự đúng với mọi điểm gần $p$. Nếu $u$ có giá gần $q$ trên tờ 1 và $u(q) \ne 0$, vectơ thứ nhất là $u(\cdot + (2, 1))$ gần $p$ và vectơ thứ hai là $0$ ở đó, nên chúng khác nhau. Nếu $A$ và $B$ giao hoán mạnh, $e^{2iA}$ và $e^{iB}$ sẽ giao hoán theo @chk:spub-commuting. Vậy chúng không giao hoán mạnh.
:::

::: solution exr:spub-stieltjes
1. Đồng nhất thức giải thức cho $\frac{d}{dz} (A - z)^{-1} = (A - z)^{-2}$ theo chuẩn, nên $F_x$ chỉnh hình. Với $y = (A - z)^{-1} x$, $F_x(z) = \langle (A - z) y, y \rangle = \langle A y, y \rangle - \bar z \lVert y \rVert^2$, và $\langle A y, y \rangle$ thực, nên $\operatorname{Im} F_x(z) = \operatorname{Im} z \lVert y \rVert^2$. Vì $\lVert (A - z) y \rVert^2 = \lVert (A - \operatorname{Re} z) y \rVert^2 + (\operatorname{Im} z)^2 \lVert y \rVert^2$, $\lVert y \rVert \le \lVert x \rVert / \operatorname{Im} z$, và điều này cho cận. Với $x \in D(A)$, $-iy (A - iy)^{-1} x = x - (A - iy)^{-1} A x \to x$, và các toán tử $-iy (A - iy)^{-1}$ có chuẩn nhiều nhất $1$, nên giới hạn đúng với mọi $x$ và $-iy F_x(iy) \to \lVert x \rVert^2$.
2. Biểu diễn Herglotz là $F_x(z) = a + b z + \int \big( (t - z)^{-1} - t (1 + t^2)^{-1} \big) \, d\nu(t)$ với $a$ thực, $b \ge 0$ và $\int (1 + t^2)^{-1} \, d\nu < \infty$. Cận $|F_x(iy)| \le \lVert x \rVert^2 / y$ buộc $b = 0$, và cùng với phần 1 nó cho thấy $\nu$ hữu hạn và $F_x = \int (t - z)^{-1} \, d\mu_x$ với $\mu_x = \nu$ có khối lượng $\lVert x \rVert^2$. Bây giờ $\frac1\pi \operatorname{Im} F_x(\lambda + i\varepsilon) = \int \frac1\pi \frac{\varepsilon}{(t - \lambda)^2 + \varepsilon^2} \, d\mu_x(t)$. Lấy tích phân trên $[a, b]$ và dùng định lý Fubini cho $\int P_\varepsilon \, d\mu_x$ với $P_\varepsilon(t) = \frac1\pi \big( \arctan \frac{b - t}{\varepsilon} - \arctan \frac{a - t}{\varepsilon} \big)$. Các hàm này nằm trong $[0, 1]$ và dần tới $1$ trên $(a, b)$, tới $\frac12$ tại $a$ và $b$, và tới $0$ ở các chỗ khác, nên định lý hội tụ bị trội cho công thức.
3. Đồng nhất thức phân cực biến $\langle y, (A - z)^{-1} x \rangle$ thành $\int (t - z)^{-1} \, d\mu_{y, x}$ với các độ đo phức $\mu_{y, x}$. Theo phần 2, chúng được xác định bởi hàm này và do đó phụ thuộc nửa song tuyến tính vào $(y, x)$, với $|\mu_{y, x}(\Omega)| \le \lVert y \rVert \lVert x \rVert$. Điều này định nghĩa các toán tử tự liên hợp bị chặn $E(\Omega)$ với $0 \le E(\Omega) \le I$ và $E(\mathbb{R}) = I$. Đồng nhất thức giải thức $(A - z)^{-1} (A - w)^{-1} = \big( (A - z)^{-1} - (A - w)^{-1} \big)/(z - w)$ và phép phân tích thành các phân thức đơn giản cho $d\mu_{y, (A - w)^{-1} x} = (t - w)^{-1} \, d\mu_{y, x}$. Do đó $\langle y, E(\Omega) (A - w)^{-1} x \rangle = \int_\Omega (t - w)^{-1} \, d\mu_{y, x}$, và vì các hàm $(t - w)^{-1}$ sinh ra một tập trù mật trong $C_0(\mathbb{R})$ theo @thm:sw-stone-weierstrass, $d\mu_{y, E(\Omega') x} = \chi_{\Omega'} \, d\mu_{y, x}$, tức là $E(\Omega) E(\Omega') = E(\Omega \cap \Omega')$. Vậy $E$ là một độ đo giá trị phép chiếu, $(A - z)^{-1} = \int (t - z)^{-1} \, dE$, và $A$ và $\int \lambda \, dE$ có cùng giải thức, nên chúng bằng nhau.

Công thức Stone suy ra từ cùng nhân Poisson đó. Vì $(\lambda - i\varepsilon - t)^{-1} - (\lambda + i\varepsilon - t)^{-1} = 2i\varepsilon / ((\lambda - t)^2 + \varepsilon^2)$, toán tử $\frac{1}{2\pi i} \int_a^b (R(\lambda - i\varepsilon) - R(\lambda + i\varepsilon)) \, d\lambda$ là $\int P_\varepsilon \, dE$, và $\lVert \int P_\varepsilon \, dE \, x - \int P \, dE \, x \rVert^2 = \int |P_\varepsilon - P|^2 \, d\mu_x \to 0$ với $P = \chi_{(a, b)} + \frac12 \chi_{\{a, b\}}$. Và $\int P \, dE = \frac12 (E([a, b]) + E((a, b)))$.
:::

::: solution exr:spub-compute-density
Phép thử `TestSpectralMeasureOfGaussian` trong `examples/N12/functionalcalculus` thực hiện phép tính này. Vì $\pm k$ cho cùng một nguyên tử và $\lambda_{k + 1/2} - \lambda_{k - 1/2} = 8\pi^2 k/L^2$, ước lượng là $2 w_k L^2 / (8\pi^2 k) = |\hat u_k|^2 L / (4\pi^2 k)$, và công thức tại $\lambda_k$ là $e^{-2\pi \xi_k^2} / (2\pi \cdot 2\pi k/L)$, cùng biểu thức đó với $e^{-2\pi \xi_k^2}$ thay cho $|\hat u_k|^2$. Vậy ước lượng tốt ngang với $|\hat u_k|$: với $k \le 40$ sai số tương đối vào khoảng $3 \times 10^{-15}$. Với $k$ lớn hơn, các trọng số rất nhỏ, vào khoảng $e^{-2\pi \xi_k^2}$ với $\xi_k = k/40$, và sai số làm tròn của phép biến đổi, vào khoảng $10^{-16}$ về giá trị tuyệt đối, làm sai số tương đối tăng lên: phép thử Go ghi lại $3.1 \times 10^{-7}$ tại $k = 100$. Hàm phân phối tại $\lambda_{K + 1/2}$ là quy tắc trung điểm cho $\int_{-r}^{r} e^{-2\pi \xi^2} \, d\xi$ với $r = (K + \frac12)/L$, và sai số của nó có cỡ $L^{-2}$, ở đây vào khoảng $10^{-4}$. Gần $\lambda$, các nguyên tử cách nhau $4\pi\sqrt\lambda / L$, lớn hơn $0.1$ khi $\lambda > 1/\pi^2 \approx 0.1$, nên phần lớn các ngăn có độ rộng $0.1$ không chứa nguyên tử nào hoặc chứa một, và biểu đồ tần suất nhảy giữa $0$ và vài lần mật độ.
:::

::: solution exr:spub-lean-cayley
Với $t$ thực, tử số và mẫu số đều có `normSq` bằng $t^2 + 1 > 0$, nên thương có `normSq` bằng $1$, và chuẩn là căn bậc hai của nó.

```lean
import Mathlib

example (t : ℝ) : ‖((t : ℂ) - Complex.I) / ((t : ℂ) + Complex.I)‖ = 1 := by
  have h1 : Complex.normSq ((t : ℂ) - Complex.I) = t ^ 2 + 1 := by
    rw [Complex.normSq_apply]; simp; ring
  have h2 : Complex.normSq ((t : ℂ) + Complex.I) = t ^ 2 + 1 := by
    rw [Complex.normSq_apply]; simp; ring
  have hpos : (0 : ℝ) < t ^ 2 + 1 := by positivity
  have hsq : Complex.normSq (((t : ℂ) - Complex.I) / ((t : ℂ) + Complex.I)) = 1 := by
    rw [Complex.normSq_div, h1, h2]; field_simp
  rw [← Real.sqrt_one, ← hsq, Complex.norm_def]
```

Đoạn mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
