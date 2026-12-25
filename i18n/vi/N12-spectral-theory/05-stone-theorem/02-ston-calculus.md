---
title: "Các hàm của một toán tử tự liên hợp"
source: content/N12-spectral-theory/05-stone-theorem/02-ston-calculus.md
source_hash: "4390e158"
translator: agent
reviewed_by: ""
---

Cho $A$ tự liên hợp với độ đo giá trị phép chiếu $E$ và các độ đo phổ $\mu_x$. Chương 4 định nghĩa $f(A) = \int f \, dE$ với mọi hàm Borel $f$ (@def:spub-functional-calculus) và chứng minh các quy tắc đại số của nó (@prop:spub-integral), mà với $f$ bị chặn là các quy tắc của @thm:spbd-borel-calculus. Mục này bổ sung khi nào $f(A)$ bị chặn, các hàm hợp với nhau như thế nào, và $f(A)$ có dáng điệu ra sao khi lấy giới hạn. Một tập $N$ với $E(N) = 0$ được gọi là có độ đo $E$ bằng không, và $\lVert f \rVert_{E, \infty}$, có thể bằng $\infty$, là số $C$ nhỏ nhất với $|f| \le C$ ngoài một tập có độ đo $E$ bằng không. Vì $E(\mathbb{R} \setminus \sigma(A)) = 0$ theo @prop:spub-spectrum-support, $\lVert f \rVert_{E, \infty} \le \sup_{\sigma(A)} |f|$.

::: proposition prop:ston-calculus-rules (Các quy tắc của phép tính hàm)
Cho $f$, $g$ và $f_n$ là các hàm Borel trên $\mathbb{R}$.

1. $f(A)$ bị chặn khi và chỉ khi $\lVert f \rVert_{E, \infty} < \infty$. Khi đó $D(f(A)) = \mathcal{H}$ và $\lVert f(A) \rVert = \lVert f \rVert_{E, \infty}$.
2. Nếu $f$ thực thì $f(A)$ tự liên hợp, độ đo giá trị phép chiếu của nó là $\Omega \mapsto E(f^{-1}(\Omega))$, và $g(f(A)) = (g \circ f)(A)$.
3. Nếu $f_n \to f$ theo từng điểm và $|f_n| \le F$ với một hàm Borel $F$, thì $f_n(A) x \to f(A) x$ với mọi $x \in D(F(A))$. Nói riêng, các giới hạn theo từng điểm bị chặn cho các giới hạn mạnh: nếu $\sup_n \sup_\lambda |f_n(\lambda)| < \infty$ thì $f_n(A) \to f(A)$ mạnh.
:::

::: proof
*Phần 1.* Nếu $|f| \le C$ ngoài một tập $N$ có độ đo $E$ bằng không, thì $\mu_x(N) = 0$ và $\int |f|^2 \, d\mu_x \le C^2 \lVert x \rVert^2$ với mọi $x$, nên $D(f(A)) = \mathcal{H}$ và $\lVert f(A) x \rVert \le C \lVert x \rVert$ theo @eq:spub-unbounded-norm. Đảo lại, cho $\lVert f(A) x \rVert \le C \lVert x \rVert$ trên $D(f(A))$, và giả sử $\{ |f| > C \}$ không có độ đo $E$ bằng không. Khi đó $\Omega_m = \{ C < |f| \le m \}$ với một $m$ nào đó cũng vậy. Với $x \ne 0$ trong ảnh của $E(\Omega_m)$, $\mu_x$ tập trung trên $\Omega_m$, nên $x \in D(f(A))$ và $\lVert f(A) x \rVert^2 = \int_{\Omega_m} |f|^2 \, d\mu_x > C^2 \mu_x(\Omega_m) = C^2 \lVert x \rVert^2$, mâu thuẫn. Vậy $|f| \le C$ ngoài một tập có độ đo $E$ bằng không, và hai cận cho chuẩn.

*Phần 2.* $f(A)$ tự liên hợp theo @prop:spub-integral. Lấy $\varphi = f$ trong @lem:spub-image. Khi đó $F = f_* E$, $F(\Omega) = E(f^{-1}(\Omega))$, là một độ đo giá trị phép chiếu trên $\mathbb{R}$ với $\int \lambda \, dF(\lambda) = \int f \, dE = f(A)$. Theo tính duy nhất trong @thm:spub-spectral, $F$ là độ đo của $f(A)$. Vậy $g(f(A)) = \int g \, dF = \int (g \circ f) \, dE = (g \circ f)(A)$, với cùng miền xác định, lại theo @lem:spub-image.

*Phần 3.* Ta cũng có $|f| \le F$, nên $x \in D(F(A))$ nằm trong $D(f_n(A))$ và $D(f(A))$. Theo phần 4 của @prop:spub-integral và @eq:spub-unbounded-norm, $\lVert f_n(A) x - f(A) x \rVert^2 = \int |f_n - f|^2 \, d\mu_x$, dần tới $0$ theo định lý hội tụ bị trội với cận $4 F^2$. Với các $f_n$ bị chặn đều, lấy $F$ là hằng.
:::

