---
title: Các đa thức chia đường tròn
source: content/A5-galois-theory/07-cyclotomic/02-cycl-polynomials.md
source_hash: "dca09fc3"
translator: agent
reviewed_by: ""
---

Đa thức tối tiểu của $\zeta_n$ phải nhận $\zeta_n$ làm nghiệm, và mọi nghiệm của nó là một liên hợp của $\zeta_n$. Dự đoán tự nhiên là tích các $x - \zeta$ trên các căn nguyên thủy bậc $n$ $\zeta$. Mục này dựng tích đó và chỉ ra rằng các hệ số của nó là số nguyên.

## Định nghĩa và công thức tích

::: definition def:cycl-cyclotomic-polynomial (Đa thức chia đường tròn)
Cho $n \geq 1$. **Đa thức chia đường tròn** thứ $n$ là
$$ \Phi_n(x) = \prod_{\substack{1 \leq a \leq n \\ \gcd(a, n) = 1}} (x - \zeta_n^a) , $$
tích các $x - \zeta$ trên các căn nguyên thủy bậc $n$ của đơn vị $\zeta$ trong $\mathbb{C}$.
:::

::: lean def:cycl-cyclotomic-polynomial
:::

Vậy $\Phi_n$ là đa thức monic bậc $\varphi(n)$. Với một số nguyên tố $p$, mọi căn bậc $p$ của đơn vị khác 1 đều nguyên thủy, nên
$$ \Phi_p(x) = \frac{x^p - 1}{x - 1} = x^{p-1} + x^{p-2} + \dots + x + 1 . $$
Đây là đa thức của A4 (@prop:irrt-cyclotomic-prime). Ngoài ra $\Phi_1 = x - 1$, $\Phi_2 = x + 1$ và $\Phi_4 = (x - i)(x + i) = x^2 + 1$.

::: proposition prop:cycl-product (Công thức tích)
Với mọi $n \geq 1$,
$$ x^n - 1 = \prod_{d \mid n} \Phi_d(x) . $$
:::

::: proof
Trong $\mathbb{C}$, $x^n - 1$ là tích các $x - a$ trên $n$ căn của đơn vị $a$. Mỗi căn $a$ có một cấp $d$ với $d \mid n$, và khi đó $a$ là một căn nguyên thủy bậc $d$ của đơn vị. Ngược lại, mỗi căn nguyên thủy bậc $d$ với $d \mid n$ là một căn bậc $n$. Nhóm các nhân tử $x - a$ theo cấp của $a$ cho tích các $\Phi_d$.
:::

::: lean prop:cycl-product
:::

So sánh bậc cho $\sum_{d \mid n} \varphi(d) = n$, lại chính là @prop:cos-phi-sum. Với $n = 12$, công thức có dạng
$$ x^{12} - 1 = \Phi_1\Phi_2\Phi_3\Phi_4\Phi_6\Phi_{12} = (x - 1)(x + 1)(x^2 + x + 1)(x^2 + 1)(x^2 - x + 1)(x^4 - x^2 + 1) . $$
@fig:cycl-divisors đặt các nhân tử này lên các ước của 12. Đa thức $x^d - 1$ với $d \mid 12$ là tích các nhân tử tại $d$ và ở dưới nó.

::: figure fig:cycl-divisors {fig=a5-cycl-divisors width=0.9}
Các ước của 12, sắp theo quan hệ chia hết, với $\Phi_d$ tại mỗi ước $d$. Các nhân tử ở dưới và tại $d$ nhân với nhau thành $x^d - 1$. Chẳng hạn $x^6 - 1 = \Phi_1\Phi_2\Phi_3\Phi_6$, tập được tô ở dưới 6.
:::

## Hệ số nguyên

Định nghĩa của $\Phi_n$ dùng số phức, nhưng các ví dụ có hệ số nguyên. Công thức tích giải thích vì sao.

::: theorem thm:cycl-integer-coeffs (Các đa thức chia đường tròn có hệ số nguyên)
Với mọi $n \geq 1$, $\Phi_n$ là một đa thức monic trong $\mathbb{Z}[x]$.
:::

