---
title: Bài tập
source: content/N5-complex-analysis/12-gamma-zeta/exercises.md
source_hash: "f2b1a90f"
translator: agent
reviewed_by: ""
---

::: exercise exr:gz-series-continuation {level=1}
1. Khai triển $f(z) = \sum_{n \ge 0} z^n$ quanh $b = -\frac12$, và tìm bán kính của chuỗi mới. Phần nào của đĩa mới nằm ngoài $D(0, 1)$?
2. Cho $g(z) = \sum_{n \ge 0} (-1)^n z^{2n}$ trên $D(0, 1)$. Tìm bán kính của chuỗi của nó quanh $b = 1$, và các điểm kỳ dị của $g$ trên đường tròn đơn vị.
3. Chứng minh rằng $h(z) = \sum_{n \ge 1} \frac{z^n}{n}$ trùng với $-\operatorname{Log}(1 - z)$ trên $D(0, 1)$, và tìm một thác triển giải tích trực tiếp của $(h, D(0, 1))$ lên một đĩa chứa $-2$.
:::

::: exercise exr:gz-half-integers {level=1}
1. Chứng minh rằng $\Gamma(n + \frac12) = \frac{(2n)!}{4^n \, n!} \sqrt\pi$ với mọi số nguyên $n \ge 0$.
2. Tính $\Gamma(\frac52)$ và $\Gamma(-\frac52)$.
3. Dùng công thức nhân đôi @thm:gz-duplication tại $z = n + \frac12$ để kiểm tra lại phần 1.
:::

::: exercise exr:gz-residues {level=1}
1. Tìm các cực điểm của $\Gamma(2z)$ và thặng dư tại đó.
2. Lấy đạo hàm lôgarit của @eq:gz-weierstrass, và chứng minh rằng $\Gamma'(1) = -\gamma$.
3. Tìm thặng dư của $\Gamma(z)^2$ tại $0$.
:::

::: exercise exr:gz-zeta-four {level=1}
1. Dùng @thm:res-series-sum với $f(z) = \frac{1}{z^4}$, và @eq:laur-cot, để chứng minh rằng $\zeta(4) = \frac{\pi^4}{90}$.
2. Làm tương tự với $f(z) = \frac{1}{z^6}$, và so sánh kết quả với @eq:gz-zeta-even cho $k = 3$.
:::

::: exercise exr:gz-zeta-values {level=1}
Dùng $B_6 = \frac{1}{42}$ và $B_8 = -\frac{1}{30}$.

1. Tính $\zeta(6)$, $\zeta(-5)$ và $\zeta(-6)$.
2. Kiểm tra $\zeta(-1) = -\frac{1}{12}$ từ @eq:gz-asymmetric tại $s = 2$.
3. $\zeta(-2k - 1)$ dương hay âm? Tìm dấu từ $(-1)^{k + 1} B_{2k} > 0$.
:::

::: exercise exr:gz-log-paths {level=2}
Bắt đầu với phần tử $\log 1 = 0$, và thác triển $\log z$ dọc mỗi đường sau. Cho biết giá trị tại điểm cuối.

1. Dọc nửa trên của đường tròn đơn vị từ $1$ đến $-1$.
2. Dọc đường gấp khúc đóng từ $1$ đến $i$, $-1$, $-i$, $1$, rồi tiếp đến $i$.
3. Dọc một đường đi hai vòng quanh $0$ theo chiều kim đồng hồ và kết thúc tại $e$.
4. Thác triển $\sqrt{z} = \exp(\frac12 \log z)$ từ $\sqrt 1 = 1$ dọc các đường của phần 2 và phần 3.
:::

::: exercise exr:gz-beta {level=2}
1. Chứng minh @prop:gz-beta-gamma với $a, b > 0$ thực. Biện minh cho phép đổi biến và việc dùng định lý Fubini.
2. Mở rộng đẳng thức lên $\operatorname{Re} a > 0$, $\operatorname{Re} b > 0$ bằng định lý đồng nhất.
3. Chứng minh rằng $\int_0^{\pi/2} \sin^{2a - 1} \theta \cos^{2b - 1} \theta \, d\theta = \frac12 B(a, b)$, và tính $\int_0^{\pi/2} \sin^4 \theta \, d\theta$.
:::

