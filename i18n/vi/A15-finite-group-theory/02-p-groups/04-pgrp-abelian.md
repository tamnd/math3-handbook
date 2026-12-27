---
title: "Các nhóm con abel lớn"
source: content/A15-finite-group-theory/02-p-groups/04-pgrp-abelian.md
source_hash: "d94c2ef7"
translator: agent
reviewed_by: ""
---

Để hiểu một nhóm phức tạp, hãy tìm bên trong nó một nhóm đơn giản càng lớn càng tốt. Trong một $p$-nhóm, các đối tượng đơn giản là các nhóm con abel. Mục này chứng minh rằng một $p$-nhóm luôn có một nhóm con chuẩn tắc abel kiểm soát nó. Sau đó mục này định nghĩa một nhóm con đặc trưng làm từ các nhóm con abel lớn nhất, và Chương 5 dùng nó để nghiên cứu fusion.

## Một nhóm con là tâm hóa tử của chính nó

Nếu $A$ là một nhóm con abel của một nhóm, thì $A \le C(A)$. Nói chung, tâm hóa tử lớn hơn. Trong $\mathrm{SL}_2(5)$, các nhóm con chuẩn tắc abel chỉ gồm 1 và tâm cấp 2, và tâm hóa tử của cả hai là cả nhóm. Vậy các nhóm con chuẩn tắc abel không thấy gì của nhóm này. Với các $p$-nhóm, điều này không xảy ra.

::: theorem thm:pgrp-self-centralizing (Nhóm con chuẩn tắc abel tối đại) {lean="none: không có trong Mathlib"}
Cho $P$ là một $p$-nhóm, và cho $A$ là tối đại trong số các nhóm con chuẩn tắc abel của $P$. Khi đó $C_P(A) = A$.
:::

::: proof
Đặt $C = C_P(A)$. Đây là một nhóm con chuẩn tắc của $P$, vì $A$ chuẩn tắc, và $A \le C$. Giả sử $C \ne A$. Khi đó $C/A$ là một nhóm con chuẩn tắc của $P/A$ có nhiều hơn một phần tử. Theo @lem:pgrp-basic, nó chứa một nhóm con $B/A$ cấp $p$ chuẩn tắc trong $P/A$. Cho $b \in B$ là một phần tử nằm ngoài $A$. Khi đó $B = A\langle b \rangle$. Phần tử $b$ giao hoán với mọi phần tử của $A$, vì $b \in C$. Vậy $B$ là abel. Nhưng $B$ chuẩn tắc trong $P$ và lớn hơn $A$, trái với cách chọn $A$.
:::

Vậy $P/A$ tác động lên $A$ bằng phép liên hợp với hạt nhân tầm thường, và $P/A$ đẳng cấu với một nhóm các tự đẳng cấu của $A$. Một $p$-nhóm gồm các tự đẳng cấu của một nhóm abel cấp $p^a$ không thể lớn. Điều này cho một cận.

::: corollary cor:pgrp-abelian-bound (Cấp của một nhóm con chuẩn tắc abel tối đại) {lean="none: không có trong Mathlib"}
Cho $P$ là một nhóm cấp $p^n$, và cho $A$ là tối đại trong số các nhóm con chuẩn tắc abel của nó, với $|A| = p^a$. Khi đó
$$
n \le \frac{a(a + 1)}{2} .
$$
:::

::: proof
Theo @lem:pgrp-basic, có các nhóm con chuẩn tắc $1 = A_0 < A_1 < \dots < A_a = A$ của $P$ với $|A_i| = p^i$, và phép liên hợp $c_g$ bởi một phần tử $g$ của $P$ tác động như phép đồng nhất trên mỗi $A_i/A_{i-1}$. Chọn $b_i \in A_i$ nằm ngoài $A_{i-1}$. Khi đó $b_1, \dots, b_a$ sinh ra $A$, nên hạn chế của $c_g$ lên $A$ được xác định bởi ảnh của các $b_i$. Ảnh của $b_i$ nằm trong lớp kề $b_iA_{i-1}$, và lớp kề này có $p^{i-1}$ phần tử. Vậy có nhiều nhất
$$
p^{0 + 1 + \dots + (a - 1)} = p^{a(a-1)/2}
$$
hạn chế khác nhau. Theo @thm:pgrp-self-centralizing, hai phần tử của $P$ có cùng hạn chế đúng khi chúng nằm trong cùng một lớp kề của $A$. Vậy $p^{n - a} \le p^{a(a-1)/2}$, và $n \le a + a(a-1)/2$.
:::

