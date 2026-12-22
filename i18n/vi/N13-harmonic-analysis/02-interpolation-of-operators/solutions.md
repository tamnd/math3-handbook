---
title: "Lời giải"
source: content/N13-harmonic-analysis/02-interpolation-of-operators/solutions.md
source_hash: "ac2048b9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hip-opening
1. Trung điểm của $(\frac12, \frac16)$ và $(\frac14, \frac14)$ là $(\frac38, \frac{5}{24})$. Vậy $p = \frac83$ và $q = \frac{24}{5}$.
2. Với $p = \frac43$, $p_0 = 1$ và $p_1 = 2$ ta có $\frac34 = 1 - \frac{\theta}{2}$, nên $\theta = \frac12$. Do đó $\lVert f \rVert_{4/3} \le 4^{1/2} \cdot 1^{1/2} = 2$.
:::

::: answer chk:hip-three-lines
1. Trên đường thẳng $\operatorname{Re} z = x$ số $|1 + z|$ nhỏ nhất tại $y = 0$. Vậy $M_x = \frac{1}{1 + x}$, và $\log M_x = -\log(1 + x)$ có đạo hàm cấp hai $\frac{1}{(1 + x)^2} > 0$.
2. Theo @eq:hip-three-lines, $M_x = 0$ với $0 < x < 1$. Theo tính liên tục $F = 0$ trên $S$.
3. Ta có $|e^{z^2}| = e^{x^2 - y^2} \le e$ trên $S$, nên $e^{z^2}$ bị chặn. Hàm $e^{-z^2}$ có môđun $e^{y^2 - x^2}$. Nó thỏa mãn điều kiện về độ tăng @eq:hip-growth, nhưng không bị chặn trên hai cạnh. Vậy không có các số $M_0$ và $M_1$, và mệnh đề không nói gì.
:::

::: answer chk:hip-riesz-thorin
1. Ta có $\frac1p = \frac23 + \frac13 \cdot \frac13 = \frac79$ và $\frac1q = \frac23 \cdot \frac12 + \frac13 \cdot \frac16 = \frac{7}{18}$. Vậy $T$ đưa $L^{9/7}$ vào $L^{18/7}$ với chuẩn không quá $8^{2/3} \cdot 1^{1/3} = 4$.
2. Trong công thức của $F(z)$. Ở đó $T f_z$ là một tổ hợp của các hàm cố định $T 1_{A_k}$ với các hệ số giải tích theo $z$. Bước cuối dùng lại tính tuyến tính trong $T s_n = T g_n + T h_n$.
3. Do các đối xứng của ma trận, chỉ cần xét $x = (1, a)$ với $0 \le a \le 1$. Tỉ số là $R(a) = \big( (1 + a)^{4/3} + (1 - a)^{4/3} \big)^{3/4} (1 + a^4)^{-1/4}$. Đặt $u = (1 + a)^{1/3}$ và $v = (1 - a)^{1/3}$. Với $0 < a < 1$ đạo hàm của $\log R$ chỉ triệt tiêu nếu $(u - v)(1 + a^4) = a^3 (u^4 + v^4)$. Vì $u^4 + v^4 = (1 + a) u + (1 - a) v$, điều này nói rằng $u - v = a^3 (u + v)$. Đặt $r = \frac vu$, khi đó $a = \frac{1 - r^3}{1 + r^3}$. Vậy $(1 - r)(1 + r^3)^3 = (1 + r)(1 - r^3)^3$. Ta chia cho $(1 - r)(1 + r) r^4$ và đặt $s = r + \frac1r$. Kết quả là $(s + 2)(s - 1)^3 = (s - 2)(s + 1)^3$, tức là $s^2 = 5$. Vậy $s = \sqrt5 = \varphi + \frac1\varphi$, và $r = \frac1\varphi$ vì $0 < r < 1$. Điểm tới hạn duy nhất là $a = \frac1\varphi$, vì ở đó $1 + a = \varphi$ và $1 - a = \varphi^{-2}$, nên $r^3 = \varphi^{-3}$. Theo @ex:hip-real-complex, $R = \sqrt3$ tại điểm này. Tại $a = 0$ và $a = 1$ tỉ số là $2^{3/4} < \sqrt3$. Vậy $\sqrt3$ là giá trị lớn nhất.
:::

::: answer chk:hip-kernels
1. Ta có $\frac1q = \frac23 + \frac56 - 1 = \frac12$, nên $q = 2$.
2. Chuẩn không quá $2^{2/3} \cdot 8^{1/3} = 2^{5/3} = 3.1748$.
3. Nó là $\frac{\pi}{\sin(\pi/4)} = \pi \sqrt2 = 4.4429$.
:::

