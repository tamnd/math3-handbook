---
title: "Lời giải"
source: content/N15-several-complex-variables/01-holomorphic-functions/solutions.md
source_hash: "d3dce69f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hsev-opening
1. Với $t \ne 0$, giá trị trên đường thẳng là $\frac{tx}{x^2 + t^2}$, và giá trị này tiến tới 0. Trên hai trục, giá trị bằng 0. Trên parabol, giá trị là $\frac{x^4}{2x^4} = \frac12$ với mỗi $x \ne 0$. Vậy $g$ không liên tục tại gốc tọa độ, và không có đường thẳng nào cho thấy điều đó.
2. Khi và chỉ khi $\lvert w \rvert > 1$. Khi đó $\lvert z^2 + w^2 \rvert \ge \lvert w \rvert^2 - 1 > 0$. Với $\lvert w \rvert \le 1$, hàm có các cực điểm $z = \pm iw$ trong đĩa đóng, và không bị chặn ở gần các cực điểm đó trong đĩa mở.
3. Bước đi từ $(z, 0)$ đến $(z, w)$ dùng @eq:hsev-slope cho một hàm của $w$. Với $z \ne 0$ cố định, hàm $g_1$ không chỉnh hình theo $w$, nên cận này không đúng cho nó.
:::

::: answer chk:hsev-space
1. Một điểm có đúng một tọa độ bằng 0 biểu diễn một đường tròn. Gốc tọa độ biểu diễn một điểm duy nhất.
2. Trên song đĩa này, các số $\lvert z \rvert^2 + \lvert w \rvert^2$ đến gần $2\delta^2$ bao nhiêu tùy ý và không đạt tới số đó. Vậy điều kiện là $2\delta^2 \le 1$, tức là $\delta \le \frac{1}{\sqrt2}$.
3. Ta có $L(z, w) = \frac12 z + \frac12 \bar z + \frac12 w - \frac12 \bar w$, vì $i \operatorname{Im} w = \frac12 (w - \bar w)$.
:::

::: answer chk:hsev-cauchy
1. Trong giới hạn $t \to 1$. Ở đó $f$ phải liên tục đều trên đa đĩa đóng, để các giá trị của $f$ trên các hình xuyến nhỏ hơn hội tụ tới các giá trị của $f$ trên $\mathbb{T}(a, r)$.
2. Hàm này chỉnh hình theo $w$ với mỗi $z$ cố định. Hàm này chỉ chỉnh hình theo $z$ khi $w = 0$. Ta có $\bar\partial_1 f = w$ và $\bar\partial_2 f = 0$, nên tập các điểm mà tại đó $f$ khả vi phức gồm đúng các điểm $(z, 0)$. Hàm này không chỉnh hình trên bất kỳ tập mở khác rỗng nào.
3. Giá trị là 1. Đây là công thức Cauchy cho hàm $f = 1$ tại điểm $(0, 0)$.
:::

::: answer chk:hsev-series
1. Hệ số là $\binom31 / 3^4 = \frac{3}{81} = \frac{1}{27}$. Ước lượng Cauchy với $M = 1$ và các bán kính bằng 1 chỉ cho $\lvert c_{(2,1)} \rvert \le 1$.
2. Với mọi bộ bán kính thỏa mãn $P(0, r) \subseteq B_2$. Đó là các bộ bán kính thỏa mãn $r_1^2 + r_2^2 \le 1$.
3. Tập này phải thỏa mãn $e^{i\theta} E = E$ với mỗi số thực $\theta$, và nếu chứa $\zeta$ thì phải chứa $\tau\zeta$ với mọi $\lvert \tau \rvert \le 1$. Tập $\{ \lvert z \rvert + \lvert w \rvert < 1 \}$ có cả hai tính chất.
:::

::: answer chk:hsev-same
1. Câu trả lời là “có”. Cho $p \ne q$ là hai điểm của tập này. Trên đường thẳng phức $p + \tau (q - p)$, tọa độ thứ nhất là $p_1 + \tau (q_1 - p_1)$. Tọa độ này bằng 0 với nhiều nhất một $\tau$, và $\tau$ đó không phải là $\tau = 0$ hay $\tau = 1$. Mặt phẳng bỏ đi một điểm thì liên thông đường, nên có một đường đi từ $\tau = 0$ đến $\tau = 1$ tránh $\tau$ đó.
2. Câu trả lời thứ nhất là “không”, và $f(z, w) = w$ là một ví dụ. Câu trả lời thứ hai là “có”: $\partial_1^k f(0)$ là đạo hàm cấp $k$ của $z \mapsto f(z, 0) = 0$ tại 0.
3. Trên $\Delta^2$, câu trả lời là “có”, vì $\lvert f_k \rvert \le 1$ với mọi $k$. Trên $\mathbb{C}^2$, câu trả lời là “không”, vì $f_k(2, 1) = 2^k$.
:::

