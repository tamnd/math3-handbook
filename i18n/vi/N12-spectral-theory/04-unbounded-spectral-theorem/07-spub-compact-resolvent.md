---
title: "Giải thức compact"
source: content/N12-spectral-theory/04-unbounded-spectral-theorem/07-spub-compact-resolvent.md
source_hash: "c646cbbc"
translator: agent
reviewed_by: ""
---

Dao động tử của @prop:spub-oscillator xử sự như một ma trận, với một cơ sở trực chuẩn gồm các vectơ riêng và các trị riêng dần ra vô cùng. Mục này đặc trưng các toán tử như vậy bằng giải thức của chúng, cách thông thường để chứng minh rằng một toán tử vi phân trên một miền bị chặn có một cơ sở gồm các hàm riêng.

::: definition def:spub-compact-resolvent (Giải thức compact)
Một toán tử tự liên hợp $A$ có **giải thức compact** nếu $R(z) = (z - A)^{-1}$ là compact với một $z \in \rho(A)$ nào đó.
:::

Khi đó $R(w)$ compact với mọi $w \in \rho(A)$, vì đồng nhất thức giải thức $R(z) - R(w) = (w - z) R(z) R(w)$ cho $R(w) = R(z) ( I - (w - z) R(w) )$.

::: theorem thm:spub-compact-resolvent (Giải thức compact và các vectơ riêng)
Cho $A$ tự liên hợp trong một không gian Hilbert vô hạn chiều $\mathcal{H}$. Các điều sau tương đương.

1. $A$ có giải thức compact.
2. $\mathcal{H}$ có một dãy trực chuẩn đầy đủ $(e_n)$ với $A e_n = \lambda_n e_n$, trong đó mỗi trị riêng có bội hữu hạn và $|\lambda_n| \to \infty$.

Khi đó $\sigma(A) = \{ \lambda_n : n \ge 1 \}$, mọi điểm của phổ là một trị riêng, và $f(A) u = \sum_n f(\lambda_n) \langle e_n, u \rangle e_n$ với mọi hàm Borel $f$, với $D(f(A)) = \{ u : \sum_n |f(\lambda_n)|^2 |\langle e_n, u \rangle|^2 < \infty \}$.
:::

::: proof
*1 suy ra 2.* Cho $k(\lambda) = (1 + \lambda^2)^{-1}$ và $K = k(A) = R(i) R(-i)$, theo phần 3 của @prop:spub-integral và công thức $R(z) = \int (z - \lambda)^{-1} \, dE$ trong phép chứng minh của @prop:spub-commuting-resolvents. $K$ compact và tự liên hợp, và nó là đơn ánh: $\lVert K x \rVert^2 = \int k^2 \, d\mu_x$ chỉ triệt tiêu nếu $\mu_x = 0$. Theo @thm:cst-spectral, $\mathcal{H}$ là tổng trực giao của các không gian riêng $\ker(K - \kappa)$, $\kappa \ne 0$, mỗi không gian hữu hạn chiều, và các trị riêng $\kappa$ dần tới $0$. Với $\kappa \in (0, 1]$ cho $\beta = (\kappa^{-1} - 1)^{1/2}$. Lập luận ở phần 2 của @prop:spub-spectrum-support, áp dụng cho $K - \kappa = \int (k - \kappa) \, dE$, cho thấy $\ker(K - \kappa)$ là ảnh của $E(k^{-1}(\kappa)) = E(\{ \beta, -\beta \})$, và ảnh này là $\ker(A - \beta) \oplus \ker(A + \beta)$ theo phần 2 của @prop:spub-spectrum-support. Các cơ sở trực chuẩn của các không gian riêng hữu hạn chiều này của $A$ cùng nhau tạo thành một dãy trực chuẩn đầy đủ gồm các vectơ riêng. Mỗi trị riêng $\pm \beta$ có bội hữu hạn, và vì $\kappa \to 0$ và mỗi $\kappa$ xuất hiện với hữu hạn $n$, $|\lambda_n| \to \infty$.

*2 suy ra 1.* Cho $U u = (\langle e_n, u \rangle)_n$, một ánh xạ unita lên $\ell^2$, và $M$ là phép nhân với $\lambda_n$ trên miền xác định tối đại của nó. Với $u \in D(A)$, $\langle e_n, A u \rangle = \langle A e_n, u \rangle = \lambda_n \langle e_n, u \rangle$, nên $A \subset U^{-1} M U$. Cả hai đều tự liên hợp, nên chúng bằng nhau: $(U^{-1} M U)^* = U^{-1} M U \subset A^* = A$. Theo @ex:spub-diagonal và @eq:spub-unitary-invariance, $f(A) u = \sum_n f(\lambda_n) \langle e_n, u \rangle e_n$, như đã khẳng định. Nói riêng, $R(i) u = \sum_n (i - \lambda_n)^{-1} \langle e_n, u \rangle e_n$. Với $\varepsilon > 0$ chỉ có hữu hạn $n$ có $|i - \lambda_n|^{-1} \ge \varepsilon$, nên các tổng riêng là các toán tử hạng hữu hạn hội tụ tới $R(i)$ theo chuẩn, và $R(i)$ compact.

Khẳng định về phổ suy ra từ @prop:spub-spectrum-support, vì giá của $\sum_n \delta_{\lambda_n}$ là tập đóng $\{ \lambda_n \}$.
:::

Theo định lý, dao động tử có giải thức compact, còn $-\Delta$ trên $\mathbb{R}^n$ thì không: phổ $[0, \infty)$ của nó không có trị riêng nào.