::: answer chk:hip-marcinkiewicz
1. Với $1 < p < 3$.
2. Ta có $\frac1p = \frac12 + \frac14 = \frac34$ và $\frac1q = \frac14$, nên $p = \frac43$ và $q = 4$. Ở đây $r_0 = 2$, và ta bỏ hạng tử của $q_1 = \infty$. Vậy $C = 2 \big( \frac{4 \cdot 2}{4 - 2} \big)^{1/4} = 2\sqrt2$.
3. Cho $s' \le p < \infty$ và $\frac1r = \frac1p + \frac1s$, khi đó $r \ge 1$, và cho $\lVert f \rVert_p = 1$. Nếu $x^{-1/s} |f(x)| > \alpha$, thì $x^{-1/s} > t$ hoặc $|f(x)| > \frac{\alpha}{t}$. Vậy độ đo của tập này không quá $t^{-s} + t^p \alpha^{-p}$ với mỗi $t > 0$. Cách chọn $t^{s+p} = \alpha^p$ cho $2 \alpha^{-r}$. Vậy $T$ có kiểu yếu $(p, r)$. Hàm $f(x) = x^{-1/p} (\log x)^{-1/r} 1_{\{x > e\}}$ thuộc $L^p$, vì $\frac pr > 1$. Nhưng $|Tf|^r = \frac{1}{x \log x}$ với $x > e$ không khả tích. Vậy $T$ không có kiểu $(p, r)$.
:::

::: answer chk:hip-lorentz
1. Ta có $f^* = 3$ trên $(0, 1)$, $f^* = 1$ trên $[1, 3)$ và $f^* = 0$ sau đó. Vậy $\lVert f \rVert_{1,\infty} = \max(3 \cdot 1, 1 \cdot 3) = 3$ và $\lVert f \rVert_1 = 3 + 2 = 5$.
2. Ở đây $f^* = f$, và $t^{1/2} f^*(t) = 1$ trên $(0, 1)$. Vậy chỉ có thể $q = \infty$.
3. Với $2 < p < 4$, theo @thm:hip-restricted với $q_j = p_j$.
:::

::: answer chk:hip-fractional
1. Với $1 < p < 2$. Với $p = \frac32$ ta có $\frac1q = \frac23 - \frac12 = \frac16$, nên $q = 6$.
2. Trong phần xa. Điều kiện nói rằng $(n - a) p' > n$, và nếu không có nó thì tích phân trên $|y| \ge r$ phân kỳ.
3. Không. Theo @ex:hip-scaling một cận cần có $\frac1q = \frac1p - \frac an$, và số này nhỏ hơn $\frac1p$.
:::

::: answer chk:hip-stein
1. Với $z = iy$ thừa số có môđun $e^{-y^2} \le 1$, và với $z = 1 + iy$ môđun là $e^{1 - y^2} \le e$. Vậy $M_0 = 1$ và $M_1 = e$. Định lý cho cận $e^\theta$, còn chuẩn của $T_\theta$ là $e^{\theta^2} < e^\theta$.
2. Theo @eq:hip-bad-growth thừa số có môđun $1$ trên cả hai cạnh của dải, nhưng có môđun $e$ tại $z = \frac12$. Điều kiện về độ tăng không đúng, vì nó cần $a < \pi$, mà ở đây $a = \pi$.
:::

::: answer chk:hip-computing
1. Các cột có chuẩn $\ell^2$ là $\sqrt{10}$ và $\sqrt{20}$, nên chuẩn thứ nhất là $\sqrt{20} = 4.4721$. Các hàng có chuẩn $\ell^2$ là $\sqrt5$ và $5$, nên chuẩn thứ hai là $5$.
2. Chuẩn ít nhất là $5$. Ta không suy ra được gì thêm.
3. Bước cuối: $\sum_j x_j^p (f_j / x_j)^q \le \big( \sum_j x_j^p (f_j / x_j)^p \big)^{q/p}$ cần $q \le p$.
:::

## Lời giải

::: solution exr:hip-diagram
Ta có $g \in L^r$ với $1 \le r \le 2$, theo @eq:hip-log-convex. Bất đẳng thức Young cho các điểm với $\frac1q = \frac1p + \frac1r - 1$ và $\frac12 \le \frac1r \le 1$. Đây là miền $\frac1p - \frac12 \le \frac1q \le \frac1p$ của hình vuông. Các đỉnh của nó là $(0, 0)$, $(1, 1)$, $(1, \frac12)$ và $(\frac12, 0)$.
:::

::: solution exr:hip-identity
Cho $p \le q$ và $\lVert x \rVert_p = 1$. Khi đó $|x_j| \le 1$, nên $\sum |x_j|^q \le \sum |x_j|^p = 1$ với $q < \infty$, và $\lVert x \rVert_\infty \le 1$ với $q = \infty$. Vậy chuẩn không quá $1$, và một vectơ đơn vị của cơ sở chính tắc cho $1$.

Cho $p > q$. Bất đẳng thức Hölder cho $|x_j|^q \cdot 1$ với số mũ $\frac pq$ cho $\lVert x \rVert_q \le n^{\frac1q - \frac1p} \lVert x \rVert_p$. Vectơ $(1, \dots, 1)$ cho dấu bằng. Vậy chuẩn là $n^{\frac1q - \frac1p}$.
:::

::: solution exr:hip-three-values
Ta có $d_f = 6$ trên $[0, 1)$, $d_f = 4$ trên $[1, 2)$, $d_f = 1$ trên $[2, 5)$ và $d_f = 0$ trên $[5, \infty)$. Vậy $f^* = 5$ trên $(0, 1)$, $f^* = 2$ trên $[1, 4)$, $f^* = 1$ trên $[4, 6)$ và $f^* = 0$ sau đó. Các chuẩn là $\lVert f \rVert_1 = 5 + 6 + 2 = 13$ và $\lVert f \rVert_{1,\infty} = \sup_t t f^*(t) = \max(5, 8, 6) = 8$.
:::

