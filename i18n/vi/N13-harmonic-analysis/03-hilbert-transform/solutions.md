---
title: "Lời giải"
source: content/N13-harmonic-analysis/03-hilbert-transform/solutions.md
source_hash: "448785e4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hht-opening
1. Đẳng thức $|x| = |x - 1|$ chỉ đúng với $x = \frac12$.
2. Ta có $f = 0$. Từ $Hf = f$ ta được $H^2 f = f$, và $H^2 f = -f$.
3. Vế trái có thừa số $r^{-1 - 1/q}$ và vế phải có $r^{-1/p}$. Vậy $1 + \frac1q = \frac1p \le 1$, vì $p \ge 1$, và chỉ có thể là $p = 1$, $q = \infty$. Tích phân $\int_{-\infty}^x f$ là một ví dụ.
:::

::: answer chk:hht-riesz
1. Cận là $1 + \sqrt2$ tại $p = \frac43$ theo tính đối ngẫu. Với $c = 1 + \sqrt2$ ta được $c + \sqrt{c^2 + 1} = 5.0273$ tại $p = 8$.
2. Ta chia cho $\lVert f \rVert_{2p} \lVert Hf \rVert_{2p}$. Nếu có thể $X = \infty$, thì $X^2 \le 1 + 2cX$ không cho điều gì.
3. Ta có $f = -H(Hf)$, nên $\lVert f \rVert_p \le N_p \lVert Hf \rVert_p$.
:::

::: answer chk:hht-weak
1. Trong @eq:hht-cancel, để trừ đi $\frac{1}{x - c_j}$. Nếu không có nó, $|H b_j|$ chỉ giảm như $\frac{1}{|x|}$, và hàm này không khả tích.
2. Theo quy luật của mục sau, hoặc bằng cách giải trực tiếp, $\alpha |\{ |H 1_{[0,1]}| > \alpha \}| = \frac{2 \alpha}{\sinh \pi \alpha}$. Số này tiến tới $\frac2\pi$ khi $\alpha \to 0$.
3. Nó nhìn thấy $|f|$. Các trung bình $m_j$ được lấy từ chính $f$.
:::

::: answer chk:hht-stein-weiss
1. Ta cần $\sinh \pi \alpha = 2$, nên $\alpha = \frac1\pi \log(2 + \sqrt5) = 0.4595$.
2. Độ đo là $\frac{4}{\sinh \pi \alpha}$, vì $1_E + 1_F = 1_{E \cup F}$.
3. Hàm $2 \cdot 1_E$ không phải là một hàm chỉ thị. Điều kiện $|2 H 1_E| > \alpha$ nghĩa là $|H 1_E| > \frac\alpha2$, nên độ đo là $2|E| / \sinh \frac{\pi \alpha}{2}$.
:::

::: answer chk:hht-truncations
1. Đó là $0$, vì tập $\{y \in [0, 1] : |y - \frac12| > \varepsilon\}$ đối xứng qua $\frac12$.
2. Với phần gần $f_1$ ta chỉ biết $\lVert f_1 \rVert_1 \le 2 \varepsilon Mf(x)$. Một cận trên $L^p$ cần $\lVert f_1 \rVert_p$, và cho $(M(|f|^p))^{1/p}$ thay cho $Mf$.
3. Hàm $Hf$ không khả tích gần $0$, và mỗi điểm là tâm của một khoảng chứa $0$. Vậy $M(Hf) = \infty$ tại mọi điểm, và dạng thứ hai không nói lên điều gì. Theo phần 1 của @cor:hht-pointwise và chứng minh của nó, vế phải của @eq:hht-cotlar hữu hạn hầu khắp nơi.
:::

