---
title: Không gian con
source: content/A1-linear-algebra/04-spaces/03-subspaces.md
source_hash: "069b775c"
translator: agent
reviewed_by: ""
---

Các dãy tuân theo quy tắc Fibonacci nằm trong không gian mọi dãy số. Các nghiệm của $A\mathbf{x} = \mathbf{0}$ nằm trong $\mathbb{R}^n$, và các đa thức nằm trong tập các hàm số trên $\mathbb{R}$. Trong mỗi trường hợp, một không gian vectơ nhỏ hơn nằm trong một không gian lớn hơn và dùng các phép toán của không gian lớn. Mục này đặt tên cho những tập như vậy và đưa ra một phép thử ngắn gọn cho chúng.

::: definition def:subspace (Không gian con)
Cho $V$ là một [[vector-space|không gian vectơ]]. Một **không gian con** của $V$ là một tập con $S$ của $V$ mà là một không gian vectơ với phép cộng và phép nhân vô hướng của $V$.
:::

::: lean def:subspace
:::

Để kiểm tra trực tiếp theo định nghĩa, ta phải kiểm tra rằng tổng và bội của các vectơ của $S$ vẫn nằm trong $S$, tìm vectơ không và các vectơ đối trong $S$, rồi kiểm tra tám quy tắc. Phần lớn công việc này đã được làm sẵn, vì các quy tắc đúng cho mọi vectơ của $V$, và các vectơ của $S$ nằm trong số đó. Định lý sau giữ lại phần việc còn lại.

::: theorem thm:subspace-test (Phép thử không gian con)
Cho $V$ là một không gian vectơ. Một tập con $S$ của $V$ là không gian con khi và chỉ khi

1. $S$ chứa vectơ không $\mathbf{0}$ của $V$;
2. $\mathbf{u} + \mathbf{v}$ thuộc $S$ với mọi $\mathbf{u}$ và $\mathbf{v}$ thuộc $S$;
3. $c\mathbf{v}$ thuộc $S$ với mỗi $\mathbf{v}$ thuộc $S$ và mỗi số thực $c$.
:::

::: proof
Trước hết giả sử $S$ là một không gian con. Các điều kiện 2 và 3 đúng, vì các phép toán của $V$ phải cho các vectơ của $S$ khi $S$ là không gian vectơ với các phép toán đó. Với điều kiện 1, gọi $\mathbf{z}$ là vectơ không của không gian vectơ $S$. Quy tắc 3 trong $S$ cho $\mathbf{z} + \mathbf{z} = \mathbf{z}$, và đây là một đẳng thức trong $V$, nên $\mathbf{z} = \mathbf{0}$ theo @eq:self-sum. Do đó $\mathbf{0}$ thuộc $S$.

Bây giờ giả sử ba điều kiện được thỏa mãn. Theo các điều kiện 2 và 3, các phép toán của $V$ cho các vectơ của $S$ khi ta áp dụng chúng cho các vectơ của $S$. Vectơ không $\mathbf{0}$ thuộc $S$ theo điều kiện 1. Với $\mathbf{v}$ thuộc $S$, vectơ đối $-\mathbf{v} = (-1)\mathbf{v}$ (@prop:scalar-rules) thuộc $S$ theo điều kiện 3. Tám quy tắc đúng cho mọi vectơ của $V$, nên chúng đúng cho các vectơ của $S$. Do đó $S$ là một không gian vectơ với các phép toán của $V$.
:::

Có thể thay điều kiện 1 bằng điều kiện $S$ khác rỗng. Nếu $S$ chứa một vectơ $\mathbf{v}$ nào đó thì điều kiện 3 với $c = 0$ cho $0\mathbf{v} = \mathbf{0}$ thuộc $S$. Trong thực hành, điều kiện 1 kiểm tra nhanh hơn, và nên thử nó trước tiên: một tập không chứa $\mathbf{0}$ thì không phải không gian con, và không cần kiểm tra gì thêm.

Gộp lại, các điều kiện 2 và 3 nói rằng $S$ đóng với các tổ hợp tuyến tính. Nếu $\mathbf{v}_1, \dots, \mathbf{v}_k$ thuộc $S$ thì mỗi $c_i\mathbf{v}_i$ thuộc $S$ theo điều kiện 3, và tổng của chúng thuộc $S$ theo điều kiện 2, dùng $k - 1$ lần. Vậy một không gian con chứa mọi tổ hợp tuyến tính của các vectơ của nó.

