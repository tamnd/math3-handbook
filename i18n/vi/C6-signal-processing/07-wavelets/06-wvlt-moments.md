---
title: "Mômen triệt tiêu"
source: content/C6-signal-processing/07-wavelets/06-wvlt-moments.md
source_hash: "3e21abf6"
translator: agent
reviewed_by: ""
---

Trên đoạn dốc của @ex:wvlt-four-taps, các chi tiết của bộ lọc bốn hệ số bằng $0$, còn các chi tiết của Haar thì không. Lý do là một phương trình của bộ lọc tại tần số $\pi$. Trong mục này $h$ là một bộ lọc như trong @thm:wvlt-cohen, và $\varphi$ và $\psi$ là các hàm của nó. Cả hai có giá bị chặn, nên mọi tích phân dưới đây đều tồn tại.

::: definition def:wvlt-vanishing-moments (Mômen triệt tiêu)
Một hàm $\psi$ có giá bị chặn có $p$ **mômen triệt tiêu** nếu
$$ \int_{\mathbb{R}} x^m \, \psi(x) \, dx = 0 \qquad \text{với } m = 0, 1, \dots, p - 1 . $$ {#eq:wvlt-moments}
:::

::: lean def:wvlt-vanishing-moments
:::

Khi đó $\psi$ trực giao với mọi đa thức bậc nhỏ hơn $p$, và mọi $\psi_{j, k}$ cũng vậy. Sóng con Haar có một mômen triệt tiêu, vì mômen bậc nhất của nó là $\int x \, \psi(x) \, dx = -\frac14$.

::: proposition prop:wvlt-strang-fix (Mômen, không điểm và đa thức) {lean="none: the equivalence of vanishing moments, zeros of m_0 and the reproduction of polynomials needs the Strang-Fix theory on L^2 of the line, which Mathlib does not have"}
Với $p \ge 1$, các điều sau tương đương.

1. Sóng con $\psi$ có $p$ mômen triệt tiêu.
2. Hàm $m_0$ có một không điểm cấp ít nhất $p$ tại $\omega = \pi$.
3. Với mọi đa thức $q$ bậc $m < p$ có một đa thức $\tilde q$ bậc $m$ với
$$ q(x) = \sum_{k \in \mathbb{Z}} \tilde q(k) \, \varphi(x - k) \qquad \text{với hầu hết } x . $$ {#eq:wvlt-polynomials}
:::

Tổng trong phần 3 có hữu hạn số hạng khác không tại mỗi $x$. Vậy gần mỗi điểm, một đa thức bậc nhỏ hơn $p$ là một tổ hợp của các bản dời của $\varphi$, dù $\varphi$ có thể trông gồ ghề.

::: proof
*1 và 2.* Biến đổi $\hat\psi$ trơn, và đạo hàm cấp $m$ của nó tại $0$ là $(-2\pi i)^m \int x^m \psi(x) \, dx$ theo @prop:ftr-derivative, dùng $m$ lần. Vậy phần 1 nói rằng $\hat\psi$ có một không điểm cấp ít nhất $p$ tại $0$. Theo @eq:wvlt-psi và @eq:wvlt-m1,
$$ \hat\psi(\xi) = m_1(\pi\xi) \, \hat\varphi\big( \tfrac\xi2 \big) = -e^{-i\pi\xi} \, \overline{m_0(\pi\xi + \pi)} \, \hat\varphi\big( \tfrac\xi2 \big) , \qquad \hat\varphi(0) = 1 . $$
Vậy không điểm của $\hat\psi$ tại $0$ và không điểm của $m_0$ tại $\pi$ có cùng cấp.

*2 kéo theo 3.* Trước hết, $\hat\varphi$ có một không điểm cấp ít nhất $p$ tại mỗi số nguyên $l \ne 0$. Viết $l = 2^r l'$ với $l'$ lẻ. Trong tích @eq:wvlt-iterate của $\hat\varphi$, thừa số $m_0(2\pi\xi/2^{r + 1})$ có tại $\xi = l$ đối số $\pi l'$, và ở đó nó có một không điểm cấp ít nhất $p$. Các thừa số khác đều trơn.

Cho $m < p$. Hàm $\sum_k (x - k)^m \varphi(x - k)$ có chu kỳ $1$. Theo @prop:psum-periodization-coefficients, hệ số Fourier với chỉ số $l$ của nó là biến đổi của $x^m \varphi(x)$ tại $l$. Theo @prop:ftr-derivative, số này là một bội của đạo hàm cấp $m$ của $\hat\varphi$ tại $l$, nên nó bằng $0$ khi $l \ne 0$. Theo @thm:fser-uniqueness,
$$ \sum_{k \in \mathbb{Z}} (x - k)^m \, \varphi(x - k) = \mu_m , \qquad \mu_m = \int_{\mathbb{R}} x^m \varphi(x) \, dx , \quad \mu_0 = 1 , $$ {#eq:wvlt-constant-sums}
với hầu hết $x$. Bây giờ viết $k = x - (x - k)$ và khai triển:
$$ \sum_k k^m \, \varphi(x - k) = \sum_{i=0}^m \binom mi x^{m - i} (-1)^i \mu_i = x^m + (\text{các số hạng bậc thấp hơn}) . $$
Vậy ánh xạ tuyến tính $\tilde q \mapsto \sum_k \tilde q(k) \varphi(x - k)$ đưa các đa thức bậc nhỏ hơn $p$ đến các đa thức cùng bậc, có cùng hệ số đầu. Ma trận của nó trong cơ sở $1, x, \dots, x^{p - 1}$ là ma trận tam giác có $1$ trên đường chéo. Vậy nó có nghịch đảo.

*3 kéo theo 1.* Chỉ có hữu hạn số hạng của @eq:wvlt-polynomials khác không ở đâu đó trên giá của $\psi$. Mỗi $\varphi(x - k)$ thuộc $V_0$ và $\psi$ thuộc $W_0$, nên $\langle \psi, q \rangle = \sum_k \tilde q(k) \langle \psi, \varphi(\cdot - k) \rangle = 0$. Với $q = x^m$, đây là @eq:wvlt-moments, sai khác một phép liên hợp.
:::

Với $p = 1$, phương trình @eq:wvlt-constant-sums nói rằng $\sum_k \varphi(x - k) = 1$. Ở đây điều này luôn đúng, vì $m_0(\pi) = 0$ theo @eq:wvlt-sum.

## Các hàm trơn có hệ số nhỏ

Theo @def:mcont-holder, một hàm là Hölder bậc $\alpha \le 1$ nếu $|f(x) - f(y)| \le K |x - y|^\alpha$. Với $\alpha > 1$, cho $m$ là số nguyên lớn nhất nhỏ hơn $\alpha$. Ta gọi $f$ là *Hölder bậc* $\alpha$ với hằng số $K$ nếu $f$ có $m$ đạo hàm liên tục và $f^{(m)}$ là Hölder bậc $\alpha - m$ với hằng số $K$. Với $\alpha = 2$, điều này đúng nếu $|f''| \le K$.

::: theorem thm:wvlt-decay (Độ lớn của các hệ số) {lean="none: the decay of wavelet coefficients of Holder functions needs the vanishing moments and the decay of the wavelet, with a Taylor bound that has no short proof from Mathlib"}
Cho $\psi$ có $p$ mômen triệt tiêu, và cho $f$ là Hölder bậc $\alpha \le p$ trên $\mathbb{R}$ với hằng số $K$. Khi đó với mọi $j$ và $k$
$$ |\langle \psi_{j, k}, f \rangle| \le C \, 2^{-j(\alpha + 1/2)} , \qquad C = K \int_{\mathbb{R}} |y|^\alpha \, |\psi(y)| \, dy . $$ {#eq:wvlt-decay}
Với $j$ và $k$ cho trước, chỉ cần $f$ thỏa mãn điều kiện trên khoảng ngắn nhất chứa $k 2^{-j}$ và giá của $\psi_{j, k}$.
:::

::: proof
Đổi biến $x = 2^{-j}(y + k)$:
$$ \langle \psi_{j, k}, f \rangle = 2^{-j/2} \int_{\mathbb{R}} \overline{\psi(y)} \, f\big( k 2^{-j} + 2^{-j} y \big) \, dy . $$
Cho $T$ là đa thức Taylor bậc $m$ của $f$ tại điểm $x_0 = k 2^{-j}$. Theo định lý Taylor, có một điểm $z$ giữa $x_0$ và $x_0 + u$ với
$$ |f(x_0 + u) - T(u)| = \frac{|u|^m}{m!} \, \big| f^{(m)}(z) - f^{(m)}(x_0) \big| \le K |u|^\alpha . $$
Với $f$ phức, dạng tích phân của phần dư cho cùng cận này. Vì $m < \alpha \le p$, hàm $\psi$ trực giao với đa thức $y \mapsto T(2^{-j} y)$. Vậy ta có thể trừ đa thức này dưới dấu tích phân. Phần còn lại không vượt quá $2^{-j/2} \cdot K 2^{-j\alpha} \int |y|^\alpha |\psi(y)| \, dy$.
:::

Vậy nhiều mômen triệt tiêu hơn thì các hệ số nhỏ hơn, nhưng chỉ trong chừng mực $f$ trơn. Một hàm có $p$ đạo hàm bị chặn nhận thừa số $2^{-p - 1/2}$ ở mỗi tỉ lệ.

*Tại một bước nhảy.* Cho $f$ trơn trừ tại một bước nhảy có độ cao $c$ tại $x_0$. Cho $\psi$ sống trên một khoảng có độ dài $D$, với $D$ là số nguyên. Ở mỗi tỉ lệ, có nhiều nhất $D$ hàm $\psi_{j, k}$ có điểm $x_0$ bên trong giá của chúng. Với các hàm này, đặt $t = 2^j x_0 - k$, ta có
$$ \langle \psi_{j, k}, f \rangle = c \, 2^{-j/2} \int_t^\infty \overline{\psi(y)} \, dy + O\big( 2^{-3j/2} \big) . $$ {#eq:wvlt-jump-size}
Vậy một số ít hệ số tại một bước nhảy chỉ giảm như $2^{-j/2}$, giống như trong @eq:wvlt-jump-third với Haar. Mọi hệ số khác tuân theo định lý (@fig:wvlt-jump).

::: figure fig:wvlt-jump {fig=c6-wvlt-jump width=0.95}
Bên trái: hàm $\sin 2\pi x$ với một bước nhảy có độ cao $1$ tại $0.3$. Bên phải: hệ số lớn nhất của mỗi tỉ lệ với sóng con bốn hệ số, trên thang các lũy thừa của $2$. Các điểm phía trên thuộc về ba sóng con gặp bước nhảy. Chúng nằm dưới một đường thẳng có hệ số góc $-\frac12$, cách nó chưa đến $4$ lần. Các điểm phía dưới thuộc về mọi sóng con khác, và chúng nằm trên một đường thẳng có hệ số góc $-\frac52$.
:::

::: example ex:wvlt-two-rates (Hai tốc độ giảm bằng số)
Với sóng con bốn hệ số, $\int \psi = \int y \, \psi = 0$ và $\int y^2 \psi(y) \, dy = -\frac{\sqrt3}{8}$. Vậy ở nơi $f$ trơn, $|\langle \psi_{j, k}, f \rangle| \approx \frac{\sqrt3}{16} \, |f''| \, 2^{-5j/2}$. Với $f = \sin 2\pi x$, giá trị lớn nhất của $|f''|$ là $4\pi^2$, cho $4.274 \cdot 2^{-5j/2}$. Ở tỉ lệ $j = 10$, số này là $1.3 \cdot 10^{-7}$. Hệ số lớn nhất tại bước nhảy trong @fig:wvlt-jump là $4.4 \cdot 10^{-3}$ ở tỉ lệ này, gấp hơn $30000$ lần.
:::

Có một chiều ngược lại không hoàn toàn. Giả sử chính $\psi$ là Hölder với một bậc lớn hơn $\alpha$, $\alpha < p$ không là số nguyên, và $f$ bị chặn và liên tục. Nếu @eq:wvlt-decay đúng với mọi $j \ge 0$ và mọi $k$, với một hằng số $C$ nào đó, thì $f$ là Hölder bậc $\alpha$ [@daubechies1992, Chapter 9]. Ta không chứng minh điều này. Với biến đổi Fourier, độ lớn của các hệ số chỉ cho biết về độ trơn của toàn bộ hàm. Các hệ số sóng con còn cho thấy những phần trơn nằm ở đâu.

::: check chk:wvlt-moments
1. Sóng con của bộ lọc @eq:wvlt-four có bao nhiêu mômen triệt tiêu?
2. Một hàm có ba đạo hàm bị chặn và $\psi$ có hai mômen triệt tiêu. Từ một tỉ lệ đến tỉ lệ tiếp theo, cận của các hệ số giảm theo thừa số nào?
3. Một bộ lọc có $8$ hệ số. Ở mỗi tỉ lệ, có bao nhiêu hệ số sóng con có thể gặp một bước nhảy?
:::
