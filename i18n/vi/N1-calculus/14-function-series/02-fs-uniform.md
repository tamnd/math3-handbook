---
title: Hội tụ đều
source: content/N1-calculus/14-function-series/02-fs-uniform.md
source_hash: "c7d06264"
translator: agent
reviewed_by: ""
---

Với $f_n(x) = x/n$ trên $[0, 1]$, một cận dùng được cho mọi điểm: $|f_n(x) - 0| \le 1/n$ với mọi $x \in [0, 1]$. Vậy với $\varepsilon > 0$, mỗi $N > 1/\varepsilon$ đều dùng được tại mọi điểm cùng lúc. Với $x^n$ trên $[0, 1)$, @pit:fs-n-depends-on-x đã chỉ ra rằng không có một $N$ chung nào dùng được. Khác biệt lại nằm ở thứ tự của các lượng từ, như với tính liên tục đều ở Chương 6.

::: definition def:uniform-convergence (Hội tụ đều)
Cho $f_n, f : D \to \mathbb{R}$. Dãy $(f_n)$ **hội tụ đều** về $f$ trên $D$ nếu với mỗi $\varepsilon > 0$, có một $N$ sao cho
$$ |f_n(x) - f(x)| < \varepsilon \quad\text{với mọi } n \ge N \text{ và mọi } x \in D . $$ {#eq:fs-uniform}
:::

::: lean def:uniform-convergence
:::

Ở đây $N$ chỉ phụ thuộc vào $\varepsilon$. Hội tụ đều kéo theo hội tụ điểm về cùng hàm $f$: chỉ cần cố định $x$ trong @eq:fs-uniform. Về hình ảnh, với mọi $n \ge N$, đồ thị của $f_n$ nằm trong dải có nửa chiều cao $\varepsilon$ quanh đồ thị của $f$, trên toàn bộ $D$. @fig:fs-uniform-band vẽ một dãy đi vào mọi dải và một dãy ra khỏi dải với mỗi $n$.

::: figure fig:fs-uniform-band {fig=n1-uniform-band width=1}
(a) Dải có nửa chiều cao $\varepsilon = 0.25$ quanh $|x|$ trên $[-1, 1]$, với $f_n(x) = \sqrt{x^2 + 1/n^2}$ cho $n = 2$ (nét đứt) và $n = 5$. Sai số không vượt quá $1/n$, nên $f_5$ nằm trong dải; $f_2$ ra khỏi dải gần 0. (b) Dải có nửa chiều cao $0.2$ quanh giới hạn 0 của $x^n$ trên $[0, 1)$. Đồ thị của $x^n$ ra khỏi dải tại $x = 0.2^{1/n}$, tức tại $0.7248$ với $n = 5$ và tại $0.9227$ với $n = 20$. Mỗi hàm $x^n$ đều ra khỏi dải, dù $n$ lớn đến đâu.
:::

Sai số lớn nhất trên $D$ quyết định vấn đề, nên ta đặt tên cho nó.

::: definition def:uniform-norm (Chuẩn đều)
Cho $g : D \to \mathbb{R}$ bị chặn. **Chuẩn đều** của $g$ trên $D$ là
$$ \lVert g \rVert_D = \sup_{x \in D} |g(x)| . $$
Khi $D$ đã rõ, ta viết $\lVert g \rVert$.
:::

::: lean def:uniform-norm
:::

Cận trên đúng này tồn tại theo tiên đề đầy đủ (@def:reals-supremum), vì $\{|g(x)| : x \in D\}$ bị chặn và khác rỗng. Với $g$ liên tục trên $[a, b]$, cận trên đúng là một giá trị lớn nhất, theo @thm:extreme-value. Chuẩn đo khoảng cách giữa các hàm: $\lVert f - g \rVert_D$ là khoảng cách theo chiều dọc lớn nhất giữa hai đồ thị trên $D$, hoặc là cận trên đúng của các khoảng cách đó khi không có khoảng cách nào lớn nhất.

::: proposition prop:fs-norm-rules (Các quy tắc của chuẩn đều)
Cho $g, h : D \to \mathbb{R}$ bị chặn và $c \in \mathbb{R}$. Khi đó $\lVert g \rVert_D \ge 0$, với dấu bằng chỉ khi $g = 0$; $\lVert cg \rVert_D = |c|\,\lVert g \rVert_D$; và
$$ \lVert g + h \rVert_D \le \lVert g \rVert_D + \lVert h \rVert_D . $$
:::

::: proof
Hai quy tắc đầu suy ra từ các quy tắc tương ứng cho $|g(x)|$ tại từng điểm. Với quy tắc thứ ba, theo @thm:reals-triangle, $|g(x) + h(x)| \le |g(x)| + |h(x)| \le \lVert g \rVert_D + \lVert h \rVert_D$ với mỗi $x \in D$. Vậy vế phải là một cận trên của tập $\{|g(x) + h(x)| : x \in D\}$, và cận trên đúng không vượt quá cận này.
:::

::: lean prop:fs-norm-rules
:::

::: proposition prop:fs-uniform-norm (Hội tụ đều qua chuẩn)
Cho $f_n, f : D \to \mathbb{R}$. Khi đó $f_n \to f$ đều trên $D$ khi và chỉ khi $f_n - f$ bị chặn với mọi $n$ đủ lớn và $\lVert f_n - f \rVert_D \to 0$.
:::

::: proof
Giả sử $f_n \to f$ đều, và cho $\varepsilon > 0$. Lấy $N$ như trong @eq:fs-uniform. Với $n \ge N$, số $\varepsilon$ là một cận trên của $|f_n(x) - f(x)|$ trên $D$, nên $f_n - f$ bị chặn và $\lVert f_n - f \rVert_D \le \varepsilon$. Do đó $\lVert f_n - f \rVert_D \to 0$. Ngược lại, giả sử $\lVert f_n - f \rVert_D < \varepsilon$ với $n \ge N$. Khi đó $|f_n(x) - f(x)| \le \lVert f_n - f \rVert_D < \varepsilon$ với mọi $x \in D$ và $n \ge N$.
:::

::: lean prop:fs-uniform-norm
:::

Từ đây ta có phương pháp cho một dãy cụ thể. Trước hết, tìm giới hạn điểm $f$. Sau đó tính hoặc chặn $M_n = \lVert f_n - f \rVert_D$. Nếu $M_n \to 0$, sự hội tụ là đều. Nếu $M_n \not\to 0$, sự hội tụ không đều; để chỉ ra điều này, chỉ cần tìm các điểm $x_n \in D$ và một $\varepsilon > 0$ với $|f_n(x_n) - f(x_n)| \ge \varepsilon$ cho vô số $n$.

::: example ex:fs-uniform (Xét sự hội tụ đều)
1. $x^n$ trên $[0, a]$ với $0 < a < 1$. Giới hạn là 0, và $\lVert x^n \rVert_{[0, a]} = a^n \to 0$, vì $x^n$ tăng. Sự hội tụ là đều. Trên $[0, 1)$, chuẩn bằng 1 với mỗi $n$, nên sự hội tụ ở đó không đều.
2. $f_n(x) = \sqrt{x^2 + 1/n^2}$ trên $[-1, 1]$, với giới hạn $|x|$. Nhân và chia cho $\sqrt{x^2 + 1/n^2} + |x| \ge 1/n$:
$$ 0 \le f_n(x) - |x| = \frac{1/n^2}{\sqrt{x^2 + 1/n^2} + |x|} \le \frac{1/n^2}{1/n} = \frac1n , $$
với dấu bằng tại $x = 0$. Vậy $\lVert f_n - |x| \rVert = 1/n \to 0$, và sự hội tụ là đều.
3. $h_n(x) = \dfrac{nx}{1 + n^2x^2}$ trên $[0, 1]$. Tại $x = 0$, mọi giá trị đều bằng 0, và với $x > 0$, $0 \le h_n(x) \le nx/(n^2x^2) = 1/(nx) \to 0$. Vậy $h_n \to 0$ theo từng điểm. Nhưng $h_n(1/n) = \tfrac12$ với mọi $n$, nên các điểm $x_n = 1/n$ và $\varepsilon = \tfrac12$ chỉ ra rằng sự hội tụ không đều. Trên $[a, 1]$ với $a > 0$, cận $1/(nx) \le 1/(na)$ cho $\lVert h_n \rVert_{[a, 1]} \le 1/(na) \to 0$, nên ở đó sự hội tụ là đều.
:::

Trong ví dụ thứ ba, giới hạn 0 liên tục, nhưng sự hội tụ vẫn không đều: một cái bướu có chiều cao cố định chạy dồn về điểm 0. Để chứng minh hội tụ đều mà không biết giới hạn, ta dùng một tiêu chuẩn Cauchy, như với chuỗi ở Chương 4.

::: proposition prop:uniform-cauchy (Tiêu chuẩn Cauchy cho hội tụ đều)
Một dãy hàm $f_n : D \to \mathbb{R}$ hội tụ đều trên $D$ về một hàm nào đó khi và chỉ khi với mỗi $\varepsilon > 0$, có một $N$ sao cho
$$ |f_n(x) - f_m(x)| < \varepsilon \quad\text{với mọi } m, n \ge N \text{ và mọi } x \in D . $$ {#eq:fs-uniform-cauchy}
:::

::: proof
Giả sử $f_n \to f$ đều, và lấy $N$ sao cho $|f_n(x) - f(x)| < \varepsilon/2$ với $n \ge N$ và mọi $x$. Với $m, n \ge N$, ta có $|f_n(x) - f_m(x)| \le |f_n(x) - f(x)| + |f(x) - f_m(x)| < \varepsilon$.

Ngược lại, giả sử có @eq:fs-uniform-cauchy. Với mỗi $x \in D$ cố định, dãy $(f_n(x))$ là một dãy Cauchy các số, nên nó có giới hạn theo @thm:cauchy-criterion; gọi giới hạn đó là $f(x)$. Cho $\varepsilon > 0$, và lấy $N$ ứng với $\varepsilon/2$ trong @eq:fs-uniform-cauchy. Cố định $n \ge N$ và $x \in D$. Với mọi $m \ge N$, ta có $|f_n(x) - f_m(x)| < \varepsilon/2$. Cho $m \to \infty$: theo @prop:limit-preserves-le, $|f_n(x) - f(x)| \le \varepsilon/2 < \varepsilon$. Điều này đúng với mọi $n \ge N$ và mọi $x \in D$, nên $f_n \to f$ đều.
:::

::: lean prop:uniform-cauchy
:::

::: pitfall pit:fs-uniform-pieces
Hội tụ đều trên mỗi tập của một họ tập không kéo theo hội tụ đều trên hợp của chúng. Các lũy thừa $x^n$ hội tụ đều trên mỗi $[0, a]$ với $a < 1$, nhưng không hội tụ đều trên $[0, 1)$, là hợp của các khoảng này: cận $a^n$ càng kém khi $a$ càng gần 1. Với hợp của hai tập, hoặc của hữu hạn tập, mệnh đề này đúng; ta lấy số lớn nhất trong các $N$.
:::

::: check chk:fs-uniform
1. Tính $\lVert x - x^2 \rVert_{[0, 1]}$.
2. Dãy $f_n(x) = \dfrac{x}{1 + nx}$ có dần tới 0 đều trên $[0, \infty)$ không?
3. Dãy $f_n(x) = x/n$ có dần tới 0 đều trên $\mathbb{R}$ không? Trên $[-5, 5]$ thì sao?
:::
