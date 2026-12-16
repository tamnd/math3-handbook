---
title: Phép diễn giải
source: content/F2-logic/09-definability-theories/06-dfn-interpretations.md
source_hash: "19bab040"
translator: agent
reviewed_by: ""
---

F1 đã dựng các số nguyên từ các cặp số tự nhiên và các số hữu tỉ từ các cặp số nguyên. Mỗi bước chỉ dùng các phép toán của hệ nhỏ hơn để định nghĩa hệ lớn hơn. Mục này đọc một phép dựng như vậy như một tập công thức, và chỉ ra rằng các công thức mang các câu về hệ lớn hơn trở về hệ nhỏ hơn.

## Định nghĩa

Với một cấu trúc $\mathfrak{A}$ và $d \geq 1$, ta viết $\bar{x}$ cho một bộ biến $(x_1, \dots, x_d)$, và $\bar{a}$ cho một bộ phần tử của $A$. Để định nghĩa ngắn gọn, cho ngôn ngữ $\mathcal{L}'$ của cấu trúc cần dựng chỉ có ký hiệu quan hệ. Một ký hiệu hàm $f$ có số ngôi $k$ được xử lý qua đồ thị của nó, quan hệ $f(y_1, \dots, y_k) = y$ có số ngôi $k + 1$.

::: definition def:dfn-interpretation (Phép diễn giải)
Cho $\mathfrak{A}$ là một $\mathcal{L}$-cấu trúc và $\mathfrak{B}$ là một $\mathcal{L}'$-cấu trúc. Một **phép diễn giải** $\mathfrak{B}$ trong $\mathfrak{A}$ gồm một số $d \geq 1$ và các công thức của $\mathcal{L}$ không có tham số:

1. một công thức $\delta(\bar{x})$, định nghĩa một tập $D \subseteq A^d$, gọi là *miền*;
2. một công thức $\varepsilon(\bar{x}, \bar{y})$, định nghĩa một quan hệ tương đương $E$ trên $D$;
3. với mỗi ký hiệu quan hệ $R$ của $\mathcal{L}'$ có số ngôi $k$, một công thức $\varphi_R(\bar{x}_1, \dots, \bar{x}_k)$ mà chân trị của nó trên $D$ chỉ phụ thuộc vào các lớp của $E$;

cùng với một song ánh $h$ từ $D / E$ lên $B$ sao cho $\mathfrak{A} \models \varphi_R[\bar{a}_1, \dots, \bar{a}_k]$ khi và chỉ khi $\mathfrak{B} \models R[h[\bar{a}_1], \dots, h[\bar{a}_k]]$ với mọi $\bar{a}_i \in D$. Ở đây $[\bar{a}]$ là lớp của $\bar{a}$. Khi đó $\mathfrak{B}$ là *diễn giải được* trong $\mathfrak{A}$.
:::

Các công thức dựng một bản sao của $\mathfrak{B}$ bên trong $\mathfrak{A}$: miền là tập thương $D / E$, và các quan hệ là những quan hệ được định nghĩa bởi các $\varphi_R$. Ánh xạ $h$ nói rằng bản sao này đẳng cấu với $\mathfrak{B}$.

::: example ex:dfn-z-in-n (Các số nguyên trong các số tự nhiên)
Cho $\mathfrak{A} = (\mathbb{N}, +, \cdot)$ và $\mathfrak{B} = (\mathbb{Z}, +, \cdot, <)$. Lấy $d = 2$, để một cặp $(a, b)$ đại diện cho $a - b$, như trong @def:int-pair. Cho $\delta(x_1, x_2)$ là $x_1 = x_1$, để $D = \mathbb{N}^2$, và đặt
$$
\varepsilon(x_1, x_2, y_1, y_2) = (x_1 + y_2 = x_2 + y_1) .
$$
Đồ thị của phép cộng được định nghĩa bởi $x_1 + y_1 + z_2 = x_2 + y_2 + z_1$, công thức này nói rằng $(x_1 - x_2) + (y_1 - y_2) = z_1 - z_2$. Đồ thị của phép nhân được định nghĩa bởi
$$
x_1 y_1 + x_2 y_2 + z_2 = x_1 y_2 + x_2 y_1 + z_1 ,
$$
suy từ $(x_1 - x_2)(y_1 - y_2) = (x_1 y_1 + x_2 y_2) - (x_1 y_2 + x_2 y_1)$. Thứ tự được định nghĩa bởi $\exists w \, (\neg (w = w + w) \wedge x_1 + y_2 + w = x_2 + y_1)$, công thức này nói $x_1 - x_2 < y_1 - y_2$. Ánh xạ $h[(a, b)] = a - b$ là một song ánh từ $D / E$ lên $\mathbb{Z}$, và F1 đã kiểm tra phần còn lại. @fig:dfn-interpretation cho thấy các lớp.
:::

