---
title: Hàm đơn điệu và hàm liên tục thì khả tích
source: content/N1-calculus/10-riemann-integral/04-ri-integrable-classes.md
source_hash: "017f6b14"
translator: agent
reviewed_by: ""
---

Tiêu chuẩn Riemann đòi hỏi một phân hoạch có độ chênh nhỏ. Với hai lớp hàm lớn, ta dễ tìm được một phân hoạch như vậy: các hàm đơn điệu và các hàm liên tục. Cả hai chứng minh đều dùng các đoạn con bằng nhau. Với một số nguyên dương $n$, gọi $P_n$ là phân hoạch chia $[a, b]$ thành $n$ đoạn con có độ rộng $h = (b - a)/n$, với các điểm $x_k = a + kh$.

## Hàm đơn điệu

::: theorem thm:monotone-integrable (Hàm đơn điệu thì khả tích)
Mỗi hàm đơn điệu trên $[a, b]$ đều khả tích trên $[a, b]$.
:::

::: proof
Cho $f$ tăng trên $[a, b]$; với $f$ giảm, chứng minh giống hệt, chỉ cần đổi vai trò hai đầu mút. Khi đó $f(a) \le f(x) \le f(b)$ với mọi $x$, nên $f$ bị chặn. Trên đoạn con $[x_{k-1}, x_k]$, giá trị tại đầu mút trái là nhỏ nhất và giá trị tại đầu mút phải là lớn nhất, nên $m_k = f(x_{k-1})$ và $M_k = f(x_k)$. Do đó
$$ U(f, P_n) - L(f, P_n) = \sum_{k=1}^{n} \big( f(x_k) - f(x_{k-1}) \big) h = h \big( f(b) - f(a) \big) = \frac{(b - a)(f(b) - f(a))}{n} , $$
vì tổng này rút gọn. Cho $\varepsilon > 0$, theo tính chất Archimedes (@thm:reals-archimedean), ta chọn $n > (b - a)(f(b) - f(a))/\varepsilon$. Khi đó độ chênh nhỏ hơn $\varepsilon$, và @thm:riemann-criterion cho kết quả.
:::

::: lean thm:monotone-integrable
:::

@fig:ri-monotone-telescoping vẽ tổng rút gọn thành một hình. Các dải của độ chênh nằm dọc theo đồ thị, mỗi dải trên một đoạn con. Trượt chúng sang phải, chúng xếp chồng lên nhau thành một cột rộng $h$, có chiều cao bằng tổng độ tăng $f(b) - f(a)$.

::: figure fig:ri-monotone-telescoping {fig=n1-monotone-telescoping width=1}
Hàm tăng $f(x) = 0.3 + 0.3x + 0.15x^2$ trên $[0, 3]$ với sáu đoạn con có độ rộng $h = 0.5$. Trên mỗi đoạn con, dải nằm giữa hình chữ nhật dưới và hình chữ nhật trên có chiều cao $f(x_k) - f(x_{k-1})$. Khi dời sang phải, các dải xếp chồng thành một cột rộng $h$ và cao $f(b) - f(a) = 2.25$, nên $U - L = 2.25 \cdot 0.5 = 1.125$.
:::

Chứng minh cho ta một cận dùng được: với $n$ đoạn con bằng nhau, tổng dưới và tổng trên của một hàm đơn điệu cách nhau không quá $(b - a)|f(b) - f(a)|/n$, nên mỗi tổng cũng cách tích phân không quá chừng đó. Với $x^2$ trên $[0, 1]$, cận này là $\tfrac1n$, như trong @ex:ri-x-squared.

Chứng minh không hề dùng tính liên tục. Một hàm đơn điệu có thể có bước nhảy, và có thể nhảy vô hạn lần.

::: example ex:ri-infinitely-many-jumps (Một bậc thang có vô hạn bậc)
Định nghĩa $f$ trên $[0, 1]$ bởi $f(0) = 0$ và $f(x) = \frac1n$ khi $\frac{1}{n + 1} < x \le \frac1n$, với $n = 1, 2, 3, \dots$. Mỗi $x \in (0, 1]$ nằm trong đúng một khoảng như vậy, nên $f$ xác định tại mọi điểm. Hàm này tăng, và nó nhảy tại mỗi điểm $\tfrac1n$ với $n \ge 2$. Theo @thm:monotone-integrable, nó khả tích. Chương 5 đã chỉ ra rằng một hàm đơn điệu có không quá đếm được điểm gián đoạn (@prop:monotone-discontinuities-countable), và ví dụ này có vô hạn điểm gián đoạn.
:::

## Hàm liên tục

Một hàm liên tục không nhất thiết đơn điệu; nó có thể lên xuống vô hạn lần trên $[a, b]$. Thay vào đó, chứng minh cho hàm liên tục dùng sự kiện các giá trị của $f$ thay đổi ít trên một đoạn con ngắn, với cùng một mức trên mọi đoạn con. Đó là tính liên tục đều, và định lý Heine-Cantor của Chương 6 cho ta tính chất này trên một khoảng đóng.

::: theorem thm:continuous-integrable (Hàm liên tục thì khả tích)
Mỗi hàm liên tục trên $[a, b]$ đều khả tích trên $[a, b]$.
:::

