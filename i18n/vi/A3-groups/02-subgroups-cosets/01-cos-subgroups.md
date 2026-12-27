---
title: Nhóm con
source: content/A3-groups/02-subgroups-cosets/01-cos-subgroups.md
source_hash: "238776c1"
translator: agent
reviewed_by: ""
---

Bốn phép quay $e$, $r$, $r^2$, $r^3$ của một hình vuông tự tạo thành một nhóm bên trong $D_4$. Tích của hai phép quay là một phép quay, nghịch đảo của một phép quay là một phép quay, và phần tử đơn vị là một phép quay. Bốn phép phản xạ không tạo thành một nhóm: tích của hai phép phản xạ là một phép quay. @fig:cos-opening vẽ mọi nhóm nằm bên trong $D_4$ theo cách này. Mục này định nghĩa chúng và cho một phép kiểm tra ngắn để nhận ra chúng.

## Định nghĩa

::: definition def:cos-subgroup (Nhóm con)
Một tập con $H$ của một nhóm $G$ là một **nhóm con** của $G$ khi nó chứa $e$, chứa tích $ab$ của mọi $a$, $b$ thuộc $H$, và chứa nghịch đảo $a^{-1}$ của mọi $a$ thuộc $H$. Ta viết $H \le G$.
:::

::: lean def:cos-subgroup
:::

Một nhóm con là một nhóm với phép toán của $G$ thu hẹp trên $H$. Tích nằm trong $H$, tính kết hợp đúng trong $H$ vì nó đúng trong $G$, và $H$ chứa phần tử đơn vị và các nghịch đảo của $G$. Mọi nhóm $G$ có hai nhóm con $\{e\}$, gọi là [nhóm con tầm thường]{.idx}, và chính $G$. Một nhóm con khác $G$ là một [nhóm con thực sự]{.idx}. Quan hệ $\le$ có tính bắc cầu: nếu $K \le H$ và $H \le G$ thì $K \le G$.

::: example ex:cos-first-subgroups (Các nhóm con trong các nhóm của Chương 1)
1. Các phép quay $\{e, r, \dots, r^{n-1}\}$ tạo thành một nhóm con cấp $n$ của $D_n$. Tập $\{e, s\}$ cũng vậy với mỗi phép phản xạ $s$, vì $s^2 = e$.
2. Với mỗi số nguyên $n$, các bội của $n$ tạo thành nhóm con $n\mathbb{Z} = \{\dots, -2n, -n, 0, n, 2n, \dots\}$ của $\mathbb{Z}$. Tổng của hai bội của $n$ là một bội của $n$, và số đối của một bội cũng vậy. Đặc biệt $0\mathbb{Z} = \{0\}$ và $1\mathbb{Z} = \mathbb{Z}$.
3. Các ma trận có định thức 1 tạo thành nhóm con $\mathrm{SL}_n(F)$ của $\mathrm{GL}_n(F)$. Theo quy tắc tích của A1 (@thm:det-product), $\det(AB) = \det A \det B = 1$ và $\det(A^{-1}) = 1/\det A = 1$ khi $\det A = \det B = 1$.
4. Dãy $\mathbb{Z} \le \mathbb{Q} \le \mathbb{R}$ đúng với phép cộng, và $\{1, -1\} \le \mathbb{Q}^\times \le \mathbb{R}^\times$ đúng với phép nhân.
5. Trong $\mathbb{Z}/12$ tập $\{0, 4, 8\}$ là một nhóm con: $4 + 4 = 8$, $4 + 8 = 0$, $8 + 8 = 4$, và $4$ và $8$ là nghịch đảo của nhau.
:::

Sau đây là các tập không thỏa mãn. Các số nguyên lẻ không phải là một nhóm con của $\mathbb{Z}$: $1 + 1 = 2$ là số chẵn, và thiếu $0$. Các số tự nhiên $\{0, 1, 2, \dots\}$ chứa $0$ và mọi tổng, nhưng không chứa số đối $-1$ của $1$. Tập các phép phản xạ của $D_n$ không chứa phần tử đơn vị. Tập $\{1, -1\}$ là một nhóm con của $\mathbb{R}^\times$, nhưng nó không phải là một nhóm con của $\mathbb{R}$ với phép cộng, vì hai phép toán khác nhau. Một nhóm con luôn dùng phép toán của nhóm lớn hơn.

## Phép kiểm tra nhóm con

Ba điều kiện của @def:cos-subgroup gộp lại thành một.