::: figure fig:dfn-interpretation {fig=f2-dfn-interpretation width=0.9}
Các số nguyên được diễn giải trong $(\mathbb{N}, +, \cdot)$. Miền là tập các cặp $(a, b)$ số tự nhiên, và công thức $\varepsilon$, ở đây là $x_1 + y_2 = x_2 + y_1$, gom các cặp theo các đường chéo. Mỗi đường chéo là một lớp, và ánh xạ $h$ gửi nó tới số $a - b$ được viết ở đầu mút của nó.
:::

::: example ex:dfn-q-in-z (Các số hữu tỉ trong các số nguyên)
Cho $\mathfrak{A} = (\mathbb{Z}, +, \cdot)$ và $\mathfrak{B} = (\mathbb{Q}, +, \cdot)$. Lấy $d = 2$, miền $\neg (x_2 = 0)$, trong đó $0$ được định nghĩa bởi $x + x = x$, và quan hệ tương đương $x_1 y_2 = x_2 y_1$, như trong @def:rat-pair. Đồ thị của phép cộng được định nghĩa bởi $(x_1 y_2 + x_2 y_1) z_2 = x_2 y_2 z_1$, và đồ thị của phép nhân bởi $x_1 y_1 z_2 = x_2 y_2 z_1$. Mỗi công thức khử mẫu số của một đẳng thức giữa các phân số.
:::

::: example ex:dfn-c-in-r (Các số phức trong các số thực)
Cho $\mathfrak{A} = (\mathbb{R}, +, \cdot)$ và $\mathfrak{B} = (\mathbb{C}, +, \cdot)$. Lấy $d = 2$, miền $\mathbb{R}^2$ và quan hệ tương đương $x_1 = y_1 \wedge x_2 = y_2$, để mỗi lớp có một phần tử. Đồ thị của phép cộng được định nghĩa bởi $z_1 = x_1 + y_1 \wedge z_2 = x_2 + y_2$, và đồ thị của phép nhân bởi
$$
z_1 + x_2 y_2 = x_1 y_1 \wedge z_2 = x_1 y_2 + x_2 y_1 ,
$$
suy từ $(x_1 + i x_2)(y_1 + i y_2) = (x_1 y_1 - x_2 y_2) + i (x_1 y_2 + x_2 y_1)$. Ánh xạ $h(a, b) = a + i b$ là một đẳng cấu từ bản sao lên $\mathbb{C}$.
:::

## Dịch các câu

Một phép diễn giải biến mỗi công thức về $\mathfrak{B}$ thành một công thức về $\mathfrak{A}$. Cho $\psi(y_1, \dots, y_k)$ là một công thức của $\mathcal{L}'$, ngôn ngữ chỉ có ký hiệu quan hệ. *Bản dịch* $\psi^*(\bar{x}_1, \dots, \bar{x}_k)$ của nó thay mỗi biến $y_i$ bằng một bộ $\bar{x}_i$ gồm $d$ biến và được định nghĩa bằng đệ quy:

