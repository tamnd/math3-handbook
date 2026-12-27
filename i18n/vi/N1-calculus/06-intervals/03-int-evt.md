---
title: Định lý giá trị lớn nhất nhỏ nhất
source: content/N1-calculus/06-intervals/03-int-evt.md
source_hash: "dbf35ed4"
translator: agent
reviewed_by: ""
---

Ở trường phổ thông, giá trị lớn nhất của $x(1 - x)$ trên $[0, 1]$ là $\tfrac14$, đạt tại $x = \tfrac12$, và cách làm là cho đạo hàm bằng không. Cách làm này ngầm giả sử rằng giá trị lớn nhất tồn tại. @fig:int-evt-failures vẽ ba hàm trên những khoảng mà ở đó nó không tồn tại. Hàm $1/x$ trên $(0, 1]$ không bị chặn trên. Hàm $x$ trên $(0, 1)$ có cận trên đúng bằng 1, nhưng không có điểm nào cho giá trị 1. Hàm thứ ba xác định trên khoảng đóng $[0, 1]$, nhưng nó nhảy tại đúng điểm mà các giá trị của nó tiến gần đến cận trên đúng.

::: figure fig:int-evt-failures {fig=n1-evt-failures width=1}
Ba hàm không có giá trị lớn nhất. (a) $1/x$ trên $(0, 1]$ liên tục và không bị chặn. (b) $x$ trên $(0, 1)$ liên tục và bị chặn, nhưng cận trên đúng 1 không nằm trong tập giá trị; chấm rỗng đánh dấu đầu mút bị thiếu. (c) Hàm với $f(x) = x$ khi $x < 1$ và $f(1) = 0$ xác định trên $[0, 1]$, và cận trên đúng 1 của nó cũng không phải là một giá trị, vì $f$ nhảy tại 1.
:::

::: definition def:int-extremum (Giá trị lớn nhất và giá trị nhỏ nhất)
Cho $f : D \to \mathbb{R}$ và $c \in D$. Hàm $f$ đạt **giá trị lớn nhất** tại $c$ khi $f(x) \le f(c)$ với mọi $x \in D$, và đạt **giá trị nhỏ nhất** tại $c$ khi $f(x) \ge f(c)$ với mọi $x \in D$. Khi đó số $f(c)$ là giá trị lớn nhất, hay giá trị nhỏ nhất, của $f$ trên $D$.
:::

::: lean def:int-extremum
:::

Giá trị lớn nhất là cận trên đúng của tập các giá trị, khi cận trên đúng này là một giá trị. Định lý dưới đây nói rằng một hàm liên tục trên một khoảng đóng và bị chặn tránh được cả ba thất bại. Chứng minh có hai bước. Bước thứ nhất loại trừ thất bại ở hình (a).

::: lemma lem:int-bounded (Hàm liên tục trên khoảng đóng thì bị chặn)
Cho $f$ liên tục trên $[a, b]$. Khi đó có một số $K$ với $|f(x)| \le K$ với mọi $x \in [a, b]$.
:::

::: proof
Giả sử điều ngược lại. Khi đó với mỗi $n$ có một $x_n \in [a, b]$ với $|f(x_n)| > n$. Dãy $(x_n)$ bị chặn, nên theo @thm:bolzano-weierstrass nó có một dãy con $(x_{n_k})$ có giới hạn $c$. Vì $a \le x_{n_k} \le b$ với mọi $k$, @prop:limit-preserves-le cho $a \le c \le b$. Theo @cor:cont-sequential, $f(x_{n_k}) \to f(c)$. Một dãy hội tụ thì bị chặn (@prop:convergent-bounded), nhưng $|f(x_{n_k})| > n_k \ge k$ với mọi $k$. Đây là một mâu thuẫn.
:::

::: lean lem:int-bounded
:::

Khoảng đóng chỉ tham gia vào chứng minh ở một chỗ: giới hạn $c$ vẫn nằm trong $[a, b]$, nơi $f$ liên tục. Với $1/x$ trên $(0, 1]$, các điểm $x_n = 1/(n + 1)$ có giới hạn $0$, điểm này không thuộc miền xác định.

::: theorem thm:extreme-value (Định lý giá trị lớn nhất nhỏ nhất)
Cho $f$ liên tục trên $[a, b]$. Khi đó $f$ đạt giá trị lớn nhất và giá trị nhỏ nhất trên $[a, b]$: có $c, d \in [a, b]$ với $f(d) \le f(x) \le f(c)$ với mọi $x \in [a, b]$.
:::

