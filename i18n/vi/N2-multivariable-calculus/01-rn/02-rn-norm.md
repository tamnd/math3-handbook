---
title: Chuẩn và khoảng cách
source: content/N2-multivariable-calculus/01-rn/02-rn-norm.md
source_hash: "fa8c4907"
translator: agent
reviewed_by: ""
---

Điểm $(4, 6)$ cách điểm $(1, 2)$ của mặt phẳng bao xa? Vectơ giữa chúng là $(3, 4)$, và theo định lý Pythagore khoảng cách là $\sqrt{3^2 + 4^2} = 5$. Trong không gian, áp dụng định lý Pythagore hai lần cho độ dài $\sqrt{a^2 + b^2 + c^2}$ của đường chéo một hình hộp có các cạnh $a$, $b$ và $c$. Trong $\mathbb{R}^n$ ta không có hình vẽ, và ta lấy chính công thức đó làm định nghĩa.

::: definition def:euclidean-norm (Chuẩn Euclid)
**Chuẩn Euclid** của một vectơ $\mathbf{x}$ trong $\mathbb{R}^n$ là số
$$ \lVert \mathbf{x} \rVert = \sqrt{\mathbf{x} \cdot \mathbf{x}} = \sqrt{x_1^2 + x_2^2 + \dots + x_n^2} . $$
:::

::: lean def:euclidean-norm
:::

Đây là độ dài của A1 (@def:length) dưới một tên thứ hai. Ta dùng từ chuẩn vì @sec:rn-other-norms gặp những chuẩn khác, và chuẩn Euclid là chuẩn sinh ra từ tích vô hướng. Với $n = 1$ nó là $\sqrt{x^2} = |x|$, giá trị tuyệt đối của N1. Theo @prop:length-rules, $\lVert \mathbf{x} \rVert \ge 0$, dấu bằng chỉ xảy ra khi $\mathbf{x} = \mathbf{0}$, và $\lVert c\mathbf{x} \rVert = |c| \, \lVert \mathbf{x} \rVert$ với mọi số $c$.

## Bất đẳng thức Cauchy-Schwarz

A1 đã chứng minh bất đẳng thức $|\mathbf{x} \cdot \mathbf{y}| \le \lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert$ bằng một phép chiếu (@thm:cauchy-schwarz). @fig:rn-cauchy-schwarz nhắc lại hình vẽ. Viết theo tọa độ, nó là một bất đẳng thức giữa các tổng số, và nó có một chứng minh chỉ dùng bất đẳng thức $2ab \le a^2 + b^2$ cho các số thực. Bất đẳng thức này đúng vì $a^2 + b^2 - 2ab = (a - b)^2 \ge 0$.

::: figure fig:rn-cauchy-schwarz {fig=n2-cauchy-schwarz width=0.7}
Hình chiếu của $\mathbf{y}$ lên đường thẳng của $\mathbf{x}$ là vectơ $\mathbf{p}$, có độ dài $|\mathbf{x} \cdot \mathbf{y}| / \lVert \mathbf{x} \rVert$. Các vectơ $\mathbf{p}$ và $\mathbf{y} - \mathbf{p}$ vuông góc với nhau, nên $\mathbf{p}$ không dài hơn $\mathbf{y}$. Đây là bất đẳng thức Cauchy-Schwarz, với dấu bằng khi $\mathbf{y}$ nằm trên đường thẳng đó.
:::

