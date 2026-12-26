---
title: Tổng và giao
source: content/A1-linear-algebra/04-spaces/06-subspace-sums.md
source_hash: "e8165369"
translator: agent
reviewed_by: ""
---

Từ hai không gian con của một không gian vectơ, ta có thể dựng những không gian con mới. Giao của chúng là một không gian con, và tập các tổng của các vectơ của chúng cũng vậy. Nói chung, hợp của chúng không phải là không gian con. Mục này nghiên cứu tổng và giao, và trường hợp mỗi vectơ của tổng tách thành hai phần theo đúng một cách.

::: definition def:subspace-sum (Tổng của hai không gian con)
Cho $U$ và $W$ là các không gian con của một không gian vectơ $V$. Ta gọi **tổng của hai không gian con** $U$ và $W$ là tập
$$ U + W = \{\, \mathbf{u} + \mathbf{w} : \mathbf{u} \in U, \ \mathbf{w} \in W \,\}. $$
:::

::: lean def:subspace-sum
:::

Giao $U \cap W$ là tập các vectơ nằm trong cả $U$ lẫn $W$.

::: proposition prop:sum-intersection (Tổng và giao)
Cho $U$ và $W$ là các không gian con của một không gian vectơ $V$. Khi đó $U + W$ và $U \cap W$ là các không gian con của $V$. Tổng $U + W$ là không gian con nhỏ nhất chứa $U$ và $W$, còn giao $U \cap W$ là không gian con lớn nhất nằm trong cả hai.
:::

::: proof
Ta dùng @thm:subspace-test. Tổng chứa $\mathbf{0} = \mathbf{0} + \mathbf{0}$. Với hai vectơ của nó,
$$ (\mathbf{u}_1 + \mathbf{w}_1) + (\mathbf{u}_2 + \mathbf{w}_2) = (\mathbf{u}_1 + \mathbf{u}_2) + (\mathbf{w}_1 + \mathbf{w}_2), \qquad c(\mathbf{u}_1 + \mathbf{w}_1) = c\mathbf{u}_1 + c\mathbf{w}_1 , $$
theo các quy tắc 1, 2 và 7, trong đó $\mathbf{u}_1 + \mathbf{u}_2$ và $c\mathbf{u}_1$ thuộc $U$, còn $\mathbf{w}_1 + \mathbf{w}_2$ và $c\mathbf{w}_1$ thuộc $W$. Vậy $U + W$ là một không gian con. Nó chứa mọi $\mathbf{u} = \mathbf{u} + \mathbf{0}$ của $U$ và mọi $\mathbf{w} = \mathbf{0} + \mathbf{w}$ của $W$. Một không gian con $X$ chứa $U$ và $W$ thì chứa mọi tổng $\mathbf{u} + \mathbf{w}$, theo điều kiện 2 của phép thử, nên $U + W \subseteq X$.

Giao chứa $\mathbf{0}$, vì vectơ này nằm trong cả hai. Nếu $\mathbf{v}_1$ và $\mathbf{v}_2$ nằm trong $U$ và trong $W$ thì $\mathbf{v}_1 + \mathbf{v}_2$ và $c\mathbf{v}_1$ nằm trong $U$, vì $U$ là không gian con, và nằm trong $W$ vì cùng lý do. Vậy $U \cap W$ là một không gian con. Một không gian con nằm trong cả $U$ và $W$ thì nằm trong $U \cap W$ theo định nghĩa của giao.
:::

::: lean prop:sum-intersection
:::

