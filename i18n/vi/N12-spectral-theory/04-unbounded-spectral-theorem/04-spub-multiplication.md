---
title: "Phép tính hàm và dạng nhân"
source: content/N12-spectral-theory/04-unbounded-spectral-theorem/04-spub-multiplication.md
source_hash: "edd7833a"
translator: agent
reviewed_by: ""
---

::: definition def:spub-functional-calculus (Phép tính hàm)
Cho $A$ tự liên hợp với độ đo giá trị phép chiếu $E$. Với một hàm Borel $f \colon \mathbb{R} \to \mathbb{C}$, cho $f(A) = \int f \, dE$ trên $D(f(A)) = \{ x : \int |f|^2 \, d\mu_x < \infty \}$. Ánh xạ $f \mapsto f(A)$ là **phép tính hàm của toán tử tự liên hợp**.
:::

Theo @prop:spub-integral, $f(A)$ đóng và chuẩn tắc với $f(A)^* = \overline f(A)$, và tự liên hợp khi $f$ thực. Với $f$ bị chặn, nó bị chặn, và các quy tắc của @thm:spbd-borel-calculus đúng với cùng các phép chứng minh: $f \mapsto f(A)$ là một $*$-ánh xạ nhân tính, và các giới hạn từng điểm bị chặn cho các giới hạn mạnh. Với $f(\lambda) = \lambda$, ta được $A$ theo @thm:spub-spectral. Theo phần 4 của @prop:spub-integral và quy nạp, $A^k = \int \lambda^k \, dE$ trên $D(A^k) = \{ x : \int \lambda^{2k} \, d\mu_x < \infty \}$, nên $p(A) = \int p \, dE$ với mỗi đa thức $p$. Hơn nữa, $f(A) = g(A)$ khi $f = g$ bên ngoài một tập $N$ với $E(N) = 0$.

