---
title: "Lời giải"
source: content/N12-spectral-theory/10-schrodinger-operators/solutions.md
source_hash: "5698d691"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:schr-opening
1. Số $\frac1{n^2}$ giảm dần tới $0$, nên $\frac14 - \frac1{n^2}$ tăng dần tới $\frac14$.
2. Ta có $E_n - E_1 = \frac14 \big( 1 - \frac1{n^2} \big)$, nên các số ấy là $1 - \frac1{n^2}$ với $n \ge 2$.
:::

::: answer chk:schr-ladder
1. Ta có $a + a^* = \sqrt 2 \, x$ theo @eq:schr-ladder, nên $x \varphi_n = (a \varphi_n + a^* \varphi_n)/\sqrt 2$, với $a \varphi_n = \sqrt n \, \varphi_{n-1}$, $a^* \varphi_n = \sqrt{n+1} \, \varphi_{n+1}$.
2. Đẳng thức $a^* f = 0$ có nghĩa là $f' = x f$ theo nghĩa phân bố, nên $(e^{-x^2/2} f)' = 0$ và $f = c \, e^{x^2/2}$, hàm này chỉ thuộc $L^2$ khi $c = 0$.
:::

::: answer chk:schr-mehler
1. Công thức đối xứng theo $x$ và $y$. Tại $x = 0$, tích phân là $(2\pi \sinh 2t)^{-1/2} \pi^{-1/4} \int e^{-A y^2} \, dy$ với $A = \frac{\cosh 2t}{2 \sinh 2t} + \frac12 = \frac{e^{2t}}{2 \sinh 2t}$, và $\sqrt{\pi/A} = \sqrt{2\pi \sinh 2t} \, e^{-t}$. Vậy nó bằng $e^{-t} \pi^{-1/4} = e^{-t} \varphi_0(0)$.
2. Vì $(\cosh 2t - 1)/\sinh 2t = \tanh t$ nên $K_t(x, x) = (2\pi \sinh 2t)^{-1/2} e^{-x^2 \tanh t}$, và $\tanh t > 0$.
:::

::: answer chk:schr-ccr
1. Toán tử $e^{isP}$ là phép tịnh tiến $(e^{isP} f)(x) = f(x + s)$, và $e^{itQ}$ là phép nhân với $e^{itx}$. Tại $x = 0$, vế trái là $(e^{itQ} \varphi_0)(s) = e^{its} \varphi_0(s)$, và vế phải là $e^{ist} (e^{isP} \varphi_0)(0) = e^{ist} \varphi_0(s)$.
2. Ta có $\binom{N}{0} = 1$: mọi trị riêng đều đơn, như trong @cor:schr-oscillator-spectrum.
:::

::: answer chk:schr-radial
1. Ta có $\Delta (x_1 + i x_2)^\ell = \ell(\ell - 1)(x_1 + i x_2)^{\ell - 2} (1 + i^2) = 0$.
2. Ta có $u'' = (-1 + r/4) e^{-r/2}$, nên $\tau_0 u = -u'' - u/r = -\frac r4 e^{-r/2} = -\frac14 u$. Với $Y = 1 \in \mathcal{H}_0$, @eq:schr-radial cho $(-\Delta - 1/|x|) e^{-|x|/2} = -\frac14 e^{-|x|/2}$.
:::

::: answer chk:schr-hydrogen
1. Trị riêng $-\frac1{16}$ ứng với $n = 2$, và một thành phần với $\ell$ cần $n \ge \ell + 1 = 3$. Trong Bước 4, các hệ số với $\ell \ge n$ bằng không.
2. Năng lượng này là $-\frac94$, với trạng thái cơ bản $e^{-3|x|/2} = \psi_0(3x)$. Phép co giãn theo hệ số $3$ chia bán kính trung bình $3$ cho $3$, nên nó bằng $1$.
:::

::: answer chk:schr-virial
1. Ta có $\psi = r^{-1} u_{21} Y$ với $Y$ tỉ lệ với $x_3/r$, nên $\langle 1/r \rangle = \int_0^\infty r^3 e^{-r/2} \, dr / 768 = 96/768 = \frac18$. Ở đây $x \cdot \nabla V = 1/r$, nên vế phải của @eq:schr-virial là $\frac18$, và vế trái là $2T = -2E = \frac18$.
2. Hàm $|x|^2$ thuần nhất bậc $2$, nên $\beta = -2$ không thuộc $(0, \frac32)$, và $|x|^2$ không thuộc $L^2 + L^\infty$. Thật vậy, mọi trị riêng của toán tử này đều dương.
:::