## Ví dụ

::: example ex:subspaces (Không gian con)
1. Trong mỗi không gian vectơ $V$, tập $\{\mathbf{0}\}$ và chính $V$ là các không gian con. Ta gọi $\{\mathbf{0}\}$ là không gian con không.
2. Cho $\mathbf{v} \neq \mathbf{0}$ thuộc $\mathbb{R}^n$. Đường thẳng $\{t\mathbf{v} : t \in \mathbb{R}\}$ đi qua gốc tọa độ là một không gian con: nó chứa $0\mathbf{v} = \mathbf{0}$, và $s\mathbf{v} + t\mathbf{v} = (s + t)\mathbf{v}$ cũng như $c(t\mathbf{v}) = (ct)\mathbf{v}$ đều nằm trên nó.
3. Cho $A$ là ma trận cỡ $m \times n$. Các nghiệm của $A\mathbf{x} = \mathbf{0}$ lập thành một không gian con của $\mathbb{R}^n$. Nó chứa $\mathbf{0}$, và các điều kiện 2 và 3 chính là @prop:homogeneous-closed. @sec:column-and-null-space gọi nó là không gian null của $A$.
4. Các ma trận đối xứng cỡ $n \times n$ lập thành một không gian con của $\mathbb{R}^{n \times n}$. Ma trận không là ma trận đối xứng, và nếu $A^{\mathsf T} = A$ và $B^{\mathsf T} = B$ thì $(A + B)^{\mathsf T} = A^{\mathsf T} + B^{\mathsf T} = A + B$ và $(cA)^{\mathsf T} = cA^{\mathsf T} = cA$.
5. Mỗi $\mathcal{P}_n$ là một không gian con của $\mathcal{P}$, và $\mathcal{P}$ là một không gian con của $\mathcal{F}(\mathbb{R})$, với các phép toán theo giá trị.
6. Các đa thức $p$ thuộc $\mathcal{P}_2$ có $p(1) = 0$ lập thành một không gian con. Đa thức không có giá trị 0 tại 1, và nếu $p(1) = q(1) = 0$ thì $(p + q)(1) = 0 + 0 = 0$ và $(cp)(1) = c \cdot 0 = 0$.
7. Các dãy tuân theo quy tắc Fibonacci @eq:fibonacci-rule lập thành một không gian con của không gian các dãy số, theo @ex:fibonacci-sum.
:::

Trong ví dụ 6, điều kiện $p(1) = 0$ là một phương trình tuyến tính theo các hệ số: $a_0 + a_1 + a_2 = 0$. Trong ví dụ 4, điều kiện $A^{\mathsf T} = A$ là một danh sách các phương trình tuyến tính $a_{ij} - a_{ji} = 0$. Quy tắc Fibonacci là một danh sách các phương trình tuyến tính $a_{k+2} - a_{k+1} - a_k = 0$, mỗi phương trình ứng với một $k$. Trong tất cả các trường hợp này, không gian con là tập nghiệm của các phương trình tuyến tính thuần nhất, và chứng minh của @prop:homogeneous-closed áp dụng được cho nó. Khi vế phải của một phương trình khác 0, tập hợp vi phạm điều kiện 1. Các đa thức có $p(1) = 1$ không lập thành không gian con, vì đa thức không có $p(1) = 0$.

@fig:subspace-or-not vẽ bốn tập con của mặt phẳng: một không gian con và ba tập không thỏa mãn. Mỗi tập vi phạm một điều kiện khác nhau của phép thử.

::: figure fig:subspace-or-not {fig=a1-subspace-or-not width=0.95}
Một không gian con của $\mathbb{R}^2$ và ba tập con không phải là không gian con. (a) Đường thẳng $y = x/2$ qua gốc tọa độ chứa $\mathbf{u}$, $\mathbf{v}$ và $\mathbf{u} + \mathbf{v}$. (b) Đường thẳng $y = x/2 + 1$ không chứa $\mathbf{0}$, và tổng của hai điểm trên nó, chấm rỗng, nằm ngoài đường thẳng. (c) Hợp của hai trục tọa độ chứa $\mathbf{u}$ và $\mathbf{v}$ nhưng không chứa $\mathbf{u} + \mathbf{v}$. (d) Góc phần tư $x \ge 0$, $y \ge 0$ đóng với phép cộng nhưng chứa $\mathbf{v}$ mà không chứa $-\mathbf{v}$.
:::

