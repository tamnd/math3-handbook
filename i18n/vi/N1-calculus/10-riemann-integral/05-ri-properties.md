---
title: Các tính chất của tích phân
source: content/N1-calculus/10-riemann-integral/05-ri-properties.md
source_hash: "a6ff8b5b"
translator: agent
reviewed_by: ""
---

Định nghĩa cho ta tích phân của $x^2$ trên $[0, 1]$, nhưng mỗi hàm mới lại cần một phép tính mới. Các quy tắc của mục này tạo ra những tích phân mới từ những tích phân đã biết. Một bổ đề làm phần lớn công việc: độ chênh $M_k - m_k$ trên một đoạn con là hiệu lớn nhất giữa hai giá trị của $f$ trên đoạn con đó.

::: lemma lem:ri-oscillation (Độ chênh trên một đoạn con)
Cho $f$ bị chặn trên một khoảng $J$, với cận trên đúng $M$ và cận dưới đúng $m$ trên $J$. Khi đó
$$ M - m = \sup \{ |f(x) - f(y)| : x, y \in J \} . $$
:::

::: proof
Với $x, y \in J$, cả $f(x)$ và $f(y)$ đều nằm trong $[m, M]$, nên $|f(x) - f(y)| \le M - m$. Ngược lại, cho $\eta > 0$. Theo @prop:reals-sup-approx, có các điểm $x, y \in J$ với $f(x) > M - \eta/2$ và $f(y) < m + \eta/2$, nên $|f(x) - f(y)| \ge f(x) - f(y) > M - m - \eta$. Vậy không có số nào nhỏ hơn $M - m$ là một cận trên, và $M - m$ là cận trên đúng.
:::

::: lean lem:ri-oscillation
:::

Vậy nếu $|g(x) - g(y)| \le |f(x) - f(y)|$ với mọi $x, y$ trong mỗi đoạn con, thì các độ chênh của $g$ không vượt quá các độ chênh của $f$, và $U(g, P) - L(g, P) \le U(f, P) - L(f, P)$ với mọi phân hoạch. Ta dùng điều này cho $g = |f|$.

::: theorem thm:integral-properties (Các tính chất của tích phân)
Cho $f$ và $g$ khả tích trên $[a, b]$, và cho $c$ là một số thực.

