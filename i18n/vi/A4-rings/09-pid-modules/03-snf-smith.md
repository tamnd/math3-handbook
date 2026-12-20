---
title: Dạng chuẩn Smith
source: content/A4-rings/09-pid-modules/03-snf-smith.md
source_hash: "9423adb0"
translator: agent
reviewed_by: ""
---

## Dạng chuẩn

Cho $R$ là một miền iđêan chính. Nhắc lại rằng $a \mid b$ nghĩa là $b = ca$ với một $c \in R$ nào đó, rằng mọi phần tử đều chia hết $0$, và rằng $0$ chỉ chia hết $0$.

::: definition def:snf-smith-form (Dạng chuẩn Smith)
Một ma trận $D$ cỡ $n \times k$ trên $R$ có **dạng chuẩn Smith trên miền iđêan chính** khi $d_{ij} = 0$ với $i \neq j$ và các phần tử trên đường chéo $d_1 = d_{11}, \dots, d_m = d_{mm}$ của nó, với $m = \min(n, k)$, thỏa
$$ d_1 \mid d_2 \mid \dots \mid d_m . $$
:::

::: lean def:snf-smith-form
:::

Vì $0$ chỉ chia hết $0$, các phần tử bằng không trên đường chéo đứng cuối. Vậy $D = \operatorname{diag}(d_1, \dots, d_r, 0, \dots, 0)$ với $d_1, \dots, d_r$ khác không, và ta gọi $r$ là *hạng* của $D$. Mỗi $d_i$ có thể được thay bằng một phần tử liên kết $u_i d_i$, với $u_i$ khả nghịch, bằng cách nhân hàng $i$ với $u_i$. Trên $\mathbb{Z}$ ta làm cho các $d_i$ dương và được dạng của @def:fab-smith-form trong A3. Trên $F[x]$ ta làm cho chúng monic và được dạng của @def:rcf-smith-form trong A2.

## Bước Bézout

Trong một miền Euclid, A2 và A3 thay một phần tử bằng một số dư có cỡ nhỏ hơn. Trong một miền iđêan chính có thể không có phép chia có dư, nhưng có ước chung lớn nhất, và một ước chung lớn nhất là một tổ hợp của hai phần tử (@prop:ufd-pid-bezout). Một bước với một ma trận cỡ $2 \times 2$ đặt ước chung lớn nhất vào chỗ.

::: lemma lem:snf-bezout-step (Bước Bézout)
Cho $a, b \in R$, không đồng thời bằng $0$, và cho $g = sa + tb$ là một ước chung lớn nhất của $a$ và $b$, với $s, t \in R$. Khi đó
$$ U = \begin{pmatrix} s & t \\ -b/g & a/g \end{pmatrix} \quad \text{có} \quad \det U = 1 \quad \text{và} \quad U \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} g \\ 0 \end{pmatrix} . $$
:::

::: proof
Vì $g$ chia hết $a$ và $b$, các phần tử $a/g$ và $b/g$ nằm trong $R$. Khi đó $\det U = s \cdot a/g + t \cdot b/g = (sa + tb)/g = 1$. Phần tử thứ nhất của $U(a, b)$ là $sa + tb = g$, và phần tử thứ hai là $-ba/g + ab/g = 0$.
:::

::: lean lem:snf-bezout-step
:::

Để dùng $U$ trên các hàng $i$ và $j$ của một ma trận, lấy ma trận đơn vị và đặt các phần tử của $U$ vào các vị trí $(i, i)$, $(i, j)$, $(j, i)$ và $(j, j)$. Kết quả có định thức $1$, nên nó khả nghịch, và nhân với nó ở bên trái thay các hàng $i$ và $j$ bằng các tổ hợp $s \cdot \text{hàng } i + t \cdot \text{hàng } j$ và $-b/g \cdot \text{hàng } i + a/g \cdot \text{hàng } j$. Trên các cột, ta nhân ở bên phải với chuyển vị của $U$, ma trận này gửi hàng $(a \ \ b)$ đến $(g \ \ 0)$. @fig:snf-bezout-step cho thấy một bước Bézout trên $\mathbb{Z}$.

