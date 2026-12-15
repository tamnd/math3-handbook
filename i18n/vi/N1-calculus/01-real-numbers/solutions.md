---
title: Lời giải
source: content/N1-calculus/01-real-numbers/solutions.md
source_hash: "3855cc7b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rationals-not-enough
1. $p = (82/29 + 2)/(41/29 + 2) = 140/99 \approx 1.41414$. Vì $140^2 = 19600 < 19602 = 2 \cdot 99^2$, bình phương của $140/99$ nhỏ hơn 2, nên $140/99 \in A$.
2. Có: $1.415^2 = 2.002225 > 2$, nên mỗi $q \in A$ thỏa $q^2 < 2 < 1.415^2$ và $q < 1.415$. Ánh xạ cho $966/683 \approx 1.41435$, một cận trên nhỏ hơn. Một cận trên đơn giản hơn là $1.4143$, vì $1.4143^2 = 2.00024449$.
3. Có. Tập này là $\{ q \in \mathbb{Q} : -2 < q < 2 \}$, và cận trên nhỏ nhất của nó là số hữu tỉ 2.
:::

::: answer chk:ordered-field
1. O3: cộng $x$ vào hai vế của $0 < 1$.
2. $-1 \le x + 2 \le 1$, tức là $-3 \le x \le -1$.
3. Chẳng hạn $x = 5$ và $y = -4$.
:::

::: answer chk:completeness-axiom
1. Tập này là $\{-1, \tfrac12, -\tfrac13, \tfrac14, \dots\}$. Cận trên đúng của nó là $\tfrac12$ và cận dưới đúng là $-1$; cả hai đều thuộc tập.
2. Nó bị chặn dưới, bởi 0. Nó không bị chặn trên, theo @thm:reals-archimedean.
3. $\sup A = 1$, nên mọi $a$ với $0.99 < a < 1$ đều được, chẳng hạn $a = 0.995$.
:::

::: answer chk:archimedean
1. Ta cần $n > 1/0.0007 \approx 1428.6$, nên $n = 1429$.
2. $\lfloor -0.5 \rfloor = -1$, $\lfloor 7 \rfloor = 7$, $\lfloor 10/3 \rfloor = 3$.
3. Khoảng cách là $0.05$, nên $n$ nhỏ nhất với $1/n < 0.05$ là $n = 21$. Khi đó $nx = 4.2$, $m = 5$, và $q = 5/21 \approx 0.238$.
:::

::: answer chk:real-roots
1. Số $t = x/(1+x)$ thỏa $0 < t < 1$, nên $t^n \le t$, và $t < x$ vì $1 + x > 1$. Vậy $t^n < x$.
2. $m = 1.5$ và $2.25 < 3$, nên khoảng trở thành $[1.5, 2]$. Tiếp theo $m = 1.75$ và $3.0625 \ge 3$, nên khoảng trở thành $[1.5, 1.75]$.
3. Ta cần $2^{-k} < 10^{-6}$. Vì $2^{20} = 1048576$, $k = 20$ bước là đủ.
:::

::: answer chk:nested-intervals
1. $[2.5, 3.5]$ và $(-2, 2)$.
2. Tập $\{0\}$: 0 nằm trong mỗi khoảng, và độ dài $2/n$ trở nên nhỏ hơn mọi $\varepsilon > 0$.
3. $[0.6, 0.7]$, $[0.66, 0.67]$ và $[0.666, 0.667]$.
:::

::: answer chk:reals-uncountable
1. Các phần ba của $I_4 = [\tfrac{90}{243}, \tfrac{93}{243}]$ có độ dài $\tfrac{1}{243}$, và $0.38$ nằm trong phần ba cuối, $[\tfrac{92}{243}, \tfrac{93}{243}] \approx [0.3786, 0.3827]$. Vậy $I_5$ là phần ba đầu, $[\tfrac{90}{243}, \tfrac{91}{243}]$.
2. Các phần ba là khoảng đóng, và hai phần ba kề nhau có chung một đầu mút, nên $x_n$ có thể là đầu mút đó. Phần ba đầu và phần ba cuối không giao nhau, nên $x_n$ không nằm trong cả ba.
3. Có. Liệt kê các số hữu tỉ $q \ge 0$ thành $q_1, q_2, \dots$; khi đó $\sqrt{q_1}, -\sqrt{q_1}, \sqrt{q_2}, -\sqrt{q_2}, \dots$ liệt kê mọi nghiệm.
:::

