---
title: "Lời giải"
source: content/C6-signal-processing/05-z-transform/solutions.md
source_hash: "4c02bcf6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ztrf-opening
1. Hệ thức truy hồi là $x[n] = y[n] + \frac12 x[n-1]$. Nó cho $4, 2, 4, 2, 1$.
2. $x[n] = y[n] - a\, x[n-D] - b\, x[n-E]$. Đáp ứng xung là $\sum_k (-a S^D - b S^E)^k \delta$. Số hạng thứ $k$ có chuẩn trong $\ell^1$ không quá $(|a| + |b|)^k$, nên $\lVert g \rVert_1 \le \frac{1}{1 - |a| - |b|}$.
3. Nó có một bộ lọc nghịch đảo ổn định khi $|a| \ne 1$. Bộ lọc nghịch đảo này nhân quả khi $|a| < 1$.
:::

::: answer chk:ztrf-transform
1. Hai nửa cho $\frac{1}{1 - 0.5/z} + \frac{0.5z}{1 - 0.5z} = \frac{0.75}{(1 - 0.5/z)(1 - 0.5z)}$ trên hình vành khăn $0.5 < |z| < 2$. Các cực điểm là $0.5$ và $2$.
2. Các miền hội tụ là $|z| > 3$, $0.5 < |z| < 3$ và $0 < |z| < 0.5$. Miền thứ hai chứa đường tròn đơn vị, và tín hiệu của nó nằm trong $\ell^1$.
3. $-z \frac{d}{dz} \frac{1}{1 - a/z} = \frac{a/z}{(1 - a/z)^2}$ với $|z| > |a|$.
:::

::: answer chk:ztrf-difference
1. $H(z) = \frac{2 - 1/z}{1 - 0.9/z}$, với cực điểm $0.9$ và không điểm $0.5$.
2. Các phân thức đơn giản $\frac{2}{1 - 1/z} - \frac{1}{1 - 0.5/z}$ cho $h[n] = 2 - 0.5^n$. Các mẫu đầu tiên là $1, 1.5, 1.75, 1.875$. Hệ thức truy hồi $y[n] = x[n] + 1.5\, y[n-1] - 0.5\, y[n-2]$ cho cùng kết quả.
3. Các cực điểm là $\pm 0.9i$. Các mẫu là $1, 0, -0.81, 0, 0.6561, \dots$, và dãy dấu có chu kỳ $4$.
:::

::: answer chk:ztrf-stability
1. Các cực điểm là các nghiệm của $z^2 + 0.5$, tức là $\pm i\sqrt{0.5}$ với môđun $0.7071$. Các số thử là $\gamma_2 = 0.5$ và $\gamma_1 = 0$. Bộ lọc đệ quy ổn định.
2. Các số thử là $0.2$, $0.70833$ và $-0.60976$. Vậy mọi nghiệm nằm trong hình tròn đơn vị mở.
3. $P(1) = 1 - \sum_j a_j \le 0$, và $P(z) \to \infty$ khi $z \to \infty$ trên trục thực. Vậy $P$ có một nghiệm thực $\ge 1$.
:::

::: answer chk:ztrf-geometry
1. $1 + w + w^2 + w^3 = \frac{1 - w^4}{1 - w}$ với $w = \frac1z$. Các không điểm là $-1$, $i$ và $-i$, nên bộ lọc loại bỏ các tần số $\pi$ và $\frac\pi2$.
2. $y[n] = x[n] - x[n-2] - 0.81\, y[n-2]$, sai khác một thừa số. Độ lợi lớn nhất tại $\frac\pi2$, ở đó nó là $\frac{2}{0.19} = 10.53$.
3. Với $p = \frac13$, bộ lọc $H_p$ có không điểm $3$ và cực điểm $\frac13$. Hãy nhân với $\frac{1}{H_p(z)} = \frac{1 - \frac13 z^{-1}}{z^{-1} - \frac13}$. Thừa số này có độ lợi $1$. Cực điểm $3$ của nó khử không điểm của $H$, và không điểm mới là $\frac13$.
:::

