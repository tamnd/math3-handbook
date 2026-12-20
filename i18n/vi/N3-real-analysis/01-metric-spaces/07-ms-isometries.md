---
title: Các ánh xạ giữ nguyên khoảng cách
source: content/N3-real-analysis/01-metric-spaces/07-ms-isometries.md
source_hash: "26c1a31f"
translator: agent
reviewed_by: ""
---

Hai không gian mêtric có thể là cùng một không gian dưới một hình thức mới. Khoảng $[0, 1]$ và khoảng $[5, 6]$ khác nhau như những tập hợp, nhưng phép tịnh tiến $x \mapsto x + 5$ mang mỗi khoảng cách của khoảng thứ nhất thành cùng khoảng cách đó của khoảng thứ hai. Với các câu hỏi của tập sách này, vốn chỉ hỏi về khoảng cách, hai khoảng đó là như nhau.

::: definition def:ms-isometry (Phép đẳng cự)
Cho $(X, d_X)$ và $(Y, d_Y)$ là các không gian mêtric. Một hàm $f \colon X \to Y$ là một **phép nhúng đẳng cự** khi
$$ d_Y(f(x), f(x')) = d_X(x, x') \quad \text{với mọi } x, x' \in X . $$
Một **phép đẳng cự** là một phép nhúng đẳng cự lên $Y$. Khi có một phép đẳng cự từ $X$ lên $Y$, hai không gian được gọi là đẳng cự với nhau.
:::

::: lean def:ms-isometry
:::

Một phép nhúng đẳng cự là đơn ánh: nếu $f(x) = f(x')$ thì $d_X(x, x') = 0$, nên $x = x'$. Do đó một phép đẳng cự là một song ánh, và ánh xạ ngược của nó là một phép đẳng cự từ $Y$ lên $X$. Hợp thành của hai phép nhúng đẳng cự là một phép nhúng đẳng cự. Mỗi tính chất của một không gian mêtric chỉ được phát biểu qua mêtric, như tính bị chặn hay đường kính của một tập, là như nhau với hai không gian đẳng cự.

Một phép nhúng đẳng cự $f \colon X \to Y$ biến $X$ thành một bản sao đẳng cự của không gian con $f(X)$ của $Y$. Vì vậy một không gian có vẻ mới thường là một không gian con của một không gian đã biết, sai khác một phép đẳng cự. Theo @exr:ms-kuratowski, mỗi không gian mêtric đẳng cự với một không gian con của một không gian $B(X)$ các hàm bị chặn.

## Các phép đẳng cự của đường thẳng

::: example ex:ms-isometries-line (Các phép đẳng cự của đường thẳng)
Các phép đẳng cự từ $\mathbb{R}$ lên chính nó là các ánh xạ $x \mapsto x + c$ và $x \mapsto -x + c$ với một số thực $c$.

Cả hai loại đều giữ nguyên khoảng cách, vì $|(x + c) - (y + c)| = |x - y|$ và $|(-x + c) - (-y + c)| = |x - y|$. Ngược lại, cho $f$ là một phép nhúng đẳng cự của $\mathbb{R}$ vào chính nó, và đặt $c = f(0)$ và $g(x) = f(x) - c$. Khi đó $g$ giữ nguyên khoảng cách và $g(0) = 0$, nên $|g(x)| = |x|$ với mỗi $x$. Do đó $g(1) = 1$ hoặc $g(1) = -1$.

Giả sử $g(1) = 1$. Với mỗi $x$, số $g(x)$ bằng $x$ hoặc $-x$, và $|g(x) - 1| = |x - 1|$. Nếu $g(x) = -x$ với $x \ne 0$, điều này cho $|x + 1| = |x - 1|$, nên $x = 0$, vô lý. Vậy $g(x) = x$ và $f(x) = x + c$. Tương tự, $g(1) = -1$ cho $f(x) = -x + c$.
:::

Chứng minh cho thấy nhiều hơn: một phép nhúng đẳng cự của $\mathbb{R}$ vào chính nó tự động là toàn ánh. Điều này không còn đúng với các không gian khác. Ánh xạ $x \mapsto x + 1$ là một phép nhúng đẳng cự của $[0, \infty)$ vào chính nó, nhưng ảnh $[1, \infty)$ của nó không chứa $0$.

::: example ex:ms-isometric-embeddings (Các phép nhúng đẳng cự)
1. Ánh xạ $x \mapsto (x, 0)$ là một phép nhúng đẳng cự của $\mathbb{R}$ vào mặt phẳng với bất kỳ mêtric nào trong các mêtric $d_1$, $d_2$ và $d_\infty$.
2. Ánh xạ $x \mapsto (x_1, x_2, \ldots, x_n, 0, 0, \ldots)$ là một phép nhúng đẳng cự của $\mathbb{R}^n$ với $d_2$ vào $\ell^2$. Tương tự, $\mathbb{R}^n$ với $d_1$ nhúng vào $\ell^1$ và $\mathbb{R}^n$ với $d_\infty$ nhúng vào $\ell^\infty$.
3. Một dãy là một hàm trên $\mathbb{N}$. Do đó một dãy bị chặn là một điểm của $B(\mathbb{N})$, và khoảng cách $d_\infty$ của $\ell^\infty$ là khoảng cách đều của $B(\mathbb{N})$. Vậy $\ell^\infty$ và $B(\mathbb{N})$ là cùng một không gian mêtric.
4. Mặt phẳng với $d_1$ và mặt phẳng với $d_\infty$ là đẳng cự với nhau. Ánh xạ $f(x_1, x_2) = (x_1 + x_2, x_1 - x_2)$ là một phép đẳng cự từ $(\mathbb{R}^2, d_1)$ lên $(\mathbb{R}^2, d_\infty)$, vì $\max(|s + t|, |s - t|) = |s| + |t|$ với các số thực $s$ và $t$. Nó mang các đỉnh $(\pm 1, 0)$ và $(0, \pm 1)$ của hình vuông đứng trên một đỉnh trong @fig:ms-opening thành bốn đỉnh $(\pm 1, \pm 1)$ của hình vuông.
:::

## Mêtric tích

Mặt phẳng là tích $\mathbb{R} \times \mathbb{R}$, và ba mêtric $d_1$, $d_2$ và $d_\infty$ của nó được xây dựng từ khoảng cách trên mỗi thừa số. Cùng cách xây dựng đó áp dụng được cho hai không gian mêtric bất kỳ.

::: definition def:ms-product-metric (Các mêtric tích)
Cho $(X, d_X)$ và $(Y, d_Y)$ là các không gian mêtric. Với các điểm $p = (x, y)$ và $q = (x', y')$ của tích Descartes $X \times Y$ (@def:cartesian-product), đặt $a = d_X(x, x')$ và $b = d_Y(y, y')$, và định nghĩa
$$ d_1(p, q) = a + b , \qquad d_2(p, q) = \sqrt{a^2 + b^2} , \qquad d_\infty(p, q) = \max(a, b) . $$
Ba hàm này là **các mêtric tích** trên $X \times Y$.
:::

::: lean def:ms-product-metric
:::

::: proposition prop:ms-product-metric (Các mêtric tích là mêtric)
Các hàm $d_1$, $d_2$ và $d_\infty$ là các mêtric trên $X \times Y$, và
$$ d_\infty \le d_2 \le d_1 \le 2\, d_\infty . $$ {#eq:ms-product-comparison}
:::

::: proof
Tính dương và tính đối xứng đến từ các tính chất đó của $d_X$ và $d_Y$: mỗi số trong ba số bằng 0 khi và chỉ khi $a = b = 0$, tức là khi $x = x'$ và $y = y'$. Với bất đẳng thức tam giác, lấy một điểm thứ ba $r = (x'', y'')$, và viết $a' = d_X(x', x'')$, $b' = d_Y(y', y'')$, $a'' = d_X(x, x'')$ và $b'' = d_Y(y, y'')$. Các bất đẳng thức tam giác của các thừa số cho $a'' \le a + a'$ và $b'' \le b + b'$.

