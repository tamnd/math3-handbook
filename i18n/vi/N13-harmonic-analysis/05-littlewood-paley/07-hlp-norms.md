---
title: "Đọc các chuẩn từ các mảnh"
source: content/N13-harmonic-analysis/05-littlewood-paley/07-hlp-norms.md
source_hash: "d68e1bf0"
translator: agent
reviewed_by: ""
---

Một hàm có các tần số không quá $R$ không thể thay đổi nhiều trên một khoảng cách $\frac1R$. Vậy các đạo hàm của nó được kiểm soát bởi chính hàm đó, và cận trên đúng của nó được kiểm soát bởi độ lớn trung bình của nó. Biến đổi của $f \in L^p(\mathbb{R}^n)$ là một phân bố ôn hòa (@def:tdis-fourier). Nó có giá trong hình cầu $|\xi| \le R$ nếu $\hat f(\varphi) = 0$ với mỗi hàm Schwartz $\varphi$ bằng $0$ trên một hình cầu lớn hơn $|\xi| < R + \delta$.

::: proposition prop:hlp-bernstein (Bất đẳng thức Bernstein) {lean="none: planned for p = 2; Mathlib has no Bernstein inequality for band-limited functions"}
Cho $1 \le p \le q \le \infty$, $R > 0$ và $f \in L^p(\mathbb{R}^n)$, và cho $\hat f$ có giá trong $|\xi| \le R$. Khi đó $f$ bằng một hàm trơn hầu khắp nơi, và với mỗi đa chỉ số $\beta$
$$ \lVert f \rVert_q \le C R^{n (\frac1p - \frac1q)} \lVert f \rVert_p , \qquad \lVert \partial^\beta f \rVert_p \le C_\beta R^{|\beta|} \lVert f \rVert_p , $$ {#eq:hlp-bernstein}
ở đó $C$ chỉ phụ thuộc vào $n$, và $C_\beta$ chỉ phụ thuộc vào $n$ và $\beta$.
:::

Đây là **bất đẳng thức Bernstein cho hàm có băng tần giới hạn**. Một hàm có băng tần giới hạn không thay đổi nếu ta lấy tích chập của nó với một nhân có ký hiệu bằng $1$ trên băng tần. Khi đó đạo hàm được chuyển sang nhân.

::: proof
Đặt $t = \frac{1}{2R}$. Ký hiệu $\hat\Phi(t \xi)$ bằng $1$ với $|\xi| \le 2R$. Theo phần 3 của @prop:tdis-rules biến đổi của $f - f * \Phi_t$ là $(1 - \hat\Phi(t\xi)) \hat f$. Với một hàm Schwartz $\varphi$ tích $(1 - \hat\Phi(t \xi)) \varphi$ bằng $0$ với $|\xi| < 2R$, nên biến đổi này bằng $0$, và $f = f * \Phi_t$ hầu khắp nơi. Vế phải là hàm trơn.

Đặt $\frac1r = 1 - \frac1p + \frac1q$. Theo @cor:hip-young $\lVert f * \Phi_t \rVert_q \le \lVert \Phi_t \rVert_r \lVert f \rVert_p$, và $\lVert \Phi_t \rVert_r = t^{-n(1 - 1/r)} \lVert \Phi \rVert_r = (2R)^{n(1/p - 1/q)} \lVert \Phi \rVert_r$. Các chuẩn $\lVert \Phi \rVert_r$ không quá $\lVert \Phi \rVert_1 + \lVert \Phi \rVert_\infty$. Với các đạo hàm, $\partial^\beta (f * \Phi_t) = f * \partial^\beta \Phi_t$ và $\lVert \partial^\beta \Phi_t \rVert_1 = (2R)^{|\beta|} \lVert \partial^\beta \Phi \rVert_1$.
:::

Mệnh đề áp dụng được cho $\Delta_j f$ và $\Delta_{<j} f$ với $R = 2^{j+1}$ và $R = 2^j$. Vậy với mảnh $\Delta_j f$ một đạo hàm cấp $1$ tốn nhiều nhất một thừa số $C 2^j$. Với $0 < \gamma < 1$ đặt
$$ [f]_\gamma = \sup_{x \ne y} \frac{|f(x) - f(y)|}{|x - y|^\gamma} , $$ {#eq:hlp-holder-seminorm}
và gọi $C^{0,\gamma}$ là không gian các hàm bị chặn có $[f]_\gamma < \infty$, với chuẩn $\lVert f \rVert_\infty + [f]_\gamma$.

::: theorem thm:hlp-holder (Các chuẩn Sobolev và Hölder từ các mảnh) {lean="none: new; Mathlib has Hölder functions but no Littlewood-Paley decomposition"}
1. Cho $s \ge 0$. Có $C$ chỉ phụ thuộc vào $s$ sao cho với $f \in L^2(\mathbb{R}^n)$
$$ \frac1C \lVert f \rVert_{H^s}^2 \le \lVert \Delta_{<0} f \rVert_2^2 + \sum_{j \ge 0} 2^{2js} \lVert \Delta_j f \rVert_2^2 \le C \lVert f \rVert_{H^s}^2 , $$ {#eq:hlp-sobolev-pieces}
ở đó các giá trị có thể là $\infty$.
2. Cho $0 < \gamma < 1$. Có $C$ chỉ phụ thuộc vào $n$ và $\gamma$ với các tính chất sau. Nếu $f \in C^{0,\gamma}$, thì $\lVert \Delta_j f \rVert_\infty \le C \, 2^{-j\gamma} [f]_\gamma$ với mọi $j \in \mathbb{Z}$. Nếu $f \in L^\infty(\mathbb{R}^n)$ và $B = \sup_{j \ge 0} 2^{j\gamma} \lVert \Delta_j f \rVert_\infty < \infty$, thì $f$ bằng hầu khắp nơi một hàm liên tục trong $C^{0,\gamma}$ với $[f]_\gamma \le C (\lVert f \rVert_\infty + B)$.
:::

Phần 1 là định lý Plancherel. Với chiều đảo trong phần 2 ta tách tổng của các mảnh tại $2^j \approx \frac{1}{|x - y|}$: các mảnh chậm thay đổi ít giữa $x$ và $y$, và các mảnh nhanh thì nhỏ.

::: proof
*Phần 1.* Tại mỗi $\xi$ có nhiều nhất hai trong các ký hiệu $\hat\Phi(2\xi)$ và $\hat\psi(2^{-j}\xi)$, $j \ge 0$, khác $0$, và tổng của chúng là $1$. Vậy tổng các bình phương của chúng nằm giữa $\frac12$ và $1$. Ở nơi $\hat\psi(2^{-j}\xi) \ne 0$ với $j \ge 0$, ta có $2^{j-1} < |\xi| < 2^{j+1}$ và $\frac14 2^{2j} \le 1 + |\xi|^2 \le 5 \cdot 2^{2j}$. Ở nơi $\hat\Phi(2\xi) \ne 0$, ta có $1 \le 1 + |\xi|^2 \le 2$. Vậy $(1 + |\xi|^2)^s$ và các thừa số $2^{2js}$ và $1$ khác nhau nhiều nhất một thừa số $5^s$. Nhân với $|\hat f(\xi)|^2$ rồi lấy tích phân.

*Phần 2, các mảnh của $f \in C^{0,\gamma}$.* Vì $\int \psi \, dx = 0$, với mỗi $x$
$$ |\Delta_j f(x)| = \Big| \int \psi_{2^{-j}}(y) \big( f(x - y) - f(x) \big) \, dy \Big| \le [f]_\gamma \int |y|^\gamma |\psi_{2^{-j}}(y)| \, dy = 2^{-j\gamma} [f]_\gamma \int |y|^\gamma |\psi(y)| \, dy . $$ {#eq:hlp-holder-pieces}

*Phần 2, chiều đảo.* Vì $\gamma > 0$, tổng $\Delta_{<0} f + \sum_{j \ge 0} \Delta_j f$ của các hàm liên tục hội tụ đều. Giới hạn của nó liên tục, và theo @prop:hlp-decomposition giới hạn này là $f$ hầu khắp nơi. Ta lại gọi giới hạn là $f$. Cho $0 < |x - y| < 1$. Theo @prop:hlp-bernstein và định lý giá trị trung bình
$$ |\Delta_j f(x) - \Delta_j f(y)| \le C \min \big( 2^j |x - y|, \, 1 \big) \, 2^{-j\gamma} B \qquad (j \ge 0) , $$
và $|\Delta_{<0} f(x) - \Delta_{<0} f(y)| \le C |x - y| \lVert f \rVert_\infty$. Ta lấy tổng cận thứ nhất trên $2^j \le \frac{1}{|x - y|}$ và cận thứ hai trên các $j$ còn lại. Cả hai là chuỗi hình học, chuỗi thứ nhất vì $\gamma < 1$ và chuỗi thứ hai vì $\gamma > 0$, và
$$ |f(x) - f(y)| \le C |x - y| \lVert f \rVert_\infty + CB |x - y| \! \sum_{2^j \le 1/|x - y|} \! 2^{j(1 - \gamma)} + CB \! \sum_{2^j > 1/|x - y|} \! 2^{-j\gamma} \le C' |x - y|^\gamma (\lVert f \rVert_\infty + B) . $$ {#eq:hlp-holder-sum}
Với $|x - y| \ge 1$ ta có $|f(x) - f(y)| \le 2 \lVert f \rVert_\infty \le 2 |x - y|^\gamma \lVert f \rVert_\infty$.
:::

Với $\gamma = 1$ chiều đảo sai. Hàm $f = \sum_{j \ge 1} 2^{-j} \cos(2\pi 2^j x)$ có $\Delta_j f = 2^{-j} \cos(2\pi 2^j x)$. Nếu nó là Lipschitz, $f'$ sẽ bị chặn, nhưng mọi hệ số Fourier của đạo hàm này tại $\pm 2^j$ có môđun $\pi$. Điều này mâu thuẫn với công thức Parseval.

::: pitfall
Các số $\lVert \Delta_j f \rVert_\infty$ với $j \ge 0$ không thấy các tần số thấp. Với $f(x) = \cos \frac{\pi x}{4}$, có tần số $\frac18$, chúng đều bằng $0$, nhưng $[f]_\gamma > 0$. Vậy cận của $[f]_\gamma$ có một số hạng cho các tần số thấp, ở đây là $\lVert f \rVert_\infty$.
:::

::: example ex:hlp-root (Các mảnh của một điểm lùi)
Cho $n = 1$ và $a(x) = |x|^{1/2}$. Khi đó $a(2^{-j} x) = 2^{-j/2} a(x)$, nên
$$ a * \psi_{2^{-j}}(x) = 2^{-j/2} F(2^j x) , \qquad F(x) = \int |x - y|^{1/2} \psi(y) \, dy . $$ {#eq:hlp-root}
Vì $\hat\psi = 0$ ở gần $0$, $\int y^m \psi(y) \, dy = 0$ với mọi $m \ge 0$. Với $|x|$ lớn ta thay $|x - y|^{1/2}$ trên $|y| \le \frac12 |x|$ bởi đa thức Taylor bậc $m$ của nó theo $y$, với sai số không quá $C |x|^{-m - 1/2} |y|^{m+1}$. Vậy $F$ giảm nhanh hơn mỗi lũy thừa của $|x|$.

Cho $f = a \chi$ với một hàm trơn $\chi$ có giá compact và $\chi = 1$ trên $[-1, 1]$. Với $|x| \le \frac12$ các hàm $\Delta_j f$ và $a * \psi_{2^{-j}}$ chỉ khác nhau một tích phân trên $|y| \ge \frac12$, và tích phân này không quá $C_m 2^{-jm}$ với mỗi $m$. Với $|x| > \frac12$ hàm $f$ trơn ở gần $x$, và công thức Taylor cho $|\Delta_j f(x)| \le C_m 2^{-jm} (1 + |x|)^{-m}$ với $j \ge 0$. Vậy
$$ \lVert \Delta_j f \rVert_\infty = 2^{-j/2} \lVert F \rVert_\infty + O(2^{-jm}) , \qquad \lVert \Delta_j f \rVert_2 = 2^{-j} \lVert F \rVert_2 + O(2^{-jm}) . $$ {#eq:hlp-root-sizes}
Với hàm $\psi$ của ta chương trình tìm được $\lVert F \rVert_\infty = 0.1081$. Theo @thm:hlp-holder $f$ thuộc $C^{0,\gamma}$ khi và chỉ khi $\gamma \le \frac12$, và thuộc $H^s$ khi và chỉ khi $s < 1$. Trong $L^2$ mảnh nhỏ hơn theo thừa số $2^{-j/2}$, vì nó chỉ lớn trên một khoảng có độ dài khoảng $2^{-j}$.
:::

Các hàm có chu kỳ $1$ trong @fig:hlp-slopes cho thấy cùng hệ số góc đó cho một điểm lùi, và hai hệ số góc khác cho một điểm gãy và một bước nhảy.

::: figure fig:hlp-slopes {fig=n13-hlp-slopes width=0.8}
Các số $\log_2 \lVert \Delta_j f \rVert_\infty$ của các hàm $|\sin \pi x|^{1/2}$, $|\sin \pi x|$ và $\operatorname{sgn} \sin 2\pi x$ có chu kỳ $1$. Từ $j = 2$ trở đi, các điểm nằm gần các đường thẳng có hệ số góc $-\frac12$, $-1$ và $0$.
:::

::: corollary cor:hlp-embeddings (Hai phép nhúng) {lean="none: new; Mathlib has no Sobolev spaces of real order with these embeddings"}
1. Cho $\frac n2 < s < \frac n2 + 1$ và $f \in H^s(\mathbb{R}^n)$. Khi đó $f \in C^{0,\gamma}$ với $\gamma = s - \frac n2$, sau khi thay đổi trên một tập có độ đo không, và $\lVert f \rVert_\infty + [f]_\gamma \le C \lVert f \rVert_{H^s}$.
2. Cho $f \in C^{0,\gamma}$ với $0 < \gamma < 1$ bằng $0$ ở ngoài một hình cầu. Khi đó $f \in H^s(\mathbb{R}^n)$ với $0 \le s < \gamma$.
:::

::: proof
*Phần 1.* Theo @prop:hlp-bernstein với $p = 2$ và $q = \infty$, và theo @eq:hlp-sobolev-pieces, $\lVert \Delta_j f \rVert_\infty \le C 2^{jn/2} \lVert \Delta_j f \rVert_2 \le C' 2^{-j\gamma} \lVert f \rVert_{H^s}$ với $j \ge 0$. Tương tự $\lVert \Delta_{<0} f \rVert_\infty \le C \lVert f \rVert_2$. Tổng của các cận này hữu hạn, nên $f \in L^\infty$. Bây giờ dùng phần 2 của @thm:hlp-holder.

*Phần 2.* Cho $f = 0$ với $|x| \ge \rho$, ở đó $\rho \ge 1$, và cho $j \ge 0$. Với $|x| \le 2\rho$ ta có $|\Delta_j f(x)| \le C 2^{-j\gamma}$. Với $|x| > 2\rho$ và $|y| < \rho$ ta có $|x - y| \ge \frac12 |x|$ và $|\psi_{2^{-j}}(x - y)| \le C 2^{jn} (2^j |x|)^{-n-1}$, nên $|\Delta_j f(x)| \le C_f 2^{-j} |x|^{-n-1}$. Do đó $\lVert \Delta_j f \rVert_2 \le C_f 2^{-j\gamma}$, và tổng trong @eq:hlp-sobolev-pieces hội tụ với $s < \gamma$.
:::

::: check chk:hlp-norms
1. @eq:hlp-bernstein nói gì về $f(x) = e^{2\pi i R x}$ với $q = p = \infty$ và $\beta = 1$?
2. Với những $s$ nào thì một hàm có giá compact, có một bước nhảy và không có điểm kỳ dị nào khác thuộc $H^s(\mathbb{R})$?
3. Vì sao với chứng minh này ta không thể lấy $s = \gamma$ trong phần 2 của hệ quả?
:::