::: answer chk:constructions-of-r
1. Không. Quy tắc 3 bị vi phạm: 1 là phần tử lớn nhất của tập.
2. Lát cắt $(r + s)^*$.
3. Ở bước chứng minh $x$ là cận trên đúng của các số hữu tỉ nhỏ hơn nó: với mỗi $\varepsilon > 0$ có một số hữu tỉ nằm giữa $x - \varepsilon$ và $x$.
:::

## Bài tập

::: solution exr:reals-abs-inequalities
1. $-3 < x + 1 < 3$, nên $x \in (-4, 2)$.
2. $3x - 2 \ge 4$ hoặc $3x - 2 \le -4$, nên $x \ge 2$ hoặc $x \le -\tfrac23$: tập $(-\infty, -\tfrac23] \cup [2, \infty)$.
3. Cả hai vế đều không âm, nên bình phương: $x^2 < x^2 - 8x + 16$, tức là $x < 2$. Tập nghiệm là $(-\infty, 2)$: các điểm gần 0 hơn gần 4.
4. Với $x \ge 1$, tổng bằng $2x + 1 \le 5$, nên $x \le 2$. Với $-2 \le x < 1$, tổng bằng $(1 - x) + (x + 2) = 3 \le 5$, luôn đúng. Với $x < -2$, tổng bằng $-2x - 1 \le 5$, nên $x \ge -3$. Tập nghiệm là $[-3, 2]$.
:::

::: solution exr:reals-sup-inf-sets
1. $\sup = 1 = \max$. $\inf = 0$ theo @cor:reals-one-over-n, và 0 không thuộc tập, nên không có phần tử nhỏ nhất.
2. Các phần tử là $1 - 2/(n + 1)$. $\inf = 0 = \min$, tại $n = 1$. $\sup = 1$: mỗi phần tử đều nhỏ hơn 1, và với $b < 1$ có $n$ với $2/(n+1) < 1 - b$. Không có phần tử lớn nhất.
3. $x^2 < 3x$ nghĩa là $x(x - 3) < 0$, tức là $0 < x < 3$. Vậy $\sup = 3$ và $\inf = 0$, và không số nào trong hai số đó thuộc tập.
4. Các phần tử với $n$ chẵn là $1 - 1/n$, có cận trên đúng bằng 1, và các phần tử với $n$ lẻ là $-(1 - 1/n)$, có cận dưới đúng bằng $-1$. Vậy $\sup = 1$ và $\inf = -1$, và không số nào đạt được.
5. $x^3 < 8$ nghĩa là $x < 2$, vì $t \mapsto t^3$ tăng. Vậy $\sup = 2$, không đạt được, và tập này không bị chặn dưới: nó không có cận dưới đúng.
:::

::: solution exr:reals-order-axioms
1. O4 với $z = x > 0$ áp dụng cho $x < 1$ cho $x \cdot x < 1 \cdot x$, nên $x^2 < x$. Phần 3 của @prop:reals-order-rules cho $x^2 > 0$, vì $x \neq 0$.
2. O3 áp dụng cho $x < y$ cho $x + x < x + y$ (cộng $x$) và $x + y < y + y$ (cộng $y$). Ở đây $2 = 1 + 1 > 0$, nên $\tfrac12 > 0$ theo phần 5. O4 với $z = \tfrac12$ cho $x < (x + y)/2 < y$.
3. Giả sử $x \ge y$. Nếu $y = 0$ thì $y^2 = 0 \le x^2$. Nếu $y > 0$ thì $x > 0$, và O4 cho $x \cdot x \ge y \cdot x$ và $x \cdot y \ge y \cdot y$, nên $x^2 \ge y^2$ theo O2. Cả hai trường hợp đều mâu thuẫn với $x^2 < y^2$, nên $x < y$ theo O1.
:::

::: solution exr:reals-floor
1. $3$, $-4$, $14$ (vì $100/7 \approx 14.29$) và $-15$.
2. Đặt $k = \lfloor x \rfloor$. Khi đó $k \le x < k + 1$, nên $k + n \le x + n < k + n + 1$. Số nguyên $k + n$ có tính chất định nghĩa $\lfloor x + n \rfloor$, nên nó bằng $\lfloor x + n \rfloor$.
3. $x = y = 0.5$: $\lfloor x + y \rfloor = 1$ và $\lfloor x \rfloor + \lfloor y \rfloor = 0$.
:::

::: solution exr:reals-sup-sum
Đặt $s = \sup A$ và $t = \sup B$. Mỗi $a + b$ với $a \in A$, $b \in B$ thỏa $a + b \le s + t$, nên $s + t$ là một cận trên của $A + B$. Cho $\varepsilon > 0$. Theo @prop:reals-sup-approx có $a \in A$ với $a > s - \varepsilon/2$ và $b \in B$ với $b > t - \varepsilon/2$. Khi đó $a + b > s + t - \varepsilon$. Lại theo @prop:reals-sup-approx, $s + t = \sup (A + B)$.
:::