Phổ của $f(A)$ đọc được từ $f$ và $E$. Cho miền giá trị cốt yếu của $f$ theo $E$ là tập các $z \in \mathbb{C}$ với $E(\{ \lambda : |f(\lambda) - z| < \varepsilon \}) \ne 0$ với mọi $\varepsilon > 0$. Với $A = M_g$ trên $L^2(X, \mu)$, khi $E(\Omega) = M_{\chi_\Omega \circ g}$ (@ex:spub-multiplication-pvm), nó là miền giá trị cốt yếu của $f \circ g$ (@def:ubd-essential-range).

::: proposition prop:ston-spectral-mapping (Ánh xạ phổ)
Với mọi hàm Borel $f$, $\sigma(f(A))$ là miền giá trị cốt yếu của $f$ theo $E$. Nếu $f$ liên tục thì $\sigma(f(A))$ là bao đóng của $f(\sigma(A))$.
:::

Chứng minh là @exr:ston-spectral-mapping. Bao đóng là cần thiết: với $A = M_x$ trên $L^2(\mathbb{R})$ và $f = \arctan$, $f(\sigma(A)) = (-\frac\pi2, \frac\pi2)$, trong khi $\sigma(f(A)) = [-\frac\pi2, \frac\pi2]$.

## Các toán tử nhiệt và lược đồ Euler

Cho $A \ge 0$, tức là $\langle x, A x \rangle \ge 0$ trên $D(A)$, tương đương với $\sigma(A) \subset [0, \infty)$ (@exr:spub-positive). Với $t \ge 0$, $\lVert e^{-tA} \rVert \le 1$ theo phần 1. Lược đồ Euler ẩn cho $u' = -A u$ với bước $t/n$ thay $u$ bằng $(1 + \frac tn A)^{-1} u$; $n$ bước hội tụ tới $e^{-tA}$ theo chuẩn, với một sai số không phụ thuộc vào $t$ cũng như vào $A$.

