---
title: "Lời giải"
source: content/N9-partial-differential-equations/03-laplace-equation/solutions.md
source_hash: "2965a226"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:plp-opening
1. Với mọi $c$: toán tử Laplace cho $2 - 2 = 0$, còn $xy$ và $z$ không đóng góp gì.
2. Hàm có dạng $\frac{A}{r} + B$ với $A + B = 1$ và $\frac{A}{2} + B = 0$. Vậy $A = 2$, $B = -1$, và giá trị tại $r = \frac32$ là $\frac43 - 1 = \frac13$.
3. Hàm thứ nhất điều hòa, theo @prop:plp-rotation với $R = -I$. Hàm thứ hai có toán tử Laplace bằng $2|\nabla u|^2$. Nó chỉ điều hòa nếu $\nabla u = 0$ ở mọi nơi, tức là chỉ khi $u$ là hằng.
:::

::: answer chk:plp-mean-values
1. Do tính đối xứng, các trung bình của $x_1^2, \dots, x_n^2$ bằng nhau, và tổng của chúng là $r^2$. Vậy mỗi trung bình bằng $\frac{r^2}{n}$. Trung bình của $x_2$ bằng $0$, nên trung bình của $3x_1^2 - x_2$ là $\frac{3r^2}{n}$.
2. Không. Hình cầu chứa điểm $0$, nơi $u$ có thể không xác định. Với $u = \log |x|$, trung bình trên một đường tròn như vậy là $\log r$, và $\log r > \log |x|$. Thật vậy, đặt $s = |x|/r < 1$ và cho $e$ là một vectơ đơn vị. Do tính đối xứng, trung bình của $\log|x + r\xi| - \log r$ trên đường tròn đơn vị bằng trung bình của $\log |e + s\xi|$. Hàm $y \mapsto \log |e + y|$ điều hòa khi $|y| < 1$, nên trung bình này bằng $\log |e| = 0$.
3. Trong @eq:plp-mollified, thừa số $\psi_\varepsilon(s)$ là hằng trên mỗi mặt cầu quanh $x$. Vậy nó ra ngoài được tích phân trên mặt cầu, và chỉ còn lại trung bình của $u$.
:::

::: answer chk:plp-maximum
1. Không. Khi đó $1$ sẽ là cực đại trên $\bar U$, đạt được trong $U$, và $u$ sẽ là hằng trên $U$ và trên $\bar U$. Nhưng cả $0$ và $1$ đều là giá trị biên.
2. Nhiều nhất là $0.01$, theo @cor:plp-uniqueness.
3. Theo @eq:plp-bound với $F = 1$, $R = 1$ và $n = 3$, ta có $|u(x)| \le \frac16 (1 - |x - c|^2) \le \frac16$.
:::

::: answer chk:plp-hopf
1. Nó âm. Nguyên lý cực đại mạnh cho $-u$ cho $u > u(z)$ bên trong hình cầu. Vậy bổ đề Hopf áp dụng được cho $-u$ và cho $\partial_\nu(-u)(z) > 0$.
2. Dữ kiện phải thỏa mãn $n\omega_n = \int h \, dS = -\int f \, dx = -f \omega_n$, nên $f = -n$. Khi đó $u = \frac12 |x|^2$ là một nghiệm, vì $\Delta u = n$ và $\partial_\nu u = |x| = 1$ trên mặt cầu.
3. Gần tâm thì $\Delta v < 0$, nên nguyên lý cực đại không áp dụng được cho $u + \eta v$ ở đó. Vành cũng cho một mặt cầu trong mà trên đó $u$ nhỏ hơn $u(z)$ một lượng cố định $m$.
:::

::: answer chk:plp-derivatives
1. Với mỗi $r < 1$, $|\nabla u(0)| \le \frac{4}{\pi r}$. Vậy $|\nabla u(0)| \le \frac4\pi \approx 1.27$. Với $u = x_1$ giá trị này là $1$.
2. Có. Vì $5 + \sqrt{|x|} \le 6(1 + |x|)$, phần 2 của @cor:plp-liouville cho thấy $u$ là afin. Một hàm afin khác hằng tăng như $|x|$ dọc theo một đường thẳng nào đó, tức là nhanh hơn $\sqrt{|x|}$.
3. Nó bằng $0$, theo nhận xét sau @prop:plp-analytic: $\mathbb{R}^2$ liên thông.
:::