Với các bao tuyến tính, tổng rất dễ mô tả. Một vectơ của $\operatorname{span}(\mathbf{u}_1, \dots, \mathbf{u}_k) + \operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_l)$ là một tổ hợp của các $\mathbf{u}_i$ cộng một tổ hợp của các $\mathbf{w}_j$, tức là một tổ hợp của danh sách ghép. Vậy
$$ \operatorname{span}(\mathbf{u}_1, \dots, \mathbf{u}_k) + \operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_l) = \operatorname{span}(\mathbf{u}_1, \dots, \mathbf{u}_k, \mathbf{w}_1, \dots, \mathbf{w}_l). $$ {#eq:sum-of-spans}
Đặc biệt, tổng của hai đường thẳng $U = \operatorname{span}(\mathbf{u})$ và $W = \operatorname{span}(\mathbf{w})$ trong $\mathbb{R}^3$ là $\operatorname{span}(\mathbf{u}, \mathbf{w})$. Khi không vectơ nào là bội của vectơ kia, đây là mặt phẳng qua gốc tọa độ chứa cả hai đường thẳng, như trong @fig:sum-of-lines.

::: figure fig:sum-of-lines {fig=a1-sum-of-lines width=0.7}
Tổng của hai đường thẳng $U$ và $W$ qua gốc tọa độ trong $\mathbb{R}^3$ là mặt phẳng chứa cả hai. Mỗi vectơ $\mathbf{u} + \mathbf{w}$ của mặt phẳng là một vectơ của $U$ cộng một vectơ của $W$.
:::

Giao đến từ các phương trình. Nếu $U$ và $W$ được cho bởi các phương trình tuyến tính thuần nhất thì $U \cap W$ được cho bởi tất cả các phương trình đó gộp lại. Theo ngôn ngữ ma trận, $N(A) \cap N(B) = N\left(\begin{bmatrix} A \\ B \end{bmatrix}\right)$, trong đó ma trận ở vế phải gồm các hàng của $A$ rồi đến các hàng của $B$.

::: example ex:two-planes (Hai mặt phẳng cắt nhau theo một đường thẳng)
Gọi $U$ là mặt phẳng $x + y + z = 0$ và $W$ là mặt phẳng $x - y = 0$ trong $\mathbb{R}^3$. Một vectơ nằm trong $U \cap W$ khi nó là nghiệm của cả hai phương trình. Phương trình thứ hai cho $y = x$, rồi phương trình thứ nhất cho $z = -2x$. Vậy
$$ U \cap W = \{\, (x, x, -2x) : x \in \mathbb{R} \,\} = \operatorname{span}((1, 1, -2)), $$
là đường thẳng trong @fig:intersection-planes. Tổng $U + W$ là toàn bộ $\mathbb{R}^3$. Vectơ $(1, -1, 0)$ của $U$ không thuộc $W$, nên $U + W$ là một không gian con lớn hơn mặt phẳng $W$. Theo @rem:subspaces-of-r3, không gian con duy nhất như vậy là $\mathbb{R}^3$.
:::

::: figure fig:intersection-planes {fig=a1-intersection-planes width=0.7}
Hai mặt phẳng $x + y + z = 0$ và $x - y = 0$ cắt nhau theo đường thẳng sinh bởi $(1, 1, -2)$. Điểm được đánh dấu là $\tfrac12 (1, 1, -2)$.
:::

Nói chung, hợp $U \cup W$ không phải là không gian con. Hợp của hai trục tọa độ trong hình (c) của @fig:subspace-or-not vi phạm điều kiện 2 của phép thử. Thực ra hợp của hai không gian con là không gian con chỉ khi một trong hai không gian chứa không gian kia (@exr:union-of-two). Tổng $U + W$ là không gian con thay thế cho hợp: nó là không gian con nhỏ nhất chứa hợp đó.

## Tổng trực tiếp

Mỗi vectơ của $U + W$ là một tổng $\mathbf{u} + \mathbf{w}$, nhưng hai phần không nhất thiết duy nhất. Lấy hai mặt phẳng qua gốc tọa độ trong $\mathbb{R}^3$ cắt nhau theo một đường thẳng. Một vectơ $\mathbf{v}$ trên đường thẳng đó vừa bằng $\mathbf{v} + \mathbf{0}$ vừa bằng $\mathbf{0} + \mathbf{v}$, và cả hai lần số hạng thứ nhất đều nằm trong mặt phẳng thứ nhất, số hạng thứ hai nằm trong mặt phẳng thứ hai. Những tổng mà các phần là duy nhất xứng đáng có một cái tên.

::: definition def:direct-sum-two (Tổng trực tiếp của hai không gian con)
Cho $U$ và $W$ là các không gian con của một không gian vectơ $V$. Tổng $U + W$ được gọi là trực tiếp khi mỗi vectơ của $U + W$ viết được thành $\mathbf{u} + \mathbf{w}$ với $\mathbf{u}$ thuộc $U$ và $\mathbf{w}$ thuộc $W$ theo đúng một cách. Khi đó ta viết $U \oplus W$ cho tổng này. Nếu tổng là trực tiếp và $U + W = V$, ta nói $V$ là **tổng trực tiếp** của $U$ và $W$, và viết $V = U \oplus W$.
:::

::: lean def:direct-sum-two
:::

Định lý sau biến tính duy nhất của mọi cách tách thành một phép thử trên một không gian con.

::: theorem thm:direct-sum-criterion (Tiêu chuẩn tổng trực tiếp)
Cho $U$ và $W$ là các không gian con của một không gian vectơ $V$. Tổng $U + W$ là trực tiếp khi và chỉ khi $U \cap W = \{\mathbf{0}\}$. Do đó $V = U \oplus W$ khi và chỉ khi $U \cap W = \{\mathbf{0}\}$ và $U + W = V$.
:::

::: proof
Giả sử tổng là trực tiếp, và cho $\mathbf{v}$ thuộc $U \cap W$. Khi đó $\mathbf{v} = \mathbf{v} + \mathbf{0}$ với $\mathbf{v}$ thuộc $U$ và $\mathbf{0}$ thuộc $W$, và $\mathbf{v} = \mathbf{0} + \mathbf{v}$ với $\mathbf{0}$ thuộc $U$ và $\mathbf{v}$ thuộc $W$. Hai cách tách này phải trùng nhau, nên $\mathbf{v} = \mathbf{0}$.

Bây giờ giả sử $U \cap W = \{\mathbf{0}\}$, và cho $\mathbf{u}_1 + \mathbf{w}_1 = \mathbf{u}_2 + \mathbf{w}_2$ với $\mathbf{u}_1$, $\mathbf{u}_2$ thuộc $U$ và $\mathbf{w}_1$, $\mathbf{w}_2$ thuộc $W$. Khi đó
$$ \mathbf{u}_1 - \mathbf{u}_2 = \mathbf{w}_2 - \mathbf{w}_1 . $$
Vế trái thuộc $U$ và vế phải thuộc $W$, nên cả hai cùng nằm trong $U \cap W$ và bằng $\mathbf{0}$. Do đó $\mathbf{u}_1 = \mathbf{u}_2$ và $\mathbf{w}_1 = \mathbf{w}_2$. Câu thứ hai của định lý suy ra từ câu thứ nhất và định nghĩa.
:::

::: example ex:direct-sums (Tổng trực tiếp)
1. Hai đường thẳng khác nhau qua gốc tọa độ trong $\mathbb{R}^2$. Với $U = \operatorname{span}((1, 0))$ và $W = \operatorname{span}((1, 1))$, một vectơ $t(1, 0) = s(1, 1)$ nằm trong cả hai có $s = 0$ theo thành phần thứ hai, rồi $t = 0$. Vậy $U \cap W = \{\mathbf{0}\}$. Mỗi $(x, y)$ bằng $(x - y)(1, 0) + y(1, 1)$, nên $U + W = \mathbb{R}^2$ và $\mathbb{R}^2 = U \oplus W$.
2. Trong $\mathbb{R}^3$, mặt phẳng $xy$ và trục $z$: $(x, y, z) = (x, y, 0) + (0, 0, z)$, và chỉ có $\mathbf{0}$ nằm trong cả hai. Vậy $\mathbb{R}^3$ là tổng trực tiếp của một mặt phẳng và một đường thẳng.
3. Ma trận đối xứng và ma trận phản đối xứng. Theo @exr:symmetric-split, mỗi ma trận vuông đều có dạng $A = \tfrac12(A + A^{\mathsf T}) + \tfrac12(A - A^{\mathsf T})$, tổng của một ma trận đối xứng và một ma trận phản đối xứng. Một ma trận vừa đối xứng vừa phản đối xứng có $A = A^{\mathsf T} = -A$, nên $A = 0$. Do đó $\mathbb{R}^{n \times n}$ là tổng trực tiếp của không gian các ma trận đối xứng và không gian các ma trận phản đối xứng.
4. Hàm chẵn và hàm lẻ. Một hàm số $f$ thuộc $\mathcal{F}(\mathbb{R})$ là hàm chẵn khi $f(-x) = f(x)$ với mọi $x$, và là hàm lẻ khi $f(-x) = -f(x)$. Cả hai loại đều lập thành không gian con, và
$$ f(x) = \frac{f(x) + f(-x)}{2} + \frac{f(x) - f(-x)}{2} $$
tách $f$ thành một phần chẵn và một phần lẻ. Một hàm số vừa chẵn vừa lẻ có $f(x) = f(-x) = -f(x)$, nên nó bằng 0. Như vậy $\mathcal{F}(\mathbb{R})$ là tổng trực tiếp của không gian các hàm chẵn và không gian các hàm lẻ. Với $f(x) = e^x$, hai phần là $\tfrac12(e^x + e^{-x})$ và $\tfrac12(e^x - e^{-x})$.
:::

Các ví dụ 3 và 4 có cùng một khuôn mẫu. Một phép toán mà làm hai lần thì trở về ban đầu, ở đây là phép chuyển vị và phép đổi $x \mapsto -x$, tách không gian thành các vectơ mà nó giữ nguyên và các vectơ mà nó đổi dấu. @exr:even-odd đi tiếp theo khuôn mẫu này.

::: pitfall pit:three-lines
Với ba không gian con trở lên, việc từng cặp chỉ giao nhau tại $\mathbf{0}$ là chưa đủ. Các đường thẳng qua $(1, 0)$, $(0, 1)$ và $(1, 1)$ trong $\mathbb{R}^2$ giao nhau từng đôi một chỉ tại $\mathbf{0}$. Thế nhưng
$$ (1, 0) + (0, 1) + (-1, -1) = \mathbf{0} = \mathbf{0} + \mathbf{0} + \mathbf{0} $$
viết $\mathbf{0}$ theo hai cách thành tổng các vectơ lấy từ ba đường thẳng. Điều kiện đúng cho nhiều không gian con dùng đến tính độc lập tuyến tính ở Chương 5.
:::

Thư viện Lean của cuốn sách định nghĩa $U + W$ là một tập các tổng, như trong văn bản, và chứng minh nó bằng cận trên đúng `U ⊔ W` của Mathlib. Mathlib viết `U ⊓ W` cho $U \cap W$, `⊥` cho $\{\mathbf{0}\}$ và `IsCompl U W` cho $V = U \oplus W$. Định lý gắn kèm chứng minh cả hai phần của @thm:direct-sum-criterion theo các ký hiệu này.

::: lean thm:direct-sum-criterion
:::

::: check chk:sums
1. Trong $\mathbb{R}^3$, gọi $U$ là trục $x$ và $W$ là mặt phẳng $z = 0$. $U + W$ và $U \cap W$ là gì? Tổng này có trực tiếp không?
2. Trong $\mathcal{P}_2$, gọi $U$ là tập các đa thức hằng và $W$ là tập các đa thức có $p(0) = 0$. Chứng minh rằng $\mathcal{P}_2 = U \oplus W$.
3. Hãy tách $(3, 1)$ thành tổng của một vectơ thuộc $\operatorname{span}((1, 0))$ và một vectơ thuộc $\operatorname{span}((1, 1))$.
:::