::: answer chk:hht-fourier
1. Đó là phép chiếu lên các tần số $k \ge 0$: thừa số là $1$ với $k > 0$, là $0$ với $k < 0$, và là $1$ với $k = 0$. Nó bị chặn trên $L^p(\mathbb{T})$ theo @prop:hht-conjugate.
2. Không với $R$ nhỏ: $\hat f$ liên tục với $\hat f(0) = 1$, nên $\hat f(R) \ne 0$ khi $R > 0$ nhỏ. Nếu $\hat f = 0$ ngoài $[-1, 1]$, thì $S_R f = f$ với $R \ge 1$, và hàm này khả tích.
3. Có: chuỗi $\sum \frac{1}{k \log^4 k} (1 + \log_2 k)^2$ hội tụ như $\sum \frac{1}{k \log^2 k}$.
:::

::: answer chk:hht-characterization
1. Chỉ có $aI$, vì $H$ phản giao hoán với phép phản xạ.
2. Nó không giao hoán với các phép co giãn: $f(rx - 1)$ và $f(r(x - 1))$ khác nhau.
:::

::: answer chk:hht-discrete
1. Ta có $(H_d a)_n = \frac1n$ với $n \ne 0$ và $(H_d a)_0 = 0$. Bình phương của chuẩn là $2 \sum \frac{1}{n^2} = \frac{\pi^2}{3}$, và $\int_0^1 \pi^2 (1 - 2x)^2 \, dx = \frac{\pi^2}{3}$.
2. Không. Toán tử $H_d^2$ nhân $f$ với $-\pi^2 (1 - 2x)^2$, và hàm này không phải là hằng.
3. Không. Dãy của phần 1 không thuộc $\ell^1$.
:::

::: answer chk:hht-computing
1. Số hạng $\frac{2}{\pi L} \int f$ triệt tiêu. Khi đó $Hf$ giảm ít nhất như $\frac{1}{x^2}$, và sai số ở rìa có cỡ $L^{-2}$.
2. Đó là các đầu mút $p_j$ có $|p_j|$ lớn. Khoảng quanh $p_j$ có độ dài cỡ $e^{-\pi \alpha}$, và một số gần $p_j$ được lưu với sai số khoảng $10^{-16} |p_j|$. Nếu sai số lớn hơn độ dài, thì khoảng bị mất. Tốt hơn là tính với $x - p_j$.
:::

## Bài tập

::: solution exr:hht-two-blocks
Theo tính tuyến tính $H 1_E(x) = \frac1\pi \log \big| \frac{x (x - 2)}{(x - 1)(x - 3)} \big|$. Tại $x = \frac32$ phân số là $\frac{(3/2)(-1/2)}{(1/2)(-3/2)} = 1$. Vậy giá trị là $0$.
:::

::: solution exr:hht-scaling
Biến đổi của $f(rx)$ là $\frac1r \hat f(\frac\xi r)$. Ta nhân với $-i \operatorname{sgn} \xi = -i \operatorname{sgn} \frac\xi r$ và được biến đổi của $(Hf)(rx)$. Biến đổi của $f(-x)$ là $\hat f(-\xi)$, và $-i \operatorname{sgn} \xi \, \hat f(-\xi) = - \widehat{Hf}(-\xi)$. Một phép tịnh tiến nhân biến đổi với $e^{-2 \pi i h \xi}$, và các phép nhân giao hoán với nhau.
:::

::: solution exr:hht-even
Theo @eq:hht-symmetry, $f(-x) = f(x)$ cho $Hf(x) = -Hf(-x)$. Nếu $f$ lẻ, thì $-Hf(x) = H(f(- \, \cdot))(x) = -Hf(-x)$, nên $Hf$ chẵn.
:::

::: solution exr:hht-sine
Đặt $b = \frac{1}{2 \pi}$. Biến đổi của $\cos x$ là $\frac12 (\delta_b + \delta_{-b})$. Tích của nó với $-i \operatorname{sgn} \xi$ là $\frac{1}{2i} (\delta_b - \delta_{-b})$, tức biến đổi của $\sin x$. Vậy $H \cos = \sin$. Biến đổi $\frac{1}{2i}(\delta_b - \delta_{-b})$ của $\sin x$ trở thành $-\frac12 (\delta_b + \delta_{-b})$, nên $H \sin = -\cos$. Điều này phù hợp với @exr:plch-hilbert-cos.
:::