Phép tính này bất biến qua các ánh xạ unita $U \colon \mathcal{H} \to \mathcal{K}$: $\Omega \mapsto U E(\Omega) U^{-1}$ là một độ đo giá trị phép chiếu mà tích phân của $\lambda$ theo nó là $U A U^{-1}$, nên theo tính duy nhất nó là độ đo của $U A U^{-1}$, và
$$ f(U A U^{-1}) = U f(A) U^{-1} . $$ {#eq:spub-unitary-invariance}

::: example ex:spub-multiplication-pvm (Hàm của một toán tử nhân)
Cho $(X, \mu)$ là một không gian độ đo $\sigma$-hữu hạn và $g$ là một hàm thực đo được trên $X$. Khi đó $M_g$ tự liên hợp (@ex:sadj-multiplication-adjoint), và $E_{M_g}(\Omega) = M_{\chi_\Omega \circ g}$ và $f(M_g) = M_{f \circ g}$ với mọi hàm Borel $f$, trên miền xác định tối đại. Thật vậy, $G(\Omega) = M_{\chi_\Omega \circ g}$ là một độ đo giá trị phép chiếu, theo định lý hội tụ bị trội trong $L^2(X, \mu)$, và $\int f \, dG = M_{f \circ g}$ với $f$ đơn giản, do đó với $f$ bị chặn nhờ các giới hạn đều. Độ đo phổ của $u$ là $\mu^G_u(\Omega) = \int_{g^{-1}(\Omega)} |u|^2 \, d\mu$, nên $\int |f|^2 \, d\mu^G_u = \int |f \circ g|^2 |u|^2 \, d\mu$, và miền xác định của $\int f \, dG$ là miền xác định tối đại của $M_{f \circ g}$. Trên đó, các hàm cắt cụt $(f_n \circ g) u$ dần tới $(f \circ g) u$ trong $L^2$ theo định lý hội tụ bị trội. Với $f(\lambda) = \lambda$, điều này cho $\int \lambda \, dG = M_g$, nên $G = E_{M_g}$ theo tính duy nhất.
:::

Cùng với @eq:spub-unitary-invariance, đây là phép tính của @sec:spub-opening: theo @eq:spub-laplacian-line, $f(-\frac{d^2}{dx^2}) = \mathcal{F}^{-1} M_{f(4\pi^2 \xi^2)} \mathcal{F}$ với mọi hàm Borel $f$. Điều tương tự đúng với động lượng.

::: example ex:spub-momentum (Các phép chiếu phổ của động lượng)
Cho $P = -i \frac{d}{dx}$ trên $H^1(\mathbb{R})$. Theo @sec:sadj-examples, $P = \mathcal{F}^{-1} M_{2\pi\xi} \mathcal{F}$, nên $E_P(\Omega) = \mathcal{F}^{-1} M_{\chi_\Omega(2\pi\xi)} \mathcal{F}$ và $f(P) = \mathcal{F}^{-1} M_{f(2\pi\xi)} \mathcal{F}$. Phép chiếu $\chi_{(-\infty, 0)}(P)$ giữ lại các tần số âm: ảnh của nó là tập các $u \in L^2(\mathbb{R})$ với $\hat u = 0$ trên $(0, \infty)$. Chẳng hạn $v(x) = (1 + i x)^{-1}$ có $\hat v(\xi) = 2\pi e^{2\pi\xi} \chi_{(-\infty, 0)}(\xi)$, vì $\int_{-\infty}^0 2\pi e^{2\pi \xi (1 + i x)} \, d\xi = (1 + i x)^{-1}$. Vậy $\chi_{(-\infty, 0)}(P) v = v$, và $\chi_{(-\infty, 0)}(P) \overline v = 0$. $|P|$ là nhân tử $2\pi |\xi|$ và $\operatorname{sgn}(P)$ là nhân tử $\operatorname{sgn} \xi$, unita vì $E_P(\{0\}) = 0$, và chúng cho phân tích cực $P = \operatorname{sgn}(P) \, |P|$, và $P^2 = |P|^2 = -\frac{d^2}{dx^2}$ trên $H^2(\mathbb{R})$.
:::

Theo cách này, mọi toán tử tự liên hợp trên một không gian khả li là một toán tử nhân. Phép chứng minh đưa điều đó về Chương 3 bằng hàm bị chặn $h(t) = t / \sqrt{1 + t^2}$, đưa $\mathbb{R}$ một đối một lên $(-1, 1)$, với nghịch đảo $s / \sqrt{1 - s^2}$. Cho $\tilde h \colon \mathbb{R} \to \mathbb{R}$ là nghịch đảo này trên $(-1, 1)$ và $0$ ở các chỗ khác, để $\tilde h \circ h$ là ánh xạ đồng nhất.

::: theorem thm:spub-multiplication-form (Dạng nhân)
Cho $\mathcal{H}$ khả li và $A$ tự liên hợp trong $\mathcal{H}$. Có một không gian độ đo hữu hạn $(X, \mu)$, một hàm thực đo được $g$ trên $X$ và một ánh xạ unita $W \colon L^2(X, \mu) \to \mathcal{H}$ sao cho $W^{-1} A W = M_g$ trên miền xác định tối đại $\{ u : g u \in L^2(X, \mu) \}$. Khi đó $W^{-1} f(A) W = M_{f \circ g}$ với mọi hàm Borel $f$.
:::

::: proof
$B = h(A)$ bị chặn và tự liên hợp, vì $h$ thực với $|h| < 1$. Theo @thm:spbd-multiplication-form, có một không gian độ đo hữu hạn $(X, \mu)$, một hàm thực đo được bị chặn $k$ và một ánh xạ unita $W$ với $W^{-1} B W = M_k$.

Ảnh $h_* E_A$ của @lem:spub-image là một độ đo giá trị phép chiếu có giá trong $[-1, 1]$, và $\int s \, d(h_* E_A)(s) = \int h \, dE_A = B$. Theo tính duy nhất trong @thm:spbd-spectral, $h_* E_A = E_B$. Vì $\tilde h \circ h$ là ánh xạ đồng nhất, @lem:spub-image cho $E_A = \tilde h_* E_B$ và $A = \int \lambda \, dE_A(\lambda) = \int \tilde h \, dE_B = \tilde h(B)$. Theo @ex:spub-multiplication-pvm và @eq:spub-unitary-invariance, $W^{-1} \tilde h(B) W = M_{\tilde h \circ k}$. Vậy $g = \tilde h \circ k$ thỏa yêu cầu. Khẳng định cuối suy ra từ @ex:spub-multiplication-pvm.
:::

Ở dạng nhân, $E(\Omega)$ trở thành phép nhân với $\chi_{g^{-1}(\Omega)}$, và độ đo phổ của $W u$ là ảnh của $|u|^2 \mu$ qua $g$. @fig:spub-multiplication cho thấy $-\frac{d^2}{dx^2}$, với $X = \mathbb{R}$, độ đo Lebesgue, $W = \mathcal{F}^{-1}$ và $g(\xi) = 4\pi^2 \xi^2$. Độ đo $\mu$ này không hữu hạn, điều mà @ex:spub-multiplication-pvm cho phép; phép chứng minh làm cho $\mu$ hữu hạn với cái giá là một $X$ kém tường minh hơn.

::: figure fig:spub-multiplication {fig=n12-spub-multiplication width=0.95}
Hai vế của $-\frac{d^2}{dx^2} = \mathcal{F}^{-1} M_{4\pi^2 \xi^2} \mathcal{F}$ với $u(x) = e^{-\pi x^2}$. (a) $u$ và $-u'' = (2\pi - 4\pi^2 x^2) e^{-\pi x^2}$ trong không gian vị trí. (b) $\hat u(\xi) = e^{-\pi \xi^2}$ và $4\pi^2 \xi^2 e^{-\pi \xi^2}$: toán tử chỉ làm phép nhân.
:::

::: proposition prop:spub-spectrum-support (Phổ và giá)
Cho $A$ tự liên hợp với độ đo giá trị phép chiếu $E$.

1. $\sigma(A)$ là giá của $E$. Nếu $W^{-1} A W = M_g$ như trong @thm:spub-multiplication-form, thì nó là miền giá trị cốt yếu của $g$.
2. $\lambda$ là một trị riêng của $A$ khi và chỉ khi $E(\{\lambda\}) \ne 0$, và $E(\{\lambda\})$ là phép chiếu trực giao lên $\ker(A - \lambda)$.
:::

::: proof
*Phần 2.* Theo phần 3 của @prop:spub-integral, $A - \lambda = \int (t - \lambda) \, dE(t)$, nên với $x \in D(A)$, $\lVert (A - \lambda) x \rVert^2 = \int (t - \lambda)^2 \, d\mu_x(t)$ theo @eq:spub-unbounded-norm. Nó triệt tiêu khi và chỉ khi $\mu_x$ tập trung trên $\{ \lambda \}$, tức là $\mu_x(\mathbb{R} \setminus \{\lambda\}) = \lVert x - E(\{\lambda\}) x \rVert^2 = 0$. Và mọi $x$ với $E(\{\lambda\}) x = x$ đều nằm trong $D(A)$, vì khi đó $\int t^2 \, d\mu_x = \lambda^2 \lVert x \rVert^2$.

*Phần 1, với $\mathcal{H}$ khả li.* Lấy $W$ và $g$ từ @thm:spub-multiplication-form. Theo @ex:spub-multiplication-pvm, $W^{-1} E((\lambda - \varepsilon, \lambda + \varepsilon)) W$ là phép nhân với hàm chỉ thị của $\{ |g - \lambda| < \varepsilon \}$, và nó bằng $0$ đúng khi tập này có $\mu$-độ đo không. Vậy $\lambda$ nằm ngoài giá của $E$ khi và chỉ khi nó nằm ngoài miền giá trị cốt yếu của $g$ (@def:ubd-essential-range). Theo @thm:ubd-multiplication-spectrum, miền giá trị cốt yếu của $g$ là $\sigma(M_g)$, và $\sigma(M_g) = \sigma(A)$ vì phép tương đương unita bảo toàn phổ.
:::

@exr:spub-spectrum-support chứng minh phần 1 với mọi $\mathcal{H}$, với $(\lambda - t)^{-1}$ như trong nhận xét sau @prop:spbd-support. Các loại phổ của @def:spbd-spectral-types được chuyển sang nguyên vẹn: $\mathcal{H}_{pp}$, $\mathcal{H}_{ac}$ và $\mathcal{H}_{sc}$ được định nghĩa bằng các độ đo phổ, và phép chứng minh của @thm:spbd-spectral-subspaces cho sự phân tích. Việc cả ba rút gọn $A$ cần một bước mới. Cho $P$ là phép chiếu lên một trong ba không gian con đó. Với $x$ trong ảnh của nó, $E(\Omega) x$ có độ đo phổ $\chi_\Omega \mu_x$, cùng loại với $\mu_x$. Vậy toán tử tự liên hợp bị chặn $E(\Omega)$ đưa ảnh của $P$ vào chính nó và giao hoán với $P$, và $R(i) = \int (i - t)^{-1} \, dE(t)$ cũng vậy. Với $x = R(i) y$ trong $D(A)$, $P x = R(i) P y \in D(A)$ và $(i - A) P x = P y = P (i - A) x$, nên $P A \subset A P$.

::: check chk:spub-multiplication
1. Với $P = -i \frac{d}{dx}$, mô tả $E_P([0, 2\pi])$ và $e^{i s P}$ dưới dạng các nhân tử Fourier, và tìm $(e^{i s P} u)(x)$ với $u \in L^2(\mathbb{R})$.
2. Cho $A$ tự liên hợp với $\sigma(A) = \{ 0 \}$. Chứng minh rằng $A = 0$.
:::
