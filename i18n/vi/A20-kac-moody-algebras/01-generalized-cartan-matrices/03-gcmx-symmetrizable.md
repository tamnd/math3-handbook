---
title: "Ma trận đối xứng hóa được"
source: content/A20-kac-moody-algebras/01-generalized-cartan-matrices/03-gcmx-symmetrizable.md
source_hash: "856f642b"
translator: agent
reviewed_by: ""
---

Ma trận Cartan của một hệ nghiệm không đối xứng khi có hai độ dài nghiệm, nhưng nó là một ma trận đối xứng với các hàng được nhân với các hệ số. Mục này hỏi những ma trận Cartan suy rộng nào có tính chất đó, và trả lời bằng một phép thử trên các chu trình của sơ đồ.

::: definition def:gcmx-symmetrizable (Ma trận đối xứng hóa được) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Một ma trận Cartan suy rộng $A$ là **đối xứng hóa được** nếu $A = DB$ với $D = \operatorname{diag}(d_1, \dots, d_n)$ trong đó các $d_i$ là các số hữu tỉ dương, và với $B$ là một ma trận [[symmetric-matrix|đối xứng]].
:::

Phương trình $A = DB$ nói rằng $a_{ij} = d_i b_{ij}$. Vậy $B = D^{-1} A$ được xác định bởi $D$, và nó đối xứng khi và chỉ khi