::: proof
Theo @lem:int-bounded, tập các giá trị $\{f(x) : x \in [a, b]\}$ bị chặn trên, nên nó có cận trên đúng $M$ (@def:reals-supremum). Với mỗi $n \ge 1$, số $M - 1/n$ không phải là một cận trên (@prop:reals-sup-approx), nên có một $x_n \in [a, b]$ với
$$ M - \frac1n < f(x_n) \le M . $$
Theo @thm:bolzano-weierstrass, một dãy con $(x_{n_k})$ có giới hạn $c$, và $c \in [a, b]$ như trong chứng minh của bổ đề. Theo @cor:cont-sequential, $f(x_{n_k}) \to f(c)$. Các bất đẳng thức $M - 1/n_k < f(x_{n_k}) \le M$ và @prop:limit-preserves-le cho $M \le f(c) \le M$. Vậy $f(c) = M$, và $f$ đạt giá trị lớn nhất tại $c$. Với giá trị nhỏ nhất, áp dụng điều này cho $-f$.
:::

::: lean thm:extreme-value
:::

@fig:int-evt vẽ hai điểm của định lý cho một đa thức bậc ba. Định lý bảo đảm các điểm này tồn tại, nhưng không nói chúng nằm ở đâu.

::: figure fig:int-evt {fig=n1-evt width=0.8}
Hàm $f(x) = 1.2 + 1.5x - 1.1x^2 + 0.2x^3$ trên $[a, b] = [0, 3.3]$. Hàm đạt giá trị lớn nhất $M$ tại $c \approx 0.905$ và giá trị nhỏ nhất $m$ tại $d \approx 2.761$. Các đường nét đứt ở độ cao $M$ và $m$ kẹp toàn bộ đồ thị ở giữa.
:::

::: example ex:int-cubic-extremes (Giá trị lớn nhất mà không cần đạo hàm)
Cho $f(x) = x^3 - 3x$ trên $[-2, 2]$. Định lý nói rằng giá trị lớn nhất và giá trị nhỏ nhất tồn tại. Các phân tích thành nhân tử
$$ 2 - f(x) = (2 - x)(x + 1)^2 , \qquad f(x) + 2 = (x + 2)(x - 1)^2 $$
cho thấy $f(x) \le 2$ và $f(x) \ge -2$ với $x \in [-2, 2]$. Giá trị lớn nhất 2 đạt tại $x = -1$ và tại đầu mút $x = 2$, còn giá trị nhỏ nhất $-2$ đạt tại $x = 1$ và tại đầu mút $x = -2$. Một cách làm chỉ xét các điểm có đạo hàm bằng không sẽ tìm được $-1$ và $1$, và bỏ sót các đầu mút. Ở đây điều đó không gây hại, nhưng với $f(x) = x$ trên $[0, 1]$, giá trị lớn nhất và nhỏ nhất chỉ đạt tại các đầu mút.
:::

Cùng với @cor:int-image-interval, hai định lý gộp lại thành một khẳng định về ảnh.

::: corollary cor:int-image-closed (Ảnh của một khoảng đóng)
Cho $f$ liên tục trên $[a, b]$, với giá trị nhỏ nhất $m$ và giá trị lớn nhất $M$. Khi đó $f([a, b]) = [m, M]$.
:::

::: proof
Các giá trị nằm trong $[m, M]$ theo định nghĩa của $m$ và $M$. Cả $m$ và $M$ đều là giá trị của $f$, và theo @thm:intermediate-value áp dụng trên khoảng giữa hai điểm $d$ và $c$, mỗi số nằm giữa chúng cũng vậy.
:::

::: lean cor:int-image-closed
:::

Mỗi giả thiết của @thm:extreme-value đều cần thiết, và @fig:int-evt-failures cho thấy điều gì hỏng khi thiếu nó. Một khoảng không bị chặn cũng không được: $x$ trên $[0, \infty)$ không có giá trị lớn nhất, còn $1/(1 + x^2)$ trên $[0, \infty)$ có giá trị lớn nhất 1 tại 0 nhưng không có giá trị nhỏ nhất, vì các giá trị của nó tiến về 0 mà không bao giờ đạt tới 0.

::: pitfall pit:int-evt-location
Định lý là một khẳng định về sự tồn tại. Nó không nói rằng giá trị lớn nhất đạt tại một điểm có đạo hàm bằng không, và nó không cho cách tìm giá trị đó. Trên $[a, b]$, giá trị lớn nhất và nhỏ nhất có thể đạt tại các đầu mút, như với $x$ trên $[0, 1]$, hoặc tại những điểm mà $f$ không có đạo hàm, như với $|x|$ trên $[-1, 1]$, có giá trị nhỏ nhất tại 0. Chương 8 liệt kê ba loại điểm cần xét: các đầu mút, các điểm có đạo hàm bằng không, và các điểm không có đạo hàm.
:::

::: check chk:int-evt
1. Hàm $x^2$ có đạt giá trị lớn nhất trên $(-1, 2]$ không? Giá trị nhỏ nhất thì sao? Định lý có áp dụng được không?
2. Cho một hàm liên tục trên $(0, 1)$ đạt cả giá trị lớn nhất và giá trị nhỏ nhất, và một hàm không đạt giá trị nào trong hai giá trị đó.
3. Chứng minh của @thm:extreme-value dùng việc $f$ liên tục tại điểm $c$ ở chỗ nào?
:::
