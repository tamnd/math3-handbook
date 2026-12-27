---
title: Cực trị địa phương và quy tắc Fermat
source: content/N1-calculus/08-mean-value/01-mvt-fermat.md
source_hash: "d70a541c"
translator: agent
reviewed_by: ""
---

Từ một tấm bìa hình vuông cạnh 12 centimét, cắt ở mỗi góc một hình vuông cạnh $x$, rồi gập bốn mép lên. Chiếc hộp không nắp có thể tích $V(x) = x(12 - 2x)^2$ với $0 \le x \le 6$. Theo định lý giá trị lớn nhất nhỏ nhất (@thm:extreme-value), hàm liên tục $V$ có giá trị lớn nhất trên $[0, 6]$. Mục này chỉ ra cách đạo hàm tìm ra giá trị đó: ở đỉnh của một ngọn đồi trơn, tiếp tuyến nằm ngang.

::: definition def:local-maximum (Cực đại địa phương)
Cho $f : D \to \mathbb{R}$ và $c \in D$. Hàm $f$ đạt **cực đại địa phương** tại $c$ khi có một $\delta > 0$ sao cho $f(x) \le f(c)$ với mọi $x \in D$ thỏa mãn $|x - c| < \delta$.
:::

::: lean def:local-maximum
:::

::: definition def:local-minimum (Cực tiểu địa phương)
Cho $f : D \to \mathbb{R}$ và $c \in D$. Hàm $f$ đạt **cực tiểu địa phương** tại $c$ khi có một $\delta > 0$ sao cho $f(x) \ge f(c)$ với mọi $x \in D$ thỏa mãn $|x - c| < \delta$.
:::

::: lean def:local-minimum
:::

Một cực trị địa phương là một cực đại địa phương hoặc một cực tiểu địa phương. Giá trị lớn nhất theo nghĩa của @def:int-extremum là một cực đại địa phương với mọi $\delta$; ta cũng gọi nó là cực đại toàn cục. Một cực đại địa phương không nhất thiết là cực đại toàn cục, như @fig:mvt-fermat-rule cho thấy.

::: figure fig:mvt-fermat-rule {fig=n1-fermat-rule width=0.8}
Đồ thị của $f(x) = x^3 - \tfrac92 x^2 + 6x$ trên $[0, 3]$. Hàm có cực đại địa phương tại 1 và cực tiểu địa phương tại 2, nơi các tiếp tuyến, được vẽ bằng màu, nằm ngang. Cực tiểu toàn cục ở đầu mút 0 và cực đại toàn cục ở đầu mút 3, nơi các tiếp tuyến không nằm ngang.
:::

::: theorem thm:fermat-extremum (Quy tắc Fermat)
Cho $f$ xác định trên một khoảng mở chứa $c$. Nếu $f$ đạt cực trị địa phương tại $c$ và $f$ khả vi tại $c$, thì $f'(c) = 0$.
:::

::: proof
Giả sử $f$ đạt cực đại địa phương tại $c$, với số $\delta$ của @def:local-maximum. Ta có thể lấy $\delta$ đủ nhỏ để $(c - \delta, c + \delta)$ nằm trong khoảng mở. Với $0 < h < \delta$, ta có $f(c + h) - f(c) \le 0$ và $h > 0$, nên
$$ \frac{f(c + h) - f(c)}{h} \le 0 . $$
Khi $h \to 0^+$, thương này dần tới $f'(c)$, và giới hạn bảo toàn bất đẳng thức không ngặt, nên $f'(c) \le 0$. Với $-\delta < h < 0$, tử số vẫn $\le 0$ nhưng $h < 0$, nên thương $\ge 0$. Cho $h \to 0^-$, ta được $f'(c) \ge 0$. Gộp lại, $f'(c) = 0$. Tại một cực tiểu địa phương của $f$, hàm $-f$ đạt cực đại địa phương, nên $-f'(c) = 0$.
:::

::: lean thm:fermat-extremum
:::