::: exercise exr:gz-gamma-critical {level=2}
1. Chứng minh rằng $|\Gamma(\frac12 + it)|^2 = \frac{\pi}{\cosh \pi t}$ với $t$ thực.
2. Chứng minh rằng $|\Gamma(it)|^2 = \frac{\pi}{t \sinh \pi t}$ với $t \ne 0$ thực.
3. Suy ra rằng $|\Gamma(\frac12 + it)| \sim \sqrt{2\pi} \, e^{-\pi |t|/2}$ khi $|t| \to \infty$.
:::

::: exercise exr:gz-eta {level=2}
1. Chứng minh rằng $(2m - 1)^{-s} - (2m)^{-s} = s \int_{2m - 1}^{2m} x^{-s - 1} \, dx$, và suy ra rằng chuỗi @eq:gz-eta hội tụ đều địa phương trên $\operatorname{Re} s > 0$ khi các số hạng của nó được lấy theo từng cặp.
2. Chứng minh rằng chuỗi cũng hội tụ ở đó khi không ghép cặp, và tổng của nó chỉnh hình.
3. Nhân tử $1 - 2^{1 - s}$ triệt tiêu tại $s_k = 1 + \frac{2\pi i k}{\ln 2}$. Chứng minh rằng tổng đan dấu triệt tiêu tại $s_k$ với mỗi số nguyên $k \ne 0$.
:::

::: exercise exr:gz-prime-sums {level=2}
1. Chứng minh rằng $\prod_{p \le N} (1 - \frac1p)^{-1} \ge \sum_{n \le N} \frac1n > \ln N$.
2. Suy ra rằng $\sum_{p \le N} \frac1p \ge \ln \ln N - 1$ với $N \ge 2$. Dùng $-\ln(1 - x) \le x + x^2$ với $0 \le x \le \frac12$, và $\sum_p \frac{1}{p^2} < 1$.
3. Chứng minh rằng $\sum_p p^{-\sigma} = \ln \frac{1}{\sigma - 1} + O(1)$ khi $\sigma \to 1^+$.
:::

::: exercise exr:gz-hardy-zeros {level=2 compute=true}
Dùng chương trình của @alg:gz-zeta.

1. Tìm các lần đổi dấu của hàm Hardy $Z$ của @eq:gz-hardy-z trên $[40, 50]$, và làm mịn chúng bằng phương pháp chia đôi.
2. Tính $|\zeta(\frac12 + 14.134725i)|$ với $n = 10$, $20$ và $30$. Sai số giảm nhanh đến mức nào?
3. So sánh $\zeta(\frac12 + 40i)$ với $n = 30$ và $n = 80$. Tại sao cùng một $n$ lại cho độ chính xác kém hơn tại $t = 40$ so với tại $t = 14$?
:::

::: exercise exr:gz-lean {level=2 lean=true}
Mathlib phát biểu công thức phản xạ thành `Complex.Gamma_mul_Gamma_one_sub`: với mọi số phức `s`, `Gamma s * Gamma (1 - s) = π / sin (π * s)`.

1. Chứng minh $\Gamma(\frac12)^2 = \pi$ trong Lean từ bổ đề này.
2. Chứng minh $\Gamma(\frac14) \Gamma(\frac34) = \pi \sqrt 2$ cho hàm gamma thực, từ `Real.Gamma_mul_Gamma_one_sub`.
3. Bổ đề không có giả thiết $s \notin \mathbb{Z}$. Giải thích tại sao nó vẫn đúng trong Mathlib, nơi $\Gamma(-n) = 0$ và $\frac{\pi}{0} = 0$.
:::

::: lean exr:gz-lean
:::

::: exercise exr:gz-monodromy-proof {level=3}
Hoàn thành chứng minh phần 1 của @thm:gz-monodromy.

1. Chứng minh rằng tồn tại một $\varepsilon > 0$ như trong chứng minh. Dùng tính compact của mỗi đoạn $\gamma_t([s_j, s_{j+1}])$.
2. Chứng minh rằng một đường cách $\gamma_t$ không quá $\varepsilon$ có cùng dãy đĩa, và thác triển dọc nó kết thúc bằng cùng một phần tử.
3. Chứng minh rằng tập các $t$ có $g_t = g_0$ gần $b$ vừa mở vừa đóng trong $[0, 1]$.
4. Cho một ví dụ trên $\mathbb{C} \setminus \{0\}$ cho thấy phần 2 sai khi không có giả thiết $U$ đơn liên.
:::