::: answer chk:schr-stability
1. Viết $-\Delta = \frac12 (-\Delta) + \frac12 (-\Delta)$. Khi đó $\frac12 (-\Delta) - \frac{1}{|x|} = \frac12 \big( -\Delta - \frac{2}{|x|} \big) \ge -\frac12$ theo @eq:schr-stability với $Z = 2$, và điều tương tự đúng với $\frac12 (-\Delta) - \frac{1}{|x - y|}$ sau một phép tịnh tiến. Vậy toán tử ít nhất là $-1$.
2. Tích phân $\int_{|x| > 1} |x|^{-5\beta/2} \, dx = 4\pi \int_1^\infty r^{2 - 5\beta/2} \, dr$ hữu hạn khi và chỉ khi $\beta > \frac65$.
:::

::: answer chk:schr-computing
1. Hàm $u_{n\ell}$ tập trung ở các bán kính cỡ $n^2$ (bán kính trung bình trong @exr:schr-mean-values là $n(2n + 1)$), và ở xa hơn thì nó giảm như $e^{-r/(2n)}$. Muốn có một sai số tương đối cố định tại bức tường thì cần $R$ cỡ $n^2$.
2. Ta có $\varphi_0(1) = \pi^{-1/4} e^{-1/2} \approx 0.4556$, $\varphi_1(1) = \sqrt 2 \, \varphi_0(1) \approx 0.6443$ và $\varphi_2(1) = (\sqrt 2 \, \varphi_1(1) - \varphi_0(1))/\sqrt 2 = \varphi_0(1)/\sqrt 2 \approx 0.3221$, đúng bằng $\frac{2 - 1}{\sqrt 2 \, \pi^{1/4}} e^{-1/2}$.
:::

::: answer chk:schr-link-n9
1. Ta có $x_1 x_2 = r^2 Y$, và $\Delta(r^2 Y) = (2 + 4) Y + \Delta_S Y = 0$, nên $-\Delta_S Y = 6 Y$.
2. Ta có $u_{32} = r^3 e^{-r/6}$, và $r^2$ nhân với đa thức Legendre theo $x_3/r$ là $(3x_3^2 - |x|^2)/2$. Vậy vectơ riêng là $(3x_3^2 - |x|^2) e^{-|x|/6}$, sai khác một hằng số nhân.
:::

::: solution exr:schr-commutator
Vì $iP = \frac{d}{dx}$ nên $(Q \pm iP)/\sqrt 2 = (x \pm \frac{d}{dx})/\sqrt 2$. Khi đó
$$ [a, a^*] = \tfrac12 [Q + iP, Q - iP] = \tfrac12 \big( -i[Q, P] + i[P, Q] \big) = \tfrac12 (1 + 1) = 1 , $$
và $2 a^* a = (Q - iP)(Q + iP) = Q^2 + P^2 + i[Q, P] = Q^2 + P^2 - 1$.
:::

::: solution exr:schr-phi-two
Với $e = e^{-x^2/2}$, $(x - \frac{d}{dx})((2x^2 - 1) e) = (4x^3 - 6x) e$, nên $\varphi_3 = \frac{(4x^3 - 6x) e}{\sqrt 3 \cdot \sqrt 2 \cdot \sqrt 2 \, \pi^{1/4}} = \frac{2x^3 - 3x}{\sqrt 3 \, \pi^{1/4}} e$. Công thức @eq:schr-hermite cho $(48\sqrt\pi)^{-1/2} (8x^3 - 12x) e$, cùng một hàm. Tiếp theo, $(x + \frac{d}{dx})((2x^2 - 1) e) = 4x e$, nên $a \varphi_2 = \frac{2x}{\pi^{1/4}} e = \sqrt 2 \, \varphi_1$. Với $f = (2x^2 - 1) e$, $f'' = (2x^4 - 11x^2 + 5) e$ và $-f'' + x^2 f = (10x^2 - 5) e = 5f$. Với $\int x^2 e^{-x^2} = \frac{\sqrt\pi}{2}$ và $\int x^4 e^{-x^2} = \frac{3\sqrt\pi}{4}$, $\lVert \varphi_2 \rVert^2 = \frac{1}{2\sqrt\pi} (3\sqrt\pi - 2\sqrt\pi + \sqrt\pi) = 1$ và $\langle \varphi_0, \varphi_2 \rangle \propto \int (2x^2 - 1) e^{-x^2} \, dx = 0$.
:::

