---
title: Lời giải
source: content/N1-calculus/06-intervals/solutions.md
source_hash: "9da91c5e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:int-ivt
1. Đặt $f(x) = x^3 + 2x - 5$. Khi đó $f(1) = -2 < 0 < 7 = f(2)$, và $f$ liên tục, nên @thm:intermediate-value cho một nghiệm trong $[1, 2]$. Tiếp theo, $f(1.5) = 1.375 > 0$ cho $[1, 1.5]$, và $f(1.25) = -0.546875 < 0$ cho $[1.25, 1.5]$.
2. Ta cần $4/2^n \le 10^{-3}$, tức là $2^n \ge 4000$. Vì $2^{11} = 2048$ và $2^{12} = 4096$, đáp số là $n = 12$.
3. Không. Miền $[-1, 1] \setminus \{0\}$ không phải là một khoảng, và $1/x$ không liên tục trên $[-1, 1]$; hàm này thậm chí không xác định tại 0.
:::

::: answer chk:int-roots-fixed-points
1. Các hệ số khác hệ số cao nhất là $0, 4, -2$, nên $S = 6$ và $M = 12$. Khi đó $p(12) = 1774 > 0$ và $p(-12) = -1778 < 0$.
2. Ánh xạ biến $[0, 1]$ vào $[0, 1]$ và liên tục, nên @prop:fixed-point-interval áp dụng được. Với $g(x) = 1 - x^3 - x$: $g(0.5) = 0.375 > 0$ và $g(0.75) = -0.171875 < 0$, nên điểm bất động nằm trong $[0.5, 0.75]$.
3. Ánh xạ không biến $[0, 1]$ vào $[0, 1]$: $f(1) = 2$. Mệnh đề cho một điều kiện đủ; một ánh xạ không thỏa mãn điều kiện đó vẫn có thể có điểm bất động.
:::

::: answer chk:int-evt
1. Các giá trị $x^2$ với $x \in (-1, 2]$ nằm trong $[0, 4]$; giá trị lớn nhất 4 đạt tại $x = 2$, và giá trị nhỏ nhất 0 đạt tại $x = 0$. Cả hai đều tồn tại, mặc dù định lý không áp dụng được, vì khoảng này không đóng.
2. $f(x) = \min(1, |4x - 2|)$ có giá trị nhỏ nhất 0 tại $\tfrac12$ và giá trị lớn nhất 1 tại mỗi $x \ge \tfrac34$. Hàm $f(x) = x$ không đạt giá trị nào trong hai giá trị đó.
3. Ở bước $f(x_{n_k}) \to f(c)$, theo @cor:cont-sequential. Với hàm ở @fig:int-evt-failures (c), các điểm $x_n$ dần tới $c = 1$, nhưng $f(x_n) \to 1 \ne 0 = f(1)$.
:::

::: answer chk:int-uniform
1. Với $x, y \in [-1, 1]$, $|x^3 - y^3| = |x - y|\,|x^2 + xy + y^2| \le 3|x - y|$. Vậy $\delta = 0.03/3 = 0.01$ dùng được.
2. Lấy $x_n = n + 1/n$ và $y_n = n$. Khi đó $x_n - y_n \to 0$, và $x_n^3 - y_n^3 = 3n + 3/n + 1/n^3 \ge 3$.
3. Có, theo @thm:heine-cantor. Tính trực tiếp: $|1/x - 1/y| = |x - y|/(xy) \le 10^4 |x - y|$ với $x, y \in [0.01, 1]$, nên $\delta = 10^{-4}$ dùng được cho $\varepsilon = 1$.
:::

::: answer chk:int-inverse
1. Với $x < y$, ta có $x^3 < y^3$ và $x < y$, nên $f(x) < f(y)$. Ảnh là một khoảng theo @cor:int-image-interval. Nó không bị chặn trên, vì $f(n) \ge n$, và không bị chặn dưới, vì $f(-n) \le -n$, nên nó là $\mathbb{R}$. Hàm ngược liên tục theo @thm:continuous-inverse.
2. $f(1) = 2$ và $f(2) = 10$, nên $f^{-1}(2) = 1$ và $f^{-1}(10) = 2$.
3. $f(x) = x$ khi $x < \tfrac12$ và $f(x) = x + 1$ khi $x \ge \tfrac12$. Ảnh $[0, \tfrac12) \cup [\tfrac32, 2]$ của nó không phải là một khoảng.
:::

