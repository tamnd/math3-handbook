---
title: "Ma trận Cartan"
source: content/A9-lie-algebras/09-dynkin-classification/02-dynk-cartan-matrix.md
source_hash: "473804b8"
translator: agent
reviewed_by: ""
---


Một cơ sở nghiệm có $n$ vectơ, và ta đặt các phép ghép cặp của chúng vào một ma trận vuông.

## Ma trận của một cơ sở nghiệm

::: definition def:dynk-cartan-matrix (Ma trận Cartan)
Cho $\alpha_1, \dots, \alpha_n$ là các phần tử của một cơ sở nghiệm $\Delta$ của $\Phi$, theo một thứ tự cố định. Theo định nghĩa, **ma trận Cartan** của cơ sở nghiệm này là ma trận $C = (c_{ij})$ với $c_{ij} = \langle\alpha_i, \alpha_j\rangle$.
:::

::: lean def:dynk-cartan-matrix
:::

Chỉ số thứ nhất là nghiệm ở vị trí tuyến tính. Chỉ số thứ hai là nghiệm mà ta chia cho bình phương độ dài của nó:
$$ c_{ij} = \frac{2(\alpha_i, \alpha_j)}{(\alpha_j, \alpha_j)}, \qquad s_{\alpha_j}(\alpha_i) = \alpha_i - c_{ij}\alpha_j . $$ {#eq:dynk-entry}
Đây là quy ước của Bourbaki và Humphreys. Một số sách dùng ma trận chuyển vị.

Một thứ tự khác của cơ sở nghiệm hoán vị các hàng và các cột của $C$ theo cùng một cách. Ta gọi việc này là một phép đánh số lại của $C$.

Các phần tử của ma trận trông như thế nào? Các phần tử trên đường chéo là $2$. Cho $i \neq j$. Theo @lem:rsys-obtuse, $(\alpha_i, \alpha_j) \leq 0$, nên $c_{ij}$ và $c_{ji}$ là $\leq 0$, và hoặc cả hai là $0$ hoặc cả hai khác không. Theo @prop:rsys-pairs tích $c_{ij}c_{ji}$ là $0$, $1$, $2$ hoặc $3$. Vậy một cặp $(c_{ij}, c_{ji})$ gồm các phần tử khác $0$ là $(-1, -1)$, hoặc nó là $(-1, -m)$ hoặc $(-m, -1)$ với $m \in \{2, 3\}$.

::: example ex:dynk-rank-two-matrices (Hạng 2)
Với $A_1 \times A_1$ cả hai phần tử ngoài đường chéo là $0$, và với $A_2$ chúng là $-1$. Cơ sở nghiệm $\alpha_1 = \varepsilon_1 - \varepsilon_2$, $\alpha_2 = \varepsilon_2$ của $B_2$ có $(\alpha_1, \alpha_2) = -1$. Vậy $c_{12} = -2/1 = -2$ và $c_{21} = -2/2 = -1$. Với $G_2$ ta lấy $\alpha_1$ và $\alpha_2$ từ @ex:rsys-g2-coordinates. Các ma trận của $B_2$ và $G_2$ là
$$ \begin{pmatrix} 2 & -2 \\ -1 & 2 \end{pmatrix}, \qquad \begin{pmatrix} 2 & -1 \\ -3 & 2 \end{pmatrix} . $$
Trong $B_2$ nghiệm thứ hai ngắn, và trong $G_2$ là nghiệm thứ nhất. Trong cả hai trường hợp phần tử nhỏ hơn $-1$ đứng ở cột của nghiệm ngắn, vì ta chia cho bình phương độ dài của nghiệm này.
:::

@fig:dynk-cartan-g2 cho thấy ma trận của $G_2$ bên cạnh sơ đồ và hai nghiệm đơn của nó.

::: figure fig:dynk-cartan-g2 {fig=a9-dynk-cartan-g2 width=1}
Ma trận Cartan của $G_2$ (a), sơ đồ của nó (b) và hệ nghiệm của nó (c), với các nghiệm đơn $\alpha_1$ (ngắn) và $\alpha_2$ (dài). Phần tử $-3$ nói rằng phép phản xạ của $\alpha_1$ chuyển $\alpha_2$ đến $\alpha_2 + 3\alpha_1$, dọc theo đường nét đứt.
:::

::: example ex:dynk-classical-matrices (Các kiểu cổ điển)
Với các cơ sở nghiệm của @prop:rsys-classical, hai nghiệm kề nhau trong xích $\varepsilon_1 - \varepsilon_2, \varepsilon_2 - \varepsilon_3, \dots$ có tích trong $-1$ và độ dài $\sqrt2$, nên các phần tử tương ứng là $-1$. Hai nghiệm của xích không kề nhau thì trực giao. Điều này cho $A_n$. Trong các kiểu khác nghiệm cuối cùng $\alpha_n$ khác đi.

- Trong $B_n$, $\alpha_n = \varepsilon_n$ có $(\alpha_{n-1}, \alpha_n) = -1$ và $(\alpha_n, \alpha_n) = 1$. Vậy $c_{n-1,n} = -2$ và $c_{n,n-1} = -1$.
- Trong $C_n$, $\alpha_n = 2\varepsilon_n$ có $(\alpha_{n-1}, \alpha_n) = -2$ và $(\alpha_n, \alpha_n) = 4$. Vậy $c_{n-1,n} = -1$ và $c_{n,n-1} = -2$.
- Trong $D_n$ với $n \geq 3$, $\alpha_n = \varepsilon_{n-1} + \varepsilon_n$ trực giao với $\alpha_{n-1}$ và có tích trong $-1$ với $\alpha_{n-2}$. Vậy $c_{n-2,n} = c_{n,n-2} = -1$.

Đây chính là các số nguyên mà quy tắc của Mục 9.1 đọc ra từ bốn sơ đồ đầu tiên của @fig:dynk-opening.
:::

Một chương trình tính ma trận từ các vectơ bằng phân số chính xác.

::: algorithm alg:dynk-cartan (Ma trận Cartan và sơ đồ của một cơ sở nghiệm)
Đầu vào: một cơ sở nghiệm $\alpha_1, \dots, \alpha_n$. Đầu ra: ma trận $C$ và danh sách các cạnh của sơ đồ.

1. Với mọi $i$ và $j$ tính $c_{ij} = 2(\alpha_i, \alpha_j)/(\alpha_j, \alpha_j)$.
2. Với mỗi cặp $i < j$ có $c_{ij} \neq 0$ ghi lại $c_{ij}c_{ji}$ nét giữa $i$ và $j$. Nếu $c_{ij} < -1$, ghi lại một mũi tên từ $i$ đến $j$. Nếu $c_{ji} < -1$, ghi lại một mũi tên từ $j$ đến $i$.
:::

```go file=examples/A9/dynkin/dynkin.go region=cartan
for i := range base {
    c[i] = make([]int, n)
    for j := range base {
        c[i][j] = int(rootsys.Pairing(base[i], base[j]).Num().Int64())
    }
}
```

## Ma trận xác định hệ nghiệm

Ma trận Cartan chỉ chứa $n^2$ số nguyên. Trong @ex:rsys-g2-positive hai số trong đó đã đủ để tìm mọi nghiệm của $G_2$. Điều này đúng một cách tổng quát.

::: theorem thm:dynk-cartan-determines (Ma trận Cartan xác định hệ nghiệm)
Cho $\alpha_1, \dots, \alpha_n$ là một cơ sở nghiệm của $\Phi$ trong $E$, và cho $\alpha'_1, \dots, \alpha'_n$ là một cơ sở nghiệm của một hệ nghiệm $\Phi'$ trong $E'$. Giả sử hai ma trận Cartan bằng nhau. Khi đó ánh xạ tuyến tính $f \colon E \to E'$ với $f(\alpha_i) = \alpha'_i$ cho mọi $i$ là một đẳng cấu từ $\Phi$ đến $\Phi'$.
:::

::: proof
Theo (B1), $f$ là một đẳng cấu tuyến tính. Cho $(c_{ij})$ là ma trận Cartan chung.

*Các nghiệm dương.* Ta chứng minh bằng quy nạp theo $h \geq 1$: với các số nguyên $k_i \geq 0$ có $\sum k_i = h$, vectơ $\sum k_i\alpha_i$ là nghiệm khi và chỉ khi $\sum k_i\alpha'_i$ là nghiệm. Với $h = 1$ cả hai là nghiệm đơn. Giả sử khẳng định đúng với mọi tổng không vượt quá $h$.

Cho $\beta = \sum k_j\alpha_j$ là một nghiệm có chiều cao $h$. Theo giả thiết quy nạp $f(\beta)$ là một nghiệm. Cố định $i$. Ta khẳng định rằng $\beta + \alpha_i \in \Phi$ khi và chỉ khi $f(\beta) + \alpha'_i \in \Phi'$. Nếu $\beta = \alpha_i$, cả hai đều sai theo (R2). Nếu không, cho $r$ và $q$ là hai số của dây của $\beta$ dọc theo $\alpha_i$. Vì $\beta$ không là bội của $\alpha_i$, nó có một hệ số dương tại một nghiệm đơn khác. Vậy $\beta - j\alpha_i$ với $j \geq 1$ chỉ có thể là nghiệm nếu nó dương, và khi đó chiều cao của nó nhỏ hơn $h$. Theo giả thiết quy nạp $\beta - j\alpha_i$ là nghiệm khi và chỉ khi $f(\beta) - j\alpha'_i$ là nghiệm. Vậy $r$ cũng là số tương ứng của dây của $f(\beta)$ dọc theo $\alpha'_i$. Ngoài ra
$$ \langle\beta, \alpha_i\rangle = \sum_j k_jc_{ji} = \langle f(\beta), \alpha'_i\rangle . $$
Theo @prop:rsys-strings, $q = r - \langle\beta, \alpha_i\rangle$ là cùng một số cho cả hai dây. Vectơ $\beta + \alpha_i$ là nghiệm khi và chỉ khi $q \geq 1$, và điều này chứng minh khẳng định.

Theo phần 2 của @prop:rsys-add-simple, mọi nghiệm dương có chiều cao $h + 1$ là $\beta + \alpha_i$ với một nghiệm $\beta$ có chiều cao $h$ và một $i$ nào đó, và điều tương tự đúng trong $\Phi'$. Vậy mệnh đề đúng với $h + 1$.

*Mọi nghiệm và các phép ghép cặp của chúng.* Phép quy nạp chứng tỏ rằng $f$ đưa tập các nghiệm dương của $\Phi$ lên toàn bộ tập các nghiệm dương của $\Phi'$. Cùng với các nghiệm đối ta được $f(\Phi) = \Phi'$. Cho $\alpha, \beta \in \Phi$. Nếu $\beta = \pm\alpha$, thì $\langle\beta, \alpha\rangle = \pm2 = \langle f(\beta), f(\alpha)\rangle$. Nếu không thì $\langle\beta, \alpha\rangle = r - q$ theo @prop:rsys-strings. Vì $f(\beta + i\alpha) = f(\beta) + if(\alpha)$ và $f(\Phi) = \Phi'$, hai dây có cùng $r$ và cùng $q$. Vậy các phép ghép cặp khớp nhau.
:::

::: lean thm:dynk-cartan-determines
:::

Chứng minh này cũng là một phương pháp: nó tìm mọi nghiệm dương từ ma trận, hết chiều cao này đến chiều cao khác. Chiều ngược lại dễ. Một đẳng cấu $f$ gửi một cơ sở nghiệm đến một cơ sở nghiệm có cùng ma trận Cartan, vì nó giữ nguyên các phép ghép cặp.

## Định thức

Những ma trận số nguyên nào là ma trận Cartan? Mệnh đề tiếp theo cho một điều kiện mà máy tính có thể kiểm tra. Một định thức con chính của một ma trận là định thức còn lại khi ta xóa một số hàng, có thể không hàng nào, và các cột có cùng số thứ tự.

::: proposition prop:dynk-det (Định thức của các ma trận Cartan) {lean="none: thư viện này chỉ có định thức dương và các giá trị của các kiểu ngoại lệ, chưa có các định thức con chính và các giá trị của các kiểu A đến D"}
1. Mọi định thức con chính của một ma trận Cartan đều dương. Nói riêng, $\det C > 0$.
2. Các ma trận của chín sơ đồ có các định thức sau.

| Kiểu | $A_n$ | $B_n$ | $C_n$ | $D_n$ | $E_6$ | $E_7$ | $E_8$ | $F_4$ | $G_2$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Định thức | $n + 1$ | $2$ | $2$ | $4$ | $3$ | $2$ | $1$ | $1$ | $1$ |
:::

::: proof
1. Cho $S$ là một tập chỉ số, và cho $G_S$ là ma trận với các phần tử $(\alpha_i, \alpha_j)$, trong đó $i, j \in S$. Nó xác định dương, vì $\sum x_ix_j(\alpha_i, \alpha_j)$ là bình phương độ dài của $\sum x_i\alpha_i$. Vậy $\det G_S > 0$. Phần của $C$ với các hàng và các cột trong $S$ thu được từ $G_S$ khi ta nhân mỗi cột $j$ với $2/(\alpha_j, \alpha_j) > 0$. Vậy định thức của nó dương.

2. Cho $v$ là một đỉnh chỉ được nối với một đỉnh $w$. Ta viết $C - v$ cho ma trận bỏ đi hàng và cột của $v$. Ta khai triển $\det C$ theo hàng của $v$ rồi theo cột của $v$, và được
$$ \det C = 2\det(C - v) - c_{vw}c_{wv}\det(C - v - w) . $$ {#eq:dynk-leaf}
Ma trận rỗng có định thức $1$.

Với $A_n$ các số $a_n = \det C$ thỏa mãn $a_0 = 1$, $a_1 = 2$ và $a_n = 2a_{n-1} - a_{n-2}$, nên $a_n = n + 1$. Với $B_n$ và $C_n$ ta bỏ đỉnh cuối cùng. Phần còn lại là $A_{n-1}$, và $2n - 2(n - 1) = 2$. Với $D_n$ ta bỏ đỉnh $n$, đỉnh này được nối với $n - 2$. Phần còn lại là $A_{n-1}$. Nếu bỏ cả $n - 2$, phần còn lại là $A_{n-3}$ và đỉnh đơn độc $n - 1$. Ta được $2n - (n - 2) \cdot 2 = 4$.

Với các kiểu E ta bỏ đỉnh cuối cùng rồi đỉnh đứng trước nó. Các đỉnh $1, \dots, 5$ của $E_6$ tạo thành một sơ đồ $D_5$ với định thức $4$, và các đỉnh $1, \dots, 4$ tạo thành $A_4$ với định thức $5$. Vậy $E_6$ cho $2 \cdot 4 - 5 = 3$, $E_7$ cho $2 \cdot 3 - 4 = 2$, và $E_8$ cho $2 \cdot 2 - 3 = 1$. Với $F_4$ ta bỏ đỉnh $4$. Phần còn lại là $B_3$, và khi không có đỉnh $3$ thì nó là $A_2$. Vậy định thức là $2 \cdot 2 - 3 = 1$. Với $G_2$ nó là $4 - 3 = 1$.
:::

Bước từ $E_7$ đến $E_8$ cho thấy vì sao dãy dừng lại. Nếu ta gắn thêm một đỉnh vào nhánh dài của $E_8$, định thức là $2 \cdot 1 - 2 = 0$. Vậy ma trận này không phải là ma trận Cartan, và cùng phép truy hồi ấy cho các số âm sau đó.

::: pitfall pit:dynk-transpose
$C$ không đối xứng khi có hai độ dài, và ma trận chuyển vị thuộc về hệ nghiệm đối ngẫu. Ma trận chuyển vị của $B_n$ là ma trận của $C_n$, và đây là hai kiểu khác nhau với $n \geq 3$. Trước khi dùng một bảng hay một chương trình, hãy tìm hiểu xem chỉ số nào thuộc về vị trí tuyến tính.
:::

::: check chk:dynk-cartan-matrix
1. Tìm ma trận Cartan của cơ sở nghiệm $\varepsilon_1 - \varepsilon_2, \varepsilon_2 - \varepsilon_3, 2\varepsilon_3$ của $C_3$ và định thức của nó.
2. Cho $\langle\alpha_1, \alpha_2\rangle = -2$ và $\langle\alpha_2, \alpha_1\rangle = -1$. Tìm mọi nghiệm dương bằng phương pháp trong chứng minh của @thm:dynk-cartan-determines.
3. Ma trận với các hàng $(2, -1, -1)$, $(-1, 2, -1)$, $(-1, -1, 2)$ có thể là một ma trận Cartan không?
:::
