---
title: Bất phương trình đa thức
source: content/S17-functions-and-graphs/12-sign-charts/02-sgn-polynomial.md
source_hash: "59d2d7c5"
translator: agent
reviewed_by: ""
---

Giải $x^3 + 2x^2 \ge 5x + 6$. Không vế nào là một tích, và vế phải khác 0. Vì vậy hai bước đầu tiên là chuyển mọi hạng tử về một vế và phân tích thành nhân tử. Sau đó một bảng xét dấu như ở Mục 1 hoàn tất công việc. Trong mục này ta cũng gặp những nhân tử xuất hiện nhiều lần, và những nhân tử bậc hai vô nghiệm.

## Bất phương trình đa thức

::: definition def:sgn-poly-ineq (Bất phương trình đa thức)
Một **bất phương trình đa thức** là một bất phương trình có một trong các dạng
$$ f(x) > 0, \qquad f(x) \ge 0, \qquad f(x) < 0, \qquad f(x) \le 0, $$
trong đó $f$ là một đa thức, hoặc một bất phương trình trở thành một trong các dạng này khi ta trừ cả hai vế cho cùng một đa thức. Tập nghiệm của nó là tập tất cả các số thực $x$ làm nó đúng.
:::

Chẳng hạn, $x^2 > 4$ là một bất phương trình đa thức, vì nó trở thành $x^2 - 4 > 0$. Bất phương trình $x^3 + 2x^2 \ge 5x + 6$ cũng vậy, và $x^4 + x^3 < x + 1$ cũng vậy. Theo @prop:ine-moves, trừ cả hai vế cho cùng một số không làm thay đổi tập nghiệm. Vì vậy ta luôn có thể chuyển mọi hạng tử sang vế trái.

Để giải một bất phương trình đa thức, ta làm theo bốn bước.

1. Chuyển mọi hạng tử sang vế trái, để vế phải bằng 0.
2. Phân tích hoàn toàn vế trái thành nhân tử. Định lý về nghiệm và nhân tử (@thm:rft-factor) và định lý về nghiệm hữu tỉ (@thm:rrt-rational-root) tìm ra các nhân tử bậc nhất. Một số nhân tử bậc hai vô nghiệm; ta xử lý chúng ở phần dưới.
3. Lập bảng xét dấu của các nhân tử.
4. Đọc tập nghiệm từ hàng cuối. Với $>$ và $<$, lấy các khoảng mở có dấu đúng. Với $\ge$ và $\le$, thêm các nghiệm của đa thức.

::: example ex:sgn-poly-cubic (Một bất phương trình bậc ba)
Giải $x^3 + 2x^2 \ge 5x + 6$.

Bước 1 cho $f(x) = x^3 + 2x^2 - 5x - 6 \ge 0$. Đa thức là monic với hệ số nguyên, nên theo @cor:rrt-monic một nghiệm hữu tỉ là ước của $-6$. Ta thử các ước và thấy $f(-1) = -1 + 2 + 5 - 6 = 0$. Chia $1, 2, -5, -6$ cho $x + 1$ bằng sơ đồ Horner được $1, 1, -6, 0$, nên
$$ f(x) = (x + 1)(x^2 + x - 6) = (x + 3)(x + 1)(x - 2). $$
Các nghiệm $-3$, $-1$ và 2 đôi một khác nhau, và $c = 1$. Theo @cor:sgn-alternate, các dấu từ phải sang trái là $+$, $-$, $+$, $-$. Tập nghiệm là $[-3, -1] \cup [2, \infty)$.
:::

## Nhân tử lặp lại

Khi một nhân tử xuất hiện nhiều lần, ta gộp nó thành một lũy thừa. Khi đó
$$ f(x) = c(x - r_1)^{k_1}(x - r_2)^{k_2}\cdots(x - r_m)^{k_m}, $$
với các nghiệm đôi một khác nhau $r_1 < r_2 < \cdots < r_m$ và các số tự nhiên $k_i \ge 1$. Số mũ $k_i$ là [[root-multiplicity|bội]] của nghiệm $r_i$ (@def:pgr-multiplicity). Chương 10 nghiên cứu bội bằng đồ thị. Ở đây ta chỉ cần dấu của một lũy thừa.

::: proposition prop:sgn-power (Lũy thừa bậc lẻ và bậc chẵn)
Cho $r$ là một số, và $k \ge 1$ là một số tự nhiên.

1. Nếu $k$ lẻ, thì $(x - r)^k$ âm khi $x < r$ và dương khi $x > r$.
2. Nếu $k$ chẵn, thì $(x - r)^k > 0$ với mọi $x \ne r$.
:::