$$ a_{ij} d_j = a_{ji} d_i \quad \text{với mọi } i, j . $$ {#eq:gcmx-sym}

Với một hệ nghiệm, @eq:gcmx-entry cho $a_{ij} = d_i b_{ij}$ với $d_i = 2/(\alpha_i, \alpha_i)$ và $b_{ij} = (\alpha_i, \alpha_j)$. Vậy ma trận Cartan của một hệ nghiệm đối xứng hóa được, và $B$ là ma trận các tích vô hướng của các nghiệm đơn.

::: example ex:gcmx-g2 (Ma trận $D$ của $G_2$)
Ma trận kiểu $G_2$ của chúng ta là $A = \begin{pmatrix} 2 & -3 \\ -1 & 2 \end{pmatrix}$, với $\alpha_1$ ngắn. @eq:gcmx-sym với $i = 1$, $j = 2$ là $-3 d_2 = -d_1$. Với $d_1 = 1$ ta được $d_2 = \frac{1}{3}$ và

$$ D = \begin{pmatrix} 1 & 0 \\ 0 & \frac{1}{3} \end{pmatrix}, \qquad B = D^{-1} A = \begin{pmatrix} 2 & -3 \\ -3 & 6 \end{pmatrix} . $$

Vậy $(\alpha_1, \alpha_1) = 2$, $(\alpha_2, \alpha_2) = 6$ và $(\alpha_1, \alpha_2) = -3$: bình phương độ dài của nghiệm dài gấp ba lần bình phương độ dài của nghiệm ngắn. Định thức của $B$ là $3 > 0$ và $b_{11} > 0$, nên $B$ [[positive-definite|xác định dương]].
:::

Định nghĩa đòi hỏi các $d_i$ dương. Một ma trận chéo $D$ với các phần tử trên đường chéo khác $0$ và có dấu tùy ý và một ma trận đối xứng $B$ với $A = DB$ cho các số dương như vậy. Thật vậy, với hai đỉnh được nối, @eq:gcmx-sym cho $d_j / d_i = a_{ji} / a_{ij} > 0$, nên $d_i$ có cùng dấu trên mỗi thành phần liên thông của sơ đồ. Hãy đổi dấu của $D$ và của các hàng của $B$ trên mỗi thành phần mà ở đó nó âm. Các hàng và các cột của $B$ đổi dấu cùng nhau, vì $b_{ij} = 0$ khi $i$ và $j$ thuộc hai thành phần khác nhau. Tương tự, các $d_i$ thực cho các $d_i$ hữu tỉ, theo chứng minh dưới đây.

## Phép thử chu trình

Một *chu trình* của sơ đồ là một danh sách $i_1, i_2, \dots, i_k$ gồm $k \ge 3$ đỉnh khác nhau, trong đó $i_t$ và $i_{t+1}$ được nối với mỗi $t$, và $i_k$ và $i_1$ được nối. @fig:gcmx-cycles cho thấy hai chu trình có độ dài $3$.

::: proposition prop:gcmx-cycles (Phép thử chu trình) {lean="none: planned for Math3/A20/Ch01Cartan.lean, which is not written yet"}
Một ma trận Cartan suy rộng $A$ đối xứng hóa được khi và chỉ khi, với mỗi chu trình $i_1, \dots, i_k$ của sơ đồ của nó,

$$ a_{i_1 i_2} a_{i_2 i_3} \cdots a_{i_{k-1} i_k} a_{i_k i_1} = a_{i_2 i_1} a_{i_3 i_2} \cdots a_{i_k i_{k-1}} a_{i_1 i_k} . $$ {#eq:gcmx-cycle}

Nếu $A$ đối xứng hóa được và không phân tích được, thì $D$ là duy nhất sai khác một thừa số dương.
:::

::: proof
Kế hoạch: các tích dọc theo một chu trình làm triệt tiêu các $d_i$; ngược lại, chúng ta dựng $D$ dọc theo một cây và dùng các chu trình cho các cạnh còn lại.

Giả sử $A = DB$. Khi đó $a_{ij} = d_i b_{ij}$ và $a_{ji} = d_j b_{ij}$. Vế trái của @eq:gcmx-cycle là $d_{i_1} \cdots d_{i_k}$ nhân với tích của các $b_{i_t i_{t+1}}$. Vế phải là cùng tích ấy của các $d$ nhân với cùng các phần tử của $B$, vì $B$ đối xứng. Vậy hai vế bằng nhau.

Ngược lại, giả sử @eq:gcmx-cycle đúng với mỗi chu trình. Chúng ta có thể xét riêng từng thành phần liên thông của sơ đồ, nên cho sơ đồ liên thông. Chọn một cây khung $T$ của sơ đồ và một đỉnh $r$, và đặt $d_r = 1$. Mỗi đỉnh $j$ khác có đúng một đỉnh kề $i$ trong $T$ nằm trên đường đi từ $j$ đến $r$. Đặt $d_j = d_i a_{ji} / a_{ij}$, đi từ $r$ ra ngoài dọc theo $T$. Mỗi $d_j$ là một số hữu tỉ dương, và @eq:gcmx-sym đúng với các cạnh của $T$. Nó đúng khi $a_{ij} = 0$, vì khi đó $a_{ji} = 0$. Vậy hãy lấy một cạnh $\{i, j\}$ của sơ đồ nằm ngoài $T$.

Cho $j = j_0, j_1, \dots, j_m = i$ là đường đi từ $j$ đến $i$ trong $T$. Nó có $m \ge 2$, vì $\{i, j\}$ không thuộc $T$, nên $j_0, \dots, j_m$ là một chu trình. Dọc theo đường đi, $d_{j_{t+1}} / d_{j_t} = a_{j_{t+1} j_t} / a_{j_t j_{t+1}}$, và do đó

$$ \frac{d_i}{d_j} = \frac{a_{j_1 j_0} a_{j_2 j_1} \cdots a_{j_m j_{m-1}}}{a_{j_0 j_1} a_{j_1 j_2} \cdots a_{j_{m-1} j_m}} = \frac{a_{j_m j_0}}{a_{j_0 j_m}} = \frac{a_{ij}}{a_{ji}} . $$

Bước ở giữa là @eq:gcmx-cycle cho chu trình này. Vậy $a_{ji} d_i = a_{ij} d_j$, đó là @eq:gcmx-sym. Vậy $B = D^{-1} A$ đối xứng.

Về tính duy nhất, cho $d$ và $d'$ đều thỏa mãn @eq:gcmx-sym. Với hai đỉnh được nối $i, j$ ta có $d_j / d_i = a_{ji} / a_{ij} = d'_j / d'_i$, nên $d'_j / d_j = d'_i / d_i$. Sơ đồ liên thông, nên $d'_i / d_i$ là cùng một số với mọi $i$.
:::

Một sơ đồ không có chu trình thỏa mãn phép thử mà không cần kiểm tra gì. Vậy mọi ma trận mà sơ đồ của nó là một cây hoặc một hợp của các cây đều đối xứng hóa được, và chứng minh trên cho cách tính $D$ dọc theo cây. Một chương trình thử điều kiện này không cần liệt kê các chu trình. `Symmetrize` trong gói `examples/A20/cartan` đi theo chứng minh: nó đặt $d_j$ dọc theo một cây tìm kiếm theo chiều rộng rồi thử @eq:gcmx-sym với mọi cặp.

```go file=examples/A20/cartan/cartan.go region=symmetrize
for s := range n {
    if d[s] != nil {
        continue
    }
    d[s] = big.NewRat(1, 1)
    queue := []int{s}
    for len(queue) > 0 {
        i := queue[0]
        queue = queue[1:]
        for j := range n {
            if j != i && a[i][j] != 0 && d[j] == nil {
                d[j] = new(big.Rat).Mul(d[i], big.NewRat(int64(a[j][i]), int64(a[i][j])))
                queue = append(queue, j)
            }
        }
    }
}
for i := range n {
    for j := range n {
        l := new(big.Rat).Mul(big.NewRat(int64(a[i][j]), 1), d[j])
        r := new(big.Rat).Mul(big.NewRat(int64(a[j][i]), 1), d[i])
        if l.Cmp(r) != 0 {
            return nil, false
        }
    }
}
```

::: example ex:gcmx-not-symmetrizable (Một chu trình không đối xứng hóa được)
Cho

$$ A = \begin{pmatrix} 2 & -2 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{pmatrix} . $$

Sơ đồ của nó là một tam giác. Tích dọc theo $1, 2, 3$ là $a_{12} a_{23} a_{31} = (-2)(-1)(-1) = -2$, và tích theo chiều kia là $a_{21} a_{32} a_{13} = (-1)(-1)(-1) = -1$. Vậy $A$ không đối xứng hóa được. Tính trực tiếp: @eq:gcmx-sym cho $d_1 = 2 d_2$ từ cạnh $\{1, 2\}$, $d_2 = d_3$ từ $\{2, 3\}$ và $d_3 = d_1$ từ $\{1, 3\}$, và các đẳng thức này buộc $d_1 = 2 d_1$. Nếu thay vào đó chúng ta đổi $a_{13}$ thành $-2$, thì hai tích là $-2$ và $-2$, và $D = \operatorname{diag}(2, 1, 1)$ thỏa mãn.
:::

::: figure fig:gcmx-cycles {fig=a20-gcmx-cycles width=0.85}
Hai tam giác. Trên cạnh từ $i$ đến $j$, phần tử $a_{ij}$ được viết sát đỉnh $i$. (a) Ma trận của @ex:gcmx-not-symmetrizable: các tích theo hai chiều là $-2$ và $-1$, nên nó không đối xứng hóa được. (b) Các tích là $-4$ và $-4$, và các số $d_i$ ở các đỉnh thỏa mãn @eq:gcmx-sym.
:::

Phép thử chu trình cho thấy ma trận đối xứng hóa được là phổ biến nhưng không phải ma trận nào cũng vậy. Mọi ma trận cỡ $2$ đều đối xứng hóa được, và mọi ma trận mà sơ đồ không có chu trình cũng vậy. Các trường hợp không đối xứng hóa được đầu tiên có cỡ $3$. Trong số 4864 ma trận không phân tích được cỡ $3$ với các phần tử ít nhất bằng $-4$, chương trình của chúng ta tìm được 1108 ma trận đối xứng hóa được. @thm:gcmx-form chỉ ra rằng mỗi ma trận kiểu hữu hạn hoặc kiểu afin đều đối xứng hóa được, nên mọi trường hợp không đối xứng hóa được đều có kiểu bất định.

::: check chk:gcmx-symmetrizable

1. Tìm $D$ và $B$ cho $A = \begin{pmatrix} 2 & -1 \\ -4 & 2 \end{pmatrix}$ với $d_1 = 1$.
2. Tìm $D$ cho ma trận kiểu $B_3$ của chúng ta trong @sec:gcmx-matrices, với $d_1 = 1$.
3. Với những số nguyên $a, b \ge 1$ nào thì ma trận với $a_{12} = -a$, $a_{21} = -1$, $a_{23} = a_{32} = -1$, $a_{31} = -1$, $a_{13} = -b$ đối xứng hóa được?
:::
