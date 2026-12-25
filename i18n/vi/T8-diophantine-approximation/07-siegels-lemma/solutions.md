---
title: "Lời giải"
source: content/T8-diophantine-approximation/07-siegels-lemma/solutions.md
source_hash: "1938c50e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dsie-opening
1. Sai số là $\frac{29}{23} - \sqrt[3]{2} = 9.485 \cdot 10^{-4}$, và $\log(1/(9.485 \cdot 10^{-4}))/\log 23 = 2.22$.
2. Các giá trị của $\frac9{s+1} + s$ với $s = 0, 1, 2, 3$ là $9$, $5.5$, $5$ và $5.25$, và chúng tăng từ $s = 3$ trở đi. Vậy $s = 2$ cho giá trị nhỏ nhất. Năm số mũ là $9$, $5.5$, $5$, $\sqrt{18} = 4.243\ldots$ và $2$.
3. Bạn cần hằng số $c(\alpha)$. Một nghiệm có $q < c(\alpha)^{-1/(\tau - n)}$, và với mỗi $q$ như vậy, bạn thử các số nguyên $p$ gần $q\alpha$.
:::

::: answer chk:dsie-siegel
1. Hàng $(6, 10, 15)$ có độ dài $\sqrt{361} = 19$, và ước chung lớn nhất của $6$, $10$ và $15$ là $D = 1$. Vậy đối thể tích là $19$. Với $6x + 10y = 0$, nó là $\sqrt{136}/2 = \sqrt{34}$, độ dài của vectơ cơ sở $(5, -3)$.
2. Ta có $\frac{2^r}{V_r} = 1$, $\frac4\pi$, $\frac6\pi$ và $\frac{32}{\pi^2}$ với $r = 1, 2, 3, 4$. Vậy $c(5) = \frac{32}{\pi^2} = 3.242\ldots$, do $r = 4$.
3. Nếu hạng nhỏ hơn $M$, thì mọi định thức con đều bằng $0$. Khi đó $D$ không được định nghĩa, và $\det(AA^{\mathsf T}) = 0$. Hạt nhân lúc này có số chiều lớn hơn $N - M$. Trước hết, ta phải bỏ đi các hàng phụ thuộc.
:::

::: answer chk:dsie-index
1. Với $d = (1, 1)$, cả hai hạng tử có trọng số $3$, nên chỉ số là $3$. Với $d = (2, 1)$, các trọng số là $\frac22 + 1 = 2$ và $3$, nên chỉ số là $2$.
2. Tại $(1, 2)$, đa thức là khai triển Taylor của chính nó với một hạng tử duy nhất tại $(2, 5)$, nên chỉ số là $\frac24 + \frac5{10} = 1$. Tại $(1, 1)$, nhân tử $(y - 2)^5$ có giá trị $-1$. Vì vậy hạng tử $-(x - 1)^2$ xuất hiện, và chỉ số là $\frac24 = \frac12$.
3. Cho $\operatorname{ind}P < \operatorname{ind}Q$. Có một hệ số của $P$ với trọng số $\operatorname{ind}P$ khác không, và hệ số của $Q$ ở cùng vị trí bằng không. Vậy $P + Q$ có một hệ số khác không với trọng số $\operatorname{ind}P$, và $\operatorname{ind}(P + Q) \leq \operatorname{ind}P$. Quy tắc 1 cho bất đẳng thức còn lại.
:::

::: answer chk:dsie-polynomial
1. $k = \lfloor 2 \cdot \frac65 \cdot 10\rfloor = 24$. Có $2 \cdot 25 = 50$ ẩn và $4 \cdot 10 = 40$ phương trình. Số mũ là $M/(N - M) = 40/10 = 4$.
2. Đó là cặp $P_0 = f^m$, $P_1 = 0$. Nó không chứa $y$, nên nó là một đa thức một biến bậc $nm$, và ta lại trở về số mũ của Liouville. Trong chứng minh, nó bị tính chất 4 loại trừ, vì $P_0$ và $P_1$ phụ thuộc.
3. Với $P_0 = g_0 + g_1x$ và $P_1 = h_0 + h_1x$, ta cần $g_0 + (g_1 - h_0)\alpha - h_1\alpha^2 = 0$. Vậy $g_0 = h_1 = 0$ và $g_1 = h_0$, và sai khác một thừa số, $P = x - y$.
:::

