---
title: Bài tập
source: content/N1-calculus/10-riemann-integral/exercises.md
source_hash: "257bb1fc"
translator: agent
reviewed_by: ""
---

::: exercise exr:ri-sums-by-hand {level=1}
1. Tính $L(f, P)$ và $U(f, P)$ với $f(x) = 2x + 1$ trên $[0, 2]$ và $P = \{0, \tfrac12, 1, 2\}$.
2. Thêm điểm $\tfrac14$ vào $P$ và tính lại hai tổng. Tổng nào thay đổi, và thay đổi bao nhiêu?
3. Tính $L(f, P)$ và $U(f, P)$ với $f(x) = x^2$ trên $[-1, 1]$ và $P = \{-1, -\tfrac12, 0, \tfrac12, 1\}$.
:::

::: exercise exr:ri-integral-x {level=1}
Dùng các đoạn con bằng nhau và @cor:ri-sequence-of-partitions.

1. Chứng minh rằng $\int_0^b x \, dx = b^2/2$ và $\int_0^b x^2 \, dx = b^3/3$ với $b > 0$.
2. Chứng minh rằng $\int_{-c}^0 x \, dx = -c^2/2$ và $\int_{-c}^0 x^2 \, dx = c^3/3$ với $c > 0$.
3. Dùng @eq:ri-additivity-any-order, suy ra rằng với mọi số thực $a$ và $b$,
$$ \int_a^b x \, dx = \frac{b^2 - a^2}{2} , \qquad \int_a^b x^2 \, dx = \frac{b^3 - a^3}{3} . $$
:::

::: exercise exr:ri-bounds {level=1}
1. Chứng tỏ rằng $1 \le \int_0^1 \sqrt{1 + x^3} \, dx \le \sqrt2$. Sau đó dùng phân hoạch $\{0, \tfrac12, 1\}$ để tìm một khoảng ngắn hơn chứa tích phân.
2. Chứng tỏ rằng $\tfrac16 \le \int_0^1 \frac{x^2}{1 + x} \, dx \le \tfrac13$.
:::

::: exercise exr:ri-mean-values {level=1}
Dùng @exr:ri-integral-x. Tìm giá trị trung bình $\mu$ và mọi điểm $c$ của @prop:mean-value-integral với

1. $f(x) = x^2$ trên $[0, 3]$;
2. $f(x) = 2x + 1$ trên $[0, 2]$;
3. $f(x) = x^2$ trên $[-1, 2]$.
:::

::: exercise exr:ri-change-one-point {level=2}
Cho $f$ khả tích trên $[a, b]$, và cho $g$ khác $f$ tại hữu hạn điểm của $[a, b]$. Chứng minh rằng $g$ khả tích và $\int_a^b g = \int_a^b f$. Bắt đầu với hàm $h = g - f$, bằng 0 trừ tại hữu hạn điểm.
:::

::: exercise exr:ri-step-functions {level=2}
Một hàm $s$ trên $[a, b]$ là một hàm bậc thang khi có một phân hoạch $\{x_0, \dots, x_n\}$ của $[a, b]$ và các số $c_1, \dots, c_n$ với $s(x) = c_k$ với mọi $x$ trong khoảng mở $(x_{k-1}, x_k)$. Các giá trị của nó tại các điểm $x_k$ là tùy ý. Chứng minh rằng $s$ khả tích và
$$ \int_a^b s = \sum_{k=1}^{n} c_k \, (x_k - x_{k-1}) . $$
:::

::: exercise exr:ri-abs-integral {level=2}
Cho $f$ khả tích trên $[a, b]$.

1. Chứng minh rằng $\big| \int_a^b f \big| \le \int_a^b |f|$.
2. Suy ra rằng $\big| \int_a^b f \big| \le B(b - a)$ khi $|f(x)| \le B$ với mọi $x$.
3. Gọi $D$ là hàm Dirichlet. Chứng tỏ rằng $|2D - 1|$ khả tích trên $[0, 1]$, nhưng $2D - 1$ thì không.
:::

::: exercise exr:ri-odd-even {level=2}
Cho $f$ khả tích trên $[-c, c]$ với $c > 0$.

