---
title: "Hàm digamma tại các điểm hữu tỉ"
source: content/N23-special-functions-asymptotics-approximation/01-gamma-and-beta/05-gmfn-gauss-digamma.md
source_hash: "eebe36dd"
translator: agent
reviewed_by: ""
---

## Định lý Gauss

Tại $z = \frac12$ chuỗi của hàm digamma có giá trị $-\gamma - 2 \ln 2$ (@ex:gmfn-digamma-values). Gauss đã chỉ ra rằng $\psi$ có một công thức hữu hạn tại mọi số hữu tỉ không phải là cực điểm. Vì $\psi(z + 1) = \psi(z) + \frac1z$, chỉ cần biết $\psi(\frac pq)$ với $0 < p < q$.

::: theorem thm:gmfn-gauss-digamma (Gauss) {lean="none: Mathlib không có định lý này"}
Cho $p$ và $q$ là các số nguyên với $0 < p < q$. Khi đó
$$ \psi \Big( \frac pq \Big) = -\gamma - \ln q - \frac\pi2 \cot \frac{\pi p}{q} + \frac12 \sum_{k=1}^{q-1} \cos \frac{2\pi k p}{q} \, \ln \Big( 2 - 2 \cos \frac{2\pi k}{q} \Big) . $$ {#eq:gmfn-gauss-digamma}
:::

Đây là **định lý Gauss về hàm digamma**. Kế hoạch như sau. Số $\psi(\frac pq) + \gamma$ là tổng của một chuỗi. Ta đưa các lũy thừa của $y$ vào chuỗi này, và với $y < 1$ ta có thể tách nó thành hai chuỗi. Cả hai chuỗi đều là lôgarit: chuỗi thứ nhất một cách trực tiếp, còn chuỗi thứ hai nhờ các căn bậc $q$ của đơn vị. Khi đó giới hạn $y \to 1$ tồn tại đối với từng số hạng. Cuối cùng ta lấy phần thực.

::: proof
Đặt $\omega = e^{2\pi i/q}$. Theo @eq:gmfn-digamma-shifted với $z = \frac pq$,
$$ \psi \Big( \frac pq \Big) + \gamma = \sum_{n=0}^{\infty} c_n , \qquad c_n = \frac{1}{n + 1} - \frac{q}{qn + p} . $$

*Một chuỗi lũy thừa.* Với $0 < y < 1$ đặt $A(y) = \sum_{n \ge 0} c_n y^{qn + p}$. Biểu thức này là $y^p$ nhân với một chuỗi lũy thừa theo $x = y^q$, và $\sum c_n$ hội tụ. Vậy định lý Abel (@thm:abel) cho $A(y) \to \psi(\frac pq) + \gamma$ khi $y \to 1^-$.

*Hai phần với $y < 1$.* Chuỗi của lôgarit cho phần thứ nhất
$$ \sum_{n=0}^{\infty} \frac{y^{qn + p}}{n + 1} = y^{p - q} \sum_{n=1}^{\infty} \frac{y^{qn}}{n} = -y^{p - q} \ln (1 - y^q) . $$
Phần thứ hai là $\sum \frac{q}{j} y^j$ lấy theo tất cả các $j \ge 1$ sao cho $j \equiv p$ theo môđun $q$. Tổng $\sum_{k=0}^{q-1} \omega^{k(j - p)}$ bằng $q$ với các $j$ này và bằng 0 với các $j$ khác, nên
$$ \sum_{n=0}^{\infty} \frac{q \, y^{qn + p}}{qn + p} = \sum_{j=1}^{\infty} \frac{y^j}{j} \sum_{k=0}^{q-1} \omega^{k(j - p)} = \sum_{k=0}^{q-1} \omega^{-kp} \sum_{j=1}^{\infty} \frac{(\omega^k y)^j}{j} = -\sum_{k=0}^{q-1} \omega^{-kp} \operatorname{Log}(1 - \omega^k y) , $$
theo @prop:cps-log-series. Tổng theo $k$ là hữu hạn, nên ta có thể đổi thứ tự của hai tổng. Ta viết riêng số hạng với $k = 0$:
$$ A(y) = -y^{p - q} \ln (1 - y^q) + \ln (1 - y) + \sum_{k=1}^{q-1} \omega^{-kp} \operatorname{Log}(1 - \omega^k y) . $$

*Giới hạn.* Tổng của hai số hạng đầu là $-\ln \frac{1 - y^q}{1 - y} + (1 - y^{p - q}) \ln (1 - y^q)$. Khi $y \to 1^-$, thương tiến tới $q$. Giá trị tuyệt đối của thừa số $1 - y^{p - q}$ không vượt quá một hằng số nhân với $1 - y^q$, nên số hạng thứ hai tiến tới 0. Với $1 \le k \le q - 1$ số $1 - \omega^k$ có phần thực dương, và $\operatorname{Log}$ liên tục tại đó. Do đó
$$ \psi \Big( \frac pq \Big) = -\gamma - \ln q + \sum_{k=1}^{q-1} \omega^{-kp} \operatorname{Log}(1 - \omega^k) . $$ {#eq:gmfn-gauss-complex}

*Phần thực.* Với $0 < \theta < 2\pi$ ta có $1 - e^{i\theta} = 2 \sin \frac\theta2 \, e^{i(\theta - \pi)/2}$, và $\frac{\theta - \pi}{2}$ thuộc $(-\frac\pi2, \frac\pi2)$. Vậy $\operatorname{Log}(1 - e^{i\theta}) = \ln (2 \sin \frac\theta2) + \frac{i(\theta - \pi)}{2}$. Với $\theta = \frac{2\pi k}{q}$, phần thực của số hạng thứ $k$ trong @eq:gmfn-gauss-complex là
$$ \cos \frac{2\pi k p}{q} \, \ln \Big( 2 \sin \frac{\pi k}{q} \Big) + \sin \frac{2\pi k p}{q} \Big( \frac{\pi k}{q} - \frac\pi2 \Big) . $$
Vì $4 \sin^2 \frac{\pi k}{q} = 2 - 2 \cos \frac{2\pi k}{q}$, hạng tử thứ nhất là số hạng trong định lý.

Đối với hạng tử thứ hai, đặt $\rho = \omega^p$. Vì $0 < p < q$ nên $\rho \ne 1$ và $\rho^q = 1$. Vậy $\sum_{k=1}^{q-1} \rho^k = -1$, và
$$ (\rho - 1) \sum_{k=1}^{q-1} k \rho^k = (q - 1) \rho^q - \sum_{k=1}^{q-1} \rho^k = q , \qquad \sum_{k=1}^{q-1} k \rho^k = \frac{q}{\rho - 1} = -\frac q2 - \frac{iq}{2} \cot \frac{\pi p}{q} . $$
Lấy phần ảo, ta được $\sum_k \sin \frac{2\pi kp}{q} = 0$ và $\sum_k k \sin \frac{2\pi kp}{q} = -\frac q2 \cot \frac{\pi p}{q}$. Vậy tổng của các hạng tử thứ hai là $\frac\pi q \cdot \big( -\frac q2 \cot \frac{\pi p}{q} \big) = -\frac\pi2 \cot \frac{\pi p}{q}$.
:::

::: example ex:gmfn-gauss-thirds (Một phần ba và một phần tư)
Với $q = 3$ và $p = 1$, cả hai côsin $\cos \frac{2\pi}{3}$ và $\cos \frac{4\pi}{3}$ đều bằng $-\frac12$, và cả hai lôgarit đều bằng $\ln 3$. Vậy
$$ \psi \big( \tfrac13 \big) = -\gamma - \ln 3 - \frac{\pi}{2 \sqrt3} - \frac12 \ln 3 = -\gamma - \frac{\pi}{2\sqrt3} - \frac32 \ln 3 = -3.1320337800 . $$
Với $q = 4$ và $p = 1$ các côsin là $0, -1, 0$, và lôgarit ứng với $k = 2$ là $\ln 4$. Vậy
$$ \psi \big( \tfrac14 \big) = -\gamma - \ln 4 - \frac\pi2 - \frac12 \ln 4 = -\gamma - \frac\pi2 - 3 \ln 2 = -4.2274535334 . $$
Với $q = 7$ và $p = 2$ tổng có sáu số hạng, và một chương trình cho $\psi(\frac27) = -3.6855180$.
:::

## Các chuỗi có số hạng hữu tỉ

Một chuỗi hội tụ $\sum \frac{P(n)}{Q(n)}$ với các đa thức $P$ và $Q$ là tổng của các phân thức đơn giản. Nếu các không điểm của $Q$ đều đơn, thì hàm digamma cho giá trị của chuỗi.

::: corollary cor:gmfn-rational-series (Tổng của các hàm hữu tỉ) {lean="none: Mathlib không có công thức này"}
Cho $b_1, \dots, b_r$ là các số phức khác nhau từng đôi một và không thuộc $\{0, -1, -2, \dots\}$. Cho $c_1, \dots, c_r$ là các số phức với $\sum_i c_i = 0$. Khi đó
$$ \sum_{n=0}^{\infty} \sum_{i=1}^{r} \frac{c_i}{n + b_i} = -\sum_{i=1}^{r} c_i \, \psi(b_i) , $$ {#eq:gmfn-rational-series}
và chuỗi theo $n$ hội tụ tuyệt đối.
:::

::: proof
Vì $\sum_i c_i = 0$, số hạng thứ $n$ là $\sum_i c_i \big( \frac{1}{n + b_i} - \frac{1}{n + 1} \big)$. Với mỗi $i$, chuỗi có số hạng $\frac{1}{n + b_i} - \frac{1}{n + 1}$ hội tụ tuyệt đối, và tổng của nó là $-(\psi(b_i) + \gamma)$ theo @eq:gmfn-digamma-shifted. Ta nhân với $c_i$ và cộng theo $i$. Tổng của các số $c_i \gamma$ bằng 0.
:::

Nếu tất cả các $b_i$ đều hữu tỉ, thì @thm:gmfn-gauss-digamma biến tổng thành một biểu thức hữu hạn với $\pi$ và với các lôgarit. Hằng số Euler triệt tiêu. Nếu $Q$ có các không điểm cấp cao hơn, thì các phân thức đơn giản $\frac{1}{(n + b)^{m+1}}$ cho các giá trị của [[polygamma-function|các hàm polygamma]] theo @eq:gmfn-polygamma.

::: example ex:gmfn-rational-series (Hai chuỗi)
1. Khai triển thành phân thức đơn giản là $\frac{1}{(3n + 1)(3n + 2)} = \frac13 \big( \frac{1}{n + 1/3} - \frac{1}{n + 2/3} \big)$. Công thức phản xạ @eq:gmfn-digamma-reflection cho
$$ \sum_{n=0}^{\infty} \frac{1}{(3n + 1)(3n + 2)} = \frac{\psi(\frac23) - \psi(\frac13)}{3} = \frac\pi3 \cot \frac\pi3 = \frac{\pi}{3\sqrt3} = 0.6045997881 . $$
2. Với một không điểm kép, ta tính được $\frac{1}{(n + 1)^2 (2n + 1)} = \frac{2}{n + 1/2} - \frac{2}{n + 1} - \frac{1}{(n + 1)^2}$. Vậy
$$ \sum_{n=0}^{\infty} \frac{1}{(n + 1)^2 (2n + 1)} = 2 \big( \psi(1) - \psi(\tfrac12) \big) - \psi'(1) = 4 \ln 2 - \frac{\pi^2}{6} = 1.1276547 . $$
:::

::: check chk:gmfn-gauss-digamma
1. Tính $\psi(\frac34)$ từ $\psi(\frac14)$ mà không dùng định lý.
2. Kiểm tra @eq:gmfn-gauss-digamma với $q = 2$ và $p = 1$.
3. Có thể tính $\sum_{n \ge 0} \frac{1}{n + 1/3}$ bằng @cor:gmfn-rational-series không?
:::
