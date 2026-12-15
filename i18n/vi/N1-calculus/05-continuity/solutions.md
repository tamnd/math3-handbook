---
title: Lời giải
source: content/N1-calculus/05-continuity/solutions.md
source_hash: "2399e2b0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cont-function-limits
1. $|(5 - 3x) - (-7)| = 3|x - 4|$, nên $\delta = \varepsilon/3$ thỏa mãn, và $\varepsilon = 0.03$ cho $\delta = 0.01$.
2. Giới hạn bên trái là $-1$, vì $|x|/x = -1$ với $x < 0$. Giới hạn bên phải là $1$. Chúng khác nhau, nên giới hạn không tồn tại (@prop:cont-two-sides).
3. $\left|\dfrac{x}{x + 3} - 1\right| = \dfrac{3}{x + 3}$ với $x > -3$. Số này nhỏ hơn $0.01$ khi $x + 3 > 300$, nên $M = 297$ thỏa mãn.
:::

::: answer chk:cont-sequential
1. Theo dãy $x_n = 1/n$, các giá trị bằng $1$, và theo dãy $y_n = -1/n$, chúng bằng $-1$. Theo @cor:cont-no-limit-test, giới hạn không tồn tại.
2. Dãy $3 + (-1)^n/n$ dần tới 3 và không bao giờ bằng 3, nên $f(3 + (-1)^n/n) \to 9$.
3. Định nghĩa chỉ xét các $x$ mà $0 < |x - a|$, nên giá trị $f(a)$ không được tham gia. Nếu bỏ điều kiện $x_n \ne a$, tiêu chuẩn sẽ sai: với $f(x) = 0$ tại $x \ne 0$ và $f(0) = 1$, giới hạn tại 0 bằng 0, nhưng dãy hằng $x_n = 0$ cho $f(x_n) = 1$. Chứng minh dùng $x_n \ne a$ để có $0 < |x_n - a|$.
:::

::: answer chk:cont-limit-algebra
1. Với $x \ne -1$, $\dfrac{x^2 + 3x + 2}{x + 1} = x + 2$, nên giới hạn bằng 1. Giới hạn thứ hai có mẫu với giới hạn $2 \ne 0$, nên quy tắc thương cho $10/2 = 5$.
2. Chia cho $x^3$: $\dfrac{2 - 1/x^2}{5 + 4/x} \to \dfrac25$. Chia cho $x^2$: $\dfrac{1/x + 1/x^2}{1 + 1/x^2} \to 0$.
3. Cho $f(x) = g(x) = 1$ với $x \ge 0$ và $-1$ với $x < 0$. Không hàm nào có giới hạn tại 0, nhưng $f(x) g(x) = 1$ với mọi $x$.
:::

::: answer chk:cont-continuity
1. $|x^2 - 9| = |x - 3|\,|x + 3|$, và $|x - 3| < 1$ cho $|x + 3| < 7$. Vậy $\delta = \min(1, 0.1/7) = 1/70$ thỏa mãn.
2. Tại mọi $a$ mà $a^2 \ne 4$, tức là $a \ne \pm 2$, theo @prop:polynomials-continuous, mệnh đề này dùng phần thương của @thm:continuity-algebra. Tại $\pm 2$, hàm không xác định.
3. Dãy $x_n = -1/n$ dần tới 0, và $H(x_n) = 0$ với mọi $n$, nên $H(x_n)$ không dần tới $H(0) = 1$.
:::

::: answer chk:cont-discontinuities
1. Với $f$, các giới hạn một phía là $-1$ và $1$: một bước nhảy bằng 2. Với $x \ne 0$, $g(x) = |x|$, nên giới hạn tại 0 bằng 0, nhưng $g(0) = 1$: một gián đoạn bỏ được.
2. Trên $[0, 2]$, hàm gián đoạn tại $\tfrac12$, $1$ và $\tfrac32$, mỗi điểm có bước nhảy bằng 1. Tại đầu mút 2, giới hạn bên trái bằng 3 và giá trị bằng 4, nên hàm cũng gián đoạn tại đó.
3. Không. Nếu giới hạn tại $a$ tồn tại thì $f(a^-) = f(a^+)$, và $f(a)$ nằm giữa chúng, nên $f(a)$ bằng giới hạn và $f$ liên tục tại $a$.
:::