::: answer chk:hsev-maps
1. Đạo hàm là $F'(z, w) = \begin{pmatrix} 1 & 2w \\ 0 & 1 \end{pmatrix}$, và ánh xạ ngược là $(u, v) \mapsto (u - v^2, v)$. Vì $J_F = 1$, ánh xạ $F$ bảo toàn mọi thể tích.
2. Ta có $\partial_2 F = 2w$. Tại $(1, 1)$, số này là 2, nên định lý áp dụng được, và $g(z)$ là căn bậc hai của $z$ ở gần $z = 1$ với $g(1) = 1$. Tại $(0, 0)$, số này là 0, nên định lý không áp dụng được.
3. Câu trả lời là “có”, với số chiều 1. Với $h = z^2 + w^2 - 1$, ma trận là $(2z \;\; 2w)$. Chỉ tại gốc tọa độ ma trận này mới bằng 0, và gốc tọa độ không thuộc tập này. Vậy @prop:hsev-equations áp dụng được tại mỗi điểm.
:::

::: answer chk:hsev-forms
1. Ta có $\partial (z \bar z w) = \bar z w \, dz + z \bar z \, dw$ và $\bar\partial (z \bar z w) = z w \, d\bar z$.
2. Có $3 \cdot 3 = 9$ dạng cơ sở kiểu $(1, 1)$. Có $\binom62 = 15$ dạng cơ sở bậc 2.
3. Câu trả lời là “có”, và $u = w \bar z$ là một nghiệm.
:::

::: answer chk:hsev-ball
1. Ở cận $R$ cho các thành phần của $F^m$. Cận này giống nhau với mọi $m$, và nằm ở vế phải của ước lượng Cauchy.
2. Với tập thứ nhất, câu trả lời là “không”: điểm $(-2.9, 0)$ thuộc tập này và $(2.9, 0)$ không thuộc. Với tập thứ hai, câu trả lời là “có”.
3. Ánh xạ $(z, w) \mapsto (w, z)$ tuyến tính và bảo toàn chuẩn, nên là một tự đẳng cấu của $B_2$. Ánh xạ này đưa $(0, \frac12)$ đến $(\frac12, 0)$.
4. Với $n = 1$, không có vectơ thứ hai $e_2$. Biên của $\Delta$ là một đường tròn và không chứa đĩa phẳng nào.
:::

## Bài tập

::: solution exr:hsev-square
Ta có $f = \sum_j z_j \bar z_j$, nên $\bar\partial_j f = z_j$ và
$$ \bar\partial f = \sum_j z_j \, d\bar z_j , \qquad \partial\bar\partial f = \sum_j dz_j \wedge d\bar z_j . $$
Hàm này trơn, nên nó khả vi phức tại một điểm khi và chỉ khi mọi $\bar\partial_j f = z_j$ bằng 0 tại điểm đó. Chỉ gốc tọa độ thỏa mãn điều này.
:::

::: solution exr:hsev-ellipsoid
Gọi tập này là $E$. Với $\rho_1 = \lvert z \rvert$ và $\rho_2 = \lvert w \rvert$, @eq:hsev-volume cho
$$ \lambda(E) = 4\pi^2 \int_0^a \rho_1 \int_0^{b \sqrt{1 - \rho_1^2/a^2}} \rho_2 \, d\rho_2 \, d\rho_1 = 2\pi^2 b^2 \int_0^a \Bigl( \rho_1 - \frac{\rho_1^3}{a^2} \Bigr) d\rho_1 = 2\pi^2 b^2 \cdot \frac{a^2}{4} = \frac{\pi^2 a^2 b^2}{2} . $$
Mặt khác, $E = T(B_2)$ với $T(z, w) = (az, bw)$. Ta có $\det T' = ab$, nên định thức thực là $a^2 b^2$, và $\lambda(E) = a^2 b^2 \lambda(B_2) = a^2 b^2 \frac{\pi^2}{2}$.
:::

::: solution exr:hsev-product-series
Theo @eq:hsev-geometric, chuỗi là $\sum_{j, k \ge 0} z^j w^k$ với $\lvert z \rvert < 1$ và $\lvert w \rvert < 1$. Mọi hệ số đều bằng 1. Trên song đĩa $\Delta^2$, chuỗi hội tụ tuyệt đối.

Chuỗi không hội tụ tại điểm nào khác. Nếu $\lvert z \rvert \ge 1$, thì các số hạng $z^j$ với $k = 0$ không tiến tới 0. Nếu $\lvert w \rvert \ge 1$, thì các số hạng $w^k$ không tiến tới 0. Vậy tập cần tìm đúng là $\Delta^2$.
:::