::: solution exr:hht-transpose
Theo @eq:hht-transpose đẳng thức đúng với $f, g \in S(\mathbb{R})$. Cho $f_n \to f$ trong $L^p$ và $g_n \to g$ trong $L^{p'}$ với $f_n, g_n \in S(\mathbb{R})$. Khi đó $H f_n \to Hf$ trong $L^p$ và $H g_n \to Hg$ trong $L^{p'}$ theo @thm:hht-riesz. Theo bất đẳng thức Hölder cả hai tích phân hội tụ.
:::

::: solution exr:hht-mean-zero
Giả sử $I = \int f \ne 0$. Chọn $R$ đủ lớn để $f_1 = f 1_{[-R, R]}$ và $f_2 = f - f_1$ thỏa mãn $\lVert f_2 \rVert_1 \le \eta |I|$ với $\eta = \frac{1}{400}$. Khi đó $|\int f_1| \ge \frac{399}{400} |I|$. Với $T > 2R$ và hầu khắp $x$ mà $T < |x| < 2T$, @lem:hht-away cho
$$ \Big| H f_1(x) - \frac{1}{\pi x} \int f_1 \Big| \le \frac1\pi \int_{-R}^R |f(y)| \frac{|y|}{|x - y| |x|} \, dy \le \frac{2R}{\pi T^2} \lVert f \rVert_1 . $$
Vậy ở đó $|H f_1(x)| \ge \frac{|I|}{4 \pi T}$ khi $T$ lớn, vì $\frac{399}{800} > \frac14$. Theo @eq:hht-weak tập mà trên đó $|H f_2| > \frac{|I|}{8 \pi T}$ có độ đo không quá $72 \pi \eta T < T$. Tập $T < |x| < 2T$ có độ đo $2T$. Vậy $|Hf| \ge \frac{|I|}{8 \pi T}$ trên một phần có độ đo ít nhất $T$, và tích phân của $|Hf|$ trên $T < |x| < 2T$ ít nhất là $\frac{|I|}{8 \pi}$. Ta cộng theo $T = 2^k$ với mọi $k$ đủ lớn và được $\int |Hf| = \infty$, một mâu thuẫn.
:::

::: solution exr:hht-square
Nếu $\eta$ và $\xi - \eta$ có cùng dấu $s$, thì $\xi$ cũng có dấu này. Vế trái là $(-is)^2 = -1$, và vế phải là $1 + (-is)(-2is) = -1$. Nếu chúng có dấu khác nhau, thì vế trái là $(-i)(i) = 1$, và tổng trong ngoặc là $0$.

Vì $f$ và $Hf$ thuộc $L^2$, @prop:plch-product cho biến đổi của các tích với mọi $\xi$. Với đẳng thức trên, khi $\xi \ne 0$ ta có
$$ \widehat{(Hf)^2}(\xi) = \int m(\eta) m(\xi - \eta) \hat f(\eta) \hat f(\xi - \eta) \, d\eta = \widehat{f^2}(\xi) + 2 m(\xi) \, \widehat{f \, Hf}(\xi) , $$
vì hai số hạng chứa $m(\eta)$ và chứa $m(\xi - \eta)$ bằng nhau qua phép thế $\eta \to \xi - \eta$. Vì $f \, Hf \in L^1 \cap L^2$, số hạng cuối là biến đổi của $2 H(f \, Hf) \in L^2$. Vậy hàm $(Hf)^2 - f^2$ trong $L^1$ và hàm $2 H(f \, Hf)$ trong $L^2$ có cùng biến đổi khi xem là các phân bố ôn hòa, và chúng bằng nhau hầu khắp nơi. Bây giờ $f^2 \in L^2$, vì $f$ bị chặn. Vậy $(Hf)^2 \in L^2$.
:::

