---
title: "Bài tập"
source: content/T3-analytic-number-theory/12-riemann-hypothesis/exercises.md
source_hash: "e82ca777"
translator: agent
reviewed_by: ""
---

::: exercise exr:anrh-four-points {level=1}
Cho $\rho$ là một không điểm không tầm thường. Trong các số $\rho$, $\bar\rho$, $1 - \rho$ và $1 - \bar\rho$ có bao nhiêu số khác nhau? Những số nào có cùng độ cao?
:::

::: exercise exr:anrh-modulus {level=1}
Hãy chứng tỏ rằng giả thuyết Riemann đúng khi và chỉ khi $|\rho| = |1 - \rho|$ với mọi không điểm không tầm thường.
:::

::: exercise exr:anrh-robin-values {level=1}
Hãy tính cả hai vế của @eq:anrh-robin với $n = 5040$ và $n = 10\,080$. Có số nào trong hai số này bác bỏ giả thuyết không?
:::

::: exercise exr:anrh-sign-change {level=1}
Cho $Z(a) Z(b) < 0$ với $0 < a < b$. Hãy chứng tỏ rằng $\zeta$ có một không điểm cấp lẻ tại một điểm $\frac12 + it$ nào đó với $a < t < b$. Các lần đổi dấu bỏ sót những không điểm nào trên đường tới hạn?
:::

::: exercise exr:anrh-lcm {level=2}
Hãy chứng tỏ rằng phần 4 của @cor:anrh-equivalents tương đương với phần 2, kể cả với các số hạng sai số yếu hơn.
:::

::: exercise exr:anrh-liouville {level=2}
Đặt $\lambda(n) = (-1)^{\Omega(n)}$ và $L(x) = \sum_{n \le x} \lambda(n)$. Hãy chứng tỏ rằng $L(x) = \sum_{d \le \sqrt x} M(x/d^2)$, và tìm một công thức cho $M$ theo $L$. Từ đó suy ra rằng giả thuyết Riemann tương đương với $L(x) = O_\varepsilon(x^{1/2 + \varepsilon})$ với mọi $\varepsilon > 0$.
:::

::: exercise exr:anrh-hardy-interval {level=2}
Hãy xem lại chứng minh của @thm:anrh-hardy với $[T, T + T^a]$ thay cho $[T, 2T]$. Với những $a < 1$ nào thì chứng minh vẫn cho một không điểm? Từ đó suy ra cận dưới nào cho $N_0(T)$?
:::

::: exercise exr:anrh-few-zeros {level=2}
Cho $0 < \delta < \frac12$. Hãy chứng tỏ rằng $N(\frac12 + \delta, T) = O_\delta(T)$ bằng @lem:anrh-littlewood cho $\zeta$ và @thm:anzf-mean-square. Không dùng @thm:anrh-density.
:::

::: exercise exr:anrh-density-exponent {level=2}
Cho $A \ge 2$ và $B$ là các hằng số với $N(\sigma, T) = O(T^{A(1 - \sigma)} \log^B T)$ khi $\frac12 \le \sigma \le 1$. Ta thừa nhận miền @eq:anzr-vinogradov-korobov. Hãy chứng tỏ rằng @eq:anrh-hoheisel đúng với mỗi $\theta$ cố định có $1 - \frac1A < \theta < 1$. Giá trị $A = \frac{12}{5}$ cho điều gì?
:::

::: exercise exr:anrh-lindelof-density {level=2}
Ta thừa nhận giả thuyết Lindelöf. Lấy $X = T$ trong chứng minh của @thm:anrh-density. Hãy ước lượng trung bình bình phương của $f$ trên $\sigma = \frac12$ và trên $\sigma = 1 + \frac{1}{\log T}$. Lôgarit của một trung bình bình phương gần như là một hàm lồi của $\sigma$. Hãy phác thảo một chứng minh của giả thuyết mật độ [@ingham1937].
:::

::: exercise exr:anrh-least-prime {level=2}
Ta thừa nhận giả thuyết Riemann tổng quát. Bằng @cor:anxf-grh-progressions, hãy chứng tỏ rằng tồn tại một hằng số tuyệt đối $C$ sao cho với $q \ge 2$, mỗi lớp nguyên tố cùng nhau với $q$ chứa một số nguyên tố $p \le C \varphi(q)^2 \log^4 q$.
:::

::: exercise exr:anrh-moments {level=3}
Ta thừa nhận giả thuyết Lindelöf. Cho $\sigma > \frac12$ và một số nguyên $k \ge 1$ cố định. Hãy chứng tỏ rằng
$$ \lim_{T \to \infty} \frac1T \int_1^T |\zeta(\sigma + it)|^{2k} \, dt = \sum_{n = 1}^\infty \frac{d_k(n)^2}{n^{2\sigma}} , $$
trong đó $d_k(n)$ là số các cách viết $n$ thành một tích có thứ tự của $k$ thừa số. Hãy bắt đầu với $\sum d_k(n) n^{-s} e^{-n/N}$ và $N = T^{1/4}$.
:::