::: proof
Quy nạp mạnh theo $n$. Với $n = 1$, $\Phi_1 = x - 1$. Cho $n > 1$, và giả sử $\Phi_d \in \mathbb{Z}[x]$ với mọi $d < n$. Theo @prop:cycl-product, $x^n - 1 = \Phi_n g$ với
$$ g = \prod_{d \mid n, \ d < n} \Phi_d . $$
Theo giả thiết quy nạp, $g$ là monic với hệ số nguyên. Phép chia cho một đa thức monic không cần chia các hệ số. Vậy có $q, r \in \mathbb{Z}[x]$ với $x^n - 1 = qg + r$ và $\deg r < \deg g$. Trong $\mathbb{C}[x]$, thương và dư là duy nhất, và $x^n - 1 = \Phi_n g + 0$. Vậy $\Phi_n = q$, nằm trong $\mathbb{Z}[x]$.
:::

::: lean thm:cycl-integer-coeffs
:::

Chứng minh là một thuật toán. Bắt đầu từ $x^n - 1$ và chia cho $\Phi_d$ với mỗi ước thực sự $d$ của $n$, ước nhỏ nhất trước. Mỗi phép chia đều chia hết và ở lại trong $\mathbb{Z}[x]$.

::: algorithm alg:cycl-phi (Các đa thức chia đường tròn bằng phép chia)
1. $f \gets x^n - 1$
2. với mỗi ước $d$ của $n$ với $d < n$:
3. | tính $\Phi_d$ bằng thuật toán này, và thay $f$ bằng thương $f/\Phi_d$
4. trả về $f$, chính là $\Phi_n$
:::

```go file=examples/A5/cyclotomic/cyclotomic.go region=phi
var memo = map[int]zpoly.Poly{}

// Phi returns the cyclotomic polynomial Phi_n over Z. Since x^n - 1 is the
// product of Phi_d over the divisors d of n, Phi_n is x^n - 1 divided by
// Phi_d for each proper divisor d. Each Phi_d is monic, so each division
// is exact over Z and leaves integer coefficients.
func Phi(n int) zpoly.Poly {
    if f, ok := memo[n]; ok {
        return f
    }
    f := zpoly.Monomial(1, n).Sub(zpoly.New(1)) // x^n - 1
    for d := 1; d < n; d++ {
        if n%d == 0 {
            q, r, err := zpoly.DivModMonic(f, Phi(d))
            if err != nil || !r.IsZero() {
                panic("cyclotomic: inexact division")
            }
            f = q
        }
    }
    memo[n] = f
    return f
}
```

Hàm giữ mỗi $\Phi_d$ trong một bảng, để mỗi $\Phi_d$ chỉ được tính một lần. Các hệ số là các số nguyên lớn từ gói `zpoly` của A4. Phép thử `TestTable` kiểm tra bảng dưới đây, và `TestProduct` kiểm tra bậc $\varphi(n)$ và công thức tích với $n \leq 60$.

| $n$ | $\Phi_n(x)$ | $n$ | $\Phi_n(x)$ |
| --- | --- | --- | --- |
| 1 | $x - 1$ | 7 | $x^6 + x^5 + x^4 + x^3 + x^2 + x + 1$ |
| 2 | $x + 1$ | 8 | $x^4 + 1$ |
| 3 | $x^2 + x + 1$ | 9 | $x^6 + x^3 + 1$ |
| 4 | $x^2 + 1$ | 10 | $x^4 - x^3 + x^2 - x + 1$ |
| 5 | $x^4 + x^3 + x^2 + x + 1$ | 11 | $x^{10} + x^9 + \dots + x + 1$ |
| 6 | $x^2 - x + 1$ | 12 | $x^4 - x^2 + 1$ |

Hai quy luật trong bảng đúng tổng quát. Với một lũy thừa của số nguyên tố, $\Phi_{p^k}(x) = \Phi_p(x^{p^{k-1}})$, như $\Phi_8 = \Phi_2(x^4)$ và $\Phi_9 = \Phi_3(x^3)$. Với $m > 1$ lẻ, $\Phi_{2m}(x) = \Phi_m(-x)$, như với $\Phi_6$ và $\Phi_{10}$. Cả hai đều suy ra bằng cách so sánh các nghiệm, như @exr:cycl-small-phi yêu cầu.

