---
title: "Lên và xuống"
source: content/D6-algebraic-combinatorics/01-partitions-tableaux/04-ptab-up-down.md
source_hash: "fd722ed9"
translator: agent
reviewed_by: ""
---

Trong dàn Young, ta có thể đi lên một ô hoặc đi xuống một ô. Hai bước đi này gần như giao hoán với nhau, và mục này rút ra ba phép đếm từ hiệu của chúng. Phương pháp này là của Stanley [@stanley1988].

## Hai toán tử

Gọi $\mathbb{Z}\mathbb{Y}$ là nhóm abel tự do trên tập mọi phân hoạch. Các phần tử của nó là các tổng hình thức hữu hạn $\sum_\lambda a_\lambda \lambda$ với các số nguyên $a_\lambda$. Phân hoạch $\emptyset$ là một phần tử cơ sở, không phải số $0$. Ta định nghĩa hai ánh xạ tuyến tính trên $\mathbb{Z}\mathbb{Y}$ bởi

$$
U\lambda = \sum_{\nu \text{ phủ } \lambda} \nu , \qquad D\lambda = \sum_{\lambda \text{ phủ } \mu} \mu .
$$ {#eq:ptab-up-down}

Vậy $U\lambda$ thêm một ô theo mọi cách có thể, và $D\lambda$ bỏ đi một ô theo mọi cách có thể. Ta có $U\emptyset = (1)$ và $D\emptyset = 0$. Các ánh xạ này đếm xích. Phần tử $U^n\emptyset$ là một tổng theo các xích có $n$ bước đi ra từ $\emptyset$. Với $\lambda \vdash n$, phần tử $D^n\lambda$ là một tổng theo các xích từ $\lambda$ đi xuống $\emptyset$. Do đó

$$
U^n \emptyset = \sum_{\lambda \vdash n} f^\lambda \lambda , \qquad D^n \lambda = f^\lambda \emptyset \quad (\lambda \vdash n) .
$$ {#eq:ptab-powers}

::: example ex:ptab-du-example (Hai thứ tự trên một hình dạng) {lean="none: một ví dụ tính cụ thể"}
Lấy $\lambda = (2, 1)$. Khi đó

$$ \begin{aligned} DU(2, 1) &= D\big((3, 1) + (2, 2) + (2, 1, 1)\big) \\ &= \big((3) + (2, 1)\big) + (2, 1) + \big((2, 1) + (1^3)\big) , \\ UD(2, 1) &= U\big((2) + (1^2)\big) = \big((3) + (2, 1)\big) + \big((2, 1) + (1^3)\big) . \end{aligned} $$

Tổng thứ nhất chứa $(2, 1)$ ba lần, còn tổng thứ hai chứa nó hai lần. Các phân hoạch $(3)$ và $(1^3)$ xuất hiện một lần trong mỗi tổng. Hiệu của hai tổng chính là $(2, 1)$.
:::

::: proposition prop:ptab-commutation (Lên và xuống) {lean="none: Mathlib không có toán tử trên các tổng hình thức của biểu đồ Young"}
Trên $\mathbb{Z}\mathbb{Y}$ ta có $DU - UD = 1$, trong đó $1$ là ánh xạ đồng nhất.
:::

::: proof
Cho $\lambda$ và $\kappa$ là các phân hoạch có cùng cỡ $n$. Hệ số của $\kappa$ trong $DU\lambda$ là số các phân hoạch phủ cả $\lambda$ và $\kappa$. Hệ số của $\kappa$ trong $UD\lambda$ là số các phân hoạch được cả hai phủ.

Trước hết giả sử $\kappa \neq \lambda$. Một phân hoạch cỡ $n + 1$ chứa cả hai phải là $\lambda \cup \kappa$. Vậy số thứ nhất là 1 nếu $\lvert \lambda \cup \kappa \rvert = n + 1$, và là 0 trong trường hợp khác. Tương tự, số thứ hai là 1 nếu $\lvert \lambda \cap \kappa \rvert = n - 1$, và là 0 trong trường hợp khác. Vì $\lvert \lambda \cup \kappa \rvert + \lvert \lambda \cap \kappa \rvert = 2n$, hai điều kiện này là một.

Bây giờ giả sử $\kappa = \lambda$. Ta phải chỉ ra rằng số ô thêm được của $\lambda$ nhiều hơn số góc của nó đúng một. Gọi $k$ là số các giá trị khác nhau trong các phần khác không của $\lambda$. Các góc là các ô cuối của hàng cuối cùng có mỗi giá trị, nên có $k$ góc. Một ô thêm được nằm ở cuối hàng đầu tiên có mỗi giá trị, điều này cho $k$ ô, hoặc nằm trong hàng rỗng đầu tiên, điều này cho thêm một ô.
:::

Đây là hệ thức giữa phép lấy đạo hàm $\partial$ và phép nhân với $x$ trên các đa thức: $\partial x - x \partial = 1$. Sự tương ứng này cũng đúng cho các lũy thừa.

::: corollary cor:ptab-sum-squares (Tổng các bình phương) {lean="none: Mathlib không có phép đếm các bảng Young chuẩn"}
Với mọi $n \geq 1$ ta có $DU^n = U^n D + n U^{n-1}$. Với mọi $n \geq 0$

$$ \sum_{\lambda \vdash n} (f^\lambda)^2 = n! . $$
:::

::: proof
Công thức thứ nhất đúng với $n = 1$ theo @prop:ptab-commutation. Nếu nó đúng với $n$ thì

$$ DU^{n+1} = (U^n D + n U^{n-1}) U = U^n (UD + 1) + n U^n = U^{n+1} D + (n + 1) U^n . $$

Vì $D\emptyset = 0$, công thức cho $DU^n\emptyset = n U^{n-1}\emptyset$. Ta áp dụng $D$ lặp lại nhiều lần và được $D^n U^n \emptyset = n!\, \emptyset$. Mặt khác, theo @eq:ptab-powers

$$ D^n U^n \emptyset = \sum_{\lambda \vdash n} f^\lambda D^n \lambda = \sum_{\lambda \vdash n} (f^\lambda)^2\, \emptyset . $$

So sánh các hệ số của $\emptyset$.
:::

A8 có cùng tổng này dưới dạng tổng các bình phương bậc của các đặc trưng bất khả quy của $S_n$ (@prop:ytab-sum-squares). Ở đây tổng chỉ đến từ hình dạng của dàn. Cả hai vế đều đếm một thứ gì đó: $n!$ đếm các hoán vị, còn vế trái đếm các cặp bảng Young chuẩn có cùng một hình dạng. Vậy phải có các song ánh giữa hai tập này. Chương 6 dựng song ánh được biết đến nhiều nhất.

## Các hành trình quay về

Một hành trình độ dài $m$ từ $\emptyset$ đến $\emptyset$ là một dãy $m + 1$ phân hoạch bắt đầu và kết thúc bằng $\emptyset$, trong đó hai phân hoạch kề nhau bất kỳ khác nhau một ô. Các bước có thể đi lên và đi xuống theo thứ tự bất kỳ.

::: proposition prop:ptab-closed-walks (Hành trình đóng) {lean="none: Mathlib không có đồ thị trên các biểu đồ Young"}
Với $n \geq 0$, số các hành trình độ dài $2n$ từ $\emptyset$ đến $\emptyset$ trong dàn Young là $1 \cdot 3 \cdot 5 \cdots (2n - 1)$. Không có hành trình nào như vậy có độ dài lẻ.
:::

::: proof
Số $w_m$ các hành trình độ dài $m$ là hệ số của $\emptyset$ trong $(U + D)^m \emptyset$. Ánh xạ $D$ giao hoán với chính nó, nên $D(U + D) - (U + D)D = DU - UD = 1$. Như trong chứng minh của @cor:ptab-sum-squares, quy nạp cho

$$ D(U + D)^m = (U + D)^m D + m (U + D)^{m-1} \qquad (m \geq 1) . $$

Một phân hoạch $\nu$ không đóng góp gì vào hệ số của $\emptyset$ trong $U\nu$. Vậy hệ số của $\emptyset$ trong $(U + D)^{m+1}\emptyset$ bằng hệ số của $\emptyset$ trong $D(U + D)^m \emptyset$. Theo công thức trên và $D\emptyset = 0$, hệ số này là $m\, w_{m-1}$. Do đó $w_{m+1} = m\, w_{m-1}$ với $m \geq 1$, với $w_0 = 1$ và $w_1 = 0$. Điều này cho $w_{2n} = (2n - 1)(2n - 3) \cdots 3 \cdot 1$ và $w_{2n+1} = 0$.
:::

Với $n = 2$, ba hành trình độ dài 4 là: đi lên $(1)$ và quay về hai lần, hoặc đi qua $(2)$, hoặc đi qua $(1^2)$. Số $1 \cdot 3 \cdots (2n - 1)$ cũng đếm số cách chia $2n$ người thành $n$ cặp.

## Phép đối hợp

Phép đếm thứ ba dùng tổng của mọi phân hoạch. Tổng này vô hạn, nên ta mở rộng nhóm. Gọi $\widehat{\mathbb{Z}\mathbb{Y}}$ là nhóm mọi tổng hình thức $\sum_\lambda a_\lambda \lambda$ với các số nguyên $a_\lambda$, hữu hạn hay không. Các công thức @eq:ptab-up-down định nghĩa $U$ và $D$ trên nhóm này, vì mỗi hệ số của kết quả là một tổng có hữu hạn số hạng. Thật vậy, một phân hoạch chỉ phủ hữu hạn phân hoạch, và chỉ có hữu hạn phân hoạch phủ nó. Hệ thức $DU - UD = 1$ vẫn đúng, vì ta có thể kiểm tra nó tại từng hệ số một.

::: theorem thm:ptab-involutions (Bảng Young và phép đối hợp) {lean="none: Mathlib không có phép đếm các bảng Young chuẩn"}
Với $n \geq 0$, gọi $t_n$ là số các $w \in S_n$ với $w^2 = 1$. Khi đó

$$ \sum_{\lambda \vdash n} f^\lambda = t_n . $$

Cả hai vế đều thỏa mãn $t_{n+1} = t_n + n\, t_{n-1}$ với $n \geq 1$, với $t_0 = t_1 = 1$.
:::

::: proof
Với các hoán vị, xét số $n + 1$. Nếu $w$ giữ cố định số này, phần còn lại của $w$ là một trong $t_n$ hoán vị. Nếu không, $w$ đổi chỗ $n + 1$ với một trong $n$ số, và phần còn lại là một trong $t_{n-1}$ hoán vị. Điều này cho hệ thức truy hồi, và $t_0 = t_1 = 1$.

Với các bảng Young, gọi $P = \sum_\lambda \lambda$ là tổng của mọi phân hoạch, và đặt $s_n = \sum_{\lambda \vdash n} f^\lambda$. Theo @eq:ptab-powers, $s_n$ là hệ số của $\emptyset$ trong $D^n P$, vì các phân hoạch có cỡ khác không đóng góp vào hệ số này. Hệ số của $\lambda$ trong $DP$ là số ô thêm được của $\lambda$. Hệ số của nó trong $UP$ là số góc của $\lambda$. Theo chứng minh của @prop:ptab-commutation, số thứ nhất lớn hơn số thứ hai đúng một, kể cả với $\lambda = \emptyset$, khi hai số là 1 và 0. Vậy

$$
DP = UP + P .
$$ {#eq:ptab-all}

Công thức $D^n U = U D^n + n D^{n-1}$ với $n \geq 1$ suy ra từ $DU = UD + 1$ bằng quy nạp, như trước. Cùng với @eq:ptab-all, nó cho

$$ D^{n+1} P = D^n U P + D^n P = U D^n P + n D^{n-1} P + D^n P . $$

Hệ số của $\emptyset$ trong $U D^n P$ là 0. Vậy $s_{n+1} = n\, s_{n-1} + s_n$ với $n \geq 1$. Ngoài ra $s_0 = s_1 = 1$, nên $s_n = t_n$ với mọi $n$.
:::

Các giá trị đầu tiên là $1, 1, 2, 4, 10, 26, 76, 232$ với $n = 0, \dots, 7$. Với $n = 3$, các hình dạng $(3)$, $(2, 1)$ và $(1^3)$ cho $1 + 2 + 1 = 4$, và các phép đối hợp của $S_3$ là phép đồng nhất và ba chuyển vị. Trong A8, cùng đẳng thức này đến từ các đặc trưng. Mọi biểu diễn bất khả quy của $S_n$ có thể viết bằng các ma trận hữu tỉ, nên tổng các bậc đếm các căn bậc hai của 1.

::: check chk:ptab-up-down
1. Tính $DU(1^2)$ và $UD(1^2)$, và kiểm tra hiệu của chúng.
2. Chứng minh của @prop:ptab-closed-walks dùng việc hành trình bắt đầu tại $\emptyset$ ở chỗ nào?
3. Tính $t_8$ từ các giá trị trên.
:::
