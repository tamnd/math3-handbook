---
title: "Tính toán"
source: content/G9-differential-topology/09-h-cobordism-theorem/09-hcob-computing.md
source_hash: "37c68f57"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:hcob-basis nói rằng các phép trượt đạt được mọi cơ sở. Một chương trình có thể tìm ra các phép trượt này. Đầu vào của nó là ma trận $D_{\lambda+1}$ của một cobordism chỉ có các quai với hai chỉ số. Đầu ra của nó là một danh sách các phép trượt kết thúc với ma trận đơn vị. Một hàm thứ hai kiểm tra danh sách này, nên bạn không cần tin hàm thứ nhất.

## Từ ma trận đến danh sách

Giả sử $W$ có $c$ quai $g_1, \dots, g_c$ chỉ số $\lambda$ và $c$ quai $h_1, \dots, h_c$ chỉ số $\lambda + 1$, và không có quai nào khác. Nếu $W$ là một h-cobordism thì $\det D_{\lambda+1} = \pm 1$. Cột thứ $i$ ứng với $h_i$. Nếu $h_i$ trượt $|m|$ lần qua $h_j$ với dấu của $m$ thì cột $i$ trở thành cột $i$ cộng $m$ lần cột $j$.

::: algorithm alg:hcob-reduce (Đưa về ma trận đơn vị bằng các phép trượt)
Đầu vào: một ma trận nguyên $D$ cỡ $c \times c$ với $\det D \neq 0$. Với mỗi hàng $k = 1, \dots, c$, thực hiện các Bước từ 1 đến 4.

1. Trong các phần tử $d_{kk}, \dots, d_{kc}$, lấy một phần tử khác không $d_{ks}$ có giá trị tuyệt đối nhỏ nhất.
2. Nếu có một phần tử trong số này không phải là bội của $d_{ks}$, hãy trừ $q$ lần cột $s$ vào mỗi cột $j \geq k$ với $j \neq s$. Ở đây $q$ là thương $d_{kj}/d_{ks}$ được làm tròn về phía $0$. Quay lại Bước 1.
3. Đặt $g = |d_{ks}|$. Nếu $k < c$, dùng một hoặc hai phép trượt giữa các cột $k, \dots, c$ để đưa $d_{kk}$ về giá trị $g$.
4. Trừ các bội của cột $k$ vào mọi cột khác, sao cho các phần tử khác của hàng $k$ nằm giữa $0$ và $g - 1$.

Nếu cuối cùng $d_{cc} < 0$, hãy đổi định hướng của quai cuối cùng.

Đầu ra: ma trận mới, danh sách các phép trượt, và thông tin định hướng có bị đổi hay không.
:::

*Tại sao thuật toán đúng.* Mỗi phép trượt đổi $D$ thành $D(I + mE_{ji})$ và giữ nguyên định thức. Trong Bước 2, mỗi số dư có giá trị tuyệt đối nhỏ hơn $|d_{ks}|$, và có ít nhất một số dư khác $0$. Vậy giá trị nhỏ nhất trong Bước 1 giảm đi, và vòng lặp kết thúc. Sau Bước 2, số $g$ là ước chung lớn nhất của $d_{kk}, \dots, d_{kc}$. Trong Bước 3, tất cả các phần tử này là bội của $d_{ks}$. Nếu $s \neq k$, một phép trượt của $h_k$ qua $h_s$ cho giá trị $g$. Nếu $s = k$ và $d_{kk} = -g$, trước hết một phép trượt của $h_{k+1}$ qua $h_k$ đưa giá trị $g$ đến cột $k + 1$. Vì $g$ là ước của $d_{kk}, \dots, d_{kc}$, Bước 4 làm cho các phần tử của hàng $k$ ở sau đường chéo bằng $0$. Các phép trượt sau đó chỉ dùng các bội của các cột ở sau cột $k$, nên chúng không làm thay đổi hàng $k$.

Cuối cùng, ma trận là ma trận tam giác. Định thức của nó là tích của $c$ giá trị của $g$, và sai khác một dấu, đó là định thức của đầu vào. Nếu định thức này là $\pm 1$ thì mỗi $g$ bằng $1$, và Bước 4 chỉ để lại các số không ở ngoài đường chéo. Kết quả là ma trận đơn vị.

