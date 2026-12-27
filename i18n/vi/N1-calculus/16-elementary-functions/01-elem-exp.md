---
title: Hàm mũ
source: content/N1-calculus/16-elementary-functions/01-elem-exp.md
source_hash: "14c04c77"
translator: agent
reviewed_by: ""
---

Ở phổ thông, $e^x$ là “số $e$ nhân với chính nó $x$ lần”. Điều này có nghĩa với $x = 3$, và nhờ căn thức cũng có nghĩa với $x = \tfrac23$, nhưng không có nghĩa với $x = \sqrt 2$. Ta bắt đầu từ đầu kia. Ta định nghĩa một hàm bằng một chuỗi hội tụ với mọi số thực $x$, và chứng minh các quy tắc của nó từ chuỗi. Chỉ sau đó ta mới chỉ ra rằng nó trùng với $e^x$ ở những chỗ mà $e^x$ đã có nghĩa.

::: definition def:exp (Hàm mũ)
**Hàm mũ** $\exp : \mathbb{R} \to \mathbb{R}$ là
$$ \exp x = \sum_{n=0}^\infty \frac{x^n}{n!} = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \frac{x^4}{24} + \cdots . $$ {#eq:elem-exp-series}
:::

::: lean def:exp
:::

Chuỗi này hội tụ tuyệt đối với mọi $x$. Với $x = 0$, nó là $1 + 0 + 0 + \cdots = 1$. Với $x \ne 0$, các số hạng $a_n = |x|^n/n!$ có tỉ số $a_{n+1}/a_n = |x|/(n + 1) \to 0$, nên $\sum a_n$ hội tụ theo @thm:ratio-test. Vậy $\exp$ xác định trên toàn bộ $\mathbb{R}$, và $\exp 0 = 1$.

Các tổng riêng $P_n(x) = \sum_{k=0}^n x^k/k!$ là những đa thức. @fig:elem-exp-partial-sums cho thấy chúng tiến sát $\exp$ như thế nào. Gần 0, chỉ vài số hạng là đủ. Xa 0, ta cần nhiều số hạng, vì các số hạng $|x|^k/k!$ lúc đầu tăng và chỉ bắt đầu giảm khi $k > |x|$.

::: figure fig:elem-exp-partial-sums {fig=n1-exp-partial-sums width=1}
Các tổng riêng $P_1, P_2, P_3$ và $P_6$ của chuỗi mũ (màu đen) và $\exp$ (tô màu) trên $[-4, 3]$. Gần 0, tất cả đều gần trùng với $\exp$. $P_6$ gần $\exp$ trên phần lớn khung hình, nhưng tại $x = -4$ nó bằng $2.16$, trong khi $\exp(-4) = 0.018$.
:::

## Quy tắc cộng

Tính chất chính của $\exp$ biến một tổng thành một tích. Chương 4 đã làm phần việc này trong @ex:ser-cauchy-exp, bằng tích Cauchy.

::: theorem thm:exp-add (Quy tắc cộng)
Với mọi số thực $x$ và $y$,
$$ \exp(x + y) = \exp x \cdot \exp y . $$ {#eq:elem-exp-add}
:::

::: proof
Cả hai chuỗi đều hội tụ tuyệt đối, nên theo @thm:cauchy-product, tích của chúng là tổng của tích Cauchy $\sum c_n$, với
$$ c_n = \sum_{k=0}^n \frac{x^k}{k!} \cdot \frac{y^{n-k}}{(n-k)!} = \frac{1}{n!} \sum_{k=0}^n \binom{n}{k} x^k y^{n-k} = \frac{(x + y)^n}{n!} , $$
theo định lý nhị thức. Tổng của các $c_n$ này là $\exp(x + y)$.
:::

::: lean thm:exp-add
:::

Nhiều sự kiện suy ra từ @eq:elem-exp-add mà không cần gì thêm.

::: proposition prop:elem-exp-positive (Dấu và thứ tự)
1. $\exp x \cdot \exp(-x) = 1$, nên $\exp x \ne 0$ và $\exp(-x) = 1/\exp x$.
2. $\exp x > 0$ với mọi $x$, và $\exp x \ge 1 + x$ với mọi $x$.
3. $\exp$ tăng ngặt trên $\mathbb{R}$.
4. $\exp(n x) = (\exp x)^n$ với mọi số nguyên $n$.
:::

::: proof
1. Theo @thm:exp-add, $\exp x \cdot \exp(-x) = \exp 0 = 1$.
2. Với $x \ge 0$, mọi số hạng của chuỗi đều không âm, nên $\exp x \ge 1 + x \ge 1 > 0$. Với $x < 0$, $\exp x = 1/\exp(-x) > 0$. Với bất đẳng thức khi $x < 0$: nếu $x \le -1$ thì $1 + x \le 0 < \exp x$. Nếu $-1 < x < 0$, các số hạng sau $1 + x$ là $x^2/2 + x^3/6 + \cdots$, một chuỗi đan dấu có các số hạng giảm theo giá trị tuyệt đối. Theo @thm:alternating-series-test, tổng của nó nằm giữa hai tổng riêng $x^2/2$ và $x^2/2 + x^3/6 = \tfrac{x^2}{6}(3 + x) > 0$, nên nó dương.
3. Cho $h > 0$. Khi đó $\exp h \ge 1 + h > 1$, nên $\exp(x + h) = \exp x \cdot \exp h > \exp x$, vì $\exp x > 0$.
4. Với $n \ge 0$, đây là phép quy nạp theo $n$ cùng với @thm:exp-add. Với $n < 0$, dùng phần 1.
:::

::: lean prop:elem-exp-positive
:::

## Giá trị tại 1 là e

Chương 3 định nghĩa số Euler là $e = \lim (1 + 1/n)^n$ (@def:euler-number). Chuỗi cho cùng một số, và nhanh hơn nhiều.

::: proposition prop:elem-exp-one (exp 1 = e)
$$ \exp 1 = \sum_{k=0}^\infty \frac{1}{k!} = e . $$
:::

::: proof
Đặt $e_n = (1 + 1/n)^n$. Định lý nhị thức cho
$$ e_n = \sum_{k=0}^n \binom{n}{k} \frac{1}{n^k} = \sum_{k=0}^n \frac{1}{k!} \cdot \frac{n}{n} \cdot \frac{n - 1}{n} \cdots \frac{n - k + 1}{n} = \sum_{k=0}^n \frac{1}{k!} \Bigl(1 - \frac1n\Bigr) \cdots \Bigl(1 - \frac{k - 1}{n}\Bigr) . $$ {#eq:elem-en-binomial}
Mỗi thừa số $1 - j/n$ nằm trong $[0, 1]$, nên $e_n \le \sum_{k=0}^n 1/k! \le \exp 1$. Qua giới hạn, $e \le \exp 1$.

Với chiều ngược lại, cố định $m$. Với $n \ge m$, bỏ các số hạng có $k > m$ khỏi @eq:elem-en-binomial; chúng đều không âm. Vậy
$$ e_n \ge \sum_{k=0}^m \frac{1}{k!} \Bigl(1 - \frac1n\Bigr) \cdots \Bigl(1 - \frac{k - 1}{n}\Bigr) . $$
Vế phải là một tổng hữu hạn, và mỗi thừa số dần tới 1 khi $n \to \infty$. Theo @thm:limit-algebra, và vì qua giới hạn bất đẳng thức không ngặt được giữ nguyên, $e \ge \sum_{k=0}^m 1/k!$. Điều này đúng với mọi $m$, nên $e \ge \exp 1$.
:::

::: lean prop:elem-exp-one
:::

Các tổng riêng của $\sum 1/k!$ tiến tới $e$ rất nhanh. Tổng đến $k = 5$ là $2.716667$, với sai số $1.6 \times 10^{-3}$; tổng đến $k = 10$ là $2.7182818011$, với sai số $2.7 \times 10^{-8}$; tổng đến $k = 14$ có sai số $8.2 \times 10^{-13}$. So sánh với $e_{1000} = 2.71692$, chỉ đúng hai chữ số thập phân.

Bây giờ $\exp$ trùng với các lũy thừa của $e$ mà ở phổ thông đã định nghĩa. Theo phần 4 của @prop:elem-exp-positive, $\exp n = e^n$ với mỗi số nguyên $n$. Với một số hữu tỉ $p/q$ có $q \ge 1$, phần 4 cho $(\exp(p/q))^q = \exp p = e^p$. Vậy $\exp(p/q)$ là một số dương có lũy thừa bậc $q$ bằng $e^p$. Theo @thm:reals-nth-root, chỉ có một số như vậy, đó là $e^{p/q}$. Vậy
$$ \exp r = e^r \quad\text{với mọi số hữu tỉ } r . $$ {#eq:elem-exp-rational}
Với $x$ vô tỉ, $e^x$ chưa có nghĩa nào từ trước, và ta lấy $\exp x$ làm định nghĩa của nó. Từ đây, $e^x$ và $\exp x$ là hai tên gọi của cùng một hàm. Mục 3 mở rộng điều này cho mọi cơ số.

## Đạo hàm

::: theorem thm:exp-derivative (Đạo hàm của exp)
$\exp$ khả vi trên $\mathbb{R}$, và $\exp' = \exp$.
:::

::: proof
Trước hết xét tại 0. Với $0 < |h| \le 1$,
$$ |\exp h - 1 - h| = \Bigl| \sum_{k=2}^\infty \frac{h^k}{k!} \Bigr| \le h^2 \sum_{k=2}^\infty \frac{|h|^{k-2}}{k!} \le h^2 \sum_{k=2}^\infty \frac{1}{k!} = h^2 (e - 2) < h^2 , $$ {#eq:elem-exp-near-zero}
theo @prop:elem-exp-one và $e < 3$ của @eq:cpl-e-bounds. Chia cho $|h|$: $|(\exp h - 1)/h - 1| < |h|$, nên $(\exp h - 1)/h \to 1$ khi $h \to 0$. Tại một $x$ bất kỳ, @thm:exp-add cho
$$ \frac{\exp(x + h) - \exp x}{h} = \exp x \cdot \frac{\exp h - 1}{h} \to \exp x . $$
:::

::: lean thm:exp-derivative
:::

Kết quả này cũng suy ra từ @thm:power-series-differentiable của Chương 15, định lý cho phép lấy đạo hàm từng số hạng của một chuỗi lũy thừa: đạo hàm của $\sum x^n/n!$ là $\sum n x^{n-1}/n! = \sum x^{n-1}/(n-1)!$, chính là chuỗi ban đầu. Chứng minh trực tiếp ở trên cho thấy ý tưởng trong một trường hợp. Vì một hàm khả vi thì liên tục, $\exp$ liên tục.

::: proposition prop:elem-exp-image (Ảnh của exp)
$\exp x \to \infty$ khi $x \to \infty$, và $\exp x \to 0$ khi $x \to -\infty$. Ảnh của $\exp$ là $(0, \infty)$.
:::

::: proof
$\exp x \ge 1 + x$ cho giới hạn thứ nhất, và $\exp x = 1/\exp(-x)$ cho giới hạn thứ hai. Theo @cor:int-image-interval, ảnh là một khoảng; nó nằm trong $(0, \infty)$, và chứa những số lớn bao nhiêu tùy ý và gần 0 bao nhiêu tùy ý. Vậy nó là $(0, \infty)$.
:::

::: lean prop:elem-exp-image
:::

::: check chk:elem-exp
1. Tính $P_4(1)$ và $P_4(-1)$, rồi so sánh chúng với $e = 2.71828$ và $1/e = 0.36788$.
2. Dùng @thm:exp-add để chứng minh $\exp(x - y) = \exp x / \exp y$.
3. Tìm đạo hàm của $\exp(3x^2)$, và cho biết bạn dùng quy tắc nào.
:::
