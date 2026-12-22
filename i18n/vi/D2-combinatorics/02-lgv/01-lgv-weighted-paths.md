---
title: Đường đi có trọng số trong một đồ thị
source: content/D2-combinatorics/02-lgv/01-lgv-weighted-paths.md
source_hash: "e012b15b"
translator: agent
reviewed_by: ""
---

D1 đã đếm các đường đi trên lưới giữa hai điểm bằng một hệ số nhị thức. Chương này đếm các họ đường đi, nhiều đường cùng lúc, với quy tắc là không có hai đường nào của họ chạm nhau. Bối cảnh là một đồ thị có hướng với các trọng số trên các cạnh, và các đường đi trên lưới là ví dụ chính. Mục này thiết lập đồ thị, trọng số của một đường đi và ma trận thu thập các tổng trọng số.

## Đồ thị có hướng không có chu trình

Một [đồ thị có hướng]{.idx} $G$ có một tập hữu hạn $V$ các đỉnh và một tập các cạnh, và mỗi cạnh đi từ một đỉnh $u$ tới một đỉnh $v$ khác nó. Ta cho phép nhiều nhất một cạnh từ $u$ tới $v$ và viết nó là $u \to v$. Một [đường đi có hướng]{.idx} từ $u$ tới $v$ là một dãy đỉnh $u = v_0, v_1, \dots, v_r = v$ với một cạnh $v_{i-1} \to v_i$ cho mỗi $i$. Độ dài của nó là $r$, và với mỗi đỉnh $u$ có một đường đi độ dài 0 từ $u$ tới $u$. Đồ thị là [không có chu trình]{.idx} nếu nó không có đường đi nào độ dài ít nhất 1 từ một đỉnh quay về chính nó.

Trong một đồ thị không có chu trình, một đường đi không bao giờ lặp lại một đỉnh, vì phần giữa hai lần ghé thăm sẽ là một đường đi từ đỉnh đó quay về chính nó. Vậy một đường đi có nhiều nhất $\lvert V \rvert$ đỉnh, và chỉ có hữu hạn đường đi. Một đồ thị không có chu trình cũng có một [thứ tự tôpô]{.idx}: một danh sách các đỉnh của nó trong đó mỗi cạnh đi từ một đỉnh đứng trước tới một đỉnh đứng sau. Để tìm một thứ tự như vậy, hãy để ý rằng có một đỉnh không có cạnh nào đi vào. Nếu không, ta có thể đi ngược theo các cạnh mãi mãi, và một đỉnh sẽ lặp lại. Đặt một đỉnh như vậy lên đầu, bỏ nó đi, và lặp lại.

Cho $R$ là một vành giao hoán, chẳng hạn $\mathbb{Z}$ hay một vành đa thức. Một hàm trọng số gán cho mỗi cạnh $u \to v$ một trọng số $w(u \to v) \in R$.

::: definition def:lgv-path-matrix (Ma trận đường đi)
Cho $G$ là một đồ thị có hướng hữu hạn không có chu trình với các trọng số trong một vành giao hoán $R$. [Trọng số]{.idx} $w(P)$ của một đường đi $P$ là tích các trọng số của các cạnh của nó, và một đường đi độ dài 0 có trọng số 1. Với các đỉnh $u$ và $v$, đặt
$$ m(u, v) = \sum_{P \colon u \to v} w(P) , $$
tổng lấy trên mọi đường đi từ $u$ tới $v$. Với các nguồn $a_1, \dots, a_k$ và các đích $b_1, \dots, b_k$, **ma trận đường đi** là ma trận $k \times k$ $M = \bigl( m(a_i, b_j) \bigr)_{i,j=1}^{k}$.
:::

::: lean def:lgv-path-matrix
:::

Khi mọi trọng số bằng 1, $m(u, v)$ là số đường đi từ $u$ tới $v$. Các trọng số là biến số ghi lại các bước mà một đường đi thực hiện, như trọng số của một tập có trọng đã làm trong Chương 1.

::: example
@fig:lgv-path-matrix cho thấy một đồ thị với các nguồn $a_1, a_2, a_3$, hai đỉnh trong $v_1, v_2$ và các đích $b_1, b_2, b_3$. Cạnh $a_2 \to v_1$ có trọng số 2, và mọi cạnh khác có trọng số 1. Từ $a_2$ tới $b_2$ có hai đường đi, qua $v_1$ với trọng số 2 và qua $v_2$ với trọng số 1, nên $m(a_2, b_2) = 3$. Từ $a_1$ tới $b_3$ không có đường đi nào, nên $m(a_1, b_3) = 0$. Toàn bộ ma trận đường đi được in trong hình, và định thức của nó là $2 \cdot 5 - 1 \cdot 4 + 0 = 6$.
:::

::: figure fig:lgv-path-matrix {fig=d2-lgv-path-matrix width=1.0}
Một đồ thị không có chu trình với ba nguồn và ba đích. Cạnh được tô màu có trọng số 2 và mọi cạnh khác có trọng số 1. Bên phải là ma trận đường đi $M = \bigl(m(a_i, b_j)\bigr)$.
:::

## Đường đi trên lưới