::: solution exr:schr-planar-degeneracy
Theo @eq:schr-oscillator-multiplicity với $n = 2$, bội là $\binom{N + 1}{1} = N + 1$: $k_1 = 0, \ldots, N$ và $k_2 = N - k_1$. Với $N = 2$, các vectơ riêng là $\varphi_2(x_1) \varphi_0(x_2) = \frac{2x_1^2 - 1}{\sqrt{2\pi}} e^{-|x|^2/2}$, $\varphi_1(x_1) \varphi_1(x_2) = \frac{2 x_1 x_2}{\sqrt\pi} e^{-|x|^2/2}$ và $\varphi_0(x_1) \varphi_2(x_2) = \frac{2x_2^2 - 1}{\sqrt{2\pi}} e^{-|x|^2/2}$.
:::

::: solution exr:schr-helium-ion
Theo @eq:schr-product với $\ell = 0$ và $g = e^{-r}$, $\Delta e^{-r} = (1 - 2/r) e^{-r}$, nên $-\Delta f - 2f/r = -f$. Với cận dưới, cho $f \in C_c^\infty(\mathbb{R}^3)$ và $f = e^{-r} g$. Khi đó $|\nabla f|^2 = e^{-2r} (|\nabla g|^2 - \frac{x}{r} \cdot \nabla |g|^2 + |g|^2)$. Với $F = e^{-2r} x/r$, $\operatorname{div} F = e^{-2r} (2/r - 2)$, và hàm cắt của @prop:schr-ground-state,
$$ \lVert \nabla f \rVert^2 = \int e^{-2r} |\nabla g|^2 \, dx + \int \Big( \frac2r - 2 \Big) |f|^2 \, dx + \lVert f \rVert^2 , $$
nên $\langle f, (-\Delta - 2/|x|) f \rangle = \int e^{-2r} |\nabla g|^2 \, dx - \lVert f \rVert^2 \ge -\lVert f \rVert^2$. Theo lập luận hàm cắt, $e^{-r}$ là một vectơ riêng, nên đáy là $-1$. Đây là $-Z^2/4$ với $Z = 2$, có trạng thái cơ bản $e^{-Zr/2}$, đúng như phép đổi tỉ lệ cho biết.
:::

::: solution exr:schr-mehler-trace
Toán tử $e^{-t \bar H}$ có dạng đường chéo trong cơ sở $\varphi_n$ với các trị riêng dương $e^{-(2n+1)t} \to 0$, nên nó compact và dương, và các giá trị kỳ dị của nó là các trị riêng này. Tổng của chúng là $e^{-t} \sum_n e^{-2nt} = \frac{e^{-t}}{1 - e^{-2t}} = \frac{1}{2 \sinh t}$, nên $e^{-t \bar H}$ là toán tử lớp vết với vết này. Mặt khác, $K_t(x, x) = (2\pi \sinh 2t)^{-1/2} e^{-x^2 \tanh t}$ theo @chk:schr-mehler, nên
$$ \int K_t(x, x) \, dx = \frac{1}{\sqrt{2\pi \sinh 2t}} \sqrt{\frac{\pi}{\tanh t}} = \frac{1}{\sqrt{4 \sinh t \cosh t \cdot \sinh t/\cosh t}} = \frac{1}{2 \sinh t} . $$
:::