::: proof
Lũy thừa $(x - r)^k$ là một tích của $k$ thừa số, tất cả đều bằng $x - r$. Nếu $x > r$, không thừa số nào âm, nên lũy thừa dương. Nếu $x < r$, cả $k$ thừa số đều âm, và theo @prop:sgn-product lũy thừa âm khi $k$ lẻ và dương khi $k$ chẵn.
:::

::: theorem thm:sgn-multiplicity (Dấu đổi tại các lũy thừa bậc lẻ)
Cho
$$ f(x) = c(x - r_1)^{k_1}(x - r_2)^{k_2}\cdots(x - r_m)^{k_m}, $$
với $c \ne 0$, các nghiệm đôi một khác nhau $r_1 < r_2 < \cdots < r_m$, và các số tự nhiên $k_i \ge 1$. Khi đó $f(x)$ có dấu không đổi trên mỗi khoảng giữa hai nghiệm liền nhau, và cùng dấu với $c$ trên $(r_m, \infty)$. Tại nghiệm $r_i$, dấu đổi khi $k_i$ lẻ, và giữ nguyên khi $k_i$ chẵn.
:::

::: proof
Khi ta viết mỗi lũy thừa thành một tích các thừa số bằng nhau, $f$ có dạng như trong @thm:sgn-constant. Vậy $f$ có dấu không đổi trên mỗi khoảng, và cùng dấu với $c$ trên $(r_m, \infty)$. Bây giờ lấy $x$ thuộc khoảng ở bên trái $r_i$, và $y$ thuộc khoảng ở bên phải $r_i$. Với $j \ne i$, nghiệm $r_j$ không nằm giữa $x$ và $y$, nên $x - r_j$ và $y - r_j$ cùng dấu. Khi đó theo @prop:sgn-power, các lũy thừa $(x - r_j)^{k_j}$ và $(y - r_j)^{k_j}$ cũng cùng dấu. Với $j = i$ ta có $x - r_i < 0 < y - r_i$. Theo @prop:sgn-power, $(x - r_i)^{k_i}$ và $(y - r_i)^{k_i}$ trái dấu nếu $k_i$ lẻ, và cùng dương nếu $k_i$ chẵn. Vậy $f(x)$ và $f(y)$ trái dấu khi và chỉ khi $k_i$ lẻ.
:::

Chương 10 cho thấy cùng sự kiện này bằng đồ thị trong @thm:pgr-cross-touch: đồ thị cắt trục $x$ tại một nghiệm có bội lẻ, và tiếp xúc với trục mà không cắt tại một nghiệm có bội chẵn. @fig:sgn-multiplicity cho thấy cả hai trường hợp.

::: example ex:sgn-poly-repeated (Một nghiệm lặp lại)
Giải $x^3 - 3x - 2 > 0$ và $x^3 - 3x - 2 \le 0$.

Trong @pit:rrt-repeated của Chương 9 ta đã tìm được $x^3 - 3x - 2 = (x + 1)^2(x - 2)$. Nghiệm 2 có số mũ lẻ 1, và nghiệm $-1$ có số mũ chẵn 2. Trên $(2, \infty)$ dấu là $+$. Dấu đổi tại 2, nên nó là $-$ trên $(-1, 2)$. Dấu không đổi tại $-1$, nên nó cũng là $-$ trên $(-\infty, -1)$.

| | $(-\infty, -1)$ | $-1$ | $(-1, 2)$ | $2$ | $(2, \infty)$ |
|---|---|---|---|---|---|
| $(x + 1)^2$ | $+$ | $0$ | $+$ | $+$ | $+$ |
| $x - 2$ | $-$ | $-$ | $-$ | $0$ | $+$ |
| tích | $-$ | $0$ | $-$ | $0$ | $+$ |

Tập nghiệm của $x^3 - 3x - 2 > 0$ là $(2, \infty)$, và tập nghiệm của $x^3 - 3x - 2 \le 0$ là $(-\infty, 2]$.
:::

::: figure fig:sgn-multiplicity {fig=s17-sgn-multiplicity width=0.95}
Bên trái: đồ thị của $y = (x + 1)^2(x - 2)$. Dấu không đổi tại nghiệm $-1$ có số mũ 2, và đồ thị tiếp xúc với trục tại đó. Bên phải: đồ thị của $y = (x + 1)^3(x - 2)$. Dấu đổi tại $-1$, và đồ thị cắt trục tại đó.
:::