Chẳng hạn, một nhóm cấp $p^4$ có một nhóm con chuẩn tắc abel cấp $p^3$, vì $a = 2$ chỉ cho $n \le 3$. Một nhóm cấp $p^{11}$ có một nhóm con như thế cấp $p^5$, vì $a = 4$ cho $n \le 10$. Cận này có độ lớn đúng loại. Theo một định lý của Ol'shanskii, có một số $c$ sao cho với mọi $n$, có một nhóm cấp $p^n$ không có nhóm con abel nào có cấp lớn hơn $p^{c\sqrt n}$. Ta phát biểu điều này mà không chứng minh [@olshanskii1978].

::: example ex:pgrp-extension-of-abelian (Một nhóm nhìn qua A)
Trong $U = U_3(\mathbb{F}_p)$, các ma trận $(a, 0, c)$ tạo thành một nhóm con chuẩn tắc abel $A$ cấp $p^2$. Ta có $n = 3 = a(a + 1)/2$ với $a = 2$, nên cận trở thành đẳng thức. Thương $U/A$ cấp $p$ tác động lên $A = \mathbb{F}_p^2$ bằng các ma trận $\begin{pmatrix} 1 & 0 \\ -b & 1 \end{pmatrix}$. Đó là tất cả các ma trận tác động như phép đồng nhất trên đường thẳng $\{(0, 0, c)\}$ và trên thương.
:::

## Nhóm con Thompson

Nhóm con chuẩn tắc abel tối đại của định lý trên không duy nhất. Trong $D_4$, cả ba nhóm con cấp 4 đều đạt yêu cầu. Một sự lựa chọn phá vỡ tính đối xứng. Khi so sánh các nhóm con khác nhau cùng chứa $P$ của một nhóm $G$, ta muốn có một nhóm con mà mọi tự đẳng cấu của $P$ đều giữ nguyên. Cách chữa là lấy tất cả các ứng viên cùng một lúc.

::: definition def:pgrp-thompson-subgroup (Nhóm con Thompson) {lean="none: không có trong Mathlib"}
Cho $P$ là một $p$-nhóm, và gọi $\mathcal{A}(P)$ là tập các nhóm con abel của $P$ có cấp lớn nhất có thể. **Nhóm con Thompson** $J(P)$ là nhóm con được sinh bởi tất cả các nhóm con thuộc $\mathcal{A}(P)$.
:::

Các nhóm con thuộc $\mathcal{A}(P)$ không nhất thiết chuẩn tắc. Các sách khác nhau ở điểm này: một số sách lấy các nhóm con abel sơ cấp, hoặc các nhóm con abel có số phần tử sinh lớn nhất. Mỗi phiên bản có công dụng riêng, và ta phải xem định nghĩa trong từng cuốn sách. Thompson đưa ra một nhóm con như thế vào năm 1964 để chứng minh một định lý về phần bù chuẩn tắc, và định lý này có trong Chương 5 [@thompson1964].

::: proposition prop:pgrp-thompson (Các tính chất của nhóm con Thompson) {lean="none: không có trong Mathlib"}
Cho $P$ là một $p$-nhóm.

1. $J(P)$ đặc trưng trong $P$.
2. Nếu $J(P) \le Q \le P$, thì $J(Q) = J(P)$. Vậy $J(P)$ đặc trưng trong $Q$.
3. Mỗi $A \in \mathcal{A}(P)$ có $C_P(A) = A$. Vậy $C_P(J(P)) \le J(P)$, và $Z(P) \le J(P)$.
:::

::: proof
1. Một tự đẳng cấu của $P$ hoán vị tập $\mathcal{A}(P)$.

2. Mọi nhóm con thuộc $\mathcal{A}(P)$ đều nằm trong $Q$. Vậy cấp lớn nhất của một nhóm con abel là như nhau với $Q$ và $P$, và $\mathcal{A}(Q) = \mathcal{A}(P)$.

