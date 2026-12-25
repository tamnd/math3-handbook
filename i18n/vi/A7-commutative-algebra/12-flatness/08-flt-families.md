---
title: "Các họ phẳng"
source: content/A7-commutative-algebra/12-flatness/08-flt-families.md
source_hash: "22e81874"
translator: agent
reviewed_by: ""
---

Ta trở lại với các họ trên đường thẳng, nơi tính phẳng dễ kiểm tra.

::: proposition prop:flt-pid (Tính phẳng trên một miền iđêan chính)
Cho $A$ là một miền iđêan chính và $M$ là một $A$-môđun.

1. Môđun $M$ là phẳng đúng khi nó không có phần tử xoắn nào ngoài $0$. Chỉ cần kiểm tra rằng phép nhân với $\pi$ là đơn ánh trên $M$ với mọi phần tử bất khả quy $\pi \in A$.
2. Nếu $M$ hữu hạn sinh, thì $M$ là phẳng đúng khi nó tự do.
:::

::: proof
1. Câu thứ nhất là A6, @thm:injf-flat-torsion-free. Nếu $am = 0$ với $a \neq 0$, $m \ne 0$, viết $a$ thành một phần tử khả nghịch nhân với một tích $\pi_1\pi_2 \cdots$ các phần tử bất khả quy. Cho $i$ là chỉ số nhỏ nhất có $\pi_i\pi_{i - 1} \cdots \pi_1 m = 0$. Khi đó $\pi_i$ linh hóa phần tử khác không $\pi_{i - 1} \cdots \pi_1 m$.
2. Một môđun hữu hạn sinh không có xoắn là tự do (A4, @cor:snf-torsion-free), và các môđun tự do là phẳng.
:::

::: lean prop:flt-pid
:::

Môđun đơn giản nhất không phẳng trên $k[t]$ là $k[t]/(t)$. Nó là một điểm trên $t = 0$, và không có gì trên phần còn lại của đường thẳng (@fig:flt-torsion). Xoắn là phần của họ nằm trên những điểm đơn lẻ của đáy và không lan ra.

::: figure fig:flt-torsion {fig=a7-flt-torsion width=0.85}
Bên trái: môđun $k[t]/(t)$ là một điểm duy nhất trên $t = 0$, với các thớ rỗng ở những nơi khác. Bên phải: họ $k[x, t]/(xt)$. Thớ của nó là điểm $x = 0$ khi $t \neq 0$ và là cả đường thẳng tại $t = 0$, và đường thẳng này là xoắn: $t \cdot x = 0$.
:::

Với một môđun hữu hạn sinh trên $\mathbb{Z}$ hoặc $\mathbb{Q}[t]$, dạng chuẩn Smith cho câu trả lời (A4, @thm:snf-smith). Giả sử $M$ có một ma trận trình bày với $l$ hàng và dạng Smith $\operatorname{diag}(d_1, \dots, d_r)$, mọi $d_i \ne 0$. Khi đó $M \cong A/(d_1) \oplus \dots \oplus A/(d_r) \oplus A^{l - r}$. Môđun này tự do đúng khi mọi $d_i$ đều là phần tử khả nghịch.

::: algorithm alg:flt-pid (Một môđun có trình bày hữu hạn trên $\mathbb{Z}$ hoặc $\mathbb{Q}[t]$ có phẳng không?)
Đầu vào: một ma trận cỡ $l \times m$ trên $A = \mathbb{Z}$ hoặc $A = \mathbb{Q}[t]$, có các cột là các hệ thức của $M$. Đầu ra: $M$ có phẳng hay không, hạng tự do của nó, và một nhân tử bất biến khác $0$ và không khả nghịch, khi có một nhân tử như vậy.

```go file=examples/A7/flatness/flatness.go region=pid
// Flat decides whether the module with the presentation matrix a is flat.
// The rows of a are the generators and its columns the relations.
func Flat[T any](R smith.Domain[T], a [][]T) Verdict[T] {
    s := smith.Smith(R, a)
    v := Verdict[T]{Flat: true, Rank: len(a) - s.Rank}
    for _, d := range s.Diagonal() {
        if !R.IsZero(d) && !R.Equal(d, R.One()) {
            v.Flat, v.Torsion = false, d // A/(d) is a summand
            break
        }
    }
    return v
}
```
:::