::: answer chk:ztrf-factorization
1. $R(\omega) = |1 + e^{-i\omega}|^2$. Không điểm $-1$ nằm trên đường tròn, và $G$ có nó hai lần. Vậy có một thừa số, sai khác dấu, với các hệ số $(1, 1)$.
2. Cả hai đều không. Hàm thứ nhất bằng $-3$ tại $\pi$. Hàm thứ hai là $c + 2c^2$ với $c = \cos\omega$, và tại $c = -\frac14$ nó bằng $-\frac18$.
3. Các không điểm là $2$ và $\frac12$. Thay $2$ bằng $\frac12$: $2 \big( 1 - \frac{1}{2z} \big)^2$ có các hệ số $(2, -2, \frac12)$. Năng lượng là $8.25$ trong cả hai trường hợp.
:::

::: answer chk:ztrf-bilinear
1. $p$ và $q$ không xuất hiện khi bậc là 1. Công thức của bước 4 với $\Omega_c = 1$ cho $H(z) = \frac12 (1 + z^{-1})$, nên $y[n] = \frac12(x[n] + x[n-1])$. Độ lợi tại $\pi$ là $0$.
2. Đến $0$, $-1$ và $\frac{i-1}{i+1} = i$.
3. $1 + 4^N \ge 10^4$ đòi hỏi $N \ge 6.64$, nên $N = 7$.
:::

::: answer chk:ztrf-realization
1. Ở đây $N = 2$ và $k = 2$, nên độ dịch là $\frac{0.001}{p - \bar p} = \frac{0.001}{0.18 i} = -0.0056 i$. Cực điểm chuyển về phía trục thực.
2. Các nghiệm là $\pm\sqrt e$. Độ dịch là $\sqrt e$, và nó không bị chặn bởi một hằng số nhân với $e$. Với một nghiệm kép thì tích các khoảng cách bằng $0$.
3. Mười khâu cần $50$. Dạng trực tiếp bậc $20$ cần $21 + 20 = 41$.
:::

## Bài tập

::: solution exr:ztrf-taps
$H(z) = 1 + 2z^{-1} + z^{-2} = (1 + z^{-1})^2$. Nó có một không điểm kép tại $-1$ và loại bỏ tần số $\pi$.
:::

::: solution exr:ztrf-growing
$X(z) = \frac{1}{1 - 2/z}$ với $|z| > 2$. Đường tròn đơn vị không nằm trong miền hội tụ. Tổng $\sum_n 2^n e^{-in\omega}$ phân kỳ với mọi $\omega$, nên không có $\hat x$.
:::

::: solution exr:ztrf-is-it-stable
Không. Các cực điểm là các nghiệm của $z^2 - 1.5z + 0.5 = (z - 1)(z - 0.5)$, và $1$ không nằm bên trong đường tròn. Đáp ứng xung là $h[n] = 2 - 0.5^n$, và nó không dần tới $0$. Đầu vào $x[n] = 1$ với $n \ge 0$ cho đầu ra $\sum_{k=0}^{n} (2 - 0.5^k) \ge n + 1$.
:::

::: solution exr:ztrf-shift
Đặt $m = n - k$. Khi đó
$$ \sum_n x[n-k]\, z^{-n} = \sum_m x[m]\, z^{-m-k} = z^{-k} \sum_m x[m]\, z^{-m} . $$
Với $z \ne 0$ thừa số $z^{-k}$ hữu hạn và khác $0$. Vậy một vế hội tụ tuyệt đối đúng khi vế kia cũng vậy, và miền hội tụ không đổi.
:::

