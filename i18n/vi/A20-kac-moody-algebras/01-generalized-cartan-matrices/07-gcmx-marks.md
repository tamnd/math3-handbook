---
title: "Các nhãn và hai số Coxeter"
source: content/A20-kac-moody-algebras/01-generalized-cartan-matrices/07-gcmx-marks.md
source_hash: "1ad50f8b"
translator: agent
reviewed_by: ""
---

Mỗi ma trận afin có một vectơ dương trong hạt nhân của nó, và các hình của @sec:gcmx-classification ghi vectơ này. Mục này đặt tên cho các số ấy và cho tổng của chúng, và chỉ ra các sơ đồ không xoắn đến từ đâu: từ nghiệm cao nhất của một hệ nghiệm hữu hạn.

## Các nhãn

Cho $A$ là một ma trận không phân tích được kiểu afin, với các chỉ số $0, 1, \dots, \ell$. Theo @def:gcmx-types, hạt nhân của $A$ là một đường thẳng chứa một vectơ $\delta > 0$. Ma trận $A$ có các phần tử nguyên và hạng $\ell$, nên hạt nhân của nó được sinh bởi một vectơ có các tọa độ nguyên. Chia vectơ này cho ước chung lớn nhất của các tọa độ của nó, và đổi dấu nếu cần. Khi đó đúng một vectơ của đường thẳng có các tọa độ nguyên dương với ước chung lớn nhất $1$.

::: definition def:gcmx-marks (Các nhãn và các số Coxeter) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Cho $A$ là một ma trận không phân tích được kiểu afin với các chỉ số $0, \dots, \ell$.

1. Các *nhãn* (mark) $a_0, \dots, a_\ell$ là các số nguyên dương có ước chung lớn nhất $1$ sao cho $\sum_j a_{ij} a_j = 0$ với mỗi $i$.
2. Các *đối nhãn* (comark) $a_0^\vee, \dots, a_\ell^\vee$ là các nhãn của $A^T$, ma trận này có kiểu afin theo @thm:gcmx-trichotomy.
3. *Số Coxeter* của $A$ là $h = a_0 + \dots + a_\ell$, và **số Coxeter đối ngẫu** là $h^\vee = a_0^\vee + \dots + a_\ell^\vee$.

Gộp lại, các số này là **các nhãn và các đối nhãn** của $A$.
:::

Chữ $a_i$ với một chỉ số là một nhãn, và $a_{ij}$ với hai chỉ số là một phần tử của ma trận; [@kac1990, Chapter 6] dùng cùng các chữ này. Các đối nhãn suy ra từ các nhãn khi $A$ đối xứng hóa được. Cho $A = DB$ với $D$ dương và $B$ đối xứng, như trong @def:gcmx-symmetrizable. Khi đó $A^T = BD$, nên $A^T u = 0$ khi và chỉ khi $Du$ thuộc hạt nhân của $B$, tức là hạt nhân của $A$ (@thm:gcmx-form). Vậy $Du$ là một bội của $\delta$, và