::: solution exr:hsev-closed-forms
*Dạng thứ nhất.* Ta có $\bar\partial f = d\bar w \wedge d\bar z + d\bar z \wedge d\bar w = 0$, nên dạng này đóng. Một nghiệm là $u = \bar z \bar w$.

*Dạng thứ hai.* Ta có $\bar\partial f = d\bar w \wedge d\bar z - d\bar z \wedge d\bar w = -2 \, d\bar z \wedge d\bar w \ne 0$. Dạng này không đóng. Vậy theo @eq:hsev-compatible, không có nghiệm nào thuộc lớp $C^2$.

*Dạng thứ ba.* Hệ số $e^z w \bar z$ chỉ phụ thuộc vào $\bar z$ qua thừa số $\bar z$, nên $\bar\partial f = e^z w \, d\bar z \wedge d\bar z = 0$. Một nghiệm là $u = \frac12 e^z w \bar z^2$: thật vậy, $\bar\partial_1 u = e^z w \bar z$ và $\bar\partial_2 u = 0$.
:::

::: solution exr:hsev-cusp
*Song ánh.* Các điểm $(t^3, t^2)$ thuộc $M$. Cho $(z, w) \in M$. Nếu $w = 0$, thì $z = 0$, và chỉ $t = 0$ cho điểm này. Nếu $w \ne 0$, thì $t$ phải là $z / w$. Cách chọn này thỏa mãn: $t^2 = z^2 / w^2 = w$ và $t^3 = t \cdot t^2 = z$.

*Đa tạp con.* Với $h = z^2 - w^3$, ma trận các đạo hàm là $(2z \;\; -3w^2)$, và chỉ tại gốc tọa độ ma trận này mới bằng 0. Bây giờ dùng @prop:hsev-equations trên một lân cận không chứa gốc tọa độ.

*Không là đồ thị.* Giả sử ở gần gốc tọa độ, $M$ là $w = g(z)$ với $g$ chỉnh hình ở gần 0. Khi đó $g(t^3) = t^2$ với mọi $t$ nhỏ. Vậy $g \ne 0$ và $g(0) = 0$. Nếu số hạng khác 0 đầu tiên của $g$ có bậc $m \ge 1$, thì vế trái có một không điểm cấp $3m$ tại $t = 0$. Vế phải có một không điểm cấp 2. Điều này không thể xảy ra. Nếu $M$ là $z = g(w)$, thì $g(t^2) = t^3$, và $2m = 3$ cũng không thể xảy ra.
:::

::: solution exr:hsev-modulus-only
Cho $a \in \Omega$ với $a_1 \ne 0$. Với số thực $\theta$ nhỏ, điểm $a(\theta) = (e^{i\theta} a_1, a_2, \ldots, a_n)$ thuộc $\Omega$, và $f(a(\theta)) = f(a)$. Đạo hàm tại $\theta = 0$ là $0 = i a_1 \partial_1 f(a)$. Vậy $\partial_1 f(a) = 0$.

Các điểm của $\Omega$ có $a_1 \ne 0$ trù mật trong $\Omega$, và $\partial_1 f$ liên tục. Vậy $\partial_1 f = 0$ trên $\Omega$.
:::

::: solution exr:hsev-growth
Theo @thm:hsev-taylor, $f(z, w) = \sum c_{jk} z^j w^k$ trên $\mathbb{C}^2$. Ước lượng Cauchy trên đa đĩa có các bán kính $R$ và $S$ cho
$$ \lvert c_{jk} \rvert \le C \, \frac{(1 + R)^\alpha}{R^j} \cdot \frac{(1 + S)^\beta}{S^k} \qquad \text{với mọi } R, S > 0 . $$
Nếu $j > \alpha$, lấy $S = 1$ và cho $R \to \infty$: khi đó $c_{jk} = 0$. Nếu $k > \beta$, lấy $R = 1$ và cho $S \to \infty$. Vậy chỉ còn lại các số hạng có $j \le \alpha$ và $k \le \beta$.
:::

::: solution exr:hsev-ball-automorphisms
*Ánh xạ unita.* Nếu $U$ unita, thì $\lvert Uz \rvert = \lvert z \rvert$, và điều tương tự đúng cho $U^{-1}$. Vậy $U$ biến $B_n$ lên $B_n$, và vì $U$ và $U^{-1}$ tuyến tính, chúng chỉnh hình.

