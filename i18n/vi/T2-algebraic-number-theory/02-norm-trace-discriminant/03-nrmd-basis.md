---
title: "Biệt thức của một cơ sở"
source: content/T2-algebraic-number-theory/02-norm-trace-discriminant/03-nrmd-basis.md
source_hash: "e7fe5fdd"
translator: agent
reviewed_by: ""
---

Định thức của @sec:nrmd-opening, lấy từ vết của mọi tích của một cơ sở, bây giờ được đặt tên và có ba tính chất. Nó là bình phương của một định thức các phép nhúng, nó thay đổi theo một bình phương khi đổi cơ sở, và với một cơ sở của $\mathcal{O}_K$ nó không phụ thuộc vào cơ sở.

## Định nghĩa và công thức bình phương

::: definition def:nrmd-discriminant (Biệt thức của một cơ sở)
Cho $K$ là một trường số bậc $n$, và cho $w_1, \dots, w_n$ là một cơ sở của $K$ trên $\mathbb{Q}$. Khi đó **biệt thức của một cơ sở** là định thức gồm vết của các tích của nó,
$$ \operatorname{disc}(w_1, \dots, w_n) = \det\bigl(\operatorname{Tr}(w_i w_j)\bigr)_{1 \le i, j \le n} . $$ {#eq:nrmd-disc}
:::

::: lean def:nrmd-discriminant
:::

Nó là một số hữu tỉ. Nó khác không, vì dạng vết của một mở rộng tách được là không suy biến (A7, @lem:intx-trace-form). Nếu mọi $w_i$ là số nguyên của $K$, thì nó nằm trong $\mathbb{Z}$, theo @prop:nrmd-embeddings. Thứ tự của các $w_i$ không có ảnh hưởng, vì một hoán vị thay đổi các hàng và các cột theo cùng một cách.

Với $K = \mathbb{Q}(\sqrt 5)$ và cơ sở $1, \omega$ với $\omega = (1 + \sqrt 5)/2$, @fig:nrmd-trace-form cho thấy bảng các vết. Ở đây $\omega^2 = \omega + 1$ có vết $3$, và biệt thức là $2 \cdot 3 - 1 \cdot 1 = 5$.

::: figure fig:nrmd-trace-form {fig=t2-nrmd-trace-form width=0.62}
Các tích của cơ sở $1, \omega$ của $\mathbb{Q}(\sqrt 5)$ ở bên trái, và vết của chúng ở bên phải. Định thức của bảng bên phải là biệt thức $5$.
:::

::: proposition prop:nrmd-square (Biệt thức là bình phương của một định thức)
Cho $\sigma_1, \dots, \sigma_n$ là các phép nhúng của $K$ vào $\mathbb{C}$. Khi đó
$$ \operatorname{disc}(w_1, \dots, w_n) = \det\bigl(\sigma_i(w_j)\bigr)^2 . $$ {#eq:nrmd-square}
:::

::: proof
Cho $S$ là ma trận có phần tử $\sigma_i(w_j)$ ở hàng $i$ và cột $j$. Phần tử của $S^{\mathsf T}S$ ở hàng $j$ và cột $l$ là $\sum_i \sigma_i(w_j)\sigma_i(w_l) = \sum_i \sigma_i(w_j w_l)$. Đây là $\operatorname{Tr}(w_j w_l)$ theo @eq:nrmd-absolute. Vậy biệt thức là $\det(S^{\mathsf T}S) = \det(S)^2$.
:::

::: lean prop:nrmd-square
:::

Số $\det(S)$ có thể vô tỉ hoặc không thực. Với $1, \sqrt 2$ nó là $-2\sqrt 2$, và với $1, i$ nó là $-2i$. Các bình phương là $8$ và $-4$.

::: example ex:nrmd-area (Một diện tích)
Cho $d > 0$ không có ước chính phương, $d \ne 1$, và $K = \mathbb{Q}(\sqrt d)$. Đặt $\alpha$ tại điểm $(\sigma_1(\alpha), \sigma_2(\alpha))$ của mặt phẳng. Một cơ sở $w_1, w_2$ cho hai vectơ, và theo @eq:nrmd-square diện tích hình bình hành của chúng là $\lvert\det(S)\rvert = \sqrt{\operatorname{disc}(w_1, w_2)}$. Trong @fig:nrmd-area các diện tích là $\sqrt 5$ với $1, \omega$ và $\sqrt 8$ với $1, \sqrt 2$.

Với $d < 0$ ta đặt $\alpha$ tại điểm $(\operatorname{Re}\alpha, \operatorname{Im}\alpha)$. Với $w_1 = a_1 + b_1 i$ và $w_2 = a_2 + b_2 i$, phép nhúng thứ hai là liên hợp phức của phép nhúng thứ nhất, và $\det(S) = -2i(a_1 b_2 - a_2 b_1)$. Vậy biệt thức bằng $-4$ lần bình phương của diện tích. Với $1, i$ diện tích là $1$ và biệt thức là $-4$.
:::

::: figure fig:nrmd-area {fig=t2-nrmd-area width=0.95}
Các số nguyên của $\mathbb{Q}(\sqrt 5)$ và của $\mathbb{Q}(\sqrt 2)$ tại các điểm $(\sigma_1(\alpha), \sigma_2(\alpha))$. Các hình bình hành của các cơ sở nguyên $1, \omega$ và $1, \sqrt 2$ có các diện tích $\sqrt 5$ và $\sqrt 8$. Bình phương của các diện tích này là các biệt thức.
:::

## Đổi cơ sở

::: proposition prop:nrmd-change (Đổi cơ sở)
Cho $w_1, \dots, w_n$ và $v_1, \dots, v_n$ là các cơ sở của $K$ trên $\mathbb{Q}$ với $v_i = \sum_j p_{ij} w_j$, và đặt $P = (p_{ij})$. Khi đó
$$ \operatorname{disc}(v_1, \dots, v_n) = \det(P)^2 \operatorname{disc}(w_1, \dots, w_n) . $$ {#eq:nrmd-change}
Vậy mọi cơ sở của $K$ có biệt thức cùng dấu. Nếu hai cơ sở sinh ra cùng một nhóm con của $K$, thì các biệt thức bằng nhau.
:::

::: proof
Công thức là A7, @eq:intx-disc-change. Nó cũng suy ra từ @prop:nrmd-square, vì ma trận của các $\sigma_i(v_j)$ là $S P^{\mathsf T}$. Số $\det(P)$ là hữu tỉ và khác không, nên bình phương của nó dương. Nếu hai cơ sở sinh ra cùng một nhóm con, thì $P$ và $P^{-1}$ có các phần tử trong $\mathbb{Z}$. Vậy $\det(P)$ là $1$ hoặc $-1$, và bình phương của nó là $1$.
:::

::: lean prop:nrmd-change
:::

Chẳng hạn, $1, 5\sqrt 3$ là $1, \sqrt 3$ với phần tử thứ hai nhân với $5$. Vậy biệt thức của nó là $25 \cdot 12 = 300$.

::: definition def:nrmd-field-discriminant (Biệt thức của trường số)
Với một trường số $K$, ta gọi biệt thức của một cơ sở nguyên của $K$ là **biệt thức của trường số** đó. Ta viết nó là $d_K$.
:::

::: lean def:nrmd-field-discriminant
:::

Một cơ sở nguyên tồn tại theo @thm:nfld-integral-basis, và hai cơ sở nguyên bất kỳ sinh ra cùng một nhóm $\mathcal{O}_K$. Vậy $d_K$ được định nghĩa tốt, và nó là một số nguyên khác không có dấu. Với $K = \mathbb{Q}$ cơ sở là $1$ và $d_{\mathbb{Q}} = 1$. Với một số $d \neq 0, 1$ không có ước chính phương, A7, @prop:intx-discriminant cho
$$ d_{\mathbb{Q}(\sqrt d)} = \begin{cases} d & \text{nếu } d \equiv 1 \pmod 4 , \\ 4d & \text{nếu } d \equiv 2, 3 \pmod 4 . \end{cases} $$ {#eq:nrmd-quadratic}
Vậy $\mathbb{Q}(\sqrt 5)$, $\mathbb{Q}(\sqrt 2)$, $\mathbb{Q}(\sqrt 3)$, $\mathbb{Q}(i)$ và $\mathbb{Q}(\sqrt{-5})$ có các biệt thức $5$, $8$, $12$, $-4$ và $-20$. Với các trường bậc hai, biệt thức xác định trường, vì $d_K$ cho lại $d$. Ở bậc cao hơn, các trường khác nhau có thể có cùng biệt thức.

::: pitfall pit:nrmd-not-a-basis (Chỉ dành cho một cơ sở)
Định nghĩa cần đúng $n$ phần tử tạo thành một cơ sở của $K$. Với $n$ phần tử phụ thuộc tuyến tính trên $\mathbb{Q}$, định thức @eq:nrmd-disc bằng $0$, vì các hàng có cùng hệ thức phụ thuộc đó. Một danh sách có nhiều hơn hoặc ít hơn $n$ phần tử không có biệt thức.
:::

::: check chk:nrmd-basis
1. Tính $\operatorname{disc}(1, \sqrt{-5})$ từ các vết, rồi tính lại từ các phép nhúng.
2. Cho $w_1, w_2, w_3$ có biệt thức $-23$. Tìm $\operatorname{disc}(w_1, w_2 + 4w_1, 2w_3)$.
3. Tìm diện tích hình bình hành của $1, \sqrt 3$ trong mặt phẳng các điểm $(\sigma_1(\alpha), \sigma_2(\alpha))$.
4. Một cơ sở gồm các số nguyên của $\mathbb{Q}(\sqrt 5)$ có thể có biệt thức $15$ không?
:::