- $(y_i = y_j)^*$ là $\varepsilon(\bar{x}_i, \bar{x}_j)$, và $R(y_{i_1}, \dots, y_{i_r})^*$ là $\varphi_R(\bar{x}_{i_1}, \dots, \bar{x}_{i_r})$;
- $\bot^* = \bot$, và phép dịch giao hoán với các phép nối;
- $(\exists y \, \psi)^*$ là $\exists \bar{x} \, (\delta(\bar{x}) \wedge \psi^*)$, và $(\forall y \, \psi)^*$ là $\forall \bar{x} \, (\delta(\bar{x}) \to \psi^*)$, trong đó $\exists \bar{x}$ là cách viết cho $\exists x_1 \cdots \exists x_d$.

::: proposition prop:dfn-interpretation-transfer (Phép diễn giải mang các câu)
Cho một phép diễn giải $\mathfrak{B}$ trong $\mathfrak{A}$. Với mỗi công thức $\psi(y_1, \dots, y_k)$ của $\mathcal{L}'$ và mọi $\bar{a}_1, \dots, \bar{a}_k \in D$,
$$
\mathfrak{B} \models \psi[h[\bar{a}_1], \dots, h[\bar{a}_k]] \quad \text{khi và chỉ khi} \quad \mathfrak{A} \models \psi^*[\bar{a}_1, \dots, \bar{a}_k] .
$$
Đặc biệt, $\mathfrak{B} \models \sigma$ khi và chỉ khi $\mathfrak{A} \models \sigma^*$, với mỗi câu $\sigma$ của $\mathcal{L}'$.
:::

::: proof
Quy nạp theo $\psi$. Với $y_i = y_j$, các lớp $[\bar{a}_i]$ và $[\bar{a}_j]$ bằng nhau đúng khi $\varepsilon$ đúng, và $h$ là đơn ánh. Với $R$, đó là điều kiện về $\varphi_R$ trong @def:dfn-interpretation. Các phép nối là hiển nhiên. Với $\exists y \, \psi$: vế trái đúng khi một $b \in B$ nào đó thỏa $\psi$. Vì $h$ là toàn ánh, $b = h[\bar{a}]$ với một $\bar{a} \in D$ nào đó, và theo giả thiết quy nạp đây là vế phải. Trường hợp $\forall$ cũng vậy.
:::

Phép dịch $\sigma \mapsto \sigma^*$ được một chương trình tính từ hữu hạn công thức của phép diễn giải. Vậy một chương trình quyết định $\operatorname{Th}(\mathfrak{A})$ cho một chương trình quyết định $\operatorname{Th}(\mathfrak{B})$: dịch $\sigma$, rồi quyết định $\sigma^*$. Đọc theo chiều ngược lại: nếu $\operatorname{Th}(\mathfrak{B})$ không quyết định được, thì $\operatorname{Th}(\mathfrak{A})$ cũng không. F5 làm cho điều này chính xác, và ta dùng nó ở dạng này.

A. Tarski đã chứng minh rằng $\operatorname{Th}(\mathbb{R}, +, \cdot, 0, 1)$ quyết định được [@tarski1951]. Theo @ex:dfn-c-in-r, $\operatorname{Th}(\mathbb{C}, +, \cdot)$ cũng vậy. Theo chiều ngược lại, Chương 11 chứng minh rằng $\operatorname{Th}(\mathbb{N}, +, \cdot)$ không quyết định được. Các số tự nhiên diễn giải được trong $(\mathbb{Z}, +, \cdot)$ với $d = 1$: theo định lý Lagrange, các số tự nhiên là các tổng của bốn bình phương số nguyên, nên miền $\exists u \, \exists v \, \exists w \, \exists t \, (x = u u + v v + w w + t t)$ là $\mathbb{N}$. Vậy $\operatorname{Th}(\mathbb{Z}, +, \cdot)$ cũng không quyết định được.

::: check chk:dfn-interpretations
1. Trong @ex:dfn-z-in-n, những cặp nào đại diện cho số nguyên $-2$?
2. Vì sao phép diễn giải $\mathbb{C}$ trong $\mathbb{R}$ không cần quan hệ tương đương nào khác dấu bằng?
3. Viết bản dịch của câu $\forall y \, \exists z \, (y < z)$ về $(\mathbb{Z}, <)$ qua các công thức của @ex:dfn-z-in-n.
:::
