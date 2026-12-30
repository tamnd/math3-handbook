---
title: Bất phương trình phân thức
source: content/S17-functions-and-graphs/12-sign-charts/03-sgn-rational.md
source_hash: "41e35dd1"
translator: agent
reviewed_by: ""
---

Với những $x$ nào thì $\frac{6}{x} > x - 1$? Ở Mục 2 ta đã thấy rằng không thể nhân với $x$ khi chưa biết dấu của nó. Trong mục này ta không bao giờ nhân với một biểu thức chưa biết dấu. Thay vào đó, ta chuyển mọi hạng tử về một vế và viết chúng thành một phân thức. Theo @prop:sgn-quotient, dấu của một phân thức là dấu của một tích. Vì vậy bảng xét dấu của Mục 1 làm nốt phần còn lại.

## Bất phương trình phân thức

::: definition def:sgn-rat-ineq (Bất phương trình phân thức)
Một **bất phương trình phân thức** là một bất phương trình giữa hai thương của các đa thức, với $<$, $>$, $\le$ hoặc $\ge$, trong đó có ít nhất một mẫu số không phải là hằng số. Một đa thức được coi là một thương có mẫu số bằng 1. Tập xác định của bất phương trình là tập tất cả các $x$ mà tại đó không mẫu số nào bằng 0.
:::

Chẳng hạn, $\frac{6}{x} > x - 1$ và $\frac{2}{x - 1} \ge \frac{1}{x + 1}$ là các bất phương trình phân thức. Tập xác định của bất phương trình thứ nhất là mọi $x \ne 0$, và tập xác định của bất phương trình thứ hai là mọi $x$ trừ $1$ và $-1$. Một số nằm ngoài tập xác định không bao giờ là nghiệm, vì tại đó có một vế không có giá trị.

::: proposition prop:sgn-rational (Một thương và một tích)
Cho $p$ và $q$ là các đa thức, và $x$ là một số với $q(x) \ne 0$. Khi đó $\frac{p(x)}{q(x)}$ cùng dấu với $p(x)q(x)$. Vì vậy nghiệm của $\frac{p(x)}{q(x)} > 0$ là nghiệm của $p(x)q(x) > 0$. Nghiệm của $\frac{p(x)}{q(x)} \ge 0$ là những nghiệm của $p(x)q(x) \ge 0$ mà tại đó $q(x) \ne 0$. Điều tương tự đúng với $<$ và $\le$.
:::

::: proof
Câu thứ nhất là @prop:sgn-quotient với $a = p(x)$ và $b = q(x)$. Nếu $q(x) = 0$, thì $p(x)q(x) = 0$, nên $x$ không phải là nghiệm của $p(x)q(x) > 0$, và nó cũng không thuộc tập xác định của $\frac{p(x)}{q(x)} > 0$. Với $\ge$ ta phải tự loại bỏ những số này, vì tại đó $p(x)q(x) = 0 \ge 0$ là đúng.
:::

Vậy trong một bảng xét dấu của $\frac{p(x)}{q(x)}$, các nhân tử của $p$ và của $q$ đều có hàng riêng như nhau. Các nghiệm của $p$ cho 0 ở hàng cuối, còn các nghiệm của $q$ cho “không xác định”.

Để giải một bất phương trình phân thức, ta làm theo các bước sau.

1. Tìm tập xác định: các số mà tại đó không mẫu số nào bằng 0.
2. Chuyển mọi hạng tử sang vế trái, để vế phải bằng 0.
3. Viết vế trái thành một phân thức $\frac{p(x)}{q(x)}$, bằng cách quy đồng mẫu số.
4. Phân tích hoàn toàn $p$ và $q$ thành nhân tử.
5. Lập bảng xét dấu với các nghiệm của $p$ và của $q$.
6. Đọc tập nghiệm. Chỉ thêm các nghiệm của $p$ khi có $\ge$ và $\le$. Không bao giờ thêm một nghiệm của $q$.

::: example ex:sgn-rat-first (Bất phương trình của phần mở đầu)
Giải $\frac{6}{x} > x - 1$.

Tập xác định là $x \ne 0$. Ta chuyển vế và quy đồng với mẫu số chung $x$:
$$ \frac{6}{x} - (x - 1) = \frac{6 - x^2 + x}{x} = \frac{-(x^2 - x - 6)}{x} = \frac{-(x - 3)(x + 2)}{x}. $$
Vậy bất phương trình là $\frac{-(x - 3)(x + 2)}{x} > 0$. Các nghiệm của tử và mẫu là $-2$, 0 và 3, đôi một khác nhau, và hằng số là $-1$.

| | $(-\infty, -2)$ | $-2$ | $(-2, 0)$ | $0$ | $(0, 3)$ | $3$ | $(3, \infty)$ |
|---|---|---|---|---|---|---|---|
| $-(x - 3)$ | $+$ | $+$ | $+$ | $+$ | $+$ | $0$ | $-$ |
| $x + 2$ | $-$ | $0$ | $+$ | $+$ | $+$ | $+$ | $+$ |
| $x$ | $-$ | $-$ | $-$ | $0$ | $+$ | $+$ | $+$ |
| thương | $+$ | $0$ | $-$ | không xác định | $+$ | $0$ | $-$ |

