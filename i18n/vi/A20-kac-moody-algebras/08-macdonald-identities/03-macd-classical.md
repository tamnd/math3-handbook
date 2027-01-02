---
title: "Euler, Jacobi, Gauss"
source: content/A20-kac-moody-algebras/08-macdonald-identities/03-macd-classical.md
source_hash: "99f93fc7"
translator: agent
reviewed_by: ""
---

Đặt các lũy thừa của một biến $q$ vào chỗ của $u$ và $v$. Khi đó tích ba cho các số ngũ giác của Euler, hai đồng nhất thức của Jacobi và một chuỗi theta của Gauss.

## Các phép thế

Mỗi phép thế dưới đây, trừ một phép thế trong chứng minh của @cor:macd-jacobi, gửi $u$ và $v$ đến các chuỗi không có số hạng hằng. Một phép thế như vậy là một đồng cấu vành, và nó giao hoán với tích vô hạn của @eq:macd-triple.

::: lemma lem:macd-substitution (Phép thế) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Cho $S$ là một vành giao hoán và cho $a, b \in qS[\![q]\!]$. Với $f = \sum c_{ij} u^i v^j$ trong $\mathbb{Z}[\![u, v]\!]$, đặt
$$ f(a, b) = \sum_{i, j \ge 0} c_{ij}\, a^i b^j \in S[\![q]\!] . $$
Tổng này được xác định, và $f \mapsto f(a, b)$ là một đồng cấu vành. Nó gửi vế trái của @eq:macd-triple đến tích vô hạn của ảnh các nhân tử, và gửi vế phải đến tổng của ảnh các số hạng.
:::

::: proof
Số hạng $a^i b^j$ nằm trong $q^{i+j}S[\![q]\!]$. Vậy hệ số của $q^N$ trong $f(a, b)$ chỉ dùng hữu hạn số hạng có $i + j \le N$, và tổng được xác định. Modulo $q^{N+1}$, $f(a, b)$ là giá trị tại $(a, b)$ của đa thức $f_N$, tổng các số hạng của $f$ có tổng bậc không quá $N$. Vì $(fg)_N$ và $f_N g_N$ chỉ khác nhau ở các số hạng có tổng bậc lớn hơn $N$, ánh xạ giữ nguyên các tích modulo $q^{N+1}$ với mọi $N$, nên nó giữ nguyên các tích. Mỗi nhân tử của @eq:macd-triple là $1 - m$ với một đơn thức $m$ có tổng bậc $2n - 1$ hoặc $2n$. Modulo các số hạng có tổng bậc lớn hơn $N$, tích là tích hữu hạn của các nhân tử có $2n - 1 \le N$. Ảnh của các nhân tử này trùng modulo $q^{N+1}$ với tích vô hạn của các ảnh, vì các ảnh còn lại bằng $1$ modulo $q^{N+1}$. Cùng lập luận đó dùng được cho tổng.
:::

Cùng chứng minh này dùng được cho vành $\mathbb{Z}[v][\![u]\!]$ và một phép thế $u \mapsto a \in qS[\![q]\!]$, $v \mapsto c \in S$: một số hạng $c_i(v) u^i$ đi đến $c_i(c) a^i \in q^iS[\![q]\!]$. Ngoài $S = \mathbb{Z}$, ta dùng vành $S = \mathbb{Z}[x, x^{-1}]$ các đa thức Laurent theo một biến $x$.

## Các số ngũ giác của Euler