::: solution exr:hip-hls-exponent
Ta có $\frac1q = \frac56 - \frac23 = \frac16$, nên $q = 6$. Tích phân kép là $\int |f| \, T_2 |f| \, dx$. Các số mũ $\frac65$ và $6$ liên hợp với nhau, nên bất đẳng thức Hölder và @thm:hip-hls cho cận $\lVert f \rVert_{6/5} \lVert T_2 |f| \rVert_6 \le C \lVert f \rVert_{6/5}^2$.
:::

::: solution exr:hip-log-convex
Với $p_0 = p_1$ không có gì để chứng minh. Cho $p_0 < p_1$; trong trường hợp còn lại ta đổi chỗ hai đầu mút.

*Hölder.* Nếu $p_1 = \infty$, thì $1 - \theta = \frac{p_0}{p}$. Từ $|f|^p \le \lVert f \rVert_\infty^{p - p_0} |f|^{p_0}$ ta có $\lVert f \rVert_p \le \lVert f \rVert_{p_0}^{p_0/p} \lVert f \rVert_\infty^{1 - p_0/p}$, và đây là điều cần chứng minh. Nếu $p_1 < \infty$, ta viết $|f|^p = |f|^{(1-\theta) p} \cdot |f|^{\theta p}$. Các số mũ $\frac{p_0}{(1 - \theta) p}$ và $\frac{p_1}{\theta p}$ liên hợp với nhau theo @eq:hip-theta. Bất đẳng thức Hölder cho
$$ \int |f|^p \, d\mu \le \Big( \int |f|^{p_0} \, d\mu \Big)^{\frac{(1-\theta) p}{p_0}} \Big( \int |f|^{p_1} \, d\mu \Big)^{\frac{\theta p}{p_1}} , $$
và lấy căn bậc $p$ ta được @eq:hip-log-convex.

*Ba đường thẳng.* Ta có thể giả sử $\lVert f \rVert_{p_0} > 0$. Đặt $F(z) = \int_{\{f \ne 0\}} |f|^{(1-z) p_0 + z p_1} \, d\mu$ với $z \in S$. Hàm dưới dấu tích phân có môđun $|f|^{(1-x) p_0 + x p_1} \le |f|^{p_0} + |f|^{p_1}$. Vậy $F$ bị chặn, và nó liên tục theo định lý hội tụ bị trội. Theo định lý Fubini và @thm:cif-morera nó chỉnh hình bên trong $S$. (Tập $\{f \ne 0\}$ là một hợp đếm được của các tập có độ đo hữu hạn, nên áp dụng được định lý Fubini.) Ở đây $M_x = F(x)$. Vậy @thm:hip-three-lines cho $F(\lambda) \le F(0)^{1-\lambda} F(1)^\lambda$ với $0 < \lambda < 1$. Lấy $\lambda = \frac{\theta p}{p_1}$. Theo @eq:hip-theta, $1 - \lambda = \frac{(1-\theta) p}{p_0}$, nên $(1 - \lambda) p_0 + \lambda p_1 = p$. Đây chính là bất đẳng thức như trên.
:::

::: solution exr:hip-schur
Cho $f \in L^p(\mu)$. Theo bất đẳng thức Hölder và điều kiện thứ nhất, với hầu khắp $y$
$$ \int |K(y, x)| |f(x)| \, d\mu(x) = \int |K|^{1/p'} u \cdot |K|^{1/p} u^{-1} |f| \, d\mu \le A \, v(y) \Big( \int |K(y, x)| \, u(x)^{-p} |f(x)|^p \, d\mu(x) \Big)^{1/p} . $$
Ta nâng bất đẳng thức này lên lũy thừa $p$ và lấy tích phân theo $y$. Theo định lý Tonelli và điều kiện thứ hai, kết quả không quá
$$ A^p \int u(x)^{-p} |f(x)|^p \int |K(y, x)| \, v(y)^p \, d\nu(y) \, d\mu(x) \le A^p B^p \int |f|^p \, d\mu . $$
Vậy vế trái của công thức thứ nhất hữu hạn với hầu khắp $y$. Nó ít nhất là $|Tf(y)|$, và ta suy ra điều cần chứng minh.
:::

::: solution exr:hip-hardy
Nhân là $K(y, x) = \frac1y 1_{\{x < y\}}$. Đặt $u(x) = x^{-1/(pp')}$ và $v(y) = y^{-1/(pp')}$. Khi đó
$$ \int_0^y \frac1y \, x^{-1/p} \, dx = p' \, y^{-1/p} , \qquad \int_x^\infty \frac1y \, y^{-1/p'} \, dy = p' \, x^{-1/p'} . $$
Vậy $A^{p'} = B^p = p'$, và $AB = (p')^{1/p' + 1/p} = p'$.

Để có cận dưới, cho $f(x) = x^{-1/p} 1_{(1,N)}(x)$, khi đó $\lVert f \rVert_p^p = \log N$. Với $1 < y < N$ ta có $Hf(y) = \frac1y \, p' (y^{1/p'} - 1) = p' y^{-1/p} (1 - y^{-1/p'})$. Do đó
$$ \frac{\lVert Hf \rVert_p^p}{\lVert f \rVert_p^p} \ge \frac{(p')^p}{\log N} \int_1^N (1 - y^{-1/p'})^p \, \frac{dy}{y} . $$
Thừa số $(1 - y^{-1/p'})^p$ tiến tới $1$ khi $y \to \infty$, nên vế phải tiến tới $(p')^p$ khi $N \to \infty$.
:::

::: solution exr:hip-maximal
Đặt $g = f$ ở nơi $|f| > \lambda\alpha$, $g = 0$ ở nơi khác, và $h = f - g$. Khi đó $Mh \le \lambda\alpha$, nên $Mf > \alpha$ kéo theo $Mg > (1 - \lambda)\alpha$. Theo cận yếu, tập $\{Mf > \alpha\}$ có độ đo không quá $\frac{3^n}{(1-\lambda)\alpha} \int_{\{|f| > \lambda\alpha\}} |f| \, dx$. Công thức bánh nhiều tầng và định lý Tonelli cho
$$ \lVert Mf \rVert_p^p \le \frac{3^n p}{1 - \lambda} \int |f| \int_0^{|f|/\lambda} \alpha^{p-2} \, d\alpha \, dx = \frac{3^n p}{(p - 1)(1 - \lambda) \lambda^{p-1}} \lVert f \rVert_p^p . $$
Tích $(1 - \lambda) \lambda^{p-1}$ lớn nhất tại $\lambda = \frac{p-1}{p} = \frac{1}{p'}$, và ở đó nó là $\frac1p (p')^{1-p}$. Vì $\frac{p}{p-1} = p'$, hằng số là $3^n p \, (p')^p$, và căn bậc $p$ của nó là $p' (3^n p)^{1/p}$.

