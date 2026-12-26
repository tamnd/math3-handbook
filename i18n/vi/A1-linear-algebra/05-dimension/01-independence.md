---
title: Độc lập tuyến tính
source: content/A1-linear-algebra/05-dimension/01-independence.md
source_hash: "edde4418"
translator: agent
reviewed_by: ""
---

Trong @ex:three-vectors của Chương 1, vectơ $\mathbf{w}_3$ là tổ hợp của $\mathbf{w}_1$ và $\mathbf{w}_2$, nên nó không thêm hướng mới nào vào bao tuyến tính của chúng. Có hai cách nói rằng điều này không xảy ra. Cách thứ nhất: không vectơ nào của danh sách là tổ hợp của các vectơ còn lại. Cách thứ hai xét mọi vectơ cùng lúc: tổ hợp duy nhất cho $\mathbf{0}$ là tổ hợp có mọi hệ số bằng 0. Ta lấy cách thứ hai làm định nghĩa, vì nó đối xứng với các vectơ và dẫn tới một hệ phương trình tuyến tính.

::: definition def:linearly-independent (Độc lập tuyến tính)
Cho $\mathbf{v}_1, \dots, \mathbf{v}_k$ là các vectơ của một không gian vectơ $V$. Ta nói chúng **độc lập tuyến tính** khi
$$ c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k = \mathbf{0} \quad\text{chỉ khi}\quad c_1 = \dots = c_k = 0 . $$
Trái lại, ta nói chúng phụ thuộc tuyến tính: có một tổ hợp với ít nhất một hệ số $c_i \neq 0$ cho $\mathbf{0}$.
:::

Tổ hợp có mọi hệ số bằng 0 luôn cho $\mathbf{0}$, và ta gọi nó là tổ hợp tầm thường. Vậy các vectơ độc lập khi tổ hợp tầm thường là tổ hợp duy nhất cho $\mathbf{0}$. Một hệ thức $c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k = \mathbf{0}$ với một $c_i \neq 0$ nào đó là một phụ thuộc giữa các vectơ. Danh sách rỗng, với $k = 0$, là độc lập. Một vectơ $\mathbf{v}$ độc lập khi và chỉ khi $\mathbf{v} \neq \mathbf{0}$, vì $c\mathbf{v} = \mathbf{0}$ với $c \neq 0$ kéo theo $\mathbf{v} = \mathbf{0}$ (@prop:scalar-rules). Một danh sách chứa $\mathbf{0}$, hoặc chứa một vectơ hai lần, là phụ thuộc: $1 \cdot \mathbf{0} = \mathbf{0}$, và $1\mathbf{v} - 1\mathbf{v} = \mathbf{0}$.

::: proposition prop:independence-criterion (Độc lập và các vectơ còn lại)
Các vectơ $\mathbf{v}_1, \dots, \mathbf{v}_k$ phụ thuộc tuyến tính khi và chỉ khi một trong chúng là tổ hợp tuyến tính của các vectơ còn lại.
:::

::: proof
Giả sử $c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k = \mathbf{0}$ với $c_i \neq 0$. Chuyển các số hạng khác sang vế phải rồi chia cho $c_i$:
$$ \mathbf{v}_i = -\frac{c_1}{c_i}\mathbf{v}_1 - \dots - \frac{c_k}{c_i}\mathbf{v}_k , $$
trong đó tổng bỏ đi số hạng chứa $\mathbf{v}_i$. Ngược lại, nếu $\mathbf{v}_i = \sum_{j \neq i} d_j\mathbf{v}_j$, thì $\sum_{j \neq i} d_j\mathbf{v}_j - \mathbf{v}_i = \mathbf{0}$ là một phụ thuộc, với hệ số $-1 \neq 0$ ở $\mathbf{v}_i$.
:::

::: lean prop:independence-criterion
:::