Chứng minh dùng các điểm ở cả hai phía của $c$, và đó là lý do $c$ phải là một điểm trong. Trong @fig:mvt-fermat-rule, đầu mút 3 là điểm đạt giá trị lớn nhất với $f'(3) = 6$. Một điểm $c$ với $f'(c) = 0$ là một **điểm tới hạn** của $f$. Quy tắc Fermat nói rằng các cực trị địa phương của một hàm khả vi trên một khoảng mở nằm trong số các điểm tới hạn của nó. Điều này cho một phương pháp với hàm $f$ liên tục trên $[a, b]$ và khả vi trên $(a, b)$. Giá trị lớn nhất và giá trị nhỏ nhất tồn tại theo @thm:extreme-value. Mỗi giá trị đạt tại một đầu mút hoặc tại một điểm trong, và tại một điểm trong thì nó là một cực trị địa phương, nên ở đó $f' = 0$. Vậy ta tính $f$ tại $a$, tại $b$ và tại các điểm tới hạn trong $(a, b)$, rồi so sánh các giá trị.

::: example ex:mvt-box (Chiếc hộp lớn nhất)
Với chiếc hộp ở trên, $V(x) = 4x^3 - 48x^2 + 144x$ và
$$ V'(x) = 12x^2 - 96x + 144 = 12(x - 2)(x - 6) . $$
Điểm tới hạn duy nhất trong $(0, 6)$ là 2. Các giá trị là $V(0) = 0$, $V(6) = 0$ và $V(2) = 2 \cdot 8^2 = 128$. Vậy chiếc hộp lớn nhất có thể tích 128 centimét khối, ứng với $x = 2$.
:::

::: example ex:mvt-closed-interval (Giá trị lớn nhất và nhỏ nhất trên một khoảng đóng)
Cho $f(x) = x^3 - \tfrac92 x^2 + 6x$ trên $[0, 3]$, là hàm của @fig:mvt-fermat-rule. Khi đó $f'(x) = 3x^2 - 9x + 6 = 3(x - 1)(x - 2)$, với các điểm tới hạn 1 và 2. Các giá trị là $f(0) = 0$, $f(1) = 2.5$, $f(2) = 2$ và $f(3) = 4.5$. Giá trị lớn nhất là 4.5 và giá trị nhỏ nhất là 0, cả hai đều đạt tại đầu mút. Các điểm tới hạn cho một cực đại địa phương và một cực tiểu địa phương, vì $f$ đi lên trên $[0, 1]$, đi xuống trên $[1, 2]$ và đi lên trên $[2, 3]$; @sec:mvt-consequences chứng minh điều này từ dấu của $f'$.
:::

::: pitfall pit:mvt-critical-point
Một điểm tới hạn không nhất thiết là một cực trị địa phương, và một cực trị địa phương không nhất thiết là một điểm tới hạn. Hàm $x^3$ có $f'(0) = 0$, nhưng $x^3 < 0$ khi $x < 0$ và $x^3 > 0$ khi $x > 0$, nên 0 không phải cực đại địa phương cũng không phải cực tiểu địa phương. Hàm $|x|$ đạt giá trị nhỏ nhất tại 0, nhưng không có đạo hàm tại đó. Còn tại một đầu mút của khoảng, một cực trị có thể có hệ số góc bất kỳ. Luôn kiểm tra các đầu mút và các điểm mà $f'$ không tồn tại.
:::

::: check chk:mvt-fermat
1. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $x^3 - 3x$ trên $[0, 2]$.
2. Tìm các cực trị địa phương của $x^4 - 2x^2$ trên $\mathbb{R}$. Gợi ý: $x^4 - 2x^2 + 1 = (x^2 - 1)^2$.
3. Hàm $f(x) = x$ trên $[0, 1]$ đạt giá trị lớn nhất tại 1, nhưng $f'(1) = 1$. Vì sao điều này không mâu thuẫn với quy tắc Fermat?
:::