::: example ex:spub-dirichlet-interval (Toán tử Dirichlet trên một khoảng)
Cho $A_D$ là toán tử của @ex:sadj-dirichlet trên $L^2(0, 1)$. Công thức ở đó cho $A_D^{-1} f = \int_0^1 G(x, t) f(t) \, dt$ với hàm Green $G(x, t) = \min(x, t) (1 - \max(x, t))$. $G$ liên tục, nên $A_D^{-1}$ là một toán tử Hilbert-Schmidt (@thm:cst-hilbert-schmidt-kernel), compact theo @prop:cst-hs-compact, và $A_D$ có giải thức compact với $z = 0$. Một vectơ riêng giải $-u'' = \lambda u$ với $u(0) = u(1) = 0$, nên nó là một bội của $\sin k\pi x$ với $\lambda = (k\pi)^2$. Theo @thm:spub-compact-resolvent, các hàm $\sqrt 2 \sin k\pi x$, $k \ge 1$, tạo thành một dãy trực chuẩn đầy đủ, một phép chứng minh thứ hai cho tính đầy đủ của chuỗi sin.
:::

::: example ex:spub-periodic (Toán tử tuần hoàn)
Cho $P_0 = -i \frac{d}{dx}$ với $u(1) = u(0)$, toán tử $A_\theta$ của @ex:sadj-momentum-theta với $\theta = 0$. Giải $i u' + z u = f$ với $u(1) = u(0)$ bằng phương pháp biến thiên hằng số cho, với $z \notin 2\pi \mathbb{Z}$,
$$ R(z) f(x) = -i \int_0^1 e^{iz(x - t)} \Big( \frac{e^{iz}}{1 - e^{iz}} + \chi_{\{ t < x \}} \Big) f(t) \, dt , $$
một toán tử tích phân với nhân bị chặn, do đó compact. Các vectơ riêng giải $-i u' = \lambda u$ với $u(1) = u(0)$, nên chúng là $e^{2\pi i k x}$ với $\lambda = 2\pi k$, $k \in \mathbb{Z}$, và chúng tạo thành một hệ trực chuẩn đầy đủ. Khi đó $-\Delta_{\mathrm{per}} = P_0^2 = \int \lambda^2 \, dE_{P_0}$ là toán tử tuần hoàn $-u''$, với $u$ và $u'$ tuần hoàn, tức là đối của toán tử Laplace tuần hoàn $\Delta_{\mathrm{per}}$. Nó có các trị riêng $4\pi^2 k^2$, với bội $2$ khi $k \ge 1$ và các vectơ riêng $e^{\pm 2\pi i k x}$, và nó có giải thức compact theo định lý.
:::

Cùng lập luận đó áp dụng cho mọi toán tử Sturm-Liouville chính quy trên một khoảng compact với các điều kiện biên tách rời hoặc tuần hoàn. Giải thức của nó là một toán tử tích phân với nhân liên tục, nên nó có một cơ sở trực chuẩn gồm các hàm riêng.

::: example ex:spub-heat-interval (Toán tử nhiệt trên một khoảng)
Trên $L^2(0, \pi)$, phép đổi tỉ lệ $x \mapsto x/\pi$ biến @ex:spub-dirichlet-interval thành toán tử Dirichlet $A$ với các trị riêng $k^2$ và các vectơ riêng $\sqrt{2/\pi} \sin kx$. Theo @thm:spub-compact-resolvent, với $t > 0$,
$$ e^{-tA} u(x) = \int_0^\pi p_t(x, y) u(y) \, dy , \qquad p_t(x, y) = \frac{2}{\pi} \sum_{k \ge 1} e^{-k^2 t} \sin kx \sin ky . $$
Chuỗi hội tụ đều, vì $\sum e^{-k^2 t} < \infty$, nên có thể đưa tổng ra ngoài tích phân. Với $u = 1$, $\langle \sin kx, 1 \rangle = (1 - (-1)^k)/k$, và $e^{-tA} 1 = \frac{4}{\pi} \sum_{k \text{ lẻ}} k^{-1} e^{-k^2 t} \sin kx$. Tại $t = 0$ đây là chuỗi Fourier sin của hằng số $1$, hội tụ trong $L^2$ nhưng không đều. Với $t$ lớn, số hạng đầu $\frac{4}{\pi} e^{-t} \sin x$ trội hơn các số hạng khác. Tổng quát, $\lVert e^{-tA} \rVert = e^{-t}$, giá trị tại trị riêng thấp nhất.
:::

::: pitfall
Các trị riêng rời rạc là không đủ. Toán tử $A \oplus A \oplus \cdots$ trên $\ell^2(\mathcal{H})$, với $A$ có giải thức compact, có cùng các trị riêng như $A$, mỗi trị riêng có bội vô hạn, và giải thức của nó không compact. Và cần có $|\lambda_n| \to \infty$: phép nhân với $1/n$ trên $\ell^2$ có các trị riêng đơn, nhưng giải thức của nó tại $i$ không compact, vì $(i - 1/n)^{-1} \to -i \ne 0$.
:::

::: check chk:spub-compact-resolvent
1. Chứng minh rằng một toán tử tự liên hợp bị chặn trên một không gian vô hạn chiều không bao giờ có giải thức compact.
2. Với toán tử tuần hoàn, tìm $e^{t \Delta_{\mathrm{per}}} u$ và giới hạn của nó khi $t \to \infty$.
:::
