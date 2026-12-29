---
title: "Ôvan trong ôvan"
source: content/C17-convex-analysis/10-hyperbolic-polynomials/01-hpbl-opening.md
source_hash: "7d90bfa8"
translator: agent
reviewed_by: ""
---

Lấy hai ma trận đối xứng
$$ A = \frac13 \begin{pmatrix} 3 & 0 & 1 & 0 \\ 0 & -3 & 0 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 0 & 0 & -1 \end{pmatrix} , \qquad B = \frac13 \begin{pmatrix} 0 & 3 & 0 & 0 \\ 3 & 0 & 0 & 1 \\ 0 & 0 & 0 & 1 \\ 0 & 1 & 1 & 0 \end{pmatrix} $$
và đa thức $p(x, y) = \det(I + x A + y B)$ bậc 4. Nếu bỏ hai phần tử nối hai khối, thì $p$ sẽ là $(1 - x^2 - y^2)(1 - (x^2 + y^2)/9)$, và tập không điểm của nó sẽ là hai đường tròn. Khi có hai phần tử đó,
$$ 81 \, p = 81 - 99 x^2 - 99 y^2 + 12 x^3 - 12 x y^2 + 6 x^4 + 16 x^2 y^2 - 6 x y^3 + 9 y^4 . $$
Tập không điểm $Z$ của $p$ là đường cong trong @fig:hpbl-ovals: hai đường cong đóng, đường này nằm trong đường kia.

::: figure fig:hpbl-ovals {fig=c17-hpbl-ovals width=0.9}
Đường cong $\det(I + x A + y B) = 0$. Ôvan trong bao quanh tập lồi nơi $I + x A + y B \succ 0$. Ôvan ngoài bao quanh một tập không lồi. Đường thẳng $y = 0$ cắt đường cong tại bốn điểm được đánh dấu.
:::

Vì sao hình lại như vậy? Lấy một đường thẳng qua gốc tọa độ, gồm các điểm $s (\cos\theta, \sin\theta)$ với $s \in \mathbb{R}$. Đặt $M = \cos\theta \, A + \sin\theta \, B$. Ma trận này đối xứng, nên theo định lý phổ (@thm:spectral-real) nó có các trị riêng thực $\mu_1 \ge \mu_2 \ge \mu_3 \ge \mu_4$, và
$$ p(s \cos\theta, s \sin\theta) = \det(I + s M) = \prod_{j=1}^4 (1 + s \mu_j) . $$
Đường thẳng cắt $Z$ tại các điểm có $s = -1/\mu_j$, mỗi điểm ứng với một $\mu_j \ne 0$. Tất cả các số này đều thực. Vậy *mọi nghiệm của $s \mapsto p(s \cos\theta, s \sin\theta)$ đều thực.*

Nếu có một $\mu_j$ bằng $0$, thì bậc theo $s$ sẽ nhỏ hơn 4, và đường thẳng sẽ cắt $Z$ tại ít điểm hơn trong mặt phẳng. Trong mặt phẳng xạ ảnh, các điểm bị thiếu nằm trên đường thẳng ở vô cực. Với $A$ và $B$ của ta, điều này không xảy ra. Dạng hai biến
$$ 81 \det(x A + y B) = 6 x^4 + 16 x^2 y^2 - 6 x y^3 + 9 y^4 $$
không nhỏ hơn $6 x^4 + 13 x^2 y^2 + 6 y^4$, vì $6 \lvert x y^3 \rvert \le 3 x^2 y^2 + 3 y^4$. Vậy $\det M > 0$ với mọi $\theta$, và mọi đường thẳng qua gốc tọa độ cắt $Z$ tại bốn điểm, tính cả bội.

Các trị riêng của $M$ phụ thuộc liên tục vào $\theta$, và không trị riêng nào bằng $0$. Tại $\theta = 0$ có hai trị riêng dương và hai trị riêng âm, nên điều này đúng với mọi $\theta$. Tia $s > 0$ cắt đường cong tại $s = 1/\lvert \mu_3 \rvert$ và $s = 1/\lvert \mu_4 \rvert$, và tia $s < 0$ cũng cắt nó hai lần theo cách đó. Các điểm gần hơn lập thành ôvan trong, và các điểm xa hơn lập thành ôvan ngoài.

Trên đường thẳng $y = 0$ ta tính được các số chính xác. Ở đây
$$ p(x, 0) = (1 - x) \Big( 1 - \frac{x}{3} \Big) \Big( 1 + \frac{4 x}{3} + \frac{2 x^2}{9} \Big) , $$
với các không điểm $x = 1$ và $x = 3$, và $x = -3 \pm \frac32 \sqrt2$, xấp xỉ $-0.879$ và $-5.121$. Ôvan trong cắt trục tại $-0.879$ và $1$, ôvan ngoài cắt trục tại $-5.121$ và $3$.

Ôvan trong là biên của thành phần liên thông chứa gốc tọa độ của tập $p \ne 0$. Thành phần đó là tập các $(x, y)$ với $I + x A + y B \succ 0$: dọc theo mỗi tia xuất phát từ $0$, ma trận vẫn xác định dương cho đến không điểm đầu tiên của $p$. Một tập loại này là lồi, vì nó là nghịch ảnh của nón lồi các ma trận xác định dương qua một ánh xạ afin. Bao đóng của nó, tập nơi $I + x A + y B \succeq 0$, là một phổ diện (@def:cprg-spectrahedron). Miền nằm trong ôvan ngoài không lồi, như hình cho thấy.

Vậy tính lồi đến từ các ma trận. Nhưng lập luận chỉ dùng một sự kiện: mọi đường thẳng qua gốc tọa độ chỉ cắt đường cong tại các điểm thực. Riêng sự kiện đó có đủ không? Chương này chứng minh rằng nó đủ. Các đa thức có tính chất này được gọi là hyperbolic. Gårding chứng minh rằng miền bên trong luôn lồi, và còn nhiều điều hơn nữa. Sau đó chương hỏi liệu rốt cuộc mọi miền như vậy có đến từ các ma trận hay không.

::: check chk:hpbl-opening
(a) Kiểm tra rằng $p(1, 0) = 0$ và $p(0, 0) = 1$. (b) Lấy $A = \operatorname{diag}(1, -1)$ và $B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Tìm $\det(I + x A + y B)$ và tập không điểm của nó. (c) Với một ma trận đối xứng $M$ có các trị riêng $2, 0, -1$, với bao nhiêu số thực $s$ thì $\det(I + s M) = 0$?
:::