::: answer chk:plp-harnack
1. Với $\frac{\rho}{R} = \frac13$, các chặn @eq:plp-harnack-r3 là $\frac{2/3}{16/9} = \frac38$ và $\frac{4/3}{4/9} = 3$. Vậy $\frac34 \le u(x) \le 6$.
2. Dãy không tăng ở những nơi $x_1 < 0$. Bất đẳng thức $u_k \le u_{k+1}$ phải đúng trên toàn bộ $U$.
3. Một hàm afin $u \ge 0$ trên $(-1, 1)$ có dạng $a + bx$ với $|b| \le a$. Thương $\frac{a + |b|/2}{a - |b|/2}$ lớn nhất khi $|b| = a$, và khi đó nó bằng $3$. Vậy $C = 3$.
:::

::: answer chk:plp-weyl
1. Có. Tập các điểm có $x_1$ hữu tỉ là một tập có độ đo không, nên các tích phân bằng các tích phân của $x_2$, một hàm điều hòa. Vậy $v = x_2$.
2. Cho $\varphi \in C_c^\infty(U)$ triệt tiêu ở ngoài tập compact $K$. Khi đó $\int_U u_k \, \Delta\varphi \, dx = 0$, và $\big| \int_U (u - u_k) \Delta\varphi \, dx \big| \le \max |\Delta\varphi| \int_K |u - u_k| \, dx \to 0$. Vậy @eq:plp-weyl đúng cho $u$, và @thm:plp-weyl cho khẳng định cần chứng minh.
3. Hàm $u$ có thể không khả tích trên $U$, mà chỉ khả tích trên các tập con compact. Ngoài ra, với $x$ gần $\partial U$ hình cầu $B(x, \varepsilon)$ ra khỏi $U$, và khi đó $\psi$ không thuộc $C_c^\infty(U)$.
:::

::: answer chk:plp-subharmonic
1. Toán tử Laplace cho $2 + 2a$. Theo @prop:plp-subharmonic-rules, hàm là điều hòa dưới khi và chỉ khi $a \ge -1$.
2. Không. Hàm $\max(x_1, 0)$ là điều hòa dưới trên $\mathbb{R}^n$, và nó bằng $0$ trên một nửa không gian.
3. Trên mặt cầu các giá trị bằng $1$, nên $h = 1$. Phép nâng bằng $1$ trên hình cầu và bằng $|x|^2$ ở bên ngoài.
:::

::: answer chk:plp-discrete
1. Có bốn ẩn. Do tính đối xứng, hai ẩn phía trên có cùng một giá trị $a$ và hai ẩn phía dưới có cùng giá trị $b$. Khi đó $4a = 1 + a + b$ và $4b = a + b$. Vậy $a = 3b$ và $9b = 1 + b$. Từ đó $b = \frac18$ và $a = \frac38$.
2. Ta cần $N^2 \ge \frac{\pi^4}{48} \cdot 10^6$, nên $N \ge 1425$. Theo bảng, sai số thực sự cho hàm ở đó nhỏ hơn.
3. Theo @eq:plp-energy-step, nó không làm thay đổi $J$. Nghiệm là điểm cực tiểu duy nhất của $J$, nên một điểm xuất phát khác có $J$ lớn hơn. Các giá trị không thể hội tụ về nghiệm, vì $J$ liên tục. Chúng cũng không thể hội tụ về các giá trị khác. Tại một giới hạn mọi thay đổi $2d$ đều bằng $0$, nên mọi phương trình đều được thỏa mãn, và giới hạn sẽ là nghiệm.
:::