::: solution exr:reals-irrationals-dense
Vì $\sqrt{2} > 0$, ta có $x/\sqrt{2} < y/\sqrt{2}$. Nếu $0$ không nằm trong $(x/\sqrt{2}, y/\sqrt{2})$, gọi $q$ là một số hữu tỉ trong khoảng này; ngược lại, gọi $q$ là một số hữu tỉ trong $(0, y/\sqrt{2})$. Trong cả hai trường hợp $q \neq 0$ và $x < q\sqrt{2} < y$. Số $z = q\sqrt{2}$ là số vô tỉ: nếu $z = r$ là số hữu tỉ thì $\sqrt{2} = r/q$ sẽ là số hữu tỉ.
:::

::: solution exr:reals-reverse-triangle
Theo @thm:reals-triangle, $\lvert x \rvert = \lvert (x - y) + y \rvert \le \lvert x - y \rvert + \lvert y \rvert$, nên $\lvert x \rvert - \lvert y \rvert \le \lvert x - y \rvert$. Đổi vai trò $x$ và $y$: $\lvert y \rvert - \lvert x \rvert \le \lvert x - y \rvert$. Phần 4 của @prop:reals-abs-rules nối hai bất đẳng thức lại. Với $x = 1$, $y = -1$, vế trái bằng 0 và vế phải bằng 2. Dấu bằng xảy ra khi và chỉ khi $x$ và $y$ nằm cùng một phía của 0, tức là $xy \ge 0$.
:::

::: solution exr:reals-sup-scaled
Cho $c > 0$ và $s = \sup A$. Từ $a \le s$ suy ra $ca \le cs$, nên $cs$ là một cận trên của $cA$. Nếu $b$ là một cận trên của $cA$ thì $b/c$ là một cận trên của $A$, nên $s \le b/c$ và $cs \le b$. Vậy $\sup(cA) = cs$.

Cho $c < 0$ và $t = \inf A$. Từ $a \ge t$ suy ra $ca \le ct$ theo phần 4 của @prop:reals-order-rules, nên $ct$ là một cận trên của $cA$. Nếu $b$ là một cận trên của $cA$ thì $ca \le b$ cho $a \ge b/c$ với mỗi $a$, nên $b/c$ là một cận dưới của $A$ và $b/c \le t$. Nhân với $c < 0$: $b \ge ct$. Vậy $\sup(cA) = ct$.
:::

::: solution exr:reals-epsilon-room
1. Giả sử $x > y$ và lấy $\varepsilon = (x - y)/2 > 0$. Khi đó $x \le y + (x - y)/2$ cho $(x - y)/2 \le 0$, mâu thuẫn. Vậy $x \le y$.
2. Từ $x - y < \varepsilon$ với mọi $\varepsilon$, phần 1 cho $x \le y$; từ $y - x < \varepsilon$, nó cho $y \le x$. Vậy $x = y$.
3. Có. Chứng minh chỉ dùng $\varepsilon = (x - y)/2$, là số hữu tỉ khi $x$ và $y$ hữu tỉ.
:::

::: solution exr:reals-complex-not-ordered
Giả sử $\mathbb{C}$ có một thứ tự như vậy. Vì $i \neq 0$, phần 3 của @prop:reals-order-rules cho $i^2 > 0$, tức là $-1 > 0$. Phần 3 cũng cho $1 > 0$, và phần 2 biến nó thành $-1 < 0$. O1 không cho phép cả $-1 > 0$ lẫn $-1 < 0$.
:::

::: solution exr:reals-interval-uncountable
Ánh xạ $f(t) = a + (b - a)t$ là một song ánh từ $[0, 1]$ lên $[a, b]$, với ánh xạ ngược $x \mapsto (x - a)/(b - a)$. Nếu $x_1, x_2, \dots$ liệt kê được $[a, b]$ thì $f^{-1}(x_1), f^{-1}(x_2), \dots$ sẽ liệt kê được $[0, 1]$, điều mà @thm:reals-uncountable không cho phép. Nếu $y_1, y_2, \dots$ liệt kê được $(a, b)$ thì $a, b, y_1, y_2, \dots$ sẽ liệt kê được $[a, b]$. Vậy cả hai khoảng đều không đếm được.
:::

