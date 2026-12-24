---
title: "Tính toán"
source: content/G9-differential-topology/07-handle-decompositions/09-hndl-computing.md
source_hash: "33473eb5"
translator: agent
reviewed_by: ""
---

Các ma trận $D_1, \dots, D_n$ chứa đồng điều của một đa tạp với các quai. Một chương trình tính đồng điều này bằng các số nguyên chính xác. Chương trình cũng cho biết tổ hợp nào của các quai là một phần tử sinh, và các phép trượt nào dẫn đến một phân tích đơn giản.

## Đồng điều với các phần tử sinh

@thm:shom-snf-homology cho các nhóm đồng điều từ các dạng chuẩn Smith của các ma trận. Chứng minh của định lý đó cho nhiều hơn: nếu ta giữ lại các phép biến đổi hàng thì ta được các chu trình sinh ra các nhóm.

::: algorithm alg:hndl-homology (Đồng điều và các chu trình của một phân tích quai)
Đầu vào: các ma trận $D_1, \dots, D_n$ của @eq:hndl-complex, với $D_0 = 0$ và $D_{n+1} = 0$. Với mỗi $\lambda = 0, \dots, n$, hãy làm như sau.

1. Tính $U D_{\lambda+1} V = S$, dạng chuẩn Smith, với các ma trận khả nghịch $U$ và $V$. Áp dụng nghịch đảo của mỗi phép biến đổi hàng cho các cột của một ma trận $P$ bắt đầu là ma trận đơn vị, sao cho $P = U^{-1}$. Gọi $d_1, \dots, d_r$ là các phần tử khác không của $S$ và $e_1, \dots, e_c$ là các cột của $P$.
2. Với mỗi $i \leq r$ có $d_i > 1$, trả về hạng tử trực tiếp $\mathbb{Z}/d_i$ với chu trình $e_i$.
3. Gọi $P'$ là ma trận có các cột $e_{r+1}, \dots, e_c$. Tính $U' (D_\lambda P') V' = S'$, và gọi $r'$ là số các phần tử khác không của $S'$.
4. Với mỗi cột của $P'V'$ đứng sau $r'$ cột đầu tiên, trả về một hạng tử trực tiếp $\mathbb{Z}$ với cột này là chu trình.
:::

*Tại sao thuật toán đúng.* Theo chứng minh của @thm:shom-snf-homology, ảnh của $D_{\lambda+1}$ có cơ sở $d_1e_1, \dots, d_re_r$. Hạt nhân của $D_\lambda$ là tổng của nhóm con sinh bởi $e_1, \dots, e_r$ và của hạt nhân trong nhóm con sinh bởi $e_{r+1}, \dots, e_c$. Hạt nhân thứ hai là ảnh qua $P'$ của hạt nhân của $D_\lambda P'$, và hạt nhân của $D_\lambda P'$ có một cơ sở là các cột cuối của $V'$.

Hàm `Smith` giữ lại $U$, $P$ và $V$. Hàm này lấy một phần tử có giá trị tuyệt đối nhỏ nhất làm phần tử trụ, và một lượt để lại một số dư làm cho giá trị nhỏ nhất này nhỏ đi. Vậy hàm này kết thúc.

```go file=examples/G9/handles/smith.go region=smith
// Form is the Smith normal form S = U D V of an integer matrix D. P is the
// inverse of U, and Rank is the number of entries of S that are not 0.
type Form struct {
    S, U, P, V *Matrix
    Rank       int
}

// Smith computes the normal form of d.
func Smith(d *Matrix) *Form {
    f := &Form{S: d.Copy(), U: Identity(d.Rows), P: Identity(d.Rows), V: Identity(d.Cols)}
    for {
        t := f.Rank
        r, c := f.S.least(t, nil, nil)
        if r < 0 {
            return f
        }
        f.S.swapRows(t, r)
        f.U.swapRows(t, r)
        f.P.swapCols(t, r)
        f.S.swapCols(t, c)
        f.V.swapCols(t, c)
        if f.clear(t) {
            f.Rank++
        }
    }
}

// row adds x times row j != i to row i of S and keeps S = U D V and U P = 1.
func (f *Form) row(i, j int, x *big.Int) {
    f.S.addRow(i, j, x)
    f.U.addRow(i, j, x)
    f.P.addCol(j, i, new(big.Int).Neg(x))
}

// clear uses the pivot at (t, t) on its column, its row and the block behind
// it. It returns false if an entry with a smaller absolute value appeared.
func (f *Form) clear(t int) bool {
    s, done := f.S, true
    for i := t + 1; i < s.Rows; i++ {
        f.row(i, t, minus(s.A[i][t], s.A[t][t]))
        done = done && s.A[i][t].Sign() == 0
    }
    for j := t + 1; j < s.Cols; j++ {
        q := minus(s.A[t][j], s.A[t][t])
        s.addCol(j, t, q)
        f.V.addCol(j, t, q)
        done = done && s.A[t][j].Sign() == 0
    }
    for i := t + 1; done && i < s.Rows; i++ {
        for j := t + 1; j < s.Cols; j++ {
            if new(big.Int).Rem(s.A[i][j], s.A[t][t]).Sign() != 0 {
                f.row(t, i, big.NewInt(1)) // the next pass finds a remainder in row t
                return false
            }
        }
    }
    if done && s.A[t][t].Sign() < 0 {
        x := big.NewInt(-2) // the factor 1 - 2 = -1, which is its own inverse
        s.addRow(t, t, x)
        f.U.addRow(t, t, x)
        f.P.addCol(t, t, x)
    }
    return done
}
```

Các phần tử của $U$ và $V$ có thể trở nên lớn, nên chương trình dùng các số nguyên có độ lớn bất kỳ. Hàm thứ hai làm theo thuật toán.

```go file=examples/G9/handles/smith.go region=homology
// Group is a homology group: Z^Free and the cyclic groups of the orders in
// Torsion. Column i of Cycles is a cycle that generates the summand i, where
// the summands of finite order come first.
type Group struct {
    Free    int
    Torsion []*big.Int
    Cycles  *Matrix
}

// Homology returns the groups H_0, ..., H_n of the complex with the matrices
// d[1], ..., d[n]. The entry d[0] has no rows and one column for each 0-handle.
func Homology(d []*Matrix) []Group {
    groups := make([]Group, len(d))
    for k := range d {
        next := Zero(d[k].Cols, 0)
        if k+1 < len(d) {
            next = d[k+1]
        }
        f := Smith(next)
        rest := f.P.columns(f.Rank)
        g := Smith(d[k].Times(rest))
        free := rest.Times(g.V).columns(g.Rank)
        h := Group{Free: free.Cols, Cycles: free}
        for i := f.Rank - 1; i >= 0; i-- {
            if a := f.S.A[i][i]; a.Cmp(big.NewInt(1)) > 0 {
                h.Torsion = append([]*big.Int{a}, h.Torsion...)
                h.Cycles = before(f.P, i, h.Cycles)
            }
        }
        groups[k] = h
    }
    return groups
}
```

Với $L(5, 2)$ và các ma trận $(0)$, $(5)$, $(0)$, chương trình trả về $\mathbb{Z}$, $\mathbb{Z}/5$, $0$, $\mathbb{Z}$, như trong @ex:hndl-lens-matrices. Với chai Klein của @ex:hndl-slide-klein, chương trình tìm được $H_1 = \mathbb{Z}/2 \oplus \mathbb{Z}$. Chu trình có cấp $2$ là $e_1 = h_1 + h_2$, tức là đường cong chạy qua cả hai dải, mỗi dải một lần. Trong $C_1$, đường tròn dán của nắp bằng hai lần chu trình này.

## Ghi lại các phép trượt

Dạng chuẩn Smith trộn lẫn ba thứ: các phép trượt, các cách đánh số mới cho các quai, và các định hướng mới. Bây giờ ta chỉ dùng các phép trượt, và không đòi hỏi $d_1 \mid d_2 \mid \cdots$. Ta dừng lại ở một ma trận có không quá một phần tử khác không trong mỗi hàng và mỗi cột.

::: algorithm alg:hndl-slides (Rút gọn bằng các phép trượt)
Đầu vào: ma trận $D = D_{\lambda+1}$ của một phân tích. Các hàng của ma trận ứng với các quai $g_1, \dots, g_a$ chỉ số $\lambda$, và các cột ứng với các quai $h_1, \dots, h_c$ chỉ số $\lambda + 1$.

1. Trong các hàng và các cột chưa được đánh dấu, tìm một phần tử $d_{rs} \neq 0$ có giá trị tuyệt đối nhỏ nhất. Nếu không có phần tử nào như thế, hãy dừng lại.
2. Với mỗi cột $j \neq s$, gọi $q$ là thương $d_{rj}/d_{rs}$, làm tròn về phía $0$. Trượt $h_j$ qua $h_s$ với số lần là $-q$. Cột $j$ trở thành cột $j$ trừ đi $q$ lần cột $s$.
3. Với mỗi hàng $i \neq r$, gọi $q$ là thương $d_{is}/d_{rs}$, làm tròn về phía $0$. Trượt $g_r$ qua $g_i$ với số lần là $q$. Hàng $i$ trở thành hàng $i$ trừ đi $q$ lần hàng $r$.
4. Nếu mọi phần tử khác của hàng $r$ và cột $s$ đều bằng $0$, hãy đánh dấu hàng này và cột này. Quay lại bước 1.

Đầu ra: ma trận và danh sách các phép trượt.
:::

*Tại sao thuật toán đúng.* Tác dụng của một phép trượt lên ma trận là @eq:hndl-slide-action. Với bước 3, xem thêm @pit:hndl-slide-row. Một hàng và một cột đã được đánh dấu chỉ có phần tử trụ, nên các bước sau không làm thay đổi chúng. Trong bước 2, cột $s$ có phần tử $0$ ở các hàng đã được đánh dấu, và trong bước 3, hàng $r$ có phần tử $0$ ở các cột đã được đánh dấu. Nếu một phần tử trong bước 4 khác $0$ thì giá trị tuyệt đối của nó nhỏ hơn $|d_{rs}|$. Vậy giá trị tuyệt đối nhỏ nhất trong bước 1 giảm, cho đến khi một hàng và một cột được đánh dấu. Thuật toán dừng lại sau hữu hạn bước.

```go file=examples/G9/handles/slides.go region=slides
// Slide says that the handle From slides over the handle Over, M times with
// the sign of M. Upper tells which side of the matrix moves: the handles of
// the columns if it is true, the handles of the rows if it is false.
type Slide struct {
    Upper      bool
    From, Over int
    M          *big.Int
}

// Do changes the matrix as the slide does. For a column handle the column
// From changes. For a row handle the row Over changes, with the other sign.
func (s Slide) Do(d *Matrix) {
    if s.Upper {
        d.addCol(s.From, s.Over, s.M)
    } else {
        d.addRow(s.Over, s.From, new(big.Int).Neg(s.M))
    }
}

// Reduce finds slides after which each row and each column of d has at most
// one entry that is not 0. It returns the new matrix and the slides in order.
func Reduce(d *Matrix) (*Matrix, []Slide) {
    d = d.Copy()
    var list []Slide
    do := func(s Slide) {
        if s.M.Sign() != 0 {
            s.Do(d)
            list = append(list, s)
        }
    }
    rowDone, colDone := make([]bool, d.Rows), make([]bool, d.Cols)
    for {
        r, c := d.least(0, rowDone, colDone)
        if r < 0 {
            return d, list
        }
        zero := true
        for j := 0; j < d.Cols; j++ {
            if j != c {
                do(Slide{true, j, c, minus(d.A[r][j], d.A[r][c])})
                zero = zero && d.A[r][j].Sign() == 0
            }
        }
        for i := 0; i < d.Rows; i++ {
            if i != r {
                do(Slide{false, r, i, new(big.Int).Quo(d.A[i][c], d.A[r][c])})
                zero = zero && d.A[i][c].Sign() == 0
            }
        }
        rowDone[r], colDone[c] = zero, zero
    }
}
```

::: example ex:hndl-reduction (Hai quai trên hai quai)
Giả sử hai $\lambda$-quai $g_1$, $g_2$ và hai $(\lambda+1)$-quai $h_1$, $h_2$ có ma trận $\begin{pmatrix} 2 & 3 \\ 4 & 8 \end{pmatrix}$. Chương trình trả về danh sách sau:

| Bước | Phép trượt | Số lần | Ma trận mới |
| --- | --- | --- | --- |
| 1 | $h_2$ qua $h_1$ | $-1$ | $\begin{pmatrix} 2 & 1 \\ 4 & 4 \end{pmatrix}$ |
| 2 | $g_1$ qua $g_2$ | $2$ | $\begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ |
| 3 | $h_1$ qua $h_2$ | $-2$ | $\begin{pmatrix} 0 & 1 \\ -4 & 2 \end{pmatrix}$ |
| 4 | $g_1$ qua $g_2$ | $2$ | $\begin{pmatrix} 0 & 1 \\ -4 & 0 \end{pmatrix}$ |

Vậy sau bảy phép trượt, $h_2$ chạy qua $g_1$ một lần, tính cả dấu, và $h_1$ chạy qua $g_2$ bốn lần. Đối hạt nhân là $\mathbb{Z}/4$, khớp với định thức $16 - 12 = 4$.
:::

*Danh sách nào là các chuyển động?* Theo phần 3 của @prop:hndl-slide, mỗi bước là một chuyển động thật sự của các quai nếu $2 \leq \lambda$ và $\lambda + 1 \leq n - 2$ và các biên trên liên thông. Vậy số chiều ít nhất là $5$. Trong các số chiều thấp, danh sách này chỉ là đại số.

*Hai bài toán khác nhau.* Với ma trận $E_8$ của @ex:hndl-e8, chương trình tìm được định thức $1$ bằng một phương pháp thứ hai, và phép rút gọn kết thúc với tám phần tử $\pm 1$ sau 25 dòng của danh sách. Vậy đối hạt nhân bằng $0$. Ở đây chương trình thay đổi các hàng và các cột một cách độc lập với nhau. Một phép trượt của các 2-quai của $W_L$ thay đổi hàng và cột cùng một lúc, theo @eq:hndl-slide-form. Với các bước như thế, $E_8$ không bao giờ trở thành ma trận đường chéo với các phần tử $\pm 1$: mọi phần tử $n_i$ trên đường chéo đều chẵn, và $n_i + n_j \pm 2\operatorname{lk}(K_i, K_j)$ lại là số chẵn.

*Các phép kiểm thử.* Với $200$ ma trận ngẫu nhiên, phần kiểm thử nhân các ma trận để kiểm tra $U D V = S$ và $UP = I$. Với $200$ phức ngẫu nhiên có bốn nhóm, nó tính lại đồng điều sau mỗi dòng của danh sách, tổng cộng 860 lần, và đồng điều luôn như nhau.

::: check chk:hndl-computing
1. Hãy tìm bằng tay $H_1$ và một phần tử sinh có cấp hữu hạn khi $D_1 = 0$ và $D_2 = \begin{pmatrix} 3 \\ 6 \end{pmatrix}$.
2. Trong bước 3 của @alg:hndl-slides, hàng nào thay đổi nếu $g_1$ trượt qua $g_2$? Hàng của quai kia được cộng vào với dấu nào?
3. Ma trận đã rút gọn có một phần tử $\pm 1$. Hai quai này có phải là một cặp chuẩn không?
:::
