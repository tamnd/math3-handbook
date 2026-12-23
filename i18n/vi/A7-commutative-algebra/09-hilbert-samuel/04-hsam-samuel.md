---
title: "Hàm Hilbert-Samuel"
source: content/A7-commutative-algebra/09-hilbert-samuel/04-hsam-samuel.md
source_hash: "f16046c2"
translator: agent
reviewed_by: ""
---

Từ đây đến cuối chương, $(A, \mathfrak{m}, k)$ là một vành địa phương Noether. Nó không có phép phân bậc, nhưng độ dài của các thương $A/\mathfrak{m}^n$ đếm nó theo từng tầng. Sẽ có ích nếu ta cho phép các iđêan khác ngoài $\mathfrak{m}$.

::: definition def:hsam-ideal-of-definition (Iđêan định nghĩa)
Một **iđêan định nghĩa** của $(A, \mathfrak{m}, k)$ là một iđêan $\mathfrak{q}$ sao cho $\mathfrak{m}^N \subseteq \mathfrak{q} \subseteq \mathfrak{m}$ với một $N \ge 1$ nào đó.
:::

::: lean def:hsam-ideal-of-definition
:::

Với một iđêan $\mathfrak{q} \subseteq \mathfrak{m}$, các điều sau tương đương.

1. Iđêan $\mathfrak{q}$ là một iđêan định nghĩa.
2. Ta có $\operatorname{rad}(\mathfrak{q}) = \mathfrak{m}$, hay cũng vậy, $\mathfrak{m}$ là iđêan nguyên tố duy nhất chứa $\mathfrak{q}$.
3. Vành $A/\mathfrak{q}$ là Artin, hay cũng vậy, $\ell(A/\mathfrak{q})$ hữu hạn.

Nếu $\mathfrak{m}^N \subseteq \mathfrak{q}$, thì một iđêan nguyên tố chứa $\mathfrak{q}$ cũng chứa $\mathfrak{m}^N$, nên nó chứa $\mathfrak{m}$. Căn là giao của các iđêan nguyên tố chứa $\mathfrak{q}$ (@cor:prsp-radical-primes), nên từ 1 suy ra 2. Trong 2, một lũy thừa của $\mathfrak{m}$ nằm trong $\mathfrak{q}$ theo @prop:nart-radical-power. Hơn nữa, 2 nói rằng vành Noether $A/\mathfrak{q} \ne 0$ có số chiều $0$, và đó là 3 theo @thm:nart-akizuki.

Chẳng hạn, $\mathfrak{q} = (x^2, y^2)$ là một iđêan định nghĩa của $A = k[x, y]_{(x, y)}$, vì $\mathfrak{m}^3 \subseteq \mathfrak{q}$. Các độ dài của nó là $\ell(A/\mathfrak{q}^n) = 2n(n + 1)$ (@exr:hsam-independent).

## Độ dài là đa thức

::: theorem thm:hsam-samuel (Định lý Samuel)
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương Noether, $\mathfrak{q}$ là một iđêan định nghĩa được sinh bởi $r$ phần tử, và $M$ là một $A$-môđun hữu hạn sinh. Khi đó $\ell(M/\mathfrak{q}^nM)$ hữu hạn với mọi $n \ge 0$. Có duy nhất một đa thức $\chi_{\mathfrak{q}, M} \in \mathbb{Q}[n]$ với
$$ \chi_{\mathfrak{q}, M}(n) = \ell(M/\mathfrak{q}^nM) \qquad \text{với mọi số đủ lớn } n , $$
và bậc của nó nhiều nhất là $r$.
:::

