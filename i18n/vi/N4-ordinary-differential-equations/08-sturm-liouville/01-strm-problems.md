---
title: "Bài toán Sturm-Liouville"
source: content/N4-ordinary-differential-equations/08-sturm-liouville/01-strm-problems.md
source_hash: "62b0d5c3"
translator: agent
reviewed_by: ""
---

Một sợi dây chịu lực căng $T$ với mật độ $\rho(t)$ trên một đơn vị độ dài chuyển động theo phương trình sóng $\rho \, u_{\tau\tau} = T u_{tt}$, trong đó $\tau$ là thời gian và $t$ là vị trí. Một mode là một chuyển động $u = y(t) \cos(\omega \tau)$ giữ nguyên hình dạng của nó. Nó cho $-T y'' = \omega^2 \rho \, y$, nên $y$ là nghiệm của $-y'' = \lambda w y$ với $w = \rho / T$ và $\lambda = \omega^2$. Một thanh với hệ số dẫn nhiệt $k(t)$ và nhiệt dung $c(t)$ trên một đơn vị độ dài cho, theo cùng cách đó, $-(k y')' = \lambda c \, y$ cho các mode của nhiệt độ. Cả hai đều là trường hợp riêng của cùng một phương trình.

## Phương trình và các điều kiện

::: definition def:strm-problem (Bài toán Sturm-Liouville)
Cho $p$, $q$ và $w$ là các hàm thực trên $[a, b]$. Một **bài toán Sturm-Liouville** là bài toán trị riêng
$$ -(p y')' + q y = \lambda w y \quad \text{on } [a, b] , $$ {#eq:strm-equation}
$$ \cos\alpha \; y(a) - \sin\alpha \; p(a) y'(a) = 0 , \qquad \cos\beta \; y(b) - \sin\beta \; p(b) y'(b) = 0 , $$ {#eq:strm-conditions}
với $0 \le \alpha < \pi$ và $0 < \beta \le \pi$. Một số $\lambda$ là một trị riêng khi bài toán có một nghiệm $y \ne 0$, gọi là một hàm riêng ứng với $\lambda$.
:::

::: lean def:strm-problem
:::

Ta viết $L y = -(p y')' + q y$, nên phương trình là $L y = \lambda w y$. Hàm $p$ là độ cứng, $q$ là một lực hồi phục và $w$ là trọng, tức là mật độ của sợi dây. Với $p = w = 1$, $q = 0$ và $L y = -y''$, đây là bài toán của @def:bvp-eigenvalue. Các điều kiện @eq:strm-conditions là các điều kiện tách @eq:bvp-separated với $\gamma_a = \gamma_b = 0$, được viết bằng một góc tại mỗi đầu. Vectơ các hệ số của một điều kiện tách khác không, nên nó là một bội của $(\cos\alpha, -\sin\alpha)$ với đúng một $\alpha$ trong $[0, \pi)$. Với đầu $b$, ta lấy góc $\beta$ trong $(0, \pi]$, vì một lý do mà @sec:strm-oscillation giải thích. Điều kiện Dirichlet $y(a) = 0$ ứng với $\alpha = 0$, và $y(b) = 0$ ứng với $\beta = \pi$. Các điều kiện Neumann $y'(a) = 0$ và $y'(b) = 0$ ứng với $\alpha = \beta = \frac{\pi}{2}$. Điều kiện $p(b) y'(b) + c \, y(b) = 0$ với $c > 0$ có $\cot\beta = -c$, nên $\beta$ nằm trong $(\frac{\pi}{2}, \pi)$.

::: definition def:strm-regular (Bài toán chính quy)
Một bài toán Sturm-Liouville là một **bài toán Sturm-Liouville chính quy** khi $[a, b]$ là một khoảng đóng bị chặn, $p$ thuộc lớp $C^1$ với $p > 0$ trên $[a, b]$, và $q$, $w$ liên tục với $w > 0$ trên $[a, b]$. Trong trường hợp ngược lại, bài toán là kỳ dị.
:::

::: lean def:strm-regular
:::

Một bài toán chính quy không có điểm kỳ dị. Ở dạng $y'' + \frac{p'}{p} y' + \frac{\lambda w - q}{p} y = 0$, các hệ số liên tục trên $[a, b]$, nên theo @thm:lvar-global mỗi bài toán giá trị ban đầu có đúng một nghiệm trên toàn bộ $[a, b]$, thuộc lớp $C^2$. Trong phần còn lại của chương, mọi bài toán đều chính quy, trừ khi nó được gọi là kỳ dị.

## Mọi phương trình đều có dạng này

Phương trình $y'' + P_1 y' + P_0 y + \lambda R y = 0$ với các hệ số liên tục có dạng @eq:strm-equation sau khi nhân với $p = \exp \int P_1 \, dt$. Vì $p' = P_1 p$,
$$ p y'' + P_1 p \, y' = (p y')' , $$
và phương trình trở thành $(p y')' + p P_0 \, y + \lambda p R \, y = 0$. Vậy $q = -p P_0$ và $w = p R$. Thừa số $p$ là thừa số tích phân của Chương 7, thừa số đã đưa một phương trình về dạng tự liên hợp @eq:bvp-self-adjoint. Bài toán là chính quy khi $R > 0$ trên $[a, b]$.

Hai phương trình của Chương 6 cho thấy các bài toán kỳ dị. Phương trình Bessel $x^2 y'' + x y' + (\lambda x^2 - \nu^2) y = 0$, chia cho $x$, là
$$ (x y')' - \frac{\nu^2}{x} y + \lambda x y = 0 , $$
với $p = x$, $q = \nu^2 / x$ và $w = x$. Trên một khoảng $[c, d]$ với $0 < c$, nó là chính quy. Trên $[0, 1]$, nó là kỳ dị, vì $p(0) = 0$ và $q$ không bị chặn. Phương trình Legendre $\big( (1 - x^2) y' \big)' + \lambda y = 0$ trên $[-1, 1]$ có $p = 1 - x^2$, hàm này triệt tiêu tại cả hai đầu. Những bài toán như vậy cần các điều kiện thuộc loại khác. @sec:frob-legendre đã chỉ ra rằng chỉ các đa thức Legendre còn bị chặn tại cả hai đầu, nên các hàm riêng bị chặn là $P_n$ với các trị riêng $\lambda = n(n + 1)$. @exr:strm-forms đưa thêm ba phương trình loại này về dạng @eq:strm-equation.

## Một sợi dây có mật độ thay đổi

::: example ex:strm-euler (Một sợi dây nặng hơn ở một đầu)
Cho $w(t) = 1/(1 + t)^2$ trên $[0, 1]$, với $y(0) = y(1) = 0$. Phương trình $-y'' = \lambda w y$ là $(1 + t)^2 y'' + \lambda y = 0$, một phương trình Euler theo $s = 1 + t$, như trong Chương 5. Thử $y = s^r$ cho $r(r - 1) + \lambda = 0$, nên $r = \frac12 \pm \sqrt{\frac14 - \lambda}$.

Với $\lambda < \frac14$, các nghiệm là $c_1 s^{r_1} + c_2 s^{r_2}$ với hai số mũ thực $r_1 \ne r_2$. Các điều kiện tại $s = 1$ và $s = 2$ cho $c_1 + c_2 = 0$ và $c_1 (2^{r_1} - 2^{r_2}) = 0$, nên $y = 0$. Với $\lambda = \frac14$, các nghiệm là $\sqrt{s} \, (c_1 + c_2 \ln s)$, và một lần nữa chỉ $y = 0$ thỏa cả hai điều kiện. Với $\lambda > \frac14$, đặt $\mu = \sqrt{\lambda - \frac14}$. Các nghiệm là $\sqrt{s} \, \big( c_1 \cos(\mu \ln s) + c_2 \sin(\mu \ln s) \big)$, và $y(0) = 0$ cho $c_1 = 0$. Khi đó $y(1) = c_2 \sqrt{2} \sin(\mu \ln 2) = 0$ đòi hỏi $\mu \ln 2 = k\pi$. Vậy các trị riêng và hàm riêng là
$$ \lambda_k = \frac14 + \Big( \frac{k\pi}{\ln 2} \Big)^2 , \qquad y_k(t) = \sqrt{1 + t} \, \sin\Big( \frac{k\pi \ln(1 + t)}{\ln 2} \Big) , \qquad k \ge 1 . $$ {#eq:strm-euler}
Bốn trị riêng đầu tiên là $20.79$, $82.42$, $185.13$ và $328.93$. Các không điểm của $y_k$ bên trong $(0, 1)$ là các điểm với $\ln(1 + t) = \frac{j}{k} \ln 2$, tức là $t = 2^{j/k} - 1$ với $j = 1, \dots, k - 1$.
:::

@fig:strm-opening cho thấy bốn mode. Mật độ giảm từ $1$ ở đầu trái xuống $\frac14$ ở đầu phải, và các không điểm của các mode nằm bên trái các không điểm $\frac{j}{k}$ của $\sin k\pi t$. Các trị riêng nằm giữa các trị riêng của các sợi dây đều với mật độ $1$ và $\frac14$: $k^2 \pi^2 < \lambda_k < 4 k^2 \pi^2$. @sec:strm-rayleigh giải thích vì sao các chặn kiểu này đúng với mọi mật độ nằm giữa $\frac14$ và $1$.

Ví dụ này có ba đặc điểm mà chương chứng minh trong trường hợp tổng quát. Các trị riêng là số thực và tạo thành một dãy tăng dần tới vô cùng. Hàm riêng thứ $k$ có $k - 1$ không điểm bên trong khoảng. Và $\lambda_k$ tăng như $k^2$: ở đây $\lambda_k / k^2 \to \pi^2 / (\ln 2)^2$, trong đó $\ln 2 = \int_0^1 \sqrt{w / p} \, dt$.

::: check chk:strm-problems
1. Viết $y'' + 2 y' + \lambda y = 0$ ở dạng Sturm-Liouville.
2. Tìm các góc $\alpha$ và $\beta$ cho các điều kiện $y'(a) = 0$ và $y(b) = 0$.
3. Bài toán $-(t y')' = \lambda y$ trên $[0, 1]$ có chính quy không? Trên $[1, 2]$ thì sao?
:::