::: answer chk:dsie-wronskian
1. $W = (x^4 + 4x)6x^2 - (4x^3 + 4)(2x^3 + 2) = -2x^6 + 8x^3 - 8 = -2(x^3 - 2)^2$.
2. Trong bổ đề Gauss: $q_1x - p_1$ chỉ nguyên bản khi $p_1$ và $q_1$ không có ước chung. Nếu không, $(q_1x - p_1)^t$ không nhất thiết là ước của $W$ trong $\mathbb{Z}[x]$.
3. Khi đó $\frac{3\log c}{\log q_1} \leq \frac1{10}$, nên $j \leq 1 + 10 = 11$.
:::

::: answer chk:dsie-thue
1. Các số $\delta$, $c$ và $Q_0$ chỉ phụ thuộc vào $\alpha$ và $\varepsilon$. Số $m$ phụ thuộc vào cả $q_1$ và $q_2$.
2. Khi đó $\varepsilon = 0$, và hệ số của $m$ là $\frac{n\delta}2 + (\tau - 1)\theta + \gamma > 0$. Vậy cận trên của $E$ không âm với $m$ lớn, và không có mâu thuẫn.
3. $\tau = 3.5$ và $m_0 = \lfloor 14\rfloor + 1 = 15$.
:::

::: answer chk:dsie-ineffective
1. Phép thử tìm ra các nghiệm với $q < Q_0$. Có thể có các nghiệm với $q \geq Q_0$, và chứng minh chỉ chặn chúng bằng $q_1^{m_0}$, trong đó $q_1$ chưa biết.
2. Theo @lem:dsie-gap, nghiệm tiếp theo có $q' > \frac12 \cdot 1000^2 = 500000$.
3. Có. Số $c(\alpha)$ được tính từ $n$, $H(f)$ và $\lvert\alpha\rvert$.
:::

::: answer chk:dsie-more
1. $\tau > \frac93 + 2 = 5$.
2. $V_2(t)$ là diện tích của một tam giác vuông có hai cạnh góc vuông bằng $t$, nên $V_2(t) = \frac{t^2}2$. Tương tự, $V_3(t) = \frac{t^3}6$, thể tích của một góc của hình lập phương.
3. Ta cần $\frac{400}{12m} < \frac13$, tức là $m > 100$. Vậy $m \geq 101$.
:::

## Bài tập

::: solution exr:dsie-exponents-four
Liouville cho $4$ và Thue cho $3$. Các giá trị của $\frac4{s+1} + s$ với $s = 0, 1, 2, 3$ là $4$, $3$, $\frac{10}3$ và $4$. Vậy giá trị nhỏ nhất của Siegel là $3$, và chỉ $s = 1$ cho giá trị đó. Số mũ của Dyson là $\sqrt8 = 2.828\ldots$, và số mũ của Roth là $2$.
:::

::: solution exr:dsie-one-equation
Các vectơ $b_1 = (1, -2, 1)$ và $b_2 = (3, 1, -2)$ là nghiệm. Các tích vô hướng của chúng là $b_1 \cdot b_1 = 6$, $b_2 \cdot b_2 = 14$ và $b_1 \cdot b_2 = -1$, nên $\det(B^{\mathsf T}B) = 84 - 1 = 83$. Mặt khác, hàng $(3, 5, 7)$ có $\det(AA^{\mathsf T}) = 9 + 25 + 49 = 83$, và $D = 1$. Vậy @eq:dsie-covolume cho $\operatorname{covol}(\Lambda)^2 = 83$. Dàn sinh bởi $b_1, b_2$ nằm trong $\Lambda$ và có cùng đối thể tích. Vì vậy, chỉ số của nó trong $\Lambda$ là $1$, và $b_1, b_2$ là một cơ sở.
:::