Tập nghiệm là $(-\infty, -2) \cup (0, 3)$. Để thử lại, tại $x = -3$ vế trái bằng $-2$ và vế phải bằng $-4$, và $-2 > -4$ là đúng. @fig:sgn-compare cho thấy hai đồ thị.
:::

::: figure fig:sgn-compare {fig=s17-sgn-compare width=0.8}
Đồ thị của $y = \frac{6}{x}$ và $y = x - 1$. Chúng gặp nhau tại $x = -2$ và $x = 3$. Đồ thị của $\frac{6}{x}$ nằm trên đường thẳng trên $(-\infty, -2)$ và trên $(0, 3)$, hai khoảng được đánh dấu trên trục $x$.
:::

::: example ex:sgn-rat-two (Hai phân thức)
Giải $\frac{2}{x - 1} \ge \frac{1}{x + 1}$.

Tập xác định là $x \ne 1$ và $x \ne -1$. Với mẫu số chung $(x - 1)(x + 1)$,
$$ \frac{2}{x - 1} - \frac{1}{x + 1} = \frac{2(x + 1) - (x - 1)}{(x - 1)(x + 1)} = \frac{x + 3}{(x - 1)(x + 1)}. $$
Các nghiệm của tử và mẫu là $-3$, $-1$ và 1, đôi một khác nhau, với hằng số 1. Theo @prop:sgn-rational và @cor:sgn-alternate, các dấu từ phải sang trái là $+$, $-$, $+$, $-$. Vậy thương dương trên $(-3, -1)$ và trên $(1, \infty)$, và bằng 0 tại $-3$. Các số $-1$ và 1 không thuộc tập xác định. Tập nghiệm là
$$ [-3, -1) \cup (1, \infty). $$
@fig:sgn-rational cho thấy đồ thị của thương.
:::

::: figure fig:sgn-rational {fig=s17-sgn-rational width=0.8}
Đồ thị của $y = \frac{x + 3}{(x - 1)(x + 1)}$. Nó bằng 0 tại $-3$ và không có giá trị tại $-1$ và tại 1, nơi có các đường thẳng đứng nét đứt. Nó nằm trên trục $x$ trên $(-3, -1)$ và trên $(1, \infty)$.
:::

Một nhân tử có thể có mặt đồng thời ở tử số và ở mẫu số. Ta có thể giản ước nó, nhưng nghiệm của nó vẫn nằm ngoài tập xác định.

::: example ex:sgn-rat-cancel (Một nhân tử bị giản ước)
Giải $\frac{x^2 - 1}{x - 1} > 0$.

Tập xác định là $x \ne 1$. Với $x \ne 1$ ta có $\frac{x^2 - 1}{x - 1} = \frac{(x - 1)(x + 1)}{x - 1} = x + 1$. Vậy bất phương trình nói rằng $x + 1 > 0$ và $x \ne 1$. Tập nghiệm là $(-1, 1) \cup (1, \infty)$. Chương 11 cho thấy đồ thị của $\frac{x^2 - 1}{x - 1}$ là đường thẳng $y = x + 1$ bị khuyết điểm $(1, 2)$.
:::

Khi một mẫu số không có nghiệm nào, nó có dấu không đổi, và ta được phép nhân với nó. Nếu dấu này là âm thì bất đẳng thức đổi chiều. Chẳng hạn, $x^2 + 1 > 0$ với mọi $x$. Vì vậy $\frac{x}{x^2 + 1} \le \frac{1}{2}$ có cùng tập nghiệm với $2x \le x^2 + 1$, tức là $(x - 1)^2 \ge 0$. Mọi số thực đều là nghiệm.

::: example ex:sgn-rat-non (Không phải ví dụ: một căn bậc hai)
Bất phương trình $\frac{\sqrt{x}}{x - 4} > 0$ không phải là một bất phương trình phân thức, vì $\sqrt{x}$ không phải là một đa thức. Ta không thể dùng trực tiếp phương pháp của mục này. Nhưng các quy tắc về dấu vẫn giúp được. Khi $x > 0$, số $\sqrt{x}$ dương, nên thương cùng dấu với $x - 4$. Tại $x = 0$ thương bằng 0, và khi $x < 0$ nó không có giá trị. Vậy tập nghiệm là $(4, \infty)$. Mục 4 xử lý các căn bậc hai.
:::

::: pitfall pit:sgn-multiply (Đừng bao giờ nhân với một biểu thức chưa biết dấu)
Với $\frac{6}{x} > x - 1$, nhiều người bắt đầu bằng cách nhân cả hai vế với $x$. Cách này cho $6 > x^2 - x$, tức là $(x - 3)(x + 2) < 0$, với tập nghiệm $(-2, 3)$. Đáp số này sai ở ba chỗ. Nó chứa $x = -1$, tại đó $-6 > -2$ là sai. Nó chứa $x = 0$, số không thuộc tập xác định. Và nó bỏ sót $x = -3$, một nghiệm thật sự. Phép nhân với $x$ chỉ đúng khi $x > 0$; khi $x < 0$ nó làm đổi chiều bất đẳng thức (@prop:ine-moves). Hãy so sánh với @ex:sgn-rat-first và @fig:sgn-compare.
:::

::: check chk:sgn-rational
1. Giải $\frac{x - 4}{x + 2} \le 0$.
2. Giải $\frac{1}{x} < 1$.
3. Giải $\frac{x + 1}{x - 3} \ge 2$.
:::