::: proof
Theo @lem:hsam-associated-graded, vành $\operatorname{gr}_{\mathfrak{q}}(A)$ được sinh bởi $r$ phần tử bậc $1$ trên $A/\mathfrak{q}$, một vành Artin, và $\operatorname{gr}_{\mathfrak{q}}(M)$ hữu hạn sinh trên nó. Vậy @thm:hsam-hilbert áp dụng được. Hàm $H(n) = \ell(\mathfrak{q}^nM/\mathfrak{q}^{n + 1}M)$ có các giá trị hữu hạn, và nó là một đa thức với $n$ đủ lớn, có bậc nhiều nhất $r - 1$. Ở đây độ dài trên $A/\mathfrak{q}$ và trên $A$ là như nhau, vì các môđun con là như nhau. Xích $M \supseteq \mathfrak{q}M \supseteq \dots \supseteq \mathfrak{q}^nM$ và tính cộng tính cho
$$ \ell(M/\mathfrak{q}^nM) = \sum_{i = 0}^{n - 1} \ell(\mathfrak{q}^iM/\mathfrak{q}^{i + 1}M) = \sum_{i = 0}^{n - 1} H(i) . $$ {#eq:hsam-sum}
Vậy độ dài này hữu hạn, và hiệu của nó từ $n$ tới $n + 1$ là $H(n)$. Theo @lem:hsam-difference, nó là một đa thức với $n$ đủ lớn, có bậc nhiều nhất $r$.
:::

::: lean thm:hsam-samuel
:::

::: definition def:hsam-samuel-function (Hàm Hilbert-Samuel)
Trong tình huống của @thm:hsam-samuel, hàm $n \mapsto \ell(M/\mathfrak{q}^nM)$ là **hàm Hilbert-Samuel** của $M$ đối với $\mathfrak{q}$, và $\chi_{\mathfrak{q}, M}$ là **đa thức Hilbert-Samuel**. Khi $M = A$ và $\mathfrak{q} = \mathfrak{m}$, ta nói về hàm và đa thức của $A$.
:::

::: lean def:hsam-samuel-function
:::

Bây giờ có hai hàm. Hàm Hilbert của $\operatorname{gr}_{\mathfrak{m}}(A)$ cho kích thước của mỗi tầng. Hàm Hilbert-Samuel cộng dồn các tầng, nên bậc của nó cao hơn một đơn vị khi các tầng không triệt tiêu với $n$ đủ lớn. Một đẳng thức đa thức với $n$ đủ lớn không nhất thiết đúng tại $n = 0$, nơi độ dài luôn bằng $0$.

::: proposition prop:hsam-independent (Bậc không phụ thuộc vào iđêan)
Cho $M$ là một $A$-môđun hữu hạn sinh. Bậc của $\chi_{\mathfrak{q}, M}$ là như nhau với mọi iđêan định nghĩa $\mathfrak{q}$ của $A$. Nếu $M \ne 0$, bậc này ít nhất là $0$.
:::

::: proof
Cho $\mathfrak{m}^N \subseteq \mathfrak{q} \subseteq \mathfrak{m}$. Khi đó $\mathfrak{m}^{Nn}M \subseteq \mathfrak{q}^nM \subseteq \mathfrak{m}^nM$ với mọi $n$, nên với $n$ đủ lớn
$$ \chi_{\mathfrak{m}, M}(n) \le \chi_{\mathfrak{q}, M}(n) \le \chi_{\mathfrak{m}, M}(Nn) . $$
Hai đa thức ở ngoài có cùng bậc, và không đa thức nào trong ba đa thức nhận giá trị âm với $n$ đủ lớn. Vậy đa thức ở giữa cũng có bậc đó. Nếu $M \ne 0$, thì $M \ne \mathfrak{q}M$ theo bổ đề Nakayama (A6, @thm:jrad-nakayama). Vậy các độ dài ít nhất là $1$ với $n \ge 1$, và đa thức khác không.
:::

::: lean prop:hsam-independent
:::

Ta viết $d(M)$ cho bậc này. Vậy $d(M) \ge 0$ với $M \ne 0$, và $d(0) = -\infty$.

## Siêu mặt tại một điểm

::: proposition prop:hsam-hypersurface-lengths (Độ dài với một siêu mặt)
Cho $k$ là một trường và $r \ge 1$.

1. Với $R = k[x_1, \dots, x_r]_{(x_1, \dots, x_r)}$, độ dài của $R/\mathfrak{M}^n$ là $\binom{n + r - 1}{r}$ với mọi $n \ge 0$.
2. Cho $A = R/(f)$, trong đó $f$ là một đa thức khác không có cấp $s \ge 1$. Khi đó $\ell(A/\mathfrak{m}^n) = \binom{n + r - 1}{r} - \binom{n - s + r - 1}{r}$ với $n \ge s$, và $\ell(A/\mathfrak{m}^n) = \binom{n + r - 1}{r}$ với $n \le s$.
:::

::: proof
1. Theo @eq:hsam-gr-regular, tầng $\mathfrak{M}^i/\mathfrak{M}^{i + 1}$ có số chiều $\binom{i + r - 1}{r - 1}$. Tổng theo $i < n$ là $\binom{n + r - 1}{r}$, theo quy tắc Pascal và quy nạp.
2. Theo @lem:hsam-lowest-form, tầng $\mathfrak{m}^i/\mathfrak{m}^{i + 1}$ là phần bậc $i$ của $k[x_1, \dots, x_r]/(f_s)$. Số chiều của nó là số dạng bậc $i$ trừ đi số dạng bậc $i - s$. Lấy tổng theo $i < n$ như trong phần 1.
:::

::: lean prop:hsam-hypersurface-lengths
:::

Với một đường cong phẳng, $r = 2$ và $\binom{n + 1}{2} - \binom{n - s + 1}{2} = sn - \binom{s}{2}$. Vậy
$$ \ell(A/\mathfrak{m}^n) = sn - \binom{s}{2} \qquad \text{với } n \ge s . $$ {#eq:hsam-curve-length}
Đường cong nút và đường cong lùi có $s = 2$. Các tầng của chúng là $1, 2, 2, 2, \dots$, và độ dài là $2n - 1$ với mọi $n \ge 1$ (@fig:hsam-samuel). Tại $n = 0$, độ dài là $0$ chứ không phải $-1$. Với mặt nón, $r = 3$ và $s = 2$, và các tầng $1, 3, 5, \dots$ cộng lại thành $\ell(A/\mathfrak{m}^n) = n^2$. Các bậc $1$ và $2$ là số chiều của các đường cong và của mặt.

::: figure fig:hsam-samuel {fig=a7-hsam-samuel width=0.65}
Độ dài của $A/\mathfrak{m}^n$ với đường cong nút. Bậc thang đầu tiên có độ cao $1$, và mỗi bậc thang sau đó có độ cao $2$, nên các giá trị là $2n - 1$ từ $n = 1$ trở đi.
:::

::: algorithm alg:hsam-samuel (Hàm Hilbert-Samuel của một đường cong phẳng)
Đầu vào: một đa thức khác không $f \in k[x, y]$ với $f(0, 0) = 0$, dưới dạng một bảng các hệ số, và một số nguyên $n \ge 0$. Đầu ra: độ dài của $A/\mathfrak{m}^n$ với vành địa phương $A$ của đường cong $f = 0$ tại gốc tọa độ. Tầng thứ $i$ có độ dài $\min(i + 1, s)$, trong đó $s$ là cấp của $f$.

```go file=examples/A7/hilbert/hilbert.go region=samuel
// Curve holds the nonzero coefficients of f, with the key {i, j} for x^i y^j.
type Curve map[[2]int]int

// Order returns the least degree of a term of f, for f not zero.
func Order(f Curve) int {
    s := -1
    for m, c := range f {
        if d := m[0] + m[1]; c != 0 && (s < 0 || d < s) {
            s = d
        }
    }
    return s
}

// Samuel returns the length of A/m^n for the local ring A of the curve
// f = 0 at the origin, for f not zero with f(0, 0) = 0.
func Samuel(f Curve, n int) int {
    s, total := Order(f), 0
    for i := 0; i < n; i++ {
        total += min(i+1, s)
    }
    return total
}
```
:::

::: check chk:hsam-samuel
1. Với đường cong lùi, tìm $\ell(A/\mathfrak{q}^n)$ khi $\mathfrak{q} = (x)$, và kiểm tra @prop:hsam-independent.
2. Tính hàm Hilbert-Samuel của $\mathbb{Z}_{(p)}$, và của $k[x]/(x^3)$.
3. Số $\ell(A/\mathfrak{m}^n)$ bằng bao nhiêu với đường cong $x^3 + y^3 = x^5$ tại gốc tọa độ?
:::