1. Tính tuyến tính. Các hàm $f + g$ và $cf$ khả tích, và
$$ \int_a^b (f + g) = \int_a^b f + \int_a^b g , \qquad \int_a^b cf = c \int_a^b f . $$
2. Tính cộng tính. Với $a < c' < b$, một hàm bị chặn $h$ khả tích trên $[a, b]$ khi và chỉ khi nó khả tích trên $[a, c']$ và trên $[c', b]$, và khi đó
$$ \int_a^b h = \int_a^{c'} h + \int_{c'}^b h . $$
3. Thứ tự. Nếu $f(x) \le g(x)$ với mọi $x \in [a, b]$, thì $\int_a^b f \le \int_a^b g$.
4. Giá trị tuyệt đối. Hàm $|f|$ khả tích.
:::

::: proof
1. Cho $P$ là một phân hoạch. Trên mỗi đoạn con, $f(x) + g(x) \le M_k(f) + M_k(g)$ với mọi $x$, nên $M_k(f + g) \le M_k(f) + M_k(g)$, và tương tự $m_k(f + g) \ge m_k(f) + m_k(g)$. Do đó
$$ L(f, P) + L(g, P) \le L(f + g, P) \le U(f + g, P) \le U(f, P) + U(g, P) . $$ {#eq:ri-sum-sandwich}
Cho $\varepsilon > 0$. Theo @thm:riemann-criterion, có các phân hoạch $P_1$ và $P_2$ với độ chênh nhỏ hơn $\varepsilon/2$ cho $f$ và cho $g$, và theo @lem:ri-refinement, phân hoạch mịn chung $P$ của chúng có cả hai độ chênh nhỏ hơn $\varepsilon/2$. Theo @eq:ri-sum-sandwich, độ chênh của $f + g$ ứng với $P$ nhỏ hơn $\varepsilon$, nên $f + g$ khả tích. Cả $\int (f + g)$ và $\int f + \int g$ đều nằm giữa hai vế ngoài của @eq:ri-sum-sandwich, mà hai vế này chênh nhau ít hơn $\varepsilon$. Vậy hai số đó chênh nhau ít hơn $\varepsilon$ với mọi $\varepsilon > 0$, nên chúng bằng nhau.

Với $c \ge 0$, các cận trên đúng và cận dưới đúng được nhân lên: $M_k(cf) = c M_k(f)$ và $m_k(cf) = c m_k(f)$. Vậy $L(cf, P) = c L(f, P)$ và $U(cf, P) = c U(f, P)$, và khẳng định suy ra từ các định nghĩa. Với $c = -1$, cận trên đúng của $-f$ bằng trừ cận dưới đúng của $f$, nên $U(-f, P) = -L(f, P)$ và $L(-f, P) = -U(f, P)$. Do đó $L(-f) = -U(f) = -\int f$ và $U(-f) = -L(f) = -\int f$. Một số âm $c$ bằng $(-1)|c|$.

2. Giả sử $h$ khả tích trên $[a, b]$, và cho $\varepsilon > 0$. Lấy một phân hoạch $P$ của $[a, b]$ có độ chênh nhỏ hơn $\varepsilon$, rồi thêm điểm $c'$. Theo @lem:ri-refinement, độ chênh vẫn nhỏ hơn $\varepsilon$. Phân hoạch mới tách thành một phân hoạch $P'$ của $[a, c']$ và một phân hoạch $P''$ của $[c', b]$, và cả hai tổng cũng tách ra:
$$ U(h, P \cup \{c'\}) - L(h, P \cup \{c'\}) = \big( U(h, P') - L(h, P') \big) + \big( U(h, P'') - L(h, P'') \big) . $$
Cả hai số hạng ở vế phải đều không âm, nên mỗi số hạng nhỏ hơn $\varepsilon$, và theo @thm:riemann-criterion, $h$ khả tích trên cả hai phần. Ngược lại, nếu $h$ khả tích trên cả hai phần, lấy các phân hoạch $P'$ và $P''$ có độ chênh nhỏ hơn $\varepsilon/2$; hợp của chúng là một phân hoạch của $[a, b]$ có độ chênh nhỏ hơn $\varepsilon$. Trong cả hai trường hợp, các tổng dưới thỏa mãn $L(h, P' \cup P'') = L(h, P') + L(h, P'')$, và các tổng trên cũng vậy. Số $\int_a^{c'} h + \int_{c'}^b h$ nằm giữa chúng, và $\int_a^b h$ cũng vậy. Hai số này chênh nhau ít hơn $\varepsilon$, nên chúng bằng nhau.

3. Hàm $g - f$ khả tích theo phần 1 và không âm, nên mỗi tổng dưới của nó không âm, và $\int (g - f) \ge 0$. Theo phần 1, $\int g - \int f \ge 0$.

4. Với mọi $x$ và $y$, $\big| |f(x)| - |f(y)| \big| \le |f(x) - f(y)|$, theo bất đẳng thức tam giác (@thm:reals-triangle). Theo @lem:ri-oscillation và nhận xét sau nó, $U(|f|, P) - L(|f|, P) \le U(f, P) - L(f, P)$ với mọi $P$. Một phân hoạch có độ chênh nhỏ cho $f$ thì cũng có độ chênh nhỏ cho $|f|$, và @thm:riemann-criterion áp dụng được.
:::

::: lean thm:integral-properties
:::

Tích của các hàm khả tích cũng khả tích. Chứng minh dùng @lem:ri-oscillation theo cùng cách đó, và nó là @exr:ri-product. Với phần 4 và phần 3, bạn sẽ chứng minh $\big| \int_a^b f \big| \le \int_a^b |f|$ trong @exr:ri-abs-integral. @fig:ri-integral-additivity minh họa phần 2.

::: figure fig:ri-integral-additivity {fig=n1-integral-additivity width=0.8}
Miền dưới đồ thị của $f(x) = 0.6 + 1.4x - 0.75x^2 + 0.12x^3$ trên $[a, b] = [0.4, 3.6]$, bị cắt tại $c = 1.9$. Hai phần có diện tích $\int_a^c f \approx 2.0064$ và $\int_c^b f \approx 2.2636$, và gộp lại chúng cho diện tích $\int_a^b f \approx 4.2701$ của cả miền.
:::

Tính cộng tính là sự kiện 3 của @sec:ri-area, và tính thứ tự là sự kiện 2. Phần 3 áp dụng cho các hàm hằng, cùng với @ex:ri-constant, cho các cận
$$ m(b - a) \le \int_a^b f \le M(b - a) \qquad\text{khi } m \le f(x) \le M \text{ trên } [a, b] . $$ {#eq:ri-integral-bounds}

## Hướng của tích phân

Cho đến giờ, $a < b$. Tính cộng tính trở nên dễ dùng hơn với hai quy ước:
$$ \int_a^a f = 0 , \qquad \int_b^a f = - \int_a^b f . $$
Với các quy ước này, tính cộng tính đúng với ba điểm bất kỳ $a$, $b$, $c$ của một khoảng mà trên đó $f$ khả tích, theo thứ tự bất kỳ:
$$ \int_a^b f = \int_a^c f + \int_c^b f . $$ {#eq:ri-additivity-any-order}
Chẳng hạn, nếu $a < b < c$, phần 2 cho $\int_a^c f = \int_a^b f + \int_b^c f$, nên $\int_a^b f = \int_a^c f - \int_b^c f = \int_a^c f + \int_c^b f$. Các thứ tự khác được kiểm tra theo cùng cách. Tính tuyến tính cũng đúng với các quy ước này. Quy tắc thứ tự và @eq:ri-integral-bounds cần $a < b$: với $a > b$, các bất đẳng thức đổi chiều.

::: example ex:ri-linear-combination (Một đa thức từ ba tích phân)
Từ @ex:ri-constant, @ex:ri-x-squared và $\int_0^1 x \, dx = \tfrac12$ (@chk:ri-definition), tính tuyến tính cho
$$ \int_0^1 (3x^2 - 2x + 5) \, dx = 3 \cdot \frac13 - 2 \cdot \frac12 + 5 \cdot 1 = 5 . $$
:::

::: example ex:ri-estimate (Một ước lượng không cần tính)
Cho $f(x) = 1/(1 + x^2)$ trên $[0, 1]$. Hàm này liên tục, nên nó khả tích. Nó giảm từ 1 xuống $\tfrac12$, nên @eq:ri-integral-bounds cho
$$ \frac12 \le \int_0^1 \frac{dx}{1 + x^2} \le 1 . $$
Cắt tại $\tfrac12$ và dùng các cận cho mỗi nửa, với $f(\tfrac12) = \tfrac45$:
$$ \frac12 \cdot \frac45 + \frac12 \cdot \frac12 = 0.65 \le \int_0^1 \frac{dx}{1 + x^2} \le \frac12 \cdot 1 + \frac12 \cdot \frac45 = 0.9 . $$
Đây là một tổng dưới và một tổng trên ứng với phân hoạch $\{0, \tfrac12, 1\}$. Chương 16 chỉ ra rằng tích phân này bằng $\pi/4 \approx 0.785$.
:::

::: pitfall pit:ri-abs-converse
Mệnh đề đảo của phần 4 sai. Gọi $D$ là hàm Dirichlet của Chương 5, bằng 1 tại các điểm hữu tỉ và bằng 0 tại các điểm vô tỉ, và đặt $f = 2D - 1$. Khi đó $|f| = 1$ khả tích, nhưng $f$ thì không, theo @sec:ri-not-integrable.
:::

::: check chk:ri-properties
1. Dùng tính tuyến tính và @ex:ri-x-squared để tính $\int_0^1 (x - 1)^2 \, dx$.
2. Chứng tỏ rằng $\int_0^1 x^2 (1 - x)^2 \, dx \le \tfrac{1}{16}$ mà không tính tích phân.
3. Dùng @eq:ri-additivity-any-order để viết $\int_2^5 f - \int_3^5 f$ thành một tích phân.
:::