::: example ex:not-subspaces (Các tập con không qua được phép thử)
1. Đường thẳng $y = x/2 + 1$ vi phạm điều kiện 1. Nó cũng vi phạm điều kiện 2: $(-1.6, 0.2)$ và $(0.8, 1.4)$ nằm trên nó, nhưng tổng $(-0.8, 1.6)$ của chúng có $x/2 + 1 = 0.6 \neq 1.6$.
2. Hợp của trục $x$ và trục $y$ chứa $\mathbf{0}$ và đóng với phép nhân vô hướng, vì bội của một điểm trên một trục vẫn nằm trên trục đó. Nó vi phạm điều kiện 2: $(1, 0) + (0, 1) = (1, 1)$ không nằm trên trục nào.
3. Góc phần tư gồm các vectơ $(x, y)$ với $x \ge 0$ và $y \ge 0$ chứa $\mathbf{0}$ và đóng với phép cộng. Nó vi phạm điều kiện 3: $(-1)(1, 1) = (-1, -1)$ không thuộc nó.
4. Các vectơ của $\mathbb{R}^2$ có thành phần nguyên chứa $\mathbf{0}$ và đóng với phép cộng và phép lấy vectơ đối, nhưng $\tfrac12 (1, 0)$ không nằm trong số đó. Tập này vi phạm điều kiện 3.
:::

::: pitfall pit:sums-not-enough
Đóng với phép cộng chưa đủ để thành không gian con, và đóng với phép nhân vô hướng cũng vậy. Các ví dụ 3 và 4 ở trên đóng với phép cộng nhưng vi phạm điều kiện 3, còn ví dụ 2 đóng với phép nhân vô hướng nhưng vi phạm điều kiện 2. Hãy kiểm tra cả ba điều kiện, và kiểm tra với các vectơ tùy ý của $S$ và các số $c$ tùy ý, không phải với vài giá trị được chọn sẵn. Thử với một cặp vectơ có thể chỉ ra một tập không phải là không gian con, nhưng không thể chỉ ra nó là không gian con.
:::

::: remark rem:subspaces-of-r3
Các không gian con của $\mathbb{R}^2$ là không gian con không, các đường thẳng qua gốc tọa độ và chính $\mathbb{R}^2$ (@exr:subspaces-of-plane). Các không gian con của $\mathbb{R}^3$ là không gian con không, các đường thẳng qua gốc tọa độ, các mặt phẳng qua gốc tọa độ và $\mathbb{R}^3$. Một đường thẳng hay một mặt phẳng không đi qua gốc tọa độ không bao giờ là không gian con, vì nó không chứa $\mathbf{0}$. Chứng minh rằng $\mathbb{R}^3$ không có không gian con nào khác cần đến số chiều ở Chương 5.
:::

Thư viện Lean của cuốn sách phát biểu định nghĩa cho một tập con `S` của `V`. Tập này là không gian con khi nó là tập các vectơ của một `Submodule` của Mathlib, dạng không gian con của Mathlib. Thư viện phát biểu phép thử không gian con với ba điều kiện như trong văn bản và chứng minh cả hai chiều. Nó làm việc trên một trường `K` bất kỳ thay cho $\mathbb{R}$, như @sec:other-fields.

::: lean thm:subspace-test
:::

::: check chk:subspaces
1. Tập các vectơ $(x, y, z)$ của $\mathbb{R}^3$ có $x + y + z = 0$ có là không gian con không? Còn với $x + y + z = 1$? Với $xyz = 0$?
2. Tập các ma trận cỡ $2 \times 2$ có vết $a_{11} + a_{22} = 0$ có là không gian con của $\mathbb{R}^{2 \times 2}$ không?
3. Tập các đa thức thuộc $\mathcal{P}_3$ có $p(0) = p(1)$ có là không gian con không? Còn với $p(0) = 1$ thì sao?
:::