## Bài tập

::: solution exr:int-roots-intervals
1. $f(x) = x^3 + x - 1$ có $f(0) = -1$ và $f(1) = 1$. Tiếp theo, $f(0.5) = -0.375$ và $f(0.75) = 0.171875$, nên có một nghiệm nằm trong $[0.5, 0.75]$.
2. $g(x) = x^4 - x - 1$ có $g(1) = -1$ và $g(2) = 13$.
3. $h(x) = x^2 - \sqrt{x + 1}$ liên tục trên $[1, 2]$ theo @thm:composition-continuous, với $h(1) = 1 - \sqrt2 < 0$ và $h(2) = 4 - \sqrt3 > 0$.

Trong mỗi trường hợp, @thm:intermediate-value cho nghiệm.
:::

::: solution exr:int-bisection-steps
1. Ta cần $2^{-n} \le 10^{-6}$, tức là $2^n \ge 10^6$. Vì $2^{19} = 524288$ và $2^{20} = 1048576$, đáp số là 20. Với $10^{-12}$, đáp số là 40, vì $2^{39} \approx 5.5 \times 10^{11}$ và $2^{40} \approx 1.1 \times 10^{12}$.
2. $1.5^2 = 2.25 < 3$ cho $[1.5, 2]$; $1.75^2 = 3.0625 > 3$ cho $[1.5, 1.75]$; $1.625^2 = 2.640625 < 3$ cho $[1.625, 1.75]$; $1.6875^2 = 2.84765625 < 3$ cho $[1.6875, 1.75]$. Các khoảng tiến dần tới $\sqrt3 = 1.7320\dots$.
:::

::: solution exr:int-fixed-check
1. Với $0 \le x \le 1$, các giá trị nằm trong $[\tfrac14, \tfrac34]$, nên mệnh đề áp dụng được. Phương trình $x^2/2 - x + \tfrac14 = 0$ có các nghiệm $1 \pm 1/\sqrt2$, và chỉ có $1 - 1/\sqrt2 \approx 0.293$ nằm trong $[0, 1]$.
2. Mệnh đề áp dụng được. Điểm bất động duy nhất là $\tfrac12$.
3. Mệnh đề không áp dụng được, vì $f(1) = \tfrac32$. Không có điểm bất động: $x^2 - x + \tfrac12 = (x - \tfrac12)^2 + \tfrac14 > 0$.
4. Mệnh đề áp dụng được. Các điểm bất động là 0 và 1, các nghiệm của $\sqrt x = x$.
:::

::: solution exr:int-evt-which
1. Giá trị lớn nhất 1 đạt tại 0, và giá trị nhỏ nhất $-1$ đạt tại $-2$. Định lý áp dụng được.
2. Vì $1 + x^2 \ge 2x$, các giá trị không vượt quá $\tfrac12$, và đây là giá trị tại 1: giá trị lớn nhất. Các giá trị không nhỏ hơn 0, và đây là giá trị tại 0: giá trị nhỏ nhất. Cả hai đều tồn tại, mặc dù khoảng này không bị chặn.
3. Giá trị nhỏ nhất 0 đạt tại 0, 1 và 2. Các giá trị tiến tới 1 từ phía dưới khi gần 1 và gần 2, và chúng không bao giờ đạt tới 1, nên không có giá trị lớn nhất. Hàm không liên tục tại 1 và tại 2.
4. Giá trị lớn nhất 1 đạt tại 1. Các giá trị $1/x$ dương và tiến về 0, nên không có giá trị nhỏ nhất. Khoảng này không bị chặn.
:::

