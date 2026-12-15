---
title: Lời giải
source: content/N1-calculus/10-riemann-integral/solutions.md
source_hash: "f2be6317"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ri-area
1. $L_5 = \frac{4 \cdot 5 \cdot 9}{6 \cdot 125} = \frac{6}{25} = 0.24$ và $U_5 = \frac{5 \cdot 6 \cdot 11}{6 \cdot 125} = \frac{11}{25} = 0.44$. Hiệu của chúng là $\frac{5}{25} = \frac15$.
2. Hàm $1 - x^2$ giảm trên $[0, 1]$, nên đầu mút phải của mỗi đoạn con cho hình chữ nhật trong và đầu mút trái cho hình chữ nhật ngoài. Diện tích trong là $\frac1n \sum_{k=1}^{n} \big(1 - (\tfrac kn)^2\big) = 1 - U_n$, và diện tích ngoài là $1 - L_n$.
3. Nếu $A \ne \tfrac13$, thì $|A - \tfrac13| > 0$, và theo @cor:reals-one-over-n có một $n$ với $\frac1n < |A - \tfrac13|$. Điều này mâu thuẫn với $|A - \tfrac13| \le \frac1n$. Vậy bất đẳng thức đúng với mọi $n$ buộc $A = \tfrac13$.
:::

::: answer chk:ri-darboux
1. Hàm giảm. Trên $[0, \tfrac12]$, $m_1 = 2.5$ và $M_1 = 3$; trên $[\tfrac12, 2]$, $m_2 = 1$ và $M_2 = 2.5$. Vậy $L(f, P) = 1.25 + 1.5 = 2.75$ và $U(f, P) = 1.5 + 3.75 = 5.25$.
2. Bây giờ các đoạn con là $[0, \tfrac12]$, $[\tfrac12, 1]$ và $[1, 2]$, nên $L = 1.25 + 1 + 1 = 3.25$ và $U = 1.5 + 1.25 + 2 = 4.75$. Quả thật $2.75 \le 3.25 \le 4.75 \le 5.25$.
3. $P \cup Q = \{0, \tfrac13, \tfrac12, 1\}$.
:::

::: answer chk:ri-definition
1. Trên một đoạn con nào đó của mỗi phân hoạch, hàm không có cận trên đúng hoặc không có cận dưới đúng trong $\mathbb{R}$, nên tổng dưới hoặc tổng trên không xác định. Định nghĩa đòi hỏi một hàm bị chặn.
2. Tích phân nằm trong $[L(f, P), U(f, P)]$, nên $2.37 \le \int_a^b f < 2.38$.
3. Với $n$ đoạn con bằng nhau, $L_n = \frac1n \sum_{k=0}^{n-1} \frac kn = \frac{n - 1}{2n}$ và $U_n = \frac{n + 1}{2n}$. Độ chênh là $\frac1n \to 0$, và cả hai tổng đều dần tới $\tfrac12$. Vậy $\int_0^1 x \, dx = \tfrac12$.
:::

::: answer chk:ri-integrable-classes
1. Hàm $\sqrt x$ tăng, nên độ chênh là $\frac{(f(4) - f(0))(4 - 0)}{n} = \frac8n$. Độ chênh nhỏ hơn $10^{-3}$ khi $n > 8000$.
2. Với $x, y \in [-1, 1]$, $|x^3 - y^3| = |x - y| \, |x^2 + xy + y^2| \le 3|x - y|$. Chứng minh đòi hỏi $|f(x) - f(y)| < \varepsilon/(b - a) = 0.1/2 = 0.05$, nên $\delta = 0.05/3 = \tfrac1{60}$ dùng được.
3. Với $x \in (\tfrac{1}{n + 1}, \tfrac1n]$, $f(x) = \tfrac1n \le \tfrac{2}{n + 1} < 2x$. Vậy $0 \le f(x) < 2x$ với $x > 0$, và $f(x) \to 0 = f(0)$ khi $x \to 0^+$: $f$ liên tục tại 0. Hàm khả tích theo @thm:monotone-integrable.
:::