*Sự tồn tại.* Cho $F$ là một tự đẳng cấu của $B_n$. Đặt $a = F^{-1}(0)$ và $G = F \circ \varphi_a$. Khi đó $G$ là một tự đẳng cấu với $G(0) = F(a) = 0$. Theo @cor:hsev-circular, $G$ là hạn chế của một ánh xạ tuyến tính $U$, và $U$ khả nghịch. Cho $z \ne 0$ và $0 < t < 1 / \lvert z \rvert$. Khi đó $tz \in B_n$, nên $t \lvert Uz \rvert < 1$. Cho $t \to 1 / \lvert z \rvert$, ta được $\lvert Uz \rvert \le \lvert z \rvert$. Cùng lập luận đó cho $G^{-1}$ dẫn tới $\lvert U^{-1} z \rvert \le \lvert z \rvert$. Vậy $\lvert Uz \rvert = \lvert z \rvert$ với mọi $z$, và $U$ unita theo @thm:cip-unitary-equivalent. Vì $\varphi_a \circ \varphi_a = \mathrm{id}$, ta có $F = U \circ \varphi_a$.

*Tính duy nhất.* Nếu $F = U \circ \varphi_a$, thì $F(a) = U0 = 0$. Vậy $a = F^{-1}(0)$, và khi đó $U = F \circ \varphi_a$ trên $B_n$.
:::

::: solution exr:hsev-torus-maximum
*Đa đĩa.* Gọi $m$ là giá trị lớn nhất của $\lvert f \rvert$ trên $\mathbb{T}(a, r)$, và cho $z \in P(a, r)$. Với mỗi $k \ge 1$, hàm $f^k$ thỏa mãn các giả thiết của @thm:hsev-cauchy. Ước lượng tích phân, ta được
$$ \lvert f(z) \rvert^k \le C m^k , \qquad C = \prod_{j=1}^n \frac{r_j}{r_j - \lvert z_j - a_j \rvert} , $$
và $C$ không phụ thuộc vào $k$. Vậy $\lvert f(z) \rvert \le C^{1/k} m$. Cho $k \to \infty$, ta được $\lvert f(z) \rvert \le m$. Do tính liên tục, điều này đúng trên $\overline{P}(a, r)$.

*Hình cầu.* Vì $S \ne \partial B_n$, có $p \in \partial B_n$ với $p \notin S$. Đặt $f(z) = 1 + \langle z, p \rangle$. Trên $\overline{B_n}$, ta có $\lvert f(z) \rvert \le 2$, và $f(p) = 2$. Nếu $\lvert f(z) \rvert = 2$, thì $\langle z, p \rangle = 1$. Vậy $\lvert z - p \rvert^2 = \lvert z \rvert^2 + 1 - 2 \operatorname{Re} \langle z, p \rangle \le 0$ và $z = p$. Vậy $\lvert f \rvert$ chỉ đạt giá trị lớn nhất tại $p$, và không đạt tại điểm nào của $S$.
:::

::: solution exr:hsev-schwarz-ball
Cho $z \in B_n$ với $z \ne 0$ và $F(z) \ne 0$. Đặt $v = z / \lvert z \rvert$ và $w = F(z) / \lvert F(z) \rvert$. Hàm $g(\tau) = \langle F(\tau v), w \rangle$ chỉnh hình trên $\Delta$. Ta có $\lvert g(\tau) \rvert \le \lvert F(\tau v) \rvert < 1$ và $g(0) = 0$. Theo @thm:conf-schwarz-lemma, $\lvert g(\tau) \rvert \le \lvert \tau \rvert$. Với $\tau = \lvert z \rvert$, điều này nói rằng $\lvert F(z) \rvert \le \lvert z \rvert$.

Về đạo hàm, cho $v \in \mathbb{C}^n$. Khi đó $F(tv) = t F'(0) v + o(t)$ với số thực $t \to 0$. Vậy $\lvert F'(0) v \rvert = \lim_{t \to 0} \lvert F(tv) \rvert / \lvert t \rvert \le \lvert v \rvert$.
:::

::: solution exr:hsev-hurwitz
*Phần 1.* Giả sử $f \ne 0$ và $f(a) = 0$. Cho $B(a, \varepsilon) \subseteq \Omega$. Theo @thm:hsev-identity, $f$ không đồng nhất bằng 0 trên hình cầu này. Vậy có một vectơ $v$ với $\lvert v \rvert = 1$ sao cho $g(\tau) = f(a + \tau v)$ không đồng nhất bằng 0 trên đĩa $\lvert \tau \rvert < \varepsilon$. Các hàm $g_k(\tau) = f_k(a + \tau v)$ không có không điểm và hội tụ đều địa phương tới $g$. Theo phần 2 của @thm:argp-hurwitz, $g$ không có không điểm. Nhưng $g(0) = 0$.