::: exercise exr:anrh-hardy-theta {level=3}
Đây là cách Hardy đi tới định lý của ông. Đặt $H(t) = \pi^{-s/2} \Gamma(\frac s2) \zeta(s)$ tại $s = \frac12 + it$, và $\omega(z) = \sum_{n \ge 1} e^{-\pi n^2 z}$.

1. Hãy chứng tỏ rằng với $|\alpha| < \frac\pi4$, ta có $\int_0^\infty H(t) \cosh(\alpha t) \, dt = 2\pi e^{i\alpha/2} \big( \frac12 + \omega(e^{2i\alpha}) \big) - 2\pi \cos\frac\alpha2$.
2. Hãy chứng tỏ rằng $\frac12 + \omega(i + \delta) = \delta^{-1/2} \big( \omega(\frac{1}{4\delta}) - \omega(\frac1\delta) \big)$. Điều gì xảy ra với mọi đạo hàm khi $\alpha \to \frac\pi4$?
3. Giả sử $H$ chỉ có một dấu với $t \ge T_0$. Hãy tìm $\int_0^\infty H(t) \, t^{2n} \cosh\frac{\pi t}{4} \, dt$, và suy ra một mâu thuẫn.
:::

::: exercise exr:anrh-log-zeta-sharp {level=3}
Ta thừa nhận giả thuyết Riemann, và cho $\frac12 < \sigma < 1$. Hãy chứng tỏ rằng $\log \zeta(\sigma + it) = O_{\varepsilon, \sigma}\big( (\log t)^{2 - 2\sigma + \varepsilon} \big)$ với $t \ge 2$.
:::

::: exercise exr:anrh-argument {level=3}
Ta thừa nhận giả thuyết Riemann. Hãy chứng tỏ rằng $S(t) = O\big( \frac{\log t}{\log\log t} \big)$ với $t \ge 3$ theo các bước sau. Đặt $y = \sqrt{\log t}$, $\sigma_1 = \frac12 + \frac{2}{\log y}$ và $f(\sigma) = \sum_\rho \operatorname{Re} \frac{1}{s - \rho}$.

1. Lấy tích phân của $-\frac{\zeta'}{\zeta}(s + w) \, \frac{y^{2w} - y^w}{w^2 \log y}$ trên $\operatorname{Re} w = 2$, và dời đường lấy tích phân sang trái. Hãy tìm một tổng theo $n \le y^2$ và một tổng theo các không điểm.
2. Hãy chứng tỏ rằng $f(\sigma_1) = O(\log t)$, và tìm một cận cho $\frac{\zeta'}{\zeta}(s)$ với $\sigma \ge \sigma_1$.
3. Lấy tích phân từ $\sigma = \frac12$ tới $\infty$.
:::

::: exercise exr:anrh-montgomery {level=4 source=montgomery1973}
1. Hãy chứng tỏ rằng $\frac{4}{4 + u^2} = \int_{-\infty}^\infty e^{-2|v|} e^{iuv} \, dv$. Từ đó suy ra rằng $F(\alpha, T)$ trong @eq:anrh-pair là số thực, chẵn theo $\alpha$ và không bao giờ âm.
2. Hãy đọc bài báo. Nếu giả thuyết Riemann đúng, vì sao định lý với $|\alpha| < 1$ kéo theo rằng ít nhất hai phần ba số không điểm là không điểm đơn?
:::

::: exercise exr:anrh-compute {level=2 compute=true}
Hãy tự viết chương trình cho @alg:anrh-hardy-z và @alg:anrh-turing. Hãy chứng minh $N(200) = 79$, $N(300) = 138$ và $N(1000) = 649$. Số $x_m$ phải lớn hơn $T$ bao nhiêu?
:::

::: exercise exr:anrh-lean {level=2 lean=true}
Mathlib phát biểu giả thuyết Riemann với tên `RiemannHypothesis`. Hãy chứng minh trong Lean rằng nó kéo theo: mỗi không điểm của $\zeta$ với $0 < \operatorname{Re} s < 1$ có phần thực $\frac12$.
:::

## Thảo luận

- Bằng chứng nào cho giả thuyết thuyết phục bạn nhất: các không điểm đã được tính, định lý Hardy hay các cận cho $N(\sigma, T)$?
- Nhiều bài báo bắt đầu bằng “ta thừa nhận giả thuyết Riemann”. Một định lý như vậy có giá trị gì nếu giả thuyết sai?
- Dự án: tính các khoảng cách @eq:anrh-spacing ở gần một độ cao lớn hơn, và so sánh biểu đồ tần suất của chúng với @fig:anrh-spacing.