::: proposition prop:ston-euler (Công thức Euler)
Cho $A \ge 0$. Khi đó $(1 + \frac tn A)^{-1}$ bị chặn với $t \ge 0$, và
$$ \sup_{t \ge 0} \lVert ( 1 + \tfrac tn A )^{-n} - e^{-tA} \rVert \le \delta_n = \sup_{s \ge 0} | ( 1 + \tfrac sn )^{-n} - e^{-s} | \to 0 . $$ {#eq:ston-euler}
:::

::: proof
Cho $r(\lambda) = (1 + \frac tn \lambda)^{-1}$ với $\lambda \ge 0$ và $r = 0$ trên $(-\infty, 0)$, tập này có độ đo $E$ bằng không. Khi đó $r(A)$ bị chặn theo phần 1, và theo phần 3 của @prop:spub-integral $(1 + \frac tn A) r(A) = ((1 + \frac tn \lambda) r)(A) = I$ và $r(A) (1 + \frac tn A) \subset I$. Vậy $r(A) = (1 + \frac tn A)^{-1}$, và phần 1 cho $\lVert r(A)^n - e^{-tA} \rVert \le \sup_{\lambda \ge 0} |r(\lambda)^n - e^{-t\lambda}| \le \delta_n$. Còn phải chứng minh $\delta_n \to 0$. Cho $\varepsilon > 0$ và $S = 1/\varepsilon$. Cả hai số hạng nằm trong $[0, (1 + s)^{-1}]$, vì $(1 + \frac sn)^n$ tăng theo $n$, nên nằm trong $[0, \varepsilon]$ với $s \ge S$. Với $s \le S$, $0 \le s - n \log(1 + \frac sn) \le \frac{s^2}{2n}$, từ $y - \frac{y^2}{2} \le \log(1 + y) \le y$ với $y \ge 0$, và $|e^{-a} - e^{-b}| \le |a - b|$ với $a, b \ge 0$. Vậy $\delta_n \le \max(\varepsilon, \frac{S^2}{2n})$, không vượt quá $\varepsilon$ khi $n$ lớn.
:::

@exr:ston-euler-rate làm mạnh điều này thành $\delta_n \le 1/n$.

::: example ex:ston-heat-contraction (Nửa nhóm nhiệt là một phép co)
Cho $H = -\Delta$ trên $H^2(\mathbb{R}^d)$ và $T(t) = e^{-tH}$ với $t \ge 0$, nhân tử $e^{-4\pi^2 t |\xi|^2}$ của @eq:ston-free-groups. Khi đó $T(t)$ là một phép co, $T(s) T(t) = T(s + t)$, $T(t) u \to u$ khi $t \to 0$ theo phần 3 của @prop:ston-calculus-rules, và $\lVert (1 - \frac tn \Delta)^{-n} - T(t) \rVert \le \delta_n$ với mọi $t \ge 0$. Trong số chiều $1$, một bước $(1 + 4\pi^2 h |\xi|^2)^{-1}$ với $h = t/n$ là biến đổi của nhân dương $(2 \sqrt h)^{-1} e^{-|x| / \sqrt h}$, và trong mọi số chiều nó là biến đổi của một nhân Bessel dương. Vậy mỗi bước giữ các hàm dương là dương, và giới hạn $T(t)$ cũng vậy.
:::

## Các nhân tử và lũy thừa phân số

Với $-\Delta$, phép tính hàm cho đúng các nhân tử Fourier của N8 trên $L^2$ chỉ phụ thuộc vào $|\xi|$ (@def:fpde-multiplier), và tính bị chặn có thể được quyết định bằng độ đo Lebesgue.

::: proposition prop:ston-multiplier (Các nhân tử của toán tử Laplace)
Cho $m$ là một hàm Borel trên $[0, \infty)$. Khi đó $m(-\Delta) = \mathcal{F}^{-1} M_{\tilde m} \mathcal{F}$ với $\tilde m(\xi) = m(4\pi^2 |\xi|^2)$, trên miền xác định $\{ u \in L^2(\mathbb{R}^n) : \tilde m \hat u \in L^2 \}$. Nó bị chặn khi và chỉ khi $m$ bị chặn ngoài một tập có độ đo Lebesgue không của $[0, \infty)$, và khi đó $m(-\Delta) = T_{\tilde m}$ với $\lVert m(-\Delta) \rVert = \operatorname{ess\,sup} |m|$.
:::

::: proof
Phát biểu thứ nhất là @eq:spub-laplacian-calculus với miền xác định lấy từ @ex:spub-multiplication-pvm. Theo @prop:spub-laplacian, $E(\Omega) = 0$ đúng khi tập $\{ \xi : 4\pi^2 |\xi|^2 \in \Omega \}$ có độ đo Lebesgue $0$. Trong tọa độ cực (@thm:cvar-polar) với $\lambda = 4\pi^2 r^2$, độ đo của nó bằng một hằng số nhân với $\int_{\Omega \cap (0, \infty)} \lambda^{n/2 - 1} \, d\lambda$, triệt tiêu đúng khi $\Omega \cap (0, \infty)$ là một tập có độ đo Lebesgue không. Vậy các tập có độ đo $E$ bằng không là các tập có độ đo Lebesgue không, $\lVert m \rVert_{E, \infty} = \operatorname{ess\,sup} |m|$, và phần 1 của @prop:ston-calculus-rules kết thúc chứng minh.
:::

Trên $L^p$ với $p \ne 2$, tính bị chặn là một câu hỏi khó, được xét trong N13. Với $A \ge 0$ và $0 < s < 1$, cho $A^s = f(A)$ với $f(\lambda) = \lambda^s$ trên $[0, \infty)$. Nó tự liên hợp và $A^s \ge 0$, và $D(A) \subset D(A^s)$ vì $\lambda^{2s} \le 1 + \lambda^2$. Phép thế $u = t\lambda$ và một lần tích phân từng phần cho, với $\lambda \ge 0$,
$$ \lambda^s = \frac{s}{\Gamma(1 - s)} \int_0^\infty (1 - e^{-t\lambda}) \, t^{-1-s} \, dt , $$ {#eq:ston-subordination}
vì $\int_0^\infty (1 - e^{-u}) u^{-1-s} \, du = \frac1s \int_0^\infty e^{-u} u^{-s} \, du = \Gamma(1 - s)/s$. Đây là công thức lệ thuộc (subordination): nó viết $A^s$ qua các toán tử nhiệt.

::: proposition prop:ston-fractional (Lũy thừa phân số)
Cho $A \ge 0$ và $0 < s < 1$. Với $x \in D(A)$,
$$ A^s x = \frac{s}{\Gamma(1 - s)} \int_0^\infty (x - e^{-tA} x) \, t^{-1-s} \, dt , $$ {#eq:ston-fractional}
trong đó tích phân hội tụ theo chuẩn. Với $A = -\Delta$ trên $L^2(\mathbb{R}^n)$, $(-\Delta)^s$ là nhân tử $(2\pi |\xi|)^{2s}$ với miền xác định $H^{2s}(\mathbb{R}^n)$ (@def:tdis-sobolev).
:::

Chứng minh là @exr:ston-fractional. @eq:ston-fractional chỉ cần các toán tử nhiệt, nên Chương 6 dùng nó cho toán tử Laplace Dirichlet của một miền, nơi không có phép biến đổi Fourier.

::: check chk:ston-calculus
1. Tìm $\sigma(e^{-A})$ và $\sigma(A^{1/2})$ với $A \ge 0$ có $\sigma(A) = [0, \infty)$.
2. Cho $A \ge 0$ và $a = \min \sigma(A)$. Dùng phần 1 của @prop:ston-calculus-rules để chứng minh rằng $\lVert e^{-A} \rVert = e^{-a}$.
:::