::: exercise exr:gz-factorial-series {level=3}
Cho $f(z) = \sum_{n \ge 1} z^{n!}$.

1. Chứng minh rằng $f$ có bán kính hội tụ $1$.
2. Cho $w = e^{2\pi i p/q}$ với các số nguyên $p$ và $q \ge 1$. Chứng minh rằng $|f(rw)| \to \infty$ khi $r \to 1^-$.
3. Suy ra rằng đường tròn đơn vị là biên tự nhiên của $f$. @thm:gz-gap có cho điều này không?
:::

::: exercise exr:gz-reflection-product {level=3}
Chứng minh @thm:gz-reflection theo cách thứ hai. Dùng @eq:gz-weierstrass và tích Euler $\sin \pi z = \pi z \prod_{k \ge 1} (1 - \frac{z^2}{k^2})$, mà chương về hàm nguyên đã chứng minh.

1. Chứng minh rằng $\frac{1}{\Gamma(z) \Gamma(-z)} = -z^2 \prod_{k \ge 1} (1 - \frac{z^2}{k^2})$.
2. Suy ra công thức phản xạ bằng $\Gamma(1 - z) = -z \Gamma(-z)$.
3. Dùng phần 1 tại $z = \frac12$ để tìm tích Wallis cho $\frac{\pi}{2}$.
:::

::: exercise exr:gz-no-zeros {level=3}
Hoàn thành chứng minh của @thm:gz-no-zeros-line.

1. Chứng minh rằng hàm mũ của tổng kép @eq:gz-log-zeta bằng $\zeta(s)$ với $\operatorname{Re} s > 1$.
2. Chứng minh đẳng thức $3 + 4 \cos \phi + \cos 2\phi = 2(1 + \cos \phi)^2$.
3. Bất đẳng thức $1 + \cos \phi \ge 0$ cho $|\zeta(\sigma) \zeta(\sigma + it)| \ge 1$ bằng cùng phương pháp. Tại sao điều này không chứng minh được định lý?
:::

::: exercise exr:gz-bohr-mollerup {level=4 source=artin1931}
Cho $f \colon (0, \infty) \to (0, \infty)$ thỏa $f(1) = 1$ và $f(x + 1) = x f(x)$, và cho $\ln f$ là một [[convex-function|hàm lồi]].

1. Chứng minh rằng $\ln \Gamma$ lồi trên $(0, \infty)$. Dùng bất đẳng thức Hölder cho tích phân Euler.
2. Với $0 < x \le 1$ và $n \ge 2$, dùng tính lồi của $\ln f$ tại các điểm $n - 1$, $n$, $n + x$ và $n + 1$ để chứng minh rằng
$$ \frac{(n - 1)^x \, (n - 1)!}{x (x + 1) \cdots (x + n - 1)} \le f(x) \le \frac{n^x \, (n - 1)!}{x (x + 1) \cdots (x + n - 1)} . $$
3. Suy ra từ @eq:gz-gauss rằng $f = \Gamma$ trên $(0, \infty)$.
:::

::: exercise exr:gz-theta-proof {level=4 source=edwards1974}
Bài tập này chứng minh @prop:gz-theta. Cho $t > 0$.

1. Với $a$ thực, lấy tích phân $e^{-\pi t z^2}$ quanh hình chữ nhật có các đỉnh $\pm R$ và $\pm R + \frac{ia}{t}$. Dùng @thm:gaussian-integral để chứng minh rằng $\int_{-\infty}^{\infty} e^{-\pi t x^2} e^{-2\pi i a x} \, dx = t^{-1/2} e^{-\pi a^2/t}$.
2. Cho $g(x) = \sum_{n \in \mathbb{Z}} e^{-\pi t (x + n)^2}$. Chứng minh rằng $g$ có chu kỳ $1$, và các hệ số Fourier của nó là $\int_0^1 g(x) e^{-2\pi i m x} \, dx = t^{-1/2} e^{-\pi m^2/t}$.
3. Chuỗi Fourier của một hàm tuần hoàn có đạo hàm liên tục hội tụ về chính hàm đó. Dùng sự kiện này tại $x = 0$ để chứng minh @eq:gz-theta-transform.
:::
