---
title: Hội tụ điểm và những gì nó làm mất
source: content/N1-calculus/14-function-series/01-fs-pointwise.md
source_hash: "15e619d1"
translator: agent
reviewed_by: ""
---

Các tổng riêng của chuỗi hình học là các đa thức $s_n(x) = 1 + x + \cdots + x^{n-1}$. Theo @prop:ser-geometric, với mỗi $x$ cố định thỏa $|x| < 1$, các số $s_n(x)$ dần tới $1/(1 - x)$. Vậy ta có một dãy hàm $s_1, s_2, s_3, \dots$, và tại mỗi điểm của $(-1, 1)$, các giá trị của chúng tạo thành một dãy số hội tụ. Định nghĩa đầu tiên đòi hỏi đúng điều này.

::: definition def:pointwise-convergence (Hội tụ điểm)
Cho $D \subseteq \mathbb{R}$, và cho các hàm $f_n : D \to \mathbb{R}$ với $n = 1, 2, 3, \dots$ và $f : D \to \mathbb{R}$. Dãy $(f_n)$ **hội tụ điểm** về $f$ trên $D$ nếu $f_n(x) \to f(x)$ với mỗi $x \in D$. Viết đầy đủ theo @def:sequence-limit: với mỗi $x \in D$ và mỗi $\varepsilon > 0$, có một $N$ sao cho
$$ |f_n(x) - f(x)| < \varepsilon \quad\text{với mọi } n \ge N . $$ {#eq:fs-pointwise}
Khi đó $f$ là giới hạn điểm của $(f_n)$, và ta viết $f_n \to f$ trên $D$.
:::

::: lean def:pointwise-convergence
:::

Số $N$ trong @eq:fs-pointwise có thể phụ thuộc vào $\varepsilon$ và vào $x$. Giới hạn điểm là duy nhất, vì giới hạn của mỗi dãy số $f_n(x)$ là duy nhất.

::: example ex:fs-pointwise (Giới hạn điểm)
1. $f_n(x) = x^n$ trên $[0, 1]$. Với $0 \le x < 1$, $x^n \to 0$ theo @prop:geometric-sequence-limit, và $1^n = 1$. Vậy giới hạn là $f(x) = 0$ với $0 \le x < 1$ và $f(1) = 1$, chính là hàm của @fig:fs-xn-pointwise. Số $N$ phụ thuộc vào $x$: $x^n < 0.1$ đúng từ $n = 4$ trở đi tại $x = 0.5$, từ $n = 22$ trở đi tại $x = 0.9$, và từ $n = 230$ trở đi tại $x = 0.99$.
2. $f_n(x) = x/n$ trên $\mathbb{R}$. Với mỗi $x$ cố định, $x/n \to 0$, nên $f_n \to 0$ trên $\mathbb{R}$.
3. $s_n(x) = 1 + x + \cdots + x^{n-1}$ trên $(-1, 1)$. Ở đây $s_n \to f$ với $f(x) = 1/(1 - x)$.
:::

Một phản ví dụ: $f_n(x) = x^n$ trên $[0, 2]$ không hội tụ điểm, vì $x^n \to \infty$ với $x > 1$. Trên $[-1, 1]$, dãy này cũng không hội tụ, vì $(-1)^n$ không có giới hạn. Miền xác định là một phần của mệnh đề.

Các bất đẳng thức tại từng điểm được truyền sang giới hạn. Đây là phần cấu trúc mà hội tụ điểm giữ được.

::: proposition prop:fs-pointwise-keeps (Những gì giới hạn điểm giữ được)
Cho $f_n \to f$ và $g_n \to g$ theo từng điểm trên $D$.

1. $f_n + g_n \to f + g$ và $f_n g_n \to fg$ theo từng điểm trên $D$.
2. Nếu $f_n(x) \le g_n(x)$ với mọi $n$ và mọi $x \in D$, thì $f(x) \le g(x)$ với mọi $x \in D$.
3. Nếu mỗi $f_n$ tăng trên $D$, thì $f$ tăng trên $D$.
:::

::: proof
Cố định $x \in D$. Phần 1 là @thm:limit-algebra áp dụng cho các dãy $(f_n(x))$ và $(g_n(x))$. Phần 2 là @prop:limit-preserves-le áp dụng cho cùng các dãy đó. Với phần 3, lấy $x < y$ trong $D$. Khi đó $f_n(x) \le f_n(y)$ với mọi $n$, và phần 2, áp dụng cho hai điểm này, cho $f(x) \le f(y)$.
:::

::: lean prop:fs-pointwise-keeps
:::

Bất đẳng thức ngặt thì không được truyền sang: $x^n > 0$ với $x \in (0, 1)$ và mọi $n$, nhưng giới hạn ở đó bằng 0. Ba tính chất khác bị mất, và mỗi sự mất mát có một ví dụ đơn giản.

Thứ nhất là mất tính liên tục. Mỗi hàm $x^n$ liên tục trên $[0, 1]$, nhưng giới hạn điểm không liên tục tại 1. Sự mất mát này là câu hỏi về thứ tự của hai giới hạn. Lấy giới hạn theo $x$ trước rồi theo $n$ sau, và ngược lại:
$$ \lim_{n \to \infty} \lim_{x \to 1^-} x^n = \lim_{n \to \infty} 1 = 1 , \qquad \lim_{x \to 1^-} \lim_{n \to \infty} x^n = \lim_{x \to 1^-} 0 = 0 . $$ {#eq:fs-two-orders}
Nếu giới hạn liên tục tại 1, hai kết quả sẽ bằng nhau.

Thứ hai là mất tích phân. Với $n \ge 1$, gọi $g_n$ là hàm lều trên $[0, 1/n]$ có đỉnh cao $2n$ tại $1/(2n)$:
$$ g_n(x) = \begin{cases} 4n^2 x & 0 \le x \le \tfrac{1}{2n} , \\ 4n - 4n^2 x & \tfrac{1}{2n} \le x \le \tfrac1n , \\ 0 & \tfrac1n \le x \le 1 . \end{cases} $$
Mỗi $g_n$ liên tục, và đồ thị của nó giới hạn một tam giác có đáy $1/n$ và chiều cao $2n$, nên $\int_0^1 g_n = 1$ theo nghĩa của @def:riemann-integral. Nhưng $g_n \to 0$ theo từng điểm trên $[0, 1]$: $g_n(0) = 0$ với mọi $n$, và với $x > 0$ ta có $g_n(x) = 0$ ngay khi $1/n \le x$. Vậy
$$ \lim_{n \to \infty} \int_0^1 g_n = 1 \ne 0 = \int_0^1 \lim_{n \to \infty} g_n . $$
@fig:fs-moving-bump vẽ các hàm lều và giá trị của chúng tại một điểm.

::: figure fig:fs-moving-bump {fig=n1-moving-bump width=1}
(a) Các hàm lều $g_1$, $g_2$ và $g_4$. Mỗi hàm cao gấp đôi và hẹp bằng một nửa hàm trước, nên hàm nào cũng có diện tích 1. (b) Các giá trị $g_n(0.3)$ với $n = 1, \dots, 10$: chúng là $1.2$, $3.2$, $1.2$ rồi bằng 0, vì $0.3$ nằm ngoài $[0, 1/n]$ khi $n \ge 4$. Các tích phân luôn nằm trên đường nét đứt ở mức 1.
:::

Thứ ba là mất đạo hàm. Cho $f_n(x) = x^n/n$ trên $[0, 1]$. Khi đó $0 \le f_n(x) \le 1/n$, nên $f_n \to 0$. Theo đạo hàm của @def:derivative, $f_n'(x) = x^{n-1}$. Dãy này dần tới hàm có bước nhảy của ví dụ thứ nhất, và tại $x = 1$ ta có $f_n'(1) = 1$ với mọi $n$, trong khi hàm giới hạn 0 có đạo hàm bằng 0. Vậy giới hạn của các đạo hàm không phải là đạo hàm của giới hạn.

::: pitfall pit:fs-n-depends-on-x
Trong @eq:fs-pointwise, số $N$ được chọn sau $x$. Đừng giả sử rằng một $N$ dùng được cho mọi $x$. Với $x^n$ trên $[0, 1)$ và $\varepsilon = 0.1$, không có $N$ nào dùng được tại mọi điểm: với mỗi $N$, điểm $x = 0.1^{1/N}$ nằm trong $[0, 1)$ và có $x^N = 0.1$. Trong cả ba sự mất mát ở trên, các chứng minh sai đều sai ở đúng bước này.
:::

::: check chk:fs-pointwise
1. Tìm giới hạn điểm của $f_n(x) = \dfrac{nx}{1 + nx}$ trên $[0, \infty)$. Giới hạn đó có liên tục không?
2. Tìm giới hạn điểm của $f_n(x) = \dfrac{1}{1 + nx^2}$ trên $\mathbb{R}$.
3. Cho một dãy hàm liên tục trên $[0, 1]$ dần tới 0 tại mỗi điểm và có $\int_0^1 f_n = n$ với mỗi $n$.
:::