::: answer chk:ri-properties
1. $\int_0^1 (x^2 - 2x + 1) \, dx = \tfrac13 - 2 \cdot \tfrac12 + 1 = \tfrac13$.
2. Trên $[0, 1]$, $x(1 - x) = \tfrac14 - (x - \tfrac12)^2 \le \tfrac14$, nên $0 \le x^2(1 - x)^2 \le \tfrac1{16}$. Quy tắc thứ tự với hằng số $\tfrac1{16}$ cho chặn cần tìm.
3. $\int_2^5 f - \int_3^5 f = \int_2^5 f + \int_5^3 f = \int_2^3 f$.
:::

::: answer chk:ri-mean-value
1. Theo @exr:ri-integral-x, $\int_a^b x \, dx = (b^2 - a^2)/2$, nên $\mu = (a + b)/2$, và $c = (a + b)/2$, là trung điểm.
2. $\int_{-1}^1 x^2 \, dx = \tfrac23$, nên $\mu = \tfrac13$, và $c^2 = \tfrac13$ cho $c = \pm 1/\sqrt3$.
3. Hàm trọng $g(x) = x$ liên tục và không âm trên $[0, 1]$, và $\int_0^1 x \, dx = \tfrac12$. @prop:ri-weighted-mean-value cho $\int_0^1 x f(x) \, dx = f(c) \cdot \tfrac12$.
:::

::: answer chk:ri-riemann-sums
1. Các điểm đánh dấu là $\tfrac14$, $\tfrac34$ và $\tfrac32$, với các độ rộng $\tfrac12$, $\tfrac12$ và 1. Tổng là $\tfrac1{16} \cdot \tfrac12 + \tfrac9{16} \cdot \tfrac12 + \tfrac94 \cdot 1 = \tfrac{41}{16} = 2.5625$. Tích phân bằng $\tfrac83 \approx 2.667$.
2. Các độ rộng là $0.1$, $0.4$, $0.1$ và $0.4$, nên đường kính là $0.4$. Phân hoạch mịn hơn $\{0, 0.1, 0.3, 0.5, 0.6, 0.8, 1\}$ có đường kính $0.2$.
3. $\frac{n + k}{n^2} = \frac1n \big( 1 + \frac kn \big)$, một tổng Riemann của $1 + x$ trên $[0, 1]$. Giới hạn là $\int_0^1 (1 + x) \, dx = 1 + \tfrac12 = \tfrac32$.
:::

::: answer chk:ri-not-integrable
1. Mỗi đoạn con chứa điểm vô tỉ, nên $m_k = 0$ và $L(f, P) = 0$ với mọi $P$. Các điểm hữu tỉ trù mật, nên $M_k = x_k$, đầu mút phải, và $U(f, P_n) = \frac1n \sum_{k=1}^{n} \frac kn = \frac{n + 1}{2n}$. Với mọi $P$, $U(f, P)$ là tổng trên của $x$, và tổng này không nhỏ hơn $\tfrac12$. Vậy $U(f) \ge \tfrac12 > 0 = L(f)$, và $f$ không khả tích.
2. Phủ $\tfrac1n$ bởi một khoảng mở có độ dài $\varepsilon/2^{n+1}$. Tổng các độ dài bằng $\varepsilon/2 < \varepsilon$.
3. Hàm gián đoạn tại mỗi điểm $\tfrac1n$ và tại 0, và liên tục tại các điểm khác. Tập này đếm được, nên nó có độ đo không, và hàm khả tích.
:::

## Bài tập