::: solution exr:reals-sqrt-digits
1. Để chắc chắn có 30 chữ số, ta muốn một khoảng ngắn hơn $10^{-32}$. Vì $2^{-107} \approx 6.2 \cdot 10^{-33}$, 107 bước là đủ. Kết quả là $\sqrt{2} = 1.414213562373095048801688724210$, làm tròn ở chữ số thứ 30. Bài kiểm thử `TestSqrtDigits` trong phần ví dụ kiểm tra giá trị này.
2. Căn bậc ba của 2 là $1.25992104989487316477$, làm tròn ở chữ số thứ 20. Khoảng $[1, 2]$ dùng được làm điểm xuất phát, vì $1 < 2 \le 8$.
3. Sau 10, 50 và 100 bước, đầu mút trái có mẫu số gồm 3, 16 và 30 chữ số: $2^7$, $2^{50}$ và $2^{99}$. Số chữ số tăng tỉ lệ với số bước, khoảng $\log_{10} 2 \approx 0.3$ chữ số cho mỗi bước.
:::

::: hint exr:reals-bisection-proof
Các bước giữ nguyên $a_k^2 < x \le b_k^2$, và $a_k \le y \le b_k$ cho $a_k^2 \le y^2 \le b_k^2$. Vậy cả $x$ và $y^2$ đều nằm trong $[a_k^2, b_k^2]$, và $\lvert y^2 - x \rvert \le b_k^2 - a_k^2 = (b_k - a_k)(b_k + a_k) \le 2(1 + x)^2 / 2^k$. Kết thúc bằng @exr:reals-epsilon-room.
:::

::: hint exr:reals-nested-implies-complete
Giữ điều kiện “$a_k$ không phải là cận trên của $A$, còn $b_k$ là một cận trên” trong khi chia đôi. Tính chất Archimedes làm cho $(b - a)/2^k$ nhỏ hơn mọi $\varepsilon > 0$, nên các khoảng gặp nhau tại một điểm $s$. Nếu có $a \in A$ với $a > s$ thì một khoảng ngắn $[a_k, b_k]$ quanh $s$ sẽ cho $b_k < a$. Nếu có một cận trên $b$ nhỏ hơn $s$ thì $a_k > b$ khi $k$ đủ lớn, và $a_k$ sẽ là một cận trên.
:::

::: hint exr:reals-rational-functions
Với phần 1, hệ số cao nhất của $rp$ là tích các hệ số cao nhất của $r$ và của $p$. Với phần 2, tập các phần tử dương đóng với phép cộng và phép nhân, và với mỗi $f \neq 0$ có đúng một trong hai phần tử $f$, $-f$ là dương; O1 đến O4 suy ra từ hai sự kiện này. Với phần 3, $t - n$ có hệ số cao nhất bằng 1. Nếu $g$ là một cận trên nhỏ nhất của $\mathbb{N}$ thì $g - 1$ cũng là một cận trên.
:::

::: hint exr:reals-diagonal
Các chữ số của $y$ là 4 và 5, nên quy tắc cắt bỏ của @sec:nested-intervals cho đúng các chữ số này với $y$. Quy tắc cắt bỏ cho mỗi số một khai triển. Nếu $y = x_n$ thì hai khai triển phải bằng nhau, nhưng chúng khác nhau ở vị trí thứ $n$. Không có điều kiện này, $y = 0.1999\dots$ và $x_n = 0.2000\dots$ có thể là cùng một số với hai dãy chữ số khác nhau.
:::

::: hint exr:reals-unique-outline
Với phần 1, dùng $\phi(0) = \phi(0 + 0)$ và $\phi(x) + \phi(-x) = \phi(0)$. Với phần 2, trước hết $\phi(n) = n$ với $n \in \mathbb{N}$ bằng quy nạp, sau đó $n \phi(m/n) = \phi(m)$. Với phần 3, nếu $x \ge 0$ thì $x = (\sqrt{x})^2$ và $\phi(x) = \phi(\sqrt{x})^2 \ge 0$. Nếu $\phi(x) < x$ với một $x$ nào đó, chọn một số hữu tỉ $q$ với $\phi(x) < q < x$ và áp dụng $\phi$ cho $q < x$.
:::

::: hint exr:reals-dedekind
Định nghĩa $\alpha < \beta$ là $\alpha \subsetneq \beta$, và kiểm tra O1 trước: trong hai lát cắt, có một lát cắt chứa lát cắt kia. Phần tử đối của $\alpha$ là tập các $p$ sao cho có một số hữu tỉ $r > 0$ với $-p - r \notin \alpha$. Định nghĩa tích của các lát cắt dương trước, như ở @sec:constructions-of-r, rồi mở rộng theo dấu. Chứng minh tính đầy đủ dùng hợp của các lát cắt.
:::