```go file=examples/G9/hcobordism/reduce.go region=slides
// Slide says that the handle H slides over the handle Over, M times with the
// sign of M. Column H becomes column H plus M times column Over.
type Slide struct {
    H, Over int
    M       *big.Int
}

func (d Matrix) do(s Slide) {
    t := new(big.Int)
    for i := range d {
        d[i][s.H].Add(d[i][s.H], t.Mul(s.M, d[i][s.Over]))
    }
}

// flip changes the orientation of the core of the last handle.
func (d Matrix) flip() {
    for i := range d {
        d[i][len(d)-1].Neg(d[i][len(d)-1])
    }
}

// Reduction is the result of Reduce.
type Reduction struct {
    D       Matrix
    Slides  []Slide
    Flip    bool // one change of orientation at the end
    Largest *big.Int
}
```

Trong chương trình, một dòng của danh sách có số $m$ các phép trượt theo một hướng. Các số là những số nguyên có độ lớn tùy ý. Ba hàm đứng sau `Reduce` trong tệp tìm phần tử nhỏ nhất, thử tính chia hết, và tính $-q$.

```go file=examples/G9/hcobordism/reduce.go region=reduce
// Reduce brings d to the unit matrix if the determinant is 1 or -1. For
// another determinant that is not 0 it ends with a triangular matrix whose
// diagonal is positive. It returns false if the determinant is 0.
func Reduce(d Matrix) (Reduction, bool) {
    r := Reduction{D: d.Copy(), Largest: d.Largest()}
    d = r.D
    slide := func(h, over int, m *big.Int) {
        if m.Sign() == 0 {
            return
        }
        r.Slides = append(r.Slides, Slide{h, over, m})
        d.do(r.Slides[len(r.Slides)-1])
        if l := d.Largest(); l.Cmp(r.Largest) > 0 {
            r.Largest = l
        }
    }
    last := len(d) - 1
    for k, row := range d {
        s := pivot(row, k)
        for s >= 0 && !divides(row, k, s) {
            for j := k; j <= last; j++ {
                if j != s {
                    slide(j, s, minusQuo(row[j], row[s]))
                }
            }
            s = pivot(row, k)
        }
        if s < 0 {
            return r, false
        }
        g := new(big.Int).Abs(row[s])
        if s == k && row[k].Sign() < 0 && k < last {
            s = k + 1
            slide(s, k, minusQuo(new(big.Int).Sub(row[s], g), row[k]))
        }
        if s != k {
            slide(k, s, minusQuo(new(big.Int).Sub(row[k], g), row[s]))
        }
        for j := 0; j <= last; j++ {
            if j != k {
                q := new(big.Int).Div(row[j], row[k])
                slide(j, k, q.Neg(q))
            }
        }
    }
    if d[last][last].Sign() < 0 {
        r.Flip = true
        d.flip()
    }
    return r, true
}
```

## Một phép kiểm tra độc lập

::: algorithm alg:hcob-check (Kiểm tra một danh sách các phép trượt)
Đầu vào: ma trận $D$, ma trận cuối cùng $D'$, và danh sách.

1. Bắt đầu với $D'$. Nếu định hướng đã bị đổi, hãy đổi nó lại. Sau đó đi qua danh sách từ cuối lên, với $-m$ thay cho $m$. So sánh kết quả với $D$.
2. Bắt đầu với ma trận đơn vị và thực hiện mọi bước của danh sách theo thứ tự. Nếu định hướng đã bị đổi, hãy đổi cả dấu của cột cuối cùng. Ta được một ma trận $P$. So sánh $DP$ với $D'$.

Đầu ra: có, nếu cả hai lần so sánh đều thành công.
:::

*Tại sao thuật toán đúng.* Phép trượt với $-m$ là nghịch đảo của phép trượt với $m$. Vậy Bước 1 tìm được $D$ khi và chỉ khi danh sách dẫn từ $D$ đến $D'$. Các bước và phép đổi dấu nhân từ bên phải, nên tích các ma trận của chúng là $P$, và $DP = D'$. Đây là phép đổi cơ sở trong @thm:hcob-basis.

```go file=examples/G9/hcobordism/reduce.go region=check
// Undo starts from the reduced matrix and makes all steps backwards.
func Undo(r Reduction) Matrix {
    d := r.D.Copy()
    if r.Flip {
        d.flip()
    }
    for i := len(r.Slides) - 1; i >= 0; i-- {
        s := r.Slides[i]
        d.do(Slide{s.H, s.Over, new(big.Int).Neg(s.M)})
    }
    return d
}

// Basis returns the matrix P of the new basis. Its columns are the classes
// of the handles after the slides, written in the old basis.
func Basis(r Reduction) Matrix {
    p := Identity(len(r.D))
    for _, s := range r.Slides {
        p.do(s)
    }
    if r.Flip {
        p.flip()
    }
    return p
}

// Check says whether the steps lead from d to the reduced matrix.
func Check(d Matrix, r Reduction) bool {
    return Undo(r).Equal(d) && d.Times(Basis(r)).Equal(r.D)
}
```

