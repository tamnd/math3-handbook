---
title: "Định lý Hilbert"
source: content/A7-commutative-algebra/09-hilbert-samuel/03-hsam-hilbert.md
source_hash: "67d3fce0"
translator: agent
reviewed_by: ""
---

Số đếm $2n + 1$ trên mặt nón là một đa thức theo $n$. Hilbert đã chứng minh rằng đây không phải là chuyện tình cờ. Ta đo các thành phần bằng độ dài, chứ không bằng số chiều, để phần bậc $0$ có thể là một vành Artin như $A/\mathfrak{m}^2$ mà không cần là một trường. Trên một trường $k$, độ dài là số chiều trên $k$ (A6, @prop:flen-vector-space).

::: definition def:hsam-hilbert-function (Hàm Hilbert và chuỗi Hilbert)
Cho $S$ là một vành phân bậc Noether với $S_0$ là vành Artin, và cho $M$ là một $S$-môđun phân bậc hữu hạn sinh. Khi đó **hàm Hilbert** của $M$ là $H_M(n) = \ell_{S_0}(M_n)$ với $n \ge 0$. Còn **chuỗi Hilbert** của $M$ là chuỗi lũy thừa $\operatorname{HS}_M(t) = \sum_{n \ge 0} H_M(n) t^n$.
:::

::: lean def:hsam-hilbert-function
:::

Các độ dài này là hữu hạn. Theo @prop:hsam-graded-noetherian, mỗi $M_n$ hữu hạn sinh trên vành Artin $S_0$, nên nó có độ dài hữu hạn theo A6, @cor:flen-finitely-generated và @thm:flen-finite-length.

## Hiệu của các đa thức

Một hàm trên các số nguyên $n \ge 0$ gọi là một đa thức với $n$ đủ lớn khi nó trùng với một đa thức nào đó trong $\mathbb{Q}[n]$ với mọi $n$ đủ lớn. Khi đó đa thức này là duy nhất, vì hai đa thức trùng nhau tại vô hạn điểm thì bằng nhau. Với đa thức không, ta quy ước bậc là $-\infty$.

::: lemma lem:hsam-difference (Lấy tổng một đa thức)
Cho $h$ là một hàm từ các số nguyên $n \ge 0$ vào $\mathbb{Z}$, và giả sử $h(n + 1) - h(n)$ là một đa thức bậc $e$ với $n$ đủ lớn. Khi đó $h$ là một đa thức với $n$ đủ lớn. Bậc của nó là $e + 1$ nếu $e \ge 0$, và nhiều nhất là $0$ nếu $e = -\infty$.
:::

::: proof
Viết $\binom{n}{j} = n(n - 1) \cdots (n - j + 1)/j!$, một đa thức bậc $j$ theo $n$. Các đa thức $\binom{n}{0}, \dots, \binom{n}{e}$ có các bậc khác nhau $0, \dots, e$. Vậy hiệu này là $\sum_{j \le e} b_j \binom{n}{j}$ với $n$ đủ lớn, trong đó $b_j \in \mathbb{Q}$ và $b_e \ne 0$. Theo quy tắc Pascal, $\binom{n + 1}{j + 1} - \binom{n}{j + 1} = \binom{n}{j}$. Vậy $h(n) - \sum_j b_j \binom{n}{j + 1}$ là hằng với $n$ đủ lớn, và từ đó suy ra khẳng định.
:::

::: lean lem:hsam-difference
:::

## Định lý

::: theorem thm:hsam-hilbert (Định lý Hilbert)
Cho $S$ là một vành phân bậc với $S_0$ là vành Artin, được sinh như một $S_0$-đại số bởi $r$ phần tử của $S_1$. Cho $M$ là một $S$-môđun phân bậc hữu hạn sinh.

1. Có một đa thức $N \in \mathbb{Z}[t]$ với $\operatorname{HS}_M(t) = \dfrac{N(t)}{(1 - t)^r}$.
2. Có duy nhất một đa thức $P_M \in \mathbb{Q}[n]$ sao cho $H_M(n) = P_M(n)$ với mọi $n$ đủ lớn, và $\deg P_M \le r - 1$ nếu $P_M \ne 0$.
3. Nếu $P_M \ne 0$, giản ước các nhân tử $1 - t$ để viết $\operatorname{HS}_M(t) = g(t)/(1 - t)^c$ với $g(1) \ne 0$. Khi đó $c \ge 1$, $\deg P_M = c - 1$, và hệ số cao nhất của $P_M$ là $g(1)/(c - 1)!$.
:::

::: proof
Vành $S$ là Noether theo @prop:hsam-graded-noetherian, vì một vành Artin là Noether theo @thm:nart-akizuki.