::: corollary cor:macd-euler (Định lý số ngũ giác Euler) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Trong $\mathbb{Z}[\![q]\!]$,
$$ \varphi(q) = \prod_{n \ge 1} (1 - q^n) = \sum_{j \in \mathbb{Z}} (-1)^j q^{j(3j-1)/2} . $$ {#eq:macd-euler}
:::

::: proof
Đặt $u = q$ và $v = q^2$ trong @eq:macd-triple; @lem:macd-substitution cho phép làm điều này. Ba nhân tử trở thành $1 - q^{3n-2}$, $1 - q^{3n-1}$ và $1 - q^{3n}$. Khi $n$ chạy trên các $n \ge 1$, các số mũ $3n - 2$, $3n - 1$, $3n$ chạy qua mỗi số nguyên $m \ge 1$ đúng một lần. Vậy tích là $\varphi(q)$. Số hạng ứng với $j$ trở thành $(-1)^j q^{e}$ với
$$ e = T_j + 2T_{j-1} = \frac{j(j + 1)}{2} + j(j - 1) = \frac{j(3j - 1)}{2} . $$
:::

Các số mũ $g(j) = j(3j - 1)/2$ phân biệt: $g(j) = g(k)$ cho $(j - k)(3j + 3k - 1) = 0$, và $3j + 3k \ne 1$. Vậy các hệ số của $\varphi$ là $0$ và $\pm 1$, và hệ số của $q^{g(j)}$ là $(-1)^j$. Các số $g(j)$ với $j \ge 1$ là các số ngũ giác $1, 5, 12, 22, \dots$, và $g(-j) = j(3j + 1)/2 = g(j) + j$. Điều này cho các cặp của @eq:macd-euler-expansion: $g(j)$ và $g(-j)$ hơn kém nhau $j$, và cả hai có dấu $(-1)^j$. @fig:macd-pentagonal vẽ các số mũ trên parabol của chúng.

::: figure fig:macd-pentagonal {fig=a20-macd-pentagonal width=0.8}
Các số mũ $g(j) = j(3j - 1)/2$ của @eq:macd-euler với $|j| \le 5$, dưới dạng các điểm $(j, g(j))$ trên parabol $y = x(3x - 1)/2$. Các điểm tô đặc có dấu $+$, các điểm rỗng có dấu $-$. Hai điểm ứng với $j$ và $-j$ có độ cao hơn kém nhau $j$.
:::

## Hai đồng nhất thức của Jacobi

::: corollary cor:macd-jacobi (Các đồng nhất thức của Jacobi) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}