::: solution exr:dsie-index-two-terms
Đa thức là khai triển Taylor của chính nó tại $(0, 0)$. Hạng tử $x^2y$ có trọng số $\frac22 + \frac14 = \frac54$, và $xy^3$ có trọng số $\frac12 + \frac34 = \frac54$. Vậy chỉ số là $\frac54$, và cả hai hạng tử đạt giá trị này.
:::

::: solution exr:dsie-liouville-constant
Ở đây, $n = 3$ và $f = x^3 - 2$, nên $H(f) = 2$ và
$$ c(\sqrt[3]{2}) = \frac1{9 \cdot 2 \cdot (1 + \sqrt[3]{2})^2} = \frac1{91.93\ldots} = 0.010878\ldots $$
Với $\frac11$, ta được $1^3 \cdot 0.259921 = 0.2599$, và với $\frac54$, ta được $64 \cdot 0.0099210 = 0.6349$. Cả hai lớn hơn $c(\sqrt[3]{2})$ rất nhiều. Hằng số trong chứng minh của Liouville còn xa sự thật.
:::

::: solution exr:dsie-cross-product
Đặt $w = (a, b, c)/g$. Đó là một vectơ nguyên không có ước chung, và $\Lambda$ là tập các $x \in \mathbb{Z}^3$ với $w \cdot x = 0$. Ánh xạ $x \mapsto w \cdot x$ đưa $\mathbb{Z}^3$ lên toàn bộ $\mathbb{Z}$, vì ước chung lớn nhất của các phần tử của $w$ là $1$, và hạt nhân của nó là $\Lambda$. Vậy $\mathbb{Z}^3/\Lambda \cong \mathbb{Z}$ là tự do, và $\Lambda$ có hạng $2$.

Cho $u, v$ là một cơ sở của $\Lambda$. Vì $\mathbb{Z}^3/\Lambda$ là tự do với hạng $1$, có $z \in \mathbb{Z}^3$ sao cho $u, v, z$ là một cơ sở của $\mathbb{Z}^3$. Vậy $\det(u, v, z) = \pm1$. Vectơ $u \times v$ trực giao với $u$ và $v$, nên nó là một bội $\lambda w$. Nó có các phần tử nguyên và $w$ không có ước chung, nên $\lambda \in \mathbb{Z}$. Khi đó
$$ \pm1 = \det(u, v, z) = (u \times v) \cdot z = \lambda\,(w \cdot z) . $$
Vậy $\lambda = \pm1$. Đối thể tích của $\Lambda$ là diện tích của hình bình hành dựng trên $u$ và $v$, tức là $\lvert u \times v\rvert = \lvert w\rvert = \sqrt{a^2 + b^2 + c^2}/g$.

Điều này phù hợp với @prop:dsie-kernel-lattice: các định thức con của $(a\ b\ c)$ là $a$, $b$ và $c$, nên $D = g$.
:::

::: solution exr:dsie-index-power
Quy tắc 2 của @prop:dsie-index-rules và phép quy nạp theo $r$ cho $\operatorname{ind}(P^r) = r\operatorname{ind}P$. Đa thức $x^3 - y^2$ là khai triển của chính nó tại $(0, 0)$. Với $d = (3, 2)$, cả hai hạng tử có trọng số $1$. Vậy chỉ số của nó là $1$, và chỉ số của lũy thừa bậc năm là $5$. Với $d = (1, 1)$, các trọng số là $3$ và $2$. Vậy chỉ số là $2$, và chỉ số của lũy thừa là $10$.
:::