::: solution exr:ztrf-polynomial-factor
Cho $w = \frac1z$ và $a = \frac12$. Toán tử $-z \frac{d}{dz}$ là $w \frac{d}{dw}$. Áp dụng nó hai lần lên $\frac{1}{1 - aw}$, lần đầu ta được $\frac{aw}{(1 - aw)^2}$ rồi sau đó
$$ H = \frac{aw\, (1 + aw)}{(1 - aw)^3} = \frac{\frac12 w + \frac14 w^2}{1 - \frac32 w + \frac34 w^2 - \frac18 w^3} . $$
Vậy bộ lọc đệ quy là $y[n] = \frac12 x[n-1] + \frac14 x[n-2] + \frac32 y[n-1] - \frac34 y[n-2] + \frac18 y[n-3]$. Các mẫu đầu tiên của nó là $0, \frac12, 1, \frac98$, đúng như phải có.
:::

::: solution exr:ztrf-triangle
Thương $H = \frac{1}{A}$ ở dạng tối giản, nên @thm:ztrf-stability đòi hỏi mọi nghiệm của $P(z) = z^2 - a_1 z - a_2$ nằm trong hình tròn mở. (Nếu $a_2 = 0$ hoặc $a_1 = a_2 = 0$ thì $P$ có thêm các nghiệm tại $0$, và chúng không ảnh hưởng gì.) Số thử đầu tiên là $\gamma_2 = -a_2$, và điều kiện thứ nhất là $|a_2| < 1$. Hệ số mới là
$$ \frac{-a_1 - (-a_2)(-a_1)}{1 - a_2^2} = \frac{-a_1 (1 + a_2)}{1 - a_2^2} = \frac{-a_1}{1 - a_2} . $$
Vì $1 - a_2 > 0$ nên điều kiện thứ hai là $|a_1| < 1 - a_2$.
:::

::: solution exr:ztrf-all-pass
(a) Bộ lọc đệ quy là $y[n] = -\bar p\, x[n] + x[n-1] + p\, y[n-1]$. Với $p = 0$ nó là phép làm trễ. Với $p \ne 0$, không điểm theo $w = \frac1z$ là $\bar p$ và không điểm của mẫu là $\frac1p$. Chúng khác nhau vì $|p|^2 \ne 1$, nên $H_p$ ở dạng tối giản với cực điểm $p$, và nó ổn định theo @thm:ztrf-stability. Trên đường tròn $z^{-1} = \bar z$, nên $|z^{-1} - \bar p| = |z - p| = |z|\, |1 - p z^{-1}| = |1 - p z^{-1}|$. Tích của các bộ lọc ổn định là ổn định, và các độ lợi nhân với nhau.

(b) Cho $w = \frac1z$. Các số hạng chéo là $-2\operatorname{Re}(wp)$ trong cả hai bình phương, nên
$$ |w - \bar p|^2 - |1 - pw|^2 = |w|^2 + |p|^2 - 1 - |p|^2 |w|^2 = (|w|^2 - 1)(1 - |p|^2) . $$
Số này âm khi $|z| > 1$ và dương khi $|z| < 1$.

(c) Với $q = p e^{-i\omega}$ và $u = 1 - q$ ta có $e^{-i\omega} - \bar p = e^{-i\omega}(1 - \bar q) = e^{-i\omega}\, \bar u$, nên $H_p(e^{i\omega}) = e^{-i\omega}\, \bar u / u$. Pha của nó là $\theta(\omega) = -\omega - 2 \arg u$. Vì $u' = iq$ nên đạo hàm của $\arg u$ là $\operatorname{Im} \frac{u'}{u} = \operatorname{Re} \frac{q}{1 - q}$. Do đó
$$ \tau = -\theta' = 1 + 2\operatorname{Re} \frac{q}{1 - q} = \operatorname{Re} \frac{1 + q}{1 - q} = \frac{1 - |q|^2}{|1 - q|^2} = \frac{1 - |p|^2}{|e^{i\omega} - p|^2} . $$
:::