::: answer chk:plp-c1-link
1. $\omega_{\mathrm{opt}} = 1.9391$ và $\rho = 0.9391$. Số lượt quét vào khoảng $\log 10 / (-\log 0.9391) = 37$.
2. Với $|\Delta_h E| \le \tau$ ta có $AE = -h^2 \Delta_h E$. Vậy $|E| \le \frac{\tau}{8}$ nói rằng chuẩn cực đại của $A^{-1}$ không vượt quá $\frac{1}{8h^2} = \frac{N^2}{8}$.
:::

## Lời giải

::: solution exr:plp-which
1. $6x - 6x = 0$: điều hòa.
2. $4e^{2x} \sin y - e^{2x} \sin y = 3e^{2x} \sin y$: không điều hòa.
3. $2 + 2 - 4 = 0$: điều hòa.
4. Điều hòa: đây là $|x|^{2 - n}$ với $n = 4$. Theo @eq:plp-radial-laplacian, toán tử Laplace cho $6r^{-4} + \frac3r (-2r^{-3}) = 0$.
5. $2r^{-3} + \frac1r (-r^{-2}) = r^{-3}$: không điều hòa.
:::

::: solution exr:plp-constant
Toán tử Laplace cho $2 + 2 + 2a$. Giá trị này bằng $0$ khi $a = -2$. Hàm là điều hòa dưới khi và chỉ khi $4 + 2a \ge 0$, tức là khi $a \ge -2$.
:::

::: solution exr:plp-mean
Do tính đối xứng, các trung bình của $x^2$, $y^2$ và $z^2$ bằng nhau, và tổng của chúng là $1$. Trung bình của $y$ bằng $0$. Vậy trung bình cần tìm là $\frac13$.

Một điểm của mặt cầu thứ hai có dạng $(1 + 2\xi_1, 2 + 2\xi_2, 2\xi_3)$ với $|\xi| = 1$. Tại đó hàm bằng $1 + 4\xi_1 + 4\xi_1^2 + 6 + 6\xi_2$. Trung bình của nó là $1 + \frac43 + 6 = \frac{25}{3}$. Giá trị tại tâm là $7$. Hàm $x^2$ không điều hòa, nên hai số này khác nhau.
:::

::: solution exr:plp-max-disc
Hàm điều hòa, nên cực đại và cực tiểu nằm trên đường tròn. Ở đó $x^2 - y^2 = \cos 2\theta$. Cực đại $1$ đạt được tại $(\pm 1, 0)$ và cực tiểu $-1$ đạt được tại $(0, \pm 1)$. Hàm không phải hằng và hình tròn liên thông, nên không có thêm điểm nào bên trong.
:::

::: solution exr:plp-radial
1. Với $x \ne 0$ ta có $\frac{\partial r}{\partial x_j} = \frac{x_j}{r}$, nên $u_{x_j} = \varphi'(r) \frac{x_j}{r}$. Khi đó
$$ u_{x_j x_j} = \varphi''(r) \frac{x_j^2}{r^2} + \varphi'(r) \Big( \frac1r - \frac{x_j^2}{r^3} \Big) . $$
Lấy tổng theo $j$. Vì $\sum x_j^2 = r^2$, tổng bằng $\varphi'' + \varphi' \big( \frac{n}{r} - \frac1r \big)$.
2. Ta có $\frac{d}{dr} \big( r^{n-1} \varphi' \big) = r^{n-1} \big( \varphi'' + \frac{n-1}{r} \varphi' \big)$. Vậy $u$ điều hòa khi và chỉ khi $r^{n-1} \varphi'(r)$ là một hằng số $c$ trên $(a, b)$, nghĩa là $\varphi'(r) = c r^{1-n}$. Khi $n = 2$ điều này cho $\varphi = c \log r + B$. Khi $n \ge 3$ nó cho $\varphi = \frac{c}{2 - n} r^{2-n} + B$. Với $A = c$ và $A = \frac{c}{2-n}$ ta được @eq:plp-radial.
:::

::: solution exr:plp-square-harmonic
Ta có $\Delta(u^2) = 2|\nabla u|^2 + 2u \Delta u = 2|\nabla u|^2$. Vậy $\nabla u = 0$ trên $U$, và $u$ là hằng trên tập liên thông $U$. Nếu $U$ không liên thông, $u$ là hằng trên mỗi thành phần, và các hằng số này có thể khác nhau: khi đó $u$ và $u^2$ đều điều hòa.
:::