Mọi $\Phi_n$ với $n \geq 2$ đều có hệ số đối xứng: dãy hệ số đọc ngược cũng như đọc xuôi. Thay $x = 0$ vào công thức tích: $-1 = \prod_{d \mid n} \Phi_d(0)$ với $\Phi_1(0) = -1$. Quy nạp theo $n$ cho $\Phi_n(0) = 1$ với $n \geq 2$. Khi đó đa thức đảo ngược $x^{\varphi(n)}\Phi_n(1/x)$ có hệ số cao nhất bằng 1, và các nghiệm của nó là nghịch đảo của các căn nguyên thủy. Đó lại là các căn nguyên thủy, nên đa thức đảo ngược là $\Phi_n$.

## Các hệ số lớn hơn

Trong bảng, mọi hệ số đều là $0$, $1$ hoặc $-1$. Quy luật này kéo dài khá lâu (@fig:cycl-phi-table), rồi nó bị phá vỡ.

::: figure fig:cycl-phi-table {fig=a5-cycl-phi-table width=0.95}
Các hệ số của $\Phi_n$ với $n \leq 30$, mỗi hàng ứng với một $n$, bắt đầu từ hệ số tự do ở bên trái. Ô đậm là $1$, ô nhạt là $-1$ và ô trống là 0. Bên dưới là các hệ số đầu tiên của $\Phi_{105}$, với hệ số $-2$ tại $x^7$ được đánh dấu.
:::

::: proposition prop:cycl-phi105 (Một hệ số có giá trị tuyệt đối 2) {lean="none: phát biểu là phép tính các hệ số của một đa thức bậc 48, được để lại cho một lượt sau"}
Các hệ số của $\Phi_{105}$ tại $x^7$ và tại $x^{41}$ đều bằng $-2$.
:::

::: proof
Cho $N$ là tích các $x^m - 1$ với $m = 105, 3, 5, 7$, và $D$ là tích với $m = 1, 15, 21, 35$. Theo @prop:cycl-product, mỗi $x^m - 1$ là tích các $\Phi_d$ với $d \mid m$. Một ước $d$ của 105 khác 105 chia hết số các số ở tử bằng số các số ở mẫu. Chẳng hạn $d = 3$ chia hết 105 và 3 ở trên, và 15 và 21 ở dưới. Vậy $\Phi_{105} = N/D$.

Bây giờ ta tính modulo $x^8$. Ở đó $x^m - 1 \equiv -1$ khi $m \geq 8$. Các dấu triệt tiêu nhau, và
$$ \Phi_{105} \equiv \frac{(1 - x^3)(1 - x^5)(1 - x^7)}{1 - x} \equiv (1 - x^3 - x^5 - x^7)(1 + x + \dots + x^7) \pmod{x^8} . $$
Hệ số của $x^7$ ở vế phải là $1 - 1 - 1 - 1 = -2$. Vì $\Phi_{105}$ có hệ số đối xứng và có bậc $\varphi(105) = 48$, hệ số tại $x^{48 - 7} = x^{41}$ cũng bằng $-2$.
:::

Cùng phép tính đó cho $\Phi_{105} = 1 + x + x^2 - x^5 - x^6 - 2x^7 - \dots$. Số $105 = 3 \cdot 5 \cdot 7$ là số $n$ nhỏ nhất có ba ước nguyên tố lẻ phân biệt. Phép thử `TestPhi105` kiểm tra rằng mọi $\Phi_n$ với $n < 105$ có hệ số trong $\{-1, 0, 1\}$, và rằng $\Phi_{105}$ có $-2$ tại đúng $x^7$ và $x^{41}$.

::: check chk:cycl-polynomials
1. Dùng công thức tích để tính $\Phi_{15}$ từ $x^{15} - 1$.
2. $\Phi_n(1)$ bằng bao nhiêu với $n = 2, 3, 4, 6$?
3. Vì sao chứng minh của @thm:cycl-integer-coeffs cần ước $g$ là monic?
:::
