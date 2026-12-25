---
title: "Những biểu diễn nào là thực"
source: content/A8-representations-of-finite-groups/10-frobenius-schur/01-fsi-opening.md
source_hash: "397a21cd"
translator: agent
reviewed_by: ""
---

## Hai nhóm, một bảng

Cho $D_4$ tác động trên hình vuông có các đỉnh $(\pm 1, 0)$ và $(0, \pm 1)$, như trong @sec:rgal-examples. Phép quay $r$ và phép phản xạ $s$ tác động bằng các ma trận thực
$$ \rho(r) = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad \rho(s) = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}. $$
Đặc trưng của nó là $\psi = (2, -2, 0, 0, 0)$ trên các lớp của $1$, $r^2$, $r$, $s$ và $rs$. Nhóm quaternion $Q_8$ có một biểu diễn bậc $2$ với các ma trận
$$ \sigma(i) = \begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}, \qquad \sigma(j) = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}, \qquad \sigma(k) = \begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}. $$
Đặc trưng của nó là $(2, -2, 0, 0, 0)$ trên các lớp của $1$, $-1$, $i$, $j$ và $k$. Qua phép ghép cặp của @prop:ctab-d4-q8, hai đặc trưng này bằng nhau. @fig:fsi-opening đặt hai nhóm cạnh nhau.

Liệu một phép đổi cơ sở có thể làm các ma trận của $\sigma$ thành thực không? Giả sử mọi $P\sigma(g)P^{-1}$ đều thực. Lấy trung bình một tích trong thực như trong @thm:msk-invariant-inner-product, ta có thể coi chúng nằm trong nhóm trực giao $O(2)$. Sáu ma trận $\pm\sigma(i)$, $\pm\sigma(j)$, $\pm\sigma(k)$ phân biệt và có cấp $4$, nên $O(2)$ sẽ chứa sáu phần tử cấp $4$. Một phần tử của $O(2)$ có định thức $-1$ là một phép phản xạ, có cấp $2$. Một phần tử có định thức $1$ là một phép quay, và chỉ các phép quay góc $\pm \pi/2$ có cấp $4$. Vậy $O(2)$ có đúng hai phần tử cấp $4$, mâu thuẫn. Vậy không cơ sở nào làm $\sigma$ thành thực.

Bảng không thấy được sự khác biệt này, nhưng việc đếm các bình phương thì thấy. Trong $D_4$, các phần tử có $x^2 = 1$ là $1$, $r^2$ và bốn phép phản xạ. Trong $Q_8$, đó là $1$ và $-1$. @sec:fsi-square-roots nối các số đếm này với các kiểu.

## Ba kiểu

Một biểu diễn bằng các ma trận thực có đặc trưng nhận giá trị thực. Chiều ngược lại sai với $Q_8$, nên có ba trường hợp.

::: definition def:fsi-type (Kiểu thực, kiểu phức và kiểu quaternion)
Cho $V$ là một biểu diễn bất khả quy của $G$ trên $\mathbb{C}$ với đặc trưng $\chi$.

1. $V$ có **kiểu thực** nếu có một cơ sở của $V$ làm mọi ma trận $\rho(g)$ thành thực.
2. $V$ có **kiểu phức** nếu $\chi$ không nhận giá trị thực.
3. $V$ có **kiểu quaternion** nếu $\chi$ nhận giá trị thực và $V$ không có kiểu thực.
:::

::: lean def:fsi-type
:::

Mỗi biểu diễn bất khả quy có đúng một kiểu. Ta cũng nói $\chi$ có kiểu của $V$. Đặc trưng tầm thường có kiểu thực, và mọi đặc trưng có các giá trị $\pm 1$ cũng vậy. Đặc trưng $\psi$ của $D_4$ có kiểu thực, còn đặc trưng $\psi$ của $Q_8$ có kiểu quaternion, theo lập luận trên. Tên gọi này đến từ @thm:fsi-real-realizable: một biểu diễn kiểu quaternion là một môđun trên các quaternion $\mathbb{H}$.

Nhóm cyclic $C_3 = \langle g \rangle$ có các đặc trưng $1$, $\chi_1$ và $\chi_2$ với $\chi_1(g) = \omega$ và $\chi_2(g) = \omega^2$, trong đó $\omega = e^{2\pi i/3}$. Hai đặc trưng sau có kiểu phức. Tổng của chúng là đặc trưng của phép quay mặt phẳng một góc $2\pi/3$:
$$ R = \begin{pmatrix} -\frac{1}{2} & -\frac{\sqrt 3}{2} \\ \frac{\sqrt 3}{2} & -\frac{1}{2} \end{pmatrix}, \qquad \operatorname{tr} R = -1 = \omega + \omega^2 . $$
Trên $\mathbb{R}$, biểu diễn này bất khả quy, vì $R$ không có vectơ riêng thực. Trên $\mathbb{C}$, nó tách thành các đường thẳng riêng của $\omega$ và $\omega^2$, như @fig:fsi-rotation cho thấy. Chương 2 đã gặp ví dụ này trong @sec:msk-fields.

::: figure fig:fsi-rotation {fig=a8-fsi-rotation width=0.9}
Trái: phép quay $R$ cấp $3$ dời mọi đường thẳng của $\mathbb{R}^2$. Phải: trên $\mathbb{C}$, các đường thẳng của $(1, -i)$ và $(1, i)$ bất biến, và $R$ nhân chúng với $\omega$ và $\omega^2$.
:::

Vậy một biểu diễn thực bất khả quy trên $\mathbb{R}$ có thể tách trên $\mathbb{C}$ thành hai biểu diễn kiểu phức. @sec:fsi-real-algebra chỉ ra rằng đây là một trong ba điều có thể xảy ra, mỗi kiểu một điều.

::: check chk:fsi-opening
1. Tìm kiểu của đặc trưng dấu của $S_3$.
2. Chứng minh rằng mọi phần tử cấp $4$ trong $D_4$ là $r$ hoặc $r^3$.
3. Cho $\chi$ có kiểu phức. Chứng minh rằng $\overline{\chi}$ là một đặc trưng bất khả quy khác $\chi$.
:::