::: solution exr:hht-dual-norm
Bước 3 của chứng minh @thm:hht-riesz dùng được với mọi $p \in (1, \infty)$ một khi $N_{p'}$ hữu hạn, và cho $N_p \le N_{p'}$. Ta áp dụng nó cho $p$ và cho $p'$. Theo phần 2 của định lý, các chuẩn trên toàn bộ các không gian là $N_p$ và $N_{p'}$.
:::

::: solution exr:hht-l1-divergence
Toán tử $S_N$ bị chặn trên $L^1(\mathbb{T})$ với một chuẩn $\lambda_N$ nào đó. Gọi $F_n$ là các nhân Fejér, nên $\lVert F_n \rVert_1 = 1$. Với $N$ cố định và $n \to \infty$ các hệ số của $F_n$ với $|k| \le N$ tiến tới $1$. Vậy $S_N F_n$ hội tụ đều về nhân Dirichlet $D_N$, và $\lambda_N \ge \lVert D_N \rVert_1 \ge \frac{4}{\pi^2} \log(N + 1)$ theo @ex:fejr-lebesgue-bounds. Nếu $S_N f$ hội tụ trong $L^1$ với mọi $f$, thì các chuẩn $\lambda_N$ sẽ bị chặn theo @thm:omap-banach-steinhaus.
:::

::: solution exr:hht-characterization
*$T$ là một phép nhân.* Cho $f$ thuộc không gian Schwartz $\mathcal{S}(\mathbb{R})$, đặt $\tau_y g = g(\cdot - y)$, và cho $h \in L^2$. Ánh xạ $u \mapsto \langle Tu, h \rangle$ liên tục trên $L^2$, nên nó là tích trong với một hàm trong $L^2$. Theo định lý Fubini nó đi qua được dấu tích phân $f * g = \int f(y) \, \tau_y g \, dy$, và
$$ \langle T(f * g), h \rangle = \int f(y) \langle T \tau_y g, h \rangle \, dy = \int f(y) \langle \tau_y (Tg), h \rangle \, dy = \langle f * Tg, h \rangle . $$
Vậy $T(f * g) = f * Tg$, với biến đổi $\hat f \, \widehat{Tg} = m \hat f \hat g$, trong đó $\hat g(\xi) = e^{-\pi \xi^2} > 0$. Cận của $T$ cho $\int (|m|^2 - \lVert T \rVert^2) |\varphi|^2 \hat g^2 \, d\xi \le 0$ với mọi $\varphi = \hat f \in \mathcal{S}(\mathbb{R})$. Ta cho $\varphi$ dần tới hàm chỉ thị của một khoảng bị chặn. Vậy tích phân của $(|m|^2 - \lVert T \rVert^2) \hat g^2$ trên mỗi khoảng bị chặn không quá $0$, và $|m| \le \lVert T \rVert$ hầu khắp nơi. Các hàm $f * g$ trù mật trong $L^2$: nếu $\int \hat f \hat g \overline{\hat h} = 0$ với mọi $f$, thì $\hat g \hat h = 0$. Vậy $\widehat{Tf} = m \hat f$ với mọi $f \in L^2$.

*Các phép co giãn.* Biến đổi của $T(f(r \, \cdot))$ và của $(Tf)(r \, \cdot)$ là $m(\xi) \frac1r \hat f(\frac\xi r)$ và $\frac1r m(\frac\xi r) \hat f(\frac\xi r)$. Vậy với mỗi $r > 0$ ta có $m(\xi) = m(\frac\xi r)$ với hầu khắp $\xi$. Theo định lý Fubini có $\xi_0 > 0$ sao cho $m(\xi_0) = m(\frac{\xi_0}{r})$ với hầu khắp $r > 0$. Vậy $m$ là một hằng số $c_+$ hầu khắp nơi trên $(0, \infty)$, và tương tự là một hằng số $c_-$ trên $(-\infty, 0)$. Với $a = \frac12 (c_+ + c_-)$ và $b = \frac i2 (c_+ - c_-)$ ta được $m = a - i b \operatorname{sgn} \xi$. Đây là phần 1.