::: solution exr:ri-sums-by-hand
1. Hàm tăng, nên $m_k$ và $M_k$ là các giá trị tại hai đầu mút. $L(f, P) = 1 \cdot \tfrac12 + 2 \cdot \tfrac12 + 3 \cdot 1 = 4.5$ và $U(f, P) = 2 \cdot \tfrac12 + 3 \cdot \tfrac12 + 5 \cdot 1 = 7.5$.
2. Đoạn con $[0, \tfrac12]$ tách thành hai đoạn con có độ rộng $\tfrac14$. Số hạng dưới $0.5$ của nó trở thành $1 \cdot \tfrac14 + 1.5 \cdot \tfrac14 = 0.625$, và số hạng trên $1$ của nó trở thành $1.5 \cdot \tfrac14 + 2 \cdot \tfrac14 = 0.875$. Vậy $L = 4.625$ và $U = 7.375$: cả hai tổng đều thay đổi, mỗi tổng $0.125$. Tích phân bằng 6.
3. Trên bốn đoạn con, $(m_k, M_k)$ lần lượt là $(\tfrac14, 1)$, $(0, \tfrac14)$, $(0, \tfrac14)$ và $(\tfrac14, 1)$, và mỗi độ rộng bằng $\tfrac12$. Vậy $L = \tfrac12 \cdot \tfrac12 = \tfrac14$ và $U = \tfrac12 \cdot \tfrac52 = \tfrac54$.
:::

::: solution exr:ri-integral-x
1. Với $n$ đoạn con bằng nhau của $[0, b]$, hàm tăng $x$ có $L_n = \frac bn \sum_{k=0}^{n-1} \frac{kb}{n} = \frac{b^2 (n - 1)}{2n}$ và $U_n = \frac{b^2(n + 1)}{2n}$. Độ chênh $b^2/n$ dần tới 0, và cả hai tổng đều dần tới $b^2/2$. Với $x^2$, các tổng của @ex:ri-squares được nhân thêm thừa số $b^3$: $L_n = b^3 \frac{(n - 1)(2n - 1)}{6n^2}$ và $U_n = b^3 \frac{(n + 1)(2n + 1)}{6n^2}$, với độ chênh $b^3/n$ và giới hạn $b^3/3$.
2. Trên $[-c, 0]$, hàm $x^2$ giảm, và tổng dưới của nó với $n$ đoạn con bằng nhau là $\frac cn \sum_{k=0}^{n-1} (\frac{kc}{n})^2$, chính là tổng dưới của $x^2$ trên $[0, c]$; tương tự, các tổng trên cũng bằng nhau. Vậy tích phân bằng $c^3/3$. Hàm $x$ tăng trên $[-c, 0]$, với $L_n = \frac cn \sum_{k=1}^{n} (-\frac{kc}{n}) = -\frac{c^2(n + 1)}{2n}$ và $U_n = -\frac{c^2(n - 1)}{2n}$, nên tích phân bằng $-c^2/2$.
3. Với mọi số thực $a$, $\int_0^a x^2 \, dx = a^3/3$: với $a > 0$ theo phần 1, với $a = 0$ theo quy ước, và với $a < 0$ vì $\int_0^a x^2 \, dx = -\int_a^0 x^2 \, dx = -|a|^3/3 = a^3/3$. Tương tự, $\int_0^a x \, dx = a^2/2$. Theo @eq:ri-additivity-any-order, $\int_a^b = \int_a^0 + \int_0^b = \int_0^b - \int_0^a$, và từ đó ta có cả hai công thức.
:::

::: solution exr:ri-bounds
1. Trên $[0, 1]$, $1 \le 1 + x^3 \le 2$, nên $1 \le \sqrt{1 + x^3} \le \sqrt2$. Hàm liên tục, nên nó khả tích, và @eq:ri-integral-bounds cho các chặn. Hàm tăng, nên với $\{0, \tfrac12, 1\}$, tổng dưới là $\tfrac12 (1 + \sqrt{9/8}) \approx 1.0303$ và tổng trên là $\tfrac12 (\sqrt{9/8} + \sqrt2) \approx 1.2374$. Tích phân nằm trong $[1.030, 1.238]$.
2. Trên $[0, 1]$, $1 \le 1 + x \le 2$, nên $\tfrac12 x^2 \le \frac{x^2}{1 + x} \le x^2$. Quy tắc thứ tự và @ex:ri-x-squared cho $\tfrac16 \le \int_0^1 \frac{x^2}{1 + x} \, dx \le \tfrac13$.
:::