Các phép kiểm thử trong `examples/A7/flatness` có ba môđun nhỏ. Ma trận có các hàng $(2, 0)$ và $(0, 0)$ trình bày $\mathbb{Z}/2 \oplus \mathbb{Z}$, môđun này không phẳng. Cột $(1, 2)$ trình bày một môđun tự do có hạng $1$. Ma trận $(t)$ cỡ $1 \times 1$ trên $\mathbb{Q}[t]$ trình bày $\mathbb{Q}[t]/(t)$, môđun này không phẳng. Trên các ma trận ngẫu nhiên trên $\mathbb{Z}$, câu trả lời khớp với các iđêan Fitting của @prop:flt-projective.

## Các họ đường cong

::: example ex:flt-families (Bốn họ trên một đường thẳng)
1. Cho $f \in k[x, y]$ là một đa thức khác hằng, và gửi $t$ thành $f$. Khi đó $k[t] \to k[x, y]$ phẳng. Thật vậy, $k[x, y]$ là một miền nguyên và $k[t] \to k[x, y]$ là đơn ánh, vì $f$ siêu việt trên $k$. Vậy không có xoắn. Các thớ là các đường cong $f = c$. Với $f = xy$, đây là họ của @sec:flt-opening.
2. Đồng cấu $k[x] \to k[x, y]/(xy)$ không phẳng, vì $x \cdot y = 0$ và $y \neq 0$. Thớ trên $x = a$ là $k[y]/(ay)$, một điểm khi $a \neq 0$ và một đường thẳng khi $a = 0$. Hai trục là một thành viên của họ phẳng $xy = t$, nhưng trên trục $x$ thì chúng không phải là một họ phẳng.
3. Trong họ $k[t] \to k[x, t]/(x^2 - t)$, vành là tự do với cơ sở $1, x$. Thớ trên $t = c$ là $k[x]/(x^2 - c)$. Trong đặc số khác $2$ và với $k$ đóng đại số, nó gồm hai điểm khi $c \ne 0$. Khi $c = 0$ nó là một điểm với vành thớ $k[x]/(x^2)$, vẫn có số chiều $2$ trên $k$. Trong đặc số $2$ mọi thớ đều thuộc loại này, vì $x^2 - c = (x - \sqrt{c})^2$. Một họ phẳng bảo toàn số đếm này khi các điểm nhập lại với nhau.
4. Bản đồ của phép nổ @eq:flt-blow-up có một đáy với chiều $2$. Ở đây xoắn không phải là một phép thử: $k[x, u]$ là một miền nguyên chứa $k[x, xu]$, nên nó không xoắn trên $k[x, y]$. Nó vẫn không phẳng, theo công thức chiều (@ex:flt-dimension).
:::

Có thể tính chiều của một thớ bằng máy khi đồng cấu được cho bởi các đơn thức.

::: algorithm alg:flt-fibres (Thớ của một ánh xạ đơn thức trên một điểm hữu tỉ)
Đầu vào: các đơn thức $x^{e_1}, \dots, x^{e_l}$ của $x_1, \dots, x_m$, là ảnh của $y_1, \dots, y_l$, và một điểm $c \in \mathbb{Q}^l$. Đầu ra: các phương trình $x^{e_j} = c_j$ của thớ, và chiều của nó trên một bao đóng đại số của $\mathbb{Q}$, hoặc $-1$ khi nó rỗng.

