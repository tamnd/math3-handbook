---
title: "Trung bình trên các mặt cầu"
source: content/N13-harmonic-analysis/10-oscillatory-integrals/09-hos-spherical.md
source_hash: "27e3d850"
translator: agent
reviewed_by: ""
---

## Một hàm cực đại trên các mặt cầu

Cho $S$ là mặt cầu đơn vị trong $\mathbb{R}^n$ với $n \ge 2$, và cho $f$ là một hàm Borel trên $\mathbb{R}^n$. Trung bình của $f$ trên mặt cầu có tâm $x$ và bán kính $r$ là
$$ A_r f(x) = \frac{1}{\sigma(S)} \int_S f(x - ru) \, d\sigma(u) , \qquad M_S f(x) = \sup_{r > 0} A_r |f|(x) . $$ {#eq:hos-spherical}
Hàm $M_S f$ là **hàm cực đại mặt cầu** của $f$. Theo tọa độ cực, trung bình trên một hình cầu là một trung bình của các trung bình trên các mặt cầu. Vậy $Mf \le M_S f$, và một cận của $M_S$ mạnh hơn.

Một mặt cầu là một tập có độ đo không. Vì vậy không rõ $M_S f$ có hữu hạn với $f \in L^p$ hay không, và nó có như nhau với các hàm bằng nhau hầu khắp nơi hay không. Với $p$ nhỏ nó không hữu hạn.

::: example ex:hos-spherical (Một hàm có các trung bình vô hạn)
Cho $f(x) = |x|^{1-n} \big( \log \frac{1}{|x|} \big)^{-1}$ khi $0 < |x| < \frac12$ và $f(x) = 0$ với các $x$ khác. Trong tọa độ cực
$$ \int f^p \, dx = \sigma(S) \int_0^{1/2} s^{(n-1)(1-p)} \Big( \log\frac1s \Big)^{-p} \, ds . $$
Với $p = \frac{n}{n-1}$ hàm dưới dấu tích phân là $\frac1s (\log\frac1s)^{-p}$, và tích phân hữu hạn. Vậy $f \in L^p$ với $1 \le p \le \frac{n}{n-1}$. Bây giờ cho $x \ne 0$. Mặt cầu có tâm $x$ và bán kính $|x|$ chứa điểm $0$ (@fig:hos-spherical). Nó là một mặt có số chiều $n - 1$, nên phần của nó có $|y| \le \varepsilon$ cho ít nhất
$$ c \int_0^\varepsilon s^{1-n} \Big( \log\frac1s \Big)^{-1} s^{n-2} \, ds = c \int_0^\varepsilon \frac{ds}{s \log\frac1s} = \infty . $$
Tại $x = 0$ các trung bình tiến tới $\infty$ khi $r \to 0$. Vậy $M_S f = \infty$ ở mọi nơi.
:::

::: figure fig:hos-spherical {fig=n13-hos-spherical width=0.9}
Trái: các đường tròn có tâm $x$ khác nhau và bán kính $|x|$. Tất cả chúng đi qua điểm kỳ dị $0$. Phải: hàm của @ex:hos-spherical với $n = 2$ dọc theo một đường thẳng đi qua $0$.
:::

::: theorem thm:hos-spherical (Định lý cực đại mặt cầu) {lean="none: new; Mathlib has no spherical means"}
Cho $n \ge 3$ và $\frac{n}{n-1} < p < \infty$. Có một hằng số $C = C(n, p)$ sao cho với mỗi hàm Borel $f \in L^p(\mathbb{R}^n)$ hàm $M_S f$ đo được (đối với các tập Lebesgue) và
$$ \lVert M_S f \rVert_p \le C \, \lVert f \rVert_p . $$ {#eq:hos-spherical-bound}
:::

Theo ví dụ trên, điều kiện về $p$ là tốt nhất có thể. Chứng minh cắt độ đo $\sigma$ thành các mảnh tần số. Mảnh ở các tần số cỡ $2^j$ là một hàm có độ cao $2^j$ trên một lớp vỏ có bề dày $2^{-j}$. Vậy hàm cực đại của nó có một cận yếu trên $L^1$ với một hằng số cấp $2^j$. Trên $L^2$ sự giảm của $\hat\sigma$ cho hằng số nhỏ $2^{-j(n-2)/2}$. Ta nội suy rồi cộng các mảnh lại.

## Các mảnh tần số

Với $\Phi$ và $\psi$ từ @eq:hlp-cutoff đặt
$$ \sigma^0 = \sigma * \Phi , \qquad \sigma^j = \sigma * \psi_{2^{-j}} \quad (j \ge 1) , \qquad M_j f = \sup_{r > 0} |f * (\sigma^j)_r| . $$
Hàm $\sigma^j$ trơn, và biến đổi của nó là $m_0 = \hat\sigma \hat\Phi$ với $j = 0$ và $m_j(\xi) = \hat\sigma(\xi) \, \hat\psi(2^{-j}\xi)$ với $j \ge 1$. Các hàm này thuộc $C_c^\infty(\mathbb{R}^n)$, nên $\sigma^j$ là một hàm Schwartz.

::: lemma lem:hos-pieces (Các cận cho một mảnh) {lean="none: new; Mathlib has no spherical means"}
Có một hằng số $C = C(n)$ sao cho với mọi $j \ge 0$
$$ M_j f \le C 2^j \, Mf \quad (f \in L^1_{\mathrm{loc}}) , \qquad \lVert M_j f \rVert_2 \le C 2^{-j(n-2)/2} \, \lVert f \rVert_2 \quad (f \in L^2) . $$
:::

::: proof
*Cận thứ nhất.* Ta khẳng định rằng $|\sigma^j(x)| \le C 2^j (1 + |x|)^{-n-1}$. Khi đó @thm:hmx-majorant cho cận này. Một hình cầu bán kính $s$ có độ đo $\sigma$ không quá $C s^{n-1}$, theo @eq:hos-surface-measure khi $s$ nhỏ và theo $\sigma(S) < \infty$ trong các trường hợp khác. Ta dùng $|\psi(z)| \le C (1 + |z|)^{-n-1}$. Với $|x| \le 2$ ta cắt $S$ thành phần có $|x - u| \le 2^{-j}$ và các phần có $2^{i-1-j} < |x - u| \le 2^{i-j}$ với $i \ge 1$:
$$ |\sigma^j(x)| \le \int_S 2^{jn} |\psi(2^j (x - u))| \, d\sigma(u) \le C 2^{jn} \sum_{i \ge 0} 2^{-i(n+1)} \, 2^{(i-j)(n-1)} = C 2^j \sum_{i \ge 0} 2^{-2i} . $$
Với $|x| > 2$ mọi $u \in S$ có $|x - u| \ge \frac{|x|}{2}$, nên $|\sigma^j(x)| \le C 2^{jn} (2^j |x|)^{-n-1} \le C |x|^{-n-1}$. Với $j = 0$ lập luận vẫn như vậy với $\Phi$.

*Cận thứ hai với $f \in C_c(\mathbb{R}^n)$.* Với $j = 0$ nó suy ra từ cận thứ nhất, vì $M$ bị chặn trên $L^2$. Cho $j \ge 1$ và $F_r = f * (\sigma^j)_r$. Khi đó $\hat F_r(\xi) = \hat f(\xi) \, m_j(r\xi)$. Ta chặn cận trên đúng theo $r$ bởi một tích phân theo $r$ của $F_r$ và đạo hàm của nó. Đặt $G_r = r \, \partial_r F_r$. Vì $m_j$ có giá compact, ta có thể đạo hàm công thức nghịch đảo của $F_r(x)$ dưới dấu tích phân. Vậy $\hat G_r(\xi) = \hat f(\xi) \, \tilde m_j(r\xi)$ với $\tilde m_j(\xi) = \xi \cdot \nabla m_j(\xi)$. Khi $r \to 0$ ta có $F_r(x) \to f(x) \int \sigma^j \, dx = f(x) \, m_j(0) = 0$. Vậy
$$ |F_r(x)|^2 = \int_0^r \partial_\rho |F_\rho(x)|^2 \, d\rho \le 2 \int_0^\infty |F_\rho(x)| \, |G_\rho(x)| \, \frac{d\rho}{\rho} . $$
Vế phải không phụ thuộc vào $r$. Ta lấy tích phân theo $x$ và dùng bất đẳng thức Cauchy-Schwarz:
$$ \lVert M_j f \rVert_2^2 \le 2 \Big( \int_0^\infty \lVert F_\rho \rVert_2^2 \, \frac{d\rho}{\rho} \Big)^{1/2} \Big( \int_0^\infty \lVert G_\rho \rVert_2^2 \, \frac{d\rho}{\rho} \Big)^{1/2} . $$
Theo định lý Plancherel và định lý Tonelli tích phân thứ nhất là
$$ \int |\hat f(\xi)|^2 \int_0^\infty |m_j(\rho\xi)|^2 \, \frac{d\rho}{\rho} \, d\xi \le \log 4 \cdot \sup |m_j|^2 \cdot \lVert f \rVert_2^2 , $$
vì $m_j(\rho\xi) \ne 0$ chỉ khi $2^{j-1} \le \rho|\xi| \le 2^{j+1}$. Tích phân thứ hai có cùng cận đó với $\tilde m_j$. Theo @thm:hos-surface-decay các hàm $\hat\sigma$ và $\nabla\hat\sigma$ không quá $C 2^{-j(n-1)/2}$ khi $|\xi| \ge 2^{j-1}$. Gradient của $\hat\psi(2^{-j}\xi)$ không quá $C 2^{-j}$. Vậy $\sup |m_j| \le C 2^{-j(n-1)/2}$ và $\sup |\tilde m_j| \le C 2^j \, 2^{-j(n-1)/2}$. Kết hợp lại, $\lVert M_j f \rVert_2^2 \le C 2^{j - j(n-1)} \lVert f \rVert_2^2$. Đây là cận thứ hai.

*Mọi $f \in L^2$.* Cho $f_k \in C_c(\mathbb{R}^n)$ với $f_k \to f$ trong $L^2$. Với $x$ và $r$ cố định ta có $f_k * (\sigma^j)_r(x) \to f * (\sigma^j)_r(x)$. Vậy $M_j f \le \liminf_k M_j f_k$, và bổ đề Fatou cho cận đối với $f$.
:::

## Chứng minh định lý

::: proof (Chứng minh của @thm:hos-spherical)
*Cận với $f \in C_c(\mathbb{R}^n)$ có $f \ge 0$ và với $p \le 2$.* Theo @eq:hlp-telescope tổng $\sigma^0 + \dots + \sigma^J$ là $\sigma * \Phi_{2^{-J}}$. Vậy
$$ \sum_{j=0}^J f * (\sigma^j)_r(x) = \sigma(S) \int A_r f(x - z) \, \Phi_{2^{-J} r}(z) \, dz \to \sigma(S) \, A_r f(x) \qquad (J \to \infty) , $$
vì $A_r f$ bị chặn và liên tục. Do đó $\sigma(S) \, M_S f \le \sum_{j \ge 0} M_j f$. Theo @lem:hos-pieces và @thm:ldiff-maximal-inequality toán tử $M_j$ có kiểu yếu $(1, 1)$ với hằng số $C2^j$. Trên $L^2$ nó có chuẩn $C2^{-j(n-2)/2}$. Với $1 < p < 2$ ta dùng @thm:hip-marcinkiewicz với $\frac1p = 1 - \frac\theta2$, vậy $1 - \theta = \frac2p - 1$. Hằng số không quá $C2^{j\kappa}$ với
$$ \kappa = (1 - \theta) - \theta \, \frac{n-2}{2} = \frac2p - 1 - (n - 2) \Big( 1 - \frac1p \Big) = \frac np - (n - 1) . $$ {#eq:hos-exponent}
Số này âm khi và chỉ khi $p > \frac{n}{n-1}$. Với $p = 2$ số mũ là $-\frac{n-2}{2} < 0$. Vậy tổng theo $j$ hội tụ với $\frac{n}{n-1} < p \le 2$, và $\lVert M_S f \rVert_p \le C \lVert f \rVert_p$.

*Cũng điều đó với $p > 2$.* Trung bình $A_r$ có tổng trọng số $1$. Vậy bất đẳng thức Hölder cho $(A_r f)^{p/2} \le A_r(f^{p/2})$, và $(M_S f)^{p/2} \le M_S(f^{p/2})$. Cận trên $L^2$ cho $f^{p/2} \in C_c(\mathbb{R}^n)$ chính là điều cần chứng minh.

*Các hàm nửa liên tục dưới.* Cho $g \ge 0$ là giới hạn của một dãy tăng các hàm $f_k \in C_c(\mathbb{R}^n)$, $f_k \ge 0$. Theo định lý hội tụ đơn điệu $A_r f_k(x)$ tăng tới $A_r g(x)$ với mọi $x$ và $r$. Vậy $M_S g = \sup_k M_S f_k$. Mỗi $M_S f_k$ là cận trên đúng của các hàm liên tục theo $x$, nên nó đo được. Định lý hội tụ đơn điệu cho $\lVert M_S g \rVert_p \le C \lVert g \rVert_p$.

*Mọi hàm Borel.* Cho $f \in L^p$ là một hàm Borel và cho $\varepsilon > 0$. Ta viết $|f| = \sum_i c_i 1_{E_i}$ với $c_i > 0$ và các tập Borel $E_i$. Vì $f \in L^p$, các tập này có độ đo hữu hạn. Vậy có các tập mở $G_i \supseteq E_i$ với $c_i |G_i \setminus E_i|^{1/p} \le 2^{-i}\varepsilon$. Khi đó $g = \sum_i c_i 1_{G_i}$ thỏa mãn $|f| \le g$ tại mỗi điểm và $\lVert g \rVert_p \le \lVert f \rVert_p + \varepsilon$. Mỗi $1_{G_i}$ là giới hạn của một dãy tăng trong $C_c(\mathbb{R}^n)$, và $g$ cũng vậy. Vì $M_S f \le M_S g$, bước vừa rồi cho @eq:hos-spherical-bound, một khi ta biết rằng $M_S f$ đo được.

*Tính đo được.* Chọn $f_k \in C_c(\mathbb{R}^n)$ với $\lVert f - f_k \rVert_p \le 2^{-k}$, và gọi $g_k$ là hàm trội của $|f - f_k|$ từ bước vừa rồi với $\varepsilon = 2^{-k}$. Tổng của các chuẩn $\lVert M_S g_k \rVert_p \le C2^{1-k}$ hữu hạn. Vậy $M_S g_k(x) \to 0$ với hầu mọi $x$. Với một $x$ như vậy ta có $| A_r |f|(x) - A_r |f_k|(x) | \le M_S g_k(x) \to 0$, đều theo $r > 0$. Do đó $r \mapsto A_r |f|(x)$ là giới hạn đều của các hàm liên tục trên $(0, \infty)$, nên nó liên tục. Vậy với hầu mọi $x$ cận trên đúng theo $r$ là cận trên đúng theo các số hữu tỉ $r > 0$, và đó là một hàm đo được của $x$.
:::

Nếu $f = 0$ hầu khắp nơi, định lý cho $M_S f = 0$ hầu khắp nơi. Vậy với hầu mọi $x$ các trung bình $A_r f(x)$ với mọi $r > 0$ chỉ phụ thuộc vào lớp của $f$ trong $L^p$.

::: corollary cor:hos-spherical-limit (Trung bình cầu với bán kính nhỏ) {lean="none: new; Mathlib has no spherical means"}
Cho $n \ge 3$, $\frac{n}{n-1} < p < \infty$ và $f \in L^p(\mathbb{R}^n)$. Khi đó $A_r f(x) \to f(x)$ khi $r \to 0$ tại hầu mọi $x$.
:::

::: proof
Như trong chứng minh của @thm:ldiff-lebesgue-differentiation ta so sánh $f$ với các hàm liên tục $f_k$ của chứng minh trên. Vì $A_r f_k \to f_k$ tại mỗi điểm, $\limsup_{r \to 0} |A_r f - f| \le M_S g_k + g_k$. Vế phải dần tới $0$ hầu khắp nơi khi $k \to \infty$, vì ta cũng có $\sum_k \lVert g_k \rVert_p < \infty$.
:::

Trong mặt phẳng cận $L^2$ của $M_j$ không trở nên nhỏ, và tổng phân kỳ. Nhưng $M_S$ bị chặn trên $L^p(\mathbb{R}^2)$ với mọi $p > 2$, theo một định lý của Bourgain [@bourgain1986] mà ta không chứng minh. Theo @ex:hos-spherical điều đó sai với $p = 2$.

::: check chk:hos-spherical
1. Cho $n = 3$. Tính số mũ $\kappa$ trong @eq:hos-exponent với $p = 2$ và với $p = \frac32$.
2. Chứng minh dùng $n \ge 3$ ở đâu?
3. Vì sao chứng minh không chỉ dùng các cận $L^2$ của các mảnh?
:::
