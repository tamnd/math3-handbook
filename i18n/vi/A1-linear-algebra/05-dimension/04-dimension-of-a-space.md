---
title: Số chiều
source: content/A1-linear-algebra/05-dimension/04-dimension-of-a-space.md
source_hash: "98d277df"
translator: agent
reviewed_by: ""
---

Một không gian có nhiều cơ sở. Mặt phẳng $\mathbb{R}^2$ có cơ sở $\mathbf{e}_1, \mathbf{e}_2$, cơ sở $(1, 2), (3, 4)$ và vô số cơ sở khác. Tất cả đều có hai vectơ. Bổ đề trao đổi cho thấy điều này đúng trong mọi không gian hữu hạn chiều, nên số vectơ trong một cơ sở là một tính chất của chính không gian.

::: theorem thm:dimension-well-defined (Mọi cơ sở có cùng độ dài)
Cho $\mathbf{u}_1, \dots, \mathbf{u}_m$ và $\mathbf{w}_1, \dots, \mathbf{w}_n$ là hai cơ sở của không gian vectơ $V$. Khi đó $m = n$.
:::

::: proof
Các $\mathbf{u}_i$ độc lập, và chúng nằm trong bao tuyến tính của các $\mathbf{w}_j$, tức là $V$. Vậy $m \le n$ theo @thm:exchange. Lập luận tương tự với vai trò hai cơ sở đổi cho nhau cho $n \le m$.
:::

::: lean thm:dimension-well-defined
:::

::: definition def:dimension (Số chiều)
Số vectơ trong một cơ sở của một không gian vectơ hữu hạn chiều $V$ được gọi là **số chiều** của $V$. Ta ký hiệu nó là $\dim V$.
:::

Theo @thm:basis-exists, mỗi không gian hữu hạn chiều có một cơ sở, và theo @thm:dimension-well-defined mọi cơ sở của nó cho cùng một số. Không gian không có cơ sở rỗng, nên $\dim \{\mathbf{0}\} = 0$.

::: example ex:dimensions (Số chiều của các không gian quen thuộc)
1. $\dim \mathbb{R}^n = n$, nhờ cơ sở chính tắc. Trên một trường bất kỳ, $\dim \mathbb{F}^n = n$.
2. $\dim \mathcal{P}_n = n + 1$, nhờ cơ sở $1, x, \dots, x^n$. Phép đếm tính cả đa thức hằng 1.
3. $\dim \mathbb{R}^{m \times n} = mn$, nhờ cơ sở $E_{ij}$ của @ex:bases.
4. Mặt phẳng $x + y + z = 0$ có số chiều 2, và mỗi đường thẳng qua $\mathbf{0}$ có số chiều 1.
5. Mã Hamming ở @sec:other-fields là một không gian con của $\mathbb{F}_2^7$ có số chiều 4. Bốn nghiệm đặc biệt của nó là một cơ sở, và $2^4 = 16$ tổ hợp của chúng là 16 từ mã.
:::

Ví dụ cuối cho thấy một ứng dụng của số chiều trên một trường hữu hạn. Một không gian con có số chiều $d$ của $\mathbb{F}_2^n$ có đúng $2^d$ vectơ, vì theo @prop:unique-combination mỗi vectơ là đúng một tổ hợp của $d$ vectơ cơ sở, với mỗi hệ số bằng 0 hoặc 1.

## Số chiều và hạng

