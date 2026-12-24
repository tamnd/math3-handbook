---
title: "Chỗ các định lý dừng lại"
source: content/A9-lie-algebras/03-nilpotent-solvable/06-nsol-limits.md
source_hash: "8b67ea29"
translator: agent
reviewed_by: ""
---

Mục này chỉ ra rằng không thể bỏ tính chất nào trong hai tính chất của $\mathbb{C}$ đã dùng trong @sec:nsol-lie, và định lý Engel hỏi về mọi phần tử, không phải về một cơ sở.

Cho $k$ có đặc số $p > 0$. Đánh số cơ sở của $V = k^p$ là $e_0, e_1, \dots, e_{p-1}$, và đọc các chỉ số theo mod $p$. Cho $x$ là phép dịch vòng và $y$ là ánh xạ chéo

$$
x e_i = e_{i+1}, \qquad y e_i = i\, e_i \qquad (i = 0, 1, \dots, p - 1).
$$

Với $p = 3$, trong đó các cột cho ảnh của $e_0, e_1, e_2$,

$$
x = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}, \qquad y = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 2 \end{pmatrix}, \qquad yx - xy = \begin{pmatrix} 0 & 0 & -2 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}.
$$

Trên $\mathbb{Q}$ phần tử ở góc là $-2$. Theo mod $3$ nó là $1$, và khi đó $[y, x] = x$ (@fig:nsol-char-p).

::: figure fig:nsol-char-p {fig=a9-nsol-char-p width=0.9}
Các ánh xạ $x$ và $y$ với $p = 3$ trên cơ sở $e_0, e_1, e_2$, đặt trên một đường tròn. Các mũi tên của $x$ đi một vòng quanh đường tròn, và $y$ nhân $e_i$ với $i$. Móc $[y, x]$ chuyển $e_i$ thành $(i + 1 - i)e_{i+1}$ với $i = 0, 1$, và $e_2$ thành $(0 - 2)e_0 = e_0$, vì $-2 = 1$ theo mod $3$. Vậy $[y, x] = x$.
:::

::: proposition prop:nsol-char-p (Một đại số giải được không có vectơ riêng chung) {lean="none: an explicit example in characteristic p; Mathlib has no such example"}
Cho $k$ là một trường đặc số $p > 0$, và cho $x$ và $y$ là các ánh xạ ở trên của $V = k^p$. Khi đó $[y, x] = x$, nên không gian $L$ sinh bởi $x$ và $y$ là một đại số con giải được của $\mathfrak{gl}(V)$ có số chiều $2$. Nhưng $x$ và $y$ không có vectơ riêng chung.
:::

::: proof
Với $i = 0, \dots, p - 2$, $[y, x] e_i = y e_{i+1} - x(i e_i) = (i + 1) e_{i+1} - i e_{i+1} = e_{i+1}$. Với $i = p - 1$, $[y, x] e_{p-1} = y e_0 - (p - 1) e_0 = (1 - p) e_0 = e_0$, vì $p = 0$ trong $k$. Vậy $[y, x] e_i = x e_i$ với mọi $i$, và $[y, x] = x$. Khi đó $[L, L] = kx$ và $[kx, kx] = 0$, nên $L$ giải được. Các ánh xạ $x$ và $y$ độc lập, vì $y$ là ánh xạ chéo và $x$ thì không.

Các trị riêng $0, 1, \dots, p - 1$ của $y$ là các phần tử phân biệt của $k$. Vậy mỗi vectơ riêng của $y$ là một bội khác không của một $e_i$. Nhưng $x e_i = e_{i+1}$ không phải là một bội của $e_i$, vì $p \ge 2$. Vậy không có vectơ riêng nào của $y$ là một vectơ riêng của $x$.
:::

Chứng minh của @thm:nsol-lie hỏng ở bổ đề. Ở đây $K = [L, L] = kx$. Vì $x^p = 1$, $x$ có đa thức đặc trưng $t^p - 1 = (t - 1)^p$, và các vectơ riêng của nó là các bội của $u = e_0 + e_1 + \dots + e_{p-1}$. Vậy $W = ku$. Nhưng $yu = e_1 + 2e_2 + \dots + (p - 1)e_{p-1}$ không nằm trong $W$. Trong chứng minh của @lem:nsol-invariance, với $w = u$ và $y$ giữ vai trò của $x$, các vectơ $u, yu, \dots, y^{p-1}u$ sinh ra $V$. Vậy $m = p$, và $m\lambda([x, y]) = p \cdot (-1) = 0$ trong $k$ không cho thông tin nào.

Hàm Go `CommonEigenvectorsMod` thử mọi đường thẳng của $\mathbb{F}_p^p$ với $p = 2, 3, 5, 7$. Nó tìm được $p$ đường thẳng riêng của $y$, một đường thẳng riêng của $x$, và không có đường thẳng chung nào.

Trên $\mathbb{R}$ các trị riêng có thể không tồn tại. Các bội thực của phép quay một phần tư vòng $J$

$$
L = \mathbb{R} J, \qquad J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix},
$$

tạo thành một đại số con abel, do đó giải được, của $\mathfrak{gl}_2(\mathbb{R})$. Đa thức đặc trưng của $J$ là $t^2 + 1$, không có nghiệm thực, nên $L$ không có vectơ riêng chung trong $\mathbb{R}^2$. Trên $\mathbb{C}$, $J$ có các vectơ riêng $(1, -i)$ và $(1, i)$.

::: example ex:nsol-sl2-nilpotent-basis (Một cơ sở gồm các ma trận lũy linh)
Cho $k$ có đặc số khác $2$. Trong $\mathfrak{sl}_2$ lấy

$$
e = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}, \qquad f = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}, \qquad h + e - f = \begin{pmatrix} 1 & 1 \\ -1 & -1 \end{pmatrix}.
$$

Mỗi ma trận có bình phương bằng $0$: với ma trận thứ ba, tích có các phần tử $1 - 1$, $1 - 1$, $-1 + 1$ và $-1 + 1$. Ba ma trận này độc lập, vì $h = (h + e - f) - e + f$, nên chúng tạo thành một cơ sở của $\mathfrak{sl}_2$. Mỗi ma trận là một phần tử ad-lũy linh theo @lem:nsol-ad-of-nilpotent. Vậy mà $\mathfrak{sl}_2$ không lũy linh, và thậm chí không giải được, theo @ex:nsol-solvable-examples. Phần tử $h$ không ad-lũy linh: $\operatorname{ad} h$ có các trị riêng $2$, $0$ và $-2$, với các vectơ riêng $e$, $h$ và $f$.
:::

::: check chk:nsol-limits
1. Với $p = 2$, viết $x$ và $y$ ra và kiểm tra rằng $[y, x] = x$ trên $\mathbb{F}_2$.
2. Đại số $\mathbb{R}J$ có vectơ riêng chung trong $\mathbb{R}^2$ không nếu ta thêm ma trận đơn vị vào nó?
3. Ma trận $e + f$ có lũy linh không? Nó có phải là một phần tử ad-lũy linh của $\mathfrak{sl}_2(\mathbb{C})$ không?
:::