::: pitfall pit:sgn-lost-point (Bỏ sót một nghiệm cô lập)
Giải $(x - 1)^2(x + 2) \le 0$. Dấu là $-$ trên $(-\infty, -2)$, và $+$ trên $(-2, 1)$ và trên $(1, \infty)$. Một đáp số thường gặp là $(-\infty, -2]$. Nhưng tại $x = 1$ giá trị bằng 0, và $0 \le 0$ là đúng. Tập nghiệm đúng là
$$ (-\infty, -2] \cup \{1\}. $$
Với $\le$ và $\ge$, hãy kiểm tra mọi nghiệm của đa thức, kể cả những nghiệm mà tại đó dấu không đổi.
:::

## Nhân tử bậc hai vô nghiệm

Một số đa thức có những nhân tử bậc 2 mà ta không tách được, vì chúng vô nghiệm. Những nhân tử này không làm đổi dấu.

::: proposition prop:sgn-no-root (Một nhân tử bậc hai vô nghiệm)
Cho $q(x) = ax^2 + bx + d$ với $a > 0$ và $b^2 - 4ad < 0$. Khi đó $q(x) > 0$ với mọi $x$. Vì vậy với mỗi đa thức $g$, các bất phương trình $g(x)q(x) > 0$ và $g(x) > 0$ có cùng tập nghiệm. Điều này cũng đúng khi thay $>$ bởi $<$, $\ge$ hoặc $\le$.
:::

::: proof
Theo @prop:par-sign của S15, $q(x)$ cùng dấu với $a$ với mọi $x$, nên $q(x) > 0$. Bây giờ cố định một số $x$. Nếu $g(x) = 0$, thì $g(x)q(x) = 0$. Nếu $g(x) \ne 0$, thì theo @prop:sgn-product, $g(x)q(x)$ cùng dấu với $g(x)$. Vậy $g(x)q(x)$ và $g(x)$ luôn cùng dấu, và mỗi bất phương trình trong bốn bất phương trình đúng với biểu thức này khi và chỉ khi nó đúng với biểu thức kia.
:::

Nếu $a < 0$ và $b^2 - 4ad < 0$, thì $q(x) < 0$ với mọi $x$. Ta viết $q = -(-q)$ và chuyển dấu trừ vào hằng số $c$, như trong @pit:sgn-reversed-factor.

::: example ex:sgn-poly-quartic (Một nhân tử vô nghiệm)
Giải $x^4 + x^3 < x + 1$.

Bước 1 cho $x^4 + x^3 - x - 1 < 0$. Ta nhóm các hạng tử:
$$ x^4 + x^3 - x - 1 = x^3(x + 1) - (x + 1) = (x + 1)(x^3 - 1) = (x + 1)(x - 1)(x^2 + x + 1). $$
Nhân tử $x^2 + x + 1$ có biệt thức $1 - 4 = -3 < 0$ và hệ số cao nhất 1. Theo @prop:sgn-no-root ta có thể bỏ nó đi. Vậy bất phương trình có cùng tập nghiệm với $(x + 1)(x - 1) < 0$, và theo @prop:dom-two-factors tập nghiệm là $(-1, 1)$. @fig:sgn-quartic cho thấy đồ thị.
:::

::: figure fig:sgn-quartic {fig=s17-sgn-quartic width=0.8}
Đồ thị của $y = x^4 + x^3 - x - 1$ nằm dưới trục $x$ đúng trên khoảng $(-1, 1)$. Đồ thị nét đứt của $y = x^2 + x + 1$ luôn nằm trên trục, nên nhân tử này không làm đổi dấu.
:::

::: example ex:sgn-not-polynomial (Không phải ví dụ: một phân thức)
Bất phương trình $\frac{6}{x} > x - 1$ không phải là một bất phương trình đa thức. Khi chuyển các hạng tử sang vế trái, ta được $\frac{6}{x} - x + 1 > 0$, và vế trái không phải là một đa thức. Để khử mẫu, ta có thể muốn nhân với $x$. Nhưng kết quả phụ thuộc vào dấu của $x$: khi $x < 0$ chiều bất đẳng thức bị đổi (@prop:ine-moves). Mục 3 đưa ra một phương pháp an toàn cho bất phương trình này.
:::

::: check chk:sgn-polynomial
1. Giải $x^3 - 4x \le 0$.
2. Giải $(x - 2)^2(x + 1)^3(x - 5) > 0$.
3. Giải $(x^2 + 2x + 5)(x - 3) \ge 0$.
:::