Khi $p \to 1$ hằng số này tăng như $\frac{3^n}{p - 1}$, còn hằng số $2 (3^n p')^{1/p}$ của @ex:hip-maximal tăng như $\frac{2 \cdot 3^n}{p - 1}$. Vậy cấp là như nhau. Khi $p \to \infty$ hằng số mới tiến tới $1$ và hằng số cũ tiến tới $2$. Giới hạn $1$ là tốt nhất, vì $Mf \ge |f|$ hầu khắp nơi.
:::

::: solution exr:hip-finite
*Cận.* Từ @eq:uncp-dft ta đọc được $\lVert \hat f \rVert_\infty \le \frac1N \lVert f \rVert_1$. Định lý Plancherel nói rằng $\lVert \hat f \rVert_2 = N^{-1/2} \lVert f \rVert_2$. Với $\frac1p = 1 - \frac\theta2$, @thm:hip-riesz-thorin cho hằng số $N^{-(1-\theta)} N^{-\theta/2} = N^{-1/p}$.

*Các hàm trong danh sách.* Cho $f = c \, e^{2\pi i jm/N} 1_{a+H}$. Theo chứng minh của @prop:uncp-subgroups, $|\hat f|$ bằng $\frac{|c| |H|}{N}$ tại $\frac{N}{|H|}$ điểm và bằng $0$ ở nơi khác. Vậy $\lVert \hat f \rVert_{p'} = |c| \frac{|H|}{N} \big( \frac{N}{|H|} \big)^{1/p'} = |c| \big( \frac{|H|}{N} \big)^{1/p} = N^{-1/p} \lVert f \rVert_p$.

*Không có hàm nào khác.* Cho $\lVert f \rVert_p = 1$ và $\lVert \hat f \rVert_{p'} = N^{-1/p}$. Theo trường hợp dấu bằng của bất đẳng thức Hölder có $h$ với $\lVert h \rVert_p = 1$ và $\sum_k \hat f(k) h(k) = N^{-1/p}$. Trong chứng minh của @thm:hip-riesz-thorin bây giờ ta có $P(z) = Q(z) = p(1 - \frac z2)$. Cho $f_z, h_z$ và $F$ như ở đó, và đặt $G(z) = N^{1 - z/2} F(z)$. Khi đó $|G| \le 1$ trên hai cạnh, nên $|G| \le 1$ trên $S$, và $G(\theta) = 1$. Theo nguyên lý môđun cực đại $G = 1$ trên $S$.

Đặt $A = \operatorname{supp} f$ và $B = \operatorname{supp} h$. Đây cũng là giá của $f_0, f_1$ và của $h_0, h_1$. Từ $G(0) = 1$ ta có $\sum_k \widehat{f_0}(k) h_0(k) = \frac1N$, ở đó $\lVert f_0 \rVert_1 = \lVert h_0 \rVert_1 = 1$ và $|\widehat{f_0}| \le \frac1N$. Vậy $|\widehat{f_0}(k)| = \frac1N$ với mỗi $k \in B$. Điều này nghĩa là với $k \in B$ các số $f_0(j) e^{-2\pi i jk/N}$, $j \in A$, có cùng acgumen. Ta so sánh $k$ với $k' \in B$: số $e^{-2\pi i j (k - k')/N}$ như nhau với mọi $j \in A$. Vậy $N$ chia hết $(j - j')(k - k')$ với $j, j' \in A$ và $k, k' \in B$.

Gọi $H$ là nhóm con sinh bởi các hiệu $j - j'$. Khi đó $A \subseteq a + H$ với mỗi $a \in A$. Nếu $b \in B$, thì $e^{2\pi i h (k - b)/N} = 1$ với mọi $h \in H$ và $k \in B$.