*Phần 2.* Có thể giả sử $a = 0$. Đặt $h(z, w) = f(z, w, 0, \ldots, 0)$. Giả sử với một $\varepsilon > 0$ nào đó, hàm $h$ chỉnh hình ở gần song đĩa đóng có cả hai bán kính bằng $\varepsilon$ và không có không điểm nào ở đó ngoài gốc tọa độ. Các hàm $g_k(z) = h(z, \varepsilon / k)$ không có không điểm trên đĩa $\lvert z \rvert < \varepsilon$. Vì $h$ liên tục đều trên song đĩa đóng, các hàm này hội tụ đều tới $g(z) = h(z, 0)$. Hàm $g$ bằng 0 tại $z = 0$ và khác 0 tại các điểm khác. Điều này mâu thuẫn với @thm:argp-hurwitz. Vậy $h$ có các không điểm khác trong mỗi lân cận của gốc tọa độ.
:::

::: solution exr:hsev-fold
Cho $(u, v) = (z, zw)$ với $(z, w) \in \Delta^2$. Nếu $z \ne 0$, thì $0 < \lvert u \rvert < 1$ và $\lvert v \rvert < \lvert u \rvert$. Mỗi $(u, v)$ như vậy là ảnh của $(u, v/u) \in \Delta^2$. Nếu $z = 0$, thì ảnh là gốc tọa độ. Vậy
$$ F(\Delta^2) = \{ (u, v) : \lvert v \rvert < \lvert u \rvert < 1 \} \cup \{ (0, 0) \} . $$
Tập này chứa gốc tọa độ và không chứa điểm nào trong các điểm $(0, \frac1k)$. Vậy tập này không mở.

Trên tập $\{ z \ne 0 \}$, ánh xạ ngược là $(u, v) \mapsto (u, v/u)$. Ánh xạ này chỉnh hình khi $u \ne 0$, nên $F$ song chỉnh hình trên tập đó. Đường thẳng $z = 0$ và gốc tọa độ có độ đo 0. Với $J_F = \lvert z \rvert^2$, thể tích là
$$ \lambda(F(\Delta^2)) = \int_{\Delta^2} \lvert z \rvert^2 \, d\lambda = \Bigl( 2\pi \int_0^1 \rho^3 \, d\rho \Bigr) \cdot \pi = \frac{\pi^2}{2} . $$
Có một cách thứ hai: với $u$ cố định, các điểm $v$ lấp đầy một đĩa có diện tích $\pi \lvert u \rvert^2$, và tích phân trên $\lvert u \rvert < 1$ cũng là $\frac{\pi^2}{2}$.
:::

::: solution exr:hsev-lines
*Liên tục.* Ở ngoài gốc tọa độ, $f$ là thương của các hàm liên tục, và mẫu số khác 0. Tại gốc tọa độ, dùng $\lvert f(z, w) \rvert \le \lvert z \rvert$.

*Các đường thẳng qua 0.* Với $(a, b) \ne (0, 0)$ và mọi $\tau \in \mathbb{C}$, ta có
$$ f(\tau a, \tau b) = \tau \, \frac{a \lvert b \rvert^2}{\lvert a \rvert^2 + \lvert b \rvert^2} . $$
Biểu thức này tuyến tính theo $\tau$, nên chỉnh hình.

*Không chỉnh hình.* Cố định $z \ne 0$. Nếu $f$ chỉnh hình ở gần 0 và $z$ nhỏ, thì $w \mapsto f(z, w) / z = \lvert w \rvert^2 / (\lvert z \rvert^2 + \lvert w \rvert^2)$ chỉnh hình ở gần $w = 0$. Các giá trị của hàm này là số thực, nên theo @thm:argp-open-mapping, hàm này là hằng. Nhưng hàm này bằng 0 khi và chỉ khi $w = 0$.

*Không khả vi thực tại 0.* Ta có $f(z, 0) = 0$ và $f(0, w) = 0$. Vậy nếu có đạo hàm thực tại 0, thì đạo hàm đó bằng 0 trên cả hai đường thẳng tọa độ, và do tính tuyến tính, đạo hàm đó bằng 0. Nhưng $f(t, t) = \frac t2$ với số thực $t$, và số này không là $o(t)$.
:::