```go file=examples/A7/flatness/flatness.go region=fibres
// FibreOf returns the fibre over the point c of the map given by the monomials
// with the exponents e[j] in m variables. It panics when a relation between the
// monomials needs a power c[j]^n with c[j] not 1 and |n| > 1000.
func FibreOf(m int, e [][]int64, c []*big.Rat) Fibre {
    f := Fibre{Equations: equations(e, c), Dim: -1}
    for z := range 1 << m { // the variables in the set z are 0, the others not
        if !zerosFit(e, c, z) {
            continue // some monomial is 0 and c[j] is not, or the other way
        }
        if rank, ok := solvable(e, c); ok {
            f.Dim = max(f.Dim, m-bits.OnesCount(uint(z))-rank)
        }
    }
    return f
}

// solvable looks at the equations with c[j] not 0, in nonzero variables. It
// returns the rank of their exponents, and whether each relation between the
// monomials also holds between the numbers c[j].
func solvable(e [][]int64, c []*big.Rat) (int, bool) {
    var rows [][]int64
    var values []*big.Rat
    for j := range e {
        if c[j].Sign() != 0 {
            rows, values = append(rows, e[j]), append(values, c[j])
        }
    }
    s := smith.Smith(smith.Int{}, smith.Ints(rows))
    for _, relation := range s.P[s.Rank:] { // these rows of P kill the exponents
        product := big.NewRat(1, 1)
        for j, n := range relation {
            product.Mul(product, power(values[j], n)) // panics if n is too large
        }
        if product.Cmp(big.NewRat(1, 1)) != 0 {
            return s.Rank, false
        }
    }
    return s.Rank, true
}
```
:::

Với mỗi tập các biến triệt tiêu, các phương trình còn lại được giải với các giá trị khác không của các biến khác. Chúng có nghiệm đúng khi mọi hệ thức nhân giữa các đơn thức cũng đúng giữa các $c_j$. Khi đó chiều của tập nghiệm là số biến khác không trừ đi hạng của các số mũ.

Để thấy điều này, cho $E$ là ma trận các số mũ, với một hàng cho mỗi $c_j \neq 0$ và một cột cho mỗi biến khác không. Cho $PEQ = D$ là dạng Smith của nó, có hạng $r$. Vì $Q$ khả nghịch trên $\mathbb{Z}$, nó cho các tọa độ mới khác không $z_i$. Vì $P$ khả nghịch, các hàng của nó tổ hợp các phương trình thành một hệ tương đương: $z_i^{d_i} = c'_i$ với $i \le r$ và $1 = c'_i$ với $i > r$, trong đó $c'_i = \prod_j c_j^{P_{ij}}$. Chương trình kiểm tra các phương trình $1 = c'_i$. Hệ $r$ phương trình đầu có hữu hạn nghiệm và có ít nhất một nghiệm, còn các $z_i$ khác có thể là các số khác không bất kỳ.

Các $P_{ij}$ có thể lớn ngay cả khi các số mũ không lớn. Chương trình dừng với một thông báo khi nó cần một lũy thừa $c_j^{P_{ij}}$ với $c_j \neq 1$ và $\lvert P_{ij} \rvert > 1000$.

Với $y_1 = x$, $y_2 = xu$, chương trình tìm được một đường thẳng trên $(0, 0)$, một điểm trên $(1, 2)$ và một thớ rỗng trên $(0, 1)$. Nguồn và đáy đều có chiều $2$, nên theo @eq:flt-height một đồng cấu phẳng sẽ không có thớ nào có chiều $1$.

## Các đa thức Hilbert

Các họ xạ ảnh có những bất biến tinh hơn chiều. Cho $A$ là một miền nguyên Noether và $S = A[x_0, \dots, x_m]/J$ với một iđêan thuần nhất $J$, mọi $x_i$ có bậc $1$. Với một iđêan nguyên tố $\mathfrak{p}$ của $A$, vành $S(\mathfrak{p}) = S \otimes_A k(\mathfrak{p})$ là một đại số phân bậc trên trường $k(\mathfrak{p})$, và nó mô tả thớ trên $\mathfrak{p}$. Theo @thm:hsam-hilbert, nó có một đa thức Hilbert $P_{\mathfrak{p}}$.

::: proposition prop:flt-hilbert (Các vành phân bậc phẳng có hàm Hilbert hằng)
Cho $A$, $J$ và $S$ như trên.

1. Nếu $S$ phẳng trên $A$, thì với mỗi $n$, số $\dim_{k(\mathfrak{p})} S(\mathfrak{p})_n$ là như nhau với mọi iđêan nguyên tố $\mathfrak{p}$ của $A$.
2. Nếu $A$ là một miền iđêan chính và các số này là như nhau với mọi $\mathfrak{p}$ và mỗi $n$, thì $S$ phẳng trên $A$.
:::