Từ $G(1) = 1$ ta có $\sum_k \widehat{f_1}(k) h_1(k) = N^{-1/2}$, ở đó $\lVert h_1 \rVert_2 = 1$ và $\lVert \widehat{f_1} \rVert_2 = N^{-1/2}$. Đây là dấu bằng trong bất đẳng thức Cauchy-Schwarz, nên $\widehat{f_1} = N^{-1/2} \, \overline{h_1}$, và giá của nó là $B$. Theo công thức nghịch đảo, với $h \in H$,
$$ f_1(j + h) = \sum_{k \in B} \widehat{f_1}(k) \, e^{2\pi i (j + h) k/N} = e^{2\pi i h b/N} f_1(j) . $$
Vậy $A = a + H$, và $f_1(j) = c_1 e^{2\pi i j b/N}$ trên $A$. Vì $f$ có acgumen của $f_1$ và $|f| = |f_1|^{2/p}$, nó có cùng dạng.
:::

::: solution exr:hip-hls-ends
1. Cho $f = 0$ ngoài $B_R(0)$. Với $|x| \ge R$ và $|y| \le R$ ta có $|x - y| \le 2|x|$, nên $T_a f(x) \ge (2|x|)^{a-n} \int f \, dy$. Do đó $(T_a f)^{n/(n-a)} \ge c |x|^{-n}$ với $|x| \ge R$, trong đó $c > 0$. Trong tọa độ cực $\int_{\{|x| > R\}} |x|^{-n} \, dx = n \omega_n \int_R^\infty \frac{dr}{r} = \infty$.

2. Trong tọa độ cực $\int |f|^{n/a} \, dx = n \omega_n \int_0^{1/2} (\log \frac1r)^{-n/a} \frac{dr}{r}$. Với $s = \log \frac1r$ tích phân này là $n \omega_n \int_{\log 2}^\infty s^{-n/a} \, ds$, và nó hữu hạn vì $\frac na > 1$. Cho $0 < |x| < \frac12$. Nếu $|y| \ge |x|$, thì $|x - y| \le 2|y|$. Vậy
$$ T_a f(x) \ge 2^{a-n} \int_{\{|x| < |y| < 1/2\}} \frac{|y|^{a-n} |y|^{-a}}{\log(1/|y|)} \, dy = 2^{a-n} n \omega_n \int_{\log 2}^{\log(1/|x|)} \frac{ds}{s} , $$
và vế phải tiến tới $\infty$ khi $x \to 0$.
:::

::: solution exr:hip-paley
Với $p = 2$ đây là định lý Plancherel. Trên $Y = \mathbb{R}^n \setminus \{0\}$ đặt $d\nu = |\xi|^{-2n} \, d\xi$, một độ đo $\sigma$-hữu hạn, và đặt $Tf(\xi) = |\xi|^n \hat f(\xi)$. Toán tử này tuyến tính trên $L^1(\mathbb{R}^n) + L^2(\mathbb{R}^n)$, và
$$ \int_Y |Tf|^p \, d\nu = \int_{\mathbb{R}^n} |\hat f(\xi)|^p \, |\xi|^{n(p-2)} \, d\xi . $$
Với $p = 2$ vế phải là $\lVert f \rVert_2^2$, nên $T$ có kiểu $(2, 2)$ với hằng số $1$. Cho $f \in L^1$, $f \ne 0$ và $\alpha > 0$. Nếu $|Tf(\xi)| > \alpha$, thì $|\xi|^n > s$ với $s = \alpha / \lVert f \rVert_1$. Vậy
$$ \nu\{ |Tf| > \alpha \} \le n \omega_n \int_{s^{1/n}}^\infty r^{-2n + n - 1} \, dr = \frac{\omega_n}{s} = \frac{\omega_n \lVert f \rVert_1}{\alpha} . $$
Vậy $T$ có kiểu yếu $(1, 1)$. Dùng @thm:hip-marcinkiewicz với $p_j = q_j$, ta có điều cần chứng minh với $1 < p < 2$.
:::

::: solution exr:hip-dual
*Bất đẳng thức.* Theo phần 4 của @prop:hip-rearrangement và $g^*(t) \le t^{-1/p'} \lVert g \rVert_{p',\infty}$,
$$ \int |fg| \, d\mu \le \int_0^\infty f^* g^* \, dt \le \lVert g \rVert_{p',\infty} \int_0^\infty t^{1/p - 1} f^*(t) \, dt = \lVert g \rVert_{p',\infty} \lVert f \rVert_{p,1} . $$

*Hàm $g$.* Cho $X_1 \subseteq X_2 \subseteq \cdots$ là các tập có độ đo hữu hạn với hợp $X$. Theo @prop:hip-lorentz, $|\ell(1_E)| \le K p \, \mu(E)^{1/p}$ với $E \subseteq X_n$. Nếu $E$ là hợp rời của $E_1, E_2, \dots$, thì $\mu(E \setminus (E_1 \cup \dots \cup E_m)) \to 0$. Vậy $E \mapsto \ell(1_E)$ cộng tính đếm được trên các tập con của $X_n$, và nó triệt tiêu trên các tập có độ đo không. Ta áp dụng @thm:radn-radon-nikodym cho phần thực và phần ảo của nó. Ta được một hàm khả tích trên $X_n$, và theo tính duy nhất các hàm này ghép lại thành một hàm $g$ trên $X$. Vậy $\ell(f) = \int fg \, d\mu$ với mỗi hàm đơn giản $f$ triệt tiêu ngoài một $X_n$ nào đó. Một hàm đo được bị chặn $f$ triệt tiêu ngoài $X_n$ là giới hạn đều của các hàm $s_k$ như vậy, và $\lVert f - s_k \rVert_{p,1} \le p \, \mu(X_n)^{1/p} \sup |f - s_k|$. Vậy công thức cũng đúng với $f$ này.