::: solution exr:hsev-torus
*Phần 1, một biến.* Cho $g$ chỉnh hình trên một tập mở chứa đĩa $\lvert \zeta \rvert \le R$, với $\lvert g \rvert \le M$ trên đĩa này. Cho $0 < r < R$ và $\lvert z \rvert < r$, và cho $q < 1$ là một số không nhỏ hơn $\lvert z \rvert / r$ và $r / R$. Viết $z = ru$, và cho $\omega$ chạy qua $N$ số có $\omega^N = 1$. Khi đó
$$ T_N g(z) = \frac1N \sum_\omega \frac{g(r\omega)}{1 - u / \omega} = \sum_{l=0}^\infty u^l \, \frac1N \sum_\omega \omega^{-l} g(r\omega) . $$
Với $g = \zeta^m$, trung bình bên trong là $r^m$ nếu $N$ chia hết $m - l$, và bằng 0 với mọi $l$ khác. Gọi $s$ là số dư của phép chia $m$ cho $N$. Khi đó
$$ T_N(\zeta^m)(z) = r^m (u^s + u^{s+N} + \cdots) = \frac{r^m u^s}{1 - u^N} . $$
Với $m < N$, ta có $s = m$, và sai số so với $z^m = r^m u^m$ là $r^m u^{m+N} / (1 - u^N)$. Độ lớn của sai số này không vượt quá $r^m q^N / (1 - q^N)$. Với $m \ge N$, độ lớn của sai số không vượt quá $r^m \bigl( \frac{1}{1 - q^N} + 1 \bigr) \le \frac{2 r^m}{1 - q^N}$.

Cho $g = \sum_m c_m \zeta^m$. Theo ước lượng Cauchy, $\lvert c_m \rvert r^m \le M (r/R)^m \le M q^m$. Vậy chuỗi hội tụ đều trên đường tròn, và
$$ \lvert T_N g(z) - g(z) \rvert \le \frac{M}{1 - q^N} \Bigl( q^N \sum_{m < N} q^m + 2 \sum_{m \ge N} q^m \Bigr) \le \frac{3 M q^N}{(1 - q)(1 - q^N)} . $$

*Phần 1, nhiều biến.* Gọi $T_j$ là tổng này theo biến thứ $j$, với bán kính $r_j$ và điểm $z_j$. Khi đó $T_N f = T_1 T_2 \cdots T_n f$, và
$$ T_N f - f = \sum_{j=1}^n T_1 \cdots T_{j-1} (T_j f - f) . $$
Trong số hạng thứ $j$, $j - 1$ tọa độ đầu nằm trên các đường tròn của chúng, và $n - j$ tọa độ cuối là $z_{j+1}, \ldots, z_n$. Là một hàm của tọa độ thứ $j$, $f$ chỉnh hình ở gần đĩa có bán kính $R_j$ và có độ lớn không vượt quá $M$, vì các điểm này thuộc $E_j$. Vậy $\lvert T_j f - f \rvert \le \frac{3 M q^N}{(1 - q)(1 - q^N)}$.

Mỗi $T_i$ làm một cận tăng lên không quá $\frac{1}{1 - q}$ lần, vì $\lvert \zeta_i / (\zeta_i - z_i) \rvert \le \frac{1}{1 - q}$ trên đường tròn. Vậy số hạng thứ $j$ không vượt quá $\frac{3 M q^N}{(1 - q)^j (1 - q^N)}$. Cộng $n$ số hạng lại và dùng $(1 - q)^j \ge (1 - q)^n$.

*Phần 2.* Tại $z = 0$, tổng này là trung bình của $f$ trên lưới. Trung bình của $\zeta^\nu$ là 1 nếu $N$ chia hết cả $\nu_1$ và $\nu_2$, và là 0 trong trường hợp còn lại. Vậy sai số là tổng của các hệ số $c_{(jN, kN)}$ với $(j, k) \ne (0, 0)$, trong đó $c_{(j,k)} = \binom{j+k}{j} / 3^{j+k+1}$. Hàm `Value` của Mục 1.3 cho:

| $N$ | sai số | $c_{(N,N)}$ | $c_{(N,0)} + c_{(0,N)}$ |
| --- | --- | --- | --- |
| 4 | $1.27 \cdot 10^{-2}$ | $3.56 \cdot 10^{-3}$ | $8.23 \cdot 10^{-3}$ |
| 8 | $2.03 \cdot 10^{-4}$ | $9.97 \cdot 10^{-5}$ | $1.02 \cdot 10^{-4}$ |
| 16 | $1.24 \cdot 10^{-7}$ | $1.08 \cdot 10^{-7}$ | $1.55 \cdot 10^{-8}$ |
| 32 | $1.78 \cdot 10^{-13}$ | $1.78 \cdot 10^{-13}$ | $3.60 \cdot 10^{-16}$ |

Với $N$ nhỏ, các lũy thừa của riêng một biến cũng đáng kể. Với $N$ lớn, hệ số của $(zw)^N$ quyết định sai số. Theo công thức Stirling,
$$ c_{(N,N)} = \binom{2N}{N} \frac{1}{3^{2N+1}} \approx \frac{1}{3 \sqrt{\pi N}} \Bigl( \frac49 \Bigr)^N . $$
Hệ số này giảm nhanh hơn cận của phần 1. Trong cận đó, mỗi $R_j$ phải nhỏ hơn 2, nên $q > \frac12$.
:::