::: solution exr:dsie-index-derivative
Viết $X = x - \alpha$ và $Y = y - \alpha$. Vì $P(x, \alpha) = (x - \alpha)^2(2x + \alpha)$ và $2x + \alpha = 2X + 3\alpha$, @eq:dsie-split cho
$$ P = 3\alpha X^2 + 2X^3 - Y(3\alpha^2 + 6\alpha X + 3X^2) . $$
Với $d = (2, 1)$, các trọng số của $X^2$, $X^3$, $Y$, $XY$ và $X^2Y$ là $1$, $\frac32$, $1$, $\frac32$ và $2$. Vậy $\operatorname{ind}P = 1$. Tiếp theo, $\partial_{10}P = 6x^2 - 6xy = 6x(x - y)$, và
$$ 6x(x - y) = (6\alpha + 6X)(X - Y) = 6\alpha X - 6\alpha Y + 6X^2 - 6XY . $$
Hạng tử $6\alpha X$ có trọng số $\frac12$, nên $\operatorname{ind}\partial_{10}P = \frac12$. Quy tắc 3 cho $\operatorname{ind}\partial_{10}P \geq 1 - \frac12 = \frac12$, nên ở đây dấu bằng xảy ra.
:::

::: solution exr:dsie-degree-five
Ở đây, $n = 5$, và $k = \lfloor\frac52 \cdot \frac65 \cdot 10\rfloor = 30$. Có $2 \cdot 31 = 62$ ẩn và $5 \cdot 10 = 50$ phương trình. Số mũ trong bổ đề Siegel là $50/12 = \frac{25}6$.
:::

::: solution exr:dsie-determinant-family
Với $P_0 = 2t(x^3 + 1) + 6sx$ và $P_1 = 3tx^2 + s(x^3 + 4)$, ta có $P_0' = 6tx^2 + 6s$ và $P_1' = 6tx + 3sx^2$. Khai triển $P_0P_1' - P_0'P_1$. Các hạng tử bậc $5$ triệt tiêu nhau, và
$$ W = -6t^2x^4 + 12s^2x^3 + 12t^2x - 24s^2 = -6(x^3 - 2)(t^2x - 2s^2) . $$
Với $s = 0$ và $t = 1$, đây là $W$ của @ex:dsie-determinant.

Đặt $R(x) = P(x, y)$ với một $y$ cố định. Nếu $R$ và $R'$ triệt tiêu tại $x_0$, thì $W(x_0) = R(x_0)P_1'(x_0) - R'(x_0)P_1(x_0) = 0$, như trong chứng minh của @lem:dsie-nonvanishing. Nhân tử $x^3 - 2$ không có không điểm hữu tỉ. Vậy với $t = 0$, $s \neq 0$, không có phân số nào như thế, và với $t \neq 0$, ứng viên duy nhất là $x_0 = 2s^2/t^2$. Với $u = (s/t)^3$, ta được $P_1(x_0) = 4s(2u + 1)(u + 1)$, và $2u + 1 \neq 0$ vì $s/t$ hữu tỉ. Nếu $s = 0$ hoặc $s = -t$, thì $P_1(x_0) = 0$, và $P_0(x_0)$ là $2t$ hoặc $6t$. Vậy $R(x_0) \neq 0$ với mỗi $y$, và câu trả lời lại là không có phân số nào. Trong mọi trường hợp khác, $P_1(x_0) \neq 0$. Lấy $y = P_0(x_0)/P_1(x_0)$. Khi đó $R(x_0) = 0$ và $R'(x_0) = -W(x_0)/P_1(x_0) = 0$, nên cả hai triệt tiêu tại $(x_0, y)$.
:::

::: solution exr:dsie-gap-five-halves
@lem:dsie-gap với $\tau = \frac52$ cho $q' > \frac12q^{3/2}$. Hai nghiệm có cùng $q$ sẽ có $q > \frac12q^{3/2}$, tức là $q < 4$. Vậy từ $4$ trở lên, các mẫu số khác nhau.

Đặt $u = \log q - 2\log 2$. Khi đó
$$ \log q' - 2\log 2 > \tfrac32\log q - 3\log 2 = \tfrac32 u , $$
nên $u' > \frac32u$. Gọi $10 \leq q_1 < \dots < q_r \leq 10^6$ là các mẫu số. Khi đó $u_1 \geq \log 2.5$ và $u_r \leq \log 250000$, nên
$$ \Bigl(\frac32\Bigr)^{r-1} < \frac{\log 250000}{\log 2.5} = 13.56\ldots $$
Điều này cho $r - 1 \leq 6$. Có nhiều nhất $7$ nghiệm có mẫu số nằm giữa $10$ và $10^6$.
:::