1. Nếu $f$ là hàm lẻ, tức là $f(-x) = -f(x)$ với mọi $x$, hãy chứng minh rằng $\int_{-c}^{c} f = 0$. Dùng ảnh đối xứng của các phân hoạch có đánh dấu và @cor:ri-riemann-sequence.
2. Nếu $f$ là hàm chẵn, tức là $f(-x) = f(x)$, hãy chứng minh rằng $\int_{-c}^{c} f = 2\int_0^c f$.
3. Tính $\int_{-2}^{2} (x^5 - 3x^3 + x^2) \, dx$ mà không dùng nguyên hàm của $x^5$ hay $x^3$.
:::

::: exercise exr:ri-sums-compute {level=2 compute=true}
Cho $f(x) = x^3$ trên $[0, 1]$.

1. Chạy chương trình Go của @sec:ri-definition, hoặc tính bằng phân số chính xác, để tìm tổng dưới và tổng trên với $n = 10$, $100$ và $1000$ đoạn con bằng nhau.
2. Chứng minh rằng $L_n = (n - 1)^2/(4n^2)$ và $U_n = (n + 1)^2/(4n^2)$. Dùng $1^3 + 2^3 + \dots + m^3 = \big( m(m + 1)/2 \big)^2$.
3. Suy ra rằng $\int_0^1 x^3 \, dx = \tfrac14$, và tìm $n$ nhỏ nhất với $U_n - L_n < 10^{-6}$.
4. Tính các tổng theo trung điểm với cùng các giá trị $n$, và đoán một công thức cho sai số của chúng. Chứng minh công thức đó bằng $\sum_{k=1}^{n} (k - \tfrac12)^3 = n^2(2n^2 - 1)/8$.
:::

::: exercise exr:ri-positive {level=2}
1. Cho $f$ liên tục trên $[a, b]$ với $f \ge 0$ và $\int_a^b f = 0$. Chứng minh rằng $f(x) = 0$ với mọi $x$.
2. Cho một hàm khả tích $f \ge 0$ trên $[0, 1]$ với $\int_0^1 f = 0$ mà không phải là hàm không.
3. Cho $f$ liên tục trên $[a, b]$, với $\int_a^b f g = 0$ với mọi hàm liên tục $g$ trên $[a, b]$. Chứng minh rằng $f = 0$.
:::

::: exercise exr:ri-limits-of-sums {level=2}
Viết mỗi giới hạn thành một tích phân nhờ @cor:ri-riemann-sequence, và tính nó nhờ @exr:ri-integral-x.

1. $\displaystyle \lim_{n \to \infty} \sum_{k=1}^{n} \frac{k}{n^2}$.
2. $\displaystyle \lim_{n \to \infty} \sum_{k=1}^{n} \frac{(n + k)^2}{n^3}$.
3. $\displaystyle \lim_{n \to \infty} \sum_{k=1}^{n} \frac{k(n - k)}{n^3}$.
:::

::: exercise exr:ri-product {level=3}
Cho $f$ và $g$ khả tích trên $[a, b]$. Chứng minh rằng tích $fg$ khả tích. Dùng @lem:ri-oscillation và một chặn $B$ với $|f|, |g| \le B$.
:::

::: exercise exr:ri-thomae {level=3}
Gọi $T$ là hàm Thomae trên $[0, 1]$: $T(x) = 1/q$ khi $x = p/q$ là phân số tối giản với $q \ge 1$, và $T(x) = 0$ khi $x$ vô tỉ. Chứng minh rằng $T$ khả tích trên $[0, 1]$ với $\int_0^1 T = 0$.
:::

::: exercise exr:ri-finitely-many-discontinuities {level=3}
Cho $f$ bị chặn trên $[a, b]$ và liên tục tại mọi điểm của $[a, b]$ trừ hữu hạn điểm. Chứng minh rằng $f$ khả tích trên $[a, b]$. Bắt đầu với trường hợp có một điểm gián đoạn tại đầu mút $a$.
:::

::: exercise exr:ri-darboux-mesh {level=3}
Cho $f$ bị chặn trên $[a, b]$.

1. Chứng minh rằng với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho $U(f, P) < U(f) + \varepsilon$ và $L(f, P) > L(f) - \varepsilon$ với mọi phân hoạch $P$ có $\operatorname{mesh}(P) < \delta$. Đây là định lý Darboux.
2. Suy ra rằng $f$ khả tích khi và chỉ khi $U(f, P_n) - L(f, P_n) \to 0$, trong đó $P_n$ là phân hoạch chia thành $n$ đoạn con bằng nhau.
:::