Mệnh đề không nói rằng mỗi vectơ của một danh sách phụ thuộc đều là tổ hợp của các vectơ còn lại. Trong danh sách $(1, 0)$, $(2, 0)$, $(0, 1)$ của $\mathbb{R}^2$, hai vectơ đầu là bội của nhau, nhưng $(0, 1)$ không là tổ hợp của $(1, 0)$ và $(2, 0)$. @fig:dependent-planar vẽ ba vectơ phụ thuộc của mặt phẳng, trong đó mỗi vectơ là tổ hợp của hai vectơ kia.

::: figure fig:dependent-planar {fig=a1-dependent-planar width=0.6}
Ba vectơ phụ thuộc của $\mathbb{R}^2$: $\mathbf{w} = 2\mathbf{u} - \mathbf{v}$, nên $2\mathbf{u} - \mathbf{v} - \mathbf{w} = \mathbf{0}$. Các đường nét đứt dựng $\mathbf{w}$ từ $2\mathbf{u}$ và $-\mathbf{v}$.
:::

Tính chất tiếp theo là công cụ để dựng các danh sách độc lập, mỗi lần thêm một vectơ.

::: proposition prop:add-vector (Thêm một vectơ nằm ngoài bao tuyến tính)
Cho $\mathbf{v}_1, \dots, \mathbf{v}_k$ độc lập tuyến tính, và cho $\mathbf{w}$ là một vectơ không thuộc $\operatorname{span}(\mathbf{v}_1, \dots, \mathbf{v}_k)$. Khi đó $\mathbf{v}_1, \dots, \mathbf{v}_k, \mathbf{w}$ độc lập tuyến tính.
:::

::: proof
Giả sử $c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k + d\mathbf{w} = \mathbf{0}$. Nếu $d \neq 0$, thì $\mathbf{w} = -(c_1/d)\mathbf{v}_1 - \dots - (c_k/d)\mathbf{v}_k$ thuộc bao tuyến tính, vô lý. Vậy $d = 0$. Khi đó $c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k = \mathbf{0}$, và vì các $\mathbf{v}_i$ độc lập nên $c_1 = \dots = c_k = 0$.
:::

::: lean prop:add-vector
:::

## Kiểm tra bằng phép khử

Với các vectơ của $\mathbb{R}^m$, định nghĩa là một câu hỏi về một hệ thuần nhất. Đặt $\mathbf{v}_1, \dots, \mathbf{v}_k$ làm các cột của một ma trận $A$ cỡ $m \times k$. Khi đó $c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k = A\mathbf{c}$, nên một phụ thuộc chính là một nghiệm khác không của $A\mathbf{c} = \mathbf{0}$.

::: proposition prop:independence-test (Kiểm tra bằng phép khử)
Các cột của một ma trận $A$ cỡ $m \times k$ độc lập tuyến tính khi và chỉ khi $N(A) = \{\mathbf{0}\}$, nghĩa là khi $\operatorname{rank} A = k$ và mỗi cột của $A$ là một cột trụ.
:::

::: proof
Phần đầu chính là nhận xét trước mệnh đề. Theo @thm:rank-nullity, $A\mathbf{c} = \mathbf{0}$ có $k - \operatorname{rank} A$ nghiệm đặc biệt, và mỗi nghiệm là một tổ hợp của chúng. Vậy $N(A) = \{\mathbf{0}\}$ khi và chỉ khi không có nghiệm đặc biệt nào, nghĩa là khi $\operatorname{rank} A = k$.
:::

::: lean prop:independence-test
:::

Ta suy ra ngay hai hệ quả. Hơn $m$ vectơ của $\mathbb{R}^m$ luôn phụ thuộc, vì khi đó $A$ có nhiều cột hơn hàng, và @cor:more-unknowns cho một nghiệm khác không. Và $n$ vectơ của $\mathbb{R}^n$ độc lập khi và chỉ khi ma trận vuông $A$ khả nghịch, theo @thm:invertible-elementary.