*Phép phản xạ.* Toán tử $T$ phản giao hoán với phép phản xạ, nên $m(-\xi) = -m(\xi)$. Vậy $c_- = -c_+$ và $a = 0$.
:::

::: solution exr:hht-growth
Theo @eq:hmx-power và @thm:hht-stein-weiss, và với $\frac{1}{\sinh t} = 2 \sum_{j \ge 0} e^{-(2j + 1) t}$ khi $t > 0$,
$$ \lVert H 1_E \rVert_p^p = 2 p |E| \int_0^\infty \frac{\alpha^{p-1}}{\sinh \pi \alpha} \, d\alpha = 4 p |E| \sum_{j \ge 0} \frac{\Gamma(p)}{((2j + 1) \pi)^p} . $$
Tổng này ít nhất là $1$, và $\Gamma(p + 1) \ge \int_p^\infty t^p e^{-t} \, dt \ge p^p e^{-p}$. Vậy $N_p \ge \frac1\pi (4 \Gamma(p + 1))^{1/p} \ge \frac{p}{e \pi}$. Với $p = 2$ tổng là $\frac{\pi^2}{8}$ và kết quả là $|E|$, đúng như phải có. Với $p = 4$ tổng là $\frac{\pi^4}{96}$, và $\frac{4 \cdot 24}{\pi^4} \cdot \frac{\pi^4}{96} = 1$. Vậy ta cũng có $\lVert H 1_E \rVert_4 = \lVert 1_E \rVert_4$.
:::

::: solution exr:hht-two-intervals
Ở đây $R(x) = \frac{x (x - 2)}{(x - 1)(x - 3)}$ và $k > 1$. Phương trình $R = k$ là $q(x) = (k - 1) x^2 - (4k - 2) x + 3k = 0$. Ta có $q(1) = 1$, $q(2) = -k$ và $q(3) = -3$, và $q(x) \to \infty$. Vậy có một nghiệm trong $(1, 2)$ và một nghiệm trong $(3, \infty)$:
$$ r_{1,2} = \frac{2k - 1 \mp \sqrt{k^2 - k + 1}}{k - 1} . $$
Phương trình $R = -k$ là $(k + 1) x^2 - (4k + 2) x + 3k = 0$. Vế trái là $3k$, $-1$, $-k$, $3$ tại $x = 0, 1, 2, 3$. Vậy các nghiệm nằm trong $(0, 1)$ và $(2, 3)$:
$$ s_{1,2} = \frac{2k + 1 \mp \sqrt{k^2 + k + 1}}{k + 1} . $$
Bốn khoảng là $(s_1, 1)$, $(1, r_1)$, $(s_2, 3)$, $(3, r_2)$. (Các điểm $1$ và $3$ có độ đo $0$.) Tổng độ dài của chúng là $r_1 + r_2 - s_1 - s_2 = \frac{4k - 2}{k - 1} - \frac{4k + 2}{k + 1} = \frac{4k}{k^2 - 1} = \frac{2}{\sinh \pi \alpha}$. Tập $\{ H 1_E < -\alpha \}$ là ảnh gương qua $\frac32$. Vậy độ đo là $\frac{4}{\sinh \pi \alpha}$, và $|E| = 2$. Với $\alpha = \frac12$ các nghiệm là $r = 1.1086, 3.4163$ và $s = 0.9019, 2.7539$.
:::

::: solution exr:hht-cotangent
Nhân này lẻ, nên tích phân trên $\varepsilon < |y| < \frac12$ là $\int_\varepsilon^{1/2} (f(x - y) - f(x + y)) \cot(\pi y) \, dy$. Hiệu không quá $2y \sup |f'|$ và $y \cot \pi y \le \frac1\pi$, nên giới hạn là tích phân trên $(0, \frac12)$.