::: exercise exr:ri-cauchy-schwarz {level=3}
Cho $f$ và $g$ khả tích trên $[a, b]$.

1. Chứng minh bất đẳng thức Cauchy-Schwarz
$$ \Big( \int_a^b f g \Big)^2 \le \int_a^b f^2 \cdot \int_a^b g^2 . $$
2. Suy ra rằng $\big( \int_0^1 f \big)^2 \le \int_0^1 f^2$ với mọi hàm khả tích $f$ trên $[0, 1]$.
:::

::: exercise exr:ri-lebesgue-criterion {level=4 source=lebesgue1902}
Chứng minh tiêu chuẩn Lebesgue (@rem:ri-lebesgue): một hàm bị chặn $f$ trên $[a, b]$ khả tích khi và chỉ khi tập các điểm gián đoạn của nó có độ đo không. Làm theo các bước sau.

1. Dao động của $f$ tại $x$ là $\omega(x) = \lim_{\delta \to 0^+} \sup \{ |f(y) - f(z)| : y, z \in [a, b], |y - x| < \delta, |z - x| < \delta \}$. Chứng minh rằng giới hạn này tồn tại, và $f$ liên tục tại $x$ khi và chỉ khi $\omega(x) = 0$.
2. Với $\varepsilon > 0$, đặt $D_\varepsilon = \{ x : \omega(x) \ge \varepsilon \}$. Chứng minh rằng tập các điểm gián đoạn là hợp của các tập $D_{1/m}$, và một hợp đếm được của các tập có độ đo không thì có độ đo không.
3. Giả sử $f$ khả tích. Chứng tỏ rằng các đoạn con của một phân hoạch $P$ có phần trong giao với $D_{1/m}$ có tổng độ rộng không quá $m \, (U(f, P) - L(f, P))$, rồi suy ra rằng $D_{1/m}$ có độ đo không.
4. Giả sử tập các điểm gián đoạn có độ đo không. Chứng minh rằng $D_\varepsilon$ là tập đóng, và một tập đóng, bị chặn, có độ đo không thì có thể được phủ bởi hữu hạn khoảng mở với tổng độ dài nhỏ hơn một số $\eta > 0$ bất kỳ cho trước. Dùng @thm:bolzano-weierstrass.
5. Dựng một phân hoạch mà mỗi đoạn con của nó hoặc nằm trong hữu hạn khoảng đó, hoặc có dao động nhỏ hơn $2\varepsilon$, rồi kết luận bằng @thm:riemann-criterion.
:::

## Cùng trao đổi

- Ở phổ thông, tích phân của $f$ là “độ thay đổi của một nguyên hàm”. Hãy thảo luận với một bạn học xem định nghĩa của chương này thêm được gì, và cho một hàm có tích phân nhưng bạn không thể tính tích phân của nó bằng quy tắc ở phổ thông.
- Hãy giải thích cho một người bạn, với @fig:ri-refinement, vì sao một điểm mới của phân hoạch không bao giờ làm tổng trên tăng lên, và vì sao điều này làm cho mỗi tổng dưới nhỏ hơn mỗi tổng trên.
- Định nghĩa của Darboux dùng cận dưới đúng và cận trên đúng, còn định nghĩa của Riemann dùng giá trị tại các điểm đánh dấu. Hãy thảo luận xem định nghĩa nào dễ dùng hơn cho một chứng minh, định nghĩa nào dễ dùng hơn cho một máy tính, và @thm:riemann-sums-converge nói gì về sự lựa chọn này.
- Một hàm có vô hạn bước nhảy có thể khả tích, nhưng hàm Dirichlet thì không. Hãy thảo luận, với @rem:ri-lebesgue, điều gì tạo nên sự khác biệt, và liệu có thể đo kích thước của một tập bằng các khoảng hay không.
- Một dự án nhỏ: viết một chương trình tính các tổng Riemann của $\sqrt{x}$ trên $[0, 1]$ với $n$ đoạn con bằng nhau, lấy các đầu mút trái, các đầu mút phải và các trung điểm làm điểm đánh dấu, với $n = 10, 100, 1000, 10000$. Tích phân bằng $\tfrac23$, như Chương 11 chỉ ra. Vẽ sai số của mỗi tổng theo $n$ trên thang lôgarit, và so sánh các độ dốc với các độ dốc của $x^2$.