::: figure fig:snf-bezout-step {fig=a4-snf-bezout-step width=0.9}
Một bước Bézout trên $\mathbb{Z}$. Trái: ma trận $U$ có định thức $1$ gửi cột $(4, 6)$ đến $(2, 0)$, vì $2 = (-1) \cdot 4 + 1 \cdot 6$. Phải: trên trục số, các bội của $4$ và của $6$ được đánh dấu, và các tổ hợp $4s + 6t$ của chúng là các bội của $2$, iđêan $(4, 6) = (2)$.
:::

Ta cần một thước đo cỡ giảm đi khi ước chung lớn nhất thay thế một phần tử. Theo @thm:ufd-pid-ufd, $R$ là một miền phân tích duy nhất. Với $a \neq 0$, cho $\ell(a)$ là số nhân tử bất khả quy của $a$, tính cả bội, để $\ell(a) = 0$ khi và chỉ khi $a$ khả nghịch. Nếu $b \mid a$, thì $\ell(b) \leq \ell(a)$, với dấu bằng chỉ khi $b$ và $a$ liên kết. Trên $\mathbb{Z}$, $\ell(12) = 3$, vì $12 = 2 \cdot 2 \cdot 3$.

## Sự tồn tại

::: theorem thm:snf-smith (Dạng chuẩn Smith trên một miền iđêan chính)
Mọi ma trận $A$ cỡ $n \times k$ trên một miền iđêan chính $R$ đều tương đương với một ma trận có dạng chuẩn Smith. Các ma trận $P$ và $Q$ với $PAQ$ có dạng chuẩn Smith có thể chọn là tích của các ma trận sơ cấp và các ma trận của bước Bézout.
:::

::: proof
Ta quy nạp theo $n + k$. Nếu $A = 0$, nó có dạng chuẩn Smith. Nếu không, ta thay đổi $A$ bằng các bước sau, mỗi bước là một phép biến đổi sơ cấp hoặc một bước Bézout.

1. Đổi chỗ các hàng và các cột để đưa một phần tử khác không về vị trí $(1, 1)$. Gọi nó là góc $a$.
2. Nếu $a$ không chia hết một phần tử $a_{i1}$ nào đó của cột thứ nhất, làm một bước Bézout trên các hàng $1$ và $i$. Góc mới là một ước chung lớn nhất $g$ của $a$ và $a_{i1}$. Vì $a \nmid a_{i1}$, $g$ không liên kết với $a$, nên $\ell(g) < \ell(a)$. Làm tương tự với các cột cho một phần tử $a_{1j}$ của hàng thứ nhất. Lặp lại cho đến khi $a$ chia hết mọi phần tử của hàng thứ nhất và cột thứ nhất.
3. Trừ các bội của hàng $1$ khỏi các hàng khác, và các bội của cột $1$ khỏi các cột khác, để làm cho phần còn lại của cột thứ nhất và hàng thứ nhất bằng $0$.
4. Nếu $a$ không chia hết một phần tử $a_{ij}$ nào đó với $i, j \geq 2$, cộng hàng $i$ vào hàng $1$. Hàng thứ nhất lúc này chứa $a_{ij}$ ở vị trí $(1, j)$, và $a \nmid a_{ij}$. Quay lại bước 2.