::: solution exr:hsev-cartan-fails
*Phần 1.* Bằng quy nạp, $F^m(z, w) = (z, w + m z^2)$. Vậy số hạng bậc 2 tăng theo $m$, như trong chứng minh của @thm:hsev-cartan. Nhưng các thành phần của các điểm của $\mathbb{C}^2$ không có một cận chung $R$. Vậy ước lượng Cauchy không dẫn tới mâu thuẫn.

*Phần 2.* Cho $\Omega$ là $\mathbb{C}^2$ hoặc $\Delta \times \mathbb{C}$. Trong cả hai trường hợp, $F$ biến $\Omega$ lên chính nó, với ánh xạ ngược chỉnh hình $(z, w) \mapsto (z, w - z^2)$. Giả sử $\Phi \colon \Omega \to D$ song chỉnh hình với $D$ là một miền bị chặn. Đặt $G = \Phi \circ F \circ \Phi^{-1}$ và $p = \Phi(0)$. Khi đó $G \colon D \to D$ chỉnh hình với $G(p) = p$, và $G'(p) = \Phi'(0) \, I \, \Phi'(0)^{-1} = I$. Theo @thm:hsev-cartan, $G$ là ánh xạ đồng nhất, và $F$ cũng vậy. Điều này sai.
:::

::: solution exr:hsev-polydisc-automorphisms
Cho $F$ là một tự đẳng cấu của $\Delta^n$ và $b = F(0)$. Theo @prop:hsev-automorphisms, $G = \psi_b \circ F$ là một tự đẳng cấu với $G(0) = 0$. Theo @cor:hsev-circular, $G$ là hạn chế của một ánh xạ tuyến tính khả nghịch $L$ với $L(\Delta^n) = \Delta^n$. Như trong @exr:hsev-ball-automorphisms, suy ra $\lvert Lz \rvert_\infty = \lvert z \rvert_\infty$ với mọi $z$.

Gọi $(l_{ij})$ là ma trận của $L$. Với một hàng $i$, chọn $z$ có $\lvert z_j \rvert = 1$ và $l_{ij} z_j = \lvert l_{ij} \rvert$ với mọi $j$. Khi đó $\sum_j \lvert l_{ij} \rvert = \lvert (Lz)_i \rvert \le 1$. Với một cột $j$, ta có $\max_i \lvert l_{ij} \rvert = \lvert L e_j \rvert_\infty = 1$. Vậy mỗi cột $j$ có một phần tử có giá trị tuyệt đối 1 ở một hàng $i$ nào đó. Mọi phần tử khác của hàng này bằng 0, vì tổng của hàng không vượt quá 1. Vậy các cột khác nhau có các hàng khác nhau. Có $n$ cột và $n$ hàng, nên mỗi hàng $i$ có đúng một phần tử khác 0. Gọi phần tử đó là $c_i$, ở vị trí $\sigma(i)$. Khi đó $\lvert c_i \rvert = 1$, và $\sigma$ là một hoán vị.

Vậy $G(z)_i = c_i z_{\sigma(i)}$. Vì $F = \psi_b \circ G$, thành phần thứ $i$ của $F$ là $g_i(z_{\sigma(i)})$ với
$$ g_i(t) = \frac{b_i - c_i t}{1 - \bar b_i c_i t} . $$
Đây là một phép quay của $\Delta$, tiếp theo là một tự đẳng cấu của $\Delta$.
:::

::: solution exr:hsev-shears
*Phần 1.* Ta có $S_h(S_k(z, w)) = (z, w + k(z) + h(z))$, nên $S_h \circ S_k = S_{h+k}$, và $S_{-h}$ là ánh xạ ngược của $S_h$. Ta cũng có $S_h(0) = 0$, và $S_h'(0) = I$ vì $h'(0) = 0$. Nếu $S_h$ là ánh xạ đồng nhất, thì $h = 0$. Các đa thức $c_2 z^2 + \cdots + c_{N+1} z^{N+1}$ tạo thành một nhóm $\mathbb{C}^N$ gồm các hàm $h$ như vậy.

*Phần 2.* Đặt $S(z, w) = (z, w + z^2)$ và $T(z, w) = (z + w^2, w)$. Cả hai đều thuộc $G$. Khi đó $S(T(0, 1)) = S(1, 1) = (1, 2)$, và $T(S(0, 1)) = T(0, 1) = (1, 1)$.

*Phần 3.* Đặt $H = \frac{1}{k+1} (w p - z q)$. Với một đa thức thuần nhất $p$ bậc $k$, ta có $z \partial_1 p + w \partial_2 p = k p$: đẳng thức này đúng cho mỗi số hạng $z^i w^{k-i}$. Với $\partial_2 q = -\partial_1 p$, ta được
$$ (k+1) \, \partial_2 H = p + w \partial_2 p - z \partial_2 q = p + w \partial_2 p + z \partial_1 p = (k + 1) p . $$
Tương tự, $(k+1) \, \partial_1 H = w \partial_1 p - q - z \partial_1 q = -q - w \partial_2 q - z \partial_1 q = -(k+1) q$.