*Phần 1.* Ta dùng quy nạp theo $r$. Nếu $r = 0$, thì $S = S_0$. Hữu hạn phần tử thuần nhất sinh ra $M$ trên $S_0$, nên $M_n = 0$ với $n$ đủ lớn và chuỗi là một đa thức.

Cho $r \ge 1$, cho $x \in S_1$ là phần tử cuối cùng trong $r$ phần tử sinh, và nhân với $x$. Cho $K$ là hạt nhân của $x \colon M \to M$ và đặt $L = M/xM$. Với mỗi $n \ge 0$, dãy
$$ 0 \longrightarrow K_n \longrightarrow M_n \xrightarrow{\ x\ } M_{n + 1} \longrightarrow L_{n + 1} \longrightarrow 0 $$ {#eq:hsam-four-term}
là khớp, và $L_0 = M_0$. Cả $K$ và $L$ đều là các $S$-môđun phân bậc hữu hạn sinh, với $K$ là vì $S$ Noether. Vì $x$ tác động lên chúng như số không, chúng là các môđun trên $S/xS$, và vành này được sinh bởi $r - 1$ phần tử bậc $1$ trên một thương của $S_0$. Thương đó là chính $S_0$, vì $xS$ không có phần bậc $0$. Theo tính cộng tính của độ dài (A6, @thm:flen-length-additive),
$$ H_M(n + 1) - H_M(n) = H_L(n + 1) - H_K(n) . $$ {#eq:hsam-difference}
Nhân với $t^{n + 1}$, lấy tổng theo $n \ge 0$, rồi cộng thêm $H_M(0) = H_L(0)$. Kết quả là
$$ (1 - t)\operatorname{HS}_M(t) = \operatorname{HS}_L(t) - t\operatorname{HS}_K(t) . $$
Theo giả thiết quy nạp, vế phải là một đa thức chia cho $(1 - t)^{r - 1}$, và ta được phần 1.

*Phần 2 và 3.* Giản ước các nhân tử như trong phần 3. Nếu $c \le 0$ hoặc $g = 0$, thì chuỗi là một đa thức, nên $H_M(n) = 0$ với $n$ đủ lớn và $P_M = 0$. Cho $c \ge 1$ và $g = \sum_j g_j t^j$ với $g(1) \ne 0$. Theo @eq:hsam-free-series,
$$ H_M(n) = \sum_j g_j \binom{n - j + c - 1}{c - 1} \qquad \text{với } n \ge \deg g . $$ {#eq:hsam-expansion}
Mỗi hệ số nhị thức là một đa thức theo $n$ có bậc $c - 1$ với hệ số cao nhất $1/(c - 1)!$. Vậy tổng này là một đa thức có hệ số của $n^{c - 1}$ bằng $\sum_j g_j/(c - 1)! = g(1)/(c - 1)! \ne 0$. Cuối cùng, $c \le r$.
:::

::: lean thm:hsam-hilbert
:::

Đa thức $P_M$ là **đa thức Hilbert** của $M$. Hệ số cao nhất của nó là dương khi $P_M \ne 0$, vì các giá trị $H_M(n)$ không âm. Với $n$ nhỏ, các giá trị $H_M(n)$ và $P_M(n)$ có thể khác nhau. Đa thức $\binom{i + c - 1}{c - 1}$ theo $i$ bằng không với $-c < i < 0$. Vậy @eq:hsam-expansion cho thấy chúng trùng nhau với mọi $n > \deg g - c$.

Giả thiết về bậc của các phần tử sinh là cần thiết. Nếu $S = k[x]$ được phân bậc với $x$ có bậc $2$, thì hàm Hilbert là $1, 0, 1, 0, \dots$, và đây không phải là một đa thức với $n$ đủ lớn.

## Ba ví dụ

*Một siêu mặt.* Cho $f \in k[x_1, \dots, x_r]$ là một dạng bậc $s \ge 1$, khác không, và $S = k[x_1, \dots, x_r]/(f)$. Phép nhân với $f$ là đơn ánh và nâng bậc lên $s$ đơn vị. Vậy các dạng bậc $n$ trong $(f)$ có cùng số chiều với các dạng bậc $n - s$, và
$$ \operatorname{HS}_S(t) = \frac{1 - t^s}{(1 - t)^r} = \frac{1 + t + \dots + t^{s - 1}}{(1 - t)^{r - 1}} . $$ {#eq:hsam-hypersurface-series}
Với mặt nón, $r = 3$ và $s = 2$, và $(1 + t)/(1 - t)^2$ khai triển thành $\sum_n (2n + 1)t^n$. @fig:hsam-series đọc phân thức này.

::: figure fig:hsam-series {fig=a7-hsam-series width=0.75}
Chuỗi Hilbert của mặt nón như một hàm hữu tỉ. Cấp $2$ của cực điểm cho bậc $1$ của đa thức Hilbert, và giá trị $2$ của tử số tại $t = 1$ cho hệ số cao nhất của nó.
:::

*Đường bậc ba xoắn.* Cho $S = k[x, y, z, w]/I$, trong đó $I$ được sinh bởi ba định thức con cấp $2$ của ma trận $\begin{pmatrix} x & y & z \\ y & z & w \end{pmatrix}$. Chúng cho các quan hệ $y^2 = xz$, $yz = xw$ và $z^2 = yw$. Mỗi lần dùng một quan hệ làm giảm bậc toàn phần theo $y$ và $z$. Vậy các đơn thức $x^a w^b$, $x^a y w^b$ và $x^a z w^b$ sinh ra $S$ như một không gian vectơ. Trong bậc $n$ có $(n + 1) + n + n = 3n + 1$ đơn thức như vậy. Ánh xạ $x \mapsto u^3$, $y \mapsto u^2 v$, $z \mapsto uv^2$, $w \mapsto v^3$ tôn trọng các quan hệ và gửi chúng tới $v^{3b}$, $v^{3b + 1}$ và $v^{3b + 2}$ nhân với các lũy thừa của $u$. Đây là các đơn thức khác nhau có bậc $3n$ theo $u, v$. Vậy chúng độc lập, và $H_S(n) = 3n + 1$ với mọi $n \ge 0$.

*Một đường thẳng với một điểm thêm vào.* Cho $S = k[x, y]/(x^2, xy)$. Bậc $0$ có cơ sở $1$, bậc $1$ có $x, y$, và bậc $n \ge 2$ có $y^n$. Vậy $H_S$ là $1, 2, 1, 1, \dots$, và $P_S = 1$ khác $H_S$ tại $n = 1$. Chuỗi là $1 + 2t + t^2/(1 - t) = (1 + t - t^2)/(1 - t)$. @fig:hsam-hilbert-plots vẽ đồ thị của ba hàm này.

::: figure fig:hsam-hilbert-plots {fig=a7-hsam-hilbert-plots width=0.9}
Các hàm Hilbert của mặt nón, của đường bậc ba xoắn và của $k[x, y]/(x^2, xy)$ vẽ thành các chấm, cùng các đa thức Hilbert vẽ thành các đường thẳng. Trong đồ thị thứ ba, chấm rỗng tại $n = 1$ nằm ngoài đường thẳng.
:::

## Đếm bằng máy

Với một iđêan $I$ được sinh bởi các đơn thức, các đơn thức nằm ngoài $I$ cho một cơ sở của $k[x_1, \dots, x_r]/I$ (A4, @prop:noeth-standard-basis), nên hàm Hilbert là một phép đếm.

::: algorithm alg:hsam-monomial (Hàm Hilbert của một iđêan đơn thức)
Đầu vào: số biến $r \ge 1$, các số mũ của những đơn thức sinh ra $I$, và một bậc $n \ge 0$. Đầu ra: $H(n)$ của $k[x_1, \dots, x_r]/I$, tức số đơn thức bậc $n$ mà không phần tử sinh nào chia hết.

```go file=examples/A7/hilbert/hilbert.go region=monomial
// divides reports whether the monomial a divides the monomial b.
func divides(a, b Monomial) bool {
    for i := range a {
        if a[i] > b[i] {
            return false
        }
    }
    return true
}

// Function counts the monomials of degree n >= 0 in r >= 1 variables that
// no generator divides.
func Function(r int, gens []Monomial, n int) int {
    m, count := make(Monomial, r), 0
    var fill func(i, left int)
    fill = func(i, left int) {
        m[i] = left
        if i == r-1 {
            for _, g := range gens {
                if divides(g, m) {
                    return
                }
            }
            count++
            return
        }
        for a := 0; a <= left; a++ {
            m[i] = a
            fill(i+1, left-a)
        }
    }
    fill(0, n)
    return count
}
```
:::

Điều này bao quát mọi iđêan thuần nhất $I$. Cố định một thứ tự toàn phần trên các đơn thức mà các tích tôn trọng: $m > m'$ kéo theo $mp > m'p$ với mọi đơn thức $p$. Cho $J$ được sinh bởi các đơn thức cao nhất của những dạng khác không trong $I$. Nếu $m$ là đơn thức cao nhất của một dạng $F \in I$, thì $mp$ là đơn thức cao nhất của $Fp \in I$. Vậy mọi đơn thức trong $J$ đều là đơn thức cao nhất của một dạng trong $I$.

Các đơn thức bậc $n$ nằm ngoài $J$ cho một cơ sở của phần bậc $n$ của thương theo $I$. Chúng độc lập, vì một tổ hợp khác không của chúng có đơn thức cao nhất nằm ngoài $J$, nên nó không thuộc $I$. Chúng cũng sinh ra phần này. Thật vậy, lấy một dạng bậc $n$, và cho $m$ là đơn thức lớn nhất của nó nằm trong $J$. Ta trừ đi một bội của một dạng trong $I$ có đơn thức cao nhất $m$. Khi đó đơn thức lớn nhất nằm trong $J$ nhỏ đi, hoặc không còn đơn thức nào như vậy. Chỉ có hữu hạn đơn thức bậc $n$, nên quá trình này kết thúc. Do đó các thương theo $I$ và theo $J$ có cùng một hàm Hilbert.

Với mặt nón và đường bậc ba xoắn, trước hết ta so sánh bậc toàn phần theo $y$ và $z$, rồi so sánh theo thứ tự từ điển. Phần tử sinh $y^2 - xz$ của mặt nón có đơn thức cao nhất $y^2$. Các quan hệ $y^2 = xz$, $yz = xw$ và $z^2 = yw$ của đường bậc ba xoắn có các đơn thức cao nhất $y^2$, $yz$ và $z^2$. Trong bậc $n$, iđêan $(y^2)$ để lại $2n + 1$ đơn thức của @eq:hsam-cone-basis, và $(y^2, yz, z^2)$ để lại $3n + 1$ đơn thức của ví dụ thứ hai. Đó là các số chiều đã tìm được cho các thương theo $I$. Một iđêan $J$ lớn hơn sẽ để lại ít đơn thức hơn, nên $J = (y^2)$ với mặt nón và $J = (y^2, yz, z^2)$ với đường bậc ba xoắn. Chương 13 biến điều này thành một phương pháp.

Chuỗi Hilbert được tính bằng một phép đệ quy. Đặt $R = k[x_1, \dots, x_r]$, cho $J$ là một iđêan đơn thức và $m$ là một đơn thức bậc $s$. Khi đó $(J : m)$ là iđêan gồm các $a$ với $am \in J$, và phép nhân với $m$ cho một dãy khớp từ $R/(J : m)$ tới $R/J$ tới $R/(J + (m))$. Ánh xạ thứ nhất là đơn ánh và nâng bậc lên $s$ đơn vị. Vậy các tử số trên $(1 - t)^r$ thỏa mãn
$$ N_{J + (m)}(t) = N_J(t) - t^s N_{(J : m)}(t) . $$ {#eq:hsam-numerator}
Nếu các đơn thức $m_i$ sinh ra $J$, thì các đơn thức $m_i/\gcd(m_i, m)$ sinh ra $(J : m)$. Vậy số phần tử sinh của mỗi iđêan ở vế phải kém danh sách của $J + (m)$ một phần tử, và phép đệ quy kết thúc.

::: algorithm alg:hsam-series (Tử số của chuỗi Hilbert)
Đầu vào: các số mũ của những đơn thức sinh ra $I$. Đầu ra: các hệ số của $N(t)$, trong đó $N(t)/(1 - t)^r$ là chuỗi Hilbert của $k[x_1, \dots, x_r]/I$.

```go file=examples/A7/hilbert/hilbert.go region=series
// Numerator returns the coefficients of N(t), where N(t)/(1-t)^r is the
// Hilbert series of the quotient by the ideal of the generators.
func Numerator(gens []Monomial) []int {
    if len(gens) == 0 {
        return []int{1}
    }
    last, rest := gens[len(gens)-1], gens[:len(gens)-1]
    degree := 0
    for _, a := range last {
        degree += a
    }
    colon := make([]Monomial, len(rest)) // the ideal (rest : last)
    for i, g := range rest {
        colon[i] = make(Monomial, len(g))
        for j := range g {
            colon[i][j] = max(g[j]-last[j], 0)
        }
    }
    p, q := Numerator(rest), Numerator(colon)
    out := make([]int, max(len(p), len(q)+degree))
    copy(out, p)
    for i, c := range q {
        out[i+degree] -= c
    }
    return out
}
```
:::

::: check chk:hsam-hilbert
1. Tìm chuỗi Hilbert và đa thức Hilbert của $k[x, y, z]/(f)$ với một dạng $f \ne 0$ bậc $3$.
2. Chạy phép đệ quy @eq:hsam-numerator bằng tay cho $(x^2, xy)$, và so sánh với ví dụ thứ ba.
3. Cho $S = k[x, y]/(x^2, y^2)$. Tìm $H_S$, $P_S$ và cấp $c$ của cực điểm.
:::
