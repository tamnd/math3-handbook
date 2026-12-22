---
title: Dạng toàn phương trên một trường
source: content/A2-advanced-linear-algebra/10-forms/03-form-quadratic.md
source_hash: "89672c3f"
translator: agent
reviewed_by: ""
---

## Dạng toàn phương và phép phân cực

Trong A1, một dạng toàn phương là một hàm $x^{\mathsf T}Ax$ trên $\mathbb{R}^n$. Trên một trường tổng quát, ta định nghĩa nó không cần ma trận, bằng hai tính chất của nó.

::: definition def:form-quadratic-field (Dạng toàn phương trên một trường)
Một **dạng toàn phương trên một trường** $F$, trên một không gian vectơ $V$ trên $F$, là một ánh xạ $Q : V \to F$ sao cho $Q(av) = a^2Q(v)$ với mọi $a$ trong $F$ và $v$ trong $V$, và sao cho
$$ B_Q(u, v) = Q(u + v) - Q(u) - Q(v) $$
là một dạng song tuyến tính. Hai dạng toàn phương $Q$ và $Q'$ trên $F^n$ là các [dạng toàn phương tương đương]{.idx} khi $Q'(x) = Q(Px)$ với một ma trận khả nghịch $P$.
:::

::: lean def:form-quadratic-field
:::

Dạng $B_Q$ là đối xứng. Trong tọa độ, một dạng toàn phương là một đa thức thuần nhất bậc 2, $Q(x) = \sum_{i \le j} c_{ij}x_ix_j$ (@exr:form-quadratic-polynomial). Mỗi dạng song tuyến tính đối xứng $B$ cho dạng toàn phương $Q(v) = B(v, v)$, và khi đó $B_Q = 2B$. Khi ta có thể chia cho 2, điều này đi được theo cả hai chiều.

::: theorem thm:form-polarization (Phép phân cực)
Cho $1 + 1 \neq 0$ trong $F$. Các ánh xạ $B \mapsto Q$ với $Q(v) = B(v, v)$ và $Q \mapsto B$ với
$$ B(u, v) = \tfrac12\left(Q(u + v) - Q(u) - Q(v)\right) $$ {#eq:form-polarization}
là các song ánh ngược nhau giữa các dạng song tuyến tính đối xứng và các dạng toàn phương trên $V$.
:::

::: proof
Nếu $Q(v) = B(v, v)$ với $B$ đối xứng, thì $Q(u + v) - Q(u) - Q(v) = B(u, v) + B(v, u) = 2B(u, v)$, nên @eq:form-polarization trả lại $B$. Ngược lại, cho $Q$ là một dạng toàn phương và $B = \frac12B_Q$. Khi đó $B$ song tuyến tính và đối xứng, và $B(v, v) = \frac12(Q(2v) - 2Q(v)) = \frac12(4Q(v) - 2Q(v)) = Q(v)$.
:::

::: lean thm:form-polarization
:::

Viết bằng ma trận, đa thức $\sum_{i \le j} c_{ij}x_ix_j$ ứng với ma trận đối xứng có các phần tử đường chéo $c_{ii}$ và các phần tử $c_{ij}/2$ ngoài đường chéo. Vậy $x_1^2 + 6x_1x_2 + 5x_2^2$ có ma trận $\begin{pmatrix} 1 & 3 \\ 3 & 5 \end{pmatrix}$. Hai dạng toàn phương tương đương đúng khi các ma trận của chúng tương đẳng, và @thm:form-orthogonal-basis nói rằng mọi dạng toàn phương đều tương đương với một [dạng chéo]{.idx} $d_1x_1^2 + \dots + d_nx_n^2$. Trường hợp thực là phương pháp Lagrange: bổ sung thành bình phương, mỗi lần một biến.

Trong đặc số 2, phép phân cực không còn đúng. Trên $\mathbb{F}_2$, dạng $Q(x) = x_1x_2$ không phải là $B(x, x)$ với bất kỳ $B$ đối xứng nào, vì $B(x, x) = a_{11}x_1^2 + a_{22}x_2^2$ khi $1 + 1 = 0$. Vậy trong đặc số 2, một dạng toàn phương mang nhiều thông tin hơn dạng song tuyến tính $B_Q$ của nó, và lý thuyết ở đó khác hẳn. Từ đây trở đi ta giả sử $1 + 1 \neq 0$.

## Câu trả lời phụ thuộc vào trường

Khi nào hai dạng chéo tương đương? Nhân $x_k$ với một $c$ khác không thì $d_k$ được nhân với $c^2$. Vậy chỉ có lớp của $d_k$ theo modulo các bình phương khác không là quan trọng, và câu trả lời phụ thuộc vào những số nào là bình phương trong $F$.

- Trên $\mathbb{C}$ mọi số đều là bình phương, và hạng là bất biến duy nhất, như @sec:form-orthogonal-bases đã chỉ ra.
- Trên $\mathbb{R}$ các bình phương là các số không nhỏ hơn 0, và mỗi $d_k$ có thể được đưa về $1$, $-1$ hoặc $0$. @sec:form-inertia đếm các dấu.
- Trên $\mathbb{Q}$ có nhiều lớp. Ví dụ $x^2 + y^2$ và $x^2 + 3y^2$ không tương đương, vì các định thức 1 và 3 sai khác một thừa số không phải là bình phương của một phân số. Nhưng $2x^2 + 2y^2$ tương đương với $x^2 + y^2$, vì $2x^2 + 2y^2 = (x + y)^2 + (x - y)^2$.
- Trên $\mathbb{F}_p$ với $p$ lẻ, một nửa các số khác không là bình phương. Mọi số đều là tổng của hai bình phương (@exr:form-two-squares), và một dạng không suy biến tương đương với $x_1^2 + \dots + x_{n-1}^2 + dx_n^2$, trong đó $d$ bằng 1 hoặc một số cố định không phải là bình phương [@serre1973]. Vậy với mỗi hạng có hai lớp.

@fig:form-finite-conic vẽ một dạng toàn phương trên một trường hữu hạn.

::: figure fig:form-finite-conic {fig=a2-form-finite-conic width=0.95}
Các điểm của $x^2 + y^2 = 1$ trong mặt phẳng $\mathbb{F}_p^2$, với $p = 11$ (bên trái) và $p = 13$ (bên phải), là các chấm tô màu trong lưới $p \times p$. Mỗi "đường tròn" có 12 điểm: $p + 1$ khi $p$ chia cho 4 dư 3, và $p - 1$ khi nó chia cho 4 dư 1. Trong trường hợp thứ hai $-1 = 5^2$ là một bình phương, và hai đường thẳng đẳng hướng $y = 5x$ và $y = -5x$ (màu xám) không cắt đường cong tại điểm nào. Chúng là hai hướng mà đường cong bị mất.
:::

::: check chk:form-quadratic
Viết ma trận đối xứng của $Q(x) = 3x_1^2 - 4x_1x_2 + x_2x_3$ trên $\mathbb{Q}$, và dùng @eq:form-polarization để tìm $B(e_1, e_2)$.
:::