$$ a_i^\vee \text{ tỉ lệ với } a_i / d_i . $$ {#eq:gcmx-comarks}

Với $P_3 = A_2^{(2)}$ chúng ta đã tìm được $d = (1, \frac{1}{4})$ và $\delta = (2, 1)$ trong @sec:gcmx-forms. Vậy @eq:gcmx-comarks cho vectơ $(2, 4)$, các đối nhãn là $(1, 2)$, $h = 3$ và $h^\vee = 3$.

## Nghiệm cao nhất

Với các sơ đồ không xoắn, các nhãn là các hệ số của một nghiệm cao nhất (@def:dynk-highest-root). Theo @thm:gcmx-classification, sơ đồ của một ma trận $A$ kiểu hữu hạn nằm trong danh sách hữu hạn. Theo @thm:dynk-root-systems và $A = C^T$, nó là sơ đồ của một hệ nghiệm, với tích vô hướng $(\alpha_j, \alpha_k) = \frac{1}{2} a_{jk} (\alpha_j, \alpha_j)$.

::: proposition prop:gcmx-highest-root (Các sơ đồ không xoắn từ nghiệm cao nhất) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Cho $A$ là ma trận cỡ $\ell$ của một sơ đồ $X$ thuộc danh sách hữu hạn, và cho $\theta = \theta_1 \alpha_1 + \dots + \theta_\ell \alpha_\ell$ là nghiệm cao nhất của hệ nghiệm của nó. Cho $\hat A$ là ma trận với các chỉ số $0, \dots, \ell$, với $\hat a_{jk} = a_{jk}$ khi $j, k \ge 1$, $\hat a_{00} = 2$, và

$$ \hat a_{j0} = -\langle \alpha_j^\vee, \theta \rangle = -\sum_{k} a_{jk} \theta_k , \qquad \hat a_{0j} = -\frac{2 (\theta, \alpha_j)}{(\theta, \theta)} \qquad (j \ge 1) . $$ {#eq:gcmx-extend}

1. $\hat A$ là ma trận của sơ đồ $X^{(1)}$ trong @fig:gcmx-untwisted.
2. Các nhãn của $\hat A$ là $a_0 = 1$ và $a_j = \theta_j$ với $j \ge 1$.
3. Số Coxeter của $\hat A$ là $h = 1 + \operatorname{ht} \theta$. Nó bằng số Coxeter của hệ nghiệm kiểu $X$.
:::

::: proof
Viết $c_j = \sum_k a_{jk} \theta_k$, tức là $c = A\theta$. Vì $(\theta, \alpha_j) = \frac{1}{2} (\alpha_j, \alpha_j) c_j$, ta được

$$ (\theta, \theta) = \sum_j \theta_j (\theta, \alpha_j) = \frac{1}{2} \sum_j \theta_j (\alpha_j, \alpha_j) c_j , \qquad \hat a_{0j} = -\frac{(\alpha_j, \alpha_j) \, c_j}{(\theta, \theta)} . $$

Các hệ số của $\theta$ nằm trong bảng của A9 sau @prop:dynk-highest, theo cách đánh số của chúng ta. Chúng ta tính $c = A\theta$ từ chúng.

| $X$ | $\theta$ | $c = A\theta$ |
| --- | --- | --- |
| $A_1$ | $1$ | $2$ |
| $A_\ell$, $\ell \ge 2$ | $1, 1, \dots, 1$ | $1, 0, \dots, 0, 1$ |
| $B_\ell$, $\ell \ge 3$ | $1, 2, \dots, 2$ | $0, 1, 0, \dots, 0$ |
| $C_\ell$, $\ell \ge 2$ | $2, \dots, 2, 1$ | $2, 0, \dots, 0$ |
| $D_\ell$ | $1, 2, \dots, 2, 1, 1$ | $0, 1, 0, \dots, 0$ |
| $E_6$ | $1, 2, 2, 3, 2, 1$ | $0, 1, 0, 0, 0, 0$ |
| $E_7$ | $2, 2, 3, 4, 3, 2, 1$ | $1, 0, \dots, 0$ |
| $E_8$ | $2, 3, 4, 6, 5, 4, 3, 2$ | $0, \dots, 0, 1$ |
| $F_4$ | $2, 3, 4, 2$ | $1, 0, 0, 0$ |
| $G_2$ | $3, 2$ | $0, 1$ |

Ở đây $C_2$ nghĩa là $B_2$ với hai đỉnh đổi chỗ cho nhau.

Vậy đỉnh $0$ được nối với các đỉnh $j$ có $c_j \ne 0$, và chỉ với các đỉnh ấy.

- Với $A_1$, $(\theta, \theta) = (\alpha_1, \alpha_1)$ và $\hat a_{01} = \hat a_{10} = -2$, nên $\hat A = P_2$.
- Với $A_\ell$ khi $\ell \ge 2$, mọi nghiệm có cùng độ dài, $(\theta, \theta) = (\alpha_1, \alpha_1)$, và đỉnh $0$ được nối với $1$ và với $\ell$ bằng các cạnh đơn.
- Với $C_\ell$, chỉ có $c_1 = 2$ khác $0$, và $\theta_1 = 2$. Vậy $(\theta, \theta) = 2 (\alpha_1, \alpha_1)$, $\hat a_{10} = -2$ và $\hat a_{01} = -1$: một cạnh kép với mũi tên ở $1$.
- Trong các hàng khác, đúng một $c_j$ khác $0$, với $c_j = 1$ và $\theta_j = 2$. Vậy $(\theta, \theta) = (\alpha_j, \alpha_j)$ và $\hat a_{0j} = \hat a_{j0} = -1$.

Hãy so sánh với @sec:gcmx-classification. Trong $B_\ell$ và $D_\ell$, đỉnh $0$ được nối với $2$; trong $C_\ell$, cả hai mũi tên hướng vào trong; trong $F_4$ và $G_2$, đỉnh $0$ được nối với đầu mút có nghiệm dài. Trong $E_6$, $E_7$ và $E_8$, đỉnh $0$ được nối với đầu mút của một nhánh, và các nhánh trở thành $3, 3, 3$, rồi $2, 4, 4$, rồi $2, 3, 6$. Điều này chứng minh phần 1.

Với phần 2, hàng $j \ge 1$ của $\hat A (1, \theta_1, \dots, \theta_\ell)$ là $\hat a_{j0} + c_j = 0$. Hàng $0$ là $2 - 2(\theta, \sum_j \theta_j \alpha_j)/(\theta, \theta) = 0$. Vectơ có các tọa độ nguyên và $a_0 = 1$, nên các tọa độ của nó có ước chung lớn nhất $1$.

Với phần 3, $h = 1 + \sum_j \theta_j = 1 + \operatorname{ht} \theta$. Các chiều cao trong bảng của A9 là $\ell$, $2\ell - 1$, $2\ell - 1$, $2\ell - 3$, $11$, $17$, $29$, $11$ và $5$. Cộng thêm $1$, ta được các số Coxeter của @prop:wgrp-coxeter-table.
:::

Hàm `Untwisted` trong các chương trình của chúng ta dựng $\hat A$ theo @eq:gcmx-extend, với các tích vô hướng lấy từ phép đối xứng hóa của @sec:gcmx-symmetrizable.

## Bảng các nhãn

Bảng liệt kê các nhãn và các đối nhãn theo thứ tự các đỉnh $0, 1, \dots, \ell$, với cách đánh số của @sec:gcmx-classification. Với các họ, dấu ba chấm thay cho các số bằng những số đứng cạnh nó. Các đối nhãn của $A$ là các nhãn của $A^T$, nên @eq:gcmx-transposes ghép các hàng thành cặp.

| Kiểu | các nhãn | các đối nhãn | $h$ | $h^\vee$ |
| --- | --- | --- | --- | --- |
| $A_\ell^{(1)}$ | $1, 1, \dots, 1$ | $1, 1, \dots, 1$ | $\ell + 1$ | $\ell + 1$ |
| $B_\ell^{(1)}$ | $1, 1, 2, \dots, 2$ | $1, 1, 2, \dots, 2, 1$ | $2\ell$ | $2\ell - 1$ |
| $C_\ell^{(1)}$ | $1, 2, \dots, 2, 1$ | $1, 1, \dots, 1$ | $2\ell$ | $\ell + 1$ |
| $D_\ell^{(1)}$ | $1, 1, 2, \dots, 2, 1, 1$ | như các nhãn | $2\ell - 2$ | $2\ell - 2$ |
| $E_6^{(1)}$ | $1, 1, 2, 2, 3, 2, 1$ | như các nhãn | $12$ | $12$ |
| $E_7^{(1)}$ | $1, 2, 2, 3, 4, 3, 2, 1$ | như các nhãn | $18$ | $18$ |
| $E_8^{(1)}$ | $1, 2, 3, 4, 6, 5, 4, 3, 2$ | như các nhãn | $30$ | $30$ |
| $F_4^{(1)}$ | $1, 2, 3, 4, 2$ | $1, 2, 3, 2, 1$ | $12$ | $9$ |
| $G_2^{(1)}$ | $1, 3, 2$ | $1, 1, 2$ | $6$ | $4$ |
| $A_2^{(2)}$ | $2, 1$ | $1, 2$ | $3$ | $3$ |
| $A_{2\ell}^{(2)}$ | $2, \dots, 2, 1$ | $1, 2, \dots, 2$ | $2\ell + 1$ | $2\ell + 1$ |
| $A_{2\ell-1}^{(2)}$ | $1, 1, 2, \dots, 2, 1$ | $1, 1, 2, \dots, 2$ | $2\ell - 1$ | $2\ell$ |
| $D_{\ell+1}^{(2)}$ | $1, 1, \dots, 1$ | $1, 2, \dots, 2, 1$ | $\ell + 1$ | $2\ell$ |
| $E_6^{(2)}$ | $1, 2, 3, 2, 1$ | $1, 2, 3, 4, 2$ | $9$ | $12$ |
| $D_4^{(3)}$ | $1, 2, 1$ | $1, 2, 3$ | $4$ | $6$ |

Trong mỗi hàng $a_0^\vee = 1$, và $a_0 = 1$ trừ $A_2^{(2)}$ và $A_{2\ell}^{(2)}$, ở đó $a_0 = 2$. `TestMarks` tính hạt nhân của mọi sơ đồ của các danh sách có nhiều nhất $9$ đỉnh và so sánh chúng với bảng.

```go file=examples/A20/cartan/cartan.go region=marks
marks, ok1 := Kernel(a)
comarks, ok2 := Kernel(Transpose(a))
```

::: example ex:gcmx-e8-marks (Các nhãn của $E_8^{(1)}$ theo quy tắc điều hòa)
Trong $E_8^{(1)}$, đỉnh $0$ là đầu mút của nhánh dài $0, 8, 7, 6, 5, 4$; nhánh $4, 3, 1$ và đỉnh $2$ gặp nó tại $4$. Bắt đầu với $a_0 = 1$ và áp dụng @eq:gcmx-harmonic dọc theo nhánh. Tại $0$: $2 \cdot 1 = a_8$, nên $a_8 = 2$. Tại $8$: $4 = 1 + a_7$, nên $a_7 = 3$. Tương tự $a_6 = 4$, $a_5 = 5$ và $a_4 = 6$. Tại lá $2$: $2a_2 = a_4 = 6$, nên $a_2 = 3$. Tại $4$: $12 = a_5 + a_3 + a_2 = 5 + a_3 + 3$, nên $a_3 = 4$. Tại $3$: $8 = a_4 + a_1 = 6 + a_1$, nên $a_1 = 2$. Quy tắc tại $1$, $2 \cdot 2 = a_3$, kiểm tra lại kết quả. Vậy $h = 30$, và $a_1, \dots, a_8$ là các hệ số của nghiệm cao nhất của $E_8$, đúng như @prop:gcmx-highest-root nói.
:::

::: check chk:gcmx-marks

1. Tính các nhãn và các đối nhãn của $C_2^{(1)} = \begin{pmatrix} 2 & -1 & 0 \\ -2 & 2 & -2 \\ 0 & -1 & 2 \end{pmatrix}$, cùng với $h$ và $h^\vee$.
2. Dùng @eq:gcmx-extend để dựng $\hat A$ từ $G_2 = \begin{pmatrix} 2 & -3 \\ -1 & 2 \end{pmatrix}$ và $\theta = 3\alpha_1 + 2\alpha_2$.
3. Kiểm tra rằng $h^\vee$ là tổng các nhãn của $A^T$ trong các hàng $B_\ell^{(1)}$ và $A_{2\ell-1}^{(2)}$ của bảng.
:::