::: solution exr:ztrf-notch-60
Ở đây $\omega_0 = 2\pi \cdot \frac{60}{8000} = 0.047124$, và $2\cos\omega_0 = 1.997780$. Bộ lọc đệ quy là
$$ y[n] = x[n] - 1.997780\, x[n-1] + x[n-2] + 1.977802\, y[n-1] - 0.9801\, y[n-2] . $$
Độ lợi tại 50 Hz là $0.6178$, gần như bằng độ lợi tại 60 Hz của bộ lọc chặn dải hẹp tại 50 Hz. Lũy thừa $r^n$ nhỏ hơn $0.01$ kể từ $n = 459$ với $r = 0.99$, và kể từ $n = 919$ với $r = 0.995$. Một dải chặn hẹp bằng một nửa cần gấp đôi thời gian.
:::

::: solution exr:ztrf-causal-or-stable
Phân tích thành phân thức đơn giản ta được
$$ \frac{1}{(1 - 0.5/z)(1 - 2/z)} = \frac43 \cdot \frac{1}{1 - 2/z} - \frac13 \cdot \frac{1}{1 - 0.5/z} . $$
Trên $|z| > 2$ cả hai số hạng đều nhân quả: $x[n] = \frac43 2^n - \frac13 0.5^n$ với $n \ge 0$, với các mẫu đầu tiên $1, 2.5, 5.25$. Trên $0.5 < |z| < 2$ số hạng thứ nhất thuộc về $-\frac43 2^n$ với $n < 0$, theo @ex:ztrf-two-sequences. Vậy $x[n] = -\frac43 2^n$ với $n < 0$ và $x[n] = -\frac13 0.5^n$ với $n \ge 0$, và tín hiệu này nằm trong $\ell^1$. Hình vành khăn thứ ba $|z| < 0.5$ cho một tín hiệu tăng dần về phía quá khứ. Ba tín hiệu khác nhau, và không tín hiệu nào trong số đó mang cả hai tính chất.
:::

::: solution exr:ztrf-three-factors
$33 + 40\cos\omega + 8\cos 2\omega = (5 + 4\cos\omega)^2$. Vậy $G(z) = (2z^2 + 5z + 2)^2$ có các không điểm kép $-\frac12$ và $-2$. Một thừa số lấy hai trong bốn không điểm này, mỗi cặp một không điểm: $-\frac12$ hai lần, mỗi điểm một lần, hoặc $-2$ hai lần. Với các hằng số thích hợp, các thừa số là
$$ (2 + z^{-1})^2 , \qquad (2 + z^{-1})(1 + 2z^{-1}) , \qquad (1 + 2z^{-1})^2 , $$
với các hệ số $(4, 4, 1)$, $(2, 5, 2)$ và $(1, 4, 4)$, mỗi bộ sai khác dấu. Thừa số thứ nhất có pha tối thiểu.
:::

::: solution exr:ztrf-energy
Các hệ số là $h_n = f_n - \zeta f_{n-1}$ và $\tilde h_n = f_{n-1} - \bar\zeta f_n$, với $f_{-1} = 0$. Các số hạng chéo của $|h_n|^2$ và $|\tilde h_n|^2$ là $-2\operatorname{Re}(\zeta f_{n-1} \bar f_n)$ trong cả hai trường hợp. Vậy
$$ |h_n|^2 - |\tilde h_n|^2 = |f_n|^2 + |\zeta|^2 |f_{n-1}|^2 - |f_{n-1}|^2 - |\zeta|^2 |f_n|^2 = (1 - |\zeta|^2) \big( |f_n|^2 - |f_{n-1}|^2 \big) . $$
Khi cộng theo $0, \dots, n$, các số hạng triệt tiêu liên tiếp và tổng còn lại $(1 - |\zeta|^2)\, |f_n|^2$. Với $n = M$ tổng này bằng $0$, vì $F$ chỉ có các hệ số $f_0, \dots, f_{M-1}$.
:::