::: solution exr:dsie-cubic
Nếu $y = 0$, thì $x^3 = m$, và có nhiều nhất một $x$. Nếu $(x, y)$ là một nghiệm cho $m$, thì $(-x, -y)$ là một nghiệm cho $-m$. Vì vậy, chỉ cần chứng tỏ rằng với mỗi $m$, có hữu hạn nghiệm với $y > 0$.

Cho $y > 0$ và $\alpha = \sqrt[3]{2}$. Theo @eq:dsie-near-asymptote, $\lvert\alpha - x/y\rvert < \lvert m\rvert/y^3$. Gọi $g$ là ước chung lớn nhất của $x$ và $y$, và đặt $p = x/g$, $q = y/g$. Lấy $\tau = \frac{11}4 = \frac32 + 1 + \frac14$. Nếu $y \geq \lvert m\rvert^4$, thì $\lvert m\rvert \leq y^{1/4}$ và
$$ \left\lvert\alpha - \frac pq\right\rvert < \frac{\lvert m\rvert}{y^3} \leq \frac1{y^{11/4}} \leq \frac1{q^{11/4}} . $$
Theo @thm:dsie-thue với $\varepsilon = \frac14$, có hữu hạn phân số $p/q$ như vậy. Với mỗi phân số đó, $g^3(p^3 - 2q^3) = m$, và $p^3 - 2q^3 \neq 0$ vì $\alpha$ vô tỉ. Vậy $g^3$ là ước của $m$, và có hữu hạn $g$. Các nghiệm với $0 < y < \lvert m\rvert^4$ cũng hữu hạn, vì $x^3 = m + 2y^3$ xác định $x$.
:::

::: solution exr:dsie-degree-two
Với $n = 2$, số mũ là $\tau = 2 + \varepsilon > n$. Cận Liouville cho $c(\alpha)q^{-2} \leq \lvert\alpha - p/q\rvert < q^{-2-\varepsilon}$, nên $q^\varepsilon < 1/c(\alpha)$, và có hữu hạn nghiệm.

Cho $\alpha = a/b$ là số hữu tỉ, ở dạng tối giản với $b \geq 1$. Chứng minh thất bại ở tính chất 4 của @prop:dsie-thue-polynomial. Cặp $P_0 = a$, $P_1 = b$ cho $P_0 - \alpha P_1 = 0$, nên $u - v\alpha$ có thể bằng $0$, và khi đó $W = 0$. Các số hữu tỉ có một cận tốt hơn: với $p/q \neq a/b$, số nguyên $aq - bp$ khác không, nên $\lvert\alpha - p/q\rvert \geq 1/(bq)$. Khi đó, một nghiệm của @eq:dsie-tau với $p/q \neq \alpha$ có $q^{\tau - 1} < b$. Vậy mỗi $\tau > 1$ cho hữu hạn nghiệm. Với $\tau \leq 1$ và $\alpha$ không nguyên, có vô hạn nghiệm: lấy $q$ nguyên tố và lớn, và lấy $p$ là phần nguyên của $q\alpha$, với $\lvert\alpha - p/q\rvert < 1/q \leq q^{-\tau}$. Với $\alpha$ nguyên và $\tau < 1$, lấy $p = q\alpha + 1$, với $\lvert\alpha - p/q\rvert = 1/q < q^{-\tau}$ khi $q \geq 2$. Với $\alpha$ nguyên và $\tau = 1$, nghiệm duy nhất là $\alpha$.
:::

