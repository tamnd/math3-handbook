---
title: "Đối ngẫu Fenchel"
source: content/C4-optimization/04-lagrange-duality/06-ldual-fenchel.md
source_hash: "60b04224"
translator: agent
reviewed_by: ""
---

Nhiều bài toán là tổng của hai hàm lồi, một hàm cho dữ liệu và một hàm cho cấu trúc của lời giải. Bình phương tối thiểu có phạt là một ví dụ. Trong các bài giảng năm 1951, W. Fenchel đưa ra một bài toán đối ngẫu cho các tổng như vậy, dùng các liên hợp thay cho hàm Lagrange [@fenchel1953]. Nó là một trường hợp riêng của đối ngẫu Lagrange, và chứng minh chỉ là một phép thế.

## Định lý

::: theorem thm:ldual-fenchel (Đối ngẫu Fenchel) {lean="none: đẳng thức của hai giá trị cần một lập luận tách mà Mathlib không có ở dạng này"}
Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ và $g \colon \mathbb{R}^m \to \mathbb{R}$ lồi, và cho $A$ là một ma trận cỡ $m \times n$. Đặt
$$ p^* = \inf_x \big( f(x) + g(Ax) \big) , \qquad d^* = \sup_y \big( -f^*(A^{\mathsf T} y) - g^*(-y) \big) . $$ {#eq:ldual-fenchel}
Khi đó $d^* \le p^*$. Nếu $p^*$ hữu hạn, thì $d^* = p^*$ và supremum đạt được.
:::

::: proof
*Đối ngẫu yếu.* Theo bất đẳng thức Fenchel-Young @eq:cvxf-fenchel-young cho $f$ và cho $g$,
$$ f(x) + f^*(A^{\mathsf T} y) \ge \langle A^{\mathsf T} y, x \rangle = \langle y, Ax \rangle , \qquad g(Ax) + g^*(-y) \ge -\langle y, Ax \rangle . $$
Cộng hai bất đẳng thức. Khi đó $f(x) + g(Ax) \ge -f^*(A^{\mathsf T} y) - g^*(-y)$ với mọi $x$ và $y$.

*Đối ngẫu mạnh.* Đặt một tên riêng cho đối số bên trong $Ax$: cực tiểu hóa $f(x) + g(z)$ theo $(x, z)$ với ràng buộc $Ax - z = 0$. Bài toán này có giá trị $p^*$. Hàm mục tiêu của nó lồi và nhận giá trị thực, và các ràng buộc duy nhất của nó là các phương trình có các hàng $(A, -I)$ độc lập. Không có bất đẳng thức nào, và điểm $(0, 0)$ chấp nhận được, nên @thm:ldual-strong-duality áp dụng được. Hàm Lagrange của nó là $f(x) + g(z) + \langle \nu, Ax - z \rangle$, và infimum tách thành hai phần:
$$ \inf_x \big( f(x) + \langle A^{\mathsf T} \nu, x \rangle \big) = -f^*(-A^{\mathsf T} \nu) , \qquad \inf_z \big( g(z) - \langle \nu, z \rangle \big) = -g^*(\nu) . $$
Vậy $q(\nu) = -f^*(-A^{\mathsf T} \nu) - g^*(\nu)$, chính là hàm trong @eq:ldual-fenchel với $y = -\nu$. Định lý cho $d^* = p^*$ và một $\nu^*$ tối ưu đối ngẫu.
:::

Cặp hai bài toán @eq:ldual-fenchel là **đối ngẫu Fenchel**. Bất đẳng thức $d^* \le p^*$ luôn đúng, còn dấu bằng cần một điều kiện. Với $f$ và $g$ có thể nhận giá trị $+\infty$, điều kiện là có một điểm $x$ trong phần trong tương đối của $\operatorname{dom} f$ với $Ax$ trong phần trong tương đối của $\operatorname{dom} g$ [@rockafellar1970, Section 31]. Vậy có thể đưa các ràng buộc vào $f$ và $g$ dưới dạng hàm chỉ (@def:cvxf-indicator).

Các trường hợp đẳng thức trong hai bất đẳng thức của chứng minh đối ngẫu yếu cho các điều kiện tối ưu. Một cặp $(x^*, y^*)$ có $f(x^*) + g(Ax^*) = -f^*(A^{\mathsf T} y^*) - g^*(-y^*)$ khi và chỉ khi cả hai bất đẳng thức Fenchel-Young là đẳng thức, tức là, theo @prop:cvxf-fenchel-young-equality,
$$ A^{\mathsf T} y^* \in \partial f(x^*) , \qquad -y^* \in \partial g(A x^*) . $$ {#eq:ldual-fenchel-kkt}
Đây là các điều kiện KKT của bài toán có biến $z$.

@fig:ldual-fenchel minh họa định lý với $n = m = 1$ và $A = 1$. Giá trị gốc là khoảng cách theo phương thẳng đứng nhỏ nhất từ đồ thị của $-g$ lên đồ thị của $f$. Với một hệ số góc $y$, số $-f^*(y)$ là tung độ gốc lớn nhất của một đường thẳng có hệ số góc $y$ nằm dưới $f$. Tương tự, $g^*(-y)$ là tung độ gốc nhỏ nhất của một đường thẳng có hệ số góc $y$ nằm trên $-g$. Vậy giá trị đối ngẫu tại $y$ là khoảng cách theo phương thẳng đứng giữa hai đường thẳng song song tách hai đồ thị. Bài toán đối ngẫu tìm dải có bề rộng theo phương thẳng đứng lớn nhất.

::: figure fig:ldual-fenchel {fig=c4-ldual-fenchel width=0.75}
Đồ thị của $f(x) = x^2$ và của $-g(x) = -\frac12 (x - 3)^2$. Khoảng cách theo phương thẳng đứng nhỏ nhất giữa chúng là $3$, tại $x = 1$. Hai đường thẳng nét đứt $t = 2x - 1$ và $t = 2x - 4$ có hệ số góc $y^* = 2$ chạm hai đồ thị tại $x = 1$ và nằm giữa chúng. Khoảng cách theo phương thẳng đứng giữa chúng cũng là $3$.
:::

## Ba bài toán đối ngẫu

*Xấp xỉ theo chuẩn.* Cực tiểu hóa $\lVert Ax - b \rVert$ theo $x$, với một chuẩn bất kỳ. Lấy $f = 0$ và $g(z) = \lVert z - b \rVert$. Liên hợp của $f = 0$ bằng $0$ tại $0$ và $+\infty$ ở mọi chỗ khác, và $g^*(w) = \langle b, w \rangle$ khi $\lVert w \rVert_* \le 1$, và $+\infty$ trong trường hợp khác. Vậy bài toán đối ngẫu là
$$ \text{cực đại hóa } \langle b, y \rangle \quad \text{với ràng buộc} \quad A^{\mathsf T} y = 0 , \quad \lVert y \rVert_* \le 1 . $$
Với chuẩn Euclid, các điều kiện @eq:ldual-fenchel-kkt cho $y^* = (b - A x^*) / \lVert b - A x^* \rVert$ khi phần dư khác không, và $A^{\mathsf T} y^* = 0$ là hệ phương trình chuẩn $A^{\mathsf T} (b - A x^*) = 0$ của bình phương tối thiểu.

*Lasso.* Cực tiểu hóa $\frac12 \lVert Ax - b \rVert^2 + \tau \lVert x \rVert_1$ với $\tau > 0$. Số hạng chuẩn 1 đẩy nhiều thành phần của $x$ về $0$, và vì thế thống kê dùng nó. Lấy $f(x) = \tau \lVert x \rVert_1$ và $g(z) = \frac12 \lVert z - b \rVert^2$. Khi đó $f^*$ là hàm chỉ của $\{ w : \lVert w \rVert_\infty \le \tau \}$, và $g^*(-y) = \frac12 \lVert y \rVert^2 - \langle b, y \rangle$. Bài toán đối ngẫu là
$$ \text{cực đại hóa } \langle b, y \rangle - \tfrac12 \lVert y \rVert^2 \quad \text{với ràng buộc} \quad \lVert A^{\mathsf T} y \rVert_\infty \le \tau . $$ {#eq:ldual-lasso-dual}
Hàm mục tiêu là $\frac12 \lVert b \rVert^2 - \frac12 \lVert y - b \rVert^2$, nên $y^*$ là hình chiếu của $b$ lên một đa diện. Điều kiện thứ hai của @eq:ldual-fenchel-kkt cho $y^* = b - A x^*$, tức là phần dư. Điều kiện thứ nhất nói rằng $\lvert (A^{\mathsf T} y^*)_i \rvert \le \tau$, với dấu bằng ở những chỗ $x^*_i \ne 0$. Nói riêng, $x^* = 0$ là nghiệm khi và chỉ khi $y^* = b$ chấp nhận được đối ngẫu, tức là khi $\lVert A^{\mathsf T} b \rVert_\infty \le \tau$. Điều này cho $\tau$ nhỏ nhất mà với nó lasso trả về vectơ không. Các phương pháp gần kề của Chương 10 giải bài toán gốc, và khe đối ngẫu cho chúng biết khi nào dừng.

*Bài toán đối ngẫu trơn.* Nếu $f$ là $\mu$-lồi mạnh, liên hợp của nó khả vi và $\frac1\mu$-trơn, như đã nêu trong @sec:cvxf-conjugate. Khi đó hàm đối ngẫu $-f^*(A^{\mathsf T} y) - g^*(-y)$ có một phần trơn, và điểm cực tiểu $x(y) = \nabla f^*(A^{\mathsf T} y)$ của $f(x) - \langle A^{\mathsf T} y, x \rangle$ được cho bởi một công thức. Với $f(x) = \frac12 \lVert x \rVert^2$, đó là $x(y) = A^{\mathsf T} y$. Các phương pháp gradient trên bài toán đối ngẫu, trong Chương 10, dùng điều này.

::: check chk:ldual-fenchel
Viết bài toán đối ngẫu Fenchel của "cực tiểu hóa $\frac12 x^2 + \lvert x - 1 \rvert$ theo $x \in \mathbb{R}$", với $A = 1$. Giải cả hai bài toán và so sánh các giá trị.
:::