::: proposition prop:rn-cauchy-schwarz-sums (Bất đẳng thức Cauchy-Schwarz cho tổng)
Cho $x_1, \dots, x_n$ và $y_1, \dots, y_n$ là các số thực. Khi đó
$$ \Big| \sum_{i=1}^{n} x_i y_i \Big| \le \sum_{i=1}^{n} |x_i y_i| \le \Big( \sum_{i=1}^{n} x_i^2 \Big)^{1/2} \Big( \sum_{i=1}^{n} y_i^2 \Big)^{1/2} . $$ {#eq:rn-cauchy-schwarz}
Ở dạng vectơ, $|\mathbf{x} \cdot \mathbf{y}| \le \lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert$ với mọi $\mathbf{x}$ và $\mathbf{y}$ trong $\mathbb{R}^n$.
:::

::: proof
Bất đẳng thức thứ nhất là bất đẳng thức tam giác của N1 (@thm:reals-triangle), áp dụng $n - 1$ lần. Với bất đẳng thức thứ hai, nếu $\mathbf{x} = \mathbf{0}$ hoặc $\mathbf{y} = \mathbf{0}$ thì cả hai vế bằng 0. Trong trường hợp còn lại, đặt $\mathbf{u} = \mathbf{x} / \lVert \mathbf{x} \rVert$ và $\mathbf{v} = \mathbf{y} / \lVert \mathbf{y} \rVert$, khi đó $\sum u_i^2 = \sum v_i^2 = 1$. Theo $2ab \le a^2 + b^2$ với $a = |u_i|$ và $b = |v_i|$,
$$ \sum_{i=1}^{n} |u_i v_i| \le \sum_{i=1}^{n} \frac{u_i^2 + v_i^2}{2} = \frac{1 + 1}{2} = 1 . $$
Vì $|x_i y_i| = \lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert \, |u_i v_i|$, nhân với $\lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert$ ta được bất đẳng thức thứ hai.
:::

::: lean prop:rn-cauchy-schwarz-sums
:::

Chứng minh cũng cho biết khi nào dấu bằng xảy ra. Bước $2|u_i||v_i| \le u_i^2 + v_i^2$ là một đẳng thức chỉ khi $|u_i| = |v_i|$, và bất đẳng thức thứ nhất là một đẳng thức chỉ khi tất cả các tích $x_i y_i$ cùng dấu. Kết hợp lại, $|\mathbf{x} \cdot \mathbf{y}| = \lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert$ đúng với các vectơ khác không chỉ khi $\mathbf{u} = \mathbf{v}$ hoặc $\mathbf{u} = -\mathbf{v}$, tức là khi $\mathbf{y}$ là một bội của $\mathbf{x}$. Điều này phù hợp với A1.

Theo bất đẳng thức này, thương $\mathbf{x} \cdot \mathbf{y} / (\lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert)$ nằm giữa $-1$ và $1$ với các vectơ khác không, và góc của A1 (@def:angle) tồn tại trong mỗi $\mathbb{R}^n$. Như trong A1, bất đẳng thức tam giác được suy ra (@thm:triangle-inequality):
$$ \lVert \mathbf{x} + \mathbf{y} \rVert^2 = \lVert \mathbf{x} \rVert^2 + 2\, \mathbf{x} \cdot \mathbf{y} + \lVert \mathbf{y} \rVert^2 \le \lVert \mathbf{x} \rVert^2 + 2 \lVert \mathbf{x} \rVert \, \lVert \mathbf{y} \rVert + \lVert \mathbf{y} \rVert^2 = \big( \lVert \mathbf{x} \rVert + \lVert \mathbf{y} \rVert \big)^2 , $$
nên $\lVert \mathbf{x} + \mathbf{y} \rVert \le \lVert \mathbf{x} \rVert + \lVert \mathbf{y} \rVert$.

::: example ex:rn-cauchy-schwarz-uses (Hai ứng dụng của bất đẳng thức Cauchy-Schwarz)
1. Với các số dương $a_1, \dots, a_n$, lấy $x_i = \sqrt{a_i}$ và $y_i = 1/\sqrt{a_i}$. Khi đó $\sum x_i y_i = n$, và @eq:rn-cauchy-schwarz cho $n^2 \le (a_1 + \dots + a_n)(1/a_1 + \dots + 1/a_n)$. Với $n = 2$, $a_1 = 1$ và $a_2 = 4$, điều này thành $4 \le 5 \cdot \tfrac54$.
2. Với $y_i = 1$ với mọi $i$, ta được $|x_1 + \dots + x_n| \le \sqrt n \, \lVert \mathbf{x} \rVert$. Vậy trung bình của $n$ số không vượt quá căn bậc hai của trung bình các bình phương của chúng.
:::

## Khoảng cách

::: definition def:distance-rn (Khoảng cách trong $\mathbb{R}^n$)
**Khoảng cách** giữa hai điểm $\mathbf{x}$ và $\mathbf{y}$ của $\mathbb{R}^n$ là số
$$ d(\mathbf{x}, \mathbf{y}) = \lVert \mathbf{x} - \mathbf{y} \rVert = \sqrt{(x_1 - y_1)^2 + \dots + (x_n - y_n)^2} . $$
:::

::: lean def:distance-rn
:::

Với $n = 1$ đây là $|x - y|$, khoảng cách của N1. Với các điểm $(1, 2, 3, 4)$ và $(2, 0, 3, 6)$ của $\mathbb{R}^4$, khoảng cách là $\sqrt{1 + 4 + 0 + 4} = 3$.

::: proposition prop:rn-distance-rules (Các quy tắc của khoảng cách)
Với mọi điểm $\mathbf{x}$, $\mathbf{y}$ và $\mathbf{z}$ của $\mathbb{R}^n$:

1. $d(\mathbf{x}, \mathbf{y}) \ge 0$, và $d(\mathbf{x}, \mathbf{y}) = 0$ chỉ khi $\mathbf{x} = \mathbf{y}$;
2. $d(\mathbf{x}, \mathbf{y}) = d(\mathbf{y}, \mathbf{x})$;
3. $d(\mathbf{x}, \mathbf{z}) \le d(\mathbf{x}, \mathbf{y}) + d(\mathbf{y}, \mathbf{z})$.
:::

::: proof
Phần 1 và 2 suy ra từ các quy tắc của chuẩn, với $\lVert -\mathbf{v} \rVert = \lVert \mathbf{v} \rVert$. Với phần 3, áp dụng bất đẳng thức tam giác cho $\mathbf{x} - \mathbf{z} = (\mathbf{x} - \mathbf{y}) + (\mathbf{y} - \mathbf{z})$.
:::

::: lean prop:rn-distance-rules
:::

Phần 3 cũng được gọi là bất đẳng thức tam giác: một đường vòng qua $\mathbf{y}$ không bao giờ ngắn hơn đường đi thẳng. Một hàm trên các cặp điểm có ba tính chất của @prop:rn-distance-rules là một [mêtric]{.idx}. Các tập sau nghiên cứu các không gian có mêtric, và phần lớn Chương 2 đúng trong mỗi không gian như vậy.

Khoảng cách kiểm soát các tọa độ. Vì $\lVert \mathbf{x} \rVert^2$ là một tổng các bình phương có chứa $x_i^2$,
$$ |x_i - y_i| \le d(\mathbf{x}, \mathbf{y}) \quad \text{với mỗi } i . $$ {#eq:rn-coordinate-bound}
Vậy nếu hai điểm gần nhau thì mỗi cặp tọa độ gần nhau. Điều ngược lại cũng đúng: nếu $|x_i - y_i| \le \delta$ với mọi $i$ thì $d(\mathbf{x}, \mathbf{y}) \le \sqrt{n\delta^2} = \sqrt n \, \delta$. @sec:rn-other-norms biến hai sự kiện này thành các bất đẳng thức giữa các chuẩn.

::: pitfall
Chuẩn không phải là tổng các độ lớn của các tọa độ. Với $\mathbf{x} = (3, 4)$, $\lVert \mathbf{x} \rVert = 5$, trong khi $|3| + |4| = 7$. Tương tự, $\lVert \mathbf{x} + \mathbf{y} \rVert$ nói chung nhỏ hơn $\lVert \mathbf{x} \rVert + \lVert \mathbf{y} \rVert$: với $\mathbf{x} = (1, 0)$ và $\mathbf{y} = (0, 1)$ hai vế là $\sqrt 2$ và $2$.
:::

::: check chk:rn-norm
1. Tính $\lVert (1, -2, 2, 4) \rVert$ và khoảng cách giữa $(1, 1, 1)$ và $(3, -1, 0)$.
2. Kiểm tra bất đẳng thức Cauchy-Schwarz với $\mathbf{x} = (1, 2, 3)$ và $\mathbf{y} = (4, 5, 6)$, và tìm các vectơ $\mathbf{y}$ mà với $\mathbf{x}$ này nó là một đẳng thức.
3. Tìm mọi điểm $\mathbf{x}$ của $\mathbb{R}^2$ với $d(\mathbf{x}, (0, 0)) = d(\mathbf{x}, (2, 0))$.
:::