::: answer chk:cont-gallery
1. $T(0.75) = T(\tfrac34) = \tfrac14$. Dạng tối giản của $\tfrac69$ là $\tfrac23$, nên $T(\tfrac69) = \tfrac13$. $\sqrt2 - 1$ là số vô tỉ, nên $T(\sqrt2 - 1) = 0$.
2. Các giá trị lớn hơn hoặc bằng $\tfrac14$ nằm tại các phân số có $q \le 4$. Gần $0.7071$, các phân số gần nhất trong số đó là $\tfrac23 \approx 0.6667$ và $\tfrac34 = 0.75$, ở các khoảng cách $0.0404$ và $0.0429$. Vậy $\delta = 0.04$ thỏa mãn.
3. Tại 0, có: $0 \le x^2 D(x) \le x^2$, và @prop:cont-squeeze cho giới hạn $0 = 0^2 D(0)$. Tại 1, không: các số hữu tỉ $x_n \to 1$ cho các giá trị $x_n^2 \to 1$, còn các số vô tỉ cho 0.
:::

## Bài tập

::: solution exr:cont-linear-limits
$|(3x - 1) - 5| = 3|x - 2|$, nên với $0 < |x - 2| < \delta = \varepsilon/3$, khoảng cách nhỏ hơn $\varepsilon$. Với $\varepsilon = 0.01$, $\delta = 0.0033$ thỏa mãn. Tương tự, $|(4 - 2x) - 6| = 2|x + 1|$, và $\delta = \varepsilon/2$ thỏa mãn, tức là $0.005$ với $\varepsilon = 0.01$.
:::

::: solution exr:cont-quadratic-limit
$|x^2 - 9| = |x - 3|\,|x + 3|$. Nếu $|x - 3| < 1$ thì $2 < x < 4$ và $|x + 3| < 7$. Cho $\varepsilon > 0$, đặt $\delta = \min(1, \varepsilon/7)$. Với $0 < |x - 3| < \delta$, ta có $|x^2 - 9| < 7\delta \le \varepsilon$. Với $\varepsilon = 0.1$, $\delta = 1/70 \approx 0.0143$. Tại $x = 3 + 1/70$, $x^2 - 9 = 6/70 + 1/4900 \approx 0.0859$, và tại $x = 3 - 1/70$, $9 - x^2 = 6/70 - 1/4900 \approx 0.0855$. Cả hai đều nhỏ hơn $0.1$.
:::

::: solution exr:cont-rational-limit
$\left|\dfrac{1}{x + 1} - \dfrac12\right| = \dfrac{|x - 1|}{2|x + 1|}$. Nếu $|x - 1| < 1$ thì $x + 1 > 1$, và biểu thức nhỏ hơn $|x - 1|/2$. Vậy $\delta = \min(1, 2\varepsilon)$ thỏa mãn. Với giới hạn thứ hai, $\dfrac{x^2 - 4}{x - 2} = x + 2$ với $x \ne 2$, và $|(x + 2) - 4| = |x - 2|$, nên $\delta = \varepsilon$ thỏa mãn.
:::

::: solution exr:cont-one-sided-compute
1. $-1$ từ bên trái và $1$ từ bên phải; không có giới hạn.
2. Tại 2: $1$ từ bên trái và $2$ từ bên phải; không có giới hạn. Tại $2.5$, hàm là hằng số 2 trên $(2, 3)$, nên cả hai giới hạn một phía đều bằng 2 và giới hạn bằng 2.
3. Với $x > 0$, hàm bằng $x + 1$, và với $x < 0$, hàm bằng $-(x + 1)$. Các giới hạn một phía là $1$ và $-1$; không có giới hạn.
4. Chỉ giới hạn bên phải có nghĩa, và nó bằng 0, vì $\sqrt{x - 1} < \varepsilon$ khi $1 \le x < 1 + \varepsilon^2$. Vì miền xác định không có điểm nào bên trái 1, @def:function-limit cũng cho $\lim_{x \to 1} \sqrt{x - 1} = 0$.
:::

::: solution exr:cont-infinity-compute
Với $x > 1$, $\left|\dfrac{3x + 2}{x - 1} - 3\right| = \dfrac{5}{x - 1}$, và số này nhỏ hơn $\varepsilon$ khi $x > 1 + 5/\varepsilon$. Vậy $M = 1 + 5/\varepsilon$ thỏa mãn, và $\varepsilon = 0.01$ cho $M = 501$. Tiếp theo, $\dfrac{x^2}{x^2 + 1} = \dfrac{1}{1 + 1/x^2} \to 1$. Cuối cùng, $\dfrac{x^3 + 1}{2x^3 - x} = \dfrac{1 + 1/x^3}{2 - 1/x^2} \to \dfrac12$ khi $x \to -\infty$.
:::

