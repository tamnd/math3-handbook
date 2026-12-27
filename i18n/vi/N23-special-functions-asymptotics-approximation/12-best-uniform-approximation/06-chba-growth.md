---
title: "Các đa thức cực trị"
source: content/N23-special-functions-asymptotics-approximation/12-best-uniform-approximation/06-chba-growth.md
source_hash: "350492ac"
translator: agent
reviewed_by: ""
---

## Độ tăng ở bên ngoài đoạn

Một đa thức bậc nhiều nhất là $n$ có giá trị giữa $-1$ và $1$ trên $[-1, 1]$. Giá trị của đa thức này tại điểm $1.5$ có thể lớn đến đâu? [[chebyshev-polynomial|Đa thức Chebyshev]] $T_n$ thỏa mãn điều kiện ấy, và nhận các giá trị $\pm 1$ với dấu xen kẽ tại $n + 1$ điểm $\cos \frac{i\pi}{n}$. Không đa thức nào cùng bậc tăng nhanh hơn, và điều này cũng đúng với mỗi đạo hàm.

::: theorem thm:chba-growth (Độ tăng ở bên ngoài đoạn) {lean="none: Mathlib có trường hợp các đa thức thực bị chặn trên cả đoạn và x ≥ 1, dưới tên Polynomial.Chebyshev.eval_iterate_derivative_le_of_forall_abs_le_one; dạng ở đây sẽ có cùng với tệp Lean của tập này"}
Cho $n \ge 1$, và cho $p$ là một đa thức bậc nhiều nhất là $n$ với hệ số thực hoặc phức và $|p(\xi_i)| \le 1$ tại các điểm $\xi_i = \cos \frac{i\pi}{n}$, $0 \le i \le n$. Khi đó
$$ |p^{(k)}(x)| \le |T_n^{(k)}(x)| \qquad \text{với mọi số thực } x \text{ có } |x| \ge 1 \text{ và mọi } k \ge 0 . $$
:::

::: proof
Cho $x \ge 1$ và $k \le n$. Theo @prop:dual-lagrange ta có $p = \sum_i p(\xi_i) \, \ell_i$ với
$$ \ell_i(x) = \prod_{j \ne i} \frac{x - \xi_j}{\xi_i - \xi_j} . $$
Cả $n$ không điểm của $\ell_i$ là các điểm khác nhau của $[-1, 1]$. Theo định lý Rolle (@thm:rolle), $n - 1$ không điểm của $\ell_i'$ cũng là các điểm khác nhau của đoạn này, và cứ thế với mỗi đạo hàm. Vậy $\ell_i^{(k)}$ không có không điểm nào ở bên phải 1. Ở đó $\ell_i^{(k)}$ có dấu của hệ số bậc cao nhất của $\ell_i$, còn tại 1 nó có cùng dấu ấy hoặc bằng 0. Dấu này là $(-1)^i$, vì $\xi_i - \xi_j < 0$ khi và chỉ khi $j < i$, và có $i$ chỉ số $j$ như vậy. Vì $T_n(\xi_i) = \cos i\pi = (-1)^i$, ta được
$$ |p^{(k)}(x)| \le \sum_{i=0}^n |\ell_i^{(k)}(x)| = \sum_{i=0}^n (-1)^i \ell_i^{(k)}(x) = \sum_{i=0}^n T_n(\xi_i) \, \ell_i^{(k)}(x) = T_n^{(k)}(x) . $$
Với $x \le -1$ ta dùng kết quả này cho đa thức $p(-x)$, cùng với $T_n(-x) = (-1)^n T_n(x)$. Với $k > n$, cả hai vế bằng 0.
:::

@fig:chba-growth so sánh $T_5$ với ba đa thức khác.

::: figure fig:chba-growth {fig=n23-chba-growth width=0.9}
Bốn đa thức có giá trị trong $[-1, 1]$ với $|x| \le 1$: $T_5$ (nét đậm), $T_4$ (nét đứt), $T_3$ (chấm chấm) và $x^5$ (nét mảnh). Ở bên ngoài đoạn này, cả bốn đều ở trong miền tô màu giữa $-|T_5|$ và $|T_5|$. Tại $x = 1.1$, bốn giá trị là $4.65$, $3.03$, $2.02$ và $1.61$.
:::