::: solution exr:schr-oscillator-n
*Cơ sở.* Các $\varphi_k$ là trực chuẩn theo định lý Fubini. Để chứng minh tính đầy đủ, ta quy nạp theo $n$. Cho $f \in L^2(\mathbb{R}^n)$ trực giao với mọi $\varphi_k$, và với $j \ge 0$ cho $F_j(x') = \int f(x', x_n) \varphi_j(x_n) \, dx_n$ với $x' \in \mathbb{R}^{n-1}$. Theo định lý Fubini và đẳng thức Parseval theo $x_n$ với hầu hết $x'$, $\sum_j \lVert F_j \rVert^2 = \lVert f \rVert^2$. Mỗi $F_j$ trực giao với mọi $\varphi_{k'}$ trên $\mathbb{R}^{n-1}$, nên $F_j = 0$ theo giả thiết quy nạp, và $f = 0$.

*Bao đóng.* Cho $\Lambda u = \sum_k (2|k| + n) \langle \varphi_k, u \rangle \varphi_k$ trên $\{ u : \sum_k (2|k| + n)^2 |\langle \varphi_k, u \rangle|^2 < \infty \}$, một toán tử tự liên hợp. Với $f \in \mathcal{S}(\mathbb{R}^n)$, $\langle \varphi_k, H f \rangle = \langle H \varphi_k, f \rangle = (2|k| + n) \langle \varphi_k, f \rangle$, nên $H \subset \Lambda$ và $\bar H \subset \Lambda$. Các tổng hữu hạn của các $\varphi_k$ thuộc $\mathcal{S}(\mathbb{R}^n)$, và các tổng riêng của $u \in D(\Lambda)$ dần tới $u$ theo chuẩn đồ thị của $\Lambda$. Vậy $\Lambda \subset \bar H$, và $\bar H = \Lambda$. Phổ của nó là tập đóng $\{ 2N + n \}$.

*Đếm.* Các $k$ có $|k| = N$ là các cách xếp $N$ quả bóng vào $n$ hộp, và số cách là $\binom{N + n - 1}{n - 1}$: chọn vị trí của $n - 1$ vách ngăn trong $N + n - 1$ vị trí.
:::

::: solution exr:schr-heisenberg
Ta có $x = (a + a^*)/\sqrt 2$ và $\frac{d}{dx} = (a - a^*)/\sqrt 2$. Vậy $x \varphi_n = (\sqrt n \, \varphi_{n-1} + \sqrt{n+1} \, \varphi_{n+1})/\sqrt 2$ và $\varphi_n' = (\sqrt n \, \varphi_{n-1} - \sqrt{n+1} \, \varphi_{n+1})/\sqrt 2$, cả hai có bình phương chuẩn $\frac{n + (n + 1)}{2} = n + \frac12$. Tích là $(n + \frac12)^2 \ge \frac14$, với dấu bằng chỉ khi $n = 0$. Với phép biến đổi Fourier của @thm:uncp-heisenberg, $\hat{f'}(\xi) = 2\pi i \xi \hat f(\xi)$, nên $\lVert f' \rVert = 2\pi \lVert \xi \hat f \rVert$. Khi đó @thm:uncp-heisenberg, $\lVert x f \rVert \lVert \xi \hat f \rVert \ge \frac{1}{4\pi} \lVert f \rVert^2$, trở thành $\lVert x f \rVert \lVert f' \rVert \ge \frac12$ với $f$ đơn vị. Đẳng thức xảy ra với các hàm Gauss, và $\varphi_0$ là một hàm như thế.
:::

