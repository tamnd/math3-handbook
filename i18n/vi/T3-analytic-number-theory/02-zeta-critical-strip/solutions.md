---
title: "Lời giải"
source: content/T3-analytic-number-theory/02-zeta-critical-strip/solutions.md
source_hash: "fca85e7d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:anzf-opening
1. Thừa số là $X(-3) = 2 (2\pi)^{-4} \sin(-\frac{3\pi}{2}) \, \Gamma(4) = \frac{12}{16\pi^4}$, vì $\sin(-\frac{3\pi}{2}) = 1$. Vậy $\zeta(-3) = \frac{3}{4\pi^4} \cdot \frac{\pi^4}{90} = \frac{1}{120}$.
2. Số liên hợp $0.7 - 100i$, và các điểm đối xứng $0.3 - 100i$ và $0.3 + 100i$.
3. Với $s = \frac12 + it$, điểm $1 - s = \frac12 - it$ nằm trên cùng đường thẳng đó, và $\zeta(1 - s) = \overline{\zeta(s)}$. Vậy phương trình chỉ nói rằng $|X(s)| = 1$.
:::

::: answer chk:anzf-poisson
1. $\theta(\frac19) = \sqrt9 \, \theta(9) = 3 (1 + 2e^{-9\pi} + \cdots) = 3.0000$, vì $e^{-9\pi} < 10^{-12}$.
2. Hàm $g(x) = f(cx)$ cũng thỏa mãn các giả thiết, với một hằng số khác, và $\hat g(n) = \frac1c \hat f(\frac nc)$. Vậy $\sum_n f(cn) = \frac1c \sum_n \hat f(\frac nc)$.
3. Cả hai vế bằng $0$. Trong mỗi tổng, các số hạng ứng với $n$ và $-n$ triệt tiêu nhau, và số hạng ứng với $n = 0$ bằng $0$.
:::

::: answer chk:anzf-euler-maclaurin
1. Giá trị là $1 + \frac{2^{-2}}{2} + \frac{2^{-3}}{2} + \frac{3}{12} \cdot 2^{-4} = 1 + 0.125 + 0.0625 + 0.015625 = 1.203125$. Cận là $|T_2| = \frac{1}{720} \cdot 3 \cdot 4 \cdot 5 \cdot 2^{-6} = 0.0013$. Giá trị đúng là $1.2020569\ldots$, nên sai số là $0.0011$.
2. $\gamma = \frac12 + \int_1^\infty \frac{\{x\} - \{x\}^2}{x^3} \, dx$.
3. $m = 4$, vì đạo hàm cấp bốn của $f$ bằng $0$. Khi đó công thức là chính xác.
:::

::: answer chk:anzf-stirling
1. Theo @eq:anzf-gamma-size, độ lớn vào khoảng $\sqrt{2\pi} \cdot 100^{5/2} \, e^{-50\pi}$. Lôgarit cơ số $10$ của nó là $0.399 + 5 - 68.219 = -62.82$. Vậy độ lớn là $1.5 \cdot 10^{-63}$, và có $62$ chữ số không ngay sau dấu chấm thập phân.
2. Điểm này nằm trên trục thực âm, nơi $\arg z = \pi$ và $\delta$ sẽ phải bằng $0$. Định lý không bao gồm tia này.
3. Trên mọi đường thẳng với $\sigma > \frac12$, vì ở đó số mũ $\frac12 - \sigma$ âm.
:::

::: answer chk:anzf-growth
1. $\zeta(\frac34 + it) = O_\varepsilon(|t|^{1/8 + \varepsilon})$.
2. Không vượt quá $5$. Giả thiết về độ tăng đúng với $c = 1 < \pi$, vì $|t| \le e^{|t|}$.
3. Có một cực điểm tại $s = 1$ trong dải này, nên $\zeta$ không chỉnh hình ở đó. Ngoài ra, $\zeta$ không bị chặn trên cạnh $\sigma = -1$.
:::

