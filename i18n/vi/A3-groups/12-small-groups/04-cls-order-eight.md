---
title: Cấp 8
source: content/A3-groups/12-small-groups/04-cls-order-eight.md
source_hash: "6b05b229"
translator: agent
reviewed_by: ""
---

Cấp 8 là cấp đầu tiên có một nhóm không abel và không phải nhóm nhị diện. @fig:cls-profiles-eight cho thấy phân bố của năm nhóm mà bạn đã biết. Chúng đều khác nhau, nên năm nhóm này đôi một không đẳng cấu. Mục này chứng minh rằng mọi nhóm cấp 8 là một trong số chúng.

::: figure fig:cls-profiles-eight {fig=a3-cls-profiles-eight width=0.95}
Phân bố cấp của năm nhóm cấp 8. Mỗi cột đếm các phần tử cấp $d = 1, 2, 4, 8$. Biểu đồ xanh lam là các nhóm abel và biểu đồ cam là các nhóm không abel. Số phần tử cấp 2 là 1, 3, 7, 5 và 1, và hai nhóm có một phần tử cấp 2 khác nhau ở các phần tử cấp 8.
:::

## Nhóm quaternion

Trong năm nhóm, $Q_8$ là nhóm ít quen thuộc nhất. Các phần tử của nó là $\pm 1$, $\pm i$, $\pm j$ và $\pm k$, với các quy tắc của @def:cos-quaternion. @fig:cls-q8-units cho một cách để nhớ chúng. Đặt $i$, $j$ và $k$ trên một đường tròn với các mũi tên $i \to j \to k \to i$. Tích của hai phần tử theo chiều mũi tên là phần tử thứ ba, và tích ngược chiều mũi tên là đối của phần tử thứ ba: $ij = k$ và $ji = -k$.

::: figure fig:cls-q8-units {fig=a3-cls-q8-units width=0.9}
Nhóm quaternion. (a) Quy tắc nhân: $ij = k$, $jk = i$, $ki = j$, và ngược chiều mũi tên thì dấu đổi. (b) Mỗi phần tử $i$, $j$, $k$ sinh ra một nhóm con cyclic $\{1, u, -1, -u\}$ cấp 4, vẽ thành một hình thoi $1 \to u \to -1 \to -u \to 1$. Cả ba nhóm con có chung các phần tử $1$ và $-1$.
:::

Phần tử $-1$ là phần tử cấp 2 duy nhất, và ba nhóm con $\langle i \rangle$, $\langle j \rangle$ và $\langle k \rangle$ cấp 4 đều chứa nó. Vậy $Q_8$ có sáu nhóm con: $\{1\}$, $\{\pm 1\}$, ba nhóm con cấp 4, và $Q_8$. Mỗi nhóm con đều chuẩn tắc, mặc dù $Q_8$ không abel: một nhóm con cấp 4 có chỉ số 2, và $\{\pm 1\}$ là tâm.

## Phân loại

::: theorem thm:cls-order-eight (Các nhóm cấp 8)
Mọi nhóm cấp 8 đều đẳng cấu với đúng một trong các nhóm
$$ \mathbb{Z}/8, \qquad \mathbb{Z}/4 \times \mathbb{Z}/2, \qquad \mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/2, \qquad D_4, \qquad Q_8 . $$
:::

::: proof
Năm nhóm có các phân bố
$$ 1{:}1 \ 2{:}1 \ 4{:}2 \ 8{:}4, \quad 1{:}1 \ 2{:}3 \ 4{:}4, \quad 1{:}1 \ 2{:}7, \quad 1{:}1 \ 2{:}5 \ 4{:}2, \quad 1{:}1 \ 2{:}1 \ 4{:}6 , $$
và chúng đều khác nhau, nên không có hai nhóm nào đẳng cấu. Còn phải chứng minh rằng mọi nhóm $G$ cấp 8 đều đẳng cấu với một trong số chúng.

Nếu $G$ là abel, thì theo @prop:fab-count-p-power nó là một trong $p(3) = 3$ nhóm abel $\mathbb{Z}/8$, $\mathbb{Z}/4 \times \mathbb{Z}/2$ và $(\mathbb{Z}/2)^3$, mỗi nhóm ứng với một trong các phân hoạch $3$, $2 + 1$ và $1 + 1 + 1$.

Cho $G$ không abel. Khi đó $G$ không có phần tử cấp 8, vì phần tử đó sẽ sinh ra $G$. Không phải mọi phần tử đều thỏa mãn $g^2 = e$, vì khi đó $G$ sẽ là abel (@exr:grp-exponent-two). Theo định lý Lagrange các cấp là 1, 2 hoặc 4, nên có một phần tử $x$ cấp 4. Đặt $N = \langle x \rangle$. Nó có chỉ số 2, nên nó chuẩn tắc. Lấy một $y \notin N$ bất kỳ. Khi đó $G = N \cup N y$, và mọi phần tử có dạng $x^m y^n$ với $0 \leq m < 4$ và $0 \leq n \leq 1$.