Để thấy cận này lớn đến đâu, đặt $w = x + \sqrt{x^2 - 1}$ với $x \ge 1$. Khi đó
$$ T_n(x) = \tfrac12 \big( w^n + w^{-n} \big) . $$ {#eq:chba-growth-formula}
Cả hai vế là 1 khi $n = 0$ và là $x$ khi $n = 1$, và cả hai đều thỏa mãn $u_{n+1} = 2x u_n - u_{n-1}$, vì $w + w^{-1} = 2x$. Vậy ở bên ngoài $[-1, 1]$, độ tăng là hàm mũ theo $n$, với cơ số $w$.

::: example ex:chba-extrapolation (Phép ngoại suy)
Ta biết các giá trị của một đa thức $p$ bậc 10 trên $[-1, 1]$ với sai số không vượt quá $10^{-6}$. Ta biết $p(1.5)$ chính xác đến đâu? Hiệu của $p$ và đa thức của ta có bậc nhiều nhất là 10 và không vượt quá $10^{-6}$ trên $[-1, 1]$. Ở đây $w = 1.5 + \sqrt{1.25} = 2.618034$ và $T_{10}(1.5) = 7563.5$. Vậy sai số tại $1.5$ không vượt quá $0.0075635$, và giá trị này có thể xảy ra. Tại $x = 3$, thừa số đã là $T_{10}(3) = 22619537$, và sáu chữ số ấy không còn lại gì.
:::

Tại đầu mút, định lý cho $|p^{(k)}(1)| \le T_n^{(k)}(1)$, chẳng hạn $|p'(1)| \le n^2$. Về đạo hàm ở bên trong đoạn, xem Mục 13.5.

## Một sai số ở dạng đóng

Hầu như không có hàm nào mà ta biết các đa thức tốt nhất ở dạng đóng. Các hàm có một cực điểm đơn là một ngoại lệ. Cho $a > 1$ và
$$ \rho = a - \sqrt{a^2 - 1} , \qquad \text{nên} \quad 0 < \rho < 1 , \quad a = \frac{1 + \rho^2}{2 \rho} , \quad a^2 - 1 = \frac{(1 - \rho^2)^2}{4 \rho^2} . $$ {#eq:chba-rho}

::: proposition prop:chba-pole (Một cực điểm đơn) {lean="none: Mathlib không có định lý nào về xấp xỉ đều tốt nhất; chứng minh sẽ có cùng với tệp Lean của tập này"}
Với $a > 1$ và $n \ge 0$, và với $f(x) = \frac{1}{x - a}$ trên $[-1, 1]$,
$$ E_n(f) = \frac{\rho^n}{a^2 - 1} = \frac{\big( a - \sqrt{a^2 - 1} \big)^n}{a^2 - 1} . $$
:::

::: proof
Với $|z| = 1$, $z = e^{i\theta}$ và $x = \cos \theta$, đặt
$$ g(z) = z^n \, \frac{z - \rho}{1 - \rho z} . $$
Ta có $|z - \rho| = |z| \, |1 - \rho \bar z| = |1 - \rho z|$, nên $|g(z)| = 1$. Ta chỉ ra rằng $\operatorname{Re} g$ là một bội của sai số của một đa thức.

*Phần thực.* Theo @eq:chba-rho, $(1 - \rho z)(1 - \rho \bar z) = 1 - 2 \rho x + \rho^2 = 2 \rho (a - x)$. Hơn nữa $(z - \rho)(1 - \rho \bar z) = z - 2\rho + \rho^2 \bar z$. Vậy với $T_{-1} = T_1$,
$$ \operatorname{Re} g(z) = \frac{N(x)}{2 \rho (a - x)} , \qquad N = T_{n+1} - 2 \rho \, T_n + \rho^2 \, T_{n-1} . $$
Với $w = a + \sqrt{a^2 - 1} = \rho^{-1}$, công thức @eq:chba-growth-formula cho $T_k(a) = \frac12 (\rho^k + \rho^{-k})$. Vậy
$$ N(a) = \tfrac12 \rho^{-n-1} (1 - 2\rho^2 + \rho^4) + \tfrac12 \rho^{n+1} (1 - 2 + 1) = \tfrac12 \rho^{-n-1} (1 - \rho^2)^2 = 2 \rho \cdot \rho^{-n} (a^2 - 1) . $$
Đa thức $N(x) - N(a)$ có nhân tử $x - a$. Vậy có một đa thức thực $P$ bậc nhiều nhất là $n$ với
$$ \operatorname{Re} g(z) = P(x) - \frac{\rho^{-n} (a^2 - 1)}{x - a} . $$
Đặt $d = \frac{\rho^n}{a^2 - 1}$ và $p = dP$. Khi đó $f(x) - p(x) = - d \operatorname{Re} g(z)$, và $\lVert f - p \rVert \le d$.

*Sự luân phiên.* Với $0 \le \theta \le \pi$, gọi $\alpha(\theta) \in (-\frac\pi2, \frac\pi2)$ là argument của $1 - \rho e^{-i\theta}$. Hàm này liên tục, và $\alpha(0) = \alpha(\pi) = 0$. Vì $z - \rho = z (1 - \rho \bar z)$, ta có $g(e^{i\theta}) = e^{i\varphi(\theta)}$ với $\varphi(\theta) = (n + 1) \theta + 2 \alpha(\theta)$. Hàm liên tục $\varphi$ bằng 0 tại 0 và bằng $(n + 1)\pi$ tại $\pi$. Gọi $\theta_k$ là số $\theta$ nhỏ nhất với $\varphi(\theta) = k\pi$, $0 \le k \le n + 1$. Theo định lý giá trị trung gian, $\theta_0 < \theta_1 < \dots < \theta_{n+1}$. Tại $n + 2$ điểm này $\operatorname{Re} g = (-1)^k$. Theo @thm:chba-alternation, $p$ là đa thức tốt nhất, và $E_n(f) = d$.
:::

::: example ex:chba-pole (Hai hàm)
1. Với $a = \frac54$ ta có $\sqrt{a^2 - 1} = \frac34$ và $\rho = \frac12$. Vậy $E_n = \frac{16}{9} \cdot 2^{-n}$, chẳng hạn $E_1 = 0.888889$, $E_2 = 0.444444$ và $E_4 = 0.111111$.
2. Cho $f(x) = \frac{1}{1 + 25 x^2}$. Với $s = 2x^2 - 1$ và $a = \frac{27}{25}$ ta có $f(x) = \frac{2}{25} \cdot \frac{1}{s + a}$. Khi thay $s$ bằng $-s$, thừa số thứ hai trở thành hàm của mệnh đề, chỉ khác dấu. Ở đây $\rho = \big( \frac{\sqrt{26} - 1}{5} \big)^2$ và $a^2 - 1 = \frac{104}{625}$. Gọi $q$ là đa thức tốt nhất bậc $m$ theo $s$. Khi $x$ đi từ 0 đến 1 thì $s$ đi từ $-1$ đến $1$, và sai số của $q(2x^2 - 1)$ có dấu xen kẽ tại $m + 2$ điểm. Một trong các điểm này là $x = 0$, vì $s = -1$ là một trong các điểm của chứng minh. Cùng với các điểm $-x$, ta có $2m + 3$ điểm với dấu xen kẽ. Vậy $q(2x^2 - 1)$ là tốt nhất đối với các bậc $2m$ và $2m + 1$, và
$$ E_{2m}(f) = E_{2m+1}(f) = \frac{25}{52} \Big( \frac{\sqrt{26} - 1}{5} \Big)^{2m} . $$
Ta được $E_{10}(f) = 0.0659229$ và $E_{20}(f) = 0.00903933$. Cơ số là $0.819804$. Bậc phải tăng thêm khoảng 23 để có thêm hai chữ số.
:::

Tốc độ $\rho$ do vị trí của cực điểm quyết định, chứ không phải do độ lớn của $f$ trên $[-1, 1]$. Mục 13.7 chỉ ra điều này cho mọi hàm chỉnh hình.

::: check chk:chba-growth
1. Một đa thức bậc nhiều nhất là 5 thỏa mãn $|p| \le 0.01$ trên $[0, 2]$. Số $|p(2.5)|$ có thể lớn đến đâu?
2. Theo công thức, $E_0$ của $\frac{1}{x - a}$ là gì, và làm sao thấy ngay điều này?
3. Trong @thm:chba-growth, cận có còn đúng với $|x| < 1$ và $k = 0$ không?
:::