Lần so sánh thứ hai suy ra từ lần thứ nhất. Ta làm cả hai, vì $P$ tự nó đã có ích: các cột của nó cho biết các quai mới là những tổ hợp nào của các quai cũ.

::: example ex:hcob-list (Một danh sách với cỡ 3)
Với ma trận ở bên trái, chương trình trả về ma trận đơn vị sau bảy dòng:
$$ \begin{pmatrix} 7 & 5 & 3 \\ 4 & 3 & 2 \\ 5 & 3 & 2 \end{pmatrix} \longrightarrow \begin{pmatrix} 1 & 2 & 3 \\ 0 & 1 & 2 \\ 1 & 1 & 2 \end{pmatrix} \longrightarrow \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 2 \\ 1 & -1 & -1 \end{pmatrix} \longrightarrow \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & -1 & 1 \end{pmatrix} \longrightarrow \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$ {#eq:hcob-list}
Trước hết $h_1$ trượt qua $h_3$ hai lần và $h_2$ trượt qua $h_3$ một lần, mỗi lần với dấu $-1$. Sau đó $h_2$ trượt qua $h_1$ hai lần, $h_3$ trượt qua $h_1$ ba lần, rồi $h_3$ trượt qua $h_2$ hai lần, tất cả đều với dấu $-1$. Cuối cùng $h_1$ trượt qua $h_3$ một lần với dấu $-1$, và $h_2$ trượt qua $h_3$ một lần với dấu $+1$. Vậy một cobordism có số chiều ít nhất là $6$ với ma trận này và với các nhóm cơ bản tầm thường là một hình trụ.
:::

Với ma trận $(2)$, danh sách rỗng và kết quả là $(2)$, đúng như @ex:hcob-matrix-two đòi hỏi. Với định thức $2$, chương trình kết thúc với một ma trận tam giác có một phần tử $2$ trên đường chéo.

## Danh sách dài bao nhiêu?

Chúng tôi đã tạo ra 500 ma trận ngẫu nhiên có định thức $1$. Một ma trận cỡ $c$ là tích của $6c$ ma trận ngẫu nhiên $I \pm E_{ji}$. Chương trình đưa tất cả các ma trận về ma trận đơn vị, và mọi danh sách đều qua được phép kiểm tra.

| cỡ | số ma trận | số dòng, trung bình | số dòng, nhiều nhất | số chữ số lúc đầu | số chữ số trong quá trình tính |
| --- | --- | --- | --- | --- | --- |
| 2 | 72 | 3.5 | 9 | 3 | 3 |
| 3 | 72 | 9.2 | 14 | 2 | 2 |
| 4 | 72 | 16.2 | 22 | 2 | 4 |
| 5 | 71 | 24.2 | 36 | 2 | 5 |
| 6 | 71 | 35.6 | 56 | 2 | 5 |
| 7 | 71 | 51.2 | 71 | 2 | 9 |
| 8 | 71 | 67.1 | 88 | 2 | 10 |

Hai cột cuối cho số chữ số của phần tử lớn nhất, trong các ma trận lúc đầu và trong mọi ma trận trung gian. Số dòng vào khoảng $c^2$. Nhưng các phần tử lớn lên: các ma trận cỡ $8$ bắt đầu với nhiều nhất hai chữ số và đạt đến mười chữ số. Một dòng có $m$ lớn đại diện cho $|m|$ phép trượt. Vậy danh sách thì ngắn khi viết ra và dài khi thực hiện với các quai.

Chương trình dùng được cho phần đại số của chứng minh. Nó không tìm các cung của các phép trượt hay các đĩa Whitney. Với những thứ này, định lý chỉ cho sự tồn tại.

::: check chk:hcob-computing
1. Hãy đưa $\begin{pmatrix} 5 & 2 \\ 7 & 3 \end{pmatrix}$ về ma trận đơn vị bằng tay với @alg:hcob-reduce. Danh sách có bao nhiêu dòng, và có bao nhiêu phép trượt?
2. Tại sao không thể đưa một ma trận có định thức $2$ về ma trận đơn vị, ngay cả khi có một lần đổi định hướng?
3. Một danh sách đã qua được phép kiểm tra. Chỉ riêng danh sách đó có cho ta chuyển động của các quai biến $W$ thành một hình trụ không?
:::