::: solution exr:plp-ball-source
Phần 2 của @prop:plp-bound với $g = 0$, $F = 1$, $c = 0$, $R = 1$ cho $u \le \frac{1 - |x|^2}{2n}$. Phần 1 với $0$ và $u$ cho $u \ge 0$. Bản thân hàm $v = \frac{1 - |x|^2}{2n}$ là một nghiệm: $-\Delta v = \frac{2n}{2n} = 1$ và $v = 0$ trên mặt cầu. Theo tính duy nhất $u = v$, và chặn trên đạt được ở mọi nơi.
:::

::: solution exr:plp-gradient-subharmonic
Viết $u_i$ và $u_{ij}$ cho các đạo hàm. Theo @cor:plp-smooth, mỗi $u_i$ điều hòa, nên $\Delta(u_i^2) = 2|\nabla u_i|^2$. Lấy tổng theo $i$ ta được
$$ \Delta |\nabla u|^2 = 2 \sum_{i,j} u_{ij}^2 \ge 0 . $$
Theo @prop:plp-subharmonic-rules, $|\nabla u|^2$ là điều hòa dưới. Nếu nó có cực đại tại một điểm của tập liên thông $U$ thì nó là hằng. Khi đó mọi $u_{ij}$ bằng $0$, mọi $u_i$ là hằng, và $u$ là afin. Vậy với các $u$ khác, hàm $|\nabla u|$ không có cực đại trong $U$. Với một trường không có nguồn, cường độ lớn nhất nằm trên biên.
:::

::: solution exr:plp-positive
Cho $x, y \in \mathbb{R}^n$ và $d = |x - y|$. Với $R > 0$ ta có $B(x, R) \subseteq B(y, R + d)$. Vì $u > 0$, tính chất giá trị trung bình trên cả hai hình cầu cho
$$ u(x) \le \frac{1}{\omega_n R^n} \int_{B(y, R + d)} u \, d\xi = \Big( \frac{R + d}{R} \Big)^n u(y) . $$
Cho $R \to \infty$. Khi đó $u(x) \le u(y)$. Hai điểm có thể đổi vai trò cho nhau, nên $u(x) = u(y)$.

Nếu $u \le M$ thì $M + 1 - u$ điều hòa và dương, nên nó là hằng.
:::

::: solution exr:plp-gradient
1. Đặt $B = B(x, r)$. Hàm $e \cdot \nabla u = \operatorname{div}(ue)$ điều hòa theo @cor:plp-smooth. Theo tính chất giá trị trung bình và @eq:plp-divergence với $F = ue$,
$$ e \cdot \nabla u(x) = \frac{1}{\omega_n r^n} \int_B \operatorname{div}(ue) \, dy = \frac{1}{\omega_n r^n} \int_{\partial B} u \, (e \cdot \nu) \, dS . $$
Ở đây $|e \cdot \nu| \le 1$, và diện tích của $\partial B$ là $n \omega_n r^{n-1}$. Vậy $|e \cdot \nabla u(x)| \le \frac{n}{r} \max_{\partial B} |u|$. Nếu $\nabla u(x) \ne 0$, hãy lấy $e = \nabla u(x)/|\nabla u(x)|$.
2. Cùng công thức đó cho $|e \cdot \nabla u(x)| \le \frac{n}{r} \max_{\partial B} |u| \cdot \mu$, trong đó $\mu$ là trung bình của $|e \cdot \nu|$ trên mặt cầu. Khi $n = 3$, với $t = e \cdot \nu$ như trong @ex:plp-shell, ta có $\mu = \frac12 \int_{-1}^1 |t| \, dt = \frac12$. Chặn thu được là $\frac{3}{2r} \max_{\partial B} |u|$.
:::