Ví dụ chính là lưới $\mathbb{Z}^2$, với một cạnh từ $(x, y)$ tới $(x + 1, y)$, gọi là một bước E, và một cạnh từ $(x, y)$ tới $(x, y + 1)$, gọi là một bước N. Một đường đi trong đồ thị này là một [[lattice-path|đường đi trên lưới]] như trong @def:lattice-path. Lưới là vô hạn, nhưng một đường đi từ $u$ tới $v$ nằm trong hình chữ nhật có các góc $u$ và $v$. Vậy với bất kỳ tập điểm hữu hạn nào, ta có thể làm việc trong một hình chữ nhật hữu hạn đủ lớn. Mỗi bước cộng thêm 1 vào $x + y$, nên đồ thị không có chu trình. Với mọi trọng số bằng 1, @eq:bin-paths-count cho ma trận đường đi:
$$ m\bigl((a, b), (c, d)\bigr) = \binom{(c - a) + (d - b)}{c - a} , $$ {#eq:lgv-lattice-count}
bằng 0 khi $c < a$ hay $d < b$. Trọng số $x$ trên mỗi bước E và $y$ trên mỗi bước N cho $x^{c-a} y^{d-b}$ nhân với số này, và các trọng số phụ thuộc vào vị trí của bước cho các phép đếm tinh hơn (@exr:lgv-small-matrices).

## Tính ma trận đường đi

Mỗi đường đi từ $a$ tới $v$ có độ dài ít nhất 1 kết thúc bằng một cạnh $u \to v$, và bỏ cạnh này đi ta còn một đường đi từ $a$ tới $u$. Vậy
$$ m(a, v) = \sum_{u \to v} m(a, u)\, w(u \to v) \qquad (v \ne a) , $$ {#eq:lgv-recurrence}
với $m(a, a) = 1$. Trong một thứ tự tôpô, mọi đỉnh $u$ có một cạnh $u \to v$ đều đứng trước $v$, nên một lượt duyệt qua các đỉnh theo thứ tự này tính được $m(a, v)$ với mọi $v$. Hàm `PathMatrix` trong `examples/D2/lgv` đánh số các đỉnh theo một thứ tự tôpô và chạy qua các cạnh đã sắp theo đỉnh đầu của chúng:

```go file=examples/D2/lgv/lgv.go region=path-matrix
f := make([]*big.Int, n) // f[v]: the sum of the weights of the paths from s to v
for v := range f {
    f[v] = new(big.Int)
}
f[s].SetInt64(1)
for _, e := range es { // all edges into e.From come earlier
    f[e.To].Add(f[e.To], new(big.Int).Mul(f[e.From], e.W))
}
```

Với mỗi nguồn, lượt duyệt mất thời gian tỉ lệ với số cạnh, nên toàn bộ ma trận cần $k$ lượt. Phép kiểm thử của nó dựng đồ thị của @fig:lgv-path-matrix và kiểm tra ma trận ở đó.

Mục 2 cho thấy định thức của ma trận đường đi đếm các họ đường đi. Với một ma trận nguyên, ta muốn tính định thức một cách chính xác. Phép khử Gauss trên các số hữu tỉ dùng được, nhưng các phân số lớn dần. [Phép khử không phân số]{.idx}, do Bareiss đưa ra, giữ mọi phần tử là số nguyên. Ở bước $k$ nó thay mỗi phần tử nằm dưới và bên phải phần tử trụ bằng một định thức $2 \times 2$ chia cho phần tử trụ trước đó. Phép chia luôn chính xác, vì mỗi phần tử mới là một định thức con của ma trận ban đầu [@bareiss1968].

::: algorithm alg:lgv-bareiss (Định thức bằng phép khử không phân số)
1. đầu vào: một ma trận $n \times n$ $A = (a_{ij})$ với các phần tử nguyên
2. $s \leftarrow 1$, $p \leftarrow 1$
3. với $k = 1, 2, \dots, n - 1$:
4. | nếu $a_{kk} = 0$: đổi chỗ hàng $k$ với một hàng sau đó $r$ có $a_{rk} \ne 0$ và đặt $s \leftarrow -s$; nếu không có hàng nào như vậy, trả về 0
5. | với $i, j = k + 1, \dots, n$: $a_{ij} \leftarrow (a_{ij} a_{kk} - a_{ik} a_{kj}) / p$
6. | $p \leftarrow a_{kk}$
7. trả về $s \, a_{nn}$
:::

```go file=examples/D2/lgv/lgv.go region=bareiss
sign, prev := 1, big.NewInt(1)
for k := 0; k < n-1; k++ {
    if a[k][k].Sign() == 0 { // find a row with a nonzero pivot
        p := k + 1
        for p < n && a[p][k].Sign() == 0 {
            p++
        }
        if p == n {
            return new(big.Int)
        }
        a[k], a[p] = a[p], a[k]
        sign = -sign
    }
    for i := k + 1; i < n; i++ {
        for j := k + 1; j < n; j++ {
            t := new(big.Int).Mul(a[i][j], a[k][k])
            t.Sub(t, new(big.Int).Mul(a[i][k], a[k][j]))
            a[i][j] = t.Quo(t, prev) // exact
        }
    }
    prev = a[k][k]
}
d := new(big.Int).Set(a[n-1][n-1])
if sign < 0 {
    d.Neg(d)
}
```

Thuật toán dùng $O(n^3)$ phép toán trên các số nguyên, và các số nguyên này chỉ lớn cỡ các định thức con của $A$. Phép kiểm thử so sánh `Det` với các định thức đã biết, kể cả những định thức cần đổi chỗ hàng.

::: check chk:lgv-weighted-paths
1. Trong @fig:lgv-path-matrix, liệt kê các đường đi từ $a_2$ tới $b_1$ và tìm $m(a_2, b_1)$.
2. Tìm ma trận đường đi của các nguồn $(0, 0), (1, 0)$ và các đích $(2, 2), (3, 2)$ trong lưới, và định thức của nó.
:::
