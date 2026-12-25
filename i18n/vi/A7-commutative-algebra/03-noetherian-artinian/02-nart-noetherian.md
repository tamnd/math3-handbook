---
title: "Vành Noether"
source: content/A7-commutative-algebra/03-noetherian-artinian/02-nart-noetherian.md
source_hash: "294a201f"
translator: agent
reviewed_by: ""
---

Định lý cơ sở Hilbert (A4, @thm:noeth-hilbert-basis) làm cho phần lớn các vành của đại số và hình học là vành Noether. Mệnh đề sau gom lại các cách dựng vành Noether mới từ các vành cũ.

::: proposition prop:nart-stability (Vành Noether mới từ vành cũ)
Cho $A$ là một vành Noether.

1. Với mọi iđêan $I$, vành $A/I$ là Noether.
2. Với mọi tập nhân $S$, vành $S^{-1}A$ là Noether.
3. Mọi $A$-đại số hữu hạn sinh $B = A[b_1, \dots, b_n]$ đều là Noether.
4. Nếu $A'$ cũng là Noether, thì $A \times A'$ cũng vậy.
:::

::: proof
Phần 1 là A4, @prop:noeth-quotient, và phần 2 là @prop:lclz-noetherian. Với phần 3, ánh xạ $A[x_1, \dots, x_n] \to B$ với $x_i \mapsto b_i$ là toàn ánh. Vành đa thức là Noether theo A4, @cor:noeth-polynomials, nên $B$ là Noether theo phần 1. Với phần 4, mọi iđêan của $A \times A'$ đều có dạng $I \times I'$, vì cùng với mỗi phần tử $(a, a')$ của nó, iđêan đó chứa $(1, 0)(a, a') = (a, 0)$. Một xích tăng $I_n \times I'_n$ dừng khi cả hai xích $I_n$ và $I'_n$ đều dừng.
:::

::: lean prop:nart-stability
:::

Vậy $\mathbb{Z}[i]$, $k[x, y]/(xy)$, $\mathbb{Z}[\tfrac12]$ và $\mathbb{Z}[x]_{(2, x)}$ là các vành Noether. Một vành con của một vành Noether không nhất thiết là Noether (A4, @pit:noeth-subring).

## Quy nạp Noether

Dạng tối đại của điều kiện dây chuyền cho ta một cách chứng minh các khẳng định về mọi iđêan cùng một lúc.

::: definition def:nart-noetherian-induction (Quy nạp Noether)
Cho $A$ là một vành và $P$ là một tính chất của các iđêan của $A$. Chứng minh $P$ cho mọi iđêan bằng **quy nạp Noether** là chứng minh một bước: nếu $P$ đúng với mọi iđêan chứa thực sự $I$, thì nó đúng với $I$.
:::

::: lean def:nart-noetherian-induction
:::

Bước này bao gồm cả trường hợp $I = A$, khi không có iđêan nào chứa thực sự $I$, nên phải chứng minh trực tiếp $P(A)$. Đây là bản tương tự của quy nạp mạnh trên $\mathbb{N}$, chạy ngược xuống từ iđêan lớn nhất. Người ta thường phát biểu bước này cho các iđêan thực sự, và kiểm tra $P(A)$ bằng tay.

::: proposition prop:nart-noetherian-induction (Quy nạp Noether có hiệu lực)
Cho $A$ là một vành Noether. Nếu bước của @def:nart-noetherian-induction đúng với $P$, thì $P$ đúng với mọi iđêan của $A$.
:::

::: proof
Giả sử tập $\Sigma$ các iđêan không có tính chất $P$ khác rỗng. Vì $A$ là Noether, tập $\Sigma$ có một phần tử tối đại $I$. Mọi iđêan chứa thực sự $I$ đều nằm ngoài $\Sigma$, nên có tính chất $P$. Theo bước quy nạp, $I$ có tính chất $P$, mâu thuẫn.
:::

::: lean prop:nart-noetherian-induction
:::

Cùng lập luận ấy áp dụng cho các tập đóng của một không gian Noether, với các phần tử tối tiểu. Đó là phần tồn tại trong chứng minh của @thm:prsp-components. @exr:nart-product-primes cho thêm một ứng dụng: trong một vành Noether, mọi iđêan thực sự đều chứa một tích của các iđêan nguyên tố chứa nó.

## Căn và các lũy thừa của căn

Trong một vành tổng quát, căn của $I$ có thể khác xa $I$. Trong một vành Noether, một lũy thừa cố định của căn nằm trong $I$.

::: proposition prop:nart-radical-power (Một lũy thừa của căn)
Cho $A$ là một vành Noether và $I$ là một iđêan. Khi đó $\operatorname{rad}(I)^N \subseteq I$ với một $N \ge 1$ nào đó. Đặc biệt, căn lũy linh $\operatorname{nil}(A)$ là lũy linh.
:::

::: lean prop:nart-radical-power
:::

Chứng minh là @exr:nart-radical-power. Iđêan $\operatorname{rad}(I)$ có hữu hạn phần tử sinh, và mỗi phần tử sinh có một lũy thừa nằm trong $I$. Một lũy thừa đủ cao của iđêan là tổng của các tích, mà trong mỗi tích có một phần tử sinh xuất hiện nhiều lần. Trường hợp $I = 0$ cho khẳng định thứ hai, vì $\operatorname{rad}(0) = \operatorname{nil}(A)$.

::: example ex:nart-staircase (Một bậc thang trong mặt phẳng)
Cho $I = (x^2, xy, y^3)$ trong $k[x, y]$. Vì $x^2$ và $y^3$ nằm trong $I$, ta có $\operatorname{rad}(I) = (x, y)$. Bốn đơn thức bậc $3$ là $x^3$, $x^2 y$, $x y^2$, $y^3$ đều nằm trong $I$, nên $(x, y)^3 \subseteq I$. Nhưng $y^2 \notin I$, nên $(x, y)^2 \not\subseteq I$, và $N$ nhỏ nhất là $3$. @fig:nart-staircase vẽ các đơn thức của $I$ và bốn đơn thức $1, x, y, y^2$ nằm ngoài nó.
:::

::: figure fig:nart-staircase {fig=a7-nart-staircase width=0.6}
Đơn thức $x^a y^b$ nằm tại điểm $(a, b)$. Các chấm rỗng nằm trong $I = (x^2, xy, y^3)$, và các chấm có vòng bao quanh là các phần tử sinh của nó. Bốn chấm đặc là các đơn thức nằm ngoài $I$. Đường nét đứt bậc $3$ nằm trọn trong phần rỗng.
:::

Điều kiện Noether là cần thiết. Trong $A = k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$ mọi $x_i$ đều lũy linh, và $\operatorname{nil}(A) = (x_1, x_2, \dots)$, vì thương theo iđêan này là $k$. Thế nhưng $x_1 x_2 \cdots x_n \neq 0$ nằm trong $\operatorname{nil}(A)^n$ với mọi $n$. Vậy căn lũy linh không lũy linh.

::: check chk:nart-noetherian
1. Chứng minh rằng $\mathbb{Z}[\sqrt{2}, \tfrac13]$ là Noether.
2. Tìm $N$ nhỏ nhất sao cho $\operatorname{rad}(I)^N \subseteq I$ với $I = (72)$ trong $\mathbb{Z}$.
3. Vì sao $x_1 x_2 \cdots x_n$ khác $0$ trong $k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$?
:::