::: solution exr:plp-polynomial
Cho $|\alpha| = m = k + 1$, $x \in \mathbb{R}^n$ và $r > 0$. Trên $\bar B(x, r)$ ta có $|u| \le C(1 + |x| + r)^k$. Theo @eq:plp-derivative-bound
$$ |D^\alpha u(x)| \le \Big( \frac{nm}{r} \Big)^{k+1} C (1 + |x| + r)^k . $$
Khi $r \to \infty$ vế phải dần tới $0$. Vậy mọi đạo hàm cấp $k + 1$ đều bằng $0$ trên $\mathbb{R}^n$. Công thức Taylor tại $0$ (phần 1 của @thm:taylor-higher-order-rn) có phần dư bằng $0$, nên $u$ trùng với đa thức Taylor bậc không quá $k$ của nó.
:::

::: solution exr:plp-removable
1. Đặt $w = u - h$ khi $0 < |x| < \rho$. Cả hai hàm đều bị chặn, nên $|w| \le K$, và $w$ liên tục tới tận $|x| = \rho$ với giá trị $0$ ở đó. Đặt $G(x) = \log \frac{\rho}{|x|}$ khi $n = 2$ và $G(x) = |x|^{2-n} - \rho^{2-n}$ khi $n \ge 3$. Theo @prop:plp-radial, $G$ điều hòa. Nó dương khi $0 < |x| < \rho$, bằng $0$ khi $|x| = \rho$, và $G \to \infty$ khi $x \to 0$.
   Cho $\varepsilon > 0$. Với $\delta > 0$ đủ nhỏ ta có $\varepsilon G \ge K$ trên mặt cầu $|x| = \delta$. Vậy $\pm w - \varepsilon G \le 0$ trên cả hai mặt cầu biên của vành khăn $\delta < |x| < \rho$. Theo nguyên lý cực đại, $|w| \le \varepsilon G$ trong vành khăn. Vì $\delta$ có thể nhỏ tùy ý, điều này đúng khi $0 < |x| < \rho$. Cho $\varepsilon \to 0$. Khi đó $w = 0$, nên $u = h$ khi $0 < |x| < \rho$. Hàm $h$ cũng điều hòa tại $0$, và nó thác triển $u$.
2. Chặn chỉ được dùng cho $\varepsilon G \ge |w|$ trên mặt cầu nhỏ. Khi $n \ge 3$, chỉ cần $|x|^{n-2} u(x) \to 0$ khi $x \to 0$. Hàm $|x|^{2-n}$ cho thấy ta không thể đòi hỏi ít hơn giới hạn này.
:::

::: solution exr:plp-exterior
1. Theo @prop:plp-radial, lấy $\log |x|$ khi $n = 2$ và $1 - |x|^{2-n}$ khi $n \ge 3$. Cùng với $u = 0$, điều này cho hai nghiệm có cùng giá trị biên.
2. Gọi $w$ là hiệu của hai nghiệm. Nó điều hòa trên $E$, bằng $0$ khi $|x| = 1$, và dần tới $0$ ở vô cực. Cho $\varepsilon > 0$, và lấy $S$ sao cho $|w| \le \varepsilon$ khi $|x| \ge S$. Theo nguyên lý cực đại trên $1 < |x| < S$, ta có $|w| \le \varepsilon$ ở đó. Vậy $|w| \le \varepsilon$ trên $E$ với mọi $\varepsilon$, và $w = 0$.
3. Gọi $|w| \le K$ là hiệu của hai nghiệm bị chặn, và cho $\varepsilon > 0$. Với $S > 1$ sao cho $\varepsilon \log S \ge K$, ta có $\pm w \le \varepsilon \log |x|$ khi $|x| = 1$ và khi $|x| = S$. Vậy điều này đúng khi $1 < |x| < S$. Vì $S$ có thể lớn tùy ý, $|w| \le \varepsilon \log |x|$ trên $E$. Cho $\varepsilon \to 0$.
:::

