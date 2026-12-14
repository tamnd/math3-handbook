---
title: Số chiều của một tổng
source: content/A1-linear-algebra/05-dimension/07-dimension-of-sum.md
source_hash: "708c36ed"
translator: agent
reviewed_by: ""
---

@sec:subspace-sums đã dựng tổng $U + W$ và giao $U \cap W$ của hai không gian con. Trong $\mathbb{R}^3$, hai mặt phẳng khác nhau qua $\mathbf{0}$ luôn cắt nhau theo một đường thẳng, như ở @fig:intersection-planes, và tổng của chúng là cả $\mathbb{R}^3$. Hai đường thẳng qua $\mathbf{0}$ không nhất thiết có điểm chung nào ngoài $\mathbf{0}$. Số chiều giải thích sự khác biệt này: một phép đếm số chiều buộc hai mặt phẳng phải cắt nhau.

::: theorem thm:dimension-of-sum (Số chiều của một tổng)
Cho $U$ và $W$ là các không gian con của một không gian vectơ hữu hạn chiều $V$. Khi đó
$$ \dim (U + W) + \dim (U \cap W) = \dim U + \dim W . $$
:::

::: proof
Không gian con $U \cap W$ có một cơ sở $\mathbf{z}_1, \dots, \mathbf{z}_k$, theo @prop:subspace-dimension và @thm:basis-exists. Cơ sở này độc lập trong $U$, nên nó bổ sung được thành một cơ sở $\mathbf{z}_1, \dots, \mathbf{z}_k, \mathbf{u}_1, \dots, \mathbf{u}_p$ của $U$. Tương tự, nó bổ sung được thành một cơ sở $\mathbf{z}_1, \dots, \mathbf{z}_k, \mathbf{w}_1, \dots, \mathbf{w}_q$ của $W$. Vậy $\dim (U \cap W) = k$, $\dim U = k + p$ và $\dim W = k + q$. Ta chứng minh rằng danh sách
$$ \mathbf{z}_1, \dots, \mathbf{z}_k, \ \mathbf{u}_1, \dots, \mathbf{u}_p, \ \mathbf{w}_1, \dots, \mathbf{w}_q $$
là một cơ sở của $U + W$. Khi đó $\dim (U + W) = k + p + q$, và công thức được suy ra: $(k + p + q) + k = (k + p) + (k + q)$.

Danh sách sinh ra $U + W$. Mỗi vectơ của $U + W$ có dạng $\mathbf{u} + \mathbf{w}$, với $\mathbf{u}$ là tổ hợp của các $\mathbf{z}_i$ và các $\mathbf{u}_i$, còn $\mathbf{w}$ là tổ hợp của các $\mathbf{z}_i$ và các $\mathbf{w}_i$.

Danh sách độc lập. Giả sử
$$ a_1\mathbf{z}_1 + \dots + a_k\mathbf{z}_k + b_1\mathbf{u}_1 + \dots + b_p\mathbf{u}_p + c_1\mathbf{w}_1 + \dots + c_q\mathbf{w}_q = \mathbf{0} . $$
Vectơ $\mathbf{y} = c_1\mathbf{w}_1 + \dots + c_q\mathbf{w}_q$ thuộc $W$. Theo đẳng thức trên, nó cũng bằng $-\sum a_i\mathbf{z}_i - \sum b_i\mathbf{u}_i$, một vectơ thuộc $U$. Vậy $\mathbf{y}$ thuộc $U \cap W$, và $\mathbf{y} = d_1\mathbf{z}_1 + \dots + d_k\mathbf{z}_k$ với các hệ số $d_i$ nào đó. Khi đó $\sum c_i\mathbf{w}_i - \sum d_i\mathbf{z}_i = \mathbf{0}$ là một tổ hợp của cơ sở của $W$, nên mọi $c_i$ và $d_i$ bằng 0. Bây giờ đẳng thức trở thành $\sum a_i\mathbf{z}_i + \sum b_i\mathbf{u}_i = \mathbf{0}$, một tổ hợp của cơ sở của $U$, nên mọi $a_i$ và $b_i$ bằng 0.
:::

Công thức trông giống phép đếm số phần tử của hợp hai tập hữu hạn, $|S \cup T| + |S \cap T| = |S| + |T|$. Chứng minh chính là phép đếm đó, thực hiện trên các cơ sở. Sự tương tự dừng lại ở ba không gian con: công thức cho ba tập hữu hạn không có phiên bản tương ứng cho số chiều (@exr:three-lines).