::: solution exr:int-odd-degree-bound
Chia cho 2: $x^3 - 3.5x + 15$. Khi đó $S = 0 + 3.5 + 15 = 18.5$ và $M = 37$. Ta được $p(37) = 101077 > 0$ và $p(-37) = -101017 < 0$. Vì $p(-3) = -3$ và $p(-2) = 28$, có một nghiệm nằm trong $(-3, -2)$. Với $x^2 + 1$, chặn cho $x^2(1 + r(x)) > 0$ với $|x| \ge M$ ở cả hai phía, vì $(-M)^2 > 0$. Không có lần đổi dấu nào.
:::

::: solution exr:int-onto-coincidence
Vì $g$ là toàn ánh, có $s, t \in [0, 1]$ với $g(s) = 0$ và $g(t) = 1$. Đặt $h = f - g$, đây là một hàm liên tục. Khi đó $h(s) = f(s) \ge 0$ và $h(t) = f(t) - 1 \le 0$. @thm:intermediate-value áp dụng trên khoảng giữa $s$ và $t$ cho một $c$ với $h(c) = 0$. Khi $g$ không là toàn ánh, kết luận có thể sai: $f(x) = 0$ và $g(x) = \tfrac12$ không bao giờ bằng nhau.
:::

::: solution exr:int-sqrt-uniform
1. Cho $x \ge y \ge 0$. Bình phương lên cho thấy $\sqrt y + \sqrt{x - y} \ge \sqrt x$: bình phương của vế trái là $y + 2\sqrt{y(x - y)} + x - y \ge x$. Vậy $\sqrt x - \sqrt y \le \sqrt{x - y}$, và $\sqrt x - \sqrt y \ge 0$.
2. Nếu $|x - y| < \varepsilon^2$ thì $|\sqrt x - \sqrt y| \le \sqrt{|x - y|} < \varepsilon$.
3. Lấy $y = 0$ và $x = 1/n^2$. Khi đó $|\sqrt x - \sqrt y| = 1/n$ và $K|x - y| = K/n^2$. Bất đẳng thức $1/n \le K/n^2$ sai khi $n > K$.
:::

::: solution exr:int-bisection-cubic
1. Ta cần $2^{-n} \le 10^{-10}$. Vì $2^{33} \approx 8.6 \times 10^9$ và $2^{34} \approx 1.7 \times 10^{10}$, dự đoán là 34 bước, và `FindRoot` báo 34 bước.
2. Khoảng cuối cùng là $[1.324717957235\dots, 1.324717957293\dots]$, có độ dài $2^{-34} \approx 5.8 \times 10^{-11}$. Trung điểm $1.3247179572645$ cách một nghiệm không quá $2^{-35} \approx 2.9 \times 10^{-11}$. Nghiệm là $1.3247179572447\dots$.
3. Với $0 \le x < 1$, ta có $x^3 \le x$, nên $f(x) \le -1$. Với $-1 \le x < 0$, $x^3 - x = |x|(1 - x^2) < 1$, vì cả hai thừa số đều không vượt quá 1 và chúng không cùng bằng 1. Với $x < -1$, $x^3 - x = x(x^2 - 1) < 0$. Vậy $f(x) < 0$ với $x < 1$. Với $1 \le y < x$, $f(x) - f(y) = (x - y)(x^2 + xy + y^2 - 1) > 0$, vì $x^2 + xy + y^2 \ge 3$. Vậy $f$ có nhiều nhất một nghiệm trong $[1, \infty)$ và không có nghiệm nào nhỏ hơn 1.
4. Hai đầu mút phải cách nhau không quá $10^{-17}$, nhưng hai số `float64` khác nhau trong $[1, 2]$ cách nhau ít nhất $2^{-52}$. Chương trình dừng tại hai số liền kề, theo quy tắc dừng thứ hai.
:::