::: solution exr:plp-corner
1. $\Delta(xy) = 0$. Trong $Q$ cả hai tọa độ đều dương, nên $u < 0 = u(0)$, và $u \le 0$ trên $\bar Q$. Gradient $(-y, -x)$ bằng $0$ tại gốc tọa độ.
2. Giả sử $B(c, \rho) \subseteq Q$ có $0$ nằm trên biên. Khi đó $|c| = \rho$. Hình cầu nằm trong $x > 0$, nên $c_1 \ge \rho$, và tương tự $c_2 \ge \rho$. Khi đó $|c| \ge \sqrt2 \, \rho > \rho$, mâu thuẫn. Vậy @thm:plp-hopf không áp dụng được tại $0$.
3. Đặt $u = -r^{\pi/\alpha} \sin \frac{\pi\theta}{\alpha}$, tức là đối của phần ảo của $z^{\pi/\alpha}$. Hàm này điều hòa trên $S$, âm ở đó, và bằng $0$ trên hai cạnh thẳng. Vì $\frac{\pi}{\alpha} > 1$, ta có $\frac{u}{r} \to 0$ khi $r \to 0$. Vậy đạo hàm tại $0$ theo mọi hướng đều bằng $0$. Khi $\alpha = \frac\pi2$, hàm này là $-2xy$.
:::

::: solution exr:plp-harnack-1887
1. Cho $r < S < R$. Công thức Poisson trong hình tròn bán kính $S$ là
$$ u(re^{i\theta}) = \frac{1}{2\pi} \int_0^{2\pi} \frac{S^2 - r^2}{S^2 - 2Sr \cos(\theta - t) + r^2} \, u(Se^{it}) \, dt . $$
Mẫu số nằm giữa $(S - r)^2$ và $(S + r)^2$. Vậy nhân nằm giữa $\frac{S - r}{S + r}$ và $\frac{S + r}{S - r}$. Vì $u \ge 0$, và vì trung bình của $u(Se^{it})$ là $u(0)$, ta được các chặn với $S$ thay cho $R$. Cho $S \to R$.
2. Viết $q = q(r)$. Hàm $M - u$ lớn hơn hay bằng $0$, và $q(|z|) \le q$ khi $|z| \le r$. Vậy $M - u(z) \ge \frac1q (M - u(0))$. Tương tự, $u(z) - m \ge \frac1q (u(0) - m)$. Do đó
$$ \max_{|z| \le r} u \le M - \frac{M - u(0)}{q} , \qquad \min_{|z| \le r} u \ge m + \frac{u(0) - m}{q} . $$
Hiệu không vượt quá $(M - m) \big( 1 - \frac1q \big)$, và $1 - \frac{R - r}{R + r} = \frac{2r}{R + r}$.
3. Theo phần 2, $\omega(r) \le \frac{2r}{R + r} \, \omega(R) \le 2r \, \frac{\omega(R)}{R}$ với mọi $R > r$. Nếu $\frac{\omega(R)}{R}$ không luôn lớn hơn một số dương nào đó, thì nó nhỏ tùy ý với một $R$ lớn nào đó. Vậy $\omega(r) = 0$ với mọi $r$, và $u$ là hằng. Hàm $x$ với $\omega(R) = 2R$ cho thấy điều kiện này là sắc.
:::

::: solution exr:plp-hopf-1952
1. Giả sử $w$ có một cực đại địa phương tại $x$. Khi đó $\nabla w(x) = 0$, và ma trận $H$ các đạo hàm cấp hai thỏa mãn $e^{\mathsf T} H e \le 0$ với mọi $e$. Cho $e_1, \dots, e_n$ là các vectơ riêng trực chuẩn của ma trận $(a_{ij}(x))$ với các trị riêng $\mu_k \ge \lambda > 0$. Khi đó $Lw(x) = \sum_{i,j} a_{ij} H_{ij} = \sum_k \mu_k \, e_k^{\mathsf T} H e_k \le 0$.
2. Các đạo hàm của $e^{-\alpha|x|^2}$ là $-2\alpha x_i e^{-\alpha|x|^2}$ và $(4\alpha^2 x_i x_j - 2\alpha \delta_{ij}) e^{-\alpha|x|^2}$, trong đó $\delta_{ij}$ bằng $1$ khi $i = j$ và bằng $0$ trong các trường hợp khác. Mỗi $a_{ii}$ không vượt quá $\Lambda$. Vậy khi $\frac R2 < |x| < R$
$$ Lv \ge 2\alpha e^{-\alpha|x|^2} \big( 2\alpha\lambda|x|^2 - n\Lambda - \beta|x| \big) \ge 2\alpha e^{-\alpha|x|^2} \Big( \frac{\alpha\lambda R^2}{2} - n\Lambda - \beta R \Big) . $$
   Biểu thức này dương khi $\alpha > \frac{2(n\Lambda + \beta R)}{\lambda R^2}$. Trong chứng minh của @thm:plp-hopf, hàm $w = u - u(z) + \eta v$ bây giờ có $Lw > 0$ trong vành khăn. Theo phần 1 nó không có cực đại trong vành khăn, nên cực đại của nó trên vành khăn đóng nằm trên một trong hai mặt cầu. Ở đó $w \le 0$. Phần còn lại của chứng minh không thay đổi.