::: solution exr:ztrf-bilinear
(a) Phương trình $s(z + 1) = z - 1$ là $z(1 - s) = 1 + s$. Với $s \ne 1$ nó có nghiệm duy nhất $z = \frac{1+s}{1-s}$, và nghiệm này khác $-1$, vì $1 + s \ne -(1 - s)$. Với $s = 1$ nó không có nghiệm. Vậy $\beta$ là một song ánh như đã nêu. Hơn nữa
$$ \operatorname{Re} \beta(z) = \operatorname{Re} \frac{(z - 1)(\bar z + 1)}{|z + 1|^2} = \frac{|z|^2 - 1}{|z + 1|^2} , $$
vì $z - \bar z$ là số ảo. Dấu của $\operatorname{Re}\beta(z)$ là dấu của $|z| - 1$, và điều này cho ba ảnh. Giá trị $1$ bị bỏ ra ở phía bên phải. Khi $z \to -1$ tử dần tới $-2$ và mẫu dần tới $0$.

(b) $\frac{e^{i\omega} - 1}{e^{i\omega} + 1} = \frac{e^{i\omega/2} - e^{-i\omega/2}}{e^{i\omega/2} + e^{-i\omega/2}} = i\tan\frac\omega2$, và $\cos\frac\omega2 \ne 0$ khi $|\omega| < \pi$.

(c) Cho $w = \frac1z$, nên $\beta = \frac{1-w}{1+w}$. Viết $P(s) = \sum_{k \le N} u_k s^k$ và $Q(s) = \sum_{k \le N} v_k s^k$ với $v_N \ne 0$, không có nghiệm chung. Nhân tử và mẫu của $G(\beta)$ với $(1 + w)^N$:
$$ H = \frac{\tilde P(w)}{\tilde Q(w)} , \qquad \tilde P(w) = \sum_{k=0}^{N} u_k (1 - w)^k (1 + w)^{N-k} , \qquad \tilde Q(w) = \sum_{k=0}^{N} v_k (1 - w)^k (1 + w)^{N-k} . $$
Cả hai là đa thức theo $w$ có bậc nhiều nhất là $N$. Ta có $\tilde Q(0) = Q(1) \ne 0$, vì mọi nghiệm của $Q$ có phần thực âm. Sau khi chia cho $Q(1)$, mẫu có hệ số tự do $1$, nên $H$ là hàm truyền của một bộ lọc đệ quy dùng nhiều nhất $N + 1$ hệ số của đầu vào và nhiều nhất $N$ đầu ra cũ.

Cho $\tilde Q(w) = 0$. Khi đó $w \ne 0$, và $w \ne -1$ vì $\tilde Q(-1) = v_N 2^N \ne 0$. Vậy $\tilde Q(w) = (1 + w)^N Q(\beta(z))$ với $z = \frac1w$, và $\beta(z)$ là một nghiệm của $Q$. Phần thực của nó âm, nên $|z| < 1$ theo (a). Mọi cực điểm nằm trong hình tròn mở, và bộ lọc đệ quy ổn định theo @thm:ztrf-stability. Đáp ứng tần số là $H(e^{i\omega}) = G(\beta(e^{i\omega}))$, và (b) cho công thức.
:::

::: solution exr:ztrf-butterworth
(a) Cho $Q$ như trong @def:ztrf-butterworth. Nó là đa thức thực, nên $\overline{Q(i\Omega)} = Q(-i\Omega)$, và $Q(s) Q(-s) = 1 + \big( \frac{s}{i\Omega_c} \big)^{2N}$ đúng với mọi $s = i\Omega$. Hai đa thức trùng nhau tại vô hạn điểm thì bằng nhau, nên đẳng thức đúng với mọi $s$. Các nghiệm của vế phải được cho bởi $\big( \frac{s}{i\Omega_c} \big)^{2N} = -1$, tức là
$$ s_k = i\Omega_c\, e^{i\theta_k} = \Omega_c (-\sin\theta_k + i\cos\theta_k) , \qquad \theta_k = \frac{(2k-1)\pi}{2N} , \qquad k = 1, \dots, 2N . $$
Đó là $2N$ điểm khác nhau. Không $\theta_k$ nào là bội của $\pi$, vì $2k - 1$ lẻ và $2N$ chẵn. Vậy $\operatorname{Re} s_k < 0$ đúng khi $0 < \theta_k < \pi$, tức là khi $k \le N$. Các nghiệm của $Q(s)$ có phần thực âm và các nghiệm của $Q(-s)$ có phần thực dương. Do đó $Q$ có các nghiệm $s_1, \dots, s_N$, và $Q(0) = 1$ cho $Q(s) = \prod_{k=1}^{N} (1 - s/s_k)$. Vậy có nhiều nhất một hàm $G$ như thế.