::: solution exr:schr-harmonic-dimension
Ta có $\Delta p = \sum_k \big( x_3^k \Delta' p_k + k(k - 1) x_3^{k-2} p_k \big)$ với $\Delta' = \partial_1^2 + \partial_2^2$. Hệ số của $x_3^k$ là $\Delta' p_k + (k + 2)(k + 1) p_{k+2}$, nên $\Delta p = 0$ khi và chỉ khi hệ thức truy hồi đúng. Khi cho trước $p_0$ và $p_1$, hệ thức này xác định mọi $p_k$, thuần nhất bậc $\ell - k$; với $k > \ell$ nó cho $0$, vì $\Delta'$ triệt tiêu các đa thức bậc không quá $1$. Vậy $p \mapsto (p_0, p_1)$ là một song ánh từ $h_\ell$ lên một không gian có số chiều $(\ell + 1) + \ell = 2\ell + 1$ (với $\ell = 0$ thì không có $p_1$, và số chiều là $1$).
:::

::: solution exr:schr-ground-state
Đặt $\Phi = r^{\ell + 1} e^{-\kappa r}$, nên $u = \Phi v$. Khi đó $u'^2 = \Phi^2 v'^2 + \Phi \Phi' (v^2)' + \Phi'^2 v^2$, và tích phân từng phần cho $\int u'^2 = \int \Phi^2 v'^2 - \int (\Phi''/\Phi) u^2$. Ở đây
$$ \frac{\Phi''}{\Phi} = \Big( \frac{\ell + 1}{r} - \kappa \Big)^2 - \frac{\ell + 1}{r^2} = \frac{\ell(\ell + 1)}{r^2} - \frac{2\kappa(\ell + 1)}{r} + \kappa^2 , $$
và $2\kappa(\ell + 1) = 1$, từ đó có đồng nhất thức. Vậy dạng ít nhất là $-\kappa^2 \lVert u \rVert^2$. Lấy $v = \eta(r/R)(1 - \eta(r/\varepsilon))$ với $\eta = 1$ trên $[0, 1]$ và $0$ trên $[2, \infty)$. Khi đó $\int \Phi^2 v'^2 \le C(\varepsilon^{2\ell + 1} + R^{2\ell + 1} e^{-2\kappa R}) \to 0$, nên đáy là $-\kappa^2$. Với $f = \sum_{\ell, m} r^{-1} u_{\ell m} Y_{\ell m}$, một tổng hữu hạn với $u_{\ell m} \in C_c^\infty(0, \infty)$, @prop:schr-radial-reduction cho $\langle f, H f \rangle = \sum \langle u_{\ell m}, \tau_\ell u_{\ell m} \rangle$. Vì $\tau_\ell$ là thực nên phần thực và phần ảo cộng lại với nhau, và tổng ít nhất là $-\sum_{\ell, m} \frac{1}{4(\ell + 1)^2} \lVert u_{\ell m} \rVert^2 \ge -\frac14 \lVert f \rVert^2$.
:::

::: solution exr:schr-laguerre
1. Với $\kappa = \frac{1}{2n}$ và $s = r/n$, phương trình của Bước 2 trở thành $s v'' + (2\ell + 2 - s) v' + (n - \ell - 1) v = 0$, tức là phương trình Laguerre với $\alpha = 2\ell + 1$ và $k = n - \ell - 1$. Các nghiệm đa thức của nó được xác định bởi số hạng tự do, như trong Bước 2, nên $v_{n\ell}(r) = L_{n - \ell - 1}^{(2\ell + 1)}(r/n) / \binom{n + \ell}{n - \ell - 1}$.
2. Từ $\int_0^\infty r^m e^{-cr} \, dr = m!/c^{m+1}$:
$$ u_{20} = \tfrac14 r (1 - \tfrac r4) e^{-r/4} , \quad u_{21} = \tfrac{1}{16\sqrt 3} r^2 e^{-r/4} , $$
$$ u_{30} = \tfrac{1}{3\sqrt 6} r (1 - \tfrac r3 + \tfrac{r^2}{54}) e^{-r/6} , \quad u_{31} = \tfrac{1}{27\sqrt 3} r^2 (1 - \tfrac{r}{12}) e^{-r/6} , \quad u_{32} = \tfrac{1}{324\sqrt{15}} r^3 e^{-r/6} . $$
Để kiểm tra tính trực giao, $(1 - \frac r4)(1 - \frac r3 + \frac{r^2}{54}) = 1 - \frac{7r}{12} + \frac{11 r^2}{108} - \frac{r^3}{216}$, và với $q = \frac{12}{5}$, $\int_0^\infty r^2 (\cdots) e^{-5r/12} \, dr = q^3 (2 - \frac72 q + \frac{22}{9} q^2 - \frac59 q^3) = q^3 (2 - 8.4 + 14.08 - 7.68) = 0$.
3. Hàm $u_{30}$ bằng không khi $r^2 - 18r + 54 = 0$, tại $r = 9 \pm 3\sqrt 3 \approx 3.80$ và $14.20$, và $u_{31}$ bằng không tại $r = 12$. Đây là các không điểm trong phần (b) của @fig:schr-hydrogen.
:::

::: solution exr:schr-mean-values
1. Đặt $J_m = \int_0^\infty r^m e^{-r/n} \, dr = m! \, n^{m+1}$. Khi đó $\langle r \rangle = J_{2n+1}/J_{2n} = n(2n + 1)$ và $\langle 1/r \rangle = J_{2n-1}/J_{2n} = 1/(2n^2)$. Định lý virial cho $\langle V \rangle = 2E = -1/(2n^2)$, cùng một kết quả.
2. Ta có $\langle r^2 \rangle = J_{2n+2}/J_{2n} = (2n + 1)(2n + 2) n^2$, nên phương sai là $n^2 (2n + 1)$ và độ phân tán tương đối là $1/\sqrt{2n + 1} \to 0$. Trạng thái này tập trung ở gần bán kính $2n^2$. Với $\ell$ lớn nhất, nó giống một quỹ đạo tròn, tức là quỹ đạo trong mô hình của Bohr có bán kính bằng $n^2$ lần bán kính Bohr $2$.
:::

::: solution exr:schr-oscillator-virial
1. Ta có $\Delta(x \cdot \nabla f) = 2\Delta f + x \cdot \nabla \Delta f$, nên $[\Delta, x \cdot \nabla] = 2\Delta$ và $[-\Delta, A] = -2\Delta$. Ta cũng có $|x|^2 x \cdot \nabla f - x \cdot \nabla (|x|^2 f) = -2|x|^2 f$.
2. Theo @prop:schr-oscillator-n, không gian riêng của $2N + n$ được sinh bởi các $\varphi_k$ với $|k| = N$, và các hàm này thuộc $\mathcal{S}(\mathbb{R}^n)$. Vì $H$ đối xứng trên $\mathcal{S}$ và $A \psi \in \mathcal{S}$ nên $\langle \psi, H A \psi \rangle - \langle \psi, A H \psi \rangle = \lambda \langle \psi, A\psi \rangle - \lambda \langle \psi, A \psi \rangle = 0$. Theo phần 1, $[H, A] = 2(-\Delta) - 2|x|^2$, nên $\lVert \nabla \psi \rVert^2 = \lVert |x| \psi \rVert^2$.
3. Theo phần 2 của @prop:ston-dilation, $\frac{d}{d\theta} U(\theta) \psi = A \psi$ tại $\theta = 0$, và $A$ là phản đối xứng trên $\mathcal{S}$. Vậy $\frac{d}{d\theta} \langle \psi_\theta, H \psi_\theta \rangle = 2 \lambda \operatorname{Re} \langle \psi, A \psi \rangle = 0$ tại $\theta = 0$, trong khi $E'(1) = 2T - 2\langle \psi, |x|^2 \psi \rangle$.
:::

::: solution exr:schr-planar-oscillator
1. Đặt $\mu = |m|$, $f = e^{im\theta} R(r)$ và $R = \Phi w$ với $\Phi = r^\mu e^{-r^2/2}$. Khi đó $H f = e^{im\theta} (-R'' - R'/r + (\mu^2/r^2 + r^2) R)$, và với $\Phi'/\Phi = \mu/r - r$, một tính toán cho
$$ -R'' - \frac{R'}{r} + \Big( \frac{\mu^2}{r^2} + r^2 \Big) R = \Phi \Big( -w'' - \Big( \frac{2\mu + 1}{r} - 2r \Big) w' + (2\mu + 2) w \Big) . $$
Với $w(r) = y(r^2)$ và $s = r^2$, biểu thức trong ngoặc là $-4(s y'' + (\mu + 1 - s) y') + (2\mu + 2) y = (4k + 2\mu + 2) y$ khi $y = L_k^{(\mu)}$. Ngoài ra, $f = (x_1 \pm i x_2)^\mu L_k^{(\mu)}(|x|^2) e^{-|x|^2/2}$ thuộc $\mathcal{S}(\mathbb{R}^2)$.
2. Đẳng thức $2(2k + |m| + 1) = 2N + 2$ có nghĩa là $2k + |m| = N$, nên $m \in \{ -N, -N + 2, \ldots, N \}$, gồm $N + 1$ giá trị, mỗi giá trị ứng với một $k$. Các hàm có $m$ khác nhau thì trực giao, nên đây là $N + 1$ vectơ riêng trực giao, đúng bằng số đếm trong @exr:schr-planar-degeneracy, và chúng lập thành một cơ sở của không gian riêng.
3. Toán tử $\partial_\theta = x_1 \partial_2 - x_2 \partial_1$ giao hoán với $\Delta$ và với $|x|^2$, theo một tính toán trực tiếp hoặc vì các phép quay bảo toàn cả hai, và $-i\partial_\theta f = m f$.
:::

::: solution exr:schr-explicit-bound
1. Với $V_2 = 0$, cận là $-N^4/(64\pi^2 \alpha^3 (1 - \alpha))$. Hàm $\alpha^3 (1 - \alpha)$ lớn nhất tại $\alpha = \frac34$, với giá trị $\frac{27}{256}$, và điều này cho $-\frac{256 N^4}{64 \cdot 27 \pi^2} = -\frac{4N^4}{27\pi^2}$.
2. Ta có $\lVert V_Z \rVert_2^4 = (4\pi Z^2)^2 = 16\pi^2 Z^4$, nên phần 1 cho $-\frac{64 Z^4}{27}$. Ta cũng có $-\Delta + V_Z \ge -\Delta - Z/|x| \ge -Z^2/4$.
3. Bất đẳng thức $\frac{64 Z^4}{27} < \frac{Z^2}{4}$ đúng khi và chỉ khi $Z < \sqrt{27}/16 \approx 0.325$. Với $Z$ lớn, trạng thái cơ bản của $-\Delta + V_Z$ nằm ở cỡ $1/Z$ bên trong hình cầu đơn vị, nơi $V_Z$ là thế Coulomb, nên đáy gần với $-Z^2/4$. Một cận chỉ phụ thuộc vào $\lVert V \rVert_2$ phải có cỡ $\lVert V \rVert_2^4$ theo phép đổi tỉ lệ, và đó là $Z^4$.
:::

::: solution exr:schr-schrodinger1926a
1. Với một hàm thử $\eta$ có giá compact nằm ngoài $0$, đạo hàm tại $\varepsilon = 0$ của $\int (|\nabla(\psi + \varepsilon\eta)|^2 - |\psi + \varepsilon\eta|^2/r - E|\psi + \varepsilon\eta|^2)$ là $2 \operatorname{Re} \int (-\Delta \bar\psi - \bar\psi/r - E\bar\psi) \eta$. Nó bằng không với $\eta$ và với $i\eta$, nên $-\Delta \psi - \psi/r = E\psi$.
2. Với $\frac{d}{dr} = 2\kappa \frac{d}{dz}$ và $r = z/(2\kappa)$, phương trình trở thành $2\kappa (z v'' + (2\ell + 2 - z) v') + (1 - 2\kappa(\ell + 1)) v = 0$; chia cho $2\kappa$.
3. Dưới dấu tích phân, $z t^2 + (b - z) t - a = -(z t(1 - t) + a - bt)$, và $\frac{d}{dt} \big( e^{zt} t^a (1 - t)^{b-a} \big) = e^{zt} t^{a-1} (1 - t)^{b-a-1} (z t(1 - t) + a - bt)$. Vậy $z w'' + (b - z) w' - a w = -[e^{zt} t^a (1 - t)^{b-a}]_0^1 = 0$, vì $a > 0$ và $b - a > 0$. Ta cũng có $w(0) = \int_0^1 t^{a-1} (1 - t)^{b-a-1} \, dt > 0$. Với $t = 1 - \sigma/z$,
$$ w(z) = e^z z^{a-b} \int_0^z e^{-\sigma} \sigma^{b-a-1} (1 - \sigma/z)^{a-1} \, d\sigma . $$
Trên $[0, z/2]$, thừa số cuối nằm giữa hai hằng số và dần tới $1$, nên theo hội tụ bị trội phần đó dần tới $\Gamma(b - a)$. Phần trên $[z/2, z]$ không quá $e^{-z/2}$ nhân với một lũy thừa của $z$, và dần tới $0$.
4. Điều kiện $a > 0$ có nghĩa là $\kappa > 1/(2\ell + 2)$. Khi đó $r^{\ell+1} e^{-\kappa r} w(2\kappa r)$ là một nghiệm có cỡ $O(r^{\ell+1})$ tại $0$, nên theo Bước 2 nó là $C u_0$ với $C \ne 0$. Nó xử sự như $\Gamma(b - a) (2\kappa)^{a-b} e^{\kappa r} r^{\ell + 1 + a - b}$, với $\ell + 1 + a - b = -1/(2\kappa)$. Vậy $u_0 \notin L^2$. Trong các đơn vị vật lý, cho $x = \rho y$ với $\rho = \hbar^2/(2me^2)$. Khi đó $-\frac{\hbar^2}{2m} \Delta_x - \frac{e^2}{|x|} = \frac{e^2}{\rho} \big( -\Delta_y - \frac{1}{|y|} \big)$, và phép co giãn là unita sai khác một hệ số, nên các mức là $\frac{2me^4}{\hbar^2} \cdot \big( -\frac{1}{4n^2} \big) = -\frac{m e^4}{2\hbar^2 n^2}$.
:::

::: solution exr:schr-pauli1926
1. Vectơ $L$ không đổi, vì lực là lực xuyên tâm. Khi đó $\frac{d}{dt} (2 p \times L) = -\frac{2}{r^3} x \times (x \times p) = \frac{2p}{r} - \frac{2x (x \cdot p)}{r^3}$, và $\frac{d}{dt} \frac{x}{r} = \frac{2p}{r} - \frac{2x(x \cdot p)}{r^3}$ vì $\dot x = 2p$. Vậy $\dot A = 0$. Vì $p \perp L$ và $(p \times L) \cdot x = L \cdot (x \times p) = |L|^2$ nên $|A|^2 = 4|p|^2 |L|^2 - 4|L|^2/r + 1 = 4H|L|^2 + 1$.
2. Toán tử $M$ giao hoán với $H$, nên nó tác động trên không gian riêng, với $[L_j, M_k] = i\epsilon_{jkl} M_l$ và $[M_j, M_k] = -4iE \epsilon_{jkl} L_l/(-4E) = i \epsilon_{jkl} L_l$. Do đó $[K_j, K_k] = \frac14 i \epsilon_{jkl} (L_l + M_l + M_l + L_l) = i \epsilon_{jkl} K_l$, điều tương tự đúng với $N$, và $[K_j, N_k] = \frac14 i\epsilon_{jkl}(L_l - M_l + M_l - L_l) = 0$. Tiếp theo, $|K|^2 - |N|^2 = \frac12 (L \cdot M + M \cdot L) = 0$ và $|K|^2 + |N|^2 = \frac12 (|L|^2 + |M|^2)$. Từ $|A|^2 = 4E(|L|^2 + 1) + 1$, ta có $|M|^2 = -|L|^2 - 1 - \frac{1}{4E}$. Vậy $2|K|^2 = \frac12 (-1 - \frac{1}{4E})$, tức là $4|K|^2 + 1 = -\frac{1}{4E}$.
3. Trên một phần bất khả quy, $4j(j + 1) + 1 = (2j + 1)^2 = -1/(4E)$, nên $E = -1/(4n^2)$ với $n = 2j + 1$, và theo @thm:schr-hydrogen mọi số nguyên dương $n$ đều xuất hiện. Hai mômen động lượng giao hoán với nhau và có cùng $j$ tác động bất khả quy trên một không gian có số chiều $(2j + 1)^2 = n^2$. Theo quy tắc cộng các mômen động lượng, $L = K + N$ tách không gian này thành các giá trị $\ell = 0, 1, \ldots, 2j = n - 1$, mỗi giá trị một lần, và $\sum_{\ell < n} (2\ell + 1) = n^2$.
:::

::: solution exr:schr-compute-radial
Với $h = 0.01$ và $R = 200$, các giá trị ứng với $\ell \le 2$ và $n \le 4$ có trong bảng của @sec:schr-computing. Các giá trị khác là:

| $\ell$ | $n$ | giá trị tính được | sai số |
| --- | --- | --- | --- |
| $1$ | $5$ | $-0.0099999938$ | $6 \cdot 10^{-9}$ |
| $2$ | $5$ | $-0.0099999951$ | $5 \cdot 10^{-9}$ |
| $2$ | $6$ | $-0.0069385999$ | $5.8 \cdot 10^{-6}$ |
| $3$ | $4$ | $-0.0156250002$ | $-2 \cdot 10^{-10}$ |
| $3$ | $5$ | $-0.0099999982$ | $2 \cdot 10^{-9}$ |
| $3$ | $6$ | $-0.0069413306$ | $3.1 \cdot 10^{-6}$ |
| $3$ | $7$ | $-0.0049424733$ | $1.6 \cdot 10^{-4}$ |

Giá trị ứng với $\ell = 0$, $n = 1$ lệch $1.6 \cdot 10^{-6}$, đó là sai số $h^2/64$ của tỉ sai phân. Các giá trị ứng với $n = 6$ và $7$ quá cao vì bức tường: $r^n e^{-r/(2n)}$ lớn nhất tại $r = 2n^2$, và tại $r = 200$ nó vẫn còn khoảng $1\%$ giá trị lớn nhất của nó khi $n = 6$ và $10\%$ khi $n = 7$. Với $R = 300$, sai số ứng với $n = 7$ giảm xuống $1.3 \cdot 10^{-7}$, và với $R = 400$ xuống $2 \cdot 10^{-10}$.
:::

::: solution exr:schr-lean-hermite
```lean
import Mathlib

open Polynomial

theorem hermite_three : hermite 3 = X ^ 3 - 3 * X := by
  rw [hermite_succ, hermite_succ, hermite_one]
  simp only [derivative_sub, derivative_mul, derivative_X, derivative_one]
  ring
```

Lệnh `hermite_succ` khai triển `hermite 3` hai lần, xuống tới `hermite 1 = X`, các bổ đề `derivative` tính các đạo hàm trên đường đi, và `ring` gom các số hạng. Tính bằng tay, $He_1 = x$, $He_2 = x^2 - 1$ và $He_3 = x(x^2 - 1) - 2x = x^3 - 3x$. Khi đó $2^{3/2} He_3(\sqrt 2 \, x) = 2^{3/2} (2\sqrt 2 \, x^3 - 3\sqrt 2 \, x) = 8x^3 - 12x = H_3(x)$.

Mã này đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