*Phần 4.* Lấy $H$ từ phần 3 và viết $H = \sum_l c_l \ell_l^{k+1}$ dưới dạng một tổng hữu hạn với $\ell_l = \alpha_l z + \beta_l w$. Đặt
$$ F_l(z, w) = (z, w) + (k + 1) c_l \, \ell_l(z, w)^k \, (\beta_l, -\alpha_l) . $$
Vì $\alpha_l \beta_l - \beta_l \alpha_l = 0$, hàm $\ell_l$ có cùng giá trị tại $F_l(z, w)$ và tại $(z, w)$. Vậy cũng công thức này với $-c_l$ cho ta ánh xạ ngược. Vì $k \ge 2$, ta có $F_l \in G$.

Số hạng được cộng thêm là $c_l \bigl( \partial_2 \ell_l^{k+1}, -\partial_1 \ell_l^{k+1} \bigr)$. Tổng của các số hạng này theo $l$ là $(\partial_2 H, -\partial_1 H) = (p, q)$.

Còn phải thấy rằng khi hợp các ánh xạ, các số hạng bậc $k$ được cộng lại. Cho $A$ và $B$ là các ánh xạ đa thức thuần nhất bậc $k$, và cho hai ánh xạ có dạng $x + A(x)$ và $x + B(x)$, với sai số $O(\lvert x \rvert^{k+1})$. Hợp của chúng là $x + B(x) + A(x + O(\lvert x \rvert^k))$, với sai số $O(\lvert x \rvert^{k+1})$. Như trong chứng minh của @eq:hsev-iterates, $A(x + O(\lvert x \rvert^k)) = A(x) + O(\lvert x \rvert^{2k-1})$, và $2k - 1 \ge k + 1$. Vậy hợp của mọi $F_l$ là ánh xạ $F$ cần tìm.

Bài tổng quan [@forstnerickutzschebauch2022] cho biết với các phép hợp như vậy của các phép trượt, ta có thể đi xa đến đâu.
:::

::: solution exr:hsev-lean
```lean
import Mathlib.Analysis.Complex.CauchyIntegral

open Metric Topology

theorem eq_zero_on_disc {g : ℂ → ℂ} {r : ℝ}
    (hg : DifferentiableOn ℂ g (ball 0 r)) (h0 : ∀ᶠ z in 𝓝 0, g z = 0) :
    ∀ z ∈ ball (0 : ℂ) r, g z = 0 := by
  intro z hz
  have hr : (0 : ℂ) ∈ ball (0 : ℂ) r := mem_ball_self (pos_of_mem_ball hz)
  exact (hg.analyticOnNhd isOpen_ball).eqOn_of_preconnected_of_eventuallyEq
    analyticOnNhd_const (convex_ball 0 r).isPreconnected hr h0 hz

theorem eq_zero_on_bidisc {f : ℂ × ℂ → ℂ} {r s : ℝ}
    (hf : DifferentiableOn ℂ f (ball 0 r ×ˢ ball 0 s))
    (h0 : ∀ᶠ p in 𝓝 ((0 : ℂ), (0 : ℂ)), f p = 0) :
    ∀ p ∈ ball (0 : ℂ) r ×ˢ ball (0 : ℂ) s, f p = 0 := by
  rintro ⟨z, w⟩ ⟨hz, hw⟩
  have hr : ball (0 : ℂ) r ∈ 𝓝 0 := ball_mem_nhds 0 (pos_of_mem_ball hz)
  have h1 : ∀ᶠ a in 𝓝 (0 : ℂ), f (a, w) = 0 := by
    filter_upwards [h0.curry_nhds, hr] with a ha har
    exact eq_zero_on_disc (g := fun b => f (a, b))
      (hf.comp (by fun_prop) fun b hb => ⟨har, hb⟩) ha w hw
  exact eq_zero_on_disc (g := fun a => f (a, w))
    (hf.comp (by fun_prop) fun a ha => ⟨ha, hw⟩) h1 z hz
```

Với lát cắt có $w$ cố định, định lý thứ nhất đòi hỏi lát cắt này bằng 0 ở gần $z = 0$. Đó là bước `h1`. Với $z$ gần 0, lát cắt có $z$ cố định bằng 0 ở gần $w = 0$, nên theo định lý thứ nhất, lát cắt này bằng 0 trên toàn bộ đĩa, kể cả tại $w$ đã cho.
:::