*Chuẩn của $g$.* Cho $\alpha > 0$ và $E = X_n \cap \{ |g| > \alpha \}$. Với $f = \overline{\operatorname{sgn} g} \, 1_E$ ta có $\alpha \mu(E) \le \int_E |g| \, d\mu = \ell(f) \le K p \, \mu(E)^{1/p}$, nên $\alpha \mu(E)^{1/p'} \le pK$. Cho $n \to \infty$. Khi đó $\lVert g \rVert_{p',\infty} \le pK$.

*Mọi $f$.* Cho $f \in L^{p,1}$ và $f_n = f$ trên $X_n \cap \{ |f| \le n \}$, $f_n = 0$ ở nơi khác. Khi đó $|f - f_n| \le |f|$ giảm tới $0$ hầu khắp nơi. Vì $d_f(\alpha) < \infty$ với $\alpha > 0$, hàm phân phối của $f - f_n$ tiến tới $0$ tại mỗi $\alpha > 0$, và do đó $(f - f_n)^* \to 0$ trên $(0, \infty)$. Theo định lý hội tụ bị trội $\lVert f - f_n \rVert_{p,1} \to 0$. Vậy $\ell(f_n) \to \ell(f)$, và theo phần đầu $\int f_n g \, d\mu \to \int fg \, d\mu$.
:::

