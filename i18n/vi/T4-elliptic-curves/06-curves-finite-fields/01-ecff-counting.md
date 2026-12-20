---
title: Đếm điểm
source: content/T4-elliptic-curves/06-curves-finite-fields/01-ecff-counting.md
source_hash: "9e27c6a0"
translator: agent
reviewed_by: ""
---

Trong chương này, $q = p^k$ là một lũy thừa của số nguyên tố $p$, và $E$ là một đường cong eliptic trên $\mathbb{F}_q$ (@def:glaw-elliptic-curve). Nhóm $E(\mathbb{F}_q)$ là hữu hạn. Mỗi $x \in \mathbb{F}_q$ cho nhiều nhất hai điểm, nên $\#E(\mathbb{F}_q) \le 2q + 1$. Mục này đếm các điểm trên một trường nguyên tố.

## Phép đếm bằng ký hiệu Legendre

Với số nguyên tố lẻ $p$ và số nguyên $a$, ta viết $\left(\frac{a}{p}\right)$ cho ký hiệu Legendre (@def:qres-legendre). Nó bằng $0$ khi $p \mid a$, và nếu không thì bằng $1$ hoặc $-1$ tùy theo $a$ có hay không là một số chính phương modulo $p$. Một số chính phương khác không $a$ có đúng hai căn bậc hai.

::: proposition prop:ecff-legendre-count (Phép đếm bằng ký hiệu Legendre)
Cho $p$ là một số nguyên tố lẻ và $E$ là một đường cong eliptic trên $\mathbb{F}_p$ với phương trình $[a_1, a_2, a_3, a_4, a_6]$. Đặt $f(x) = 4x^3 + b_2x^2 + 2b_4x + b_6$, với $b_2, b_4, b_6$ như trong @def:glaw-discriminant. Khi đó
$$ \#E(\mathbb{F}_p) = p + 1 + \sum_{x \in \mathbb{F}_p} \left(\frac{f(x)}{p}\right) . $$ {#eq:ecff-legendre-count}
Với $y^2 = x^3 + ax + b$, tổng này là tổng của $\left(\frac{x^3 + ax + b}{p}\right)$.
:::

::: proof
Nhân phương trình với 4 và bổ sung bình phương ở vế trái. Với $b_2 = a_1^2 + 4a_2$, $b_4 = 2a_4 + a_1a_3$ và $b_6 = a_3^2 + 4a_6$ lấy từ @def:glaw-discriminant, phương trình trở thành
$$ (2y + a_1x + a_3)^2 = 4x^3 + b_2x^2 + 2b_4x + b_6 = f(x) . $$
Vì 2 khả nghịch, với mỗi $x$ cố định, $y \mapsto 2y + a_1x + a_3$ là một song ánh của $\mathbb{F}_p$. Vậy số điểm afin có tọa độ thứ nhất $x$ bằng số nghiệm $Y$ của $Y^2 = f(x)$. Có hai nghiệm khi $f(x)$ là một số chính phương khác không, một nghiệm khi $f(x) = 0$ và không có nghiệm nào trong trường hợp còn lại. Trong mỗi trường hợp, số nghiệm là $1 + \left(\frac{f(x)}{p}\right)$. Lấy tổng trên $p$ giá trị của $x$ và thêm $O$, ta được @eq:ecff-legendre-count. Với $y^2 = x^3 + ax + b$, ta có $f = 4(x^3 + ax + b)$, và $\left(\frac{4}{p}\right) = 1$ (@prop:qres-multiplicative).
:::

Với $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$, các giá trị của $x^3 + x + 1$ tại $x = 0, 1, 2, 3, 4$ là $1, 3, 1, 1, 4$, như trong @ex:glaw-f5-points. Các số chính phương modulo 5 là $1$ và $4$, nên các ký hiệu là $1, -1, 1, 1, 1$. Tổng bằng 3, và $\#E(\mathbb{F}_5) = 6 + 3 = 9$.

Ký hiệu $\left(\frac{f(x)}{p}\right)$ hành xử gần giống một dấu ngẫu nhiên. Vậy tổng phải nhỏ so với $p$, và $\#E(\mathbb{F}_p)$ phải gần $p + 1$. Phần còn lại của chương đo sai số này.

Với một đường cong eliptic $E$ trên $\mathbb{F}_q$, sai số là $a = q + 1 - \#E(\mathbb{F}_q)$. Với một đường cong có hệ số nguyên và một số nguyên tố $p$ mà tại đó đường cong có rút gọn tốt (@def:tors-good-reduction), ta viết $a_p = p + 1 - \#\tilde{E}(\mathbb{F}_p)$. Theo @eq:ecff-legendre-count, $a_p = -\sum_x \left(\frac{f(x)}{p}\right)$ với $p$ lẻ. @sec:ecff-frobenius đặt cho $a$ tên gọi đúng của nó, vết Frobenius.

## Hai bảng

Xét $y^2 = x^3 - x$ và $y^2 = x^3 + 1$. Biệt thức của chúng là $64$ và $-432$, nên đường cong thứ nhất là một đường cong eliptic trên $\mathbb{F}_p$ khi $p$ lẻ, và đường cong thứ hai khi $p \ge 5$. Bảng liệt kê $\#E(\mathbb{F}_p)$ và $a_p$ với $p \le 23$.