Với $f = e_k$ và $k \ge 1$ nó là $-2i e_k(x) \int_0^{1/2} \sin(2 \pi k y) \cot(\pi y) \, dy$. Vì $\sin(2 \pi k y) \cot(\pi y) = 1 + 2 \sum_{j=1}^{k-1} \cos(2 \pi j y) + \cos(2 \pi k y)$, tích phân cuối là $\frac12$, và kết quả là $-i e_k(x)$. Với $k \le -1$ kết quả là $i e_k(x)$, và với $k = 0$ nó là $0$.

Với $f$ tổng quát ta có $\sum |k| |c_k(f)| \le \big( \sum_{k \ne 0} k^{-2} \big)^{1/2} \big( \sum k^4 |c_k(f)|^2 \big)^{1/2} < \infty$, vì $f'' \in L^2$. Số hạng ứng với $e_k$ trong hàm dưới dấu tích phân không quá $4 \pi |k| |c_k(f)| \, y \cot \pi y \le 4 |k| |c_k(f)|$. Vậy ta có thể đổi thứ tự tổng và tích phân, và ta được $\sum_k (-i \operatorname{sgn} k) c_k(f) e_k(x) = \tilde f(x)$.
:::

::: solution exr:hht-rademacher
Các $r_j$ trực chuẩn trên $(0, 1)$: với $i < j$ hàm $r_i$ là hằng trên các khoảng mà trên đó $r_j$ có tích phân $0$. Vậy $\sum a_j r_j$ hội tụ trong $L^2(0, 1)$ về một $f$ nào đó. Cho $I$ là một khoảng nhị phân có độ dài $2^{-n}$. Với $j \le n$ hàm $r_j$ là hằng trên phần trong của $I$. Với $j > n$, độ dài $2^{-n}$ là một bội nguyên của chu kỳ $2^{1-j}$ của $r_j$, nên $\int_I r_j = 0$. Do đó với $x$ trong phần trong của $I$
$$ \sum_{j \le n} a_j r_j(x) = \frac{1}{|I|} \int_I f \, dy . $$
Với hầu khắp $x$ vế phải tiến tới $f(x)$ khi $n \to \infty$. Thật vậy, nó khác $f(x)$ không quá $\frac{1}{|I|} \int_{x - |I|}^{x + |I|} |f - f(x)| \, dy$, và số này tiến tới $0$ tại mỗi điểm Lebesgue (@thm:ldiff-lebesgue-differentiation). @thm:hht-rademacher-menshov cần $\sum |a_j|^2 (1 + \log_2 j)^2 < \infty$. Với hệ này lôgarit là không cần thiết.
:::

::: solution exr:hht-best-constants
Cho $1 < p < 2$ và $0 < a < \frac1p$. Với $\operatorname{Im} z > 0$ số $\zeta = \frac{z+1}{z-1}$ có $\operatorname{Im} \zeta < 0$, nên $\operatorname{Re}(i \zeta) > 0$ và $G$ giải tích. Vì $\zeta \to 1$ khi $|z| \to \infty$, ta có $|G(z)| \le \frac{C}{|z|}$ khi $|z|$ lớn. Với $x \ne \pm 1$ thực, argument của $i \zeta$ là $\frac\pi2$ nếu $|x| > 1$ và là $-\frac\pi2$ nếu $|x| < 1$. Vậy các giá trị biên là $u + iv$ với
$$ u = \cos \tfrac{\pi a}{2} \, (|\zeta|^a - 1) , \qquad v = \sin \tfrac{\pi a}{2} \, (\pm |\zeta|^a - 1) . $$