Với $d_1$, cộng hai bất đẳng thức. Với $d_\infty$, lưu ý rằng $a'' \le a + a' \le \max(a, b) + \max(a', b')$ và tương tự cho $b''$. Với $d_2$, hàm $\sqrt{s^2 + t^2}$ tăng theo $s \ge 0$ và $t \ge 0$, nên
$$ d_2(p, r) = \sqrt{a''^2 + b''^2} \le \sqrt{(a + a')^2 + (b + b')^2} \le \sqrt{a^2 + b^2} + \sqrt{a'^2 + b'^2} . $$
Bước cuối là bất đẳng thức tam giác của $d_2$ trong mặt phẳng (@prop:ms-euclidean-triangle) cho các vectơ $(a, b)$ và $(a', b')$.

Phép so sánh đúng với hai số bất kỳ $a, b \ge 0$, như trong @eq:ms-plane-comparison: $\max(a, b)^2 \le a^2 + b^2 \le (a + b)^2$, và $a + b \le 2 \max(a, b)$.
:::

::: lean prop:ms-product-metric
:::

Tích với bất kỳ mêtric nào trong ba mêtric trên làm cho các ánh xạ $x \mapsto (x, y_0)$ là các phép nhúng đẳng cự của $X$ vào $X \times Y$, với mỗi $y_0 \in Y$ cố định. Với $X = Y = \mathbb{R}$, ba mêtric tích là các mêtric $d_1$, $d_2$ và $d_\infty$ của mặt phẳng. Cách xây dựng mở rộng cho $n$ thừa số với cùng các công thức, $\sum a_i$, $(\sum a_i^2)^{1/2}$ và $\max a_i$, và phép so sánh trở thành $d_\infty \le d_2 \le d_1 \le n\, d_\infty$.