Định nghĩa $Q$ bằng tích này. Vì $\theta_{N+1-k} = \pi - \theta_k$ nên $s_{N+1-k} = \bar s_k$, và $Q$ là đa thức thực. Hai đa thức $Q(s) Q(-s)$ và $1 + \big( \frac{s}{i\Omega_c} \big)^{2N}$ có cùng $2N$ nghiệm đơn, cùng bậc $2N$ và cùng giá trị $1$ tại $0$. Vậy chúng bằng nhau, và $s = i\Omega$ cho @eq:ztrf-butterworth.

(b) $(\Omega/\Omega_c)^{2N}$ tăng từ $0$ qua $1$ tại $\Omega_c$ đến $\infty$. Với $|\Omega| < \Omega_c$ chuỗi hình học cho $\frac{1}{1 + (\Omega/\Omega_c)^{2N}} = 1 - (\Omega/\Omega_c)^{2N} + \cdots$. Chuỗi lũy thừa này không có các số hạng chứa $\Omega, \dots, \Omega^{2N-1}$, nên các đạo hàm ấy triệt tiêu tại $0$.
:::

::: solution exr:ztrf-sensitivity
Đặt $E(z) = \sum_{k=1}^{N} e_k z^{N-k}$, khi đó đa thức mới là $P + E$. Chọn $\rho \le 1$ nhỏ hơn một nửa khoảng cách từ $p$ đến mỗi nghiệm khác. Cho $D$ là hình tròn $|z - p| \le \rho$. Trên $D$ ta có $|E(z)| \le K\varepsilon$ với $K = \sum_{k} (|p| + 1)^{N-k}$. Cho $m > 0$ là giá trị nhỏ nhất của $|P|$ trên đường tròn $|z - p| = \rho$, và đặt $\varepsilon_0 = \frac{m}{2K}$. Với $\varepsilon \le \varepsilon_0$ ta có $|E| < |P|$ trên đường tròn này. Theo định lý Rouché (@thm:argp-rouche), $P + E$ có số nghiệm trong $|z - p| < \rho$ bằng số nghiệm của $P$ ở đó, tức là đúng một nghiệm, $\tilde p$.

Viết $P(z) = (z - p)\, S(z)$ với $S(z) = \prod_{j \ge 2} (z - p_j)$. Trên $D$ ta có $|S| \ge \sigma$ với một $\sigma > 0$ nào đó. Từ $P(\tilde p) = -E(\tilde p)$ ta được
$$ \tilde p - p = -\frac{E(\tilde p)}{S(\tilde p)} , \qquad |\tilde p - p| \le \frac{K\varepsilon}{\sigma} . $$
Hàm $\frac ES$ tuyến tính theo các số $e_k$. Vậy đạo hàm $\frac{E'S - ES'}{S^2}$ của nó có độ lớn không quá $K_1 \varepsilon$ trên $D$, với một hằng số $K_1$ chỉ phụ thuộc vào $P$ và $\rho$. Đoạn thẳng từ $p$ đến $\tilde p$ nằm trong $D$. Do đó
$$ \Big| \tilde p - p + \frac{E(p)}{S(p)} \Big| = \Big| \frac{E(p)}{S(p)} - \frac{E(\tilde p)}{S(\tilde p)} \Big| \le K_1 \varepsilon\, |\tilde p - p| \le \frac{K_1 K}{\sigma}\, \varepsilon^2 . $$
Ở đây $E(p) = \sum_k e_k p^{N-k}$ và $S(p) = \prod_{j \ge 2} (p - p_j)$, nên đây là @eq:ztrf-sensitivity.
:::