*$Hu = v$.* Cho $t > 0$, đặt $G_t(x) = G(x + it) = u_t + i v_t$ trong $L^2$, và cho $\operatorname{Im} w > 0$. Hàm $\frac{G(z + it)}{z - \overline w}$ giải tích với $\operatorname{Im} z \ge 0$ và không quá $C |z|^{-2}$ khi $|z|$ lớn. Vậy tích phân của nó trên $\mathbb{R}$ là $0$. Biến đổi của $\frac{1}{x - \overline w}$ là $-2 \pi i e^{-2 \pi i \overline w \xi} 1_{(0, \infty)}(\xi)$, và định lý Plancherel cho
$$ \int_0^\infty \hat G_t(-\xi) e^{-2 \pi i \overline w \xi} \, d\xi = 0 \qquad (\operatorname{Im} w > 0) . $$
Với $w = s + i$ đây là biến đổi tại $s$ của một hàm khả tích, nên $\hat G_t = 0$ trên $(-\infty, 0)$. Vì $u_t$ và $v_t$ thực, $\hat u_t = \frac12 \hat G_t$ và $\hat v_t = \frac{1}{2i} \hat G_t = -i \hat u_t$ trên $(0, \infty)$, và $H u_t = v_t$. Với $0 < t \le 1$ ta có $|G_t(x)| \le C (1 + |x - 1|^{-a})$ khi $|x| \le 2$ và $|G_t(x)| \le \frac{C}{|x|}$ khi $|x| > 2$. Hàm trội này thuộc $L^p$, vì $ap < 1$. Vậy $u_t \to u$ và $v_t \to v$ trong $L^p$, và $Hu = v$.