3. Gọi $M$ là cực đại và $W = \{ x \in U : u(x) = M \}$. Giả sử $W \ne U$. Vì $U$ liên thông và $W$ đóng trong $U$ và khác rỗng, $W$ không mở. Vậy có một $y \in W$ sao cho mỗi hình cầu quanh $y$ đều chứa điểm của $U \setminus W$. Lấy $d > 0$ với $B(y, 2d) \subseteq U$ và một điểm $p \in B(y, d)$ với $u(p) < M$. Khoảng cách $\rho$ từ $p$ tới $W$ thỏa mãn $0 < \rho \le |p - y| < d$. Hình cầu $\bar B(p, d)$ nằm trong $U$. Vậy khoảng cách đạt được tại một điểm $z \in W$, và $u < M$ trên $B(p, \rho)$.
   Theo phần 2, đạo hàm của $u$ tại $z$ theo hướng $z - p$ dương. Nhưng $z$ là một điểm của $U$ mà tại đó $u$ đạt cực đại, nên $\nabla u(z) = 0$. Đây là một mâu thuẫn, và $W = U$.
:::

::: solution exr:plp-best-factor
Hàm `BestFactor` của gói cho các số sau.

| $N$ | $\omega$ tốt nhất | Số lượt quét | Số lượt quét với $\omega = 1$ | $\frac{2}{\omega} - 1$ | $\sin\frac{\pi}{N}$ |
| --- | --- | --- | --- | --- | --- |
| $8$ | $1.45$ | $33$ | $131$ | $0.379$ | $0.383$ |
| $16$ | $1.68$ | $67$ | $491$ | $0.190$ | $0.195$ |
| $32$ | $1.83$ | $135$ | $1820$ | $0.093$ | $0.098$ |

Thừa số tốt nhất tiến về $2$ khi $N$ tăng. Mỗi lần $N$ tăng gấp đôi, số lượt quét tăng gấp đôi với thừa số tốt nhất, còn với $\omega = 1$ nó tăng theo một thừa số gần $4$. Hai cột cuối gần nhau, điều này gợi ý $\omega = \frac{2}{1 + \sin(\pi/N)}$. Đây là công thức của Young [@young1954]. Thừa số cần ít lượt quét nhất lớn hơn công thức một chút, vì quy tắc dừng chỉ thấy một số hữu hạn lượt quét.
:::

::: solution exr:plp-lean-add
Trong Mathlib, `HarmonicOnNhd f s` nói rằng `f` điều hòa tại mỗi điểm của `s`. Nghĩa là nó khả vi liên tục hai lần ở đó, và toán tử Laplace của nó bằng $0$ ở gần điểm đó. Với một tập mở, đây chính là định nghĩa của ta.

```lean
import Mathlib.Analysis.InnerProductSpace.Harmonic.Basic

open InnerProductSpace

theorem harmonic_sum {U : Set (EuclideanSpace ℝ (Fin 3))}
    {u v : EuclideanSpace ℝ (Fin 3) → ℝ}
    (hu : HarmonicOnNhd u U) (hv : HarmonicOnNhd v U) :
    HarmonicOnNhd (u + v) U :=
  hu.add hv
```

Trên giấy, chứng minh là $\Delta(u + v) = \Delta u + \Delta v = 0$.
:::