::: solution exr:int-uniform-sequences
1. Liên tục đều: $|x^3 - y^3| = |x - y|\,|x^2 + xy + y^2| \le 12|x - y|$ trên $[-2, 2]$, nên $\delta = \varepsilon/12$.
2. Không liên tục đều: $x_n = 1/n$ và $y_n = 1/(n + 1)$ cho $|f(x_n) - f(y_n)| = 2n + 1 \ge 3$.
3. Liên tục đều: $\left|\dfrac{x}{1 + x} - \dfrac{y}{1 + y}\right| = \dfrac{|x - y|}{(1 + x)(1 + y)} \le |x - y|$, nên $\delta = \varepsilon$.
4. Liên tục đều: hiệu bằng $\dfrac{|x - y|\,|x + y|}{(1 + x^2)(1 + y^2)}$, và $|x| \le \tfrac12(1 + x^2)$ cho $|x + y| \le (1 + x^2)(1 + y^2)$. Vậy $\delta = \varepsilon$ dùng được.
:::

::: solution exr:int-images
1. $f(x) = \min(1, |4x - 1|)$ liên tục trên $(0, 1)$, với $f(\tfrac14) = 0$ và $f(x) = 1$ khi $x \ge \tfrac12$; các giá trị của nó nằm trong $[0, 1]$, nên theo @cor:int-image-interval ảnh là $[0, 1]$. Hàm $4x(1 - x)$ có các giá trị trong $(0, 1]$, có giá trị 1 tại $\tfrac12$, và có các giá trị gần 0 khi $x$ gần 0; theo @cor:int-image-interval ảnh là $(0, 1]$.
2. $f(x) = \dfrac{2x - 1}{x(1 - x)}$. Hàm này liên tục trên $(0, 1)$. Nó dần tới $-\infty$ khi $x \to 0^+$ và dần tới $\infty$ khi $x \to 1^-$, nên ảnh là một khoảng không bị chặn ở cả hai phía, tức là $\mathbb{R}$.
3. Theo @cor:int-image-closed, ảnh của $[0, 1]$ là một khoảng đóng và bị chặn $[m, M]$. Cả $(0, 1)$ và $\mathbb{R}$ đều không có dạng này.
:::

::: solution exr:int-uniform-pieces
1. Cho $\varepsilon > 0$, và cho $\delta_1$ và $\delta_2$ dùng được cho $\varepsilon/2$ trên $[a, b]$ và trên $[b, c]$. Đặt $\delta = \min(\delta_1, \delta_2)$, và cho $|x - y| < \delta$ với $x < y$. Nếu cả hai điểm nằm trong cùng một mảnh, chặn là hiển nhiên. Nếu $x \le b \le y$ thì $|x - b| < \delta$ và $|b - y| < \delta$, nên $|f(x) - f(y)| \le |f(x) - f(b)| + |f(b) - f(y)| < \varepsilon$.
2. Theo @thm:heine-cantor, $f$ liên tục đều trên $[0, 1]$. Lập luận của phần 1 dùng được cho $[0, 1]$ và $[1, \infty)$ theo cùng cách.
3. $\sqrt x$ liên tục trên $[0, \infty)$. Trên $[1, \infty)$, $|\sqrt x - \sqrt y| = |x - y|/(\sqrt x + \sqrt y) \le \tfrac12|x - y|$, nên hàm liên tục đều ở đó. Phần 2 cho kết quả.
:::

::: hint exr:int-injective-path
Với phần 1, hai đối số của $f$ là các điểm của $I$, vì $I$ là một khoảng, và hiệu của chúng là $(1 - t)(x' - x) + t(y' - y) > 0$. Vậy chúng khác nhau, và tính đơn ánh cho $g(t) \ne 0$. Với phần 2, nếu $g(0)$ và $g(1)$ trái dấu thì @thm:intermediate-value sẽ cho một nghiệm của $g$. Với phần 3, cố định một cặp $x < x'$; khi đó mọi cặp đều cho cùng một dấu của $f(y') - f(y)$.
:::