::: solution exr:dsie-quadratic
Nếu $p/q \leq 0$ hoặc $p/q \geq \sqrt2 + 1$, thì $\lvert\sqrt2 - p/q\rvert \geq 1$, và cận này đúng. Nếu không, $0 < p/q < \sqrt2 + 1$. Số nguyên $p^2 - 2q^2$ khác không, nên
$$ \left\lvert\sqrt2 - \frac pq\right\rvert = \frac{\lvert p^2 - 2q^2\rvert}{q^2(\sqrt2 + p/q)} \geq \frac1{q^2(\sqrt2 + p/q)} > \frac1{(2\sqrt2 + 1)q^2} . $$
Hằng số là $1/(2\sqrt2 + 1) = 0.2612\ldots$, và @eq:dsie-liouville cho $c(\sqrt2) = 1/(8(1 + \sqrt2)) = 0.0517\ldots$. Vậy cận ở đây tốt hơn năm lần. Không thể hạ số mũ $2$ xuống. Theo @prop:cfr-dirichlet, có vô hạn $p/q$ với $\lvert\sqrt2 - p/q\rvert < q^{-2}$, và với $\tau < 2$ và mỗi $c > 0$, ta có $q^{-2} < cq^{-\tau}$ với $q$ lớn.
:::

::: solution exr:dsie-siegel-thue
Đặt $g(s) = \frac n{s+1} + s$ với $0 \leq s \leq n - 1$. Số mũ của Thue là $g(1)$. Một phép tính ngắn cho
$$ g(s) - g(1) = (s - 1)\Bigl(1 - \frac n{2(s + 1)}\Bigr) . $$
Với $s = 0$, hiệu này là $\frac n2 - 1 > 0$. Với $s \geq 2$, nhân tử thứ nhất dương, và nhân tử thứ hai ít nhất là $1 - \frac n6$, vì $s + 1 \geq 3$. Vậy với $3 \leq n \leq 6$, mọi hiệu đều ít nhất bằng $0$, và giá trị nhỏ nhất là $g(1)$. Với $n \geq 7$, giá trị $s = 2$ được phép, và $g(2) - g(1) = 1 - \frac n6 < 0$. Vậy số mũ của Siegel nhỏ hơn.
:::

::: solution exr:dsie-quadratic-siegel
Gọi $\sigma_1, \sigma_2$ là hai phép nhúng thực của $K$, nên $\operatorname{house}(x) = \max(\lvert\sigma_1x\rvert, \lvert\sigma_2x\rvert)$.

*Dàn.* Cho $\omega_1, \omega_2$ là một cơ sở của $\mathcal{O}_K$ trên $\mathbb{Z}$. Ánh xạ $x \mapsto (\sigma_1x, \sigma_2x)$ biến $\mathcal{O}_K$ thành một dàn trong $\mathbb{R}^2$ với ma trận cơ sở $(\sigma_i\omega_j)$. Định thức của ma trận này có bình phương là $d_K$, nên đối thể tích là $d_K^{1/2}$. Do đó $\mathcal{O}_K^N$ là một dàn $L$ trong $\mathbb{R}^{2N}$ có đối thể tích $d_K^{N/2}$.

*Nhiều điểm trong một hộp.* Cho $X > 0$ và $B = [0, X)^{2N}$. Cho $F$ là một miền cơ bản của $L$. Mỗi điểm của $\mathbb{R}^{2N}$ nằm trong đúng một tập $F + \lambda$ với $\lambda \in L$. Do đó
$$ \int_F\#\bigl(L \cap (B + t)\bigr)\,dt = \operatorname{vol}(B) = X^{2N} . $$
Vậy có một $t$ với $\#(L \cap (B + t)) \geq X^{2N}/d_K^{N/2}$. Hai điểm $x, x'$ của tập này có $\operatorname{house}(x_j - x_j') < X$ với mọi $j$.

*Ít giá trị.* Đặt $L_i(x) = \sum_ja_{ij}x_j$. Với $x$ trong $B + t$, số $\sigma_kL_i(x) = \sum_j\sigma_k(a_{ij})\sigma_k(x_j)$ nằm trong một khoảng có độ dài không quá $NAX$. Cho $X \geq 1/(NA)$. Chia mỗi khoảng như vậy thành $\lceil NAX\rceil \leq 2NAX$ phần nửa mở có độ dài không quá $1$. Khi đó, $2M$ số $\sigma_kL_i(x)$ rơi vào nhiều nhất $(2NAX)^{2M}$ ô.