Kết hợp với @thm:direct-sum-criterion, định lý cho một cách kiểm tra tổng trực tiếp bằng phép đếm: tổng $U + W$ là tổng trực tiếp khi và chỉ khi $\dim (U + W) = \dim U + \dim W$. Định lý còn cho một chặn dưới cho giao. Vì $U + W$ nằm trong $V$, nên $\dim (U + W) \le \dim V$ theo @prop:subspace-dimension, và do đó
$$ \dim (U \cap W) \ge \dim U + \dim W - \dim V . $$ {#eq:intersection-bound}
Với hai mặt phẳng trong $\mathbb{R}^3$, chặn dưới là $2 + 2 - 3 = 1$, nên chúng cắt nhau ít nhất theo một đường thẳng. Với hai đường thẳng trong $\mathbb{R}^3$, chặn dưới là $1 + 1 - 3 < 0$, và nó không cho biết gì.

## Ví dụ trong bốn chiều

Trong $\mathbb{R}^4$, mắt không kiểm tra được các câu trả lời, và công thức làm thay việc đó.

::: example ex:sum-r4 (Các không gian con của $\mathbb{R}^4$)
1. Hai mặt phẳng trong $\mathbb{R}^4$ có thể chỉ gặp nhau tại $\mathbf{0}$. Các mặt phẳng $U = \operatorname{span}(\mathbf{e}_1, \mathbf{e}_2)$ và $W = \operatorname{span}(\mathbf{e}_3, \mathbf{e}_4)$ có $U \cap W = \{\mathbf{0}\}$, nên $\dim (U + W) = 4$, và $\mathbb{R}^4 = U \oplus W$.
2. Hai không gian con có số chiều 3 trong $\mathbb{R}^4$ cắt nhau ít nhất theo một mặt phẳng, theo @eq:intersection-bound: $3 + 3 - 4 = 2$. Lấy $U$ cho bởi $x_1 + x_2 + x_3 + x_4 = 0$ và $W$ cho bởi $x_1 = x_2$. Vectơ $(1, 1, 0, 0)$ thuộc $W$ nhưng không thuộc $U$, nên $U + W$ lớn hơn $U$, và theo @prop:subspace-dimension nó là $\mathbb{R}^4$. Vậy $\dim (U \cap W) = 3 + 3 - 4 = 2$. Kiểm tra trực tiếp: giao cho bởi $x_1 = x_2$ và $2x_1 + x_3 + x_4 = 0$, với hai biến tự do $x_1$ và $x_3$.
3. Cho $U$ sinh bởi $\mathbf{u}_1 = (1, 0, 1, 0)$ và $\mathbf{u}_2 = (0, 1, 0, 1)$, và $W$ sinh bởi $\mathbf{w}_1 = (1, 1, 0, 0)$ và $\mathbf{w}_2 = (0, 0, 1, 1)$. Cả hai đều là mặt phẳng. Vectơ $(1, 1, 1, 1)$ bằng $\mathbf{u}_1 + \mathbf{u}_2$ và cũng bằng $\mathbf{w}_1 + \mathbf{w}_2$, nên nó thuộc cả hai, và giao ít nhất là một đường thẳng. Đoạn tiếp theo cho thấy giao đúng là đường thẳng này.
:::

Với các không gian con của $\mathbb{R}^m$ cho bởi hệ sinh, định lý trở thành một phép tính. Cho các cột của $A$ là một cơ sở của $U$ và các cột của $B$ là một cơ sở của $W$. Khi đó $U + W$ là không gian cột của ma trận khối $[\,A \ B\,]$, nên $\dim (U + W) = \operatorname{rank} [\,A \ B\,]$. Một vectơ của $U \cap W$ có dạng $A\mathbf{x} = B\mathbf{y}$, nghĩa là ứng với một nghiệm của $[\,A \ B\,]\begin{bmatrix} \mathbf{x} \\ -\mathbf{y} \end{bmatrix} = \mathbf{0}$. Trong phần 3 của ví dụ,
$$ [\,A \ B\,] = \begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 \\ 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 1 \end{bmatrix} \longrightarrow \begin{bmatrix} 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & -1 \\ 0 & 0 & 0 & 0 \end{bmatrix} . $$
Hạng bằng 3, nên $\dim (U + W) = 3$ và $\dim (U \cap W) = 2 + 2 - 3 = 1$. Giao là đường thẳng qua $(1, 1, 1, 1)$. Nghiệm đặc biệt $(-1, -1, 1, 1)$ cho $\mathbf{x} = (-1, -1)$ và $\mathbf{y} = (-1, -1)$, và $A\mathbf{x} = -(1, 1, 1, 1)$ là một điểm của đường thẳng đó.

Phép tính này là một trường hợp của một sự kiện tổng quát. Khi các cột của $A$ độc lập và các cột của $B$ độc lập, ánh xạ từ $N([\,A \ B\,])$ tới $U \cap W$ biến $(\mathbf{x}, -\mathbf{y})$ thành $A\mathbf{x}$ là một tương ứng một đối một bảo toàn tổng và bội. Vậy $\dim (U \cap W) = \dim N([\,A \ B\,])$, và @eq:dim-column-null lại cho định lý trong trường hợp này: $\dim (U + W) + \dim (U \cap W) = \operatorname{rank} [\,A \ B\,] + \dim N([\,A \ B\,])$, và tổng này bằng số cột $\dim U + \dim W$.

Thư viện Lean của cuốn sách phát biểu @thm:dimension-of-sum bằng `finrank` của Mathlib, trong đó `U ⊔ W` là tổng và `U ⊓ W` là giao, và chứng minh nó bằng `Submodule.finrank_sup_add_finrank_inf_eq`. @exr:dimension-of-sum-proof yêu cầu viết chứng minh trong bài bằng Lean.

::: lean thm:dimension-of-sum
:::

::: check chk:dimension-of-sum
1. Các không gian con $U$ và $W$ của $\mathbb{R}^5$ đều có số chiều 3. $\dim (U \cap W)$ có thể bằng bao nhiêu?
2. Hai không gian con có số chiều 4 trong $\mathbb{R}^6$ có thể chỉ gặp nhau tại $\mathbf{0}$ không?
3. $U$ và $W$ là các không gian con của $\mathbb{R}^4$ với $\dim U = 2$, $\dim W = 3$ và $U \cap W = \{\mathbf{0}\}$. Điều này có thể xảy ra không?
:::