::: hint exr:ztrf-schur-algorithm
1. Ánh xạ $u \mapsto \frac{u - \gamma_0}{1 - \bar\gamma_0 u}$ đưa hình tròn đơn vị đóng vào chính nó. Vậy $g = \frac{f - \gamma_0}{1 - \bar\gamma_0 f}$ có $|g| \le 1$ và $g(0) = 0$. Áp dụng nguyên lý môđun cực đại cho $\frac{g(z)}{z}$ trên các hình tròn $|z| \le \rho$ rồi cho $\rho \to 1$.
2. Nhân với $P^*$: $f_1 = \frac{P - \gamma P^*}{z\, (P^* - \bar\gamma P)}$ với $\gamma = P(0)$. Tử là $(1 - |\gamma|^2)\, z\, Q$. Biểu thức trong ngoặc ở mẫu là tử viết theo thứ tự đảo ngược với bậc $N$, và đó là $(1 - |\gamma|^2)\, Q^*$.
3. Quá trình chỉ có thể kết thúc tại một giá trị có môđun $1$. Hãy tìm các hàm $f$ có tính chất này, và so sánh với phần 2.
:::

::: hint exr:ztrf-fejer-bound
1. $1 + \lambda \cos t \ge 0$ với mọi $t$ có nghĩa là $|\lambda| \le 1 = 2\cos\frac\pi3$.
2. Cho $h_0, \dots, h_n$ là các hệ số thực của một thừa số. Hệ số của $\cos t$ là $\lambda_1 = 2\sum_k h_k h_{k+1}$, và $\sum_k h_k^2 = 1$. Đặt $s_k = \sin\frac{(k+1)\pi}{n+2}$, khi đó $s_{k-1} + s_{k+1} = 2\cos\frac{\pi}{n+2}\, s_k$ với $s_{-1} = s_{n+1} = 0$. Dùng $2|h_k h_{k+1}| \le \frac{s_{k+1}}{s_k} h_k^2 + \frac{s_k}{s_{k+1}} h_{k+1}^2$ rồi cộng lại. Dấu bằng xảy ra khi $h_k$ tỉ lệ với $s_k$. Với $n = 2$ lấy $h = \frac12 (1, \sqrt2, 1)$, và ta được $1 + \sqrt2 \cos t + \frac12 \cos 2t$.
:::

::: solution exr:ztrf-rounding-run
Chương trình `PoleRadii` trong `examples/C6/ztransform/sections.go` làm cả hai việc. Bộ lọc chính xác có môđun lớn nhất là $0.9932$.

| Chữ số thập phân | dạng trực tiếp | các khâu |
| --- | --- | --- |
| 3 | 1.4818 | 0.9930 |
| 4 | 1.1839 | 0.9932 |
| 5 | 1.1676 | 0.9932 |
| 6 | 1.0419 | 0.9932 |

Dạng trực tiếp không ổn định trong cả bốn trường hợp. Dạng các khâu ổn định trong cả bốn trường hợp.
:::

::: solution exr:ztrf-lean
Bình phương của môđun là $(\operatorname{Re})^2 + (\operatorname{Im})^2 = (2 + \cos x)^2 + \sin^2 x = 5 + 4\cos x$.

```lean
import Mathlib

theorem ztrf_factor (x : ℝ) :
    5 + 4 * Real.cos x = ‖(2 : ℂ) + Complex.exp (x * Complex.I)‖ ^ 2 := by
  rw [Complex.sq_norm, Complex.normSq_apply]
  simp only [Complex.add_re, Complex.add_im, Complex.exp_ofReal_mul_I_re,
    Complex.exp_ofReal_mul_I_im, Complex.re_ofNat, Complex.im_ofNat]
  nlinarith [Real.sin_sq_add_cos_sq x]
```
:::