## Các mêtric có cùng hình cầu sai khác một hệ số

Ba mêtric tích cho các hình cầu khác nhau, nhưng mỗi hình cầu của mêtric này chứa một hình cầu của mêtric kia có cùng tâm. Theo @eq:ms-product-comparison, với mỗi điểm $p$ và mỗi $r > 0$,
$$ B_1(p, r) \subseteq B_2(p, r) \subseteq B_\infty(p, r) \subseteq B_1(p, 2r) , $$
trong đó chỉ số dưới cho biết mêtric của hình cầu. Một khoảng cách lớn hơn cho một hình cầu nhỏ hơn, nên thứ tự của các hình cầu ngược với thứ tự của các mêtric. Trong mặt phẳng, đây là hình vuông đứng trên một đỉnh nằm trong hình tròn, hình tròn nằm trong hình vuông của @fig:ms-opening, và hình vuông nằm trong hình vuông đứng trên một đỉnh có kích thước gấp đôi.

Tổng quát, gọi hai mêtric $d$ và $d'$ trên cùng một tập $X$ là so sánh được với các hệ số khi có các hằng số $c > 0$ và $C > 0$ với
$$ c\, d(x, y) \le d'(x, y) \le C\, d(x, y) \quad \text{với mọi } x, y \in X . $$ {#eq:ms-comparable}
Khi đó $B_d(x, r/C) \subseteq B_{d'}(x, r) \subseteq B_d(x, r/c)$ với mỗi điểm $x$ và mỗi $r > 0$. Vậy một tập bị chặn theo $d$ khi và chỉ khi nó bị chặn theo $d'$. Chương 2 chỉ ra rằng các mêtric như vậy cũng có cùng các tập mở, cùng các dãy hội tụ và cùng các giới hạn. Khi đó nhiều mệnh đề về $\mathbb{R}^n$ có thể dùng mêtric nào trong $d_1$, $d_2$ và $d_\infty$ cho chứng minh ngắn nhất.

Không phải hai mêtric bất kỳ trên một tập đều so sánh được theo cách này. Trên $\mathbb{R}$, mêtric thông thường và mêtric $|\arctan x - \arctan y|$ của @ex:ms-metric-from-injection thì không: mêtric thứ nhất làm $\mathbb{R}$ không bị chặn còn mêtric thứ hai làm nó bị chặn. Mêtric $\min(|x - y|, 1)$ của @exr:ms-truncated-metric cũng bị chặn, nhưng nó có cùng các hình cầu nhỏ như mêtric thông thường. Chương 2 gọi các mêtric có cùng các tập mở là tương đương, và đó là một điều kiện yếu hơn @eq:ms-comparable.

::: check chk:ms-isometries
1. Ánh xạ $x \mapsto 2x$ có phải là một phép nhúng đẳng cự của $\mathbb{R}$ vào chính nó không? Ánh xạ $x \mapsto (\cos x, \sin x)$ có phải là một phép nhúng đẳng cự của $\mathbb{R}$ vào mặt phẳng với $d_2$ không?
2. Tính $d_1$, $d_2$ và $d_\infty$ giữa các điểm $(0, 000)$ và $(3, 110)$ của tích $\mathbb{R} \times \{0, 1\}^3$, trong đó $\{0, 1\}^3$ có khoảng cách Hamming.
3. Tìm các hằng số $c$ và $C$ với $c\, d_2 \le d_1 \le C\, d_2$ trên $\mathbb{R}^2$, và chỉ ra rằng không có $C$ nào nhỏ hơn thỏa mãn.
:::
