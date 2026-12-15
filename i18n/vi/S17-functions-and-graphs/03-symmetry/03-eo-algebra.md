---
title: "Tổng và tích"
source: content/S17-functions-and-graphs/03-symmetry/03-eo-algebra.md
source_hash: "70a26b7a"
translator: agent
reviewed_by: ""
---

Các tên gọi đến từ các lũy thừa. Hàm số $x^n$ là chẵn khi số mũ $n$ chẵn, và là lẻ khi $n$ lẻ, vì $(-x)^n = (-1)^n x^n$ và $(-1)^n$ bằng $1$ hoặc $-1$. @fig:eo-powers cho thấy hai họ hàm số này. Trong mục này, ta xây dựng thêm các hàm số chẵn và lẻ từ chúng, bằng tổng, tích và thương.

::: figure fig:eo-powers {fig=s17-eo-powers width=1}
(a) Các lũy thừa bậc chẵn $y = x^2$ và $y = x^4$: đối xứng qua trục $y$. (b) Các lũy thừa bậc lẻ $y = x$ và $y = x^3$: đối xứng qua gốc tọa độ. Cả bốn đồ thị đều đi qua $(1, 1)$.
:::

## Các quy tắc cho tổng và tích

Hãy coi một hàm số chẵn là một hàm số mang dấu $+1$, và một hàm số lẻ là một hàm số mang dấu $-1$. Khi đó các quy tắc cho tích chính là các quy tắc cho tích của các dấu.

::: proposition prop:eo-rules (Các quy tắc cho hàm số chẵn và lẻ)
Cho $f$ và $g$ có cùng một tập xác định đối xứng $D$.

1. Nếu $f$ và $g$ chẵn, thì $f + g$, $f - g$ và $fg$ chẵn.
2. Nếu $f$ và $g$ lẻ, thì $f + g$ và $f - g$ lẻ, và $fg$ chẵn.
3. Nếu $f$ chẵn và $g$ lẻ, thì $fg$ lẻ.
4. Với mọi số $c$, hàm số $cf$ chẵn khi $f$ chẵn, và lẻ khi $f$ lẻ.
:::

::: proof
Lấy $x$ thuộc $D$.

1. $(f + g)(-x) = f(-x) + g(-x) = f(x) + g(x) = (f + g)(x)$. Các chứng minh cho $f - g$ và $fg$ cũng như vậy.
2. $(f + g)(-x) = -f(x) - g(x) = -(f + g)(x)$, và $f - g$ cũng như vậy. Với tích, $(fg)(-x) = \big(-f(x)\big)\big(-g(x)\big) = f(x)g(x)$.
3. $(fg)(-x) = f(x)\big(-g(x)\big) = -(fg)(x)$.
4. $c f(-x) = c f(x)$ trong trường hợp chẵn, và $c f(-x) = -c f(x)$ trong trường hợp lẻ.
:::

Các chứng minh tương tự cũng đúng cho thương. Tại những chỗ $g(x) \ne 0$, thương $\frac fg$ tuân theo quy tắc của tích $fg$.

::: example ex:eo-rules-use
(a) $x^3 \cdot x^2 = x^5$: lẻ nhân chẵn là lẻ.

(b) $\frac{x}{x^2 + 1}$: lẻ chia chẵn là lẻ. Đây là hàm số của @ex:eo-range-odd.

(c) $x \cdot \frac1x = 1$ với $x \ne 0$: lẻ nhân lẻ là chẵn, và một hằng số là chẵn.

(d) $x^3 + x^2$ là tổng của một hàm số lẻ và một hàm số chẵn. Mệnh đề không nói gì về một tổng như vậy, và quả thật nó không chẵn cũng không lẻ.
:::

## Đa thức

::: proposition prop:eo-polynomial (Đa thức chẵn và đa thức lẻ)
Một đa thức mà mọi lũy thừa của $x$ đều có số mũ chẵn là một hàm số chẵn. Một đa thức mà mọi lũy thừa của $x$ đều có số mũ lẻ là một hàm số lẻ.
:::

::: proof
Mỗi hạng tử $a x^n$ với $n$ chẵn là chẵn, theo nhận xét ở đầu mục và quy tắc 4. Một tổng các hàm số chẵn là chẵn, theo quy tắc 1. Trường hợp lẻ cũng như vậy, với quy tắc 2. Một hạng tử tự do là $a x^0$, và số mũ 0 của nó là chẵn.
:::

Vậy $x^6 - 2x^2 + 7$ là chẵn, và $4x^5 - x^3 + x$ là lẻ. Điều ngược lại cũng đúng: một đa thức chẵn không có hạng tử bậc lẻ nào. Chứng minh cần sự thật rằng một đa thức bằng 0 tại mọi $x$ thì có mọi hệ số bằng 0. Chương 8 chứng minh sự thật này. Một đa thức có cả hai loại hạng tử với các hệ số khác không thì không chẵn cũng không lẻ.

## Một nửa công việc cho hàm số lẻ

Để vẽ một hàm số lẻ, hãy vẽ đồ thị với $x \ge 0$ rồi thêm ảnh của nó qua phép quay nửa vòng quanh gốc tọa độ. Các giá trị với $x < 0$ là các số đối của các giá trị với $x > 0$.

::: example ex:eo-half-turn
Vẽ $f(x) = \frac{x}{x^2 + 1}$. Với $x \ge 0$, hàm số bằng 0 tại 0 và dương sau đó. Chương 1 đã cho thấy giá trị lớn nhất của nó là $\frac12$, tại $x = 1$: thật vậy $\frac12 - \frac{x}{x^2 + 1} = \frac{(x - 1)^2}{2(x^2 + 1)} \ge 0$. Với $x$ lớn, các giá trị tiến gần tới 0, vì $f(10) = \frac{10}{101}$. @fig:eo-half cho thấy nửa bên phải rồi toàn bộ đồ thị. Giá trị nhỏ nhất là $f(-1) = -\frac12$.
:::

::: figure fig:eo-half {fig=s17-eo-half width=1}
(a) Đồ thị của $y = \frac{x}{x^2 + 1}$ với $x \ge 0$, cùng điểm cao nhất $\left(1, \frac12\right)$ của nó. (b) Phép quay nửa vòng quanh gốc tọa độ thêm vào nửa bên trái (nét đứt), với điểm thấp nhất $\left(-1, -\frac12\right)$.
:::

::: pitfall pit:eo-sum-odd-even (Tổng của một hàm số chẵn và một hàm số lẻ)
Tổng của một hàm số chẵn và một hàm số lẻ thường không chẵn cũng không lẻ. Đừng lập luận “chẵn cộng lẻ là lẻ” theo kiểu các số nguyên. Với $x^2 + x$, phép so sánh này sai: hàm số không chẵn cũng không lẻ.
:::

::: check chk:eo-algebra
1. Hãy quyết định mỗi hàm số là chẵn, lẻ hay không chẵn không lẻ: $x^7 - 3x$, $x^4 + x^2 - 1$, $x^5 + 1$, $\frac{x^2}{x^4 + 1}$, $\frac{x^3}{x^2 - 1}$.
2. Cho $f$ lẻ và $g$ chẵn. $f^2$ chẵn hay lẻ? $f g^2$ chẵn hay lẻ?
3. Giải thích vì sao đồ thị của $y = 2x^4 - x^2$ đối xứng qua trục $y$.
4. Tìm mọi số $a$ để $x^3 + a x^2 + x$ là lẻ.
:::