::: example ex:four-columns-independence (Ma trận của Chương 2)
Các cột $\mathbf{a}_1 = (1, 2, 1)$, $\mathbf{a}_2 = (3, 6, 3)$, $\mathbf{a}_3 = (0, 1, 2)$, $\mathbf{a}_4 = (2, 7, 8)$ của @eq:free-example phụ thuộc: đó là bốn vectơ trong $\mathbb{R}^3$. Các nghiệm đặc biệt cho hai phụ thuộc, $-3\mathbf{a}_1 + \mathbf{a}_2 = \mathbf{0}$ và $-2\mathbf{a}_1 - 3\mathbf{a}_3 + \mathbf{a}_4 = \mathbf{0}$. Các cột trụ $\mathbf{a}_1$ và $\mathbf{a}_3$ độc lập: ma trận có hai cột này rút gọn được về hai phần tử trụ, vì các hàng $(1, 0)$ và $(2, 1)$ của nó đã có sẵn hai phần tử trụ.
:::

Phép kiểm tra cũng dùng được trong các không gian khác khi ta so sánh hệ số, như @sec:span đã làm với bao tuyến tính.

::: example ex:independent-polynomials (Đa thức và hàm số)
1. Các đa thức $1 + x$, $x + x^2$ và $1 + x^2$ của $\mathcal{P}_2$ độc lập. Tổ hợp $a(1 + x) + b(x + x^2) + c(1 + x^2)$ có các hệ số $a + c$, $a + b$ và $b + c$. Cả ba bằng 0 chỉ khi $a = b = c = 0$: cộng hệ số thứ nhất với hệ số thứ ba rồi trừ hệ số thứ hai, ta được $2c = 0$.
2. Các đơn thức $1, x, \dots, x^n$ độc lập trong $\mathcal{P}_n$, vì một đa thức là đa thức không chỉ khi mọi hệ số của nó bằng 0.
3. Các hàm $\sin x$ và $\cos x$ độc lập trong $\mathcal{F}(\mathbb{R})$. Nếu $a\sin x + b\cos x = 0$ với mọi $x$, thì $x = 0$ cho $b = 0$, và $x = \pi/2$ cho $a = 0$.
4. Các hàm $1$, $\cos^2 x$ và $\sin^2 x$ phụ thuộc, vì $\cos^2 x + \sin^2 x - 1 = 0$ với mọi $x$.
:::

::: pitfall pit:pairwise
Ba vectơ có thể phụ thuộc dù không có hai vectơ nào song song. Các vectơ $(1, 0)$, $(0, 1)$ và $(1, 1)$ chỉ ba hướng khác nhau, và $(1, 0) + (0, 1) - (1, 1) = \mathbf{0}$. Độc lập là tính chất của cả danh sách, không phải của từng cặp vectơ.
:::

Thư viện Lean của cuốn sách định nghĩa tính độc lập cho một danh sách `v 0, ..., v (n-1)` đúng như trong bài, với tổ hợp `∑ i, c i • v i`, và chứng minh rằng định nghĩa này trùng với `LinearIndependent` của Mathlib. Thư viện chứng minh @prop:independence-criterion, @prop:add-vector và @prop:independence-test, mệnh đề cuối ở dạng “các cột của $A$ độc lập khi và chỉ khi $A\mathbf{x} = \mathbf{0}$ kéo theo $\mathbf{x} = \mathbf{0}$”.

::: lean def:linearly-independent
:::

::: check chk:independence
1. Các vectơ $(1, 2, 3)$, $(2, 3, 4)$ và $(3, 4, 5)$ có độc lập không? Nếu không, hãy tìm một phụ thuộc.
2. Với những số $t$ nào thì $(1, t)$ và $(t, 4)$ độc lập trong $\mathbb{R}^2$?
3. Các đa thức $x$, $x^2$ và $x(x - 1)$ có độc lập trong $\mathcal{P}_2$ không?
:::