| $p$ | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| $\#E(\mathbb{F}_p)$ với $x^3 - x$ | 4 | 8 | 8 | 12 | 8 | 16 | 20 | 24 |
| $a_p$ với $x^3 - x$ | 0 | $-2$ | 0 | 0 | 6 | 2 | 0 | 0 |
| $\#E(\mathbb{F}_p)$ với $x^3 + 1$ | | 6 | 12 | 12 | 12 | 18 | 12 | 24 |
| $a_p$ với $x^3 + 1$ | | 0 | $-4$ | 0 | 2 | 0 | 8 | 0 |

Có hai quy luật nổi bật. Với $y^2 = x^3 - x$, số điểm bằng $p + 1$ tại $p = 3, 7, 11, 19, 23$, tức các số nguyên tố có $p \equiv 3 \pmod 4$. Với $y^2 = x^3 + 1$, số điểm bằng $p + 1$ tại $p = 5, 11, 17, 23$, tức các số nguyên tố có $p \equiv 2 \pmod 3$. @sec:ecff-supersingular chứng minh cả hai quy luật. Tại các số nguyên tố khác, sai số không bao giờ lớn: $|a_p| \le 8$ khi $p \le 23$. Chặn Hasse $|a_p| \le 2\sqrt{p}$ cho phép $|a_{19}| \le 8.7$, và $a_{19} = 8$ đã sát chặn này.

Các giá trị này cũng cho số điểm của các đường cong rút gọn từ các đường cong trên $\mathbb{Q}$. Với $y^2 = x^3 + 1$, @ex:tors-x3-plus-1-reduction đã tìm được 6 điểm tại $p = 5$ và 12 điểm tại $p = 7$, như trong bảng.

## Thuật toán

::: algorithm alg:ecff-count (Đếm điểm bằng ký hiệu Legendre)
Đầu vào: một số nguyên tố lẻ $p$ và các số nguyên $a_1, a_2, a_3, a_4, a_6$.
1. tính $b_2$, $b_4$, $b_6$ và các hệ số của $f(x) = 4x^3 + b_2x^2 + 2b_4x + b_6$ modulo $p$
2. $n \gets p + 1$
3. với $x = 0, 1, \dots, p - 1$:
4. | $n \gets n + \left(\frac{f(x)}{p}\right)$, theo tiêu chuẩn Euler
5. trả về $n$
:::

Theo @thm:qres-euler-criterion, mỗi ký hiệu tốn một phép lũy thừa modulo $p$, nên thuật toán cần $O(p \log p)$ phép nhân. Điều đó ổn với $p$ cỡ đến $10^7$. @sec:ecff-structure tìm cấp của một điểm nhanh hơn nhiều, và năm 1985 René Schoof đã tìm ra một thuật toán có thời gian đa thức theo $\log p$, mà ta không trình bày.

```go file=examples/T4/ecfp/count.go region=count
// Count is #E(F_p) for a prime p. For odd p, completing the square gives
// (2y + a1 x + a3)^2 = 4x^3 + b2 x^2 + 2 b4 x + b6, so each x adds
// 1 + (f(x)/p) points and #E(F_p) = p + 1 + sum of (f(x)/p). For p = 2 it
// tries the four pairs (x, y).
func (c Curve) Count(p int64) int64 {
    if p == 2 {
        return c.countSmall(p)
    }
    c2, c1, c0 := c.cubic(p)
    n := p + 1
    for x := range p {
        f := mod(((4*x+c2)*x%p+c1)*x+c0, p) // Horner: 4x^3 + c2 x^2 + c1 x + c0
        n += int64(qres.Legendre(uint64(f), uint64(p)))
    }
    return n
}
```

Khi cần nhiều số nguyên tố cùng lúc, `Traces` thay ký hiệu bằng một bảng các số chính phương modulo $p$. Đường cong $y^2 + y = x^3 - x$, mà Chương 12 gọi là đường cong có độ dẫn 37, có $a_2 = -2$, $a_3 = -3$, $a_5 = -2$, $a_7 = -1$ và $a_{11} = -5$. Biệt thức của nó là 37, nên 37 là số nguyên tố xấu duy nhất. @fig:ecff-counts vẽ $a_p/(2\sqrt{p})$ tại các số nguyên tố tốt nhỏ hơn $10^4$. Mọi giá trị đều nằm trong $[-1, 1]$, và đó chính là chặn Hasse.

::: figure fig:ecff-counts {fig=t4-ecff-counts width=0.9}
Tỉ số $a_p/(2\sqrt{p})$ của $y^2 + y = x^3 - x$, mỗi chấm ứng với một trong 1228 số nguyên tố $p < 10^4$ khác 37. Mọi chấm đều nằm giữa hai đường thẳng tại $-1$ và $1$.
:::

::: check chk:ecff-counting
1. Đếm các điểm của $y^2 = x^3 + 2$ trên $\mathbb{F}_5$ bằng @eq:ecff-legendre-count.
2. Vì sao chứng minh của @prop:ecff-legendre-count không đúng khi $p = 2$?
3. Tìm $a_5$ của $y^2 = x^3 - x$ từ bảng, và kiểm tra nó với chặn $2\sqrt{5}$.
:::