::: solution exr:hip-fourier-lorentz
Cho $t > 0$, $A = f^*(\frac1t)$, $g = f 1_{\{|f| > A\}}$ và $h = f - g$. Theo phần 1 của @prop:hip-rearrangement, $d_f(A) \le \frac1t$. Vậy $g^* \le f^*$ và $g^* = 0$ trên $[\frac1t, \infty)$, còn $h^* \le \min(f^*, A)$. Do đó
$$ \lVert \hat g \rVert_\infty \le \int_0^{1/t} f^* \, ds , \qquad \lVert \hat h \rVert_2^2 = \lVert h \rVert_2^2 \le \frac{A^2}{t} + \int_{1/t}^\infty (f^*)^2 \, ds . $$
Từ $|\hat f| \le \lVert \hat g \rVert_\infty + |\hat h|$ và $(\hat h)^*(t) \le t^{-1/2} \lVert \hat h \rVert_2$ ta có $(\hat f)^*(t) \le \lVert \hat g \rVert_\infty + t^{-1/2} \lVert h \rVert_2$. Đặt $t = \frac1s$ và chia cho $s$. Với $\sqrt{a + b} \le \sqrt a + \sqrt b$ ta được
$$ \frac1s (\hat f)^*\Big( \frac1s \Big) \le \frac1s \int_0^s f^* \, dr + f^*(s) + \Big( \frac1s \int_s^\infty (f^*)^2 \, dr \Big)^{1/2} . $$
Phép thế $t = \frac1s$ cho thấy $\lVert \hat f \rVert_{p',p}^p = \int_0^\infty t^{p-2} (\hat f)^*(t)^p \, dt$ là tích phân của lũy thừa $p$ của vế trái. Vậy chỉ cần chặn ba hạng tử trong $L^p(0, \infty)$. Hạng tử thứ nhất có chuẩn không quá $p' \lVert f \rVert_p$ theo @ex:hip-hardy, và hạng tử thứ hai có chuẩn $\lVert f \rVert_p$. Với hạng tử thứ ba, $\int_s^\infty (f^*)^2 \, dr \le \sum_{k \ge 0} 2^k s \, f^*(2^k s)^2$. Vì $\frac p2 < 1$, lũy thừa $\frac p2$ của một tổng không quá tổng của các lũy thừa. Vậy lũy thừa $p$ của hạng tử thứ ba không quá $\sum_{k \ge 0} 2^{kp/2} f^*(2^k s)^p$. Tích phân theo $s$ là
$$ \sum_{k \ge 0} 2^{kp/2} \, 2^{-k} \, \lVert f \rVert_p^p = \frac{\lVert f \rVert_p^p}{1 - 2^{p/2 - 1}} . $$
Kết quả này tốt hơn cận cho $\lVert \hat f \rVert_{p'}$. Ở đây $p < p'$, nên $L^{p',p}$ nằm trong $L^{p',p'} = L^{p'}$ theo phần 2 của @prop:hip-lorentz, và phần đó cũng chặn chuẩn.
:::

::: solution exr:hip-lorentz-holder
Cho $t > 0$. Nếu $|f| \le f^*(t)$ và $|g| \le g^*(t)$ tại một điểm, thì $|fg| \le f^*(t) g^*(t)$ ở đó. Theo phần 1 của @prop:hip-rearrangement, mỗi điều kiện trong hai điều kiện chỉ sai trên một tập có độ đo không quá $t$. Vậy $d_{fg}(f^*(t) g^*(t)) \le 2t$, tức là $(fg)^*(2t) \le f^*(t) g^*(t)$. Ta thế $t \mapsto 2t$ trong định nghĩa của chuẩn. Với $q < \infty$
$$ \lVert fg \rVert_{p,q} = 2^{1/p} \Big( \int_0^\infty \big( t^{1/p} (fg)^*(2t) \big)^q \frac{dt}{t} \Big)^{1/q} \le 2^{1/p} \Big( \int_0^\infty \big( t^{1/p_1} f^*(t) \cdot t^{1/p_2} g^*(t) \big)^q \frac{dt}{t} \Big)^{1/q} . $$
Bất đẳng thức Hölder cho độ đo $\frac{dt}{t}$ với $\frac1q = \frac{1}{q_1} + \frac{1}{q_2}$ cho điều cần chứng minh. Với $q = \infty$ các cận trên đúng cho ngay điều đó.
:::

::: solution exr:hip-beckner
*Ít nhất.* Với $f \in L^p(\mathbb{R}^m)$ và $g \in L^p(\mathbb{R}^n)$ hàm $f(x) g(y)$ có biến đổi $\hat f(\xi) \hat g(\eta)$. Chuẩn của các tích như vậy là tích của các chuẩn. Vậy $A_p(m + n) \ge A_p(m) A_p(n)$.

*Bất đẳng thức tích phân Minkowski.* Cho $r \ge 1$ và cho $\varphi(\xi, y) \ge 0$ đo được. Khi đó
$$ \Big( \int \Big( \int \varphi(\xi, y) \, dy \Big)^r d\xi \Big)^{1/r} \le \int \Big( \int \varphi(\xi, y)^r \, d\xi \Big)^{1/r} dy . $$
Thật vậy, cho $k \ge 0$ với $\lVert k \rVert_{r'} \le 1$. Theo định lý Tonelli và bất đẳng thức Hölder $\iint \varphi(\xi, y) k(\xi) \, dy \, d\xi$ không quá vế phải. Các hàm $k$ trong chứng minh của @lem:hip-converse cho thấy cận trên đúng theo $k$ là vế trái.

*Không quá.* Chỉ cần xét $f \in L^1 \cap L^p$ trên $\mathbb{R}^{m+n}$, vì các hàm này trù mật trong $L^p$. Đặt $G(\xi, y) = \int f(x, y) e^{-2\pi i x \cdot \xi} \, dx$, biến đổi theo biến thứ nhất. Khi đó $\hat f(\xi, \cdot)$ là biến đổi của $G(\xi, \cdot)$, và $G(\xi, \cdot)$ thuộc $L^1(\mathbb{R}^n)$ vì $|G(\xi, y)| \le \int |f(x, y)| \, dx$. Vậy $\lVert \hat f(\xi, \cdot) \rVert_{p'} \le A_p(n) \lVert G(\xi, \cdot) \rVert_p$. Ta lấy chuẩn $L^{p'}$ theo $\xi$, và dùng bất đẳng thức tích phân Minkowski cho $\varphi = |G|^p$ với $r = \frac{p'}{p} \ge 1$:
$$ \lVert \hat f \rVert_{p'} \le A_p(n) \Big( \int \Big( \int |G|^p \, dy \Big)^{p'/p} d\xi \Big)^{1/p'} \le A_p(n) \Big( \int \lVert G(\cdot, y) \rVert_{p'}^p \, dy \Big)^{1/p} . $$
Vì $\lVert G(\cdot, y) \rVert_{p'} \le A_p(m) \lVert f(\cdot, y) \rVert_p$, vế phải không quá $A_p(n) A_p(m) \lVert f \rVert_p$.

*Định lý Beckner.* Định lý nói rằng các hàm Gauss đạt được chuẩn trên đường thẳng: $A_p(1) = \big( p^{1/p} (p')^{-1/p'} \big)^{1/2}$ [@beckner1975]. Cận dưới là @ex:hip-gaussian, và ta không chứng minh cận trên. Theo phần đầu $A_p(n) = A_p(1)^n = \big( p^{1/p} (p')^{-1/p'} \big)^{n/2}$. Đây là tỉ số của hàm Gauss trên $\mathbb{R}^n$.
:::

::: solution exr:hip-zygmund
Ta có thể giả sử $\int |f| \, d\mu$ và $\int |f| \log^+ |f| \, d\mu$ hữu hạn. Công thức bánh nhiều tầng với phép thế $2\alpha$ cho
$$ \int_Y |Tf| \, d\nu = 2 \int_0^\infty d_{Tf}(2\alpha) \, d\alpha \le 2 \nu(Y) + 2 \int_1^\infty d_{Tf}(2\alpha) \, d\alpha . $$
Với $\alpha > 1$ đặt $g = f 1_{\{|f| > \alpha\}}$ và $h = f - g$. Khi đó $g \in L^1$, và $h \in L^r$ vì $|h|^r \le \alpha^{r-1} |f|$. Như trong @eq:hip-split
$$ d_{Tf}(2\alpha) \le \frac{M_0}{\alpha} \int_{\{|f| > \alpha\}} |f| \, d\mu + \frac{M_1^r}{\alpha^r} \int_{\{|f| \le \alpha\}} |f|^r \, d\mu . $$
Ta lấy tích phân trên $\alpha > 1$ và dùng định lý Tonelli. Hạng tử thứ nhất cho $M_0 \int |f| \int_1^{\max(1, |f|)} \frac{d\alpha}{\alpha} \, d\mu = M_0 \int |f| \log^+ |f| \, d\mu$. Hạng tử thứ hai cho
$$ M_1^r \int |f|^r \int_{\max(1, |f|)}^\infty \alpha^{-r} \, d\alpha \, d\mu = \frac{M_1^r}{r - 1} \int |f|^r \max(1, |f|)^{1 - r} \, d\mu \le \frac{M_1^r}{r - 1} \int |f| \, d\mu . $$
Với $|f| \ge 1$ hàm dưới dấu tích phân cuối là $|f|$, và với $|f| < 1$ nó là $|f|^r \le |f|$. Hai lần tổng của hai hạng tử cho điều cần chứng minh. Bài báo của Zygmund viết về các toán tử có hai cận yếu loại này [@zygmund1956].
:::

::: solution exr:hip-hilbert-compute
1. Gọi $K$ là tập compact gồm các $x$ có các thành phần không nhỏ hơn $0$ và $\lVert x \rVert_p = 1$. Với $x \in K$ mọi thành phần của $Ax$ đều dương, nên bước $x \mapsto x^+$ là một ánh xạ liên tục từ $K$ vào các vectơ có các thành phần dương. Gọi $x^{(k)}$ là các vectơ của phương pháp. Các giá trị của chúng tăng tới một giới hạn $\lambda$. Một dãy con của $(x^{(k)})_{k \ge 1}$ hội tụ tới một $x$ nào đó trong ảnh compact của $K$, nên $x$ có các thành phần dương. Theo tính liên tục $\lVert Ax \rVert_q = \lambda = \lVert Ax^+ \rVert_q$. Vậy mọi hạng tử của @eq:hip-power bằng nhau, và $\sum_j x_j z_j = \lVert z \rVert_{p'}$. Theo tính duy nhất trong bất đẳng thức Hölder $x = D_{p'}(z)$. Do đó $x^{p-1}$ là một bội của $z$, và vì thế là một bội của $A^{T} (Ax)^{q-1}$. Nhân với $x$ và lấy tổng theo $j$, ta thấy $A^T (Ax)^{q-1} = \lambda^q x^{p-1}$. Theo phần 2, $\lambda = \lVert A \rVert$.

2. Phép thử `TestHilbert` của gói bắt đầu từ vectơ $(1, \dots, 1)$ và thực hiện 40 bước.

| $N$ | $p = 2$ | $p = 3$ |
| --- | --- | --- |
| $10$ | $1.7519$ | $1.8337$ |
| $100$ | $2.1827$ | $2.3538$ |
| $300$ | $2.3220$ | $2.5287$ |
| giới hạn | $3.1416$ | $3.6276$ |

3. Đặt $c = \frac{\pi}{\sin(\pi/p)}$. Ma trận cỡ $N$ là một khối của ma trận cỡ $N + 1$, nên các chuẩn tăng. Cho $a_j, b_i \ge 0$, và đặt $f = \sum_j a_j 1_{(j-1, j]}$ và $h = \sum_i b_i 1_{(i-1, i]}$. Hàm $(x, y) \mapsto \frac{1}{x + y}$ lồi, nên theo bất đẳng thức Jensen trung bình của nó trên một hình vuông đơn vị không nhỏ hơn giá trị của nó tại tâm. Với hình vuông $(j-1, j] \times (i-1, i]$ giá trị này là $\frac{1}{i + j - 1}$. Vậy
$$ \sum_{i, j} \frac{a_j b_i}{i + j - 1} \le \int_0^\infty \! \int_0^\infty \frac{f(x) h(y)}{x + y} \, dx \, dy \le c \, \lVert a \rVert_p \lVert b \rVert_{p'} $$
theo @prop:hip-hilbert-kernel, và mọi chuẩn đều không quá $c$. Cho chiều còn lại, đặt $a_j = j^{-1/p}$ và $b_i = i^{-1/p'}$ với $i, j \le N$. Khi đó $\lVert a \rVert_p \lVert b \rVert_{p'} = \sum_{j \le N} \frac1j \le 1 + \log N$. Hàm $\frac{x^{-1/p} y^{-1/p'}}{x + y}$ giảm theo $x$ và theo $y$, nên
$$ \sum_{i, j \le N} \frac{a_j b_i}{i + j - 1} \ge \int_1^N \! \int_1^N \frac{x^{-1/p} y^{-1/p'}}{x + y} \, dx \, dy . $$
Theo chứng minh của @prop:hip-hilbert-kernel, vế phải chia cho $\log N$ tiến tới $c$. Vậy các chuẩn tiến tới $c$. Sự hội tụ chậm, như bảng cho thấy.
:::

::: solution exr:hip-lean
Đây là bất đẳng thức giữa trung bình cộng và trung bình nhân có trọng số cho hai số.

```lean
import Mathlib.Analysis.MeanInequalities

example (a b θ : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (h0 : 0 ≤ θ) (h1 : θ ≤ 1) :
    a ^ (1 - θ) * b ^ θ ≤ (1 - θ) * a + θ * b :=
  Real.geom_mean_le_arith_mean2_weighted (by linarith) h0 ha hb (by ring)
```

Chương này dùng nó qua bất đẳng thức Hölder, vì chứng minh của bất đẳng thức Hölder cộng bất đẳng thức này trên mọi điểm. Nó cũng cho thấy cận $M_0^{1-\theta} M_1^\theta$ của @thm:hip-riesz-thorin không bao giờ lớn hơn $(1 - \theta) M_0 + \theta M_1$.

Mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