::: solution exr:ri-mean-values
1. $\int_0^3 x^2 \, dx = 9$, nên $\mu = 3$. Phương trình $c^2 = 3$ có một nghiệm trong $[0, 3]$, là $c = \sqrt3$.
2. $\int_0^2 (2x + 1) \, dx = 4 + 2 = 6$, nên $\mu = 3$, và $2c + 1 = 3$ cho $c = 1$.
3. $\int_{-1}^2 x^2 \, dx = \frac{8 + 1}{3} = 3$, nên $\mu = 1$, và $c^2 = 1$ cho $c = -1$ và $c = 1$, cả hai đều thuộc $[-1, 2]$.
:::

::: solution exr:ri-change-one-point
Đặt $h = g - f$; hàm này bằng 0 trừ tại các điểm $p_1, \dots, p_m$. Gọi $B$ là một chặn của $|h|$. Cho $\eta > 0$, và cho $P$ là một phân hoạch với $\operatorname{mesh}(P) < \eta$. Mỗi $p_j$ nằm trong nhiều nhất hai đoạn con, nên có nhiều nhất $2m$ đoạn con chứa một trong các điểm đó. Trên các đoạn con còn lại, $h = 0$, nên $m_k = M_k = 0$. Trên mỗi đoạn con trong nhiều nhất $2m$ đoạn con kia, $-B \le m_k \le M_k \le B$. Do đó $U(h, P) \le 2mB\eta$ và $L(h, P) \ge -2mB\eta$. Theo @thm:riemann-criterion, $h$ khả tích, và tích phân của nó nằm trong $[-2mB\eta, 2mB\eta]$ với mọi $\eta > 0$, nên nó bằng 0. Theo tính tuyến tính, $g = f + h$ khả tích với $\int g = \int f + 0$.
:::

::: solution exr:ri-step-functions
Trên đoạn con $[x_{k-1}, x_k]$, hàm $s$ khác hằng số $c_k$ nhiều nhất là tại hai đầu mút. Theo @ex:ri-constant, hàm hằng khả tích với tích phân $c_k (x_k - x_{k-1})$, nên theo @exr:ri-change-one-point, $s$ khả tích trên đoạn con đó với cùng tích phân. Áp dụng tính cộng tính (phần 2 của @thm:integral-properties) $n - 1$ lần, ta được $s$ khả tích trên $[a, b]$ và tích phân của nó bằng tổng các tích phân trên các đoạn con.
:::

::: solution exr:ri-abs-integral
1. Hàm $|f|$ khả tích theo phần 4 của @thm:integral-properties. Vì $-|f| \le f \le |f|$, quy tắc thứ tự và tính tuyến tính cho $-\int |f| \le \int f \le \int |f|$, tức là $|\int f| \le \int |f|$.
2. $|f| \le B$, nên $\int |f| \le B(b - a)$ theo quy tắc thứ tự và @ex:ri-constant. Kết hợp với phần 1.
3. $|2D - 1| = 1$ tại mọi điểm, một hằng số, nên nó khả tích. Nếu $2D - 1$ khả tích, thì theo tính tuyến tính, $D = \frac12 \big( (2D - 1) + 1 \big)$ cũng khả tích, mâu thuẫn với @prop:ri-dirichlet.
:::

::: solution exr:ri-odd-even
1. Theo tính cộng tính, $f$ khả tích trên $[0, c]$ và trên $[-c, 0]$. Gọi $S_n$ là tổng Riemann của $f$ trên $[0, c]$ với $n$ đoạn con bằng nhau và các đầu mút phải $t_k = kc/n$ làm điểm đánh dấu. Phân hoạch đối xứng của $[-c, 0]$, với các điểm $-kc/n$, có các điểm đánh dấu $-t_k$, mỗi đoạn con một điểm, và tổng Riemann của nó là $\sum f(-t_k) \frac cn = -S_n$. Cả hai đường kính đều dần tới 0, nên theo @cor:ri-riemann-sequence, $\int_{-c}^0 f = \lim (-S_n) = -\int_0^c f$. Tính cộng tính cho $\int_{-c}^c f = 0$.
2. Tương tự, tổng đối xứng bằng $S_n$, nên $\int_{-c}^0 f = \int_0^c f$, và tổng cộng là $2 \int_0^c f$.
3. Đa thức $x^5 - 3x^3$ là hàm lẻ và liên tục, nên tích phân của nó bằng 0. Hàm $x^2$ là hàm chẵn, nên tích phân của nó bằng $2 \cdot \tfrac83 = \tfrac{16}{3}$. Đáp số là $\tfrac{16}{3}$.
:::