3. Nếu $x \in C_P(A)$, thì $A\langle x \rangle$ là abel. Theo cách chọn $A$, nó không lớn hơn $A$, nên $x \in A$. Một phần tử giao hoán với mọi phần tử của $J(P)$ thì giao hoán với mọi phần tử của mỗi $A \in \mathcal{A}(P)$, nên nó nằm trong $A$. Nói riêng, $Z(P)$ nằm trong $J(P)$.
:::

Phần 2 là lý do của định nghĩa. Tâm của $P$ có tính chất ở phần 1 nhưng không có tính chất ở phần 2. Nếu $Q$ là một nhóm con khác với $Z(P) \le Q$, thì $Z(Q)$ có thể lớn hơn $Z(P)$. Nhóm con Thompson không thay đổi khi ta chuyển sang một nhóm nhỏ hơn chứa nó.

::: example ex:pgrp-thompson (Một số nhóm con Thompson)
Trong $D_4$, cả ba nhóm con cấp 4 đều là abel, nên $J(D_4) = D_4$. Trong nhóm nhị diện $D_8$ cấp 16, các phép quay tạo thành một nhóm con abel cấp 8, và hai nhóm con tối đại còn lại đẳng cấu với $D_4$. Vậy $J(D_8)$ là nhóm các phép quay.

Một 2-nhóm con Sylow của $S_4 \times S_4$ là $P = D_4 \times D_4$. Cho $A \le P$ là abel. Các hình chiếu $A_1$ và $A_2$ của nó lên hai nhân tử là abel, nên chúng có nhiều nhất 4 phần tử, và $A \le A_1 \times A_2$. Vậy cấp lớn nhất là 16, và $\mathcal{A}(P)$ gồm chín tích $A_1 \times A_2$ với $|A_1| = |A_2| = 4$. Chúng sinh ra $J(P) = P$.

Bây giờ hãy thêm phép đổi chỗ hai nhân tử. Nhóm $W = D_4 \wr S_2$ cấp 128 là một 2-nhóm con Sylow của $S_8$, như ta chứng minh trong @sec:pgrp-symmetric. Chương trình của chúng ta tìm ra rằng các nhóm con abel của nó có nhiều nhất 16 phần tử, và đúng chín nhóm con trong số đó có 16 phần tử. Vậy $J(W) = D_4 \times D_4$, một nhóm con chỉ số 2. Một định nghĩa không có sự lựa chọn nào đã tìm ra nhóm cơ sở.
:::

## Một nhóm con đặc trưng nhìn thấy các tự đẳng cấu

@thm:pgrp-self-centralizing dùng một nhóm con chuẩn tắc, và một nhóm con đặc trưng abel có cùng tính chất không nhất thiết tồn tại. Trong $Q_8$, các nhóm con đặc trưng abel chỉ gồm 1 và tâm. Thứ tốt nhất kế tiếp là một nhóm con đặc trưng có lớp nhiều nhất là 2.

Một định lý của Thompson nói rằng mọi $p$-nhóm $P$ có một nhóm con đặc trưng $C$ với các tính chất sau: $C_P(C) = Z(C)$, thương $C/Z(C)$ là abel sơ cấp, và $[P, C] \le Z(C)$. Hơn nữa, mọi tự đẳng cấu của $P$ có cấp nguyên tố cùng nhau với $p$ và giữ cố định mỗi phần tử của $C$ đều là phép đồng nhất. Người ta gọi $C$ là một *nhóm con tới hạn*. Ta phát biểu định lý này mà không chứng minh và không dùng nó [@aschbacher2000, Chapter 8]. Nó giải thích vì sao các nhóm có lớp 2, trong đó có các nhóm siêu đặc biệt của @sec:pgrp-extraspecial, xuất hiện hết lần này đến lần khác trong lý thuyết nhóm hữu hạn.

::: check chk:pgrp-abelian
1. Tìm mọi nhóm con của $Q_8$ là tối đại trong số các nhóm con chuẩn tắc abel. Kiểm tra cận của @cor:pgrp-abelian-bound.
2. Một nhóm cấp $p^7$ có một nhóm con chuẩn tắc abel có cấp ít nhất là bao nhiêu?
3. Chứng minh rằng $J(P \times Q) = J(P) \times J(Q)$ với hai $p$-nhóm $P$ và $Q$.
:::