::: solution exr:cont-classify-ex
1. Tại mỗi số nguyên $n$, giới hạn bên trái bằng 1 và giới hạn bên phải bằng $0 = f(n)$: một bước nhảy bằng $-1$. Hàm liên tục tại các điểm khác.
2. Với $x \ne 3$, hàm bằng $x + 3$, có giới hạn 6 tại 3, nhưng $f(3) = 0$: một gián đoạn bỏ được.
3. Tại 1, hàm không bị chặn ở cả hai phía, nên không có giới hạn một phía nào tồn tại: một gián đoạn cốt yếu.
4. Cả hai phần đều là đa thức, và tại 1, cả hai giới hạn một phía đều bằng 1, bằng $f(1) = 1$. Vậy $f$ liên tục tại mọi điểm, không có điểm gián đoạn nào.
:::

::: solution exr:cont-one-point
Tại 0, $|f(x) - f(0)| = |f(x)| \le |x|$, nên $\delta = \varepsilon$ thỏa mãn. Cho $a \ne 0$. Theo @thm:reals-rationals-dense và @ex:cont-sequential-no-limit, có các số hữu tỉ $x_n \to a$ và các số vô tỉ $y_n \to a$. Khi đó $f(x_n) = x_n \to a$ và $f(y_n) = 0$. Vì $a \ne 0$ nên nhiều nhất một trong hai giới hạn này bằng $f(a)$, và @cor:cont-sequential cho thấy $f$ không liên tục tại $a$. Hàm $(x - 1)(x - 2) D(x)$, với $D$ là hàm Dirichlet, liên tục đúng tại 1 và 2, theo cùng lập luận.
:::

::: solution exr:cont-sequential-infinity
Giả sử $\lim_{x \to \infty} f(x) = L$, và cho $x_n \to \infty$. Cho $\varepsilon$, lấy $M$ từ định nghĩa. Vì $x_n \to \infty$ nên có một $N$ sao cho $x_n > M$ với $n \ge N$, và khi đó $|f(x_n) - L| < \varepsilon$. Ngược lại, giả sử giới hạn không phải là $L$. Khi đó với một $\varepsilon > 0$ nào đó, không có $M$ nào thỏa mãn, nói riêng $M = n$ cũng không. Vậy với mỗi $n$ có một điểm $x_n > n$ trong miền xác định với $|f(x_n) - L| \ge \varepsilon$. Khi đó $x_n \to \infty$, nhưng $f(x_n)$ không dần tới $L$. Các điểm $x_n$ được chọn trong chiều thứ hai này, mỗi $n$ một điểm.
:::

::: solution exr:cont-max-min
Với hai số $u$ và $v$, $\tfrac12(u + v + |u - v|)$ là số lớn hơn và $\tfrac12(u + v - |u - v|)$ là số nhỏ hơn. Vậy $\max(f, g) = \tfrac12\big(f + g + |f - g|\big)$. Hàm $f - g$ liên tục tại $a$ theo @thm:continuity-algebra, $|f - g|$ liên tục theo @thm:composition-continuous và @ex:cont-sqrt, và tổng liên tục theo @thm:continuity-algebra lần nữa. Lập luận tương tự đúng cho $\min(f, g) = \tfrac12\big(f + g - |f - g|\big)$.
:::

::: solution exr:cont-cancellation
1. Công thức thứ nhất trùng với $\tfrac12$ đến 6 chữ số với $k = 6$ đến $11$; với $k$ nhỏ hơn, chính giá trị chính xác đã khác $\tfrac12$ (nó bằng $0.48809$ tại $k = 1$). Tại $k = 12$ nó cho $0.500044$, tại $k = 15$ nó cho $0.444$, và với $k \ge 16$ nó cho 0.
2. Số $1 + 10^{-k}$ được làm tròn đến số `float64` gần nhất, với sai số đến khoảng $10^{-16}$. Khi đó hiệu $\sqrt{1 + x} - 1 \approx x/2$ chỉ được biết với sai số tuyệt đối khoảng $10^{-16}$, tức là sai số tương đối khoảng $10^{-16}/x$. Với $x = 10^{-12}$, sai số này là $10^{-4}$. Với $x = 10^{-16}$, tổng $1 + x$ được làm tròn thành 1, và hiệu bằng 0.
3. Với $x \ne 0$, hai công thức bằng nhau (@ex:cont-limit-algebra), và công thức thứ hai dần tới $1/(1 + 1) = \tfrac12$, vì $\sqrt{1 + x} \to 1$ theo @ex:cont-sqrt và @thm:composition-continuous. Công thức thứ hai cộng hai số dương rồi chia, nên mỗi bước có sai số tương đối nhỏ, và nó cho $0.5$ với độ chính xác đầy đủ với mọi $k$.
:::