*Tỉ số.* Khi $a \to \frac1p$ chuẩn $\Lambda$ của $|\zeta|^a$ trên $(0, 2)$ tiến tới $\infty$. Ở ngoài $(0, 2)$ các chuẩn của $u$ và $v$ vẫn bị chặn, và trên $(0, 2)$ số $1$ làm chúng thay đổi không quá $2^{1/p}$. Vậy
$$ N_p \ge \frac{\lVert v \rVert_p}{\lVert u \rVert_p} \ge \frac{\Lambda \sin \frac{\pi a}{2} - C}{\Lambda \cos \frac{\pi a}{2} + C} \longrightarrow \tan \frac{\pi}{2p} . $$
Với $p > 2$ ta có $N_p = N_{p'} \ge \tan \frac{\pi}{2p'} = \cot \frac{\pi}{2p}$, vì $\frac{1}{p'} = 1 - \frac1p$.
:::

::: solution exr:hht-kolmogorov-proof
Với $z = x + it$ ta có $F = P_t * f + i Q_t * f$ với $P_t(x) = \frac{1}{\pi} \frac{t}{x^2 + t^2}$ và $Q_t(x) = \frac1\pi \frac{x}{x^2 + t^2}$. Vậy $\operatorname{Re} F \ge 0$. Đặt $D = |F + \alpha|^2 = |F|^2 + 2 \alpha \operatorname{Re} F + \alpha^2$. Khi đó $\operatorname{Re} \Phi = 1 - \frac{\alpha (\operatorname{Re} F + \alpha)}{D}$. Vì $D \ge \alpha (\operatorname{Re} F + \alpha)$, ta có $\operatorname{Re} \Phi \ge 0$. Nếu $|F| \ge \alpha$, thì $D \ge 2 \alpha (\operatorname{Re} F + \alpha)$, và $\operatorname{Re} \Phi \ge \frac12$.

*Tích phân.* Đặt $I = \lVert f \rVert_1$. Vì $f$ có giá compact, $F(z) = \frac{i I}{\pi z} + O(|z|^{-2})$, và do đó $\Phi(z) = \frac{i I}{\pi \alpha z} + O(|z|^{-2})$ khi $|z| \to \infty$. Theo định lý Cauchy, tích phân của $\Phi$ từ $-\rho + it$ đến $\rho + it$ bằng số đối của tích phân trên nửa đường tròn phía trên dựng trên đoạn này. Khi $\rho \to \infty$ nó tiến tới $- \frac{i I}{\pi \alpha} \cdot i \pi = \frac I\alpha$. Vậy $\int \operatorname{Re} \Phi(x + it) \, dx = \frac I\alpha$, và
$$ |\{ x : |F(x + it)| \ge \alpha \}| \le \frac{2I}{\alpha} . $$

*Giới hạn.* Biến đổi của $P_t * f$ và của $Q_t * f$ là $e^{-2 \pi t |\xi|} \hat f$ và $-i \operatorname{sgn} \xi \, e^{-2 \pi t |\xi|} \hat f$. Vậy $F(\cdot + it) \to f + i Hf$ trong $L^2$ khi $t \to 0$, và hầu khắp nơi với một dãy $t_n \to 0$. Nếu $|Hf(x)| > \alpha$, thì $|F(x + i t_n)| > \alpha$ khi $n$ lớn. Bổ đề Fatou cho $|\{ |Hf| > \alpha \}| \le \frac2\alpha \lVert f \rVert_1$.

*Trường hợp $f$ thực.* Gọi $f^+$ và $f^-$ là phần dương và phần âm, với các chuẩn $\beta, \gamma > 0$. Nếu $|Hf| > \alpha$, thì $|H f^+| > \frac{\beta \alpha}{\beta + \gamma}$ hoặc $|H f^-| > \frac{\gamma \alpha}{\beta + \gamma}$. Mỗi tập có độ đo không quá $\frac{2 (\beta + \gamma)}{\alpha}$. Vậy hằng số là $4$.
:::

::: solution exr:hht-compute
```go file=examples/N13/hilbert/hilbert.go region=maximal
s, p, top := complex128(0), complex128(1), 0.0
for _, v := range c {
    p *= z
    s += v * p
    top = math.Max(top, cmplx.Abs(s))
}
```

Đoạn mã chạy một lần cho mỗi điểm $e^{2 \pi i x}$ của một lưới có $4n$ điểm, và `top` là giá trị lớn nhất tại điểm này. Chuẩn của $f$ là $1$. Trung bình trên $10$ lần chọn là

| $n$ | chuẩn của giá trị lớn nhất | cận $\log_2 n + 1$ |
|---|---|---|
| $16$ | $1.17$ | $5$ |
| $64$ | $1.20$ | $7$ |
| $256$ | $1.22$ | $9$ |

Các chuẩn ở gần $1.2$, thấp hơn cận rất nhiều. Điều này phù hợp với định lý của Hunt tại $p = 2$, vốn cho một cận của $\mathcal{C}$ không phụ thuộc vào $n$. Nếu mọi $a_k$ bằng nhau, thì chuẩn nằm giữa $1.08$ và $1.09$ với mỗi $n$ trong các số này.
:::

::: solution exr:hht-lean
```lean
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

example (x y z : ℝ) (h1 : x ≠ y) (h2 : y ≠ z) (h3 : z ≠ x) :
    1 / ((x - y) * (y - z)) + 1 / ((y - z) * (z - x)) + 1 / ((z - x) * (x - y)) = 0 := by
  have a := sub_ne_zero.mpr h1
  have b := sub_ne_zero.mpr h2
  have c := sub_ne_zero.mpr h3
  field_simp
  ring
```

Đẳng thức nói rằng $\frac{1}{(x - y)(x - z)} = \frac{1}{(x - y)(y - z)} + \frac{1}{(x - z)(z - y)}$. Ta nhân với $\frac{1}{\pi^2} f(y) f(z)$ và lấy tích phân theo $y$ và $z$, không để ý tới sự hội tụ. Vế trái cho $(Hf(x))^2$. Mỗi số hạng ở vế phải cho $H(f \, Hf)(x)$. Số hạng $f^2$ không thấy được trong dạng này, vì nó đến từ các điểm gần $y = z = x$. Vậy đẳng thức này giải thích bổ đề nhưng không chứng minh nó.

Đoạn mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