::: hint exr:int-exactly-twice
Giả sử $f$ nhận mỗi giá trị đúng hai lần. Lấy $a < b$ với $f(a) = f(b) = y$. Khi đó $f(x) \ne y$ trên $(a, b)$, nên $f - y$ có một dấu không đổi ở đó; thay $f$ bởi $-f$ vẫn giữ nguyên giả thiết, nên ta có thể giả sử $f > y$. Theo @thm:extreme-value, $f$ đạt giá trị lớn nhất $M > y$ trên $[a, b]$. Nếu $M$ đạt hai lần trong $(a, b)$, tại $c_1 < c_2$, thì các giá trị nhỏ hơn $M$ một chút được nhận trong $(a, c_1)$, $(c_1, c_2)$ và $(c_2, b)$. Nếu $M$ đạt một lần trong $[a, b]$, tại $c$, thì nó được đạt thêm một lần tại một điểm $d$ nằm ngoài $[a, b]$, chẳng hạn $d > b$. Khi đó các giá trị nhỏ hơn $M$ một chút được nhận trong $(a, c)$, $(c, b)$ và $(b, d)$. Cả hai trường hợp đều cho một giá trị được nhận ba lần. Với ba lần, một hàm zíc zắc dùng được: một hàm liên tục, tuyến tính trên mỗi khoảng $[k, k + 1]$, với các giá trị thích hợp tại các số nguyên.
:::

::: hint exr:int-periodic
Mỗi giá trị của $f$ là một giá trị trên $[0, 1]$, vì $f(x) = f(x - \lfloor x \rfloor)$. Áp dụng @thm:extreme-value trên $[0, 1]$. Với tính liên tục đều, dùng @thm:heine-cantor trên $[0, 2]$ với một $\delta \le 1$. Nếu $|x - y| < \delta$, tịnh tiến cả hai điểm bởi cùng một số nguyên sao cho điểm nhỏ hơn nằm trong $[0, 1]$; khi đó cả hai điểm nằm trong $[0, 2]$.
:::

::: hint exr:int-monotone-ivp
Theo @prop:cont-monotone-one-sided, $f$ có giới hạn một phía tại mỗi điểm $c$, với $f(c^-) \le f(c) \le f(c^+)$. Nếu $f(c^-) < f(c^+)$ thì không có giá trị nào của $f$ nằm trong các khoảng mở $(f(c^-), f(c))$ và $(f(c), f(c^+))$, nhưng một trong hai khoảng đó khác rỗng và nằm giữa hai giá trị của $f$. Tại một đầu mút của $I$, chỉ dùng một phía. Với phần thứ hai, $f^{-1}$ tăng, và ảnh của nó là khoảng $I$.
:::

::: hint exr:int-uc-extension
Với phần 1, lấy $\delta$ ứng với $\varepsilon$; vì $(x_n)$ là một dãy Cauchy nên $|x_m - x_n| < \delta$ khi $m, n$ đủ lớn. Với phần 2, ghép hai dãy thành một dãy bằng cách lấy xen kẽ các số hạng của chúng; dãy ghép dần tới $a$, nên dãy giá trị của nó hội tụ, và hai giới hạn bằng nhau. Sau đó dùng @thm:sequential-criterion. Với phần 3, một chiều là phần 2 áp dụng ở cả hai đầu mút, và chiều kia là @thm:heine-cantor trên $[a, b]$. Hàm $1/x$ không có giới hạn hữu hạn tại $0^+$.
:::

::: hint exr:int-universal-chord
Với phần 1, đặt $g(x) = f(x + \tfrac1n) - f(x)$ trên $[0, 1 - \tfrac1n]$. Tổng $g(0) + g(\tfrac1n) + \dots + g(\tfrac{n-1}{n})$ rút gọn thành $f(1) - f(0) = 0$. Vậy hoặc có một số hạng bằng 0, hoặc có hai số hạng trái dấu, và @thm:intermediate-value áp dụng được giữa chúng. Với phần 2, $\sin^2$ có chu kỳ $\pi$, nên $\sin^2(\pi(x + h)/h) = \sin^2(\pi x/h)$, và $f(x + h) - f(x) = -h \sin^2(\pi/h)$. Số này khác 0, vì $1/h$ không phải là số nguyên. Kết quả này là của Paul Lévy [@levy1934]; xem thêm [@boas1996].
:::