::: solution exr:cont-lipschitz
Cho $\varepsilon > 0$, đặt $\delta = \varepsilon/K$ (với $\delta$ bất kỳ nếu $K = 0$). Với $|x - a| < \delta$, $|f(x) - f(a)| \le K|x - a| < \varepsilon$. $\delta$ không phụ thuộc vào $a$. Với $|x|$, $K = 1$ theo $\big||x| - |y|\big| \le |x - y|$. Với $\sqrt{x^2 + 1}$,
$$ \left|\sqrt{x^2 + 1} - \sqrt{y^2 + 1}\right| = \frac{|x - y|\,|x + y|}{\sqrt{x^2 + 1} + \sqrt{y^2 + 1}} \le |x - y| , $$
vì $|x + y| \le |x| + |y|$ nhỏ hơn mẫu. Vậy $K = 1$. Với $1/x$ trên $[1, \infty)$, $|1/x - 1/y| = |x - y|/(xy) \le |x - y|$, nên $K = 1$.
:::

::: solution exr:cont-limit-composition
Cho $\varepsilon > 0$. Tính liên tục của $f$ tại $b$ cho $\eta > 0$ sao cho $|f(y) - f(b)| < \varepsilon$ với $|y - b| < \eta$. Giới hạn của $g$ cho $\delta > 0$ sao cho $|g(x) - b| < \eta$ với $0 < |x - a| < \delta$. Với các $x$ như vậy, $|f(g(x)) - f(b)| < \varepsilon$. Lập luận này cũng bao gồm các điểm mà $g(x) = b$, vì tính liên tục tại $b$ bao gồm cả $y = b$. Vậy $\lim_{x \to 0} \sqrt{4 + x^2} = \sqrt4 = 2$, và $\dfrac{9x + 1}{x + 2} \to 9$ cho giới hạn $\sqrt9 = 3$. Trong @pit:cont-limit-of-composition, hàm ở ngoài không liên tục tại 0, nên kết quả không áp dụng được.
:::

::: hint exr:cont-monotone-jumps
Với phần 1, chọn các điểm $t_0 = a < c_1 < t_1 < c_2 < \dots < c_k < t_k = b$. Theo @prop:cont-monotone-one-sided, $j_i \le f(t_i) - f(t_{i-1})$, và tổng là một tổng rút gọn. Với phần 2, nếu có nhiều bước nhảy lớn hơn $1/n$ hơn thế, phần 1 sẽ sai với các bước nhảy đó. Với phần 3, các điểm gián đoạn trong $(a, b)$ là hợp theo $n$ của các tập hữu hạn, nên liệt kê được. Một khoảng mở là hợp của đếm được khoảng đóng $[a_k, b_k]$.
:::

::: hint exr:cont-additive
Với phần 1, đặt $x = y = 0$, rồi $y = -x$, rồi dùng quy nạp theo $n$. Với phần 2, viết $c = f(1) = f(q \cdot \tfrac1q) = q f(\tfrac1q)$. Với phần 3, lấy các số hữu tỉ $r_n \to x$. Khi đó $f(r_n) = c r_n \to cx$, và theo @cor:cont-sequential cũng có $f(r_n) \to f(x)$.
:::

::: hint exr:cont-jumps-at-rationals
Các tổng riêng của chuỗi không quá $\sum 2^{-n} = 1$, nên chuỗi hội tụ theo Chương 4. Với $x < y$, $f(y) - f(x)$ là tổng của $2^{-n}$ trên các $n$ mà $x \le r_n < y$. Cố định $N$. Gần một điểm $c$ có một khoảng không chứa điểm nào trong $r_1, \dots, r_N$, có thể trừ chính $c$. Trên khoảng đó, tổng trên các $n$ còn lại không quá $\sum_{n > N} 2^{-n} = 2^{-N}$.
:::

::: hint exr:cont-doubling
Áp dụng phương trình $n$ lần để được $f(x) = f(x/2^n)$, rồi cho $n \to \infty$ với @cor:cont-sequential. Không có tính liên tục thì kết quả sai: đặt $f(x) = 1$ khi $x = 2^k$ với một số nguyên $k$, và $f(x) = 0$ trong các trường hợp còn lại.
:::

::: hint exr:cont-thomae-volterra
Ở phần 3, mỗi $G_n$ chứa mọi số hữu tỉ, và phần 2 cho thấy nó chứa một khoảng mở quanh mỗi số hữu tỉ. Dựng $I_n$ bên trong $I_{n-1}$: phần trong của $I_{n-1}$ chứa một số hữu tỉ, nên nó chứa một khoảng mở nằm trong $G_n$, và trong khoảng mở đó có một khoảng đóng không chứa $r_n$. Một điểm thuộc mọi $I_n$ là tốt với mọi $n$, nên $f$ liên tục tại đó, nhưng nó không phải là $r_n$ nào, nên nó là số vô tỉ.
:::
