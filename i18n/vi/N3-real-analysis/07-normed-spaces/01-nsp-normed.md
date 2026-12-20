---
title: Không gian định chuẩn
source: content/N3-real-analysis/07-normed-spaces/01-nsp-normed.md
source_hash: "1b19a6db"
translator: agent
reviewed_by: ""
---

Phần lớn các mêtric của Chương 1 có cùng một dạng. Trên $\mathbb{R}^n$, trên $\ell^1$, $\ell^2$ và $\ell^\infty$ và trên $B(X)$, khoảng cách từ $x$ tới $y$ là độ dài của hiệu $x - y$. Để nói về hiệu, ta cần phép cộng và phép trừ các điểm, và để nói về độ dài, ta cần một quy tắc cho nó.

Một [không gian vectơ]{.idx} thực là một tập $V$ với một phép cộng $x + y$ và một phép nhân $cx$ với các số thực $c$, tuân theo các quy tắc của các vectơ của $\mathbb{R}^n$. Phép cộng có tính kết hợp và giao hoán, có một vectơ không $0$ với $x + 0 = x$, và mỗi $x$ có một phần tử đối $-x$ với $x + (-x) = 0$. Phép nhân thỏa mãn $c(x + y) = cx + cy$, $(c + c')x = cx + c'x$, $c(c'x) = (cc')x$ và $1x = x$. Các hàm thực trên một tập $X$ tạo thành một không gian vectơ, với tổng $(f + g)(x) = f(x) + g(x)$ và bội $(cf)(x) = c f(x)$. Các dãy thực, tức là các hàm trên $\{ 1, 2, 3, \dots \}$, cũng vậy. Một tập con của một không gian vectơ chứa $0$ và đóng với tổng và bội là một không gian vectơ với cùng các phép toán, gọi là một [không gian con]{.idx}.

::: definition def:nsp-normed-space (Không gian định chuẩn)
Một [chuẩn]{.idx} trên một không gian vectơ thực $V$ là một hàm $x \mapsto \lVert x \rVert$ từ $V$ vào $\mathbb{R}$ có ba tính chất sau, với mọi $x, y \in V$ và $c \in \mathbb{R}$:

1. $\lVert x \rVert \ge 0$, và $\lVert x \rVert = 0$ chỉ khi $x = 0$;
2. $\lVert c x \rVert = |c| \, \lVert x \rVert$;
3. $\lVert x + y \rVert \le \lVert x \rVert + \lVert y \rVert$.

Một không gian vectơ với một chuẩn là một **không gian định chuẩn**.
:::

::: lean def:nsp-normed-space
:::

Tính chất thứ ba là bất đẳng thức tam giác. Tính chất thứ hai cho $\lVert 0 \rVert = 0$ và $\lVert -x \rVert = \lVert x \rVert$.

::: proposition prop:nsp-norm-metric (Mêtric của một chuẩn)
Cho $V$ là một không gian định chuẩn. Khi đó $d(x, y) = \lVert x - y \rVert$ là một mêtric trên $V$. Với mọi $x, y, z \in V$ và $c \in \mathbb{R}$,
$$ d(x + z, y + z) = d(x, y) , \qquad d(cx, cy) = |c| \, d(x, y) , \qquad \big| \lVert x \rVert - \lVert y \rVert \big| \le \lVert x - y \rVert . $$
:::

::: proof
Tính chất thứ nhất của chuẩn cho $d(x, y) \ge 0$, với dấu bằng chỉ khi $x = y$. Vì $y - x = (-1)(x - y)$ nên tính chất thứ hai cho tính đối xứng. Vì $x - z = (x - y) + (y - z)$ nên tính chất thứ ba cho bất đẳng thức tam giác. Hai quy tắc cho $d$ suy ra từ $(x + z) - (y + z) = x - y$ và $cx - cy = c(x - y)$. Cuối cùng, $\lVert x \rVert \le \lVert x - y \rVert + \lVert y \rVert$, và điều tương tự đúng khi đổi chỗ $x$ và $y$.
:::

::: lean prop:nsp-norm-metric
:::

Vậy mỗi không gian định chuẩn là một không gian mêtric, và mọi khái niệm của Chương 2 tới Chương 6 đều áp dụng được cho nó: tập mở, giới hạn, dãy Cauchy, tập compact. Một dãy $x_n$ hội tụ tới $x$ khi và chỉ khi $\lVert x_n - x \rVert \to 0$. Bất đẳng thức cuối của mệnh đề nói rằng chuẩn là một hàm Lipschitz với hằng số $1$.

::: example ex:nsp-normed-spaces (Các không gian định chuẩn của dãy và của hàm)
1. Không gian $\mathbb{R}^n$ với $\lVert x \rVert_1 = \sum |x_k|$, với $\lVert x \rVert_2 = (\sum x_k^2)^{1/2}$ hoặc với $\lVert x \rVert_\infty = \max |x_k|$.
2. Các không gian $\ell^1$, $\ell^2$ và $\ell^\infty$ với các chuẩn của @def:ms-sequence-spaces, và $\ell^p$ với $1 \le p \le \infty$ với chuẩn của @exr:ms-lp-spaces. Bất đẳng thức tam giác cho chuẩn chỉ ra rằng tổng của hai dãy thuộc $\ell^p$ nằm trong $\ell^p$, nên $\ell^p$ là một không gian con của không gian mọi dãy.
3. Không gian $B(X)$ các hàm bị chặn trên một tập $X$, với $\lVert f \rVert_\infty = \sup_X |f|$ (@thm:ms-uniform-distance).
4. Cho $K$ là một không gian mêtric compact. Mỗi hàm liên tục $f \colon K \to \mathbb{R}$ đều bị chặn, theo @thm:mcont-extreme-value, và tổng và bội của các hàm liên tục là liên tục. Vậy các hàm liên tục tạo thành một không gian con $C(K)$ của $B(K)$, với chuẩn $\lVert f \rVert_\infty = \max_K |f|$. Với $K = [a, b]$, đây là không gian $C[a, b]$.
5. Không gian $C[a, b]$ với chuẩn $\lVert f \rVert_1 = \int_a^b |f|$, có mêtric là khoảng cách $L^1$ của @prop:ms-l1-distance.
6. Các dãy dần tới $0$ tạo thành một không gian con $c_0$ của $\ell^\infty$. Các dãy chỉ có hữu hạn số hạng khác $0$ tạo thành một không gian con nhỏ hơn $c_{00}$. Cả hai đều mang chuẩn $\lVert \cdot \rVert_\infty$.
7. Các hàm trên $[a, b]$ có đạo hàm liên tục tạo thành một không gian vectơ $C^1[a, b]$. Nó mang chuẩn sup, và cũng mang chuẩn $\lVert f \rVert_{C^1} = \lVert f \rVert_\infty + \lVert f' \rVert_\infty$.
:::

Không phải mọi mêtric trên một không gian vectơ đều đến từ một chuẩn. Theo @prop:nsp-norm-metric, mêtric của một chuẩn tăng theo hệ số $|c|$ dưới phép $x \mapsto cx$. Mêtric rời rạc trên $\mathbb{R}$ có $d(2, 0) = 1 = d(1, 0)$, nên nó không đến từ chuẩn nào. Mêtric bị chặn $|x - y|/(1 + |x - y|)$ của @exr:ms-truncated-metric, có các giá trị luôn nhỏ hơn $1$, cũng vậy.

Các phép toán của một không gian định chuẩn là các ánh xạ liên tục. Điều này cho phép ta chuyển qua giới hạn trong tổng và bội.

::: proposition prop:nsp-operations (Các phép toán là liên tục)
Cho $V$ là một không gian định chuẩn. Nếu $x_n \to x$ và $y_n \to y$ trong $V$, và $c_n \to c$ trong $\mathbb{R}$, thì $x_n + y_n \to x + y$ và $c_n x_n \to c x$. Bao đóng của một không gian con của $V$ là một không gian con.
:::

::: proof
Bất đẳng thức tam giác cho $\lVert (x_n + y_n) - (x + y) \rVert \le \lVert x_n - x \rVert + \lVert y_n - y \rVert \to 0$. Với các bội,
$$ \lVert c_n x_n - c x \rVert \le |c_n| \, \lVert x_n - x \rVert + |c_n - c| \, \lVert x \rVert . $$
Các số $|c_n|$ bị chặn, nên vế phải dần tới $0$. Cho $W$ là một không gian con và cho $x, y$ nằm trong bao đóng của nó. Theo @thm:mtop-closure-limits, có $x_n \to x$ và $y_n \to y$ với $x_n, y_n \in W$. Khi đó $x_n + y_n \in W$ và $c x_n \in W$ dần tới $x + y$ và $c x$, do đó các điểm này nằm trong bao đóng.
:::

::: lean prop:nsp-operations
:::

## Hình cầu và các chuẩn tương đương

Trong một không gian định chuẩn, mỗi hình cầu là một bản sao của hình cầu đơn vị. Ánh xạ $y \mapsto x + r y$ gửi $B(0, 1)$ lên $B(x, r)$, theo hai quy tắc của @prop:nsp-norm-metric. Hình cầu đơn vị cũng chứa đoạn thẳng nối hai điểm bất kỳ của nó: nếu $\lVert x \rVert, \lVert y \rVert < 1$ và $0 \le t \le 1$ thì
$$ \lVert t x + (1 - t) y \rVert \le t \lVert x \rVert + (1 - t) \lVert y \rVert < 1 . $$
Vậy hình dạng của hình cầu đơn vị chứa toàn bộ thông tin của chuẩn. @fig:nsp-unit-balls-sequences cho thấy các điểm của các hình cầu đơn vị đóng của $\ell^1$, $\ell^2$ và $\ell^\infty$ chỉ có hai số hạng khác $0$.

::: figure fig:nsp-unit-balls-sequences {fig=n3-nsp-unit-balls-sequences width=0.45}
Các dãy $(x_1, x_2, 0, 0, \dots)$ trong các hình cầu đơn vị đóng của $\ell^1$ (hình thoi), $\ell^2$ (hình tròn) và $\ell^\infty$ (hình vuông). Các hình cầu lồng nhau, vì $\lVert x \rVert_\infty \le \lVert x \rVert_2 \le \lVert x \rVert_1$.
:::

Hai chuẩn trên cùng một không gian có thể cho cùng các dãy hội tụ ngay cả khi các hình cầu của chúng khác nhau, như ba chuẩn của $\mathbb{R}^n$.

::: definition def:nsp-equivalent-norms (Các chuẩn tương đương)
Hai chuẩn $\lVert \cdot \rVert$ và $\lVert \cdot \rVert'$ trên một không gian vectơ $V$ là [các chuẩn tương đương]{.idx} khi có các hằng số $a, b > 0$ với
$$ a \lVert x \rVert \le \lVert x \rVert' \le b \lVert x \rVert \quad \text{với mọi } x \in V . $$
:::

::: lean def:nsp-equivalent-norms
:::

Với các chuẩn tương đương, ánh xạ đồng nhất của $V$ là một ánh xạ Lipschitz theo cả hai chiều. Vậy hai chuẩn cho cùng các tập mở, theo @prop:mtop-equivalent-same-open, và cùng các dãy hội tụ và các dãy Cauchy. Nói riêng, $V$ đầy đủ với chuẩn này khi và chỉ khi nó đầy đủ với chuẩn kia. Trên $\mathbb{R}^n$, các bất đẳng thức $\lVert x \rVert_\infty \le \lVert x \rVert_2 \le \lVert x \rVert_1 \le n \lVert x \rVert_\infty$ chỉ ra rằng ba chuẩn là tương đương, và @sec:nsp-finite-dim chứng minh rằng mọi chuẩn trên $\mathbb{R}^n$ đều tương đương.

Trên các không gian hàm, điều này không còn đúng. Trên $C[0, 1]$ ta có $\lVert f \rVert_1 \le \lVert f \rVert_\infty$, nhưng với $f_n(x) = x^n$,
$$ \lVert f_n \rVert_1 = \frac{1}{n + 1} \to 0 , \qquad \lVert f_n \rVert_\infty = 1 . $$
Vậy không có hằng số $b$ nào cho $\lVert f \rVert_\infty \le b \lVert f \rVert_1$, và hai chuẩn không tương đương. Dãy $f_n$ dần tới $0$ với chuẩn này nhưng không với chuẩn kia. Chương 3 đã tìm thấy cùng sự khác biệt đó về tính đầy đủ: $C[0, 1]$ đầy đủ với $\lVert \cdot \rVert_\infty$ (@cor:cmpl-continuous-functions) nhưng không đầy đủ với $\lVert \cdot \rVert_1$ (@prop:cmpl-l1-incomplete).

::: check chk:nsp-normed
1. Tính $\lVert f \rVert_\infty$ và $\lVert f \rVert_1$ với $f(x) = x - x^2$ trên $[0, 1]$.
2. $\lVert x \rVert = |x_1|$ có phải là một chuẩn trên $\mathbb{R}^2$ không? Còn $\lVert x \rVert = |x_1| + 2|x_2|$?
3. Chỉ ra rằng $c_{00}$ không phải là một tập đóng của $\ell^\infty$. Dùng các dãy $(1, \tfrac12, \dots, \tfrac1n, 0, 0, \dots)$.
:::