::: proof
Theo định lý giá trị lớn nhất nhỏ nhất (@thm:extreme-value), $f$ bị chặn. Cho $\varepsilon > 0$. Theo định lý Heine-Cantor (@thm:heine-cantor), $f$ liên tục đều trên $[a, b]$, nên có một $\delta > 0$ với
$$ |f(x) - f(y)| < \frac{\varepsilon}{b - a} \qquad\text{với mọi } x, y \in [a, b] \text{ thỏa mãn } |x - y| < \delta . $$
Chọn $n$ sao cho $h = (b - a)/n < \delta$. Trên đoạn con $[x_{k-1}, x_k]$, hàm liên tục, nên theo @thm:extreme-value nó đạt cận trên đúng và cận dưới đúng: $M_k = f(s_k)$ và $m_k = f(t_k)$ với các điểm $s_k, t_k$ nào đó của đoạn con. Khi đó $|s_k - t_k| \le h < \delta$, nên $M_k - m_k < \varepsilon/(b - a)$. Do đó
$$ U(f, P_n) - L(f, P_n) = \sum_{k=1}^{n} (M_k - m_k) \, h < \frac{\varepsilon}{b - a} \sum_{k=1}^{n} h = \varepsilon , $$
và @thm:riemann-criterion cho kết quả.
:::

::: lean thm:continuous-integrable
:::

@fig:ri-continuous-integrable minh họa chứng minh. Mỗi hộp trên một đoạn con chứa phần đồ thị trên đoạn con đó, và chiều cao $M_k - m_k$ của hộp nhỏ hơn cận đã cho. Các hộp có tổng độ rộng $b - a$, nên tổng diện tích của chúng nhỏ hơn cận đó nhân với $b - a$.

::: figure fig:ri-continuous-integrable {fig=n1-continuous-integrable width=0.8}
Hàm $f(x) = 1 + 0.8x - 0.35x^2 + 0.04x^3$ trên $[0, 4]$ với tám đoạn con có độ rộng $\delta = 0.5$. Trên mỗi đoạn con, hộp $[x_{k-1}, x_k] \times [m_k, M_k]$ chứa đồ thị. Vì $|f(x) - f(y)| \le 0.8|x - y|$ trên $[0, 4]$, mỗi hộp có chiều cao nhỏ hơn $0.4$, thấp hơn vạch $\varepsilon = 0.5$ ở bên phải.
:::

::: example ex:ri-how-many-pieces (Bao nhiêu đoạn con là đủ)
Cho $f(x) = x^2$ trên $[0, 3]$, và giả sử ta muốn $U - L < 0.01$. Với $x, y \in [0, 3]$,
$$ |x^2 - y^2| = |x + y| \, |x - y| \le 6 |x - y| . $$
Chứng minh đòi hỏi $|f(x) - f(y)| < 0.01/3$ khi $|x - y| < \delta$, nên $\delta = 0.01/18$ dùng được. Khi đó $n > 3/\delta = 5400$ đoạn con là đủ. Hàm này tăng, nên chứng minh của @thm:monotone-integrable cũng áp dụng được, và nó cho độ chênh $3 \cdot 9/n$, nhỏ hơn $0.01$ khi $n > 2700$. Cận cho hàm liên tục thô hơn, vì nó không dùng thứ tự của các giá trị.
:::

Hai định lý này bao quát hầu hết các hàm của một giáo trình nhập môn: đa thức, $\sqrt x$, và các hàm $\exp$, $\ln$, $\sin$ và $\cos$ của Chương 16 trên các khoảng đóng trong miền xác định của chúng. Chúng còn kết hợp được với các quy tắc của mục sau. Một hàm liên tục trừ tại hữu hạn bước nhảy thì khả tích (@exr:ri-finitely-many-discontinuities), và một hàm bậc thang cũng vậy (@exr:ri-step-functions).

::: pitfall pit:ri-continuity-needs-closed
Chứng minh của @thm:continuous-integrable cần $f$ liên tục trên khoảng đóng $[a, b]$, kể cả hai đầu mút. Hàm $1/x$ liên tục trên $(0, 1]$, nhưng trên $[0, 1]$, với bất kỳ giá trị nào tại 0, nó không bị chặn và vì thế không khả tích. Một hàm liên tục trên $(a, b)$ và bị chặn thì khả tích trên $[a, b]$, nhưng điều này cần thêm một lập luận (@exr:ri-finitely-many-discontinuities).
:::

::: check chk:ri-integrable-classes
1. Với $f(x) = \sqrt x$ trên $[0, 4]$ và $n$ đoạn con bằng nhau, hãy chặn $U(f, P_n) - L(f, P_n)$ bằng chứng minh của @thm:monotone-integrable. Cần $n$ lớn đến đâu để độ chênh nhỏ hơn $10^{-3}$?
2. Với $f(x) = x^3$ trên $[-1, 1]$, hãy tìm một $\delta$ dùng được trong chứng minh của @thm:continuous-integrable với $\varepsilon = 0.1$.
3. Hàm của @ex:ri-infinitely-many-jumps có liên tục tại 0 không? Nó có khả tích trên $[0, 1]$ không?
:::