::: answer chk:anzf-product
1. Từ $\xi(s) = \xi(1 - s)$ ta được $\frac{\xi'}{\xi}(\frac12) = -\frac{\xi'}{\xi}(\frac12)$, và $\xi(\frac12) > 0$. Vậy giá trị này là $0$.
2. Tại $s = -2m$, vế trái có một cực điểm với thặng dư $1$. Ở vế phải, cực điểm này đến từ $-\frac12 \frac{\Gamma'}{\Gamma}(\frac s2 + 1)$. Tổng theo $\rho$ không có số hạng nào ứng với không điểm này.
3. Với $0 < t < \gamma_\rho$, mỗi thừa số còn thiếu $\frac{\gamma_\rho^2 - t^2}{\gamma_\rho^2 + 1/4}$ nằm giữa $0$ và $1$. Không có các thừa số này, tích quá lớn.
:::

::: answer chk:anzf-mean-square
1. $\zeta(4) = \frac{\pi^4}{90} = 1.0823\ldots$
2. @lem:anzf-approximation cần $|t| \le 2x$, và với $x = T$ điều này là $|t| \le 2T$.
3. $a_n = \mu(n)$, vì $\frac{1}{\zeta(s)} = \sum \mu(n) n^{-s}$ với $\sigma > 1$. Trung bình là $\sum \mu(n)^2 n^{-4} = \frac{\zeta(4)}{\zeta(8)}$.
:::

::: answer chk:anzf-values
1. Không điểm này nằm dưới $14.2$, nên cặp của nó đóng góp ít nhất là $\frac{1}{1/4 + 14.2^2} = 0.00494$. Phần còn lại cho mọi không điểm khác nhỏ hơn $0.0231 - 0.0049 = 0.0182$. Vậy $\frac{2}{1 + \gamma_\rho^2} < 0.0182$, và $|\gamma_\rho| > 10.4$.
2. Ta chỉ biết vài không điểm. Nếu các số hạng chưa biết có thể âm, thì chúng có thể bù lại một số hạng lớn của một không điểm thấp.
3. Dương trên $(1, \infty)$, âm trên $(0, 1)$ theo @eq:anzf-negative, và âm trên $(-2, 0)$. Không có không điểm nào trong $(-2, 0]$, và $\zeta(0) = -\frac12$.
:::

::: answer chk:anzf-computing
1. Chẳng hạn $K = 15$ và $N = 1100$, lớn hơn $\frac{|t|}{2}$ một chút. Sau đó cận ở bước 4 cho biết như vậy đã đủ hay chưa.
2. Không. Hai không điểm cấp lẻ, hoặc một không điểm cấp chẵn, không cho lần đổi dấu nào giữa các điểm của lưới. Hàm $Z$ cũng không cho thấy gì về các không điểm ngoài đường tới hạn.
3. $m = \lfloor \sqrt{1000/2\pi} \rfloor = \lfloor 12.6 \rfloor = 12$.
:::

## Bài tập

::: solution exr:anzf-zeta-half
1. Đặt $T = a_0 - a_1 + a_2 - \cdots$. Chuỗi với các $\Delta a_j$ là $T - (a_1 - a_2 + a_3 - \cdots) = T - (a_0 - T) = 2T - a_0$. Vậy $T = \frac12 a_0 + \frac12 (\Delta a_0 - \Delta a_1 + \cdots)$.
2. Dùng điều này bốn lần, ta được
$$ T = \tfrac12 a_0 + \tfrac14 \Delta a_0 + \tfrac18 \Delta^2 a_0 + \tfrac1{16} \Delta^3 a_0 + \tfrac1{16} \big( \Delta^4 a_0 - \Delta^4 a_1 + \cdots \big) . $$
Biểu thức trong ngoặc cuối nằm giữa $0$ và $\Delta^4 a_0$, vì các số hạng của nó giảm về $0$ và có dấu xen kẽ. Từ $a_0, \dots, a_4$, tức là $n = 10, \dots, 14$, ta tìm được $a_0 = 0.31622777$, $\Delta a_0 = 0.01471642$, $\Delta^2 a_0 = 0.00188021$, $\Delta^3 a_0 = 0.00036904$ và $\Delta^4 a_0 = 0.00009404$. Vậy $T$ nằm giữa $0.16205108$ và $0.16205696$. Các số hạng với $n \le 9$ có tổng $0.76695321$, và số hạng ứng với $n = 10$ có dấu $-$. Vậy $S = 0.76695321 - T$ nằm giữa $0.604896$ và $0.604903$.
3. $\zeta(\frac12) = -\frac{S}{\sqrt2 - 1} = -(1 + \sqrt2) S$. Số này nằm giữa $-1.460365$ và $-1.460347$. Vậy $\zeta(\frac12) = -1.46036$ với sai số dưới $2 \cdot 10^{-5}$. Giá trị đúng là $-1.4603545\ldots$
:::

::: solution exr:anzf-factor-line
Tại $s = \frac12 + it$, hai đối số trong @eq:anzf-factor-symmetric là $\frac{1 - s}{2} = \frac14 - \frac{it}{2}$ và $\frac s2 = \frac14 + \frac{it}{2}$. Chúng liên hợp với nhau, nên các giá trị gamma của chúng liên hợp và có cùng giá trị tuyệt đối. Thừa số $\pi^{s - 1/2} = \pi^{it}$ có giá trị tuyệt đối $1$. Vậy $|X(\frac12 + it)| = 1$.
:::

::: solution exr:anzf-minus-one-line
Theo @eq:anzf-factor, $|\zeta(-1 + it)| = |X(-1 + it)| \, |\zeta(2 - it)|$. Theo @prop:anzf-factor-size, thừa số thứ nhất chia cho $t^{3/2}$ tiến tới $(2\pi)^{-3/2} = 0.0635$. Phần đầu của Mục 2.1 chứng tỏ $\frac{\zeta(4)}{\zeta(2)} \le |\zeta(2 - it)| \le \zeta(2)$. Vậy ta có thể lấy
$$ c = \frac{1}{(2\pi)^{3/2}} \cdot \frac{\zeta(4)}{\zeta(2)} = 0.0417\ldots , \qquad C = \frac{\zeta(2)}{(2\pi)^{3/2}} = 0.1044\ldots $$
:::

::: solution exr:anzf-negative-odd
Tích $s (s + 1) \cdots (s + 2k + 1)$ trong @eq:anzf-em-remainder chứa thừa số $s + 2k - 1$, và thừa số này bằng $0$ tại $s = 1 - 2k$. Tích phân hội tụ, vì $\sigma = 1 - 2k > -2k - 1$. Vậy $R_k = 0$. Với $N = 1$, tổng thứ nhất là tổng rỗng. Trong $T_j$, tích $s (s + 1) \cdots (s + 2j - 2)$ có $2j - 1$ thừa số, từ $-(2k - 1)$ tới $-(2k - 2j + 1)$. Vậy với $1 \le j \le k$
$$ T_j = - \frac{B_{2j}}{(2j)!} \cdot \frac{(2k - 1)!}{(2k - 2j)!} = - \frac{1}{2k} \binom{2k}{2j} B_{2j} . $$
Hai số hạng đầu là $\frac{1}{s - 1} = -\frac{1}{2k} B_0$ và $\frac12 = -\frac{1}{2k} \binom{2k}{1} B_1$. Các số Bernoulli có chỉ số lẻ khác bằng $0$. Vậy
$$ \zeta(1 - 2k) = - \frac{1}{2k} \sum_{i = 0}^{2k} \binom{2k}{i} B_i = - \frac{B_{2k}}{2k} , $$
vì tổng này là $B_{2k}(1) = B_{2k}$. Đây là @prop:gz-zeta-bernoulli với $n = 2k$ chẵn.
:::

::: solution exr:anzf-trivial-zeros
Một không điểm cấp $m$ của $\zeta$ là một cực điểm đơn của $\frac{\zeta'}{\zeta}$ với thặng dư $m$, và một cực điểm cấp $m$ của $\zeta$ cho thặng dư $-m$. Vậy ta tìm các cực điểm ở vế phải của @eq:anzf-log-derivative.

- Số hạng $-\frac{1}{s - 1}$ có thặng dư $-1$ tại $s = 1$. Đây là cực điểm của $\zeta$.
- Tổng theo $\rho$ hội tụ đều địa phương ngoài các không điểm $\rho$, nên các cực điểm của nó là các điểm $\rho$, và chúng nằm trong dải tới hạn.
- Hàm $\frac{\Gamma'}{\Gamma}(z)$ có các cực điểm đơn tại $z = 0, -1, -2, \dots$ với thặng dư $-1$, vì $\Gamma$ có các cực điểm đơn ở đó và không có không điểm. Với $z = \frac s2 + 1 = 1 - m$ ta được $s = -2m$ với $m \ge 1$. Ở gần điểm này $z + m - 1 = \frac{s + 2m}{2}$. Vậy $-\frac12 \frac{\Gamma'}{\Gamma}(\frac s2 + 1)$ có dáng điệu như $\frac12 \cdot \frac{2}{s + 2m}$ và có thặng dư $1$.

Vậy các không điểm ở ngoài dải tới hạn là $-2, -4, -6, \dots$, và mỗi không điểm có cấp $1$. Tại $s = 0$ không có cực điểm, vì $\Gamma$ không có cực điểm tại $1$.
:::

::: solution exr:anzf-theta-half
1. Dùng @eq:anzf-theta-shift với $a = \frac12$ và $\frac1t$ thay cho $t$. Vì $e(\frac n2) = (-1)^n$,
$$ \theta_2\big( \tfrac1t \big) = \sqrt t \sum_{n \in \mathbb{Z}} (-1)^n e^{-\pi n^2 t} . $$
2. $\theta(\frac t4) = \sum_n e^{-\pi (n/2)^2 t}$. Các số chẵn $n = 2m$ cho $\theta(t)$, và các số lẻ $n = 2m + 1$ cho $\sum_m e^{-\pi (m + 1/2)^2 t} = \theta_2(t)$.
3. Theo phần 1, $\sqrt t \, \theta_2(t) = \sum_n (-1)^n e^{-\pi n^2/t}$. Khi $t \to 0$, mọi số hạng với $n \neq 0$ tiến tới $0$, và với $t \le 1$ tổng của chúng có giá trị tuyệt đối không vượt quá $2 \sum_{n \ge 1} e^{-\pi n/t}$, một lượng tiến tới $0$. Vậy giới hạn là $1$.
:::

::: solution exr:anzf-pl-strip
1. $\exp(\pi i s) = e^{-\pi t} (\cos \pi\sigma + i \sin \pi\sigma)$. Phần thực của tích của $-i$ với số này là $e^{-\pi t} \sin \pi\sigma$. Vậy $|f(\sigma + it)| = \exp(e^{-\pi t} \sin \pi\sigma)$.
2. Trên các đường thẳng $\sigma = k$ và $\sigma = k + 1$, sin bằng $0$, nên $|f| = 1$ ở đó với mỗi $k$. Với $k$ chẵn, sin dương ở giữa hai đường này, và $|f| \to \infty$ khi $t \to -\infty$. Với $k$ lẻ, sin âm, và $|f| < 1$ ở bên trong. Vậy câu trả lời là: đúng các số $k$ chẵn.
3. Giả thiết về độ tăng. Trên đường thẳng chính giữa của một dải như vậy, $\log|f| = e^{\pi|t|}$ với $t < 0$. Vậy @eq:anzf-pl-growth cần $c \ge \pi$, còn định lý cần $c < \frac{\pi}{b - a} = \pi$.
:::

::: solution exr:anzf-no-zero-six
Theo @eq:anzf-b-sum, $\sum_\rho \operatorname{Re} \frac1\rho = -B < 0.0231$, và mọi số hạng đều dương. Cho $\rho = \beta_\rho + i\gamma_\rho$ là một không điểm không tầm thường với $|\gamma_\rho| \le 6$. Có ba trường hợp.

- Nếu $\gamma_\rho = 0$, thì $\operatorname{Re} \frac1\rho = \frac{1}{\beta_\rho} > 1$. Số này quá lớn.
- Nếu $\gamma_\rho \neq 0$ và $\beta_\rho = \frac12$, thì $\rho$ và $\bar\rho$ là hai không điểm. Chúng đóng góp $\frac{1}{1/4 + \gamma_\rho^2} \ge \frac{1}{36.25} > 0.027$. Số này quá lớn.
- Nếu $\gamma_\rho \neq 0$ và $\beta_\rho \neq \frac12$, thì @prop:anzf-zeros cho bốn không điểm khác nhau. Như trong @prop:anzf-no-low-zero, chúng đóng góp ít nhất là $\frac{2}{1 + \gamma_\rho^2} \ge \frac{2}{37} > 0.054$. Số này quá lớn.

Vậy không có không điểm nào như thế.
:::

::: solution exr:anzf-b-value
Tại $s = 0$, vế trái của @eq:anzf-log-derivative là $\frac{\zeta'(0)}{\zeta(0)} = \log 2\pi$. Ở vế phải, $-\frac{1}{s - 1} = 1$, mỗi số hạng của tổng theo $\rho$ là $-\frac1\rho + \frac1\rho = 0$, và $\frac{\Gamma'}{\Gamma}(1) = \Gamma'(1) = -\gamma$. Vậy
$$ \log 2\pi = B + 1 + \tfrac12 \log \pi + \tfrac\gamma2 . $$
Vì $\log 2\pi - \frac12 \log \pi = \log 2 + \frac12 \log \pi = \frac12 \log 4\pi$, điều này cho $B = \frac12 \log 4\pi - 1 - \frac\gamma2$.
:::

::: solution exr:anzf-divergent
Giả sử $\sum_\rho \frac{1}{|\rho|} = M < \infty$. Khi đó $b = \sum_\rho \frac1\rho$ hội tụ tuyệt đối, và @eq:anzf-product trở thành $\xi(s) = \frac12 e^{(B + b) s} \prod_\rho (1 - \frac s\rho)$. Vì $|1 - \frac s\rho| \le 1 + \frac{|s|}{|\rho|} \le e^{|s|/|\rho|}$, tích này có giá trị tuyệt đối không vượt quá $e^{M|s|}$. Vậy $\log \xi(\sigma) \le (|B + b| + M) \sigma$ với $\sigma \ge 2$. Nhưng $\frac{\log \xi(\sigma)}{\sigma} \to \infty$ theo @lem:anzf-xi-order. Mâu thuẫn này chứng tỏ rằng tổng phân kỳ.
:::

::: solution exr:anzf-unbounded
1. Chuỗi cho $S \le \zeta(\sigma)$. Để chứng minh chiều ngược lại, viết $\zeta(s)^k = \sum_n d_k(n) n^{-s}$, trong đó $d_k(n) \ge 1$ là số cách viết $n$ thành một tích có thứ tự của $k$ thừa số. Chuỗi này hội tụ tuyệt đối với $\sigma > 1$. Trung bình của $|\zeta(\sigma + it)|^{2k}$ không vượt quá $S^{2k}$, nên @prop:anzf-mean-dirichlet cho
$$ \sum_{n = 1}^\infty d_k(n)^2 n^{-2\sigma} \le S^{2k} . $$
Cố định $N \ge 2$ và chọn $L$ với $2^L \ge N$. Khi đó $\big( \sum_{n \le N} n^{-\sigma} \big)^k = \sum_n c_n n^{-\sigma}$, trong đó $c_n \le d_k(n)$ là số các tích có mọi thừa số không vượt quá $N$. Nếu $c_n \neq 0$, thì $n$ chỉ có các ước nguyên tố $p \le N$, mỗi ước có số mũ không vượt quá $kL$, vì $p^e \le N$ cho $e \le L$. Vậy có nhiều nhất $(kL + 1)^N$ số $c_n$ khác $0$. Theo bất đẳng thức Cauchy-Schwarz
$$ \Big( \sum_{n \le N} n^{-\sigma} \Big)^{2k} \le (kL + 1)^N \sum_n d_k(n)^2 n^{-2\sigma} \le (kL + 1)^N S^{2k} . $$
Lấy căn bậc $2k$ rồi cho $k \to \infty$. Vì $(kL + 1)^{N/2k} \to 1$, ta được $\sum_{n \le N} n^{-\sigma} \le S$. Bây giờ cho $N \to \infty$. Vậy $\zeta(\sigma) \le S$.
2. Giả sử $|\zeta(\frac12 + it)| \le M_1$ với $t \ge 1$. Trong nửa dải $\frac12 \le \sigma \le 2$, $t \ge 1$, hàm $\zeta$ chỉnh hình, và nó tăng nhiều nhất như một đa thức theo @cor:anzf-polynomial-growth. Trên $\sigma = 2$, giá trị tuyệt đối của nó không vượt quá $\zeta(2)$, và nó bị chặn trên đoạn tại $t = 1$. Vậy @thm:anzf-phragmen-lindelof cho một hằng số $M$ với $|\zeta(s)| \le M$ trong nửa dải. Theo phần 1, $\zeta(\sigma) \le M$ với mọi $\sigma$ trong $(1, 2]$. Nhưng $\zeta(\sigma) \to \infty$ khi $\sigma \to 1^+$. Điều này vô lý.
:::

::: solution exr:anzf-three-lines
Cho $\eta > 0$, và đặt $m_1 = M(a) + \eta$ và $m_2 = M(b) + \eta$. Hai số này dương. Đặt
$$ g(s) = f(s) \, m_1^{-\frac{b - s}{b - a}} \, m_2^{-\frac{s - a}{b - a}} . $$
Hai lũy thừa này là các hàm mũ của $s$, nên $g$ liên tục trong dải đóng và chỉnh hình ở bên trong. Giá trị tuyệt đối của mỗi lũy thừa chỉ phụ thuộc vào $\sigma$, nên $|g(s)| = |f(s)| \, m_1^{-(b - \sigma)/(b - a)} m_2^{-(\sigma - a)/(b - a)}$. Lượng này bị chặn trong dải, vì $f$ bị chặn. Với $\sigma = a$ nó là $\frac{|f(s)|}{m_1} \le 1$, và với $\sigma = b$ nó là $\frac{|f(s)|}{m_2} \le 1$. Theo @thm:anzf-phragmen-lindelof, $|g| \le 1$ trong dải. Vậy $|f(s)|^{b - a} \le m_1^{b - \sigma} m_2^{\sigma - a}$. Cho $\eta \to 0$ và lấy cận trên đúng theo $t$.
:::

::: solution exr:anzf-xi-derivative
Cho $\sigma \ge 1$. Khi đó $\xi(s) \neq 0$, vì mọi không điểm của $\xi$ nằm trong dải mở. Theo @eq:anzf-xi-log-derivative và @eq:anzf-b-sum,
$$ \operatorname{Re} \frac{\xi'}{\xi}(s) = B + \sum_\rho \operatorname{Re} \frac{1}{s - \rho} + \sum_\rho \operatorname{Re} \frac1\rho = \sum_\rho \frac{\sigma - \beta_\rho}{|s - \rho|^2} . $$
Mọi số hạng đều dương, vì $\beta_\rho < 1 \le \sigma$, và có ít nhất một không điểm. Vậy $\xi'(s) \neq 0$. Với $\sigma \le 0$, dùng $\xi'(s) = -\xi'(1 - s)$, suy ra từ $\xi(s) = \xi(1 - s)$. Điểm $1 - s$ có phần thực ít nhất là $1$, nên ta lại có $\xi'(s) \neq 0$.
:::

::: solution exr:anzf-fourth-moment
Với $\sigma > 1$, chuỗi $\zeta(s)^2 = \sum_n \tau(n) n^{-s}$ hội tụ tuyệt đối, trong đó $\tau(n)$ là số ước của $n$. Theo @prop:anzf-mean-dirichlet với $a_n = \tau(n)$, trung bình của $|\zeta(\sigma + it)|^4$ tiến tới $\sum_n \tau(n)^2 n^{-2\sigma}$. Hàm $\tau^2$ là hàm nhân tính với $\tau(p^k)^2 = (k + 1)^2$, nên theo @thm:ands-euler-product tổng này là tích theo các số nguyên tố của $\sum_k (k + 1)^2 x^k$ với $x = p^{-2\sigma}$. Lấy đạo hàm $\frac{x}{(1 - x)^2} = \sum_{k \ge 0} (k + 1) x^{k + 1}$, ta được
$$ \sum_{k = 0}^\infty (k + 1)^2 x^k = \frac{1 + x}{(1 - x)^3} = \frac{1 - x^2}{(1 - x)^4} . $$
Tích của các thừa số $(1 - p^{-2\sigma})^{-4}$ là $\zeta(2\sigma)^4$, và tích của các thừa số $1 - p^{-4\sigma}$ là $\frac{1}{\zeta(4\sigma)}$.
:::

::: hint exr:anzf-riemann-memoir
Trước tiên hãy tìm các khẳng định sau: phép thác triển, phương trình hàm với hai chứng minh, và hàm $\xi$ với chuỗi lũy thừa của nó. Sau đó hãy tìm số các không điểm tới độ cao $T$, câu nói về phần thực của chúng, và tích theo các không điểm. Cuối cùng là công thức cho số các số nguyên tố với một tổng theo các không điểm, và phép so sánh $\pi(x)$ với tích phân lôgarit. Hãy xếp chúng vào ba danh sách: được chứng minh trong công trình, được nêu với một lý do ngắn, và được gọi là có khả năng đúng. Với các chứng minh ở ngoài công trình, hãy so sánh phương trình hàm với N5, Mục 12.7, công thức tích với @thm:anzf-product, và phép đếm không điểm cùng công thức cho các số nguyên tố với Chương 7. Câu nói về phần thực là giả thuyết Riemann, và tính đến tháng 12 năm 2026 nó chưa có chứng minh nào đã được bình duyệt.
:::

::: hint exr:anzf-siegel
1. Một công thức là một khai triển của $\zeta(s)$ với $t$ lớn, và các số hạng đầu của nó là @eq:anzf-riemann-siegel. Công thức kia viết $\zeta(s)$ bằng hai tích phân dọc theo các đường thẳng trong mặt phẳng.
2. Trước hết hãy chứng tỏ rằng $X(\frac12 + it) = e^{-2i\vartheta(t)}$: so sánh $Z(t) = e^{i\vartheta(t)} \zeta(\frac12 + it)$ với liên hợp của nó, hoặc dùng @eq:anzf-factor-symmetric. Sau đó nhân công thức với $e^{i\vartheta(t)}$. Hai tổng trở thành hai số liên hợp, và $2 \operatorname{Re} (n^{-1/2} e^{i\vartheta(t) - it \log n})$ là một số hạng của tổng trong @eq:anzf-riemann-siegel.
:::

::: solution exr:anzf-compute
Với $K$ cố định, cận @eq:anzf-em-bound là $N^{-2K - 3/2}$ nhân với một số không phụ thuộc vào $N$. Vậy cận này giảm theo $N$, và một phép tìm kiếm bằng cách chia đôi tìm được $N$ nhỏ nhất (`LeastN` trong chương trình).

| $K$ | $N$ nhỏ nhất | cận | số bước $N + K$ |
|---|---|---|---|
| $5$ | $1341$ | $4.98 \cdot 10^{-11}$ | $1346$ |
| $10$ | $484$ | $4.84 \cdot 10^{-11}$ | $494$ |
| $20$ | $279$ | $4.70 \cdot 10^{-11}$ | $299$ |

Cả ba lựa chọn cho $\zeta(\frac12 + 1000i) = 0.3563343672 + 0.9319978312i$, và $|\zeta(\frac12 + 1000i)| = 0.9977946375$. Lựa chọn $K = 20$ cần ít công sức nhất.
:::

::: solution exr:anzf-lean
Định lý thứ nhất dùng một chiều của sự tương đương và các giá trị tại các không điểm tầm thường, và định lý thứ hai dùng hai định lý của thư viện bằng phản chứng.

```lean
import Mathlib

theorem zeros_left :
    {s : ℂ | riemannZeta s = 0 ∧ s.re ≤ 0} =
      Set.range (fun n : ℕ => (-2 * (n + 1) : ℂ)) := by
  ext s
  constructor
  · rintro ⟨h0, hs⟩
    obtain ⟨n, hn⟩ := (riemannZeta_eq_zero_iff_of_re_nonpos hs).mp h0
    exact ⟨n, hn.symm⟩
  · rintro ⟨n, rfl⟩
    refine ⟨riemannZeta_neg_two_mul_nat_add_one n, ?_⟩
    have h : (-2 * ((n : ℂ) + 1)).re = -2 * ((n : ℝ) + 1) := by simp
    show (-2 * ((n : ℂ) + 1)).re ≤ 0
    rw [h]
    have : (0 : ℝ) ≤ n := Nat.cast_nonneg n
    linarith

theorem other_zeros {s : ℂ} (h0 : riemannZeta s = 0)
    (h : ∀ n : ℕ, s ≠ -2 * (n + 1)) : 0 < s.re ∧ s.re < 1 := by
  constructor
  · by_contra hs
    obtain ⟨n, hn⟩ := (riemannZeta_eq_zero_iff_of_re_nonpos (not_lt.mp hs)).mp h0
    exact h n hn
  · by_contra hs
    exact riemannZeta_ne_zero_of_one_le_re (not_lt.mp hs) h0
```
:::