*Nghiệm.* Cho $X > X_0 = d_K^{N/(4(N-M))}(2NA)^{M/(N-M)}$. Khi đó $X \geq 1/(NA)$, và $X^{2N}/d_K^{N/2} > (2NAX)^{2M}$. Vậy có hai điểm khác nhau $x, x'$ nằm trong cùng một ô. Đặt $z = x - x'$. Khi đó $\lvert\sigma_kL_i(z)\rvert < 1$ với $k = 1, 2$. Chuẩn $\sigma_1L_i(z)\,\sigma_2L_i(z)$ là một số nguyên có giá trị tuyệt đối nhỏ hơn $1$, nên nó bằng $0$, và $L_i(z) = 0$. Vậy $z \neq 0$ là một nghiệm với $\operatorname{house}(z_j) < X$.

*Giới hạn.* Các nghiệm khác không mà mọi $\operatorname{house}(z_j) \leq X_0 + 1$ là hữu hạn điểm của $L$. Mỗi $X$ với $X_0 < X \leq X_0 + 1$ cho một nghiệm trong số đó với $\operatorname{house}(z_j) < X$. Có một nghiệm xuất hiện với những $X$ gần $X_0$ tùy ý, nên nó có $\operatorname{house}(z_j) \leq X_0$.
:::

::: solution exr:dsie-loglog
Đặt $q_0 = \max(2, 2^{2/(\tau - 2)})$. Với một nghiệm mà $q < q_0$, số $p$ nằm trong một khoảng mở có độ dài $2q^{1-\tau} \leq 2$. Vậy có nhiều nhất hai nghiệm với mỗi $q$, và tổng cộng nhiều nhất $2q_0$ nghiệm.

Bây giờ xét các nghiệm với $q \geq q_0$. Hai nghiệm trong số đó có cùng $q$ sẽ có $q^{\tau - 2} < 2$ theo @lem:dsie-gap, nên $q < q_0$. Do đó, các mẫu số $q_1 < q_2 < \dots$ của chúng khác nhau. Với $q \geq q_0$, ta có $q^{\tau/2 - 1} \geq 2$, nên
$$ q_{i+1} > \tfrac12q_i^{\tau-1} \geq q_i^{\tau/2} . $$
Vậy $\log q_i \geq (\frac\tau2)^{i-1}\log q_1 \geq (\frac\tau2)^{i-1}\log 2$. Nếu $q_r \leq N$, thì $(\frac\tau2)^{r-1} \leq \log_2N$, và
$$ r \leq 1 + \frac{\log\log_2N}{\log(\tau/2)} . $$
Cuối cùng, $\log\log_2N = \log\log N - \log\log 2 \leq \log\log N + 0.37$, và $\log\log N > 0$ với $N \geq 4$. Vậy ta có thể lấy $c_2 = 1/\log(\tau/2)$ và $c_1 = 2q_0 + 1 + 0.37c_2$.
:::

::: hint exr:dsie-siegel-exponent
Đếm $(s + 1)(k + 1)$ ẩn và $nm$ phương trình. Giá trị có mẫu số $q_1^{k-j}q_2^s$. Lấy $q_1^m \leq q_2 < q_1^{m+1}$, như trong @prop:dsie-two-solutions.
:::

::: solution exr:dsie-siegel-exponent
Đặt $\tau = \frac n{s+1} + s + \varepsilon$ với $0 < \varepsilon \leq 1$, và đi theo @sec:dsie-thue.