Vì $N$ chuẩn tắc, $y x y^{-1}$ nằm trong $N$, và nó có cấp 4, nên nó bằng $x$ hoặc $x^3$. Nếu nó bằng $x$, thì $y$ giao hoán với $x$, và $G$ sẽ là abel, vì $x$ và $y$ sinh ra nó. Vậy $y x y^{-1} = x^{-1}$, tức là $y x = x^{-1} y$.

Theo @lem:cos-index-two-squares, $y^2 \in N$. Phần tử $y^2$ giao hoán với $y$, nên $y y^2 y^{-1} = y^2$. Nhưng phép liên hợp bởi $y$ lấy nghịch đảo mọi phần tử của $N$, nên $y^2 = y^{-2}$, và $y^4 = e$. Các phần tử của $N$ bằng nghịch đảo của chính nó là $e$ và $x^2$. Vậy có hai trường hợp.

1. *$y^2 = e$.* Các quy tắc $x^4 = e$, $y^2 = e$ và $y x = x^{-1} y$ cho tích của hai phần tử bất kỳ $x^m y^n$ dưới dạng $x^{m'} y^{n'}$. Các phần tử $r$ và $s$ của $D_4$ thỏa mãn cùng ba quy tắc đó (@prop:pres-dihedral). Vậy ánh xạ $x^m y^n \mapsto r^m s^n$ bảo toàn phép nhân, và nó là một song ánh, nên $G \cong D_4$.
2. *$y^2 = x^2$.* Lúc này các quy tắc là $x^4 = e$, $y^2 = x^2$ và $y x = x^{-1} y$. Trong $Q_8$ các phần tử $i$ và $j$ thỏa mãn chúng: $i^4 = 1$, $j^2 = -1 = i^2$, và $j i = -k = i^{-1} j$, vì $i^{-1} j = -ij = -k$. Như trong trường hợp 1, $x^m y^n \mapsto i^m j^n$ là một đẳng cấu, và $G \cong Q_8$.
:::

Chứng minh đưa một nhóm cấp 8 về vài quan hệ giữa hai phần tử sinh. Trường hợp 1 là phép trình bày $\langle x, y \mid x^4, y^2, (yx)^2 \rangle$ của $D_4$, và trường hợp 2 là phép trình bày của $Q_8$ trong @exr:pres-quaternion. Bước buộc $y^2 \in \{e, x^2\}$ chỉ dùng việc phép liên hợp bởi $y$ lấy nghịch đảo các phần tử của $N$.

## Các nhóm con

Năm nhóm cũng khác nhau ở các nhóm con, và @fig:cls-lattices-eight vẽ chúng. Nhóm cyclic $\mathbb{Z}/8$ có một nhóm con với mỗi cấp 1, 2, 4, 8 (@thm:cos-cyclic-subgroups). Nhóm $(\mathbb{Z}/2)^3$ có nhiều nhóm con nhất. Mỗi phần tử trong bảy phần tử cấp 2 của nó cho một nhóm con cấp 2, và các nhóm con cấp 4 là bảy mặt phẳng của không gian vectơ $(\mathbb{Z}/2)^3$ trên trường $\mathbb{Z}/2$.

::: figure fig:cls-lattices-eight {fig=a3-cls-lattices-eight width=0.95}
Các nhóm con của năm nhóm cấp 8, xếp thành hàng theo cấp 1, 2, 4, 8. Một đoạn thẳng nối hai nhóm con khi một nhóm có chỉ số 2 trong nhóm kia. Số nhóm con là 4, 8, 16, 10 và 6. Nhóm tầm thường và toàn bộ nhóm có màu xanh lam.
:::

Các số đếm nhóm con 4, 8, 16, 10, 6 cũng đều khác nhau, nên chúng cho một chứng minh thứ hai rằng năm nhóm không đẳng cấu. Chúng khó tính bằng tay hơn phân bố, và gói `smallgroups` đếm chúng.

::: check chk:cls-order-eight
1. Tìm phân bố cấp của $D_4$ từ tám phép đối xứng của một hình vuông.
2. Trong $Q_8$, tính $(i j)^2$, $i j i^{-1}$ và $k j$.
3. Nhóm $U(24)$ có cấp 8. Chứng minh rằng $x^2 = 1$ với mọi $x$ trong nó, và gọi tên nó.
:::