@sec:bases đã tìm được một cơ sở của không gian null và một cơ sở của không gian cột của một ma trận: các nghiệm đặc biệt và các cột trụ. Có $n - r$ nghiệm đặc biệt và $r$ cột trụ, với $r = \operatorname{rank} A$. Vậy với một ma trận cỡ $m \times n$
$$ \dim C(A) = \operatorname{rank} A , \qquad \dim N(A) = n - \operatorname{rank} A . $$ {#eq:dim-column-null}
Giờ đây @thm:rank-nullity viết thành $\dim C(A) + \dim N(A) = n$. Dạng này chỉ dùng hai không gian $C(A)$ và $N(A)$. Chương 2 đếm các phần tử trụ, và kết quả đếm có thể đã phụ thuộc vào thứ tự các phép biến đổi hàng; @thm:rref-unique đã chỉ ra rằng nó không phụ thuộc. Số chiều cho thêm một lý do thứ hai, vì $\dim C(A)$ chỉ phụ thuộc vào các cột.

## Không gian con

Một không gian con không thể lớn hơn không gian chứa nó. Mệnh đề sau làm cho điều này chính xác.

::: proposition prop:subspace-dimension (Số chiều của không gian con)
Cho $W$ là một không gian con của một không gian hữu hạn chiều $V$. Khi đó $W$ hữu hạn chiều và $\dim W \le \dim V$. Nếu $\dim W = \dim V$ thì $W = V$.
:::

::: proof
@sec:bases đã chỉ ra rằng $W$ hữu hạn chiều. Một cơ sở của $W$ là một danh sách độc lập trong $V$, nên theo @thm:basis-exists nó bổ sung được thành một cơ sở của $V$. Vậy $\dim W \le \dim V$. Nếu $\dim W = \dim V$, phép bổ sung không thêm vectơ nào, nên cơ sở của $W$ sinh ra $V$, và $W = V$.
:::

::: lean prop:subspace-dimension
:::

@rem:subspaces-of-r3 đã liệt kê các không gian con của $\mathbb{R}^3$ mà ta biết: $\{\mathbf{0}\}$, các đường thẳng và các mặt phẳng qua $\mathbf{0}$, và $\mathbb{R}^3$. Giờ ta biết rằng không còn không gian con nào khác. Một không gian con của $\mathbb{R}^3$ có số chiều 0, 1, 2 hoặc 3. Một không gian con có số chiều 1 là bao tuyến tính của một vectơ khác không, tức là một đường thẳng. Một không gian con có số chiều 2 là bao tuyến tính của hai vectơ độc lập, tức là một mặt phẳng. Một không gian con có số chiều 3 là $\mathbb{R}^3$, theo @prop:subspace-dimension. @fig:subspace-lattice vẽ một chuỗi gồm bốn loại này.

::: figure fig:subspace-lattice {fig=a1-subspace-lattice width=0.95}
Một chuỗi các không gian con của $\mathbb{R}^3$, mỗi số chiều một không gian. (a) Không gian không, số chiều 0. (b) Một đường thẳng, số chiều 1. (c) Một mặt phẳng chứa đường thẳng đó, số chiều 2. (d) Cả không gian, số chiều 3. Theo @prop:subspace-dimension, số chiều tăng ở mỗi bước mà không gian con lớn lên.
:::

## Chỉ cần đếm

Trong một không gian đã biết số chiều $n$, một danh sách $n$ vectơ chỉ cần có một trong hai tính chất của cơ sở. Điều này tiết kiệm một nửa công việc.

::: corollary cor:n-vectors-basis (Kiểm tra cơ sở bằng cách đếm)
Cho $\dim V = n$, và cho $\mathbf{v}_1, \dots, \mathbf{v}_n$ là $n$ vectơ của $V$.

1. Nếu chúng độc lập tuyến tính thì chúng là một cơ sở của $V$.
2. Nếu chúng sinh ra $V$ thì chúng là một cơ sở của $V$.
:::

::: proof
Với phần 1, bổ sung danh sách thành một cơ sở theo @thm:basis-exists. Cơ sở này có $n$ vectơ theo @thm:dimension-well-defined, nên phép bổ sung không thêm vectơ nào, và danh sách là một cơ sở. Với phần 2, danh sách chứa một cơ sở theo @thm:basis-exists. Cơ sở đó có $n$ vectơ, nên nó là cả danh sách.
:::

::: lean cor:n-vectors-basis
:::

Kết hợp với @thm:exchange, ta có ba quy tắc cho một không gian có số chiều $n$. Hơn $n$ vectơ thì phụ thuộc. Ít hơn $n$ vectơ thì không sinh ra không gian. Và đúng $n$ vectơ là một cơ sở khi chúng độc lập, hoặc khi chúng sinh ra không gian. Với $\mathbb{R}^n$, quy tắc thứ ba nhắc lại một phần của @thm:invertible-elementary: khi $n$ cột của một ma trận vuông $A$ độc lập, $A$ khả nghịch, và do đó $A\mathbf{x} = \mathbf{b}$ có nghiệm với mọi $\mathbf{b}$.

::: example ex:counting (Tìm cơ sở bằng cách đếm)
1. Các vectơ $(1, 2, 3)$, $(0, 1, 2)$ và $(0, 0, 1)$ là một cơ sở của $\mathbb{R}^3$. Chúng độc lập: trong một phụ thuộc $a(1, 2, 3) + b(0, 1, 2) + c(0, 0, 1) = \mathbf{0}$, thành phần thứ nhất cho $a = 0$, rồi thành phần thứ hai cho $b = 0$, rồi thành phần thứ ba cho $c = 0$.
2. Các đa thức $1$, $1 + x$ và $(1 + x)^2$ là một cơ sở của $\mathcal{P}_2$. Chúng có bậc lần lượt là 0, 1 và 2, và bằng lập luận tương tự, đi từ bậc cao nhất xuống, ta thấy chúng độc lập.
3. Các ma trận $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$, $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, $\begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}$ sinh ra không gian các ma trận đối xứng cỡ $2 \times 2$, và chúng độc lập. Vậy không gian đó có số chiều 3, và mọi bộ 3 ma trận đối xứng cỡ $2 \times 2$ độc lập đều là một cơ sở của nó.
:::

Thư viện Lean của cuốn sách định nghĩa $\dim V$ là `Module.finrank` của Mathlib, tức độ dài của một cơ sở. Thư viện chứng minh @thm:dimension-well-defined từ @thm:exchange của chính nó, và chứng minh @prop:subspace-dimension cùng @cor:n-vectors-basis từ các kết quả về `finrank` của Mathlib.

::: lean def:dimension
:::

::: check chk:dimension
1. Không gian các ma trận tam giác trên cỡ $3 \times 3$ có số chiều bằng bao nhiêu?
2. Các vectơ $(1, 1, 0, 0)$, $(0, 1, 1, 0)$ và $(0, 0, 1, 1)$ có sinh ra $\mathbb{R}^4$ không?
3. Một không gian con $W$ của $\mathcal{P}_3$ chứa $1$, $x$, $x^2$ và $x^3 + x$. $W$ là gì?
:::