::: proposition prop:cos-subgroup-test (Phép kiểm tra nhóm con)
Một tập con $H$ của một nhóm $G$ là một nhóm con khi và chỉ khi $H$ khác rỗng và $ab^{-1} \in H$ với mọi $a$ và $b$ thuộc $H$.
:::

::: proof
Một nhóm con chứa $e$, nên nó khác rỗng, và khi chứa $a$ và $b$ thì nó chứa $b^{-1}$ rồi chứa $ab^{-1}$. Ngược lại, cho $H$ khác rỗng với $ab^{-1} \in H$ với mọi $a$, $b$ thuộc $H$. Chọn $a$ thuộc $H$. Khi đó $e = aa^{-1} \in H$. Với $b$ thuộc $H$, $b^{-1} = eb^{-1} \in H$. Với $a$, $b$ thuộc $H$, giờ ta biết $b^{-1} \in H$, nên $ab = a(b^{-1})^{-1} \in H$.
:::

::: lean prop:cos-subgroup-test
:::

Trong một nhóm viết với $+$, phép kiểm tra có dạng: $H$ khác rỗng và $a - b \in H$ với mọi $a$, $b$ thuộc $H$. Với nó, $n\mathbb{Z}$ là một nhóm con chỉ trong một dòng: $na - nb = n(a - b)$.

Với một tập hữu hạn, các nghịch đảo tự có, như đã xảy ra với tính đóng của các hoán vị ở Chương 1.

::: proposition prop:cos-finite-subgroup (Phép kiểm tra nhóm con hữu hạn)
Một tập con hữu hạn khác rỗng $H$ của một nhóm là một nhóm con khi và chỉ khi $ab \in H$ với mọi $a$ và $b$ thuộc $H$.
:::

::: proof
Một nhóm con đóng với phép nhân. Ngược lại, cho $H$ hữu hạn, khác rỗng và đóng với phép nhân, và cho $a \in H$. Các lũy thừa $a, a^2, a^3, \dots$ đều nằm trong $H$, là một tập hữu hạn, nên có hai lũy thừa bằng nhau, $a^i = a^j$ với $i < j$. Khi đó $a^{j-i} = e$, nên $e \in H$, và $a$ có cấp hữu hạn $m$. Nghịch đảo $a^{-1} = a^{m-1}$ của nó là $e$ khi $m = 1$ và là một lũy thừa của $a$ khi $m \ge 2$. Vậy $a^{-1} \in H$.
:::

::: lean prop:cos-finite-subgroup
:::

Phép kiểm tra này sai với các tập vô hạn: tập $\{1, 2, 3, \dots\}$ đóng với phép cộng, nhưng nó không phải là một nhóm con của $\mathbb{Z}$. @exr:cos-finite-order-test tìm điều kiện chính xác.

## Giao

::: proposition prop:cos-intersection (Giao của các nhóm con)
Giao của một họ khác rỗng bất kỳ các nhóm con của một nhóm $G$ là một nhóm con của $G$.
:::

::: proof
Gọi $H$ là giao đó. Mỗi nhóm con của họ chứa $e$, nên $e \in H$. Nếu $a$, $b$ nằm trong $H$ thì chúng nằm trong mọi nhóm con của họ, và $ab^{-1}$ cũng vậy. Vậy $ab^{-1} \in H$, và $H$ là một nhóm con theo @prop:cos-subgroup-test.
:::

::: lean prop:cos-intersection
:::

Chẳng hạn, $4\mathbb{Z} \cap 6\mathbb{Z}$ là tập các số nguyên chia hết cho cả 4 và 6, tức là $12\mathbb{Z}$, vì $12$ là bội chung nhỏ nhất. Trong $D_4$, các nhóm con $\{e, r^2, s, r^2 s\}$ và $\{e, r^2, rs, r^3 s\}$ giao nhau tại $\{e, r^2\}$. Hợp của các nhóm con hiếm khi là một nhóm con: $2\mathbb{Z} \cup 3\mathbb{Z}$ chứa $2$ và $3$ nhưng không chứa $2 + 3 = 5$. @exr:cos-union cho thấy hợp của hai nhóm con chỉ là một nhóm con khi một trong hai nhóm chứa nhóm kia.

::: check chk:cos-subgroups
1. Tập $\{e, r^2, s, rs\}$ có phải là một nhóm con của $D_4$ không?
2. Tập $\{0, 3, 6, 9\}$ có phải là một nhóm con của $\mathbb{Z}/12$ không? Còn $\{0, 3, 6\}$ thì sao?
3. Tập các ma trận tam giác trên có các số một trên đường chéo có phải là một nhóm con của $\mathrm{GL}_2(\mathbb{R})$ không?
:::