Mỗi bước Bézout làm giảm $\ell$ của góc, và $\ell$ là một số nguyên không âm. Vậy chỉ có hữu hạn bước Bézout, và giữa hai bước như vậy chỉ có hữu hạn bước khác. Vậy quá trình kết thúc, với một ma trận
$$ \begin{pmatrix} a & 0 \\ 0 & A' \end{pmatrix} $$
trong đó $a \neq 0$ chia hết mọi phần tử của ma trận $A'$ cỡ $(n - 1) \times (k - 1)$. Theo giả thiết quy nạp, có $P'$ và $Q'$ khả nghịch với $P'A'Q'$ có dạng chuẩn Smith. Mỗi phần tử của $P'A'Q'$ là một tổ hợp các phần tử của $A'$ với hệ số trong $R$, nên nó là một bội của $a$. Vậy $\operatorname{diag}(a, P'A'Q')$ có dạng chuẩn Smith, và nó tương đương với $A$.
:::

Bước Bézout là công cụ mới duy nhất. Trong một miền Euclid nó không cần thiết: thuật toán Euclid chạy trên hai phần tử với các phép biến đổi loại 3 và các phép đổi chỗ, và nó kết thúc với ước chung lớn nhất ở một chỗ và $0$ ở chỗ kia. Trong một miền iđêan chính không phải miền Euclid, ta không biết cách tìm $s$ và $t$ bằng các phép chia, và chứng minh chỉ dùng sự kiện rằng chúng tồn tại. Định lý được Smith chứng minh lần đầu cho các ma trận nguyên [@smith1861], và được Frobenius chứng minh cho các ma trận nguyên và các ma trận đa thức [@frobenius1879].

## Ước chung lớn nhất của các định thức con

Một *định thức con cỡ $k \times k$* của một ma trận là định thức của ma trận có được khi giữ lại $k$ hàng và $k$ cột của nó. Cho $\Delta_k(A)$ là một ước chung lớn nhất của mọi định thức con cỡ $k \times k$ của $A$, và $\Delta_k(A) = 0$ khi tất cả chúng đều bằng $0$. Nó được xác định sai khác một nhân tử khả nghịch. Ta viết $a \sim b$ khi $a$ và $b$ liên kết.

::: proposition prop:snf-minors (Dạng chuẩn Smith từ các định thức con)
Cho $A$ là một ma trận cỡ $n \times k$ trên $R$.

1. Nếu $P$ và $Q$ khả nghịch, thì $\Delta_j(PAQ) \sim \Delta_j(A)$ với mỗi $j$.
2. Nếu $A$ tương đương với $D = \operatorname{diag}(d_1, \dots, d_r, 0, \dots, 0)$ có dạng chuẩn Smith với $d_1, \dots, d_r \neq 0$, thì $d_1 d_2 \cdots d_j \sim \Delta_j(A)$ với $j \leq r$, và $\Delta_j(A) = 0$ với $j > r$.

Vậy hạng $r$ và các phần tử trên đường chéo $d_1, \dots, d_r$, sai khác các phần tử khả nghịch, được xác định bởi $A$.
:::

::: proof
Phần 1. Mỗi hàng của $PA$ là một tổ hợp các hàng của $A$ với hệ số trong $R$. Lấy một định thức con cỡ $j \times j$ của $PA$, và viết mỗi hàng của nó thành một tổ hợp như vậy. Định thức tuyến tính theo từng hàng, nên định thức con là một tổ hợp của các định thức mà các hàng là các hàng của $A$, cắt bớt còn $j$ cột đã chọn. Mỗi định thức này bằng $0$ khi có một hàng lặp lại, và nếu không thì nó là một định thức con cỡ $j \times j$ của $A$ sai khác một dấu. Vậy $\Delta_j(A)$ chia hết mọi định thức con cỡ $j \times j$ của $PA$, và $\Delta_j(A) \mid \Delta_j(PA)$. Vì $A = P^{-1}(PA)$, cũng có $\Delta_j(PA) \mid \Delta_j(A)$, và hai phần tử này liên kết. Cùng lập luận với các cột cho $\Delta_j(AQ) \sim \Delta_j(A)$.

Phần 2. Theo phần 1, $\Delta_j(A) \sim \Delta_j(D)$. Một định thức con cỡ $j \times j$ của $D$ bằng $0$ trừ khi các hàng và các cột của nó có cùng các chỉ số $i_1 < \dots < i_j$, và khi đó nó bằng $d_{i_1} \cdots d_{i_j}$. Với $j > r$, một tích như vậy chứa một phần tử bằng không. Với $j \leq r$, ta có $d_l \mid d_{i_l}$ với mỗi $l$, nên mọi tích như vậy là một bội của $d_1 \cdots d_j$, mà bản thân nó là một định thức con. Vậy $\Delta_j(D) \sim d_1 \cdots d_j$. Khi đó $r$ là $j$ lớn nhất với $\Delta_j(A) \neq 0$, $d_1 \sim \Delta_1(A)$, và $d_j \sim \Delta_j(A)/\Delta_{j-1}(A)$ với $2 \leq j \leq r$, vì $R$ là một miền nguyên.
:::

Vậy dạng chuẩn Smith của một ma trận là duy nhất sai khác các phần tử khả nghịch, và duy nhất khi ta làm cho các $d_i$ dương trên $\mathbb{Z}$ hoặc monic trên $F[x]$. Ta gọi $d_1, \dots, d_r$ là *các nhân tử bất biến của ma trận* $A$. @fig:snf-minors cho thấy phép tính với ma trận của @fig:snf-opening. Các định thức con cho dạng chuẩn mà không cần phép biến đổi hàng nào, nhưng một ma trận có nhiều định thức con, nên đây là một cách kiểm tra hơn là một phương pháp.

::: figure fig:snf-minors {fig=a4-snf-minors width=0.95}
Dạng chuẩn Smith của ma trận $A$ của @fig:snf-opening từ các định thức con của nó. Trái: chín phần tử, với ước chung lớn nhất $\Delta_1 = 1$. Giữa: chín định thức con cỡ $2 \times 2$, với ước chung lớn nhất $\Delta_2 = 2$. Phải: định thức $-24$, nên $\Delta_3 = 24$. Dưới: các thương $d_1 = 1$, $d_2 = 2/1 = 2$ và $d_3 = 24/2 = 12$.
:::

## Thuật toán trên một miền Euclid

Với $\mathbb{Z}$ và $F[x]$, ta tính bằng phép chia có dư, như trong A2 và A3. Chứng minh của @thm:snf-smith trở thành thuật toán sau, trong đó cỡ của một phần tử là giá trị tuyệt đối hoặc bậc của nó.

::: algorithm alg:snf-smith (Dạng chuẩn Smith trên một miền Euclid)
Đầu vào: một ma trận $A$ cỡ $n \times k$ trên một miền Euclid. Đầu ra: $D$ có dạng chuẩn Smith, và $P$ và $Q$ khả nghịch với $D = PAQ$.

1. $D \gets A$, $P \gets I_n$, $Q \gets I_k$
2. với $t = 1, 2, \dots, \min(n, k)$
3. | nếu các phần tử $d_{ij}$ với $i, j \geq t$ đều bằng $0$, dừng
4. | đưa một phần tử có cỡ nhỏ nhất trong số chúng về vị trí $(t, t)$ bằng một phép đổi chỗ hàng và một phép đổi chỗ cột
5. | với mỗi $i > t$: chia $d_{it} = q d_{tt} + r$, và trừ $q$ lần hàng $t$ khỏi hàng $i$; nếu $r \neq 0$, đổi chỗ hàng $t$ và hàng $i$ rồi lặp lại bước 5
6. | với mỗi $j > t$: làm tương tự với các cột $t$ và $j$ và phần tử $d_{tj}$
7. | nếu $d_{tt}$ không chia hết một $d_{ij}$ nào đó với $i, j > t$, cộng hàng $i$ vào hàng $t$ rồi quay lại bước 5
8. | nhân hàng $t$ với một phần tử khả nghịch để làm $d_{tt}$ dương hoặc monic
9. trả về $D$, $P$ và $Q$
:::

Mỗi phép biến đổi trên các hàng của $D$ cũng được làm trên $P$, và mỗi phép biến đổi trên các cột cũng được làm trên $Q$. Khi đó $D = PAQ$ đúng ở mọi giai đoạn. Một số dư ở bước 5 hoặc 6 nhỏ hơn góc, và một bước 7 dẫn tới một số dư như vậy. Vậy cỡ của góc giảm mỗi lần một bước quay lại, và thuật toán dừng.

Gói Go `examples/A4/smith` chạy thuật toán trên mọi miền Euclid cài đặt một interface. Gói cung cấp vành $\mathbb{Z}$ với các số nguyên của `math/big`, không thể tràn số, và vành $\mathbb{Q}[x]$ với hệ số hữu tỉ. Chương 10 dùng vành thứ hai cho các ma trận $xI - A$.

```go file=examples/A4/smith/domain.go region=domain
// Domain is a Euclidean domain whose elements have the type T. DivMod(a, b)
// returns q and r with a = q b + r, where r is zero or Less(r, b): Less
// compares the Euclidean sizes, the absolute value over Z and the degree over
// Q[x]. Normal(a) returns a unit u such that u a is the chosen representative
// of the associates of a: positive over Z, monic over Q[x]. It returns One for
// a = 0. The functions do not change their arguments.
type Domain[T any] interface {
    Zero() T
    One() T
    IsZero(a T) bool
    Equal(a, b T) bool
    Add(a, b T) T
    Sub(a, b T) T
    Mul(a, b T) T
    DivMod(a, b T) (q, r T)
    Less(a, b T) bool
    Normal(a T) T
    String(a T) string
}
```

Bản thân thuật toán như sau. Các ma trận được lưu theo hàng, và hàng $t$ của sách là hàng $t - 1$ trong Go.

```go file=examples/A4/smith/smith.go region=smith
// Smith returns the Smith normal form of a, with D = P a Q.
func Smith[T any](R Domain[T], a [][]T) Result[T] {
    n := len(a)
    k := 0
    if n > 0 {
        k = len(a[0])
    }
    d, p, q := clone(a), identity(R, n), identity(R, k)
    t := 0
    for ; t < n && t < k; t++ {
        // Move a nonzero entry of least size to the corner (t, t).
        bi, bj := -1, -1
        for i := t; i < n; i++ {
            for j := t; j < k; j++ {
                if !R.IsZero(d[i][j]) && (bi < 0 || R.Less(d[i][j], d[bi][bj])) {
                    bi, bj = i, j
                }
            }
        }
        if bi < 0 {
            break // the rest of the matrix is zero
        }
        d[t], d[bi] = d[bi], d[t]
        p[t], p[bi] = p[bi], p[t]
        colSwap(d, t, bj)
        colSwap(q, t, bj)
        for {
            // Clear column t and row t by division. A nonzero
            // remainder is smaller than the corner and replaces it.
            moved := false
            for i := t + 1; i < n && !moved; i++ {
                if R.IsZero(d[i][t]) {
                    continue
                }
                c, r := R.DivMod(d[i][t], d[t][t])
                rowSub(R, d, i, t, c)
                rowSub(R, p, i, t, c)
                if !R.IsZero(r) {
                    d[t], d[i] = d[i], d[t]
                    p[t], p[i] = p[i], p[t]
                    moved = true
                }
            }
            for j := t + 1; j < k && !moved; j++ {
                if R.IsZero(d[t][j]) {
                    continue
                }
                c, r := R.DivMod(d[t][j], d[t][t])
                colSub(R, d, j, t, c)
                colSub(R, q, j, t, c)
                if !R.IsZero(r) {
                    colSwap(d, t, j)
                    colSwap(q, t, j)
                    moved = true
                }
            }
            if moved {
                continue
            }
            // Row t and column t are clear. If the corner does not
            // divide some entry, add that row to row t and go on.
            bad := -1
            for i := t + 1; i < n && bad < 0; i++ {
                for j := t + 1; j < k; j++ {
                    if _, r := R.DivMod(d[i][j], d[t][t]); !R.IsZero(r) {
                        bad = i
                        break
                    }
                }
            }
            if bad < 0 {
                break
            }
            for j := range d[t] {
                d[t][j] = R.Add(d[t][j], d[bad][j])
            }
            for j := range p[t] {
                p[t][j] = R.Add(p[t][j], p[bad][j])
            }
        }
        u := R.Normal(d[t][t])
        for j := range d[t] {
            d[t][j] = R.Mul(u, d[t][j])
        }
        for j := range p[t] {
            p[t][j] = R.Mul(u, p[t][j])
        }
    }
    return Result[T]{D: d, P: p, Q: q, Rank: t}
}
```

Các phép kiểm thử kiểm tra $PAQ = D$, rằng $\det P$ và $\det Q$ khả nghịch, chuỗi $d_1 \mid d_2 \mid \dots$, và $d_1 \cdots d_j \sim \Delta_j(A)$ theo @prop:snf-minors, trên hàng trăm ma trận ngẫu nhiên trên $\mathbb{Z}$ và trên $\mathbb{Q}[x]$. Chúng cũng so sánh cấp $d_1 \cdots d_n$ với cấp mà `examples/A4/zmodule` của Chương 8 tìm ra. Trên $\mathbb{Q}[x]$, chúng kiểm tra rằng tích các nhân tử bất biến của $xI - A$ bằng $\det(xI - A)$.

::: example ex:snf-run (Một lần chạy thuật toán)
Cho $A = \begin{pmatrix} 4 & 6 & 2 \\ 6 & 4 & 8 \end{pmatrix}$ trên $\mathbb{Z}$. @fig:snf-steps cho thấy lần chạy. Phần tử có cỡ nhỏ nhất là $2$, nên ta đổi chỗ cột $1$ và cột $3$. Góc chia hết $8$, $6$ và $4$, nên hàng và cột thứ nhất được làm sạch mà không có số dư. Các phần tử $-20$ và $-10$ còn lại là bội của $2$. Ở vòng thứ hai, góc là $-10$, sau một phép đổi chỗ cột $2$ và cột $3$, và một phép đổi dấu biến nó thành $10$. Vậy $D = \operatorname{diag}(2, 10)$, với
$$ P = \begin{pmatrix} 1 & 0 \\ 4 & -1 \end{pmatrix}, \qquad Q = \begin{pmatrix} 0 & 1 & -2 \\ 0 & 0 & 1 \\ 1 & -2 & 1 \end{pmatrix}, \qquad PAQ = \begin{pmatrix} 2 & 0 & 0 \\ 0 & 10 & 0 \end{pmatrix} . $$
Các định thức con khớp: các phần tử có ước chung lớn nhất $2$, và các định thức con cỡ $2 \times 2$ là $-20$, $20$ và $40$ có ước chung lớn nhất $20 = 2 \cdot 10$. Vậy $\mathbb{Z}^2 / A\mathbb{Z}^3 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/10$.
:::

::: figure fig:snf-steps {fig=a4-snf-steps width=1.0}
Lần chạy của @alg:snf-smith trên một ma trận nguyên cỡ $2 \times 3$. Mỗi khung có được từ khung trước bằng các phép biến đổi ghi phía trên nó: $C_i$ là cột $i$ và $R_i$ là hàng $i$. Các ô tô màu là các phần tử ngoài đường chéo chưa bằng $0$.
:::

::: check chk:snf-smith
1. Tìm ma trận $U$ của một bước Bézout cho $(a, b) = (10, 4)$ trên $\mathbb{Z}$, và kiểm tra rằng $\det U = 1$ và $U(10, 4) = (2, 0)$.
2. Tìm dạng chuẩn Smith của $\operatorname{diag}(2, 3)$ trên $\mathbb{Z}$. Bước nào của chứng minh của @thm:snf-smith làm việc này?
3. Dùng @prop:snf-minors để tìm dạng chuẩn Smith của $\begin{pmatrix} 6 & 4 & 0 \\ 0 & 10 & 15 \end{pmatrix}$.
4. Giải thích vì sao dạng chuẩn Smith của $xI - A$ trên $F[x]$ không có số không nào trên đường chéo, với mọi ma trận $A$ cỡ $n \times n$ trên $F$.
:::
