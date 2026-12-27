---
title: "Các hàm sinh"
source: content/N23-special-functions-asymptotics-approximation/08-orthogonal-polynomials/08-opol-generating.md
source_hash: "ad367962"
translator: agent
reviewed_by: ""
---

## Ba hàm sinh

Thế của một điện tích điểm ở khoảng cách 1 đến tâm là $\frac{1}{\sqrt{1 - 2xr + r^2}}$ tại khoảng cách $r$ đến tâm, trong đó $x$ là côsin của góc giữa hai hướng. Ta khai triển thế này theo các lũy thừa của $r$. Các hệ số là các đa thức Legendre theo $x$. Các họ khác cũng có hàm sinh.

Trong mục này, $\lambda$ là chỉ số của các đa thức Gegenbauer. Hàm Christoffel không xuất hiện.

::: theorem thm:opol-generating (Các hàm sinh) {lean="none: Mathlib không có hàm sinh của các họ này"}
1. Cho $\lambda > -\frac12$, $\lambda \ne 0$, $-1 \le x \le 1$, và cho $r$ là số phức với $|r| < 1$. Khi đó
$$ \sum_{n=0}^\infty C_n^{(\lambda)}(x) \, r^n = (1 - 2xr + r^2)^{-\lambda} . $$ {#eq:opol-gen-gegenbauer}
Với $x = \cos\theta$, vế phải có nghĩa là $(1 - r e^{i\theta})^{-\lambda} (1 - r e^{-i\theta})^{-\lambda}$ với các lũy thừa chính. Với $r$ thực, đó là lũy thừa thông thường của một số dương.
2. Cho $\alpha > -1$, $x \in \mathbb{C}$, và cho $r$ là số phức với $|r| < 1$. Khi đó, với lũy thừa chính,
$$ \sum_{n=0}^\infty L_n^{(\alpha)}(x) \, r^n = (1 - r)^{-\alpha-1} \, e^{-xr/(1-r)} . $$ {#eq:opol-gen-laguerre}
3. Với mọi số phức $x$ và $r$
$$ \sum_{n=0}^\infty H_n(x) \, \frac{r^n}{n!} = e^{2xr - r^2} . $$ {#eq:opol-gen-hermite}
:::

::: proof
*Phần 1.* Gọi $g(r)$ là tích của hai lũy thừa. Với $|r| < 1$, các số $1 - r e^{\pm i\theta}$ có phần thực dương, nên $g$ chỉnh hình trong đĩa đơn vị. Với $r$ thực, hai thừa số là liên hợp phức của nhau, nên $g(r) = |1 - r e^{i\theta}|^{-2\lambda} = (1 - 2xr + r^2)^{-\lambda}$. Đặt $g(r) = \sum c_n r^n$. Đạo hàm lôgarit cho
$$ (1 - 2xr + r^2) \, g'(r) = 2\lambda \, (x - r) \, g(r) , $$
và các hệ số của $r^n$ cho, với $c_0 = 1$ và $c_{-1} = 0$,
$$ (n + 1) \, c_{n+1} = 2(n + \lambda) \, x \, c_n - (n + 2\lambda - 1) \, c_{n-1} . $$ {#eq:opol-gegenbauer-recurrence}
Vậy $c_n$ là một đa thức bậc $n$ theo $x$ có hệ số đầu $k_n = 2^n \frac{(\lambda)_n}{n!} \ne 0$. Ta chia cho $k_{n+1}$. Đối với $\pi_n = c_n/k_n$ ta được
$$ \pi_{n+1} = x \, \pi_n - \frac{(n + 2\lambda - 1) \, k_{n-1}}{(n + 1) \, k_{n+1}} \, \pi_{n-1} = x \, \pi_n - \frac{n (n + 2\lambda - 1)}{4 (n + \lambda)(n + \lambda - 1)} \, \pi_{n-1} \qquad (n \ge 1) . $$
Đây là @eq:opol-monic đối với hàm trọng $(1 - x^2)^{\lambda - 1/2}$, với các số của bảng trong @sec:opol-classical, và $\pi_0 = 1$, $\pi_1 = x$. Vậy $c_n$ là một bội của $C_n^{(\lambda)}$. Với $x = 1$ ta có $g(r) = (1 - r)^{-2\lambda}$, nên $c_n(1) = \frac{(2\lambda)_n}{n!}$ (@prop:cps-binomial). Số này là $C_n^{(\lambda)}(1)$, và khác 0. Vậy $c_n = C_n^{(\lambda)}$.

*Phần 2.* Ta dùng @eq:opol-laguerre-sum và lấy tổng theo $m = n - k$ trước:
$$ \sum_{n=0}^\infty r^n \sum_{k=0}^n \frac{(-x)^k}{k!} \cdot \frac{(\alpha + k + 1)_{n-k}}{(n - k)!} = \sum_{k=0}^\infty \frac{(-xr)^k}{k!} \sum_{m=0}^\infty \frac{(\alpha + k + 1)_m}{m!} \, r^m . $$
Tổng bên trong là $(1 - r)^{-\alpha - k - 1}$ (@prop:cps-binomial), và khi đó tổng theo $k$ là vế phải của @eq:opol-gen-laguerre. Các số $(\alpha + k + 1)_m$ đều dương. Vậy cùng tính toán đó, với $|x|$ và $|r|$ thay cho $-x$ và $r$, chỉ ra rằng chuỗi kép hội tụ tuyệt đối. Do đó ta được phép đổi thứ tự lấy tổng (@cor:mct-series-signed).

*Phần 3.* Hàm $r \mapsto e^{-(x - r)^2}$ là hàm nguyên. Đạo hàm cấp $n$ của hàm này tại $r = 0$ là $(-1)^n \frac{d^n}{dx^n} e^{-x^2} = e^{-x^2} H_n(x)$ theo @eq:opol-rodrigues, và công thức này cũng đúng với $x$ phức. Vậy chuỗi lũy thừa là $e^{-(x-r)^2} = e^{-x^2} \sum H_n(x) \frac{r^n}{n!}$. Ta nhân với $e^{x^2}$.
:::

Với $\lambda = \frac12$, phần 1 là khai triển của thế:
$$ \frac{1}{\sqrt{1 - 2xr + r^2}} = \sum_{n=0}^\infty P_n(x) \, r^n . $$ {#eq:opol-gen-legendre}

Tích trong phần 1 cũng cho một cận. Theo chuỗi nhị thức của hai thừa số
$$ C_n^{(\lambda)}(\cos\theta) = \sum_{j+k=n} \frac{(\lambda)_j \, (\lambda)_k}{j! \, k!} \, e^{i(j-k)\theta} . $$ {#eq:opol-gegenbauer-cosines}
Với $\lambda > 0$, mọi hệ số đều dương, nên giá trị tuyệt đối lớn nhất tại $\theta = 0$. Vậy $|C_n^{(\lambda)}(x)| \le C_n^{(\lambda)}(1)$ trên $[-1, 1]$, và nói riêng $|P_n(x)| \le 1$.

::: example ex:opol-potential (Một lưỡng cực và một tứ cực)
Đặt một điện tích $+1$ ở độ cao $h$ và một điện tích $-1$ ở độ cao $-h$ trên một trục. Tại một điểm có khoảng cách $R > h$ đến gốc và góc $\theta$ so với trục, thế là
$$ \frac1R \sum_{n=0}^\infty \big( P_n(\cos\theta) - P_n(-\cos\theta) \big) \Big( \frac hR \Big)^n = \frac{2h \cos\theta}{R^2} + \frac{2h^3 P_3(\cos\theta)}{R^4} + \cdots . $$
Số hạng đầu là thế của một lưỡng cực. Các số hạng chẵn triệt tiêu. Hai điện tích $+1$ tại $\pm h$ và một điện tích $-2$ tại 0 để lại $\frac{2h^2 P_2(\cos\theta)}{R^3}$ là số hạng lớn nhất, và đó là một tứ cực. Với $h = 1$, $R = 5$ và $\theta = 60°$, hai số hạng của lưỡng cực cho $0.04 - 0.0014 = 0.0386$, và thế chính xác là $0.03861$.
:::

## Công thức Mehler

Bây giờ ta lấy tích của hai đa thức Hermite. Kết quả là một hàm Gauss hai biến. Ta cần một tích phân cho $H_n$.

::: lemma lem:opol-hermite-integral (Một tích phân cho các đa thức Hermite) {lean="none: Mathlib có các đa thức Hermite nhưng không có tích phân này"}
Với mọi $x$ phức và mọi $n \ge 0$
$$ H_n(x) = \frac{2^n}{\sqrt\pi} \int_{-\infty}^\infty (x + it)^n \, e^{-t^2} \, dt . $$ {#eq:opol-hermite-integral}
Với $s \ge 0$ ta có $\sum_{n=0}^\infty |H_n(x)| \, \frac{s^n}{n!} \le e^{2|x|s + s^2}$.
:::

::: proof
Ta nhân vế phải với $\frac{r^n}{n!}$ rồi lấy tổng. Tổng các giá trị tuyệt đối không vượt quá $\frac{1}{\sqrt\pi} \int e^{2|r|(|x| + |t|)} e^{-t^2} \, dt < \infty$. Vậy ta được phép đổi thứ tự tổng và tích phân (@cor:mct-series-signed) và được
$$ \frac{1}{\sqrt\pi} \int_{-\infty}^\infty e^{2r(x + it) - t^2} \, dt = e^{2rx} \cdot \frac{1}{\sqrt\pi} \int_{-\infty}^\infty e^{2irt - t^2} \, dt = e^{2rx - r^2} , $$
trong đó ta dùng @eq:opol-gauss-shift ở dưới với $A = 1$ và $B = r$. Theo @eq:opol-gen-hermite, các hệ số của $\frac{r^n}{n!}$ là $H_n(x)$. Để có cận, ta khai triển $e^{2xr} e^{-r^2}$ theo các lũy thừa của $r$. Các hệ số của $\frac{r^n}{n!}$ là các tổng, và khi lấy $|x|$ thay cho $x$ và $e^{r^2}$ thay cho $e^{-r^2}$ thì mọi số hạng của các tổng này trở thành giá trị tuyệt đối của chúng.
:::

Ta đã dùng tích phân Gauss
$$ \int_{-\infty}^\infty e^{-A t^2 + 2iBt} \, dt = \sqrt{\frac\pi A} \; e^{-B^2/A} \qquad (\operatorname{Re} A > 0, \; B \in \mathbb{C}) $$ {#eq:opol-gauss-shift}
với căn chính. Với $A > 0$ và $B$ thực, đây là @thm:ftr-gaussian. Vế phải chỉnh hình theo $A$ và theo $B$, và theo @lem:gmfn-parameter, dùng trên cả hai nửa đường thẳng, vế trái cũng vậy. Vậy công thức đúng trong trường hợp tổng quát theo [[identity-theorem|định lý đồng nhất]].

::: theorem thm:opol-mehler (Công thức Mehler) {lean="none: Mathlib không có nhân Mehler"}
Cho $r$ là số phức với $|r| < 1$. Với mọi số phức $x$ và $y$
$$ \sum_{n=0}^\infty \frac{H_n(x) \, H_n(y)}{2^n \, n!} \, r^n = \frac{1}{\sqrt{1 - r^2}} \, \exp \Big( \frac{2xyr - (x^2 + y^2) r^2}{1 - r^2} \Big) . $$ {#eq:opol-mehler}
Chuỗi hội tụ tuyệt đối, và căn là căn chính.
:::

::: proof
Ta thay @eq:opol-hermite-integral của $H_n(x)$ vào chuỗi. Số hạng có chỉ số $n$ trở thành
$$ \frac{1}{\sqrt\pi} \int_{-\infty}^\infty H_n(y) \, \frac{(r(x + it))^n}{n!} \, e^{-t^2} \, dt . $$
Theo cận trong @lem:opol-hermite-integral với $s = |r| (|x| + |t|)$, tổng các giá trị tuyệt đối của các hàm dưới dấu tích phân không vượt quá
$$ \exp \big( 2|y||r| (|x| + |t|) + |r|^2 (|x| + |t|)^2 - t^2 \big) . $$
Hàm theo $t$ này khả tích, vì $|r|^2 < 1$. Vậy chuỗi hội tụ tuyệt đối, và ta được phép đổi thứ tự tổng và tích phân (@cor:mct-series-signed). Theo @eq:opol-gen-hermite, tổng là
$$ \frac{1}{\sqrt\pi} \int_{-\infty}^\infty e^{2yr(x + it) - r^2 (x + it)^2 - t^2} \, dt . $$
Số mũ là $2xyr - r^2 x^2 + 2i r (y - rx) t - (1 - r^2) t^2$. Ta dùng @eq:opol-gauss-shift với $A = 1 - r^2$ và $B = r(y - rx)$. Tích phân bằng $(1 - r^2)^{-1/2}$ nhân với hàm mũ của
$$ 2xyr - r^2 x^2 - \frac{r^2 (y - rx)^2}{1 - r^2} = \frac{2xyr - r^2 x^2 - r^2 y^2}{1 - r^2} . $$
Để có bước cuối, ta nhân với $1 - r^2$. Các số hạng chứa $r^3$ và $r^4$ triệt tiêu.
:::

Tại $x = y = 0$, công thức nói rằng $\sum \binom{2k}{k} \frac{r^{2k}}{4^k} = (1 - r^2)^{-1/2}$, vì $H_{2k}(0) = (-1)^k \frac{(2k)!}{k!}$. Đây là một chuỗi nhị thức, và là một phép kiểm tra tốt.

Công thức này nói về một toán tử. Đặt $\varphi_n(x) = (2^n n! \sqrt\pi)^{-1/2} H_n(x) \, e^{-x^2/2}$. Các hàm này trực chuẩn trong $L^2(\mathbb{R})$ theo @prop:opol-norms, và đầy đủ theo @thm:opol-complete. Với $-1 < r < 1$, toán tử nhân hệ số của $\varphi_n$ với $r^n$ có nhân
$$ \sum_{n=0}^\infty r^n \, \varphi_n(x) \, \varphi_n(y) = \frac{1}{\sqrt{\pi (1 - r^2)}} \, \exp \Big( {-\frac{1 - r}{1 + r}} \cdot \frac{(x + y)^2}{4} - \frac{1 + r}{1 - r} \cdot \frac{(x - y)^2}{4} \Big) . $$ {#eq:opol-mehler-kernel}
Ta được công thức này từ @eq:opol-mehler khi nhân với $e^{-(x^2 + y^2)/2}$ và viết $x^2 + y^2$ và $2xy$ theo $x + y$ và $x - y$. Với $r \ne 0$, các đường mức là các elip có trục $y = x$ và $y = -x$. @fig:opol-mehler cho thấy các elip này với hai giá trị của $r$. Khi $r \to 1$, nhân tập trung ở gần đường thẳng $y = x$, vì toán tử tiến gần đến ánh xạ đồng nhất.

::: figure fig:opol-mehler {fig=n23-opol-mehler width=0.9}
Các đường mức của nhân Mehler @eq:opol-mehler-kernel với $r = 0.3$ (trái) và $r = 0.8$ (phải). Các đường ứng với các mức $0.8$, $0.6$, $0.4$, $0.2$ và $0.05$ lần giá trị lớn nhất.
:::

::: check chk:opol-generating
1. Tìm $C_2^{(\lambda)}(x)$ từ @eq:opol-gegenbauer-recurrence.
2. Theo các hàm sinh, $H_n(-x)$ và $L_n^{(\alpha)}(0)$ bằng gì?
3. Với $x$ thực và $0 < r < 1$, @eq:opol-mehler cho giá trị nào của $\sum_{n} \frac{H_n(x)^2}{2^n n!} r^n$? Điều gì xảy ra khi $r \to 1$?
:::