::: solution exr:ri-sums-compute
1. Với $n = 10$: $L = 0.2025$ và $U = 0.3025$. Với $n = 100$: $L = 0.245025$ và $U = 0.255025$. Với $n = 1000$: $L = 0.24950025$ và $U = 0.25050025$.
2. $L_n = \frac1n \sum_{k=0}^{n-1} \frac{k^3}{n^3} = \frac{1}{n^4} \Big( \frac{(n - 1)n}{2} \Big)^2 = \frac{(n - 1)^2}{4n^2}$, và tương tự $U_n = \frac{(n + 1)^2}{4n^2}$.
3. $U_n - L_n = \frac{(n + 1)^2 - (n - 1)^2}{4n^2} = \frac1n$, và cả hai tổng đều dần tới $\tfrac14$. Theo @cor:ri-sequence-of-partitions, tích phân bằng $\tfrac14$. Độ chênh nhỏ hơn $10^{-6}$ khi $n > 10^6$, nên $n$ nhỏ nhất là $1000001$.
4. Các tổng theo trung điểm là $0.24875$, $0.2499875$ và $0.249999875$. Với công thức đã cho, tổng theo trung điểm là $\frac{1}{n^4} \cdot \frac{n^2(2n^2 - 1)}{8} = \frac14 - \frac{1}{8n^2}$, nên sai số là $\frac{1}{8n^2}$.
:::

::: solution exr:ri-positive
1. Nếu $f(x_0) > 0$ tại một điểm $x_0$ nào đó, thì $\int_a^b f > 0$ theo @prop:ri-positive-integral. Vậy $f = 0$ tại mọi điểm.
2. Cho $f(\tfrac12) = 1$ và $f(x) = 0$ tại các điểm khác. Theo @exr:ri-change-one-point, $\int_0^1 f = 0$.
3. Lấy $g = f$. Khi đó $f^2$ liên tục và không âm, với $\int f^2 = 0$, nên theo phần 1, $f^2 = 0$, và $f = 0$.
:::

::: solution exr:ri-limits-of-sums
1. $\sum_{k=1}^{n} \frac{k}{n^2} = \frac1n \sum_{k=1}^{n} \frac kn$, một tổng Riemann của $x$ trên $[0, 1]$. Giới hạn là $\tfrac12$.
2. $\frac{(n + k)^2}{n^3} = \frac1n \big( 1 + \frac kn \big)^2$, một tổng Riemann của $x^2$ trên $[1, 2]$ với $n$ đoạn con bằng nhau và các đầu mút phải làm điểm đánh dấu. Giới hạn là $\int_1^2 x^2 \, dx = \frac{8 - 1}{3} = \frac73$.
3. $\frac{k(n - k)}{n^3} = \frac1n \cdot \frac kn \big( 1 - \frac kn \big)$, một tổng Riemann của $x - x^2$ trên $[0, 1]$. Giới hạn là $\tfrac12 - \tfrac13 = \tfrac16$.
:::

::: solution exr:ri-product
Với $x, y$ trong một đoạn con,
$$ f(x) g(x) - f(y) g(y) = f(x) \big( g(x) - g(y) \big) + g(y) \big( f(x) - f(y) \big) , $$
nên $|f(x) g(x) - f(y) g(y)| \le B |g(x) - g(y)| + B |f(x) - f(y)|$. Theo @lem:ri-oscillation, độ chênh của $fg$ trên mỗi đoạn con không vượt quá $B$ nhân độ chênh của $g$ cộng $B$ nhân độ chênh của $f$. Nhân với $\Delta x_k$ rồi cộng lại:
$$ U(fg, P) - L(fg, P) \le B \big( U(g, P) - L(g, P) \big) + B \big( U(f, P) - L(f, P) \big) . $$
Cho $\varepsilon > 0$, lấy một phân hoạch mịn chung $P$ có cả hai độ chênh nhỏ hơn $\varepsilon/(2B)$, với $B > 0$. Khi đó độ chênh của $fg$ nhỏ hơn $\varepsilon$, và @thm:riemann-criterion áp dụng được.
:::