*Đa thức.* Cho $P_0, \dots, P_s$ có bậc không quá $k$. Điều kiện $\partial_{j0}P(\alpha, \alpha) = 0$ với $j < m$ cho $nm$ phương trình tuyến tính với $(s + 1)(k + 1)$ ẩn, như trong @sec:dsie-polynomial. Các lũy thừa $\alpha^{i-j+h}$ có số mũ không quá $k + s$. Vì vậy, sau khi nhân với $a_n^{k+s}$, @lem:dsie-powers chặn các hệ số bằng $C_1^{k+s}$. Chọn $k$ nhỏ nhất với $(s + 1)(k + 1) > (1 + \delta)nm$. Khi đó $N - M > \delta nm$, và @lem:dgsc-siegel cho các hệ số không quá $c^m$, trong đó $c$ chỉ phụ thuộc vào $\alpha$, $s$ và $\delta$. Ngoài ra, $k \leq (1 + \delta)\frac{nm}{s+1}$.

*Cận trên.* Khai triển theo $y$ tại $\alpha$: $P(x, y) = P(x, \alpha) + \sum_{h \geq 1}\partial_{0h}P(x, \alpha)(y - \alpha)^h$. Phần thứ nhất có không điểm cấp $m$ tại $\alpha$. Chứng minh của @lem:dsie-upper cho một hằng số $C$ với
$$ \lvert\partial_{j0}P(x, y)\rvert \leq C^m\bigl(\lvert x - \alpha\rvert^{m-j} + \lvert y - \alpha\rvert\bigr) \qquad (\lvert x - \alpha\rvert, \lvert y - \alpha\rvert \leq 1) . $$

*Cận dưới.* Đa thức $\partial_{j0}P$ có bậc không quá $k - j$ theo $x$ và không quá $s$ theo $y$. Vậy một giá trị khác không $u$ tại $(p_1/q_1, p_2/q_2)$ có $\lvert u\rvert \geq q_1^{-(k-j)}q_2^{-s}$.

*Các lựa chọn.* Lấy $q_1$ lớn, $q_2 \geq q_1^{m_0}$ và $q_1^m \leq q_2 < q_1^{m+1}$, và cho $j \leq s + \theta m$ là cấp trong giả thiết. Đặt $\gamma = \log(2C)/\log q_1$. Như trong @prop:dsie-two-solutions,
$$ 1 \leq q_1^{k-j}q_2^s\lvert u\rvert < q_1^E, \qquad E = k - j + s(m + 1) + \gamma m - \tau(m - j) . $$
Với $k \leq (1 + \delta)\frac{nm}{s+1}$ và $j \leq s + \theta m$, ta được
$$ E \leq \Bigl(\frac{\delta n}{s+1} - \varepsilon + (\tau - 1)\theta + \gamma\Bigr)m + \tau s + s . $$
Trước hết, chọn $\delta$ với $\frac{\delta n}{s+1} \leq \frac\varepsilon4$. Sau đó, chọn $q_1$ lớn đến mức $(\tau - 1)\theta + \gamma \leq \frac\varepsilon4$ và $s + \theta m \leq m$, rồi chọn $m_0 > 2(\tau + 1)s/\varepsilon$. Khi đó $E < 0$, mâu thuẫn. Vậy một nghiệm lớn chặn mọi nghiệm khác, và chứng minh của @thm:dsie-thue cho hữu hạn nghiệm.
:::

::: solution exr:dsie-lean
Giá của một đơn thức với $c \neq 0$ là tập $\{s\}$, và cận dưới đúng trên một tập có một phần tử là giá trị tại phần tử đó.

```lean
import Mathlib.Algebra.MvPolynomial.Basic
import Mathlib.Order.WithBot

open MvPolynomial

noncomputable def ind (d₁ d₂ : ℚ) (P : MvPolynomial (Fin 2) ℚ) : WithTop ℚ :=
  P.support.inf fun s => ((s 0 / d₁ + s 1 / d₂ : ℚ) : WithTop ℚ)

example (d₁ d₂ c : ℚ) (hc : c ≠ 0) (s : Fin 2 →₀ ℕ) :
    ind d₁ d₂ (monomial s c) = ((s 0 / d₁ + s 1 / d₂ : ℚ) : WithTop ℚ) := by
  simp [ind, support_monomial, hc]
```

Cùng định nghĩa đó cho $\operatorname{ind}0 = \top$, bằng `simp [ind]`, như trong @def:dsie-index.
:::