::: proof
Phần bậc $n$, ký hiệu $S_n$, là một $A$-môđun hữu hạn sinh, được sinh bởi các đơn thức bậc $n$, và $S = \bigoplus_n S_n$.

1. Môđun $S_n$ là một hạng tử trực tiếp của $S$, nên nó phẳng. Theo @thm:flt-local-free, $(S_n)_{\mathfrak{p}}$ tự do có một hạng $r_{\mathfrak{p}}$ nào đó, và $S(\mathfrak{p})_n = S_n \otimes_A k(\mathfrak{p})$ có số chiều $r_{\mathfrak{p}}$. Địa phương hóa tiếp tại iđêan nguyên tố $(0) \subseteq \mathfrak{p}$. Điều này cho thấy $r_{\mathfrak{p}} = r_{(0)}$.
2. Môđun $S_n$ là tổng trực tiếp của một môđun tự do $A^r$ và hữu hạn môđun $A/(d_i)$ với $d_i$ khác $0$ và không khả nghịch. Nếu có một $d_1$, thì thớ trên một iđêan nguyên tố $\mathfrak{p}$ chứa $d_1$ có số chiều lớn hơn thớ trên $(0)$, là thớ có số chiều $r$. Vậy không có phần tử nào như thế, và $S_n$ tự do.
:::

::: lean prop:flt-hilbert
:::

Mệnh đề hình học đòi hỏi ít hơn. Họ xạ ảnh $X$ của $S$ là phẳng trên $A$ khi, với mỗi $i$, các phần tử bậc $0$ trong địa phương hóa $S_{x_i}$ tạo thành một $A$-môđun phẳng. Định lý sau đây là [@hartshorne1977, Theorem III.9.9]. Ta phát biểu nó mà không chứng minh, để dùng trong G13.

::: theorem thm:flt-hilbert-polynomial (Đa thức Hilbert trong các họ phẳng)
Cho $A$ là một miền nguyên Noether và $S = A[x_0, \dots, x_m]/J$ với $J$ thuần nhất. Họ xạ ảnh của $S$ là phẳng trên $A$ khi và chỉ khi các đa thức Hilbert $P_{\mathfrak{p}}$ của các thớ là như nhau với mọi iđêan nguyên tố $\mathfrak{p}$ của $A$.
:::

::: lean thm:flt-hilbert-polynomial
:::

Ta kiểm tra định lý trên hai họ trên $A = k[t]$. Họ thứ nhất là $S = k[t][x, y, z]/(xy - tz^2)$, dạng xạ ảnh của $xy = t$. Mọi vành thớ đều là một vành đa thức ba biến chia cho một dạng bậc $2$ khác không, với bất cứ giá trị nào của $t$. Theo @eq:hsam-hypersurface-series, chuỗi Hilbert của nó là $(1 + T)/(1 - T)^2$, nên $P_{\mathfrak{p}}(n) = 2n + 1$ với mọi $\mathfrak{p}$. Theo @prop:flt-hilbert, $S$ phẳng, nên họ này cũng phẳng. Với $t \ne 0$ thớ là một đường cônic trơn, với $t = 0$ thớ là một cặp đường thẳng, và cả hai có cùng một đa thức.

Họ thứ hai là $S = k[t][x, y]/(tx)$. Thớ trên $(t)$ là đường thẳng xạ ảnh, với $P(n) = n + 1$, và mọi thớ khác là $k(\mathfrak{p})[x, y]/(x)$, một điểm với $P(n) = 1$. Các đa thức khác nhau. Họ này không phẳng: trong bậc $0$ của $S_y$, phần tử $x/y$ khác $0$, và $t \cdot x/y = 0$.

::: check chk:flt-families
1. Đồng cấu $k[t] \to k[x, y, t]/(x^2 - ty)$ có phẳng không? Thớ nào không rút gọn?
2. Với những số nguyên $n$ nào thì $\mathbb{Z}[x]/(nx - 1)$ phẳng trên $\mathbb{Z}$? Với những số nào thì nó phẳng trung thành?
3. Một $\mathbb{Z}$-môđun có một ma trận trình bày với $3$ hàng và dạng Smith $\operatorname{diag}(1, 1)$. Nó có phẳng không, và hạng của nó là bao nhiêu?
:::