::: solution exr:ri-thomae
Mỗi đoạn con của một phân hoạch chứa điểm vô tỉ, nơi $T = 0$, nên $L(T, P) = 0$ với mọi $P$. Cho $\varepsilon > 0$. Các điểm của $[0, 1]$ với $T(x) \ge \varepsilon/2$ là các phân số $p/q$ với $q \le 2/\varepsilon$, một tập hữu hạn; gọi $m$ là số điểm của tập này. Lấy một phân hoạch $P$ với $\operatorname{mesh}(P) < \varepsilon/(8m)$. Có nhiều nhất $2m$ đoạn con chứa một trong các điểm này, và trên chúng $M_k \le 1$; các số hạng của chúng có tổng không quá $2m \cdot \varepsilon/(8m) = \varepsilon/4$. Trên các đoạn con còn lại, $M_k \le \varepsilon/2$, và các số hạng của chúng có tổng không quá $\varepsilon/2$. Vậy $U(T, P) < \varepsilon$. Theo @thm:riemann-criterion, $T$ khả tích, và tích phân của nó nằm trong $[0, \varepsilon)$ với mọi $\varepsilon > 0$, nên nó bằng 0.
:::

::: hint exr:ri-finitely-many-discontinuities
Cho $|f| \le B$, và giả sử $f$ liên tục trên $(a, b]$. Cho $\varepsilon > 0$, lấy $\eta$ với $0 < \eta < b - a$ và $2B\eta < \varepsilon/2$. Trên $[a + \eta, b]$, hàm liên tục, nên nó khả tích, và có một phân hoạch của $[a + \eta, b]$ có độ chênh nhỏ hơn $\varepsilon/2$. Thêm điểm $a$: đoạn con $[a, a + \eta]$ làm độ chênh tăng thêm không quá $2B\eta$. Với một điểm gián đoạn tại $b$, lập luận cũng như vậy. Trong trường hợp tổng quát, cắt $[a, b]$ tại các điểm nằm giữa các điểm gián đoạn, sao cho mỗi phần chỉ có điểm gián đoạn tại các đầu mút của nó, rồi dùng tính cộng tính.
:::

::: hint exr:ri-darboux-mesh
Với phần 1, chọn $P_0$ với $U(f, P_0) < U(f) + \varepsilon/2$, và lặp lại phép so sánh $U(f, P)$ với $U(f, P \cup P_0)$ trong chứng minh của @thm:riemann-sums-converge: với $\operatorname{mesh}(P) < \delta$, phép so sánh đó cho $U(f, P) < U(f, P_0) + 2NB\delta$. Với phần 2, đường kính của $P_n$ dần tới 0, nên theo phần 1, $U(f, P_n) \to U(f)$ và $L(f, P_n) \to L(f)$, và độ chênh dần tới $U(f) - L(f)$.
:::

::: solution exr:ri-cauchy-schwarz
1. Theo @exr:ri-product, các hàm $f^2$, $fg$ và $g^2$ khả tích. Với mọi số thực $t$, $(f + tg)^2 \ge 0$, nên
$$ 0 \le \int_a^b (f + tg)^2 = \int_a^b f^2 + 2t \int_a^b fg + t^2 \int_a^b g^2 . $$
Nếu $\int g^2 > 0$, đa thức bậc hai theo $t$ này không có hai nghiệm thực phân biệt, nên biệt thức của nó không dương: $4 (\int fg)^2 - 4 \int f^2 \int g^2 \le 0$. Nếu $\int g^2 = 0$, biểu thức $\int f^2 + 2t \int fg$ không âm với mọi $t$, điều này buộc $\int fg = 0$, và bất đẳng thức đúng.
2. Lấy $g = 1$ trên $[0, 1]$, với $\int_0^1 g^2 = 1$.
:::