1. Trong $\mathbb{Z}[x, x^{-1}][\![q]\!]$,
$$ \prod_{n \ge 1} (1 - q^{2n})(1 - xq^{2n-1})(1 - x^{-1}q^{2n-1}) = \sum_{j \in \mathbb{Z}} (-1)^j x^j q^{j^2} . $$ {#eq:macd-jacobi-form}
2. Trong $\mathbb{Z}[\![q]\!]$,
$$ \varphi(q)^3 = \sum_{j \ge 0} (-1)^j (2j + 1)\, q^{j(j+1)/2} . $$ {#eq:macd-cube}
:::

::: proof
*Phần 1.* Đặt $u = qx$ và $v = q/x$. Đơn thức $u^i v^j$ đi đến $q^{i+j} x^{i-j}$, nên @lem:macd-substitution áp dụng được với $S = \mathbb{Z}[x, x^{-1}]$. Các nhân tử trở thành $1 - xq^{2n-1}$, $1 - x^{-1}q^{2n-1}$ và $1 - q^{2n}$. Số hạng ứng với $j$ trở thành $(-1)^j q^{T_j + T_{j-1}} x^{T_j - T_{j-1}} = (-1)^j q^{j^2} x^j$.

*Phần 2.* Ta không thể đặt $v = 1$ trong $\mathbb{Z}[\![u, v]\!]$: chẳng hạn, chuỗi $\sum_j v^j$ không có giá trị nào ở đó. Vậy ta làm việc trong vành con $\mathbb{Z}[v][\![u]\!]$ của @thm:macd-triple. Vành này là một miền nguyên, vì $\mathbb{Z}[v]$ là một miền nguyên.

Trước hết sắp xếp tổng. Ánh xạ $j \mapsto -1 - j$ là một song ánh từ $\{j \ge 0\}$ lên $\{j \le -1\}$, với $T_{-1-j} = T_j$ và $T_{-2-j} = T_{j+1} = T_{j-1} + 2j + 1$. Vậy các số hạng ứng với $j$ và $-1 - j$ cộng lại thành
$$ (-1)^j u^{T_j} v^{T_{j-1}} \big(1 - v^{2j+1}\big) = (1 - v) \cdot (-1)^j u^{T_j} v^{T_{j-1}} \big(1 + v + \dots + v^{2j}\big) . $$
Tiếp theo sắp xếp tích. Nhân tử với $n = 1$ của họ ở giữa là $1 - v$. Cho $G$ là tích của mọi nhân tử còn lại:
$$ G = \prod_{n \ge 1} (1 - u^n v^{n-1})(1 - u^n v^{n+1})(1 - u^n v^n) . $$
Mọi nhân tử của $G$ có bậc theo $u$ bằng $n \ge 1$, nên $G$ được xác định trong $\mathbb{Z}[v][\![u]\!]$. Bây giờ @eq:macd-triple trở thành $(1 - v)G = (1 - v)H$ với
$$ H = \sum_{j \ge 0} (-1)^j u^{T_j} v^{T_{j-1}} \big(1 + v + \dots + v^{2j}\big) . $$
Vì $1 - v \ne 0$ trong miền nguyên $\mathbb{Z}[v][\![u]\!]$, ta được $G = H$.

Bây giờ đặt $v = 1$. Ánh xạ $\mathbb{Z}[v][\![u]\!] \to \mathbb{Z}[\![u]\!]$ đặt $v = 1$ trong mỗi hệ số là một đồng cấu vành. Nó gửi $G$ đến tích của ảnh các nhân tử của nó, vì modulo $u^{N+1}$ chỉ các nhân tử có $n \le N$ mới đáng kể. Vậy $G$ đi đến $\varphi(u)^3$, và $H$ đi đến $\sum_{j \ge 0} (-1)^j (2j + 1) u^{T_j}$. Đổi tên $u$ thành $q$.
:::

Phần 1 là dạng của tích ba trong sách của Jacobi [@jacobi1829, §64, p. 180], ở đó nó có dạng lượng giác với $x = e^{2i\xi}$:
$$ \begin{aligned} \prod_{n \ge 1} \big(1 - 2q^{2n-1}\cos 2\xi + q^{4n-2}\big) &= \frac{1 - 2q\cos 2\xi + 2q^4\cos 4\xi - 2q^9\cos 6\xi + \cdots}{(1 - q^2)(1 - q^4)(1 - q^6)\cdots} . \end{aligned} $$
Với $x = -z$, phần 1 là đồng nhất thức thường được gọi là tích ba Jacobi. Phần 2 giải thích lập phương trong @eq:macd-cube-expansion: các số mũ là các số tam giác, và số lẻ $2j + 1$ đếm $2j + 1$ số hạng $v^{T_{j-1}}, \dots, v^{T_{j-1} + 2j}$, các số hạng này trở nên bằng nhau tại $v = 1$. Các số mũ $T_j$ phân biệt với $j \ge 0$, nên hệ số của $q^n$ trong $\varphi^3$ khác $0$ khi và chỉ khi $n$ là một số tam giác (@exr:macd-triangular).

Phần 2 cần đúng thứ tự của các bước: trước hết chia cho $1 - v$, sau đó đặt $v = 1$. Tại $v = 1$, cả hai vế của @eq:macd-triple bằng $0$, vì vế trái có nhân tử $1 - v$ và các số hạng ứng với $j$ và $-1 - j$ triệt tiêu nhau. Thông tin nằm trong thương. Hàm `TripleQuotient` nhân các nhân tử của $G$, và hàm `QuotientSum` cộng các số hạng của $H$.

```go file=examples/A20/macdonald/macdonald.go region=quotient
// TripleQuotient returns the triple product divided by its factor 1 - v, in Z[v][[u]] up to u^N. Every other
// factor has u-degree at least 1, so the coefficient of u^a is a finite product of polynomials in v.
func TripleQuotient(n int) UV {
    s := make(UV, n+1)
    s[0] = []int64{1}
    f := func(p, r int) { // multiply by 1 - u^p v^r with p >= 1
        for a := n; a >= p; a-- {
            c := s[a-p]
            if len(s[a]) < len(c)+r {
                s[a] = append(s[a], make([]int64, len(c)+r-len(s[a]))...)
            }
            for b, x := range c {
                s[a][b+r] = add(s[a][b+r], -x)
            }
        }
    }
    for k := 1; k <= n; k++ {
        f(k, k)
        f(k, k-1)
        f(k, k+1)
    }
    return s
}

// QuotientSum returns Σ_{j>=0} (-1)^j u^{j(j+1)/2} v^{j(j-1)/2} (1 + v + ... + v^{2j}) up to u^N.
func QuotientSum(n int) UV {
    s := make(UV, n+1)
    for j := 0; j*(j+1)/2 <= n; j++ {
        a, b := j*(j+1)/2, j*(j-1)/2
        if len(s[a]) < b+2*j+1 {
            s[a] = append(s[a], make([]int64, b+2*j+1-len(s[a]))...)
        }
        for i := 0; i <= 2*j; i++ {
            s[a][b+i] = add(s[a][b+i], sign(j))
        }
    }
    return s
}

// AtOne puts v = 1 and returns the series in u.
func (s UV) AtOne() Series {
    out := make(Series, len(s))
    for a, c := range s {
        for _, x := range c {
            out[a] = add(out[a], x)
        }
    }
    return out
}

```

Phép kiểm thử `TestJacobi` kiểm tra $G = H$ trong $\mathbb{Z}[v][\![u]\!]$ đến $u^{60}$. Nó cũng kiểm tra rằng $G$ tại $v = 1$ và vế phải của @eq:macd-cube đều bằng lập phương của $\varphi$ đến $q^{60}$.

## Một chuỗi theta của Gauss

::: corollary cor:macd-gauss (Gauss) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Trong $\mathbb{Z}[\![q]\!]$,
$$ \sum_{j \in \mathbb{Z}} (-1)^j q^{j^2} = \prod_{n \ge 1} \frac{1 - q^n}{1 + q^n} . $$ {#eq:macd-gauss}
:::

::: proof
Đặt $u = v = q$ trong @eq:macd-triple. Số hạng ứng với $j$ trở thành $(-1)^j q^{T_j + T_{j-1}} = (-1)^j q^{j^2}$. Tích trở thành
$$ \prod_{n \ge 1} (1 - q^{2n-1})^2 (1 - q^{2n}) = \varphi(q) \prod_{n \ge 1} (1 - q^{2n-1}) , $$
vì các nhân tử $1 - q^{2n-1}$ và $1 - q^{2n}$ cùng nhau chạy qua mọi nhân tử của $\varphi$. Còn phải chỉ ra rằng $\prod_{n \ge 1}(1 - q^{2n-1}) \prod_{n \ge 1}(1 + q^n) = 1$. Modulo $q^{N+1}$, ta có thể cắt cả hai tích tại $N$. Khi đó $1 + q^n = (1 - q^{2n})/(1 - q^n)$ cho
$$ \prod_{n \le N} (1 + q^n) = \frac{\prod_{n \le N} (1 - q^{2n})}{\prod_{n \le N} (1 - q^n)} \equiv \frac{1}{\prod_{m \le N,\ m \text{ lẻ}} (1 - q^m)} \pmod{q^{N+1}} , $$
vì các nhân tử $1 - q^{2n}$ với $2n \le N$ triệt tiêu các nhân tử chẵn ở mẫu, và các nhân tử còn lại bằng $1$ modulo $q^{N+1}$.
:::

Phép kiểm thử `TestClassical` kiểm tra @eq:macd-euler và @eq:macd-gauss đến $q^{60}$. Nó cũng tính các số phân hoạch $p(n)$ từ $\varphi(q) \sum_n p(n) q^n = 1$, và được $p(60) = 966467$.

::: check chk:macd-classical

1. Phép thế nào cho $u$ và $v$ cho ra $\sum_j (-1)^j q^{j(5j-3)/2}$ ở vế phải của @eq:macd-triple? Viết tích tương ứng.
2. Vì sao @lem:macd-substitution không cho phép $u = v = 1$?
:::
