---
title: Công thức Legendre
source: content/T1-elementary-number-theory/10-chebyshev-bertrand/02-cheb-legendre-formula.md
source_hash: "9abc519a"
translator: agent
reviewed_by: ""
---

Các cận của chương này đến từ phân tích thành thừa số nguyên tố của $n!$ và của các hệ số nhị thức. Ta cần một tên gọi cho số mũ của một số nguyên tố.

::: definition def:cheb-valuation (Định giá p-adic)
Cho $p$ là một số nguyên tố và $n$ là một số nguyên khác không. **Định giá $p$-adic** $v_p(n)$ là số nguyên $k \geq 0$ lớn nhất với $p^k \mid n$.
:::

::: lean def:cheb-valuation
:::

Vậy $v_2(24) = 3$ và $v_3(24) = 1$, và $v_p(n) = 0$ khi $p \nmid n$. Theo định lý cơ bản của số học (@thm:fundamental-theorem-arithmetic), $n = \pm \prod_p p^{v_p(n)}$, và $v_p(mn) = v_p(m) + v_p(n)$. Ngoài ra $m \mid n$ khi và chỉ khi $v_p(m) \leq v_p(n)$ với mọi số nguyên tố $p$.

## Số mũ của một số nguyên tố trong một giai thừa

$30!$ chứa bao nhiêu thừa số 2? Các số đến 30 gồm 15 bội của 2, và mỗi bội cho một thừa số. Trong số đó, 7 số là bội của 4 và cho thêm một thừa số thứ hai, 3 số là bội của 8 và cho một thừa số thứ ba, và 1 số là bội của 16 và cho một thừa số thứ tư. Vậy $v_2(30!) = 15 + 7 + 3 + 1 = 26$. @fig:cheb-legendre-formula minh họa phép đếm này.

::: figure fig:cheb-legendre-formula {fig=t1-cheb-legendre-formula width=0.85}
Mỗi số $m \leq 30$ mang một chồng gồm $v_2(m)$ ô vuông. Các hàng chứa $15$, $7$, $3$ và $1$ ô vuông, là số các bội của $2$, $4$, $8$ và $16$, nên $v_2(30!) = 26$.
:::

Với một số nguyên tố $p$ và một số nguyên $n \geq 0$, cho $s_p(n)$ là tổng các chữ số của $n$ trong cơ số $p$ (@prop:base-representation-unique). Chẳng hạn $30 = 11110_2$, nên $s_2(30) = 4$.

::: theorem thm:cheb-legendre-formula (Công thức Legendre)
Cho $p$ là một số nguyên tố và $n \geq 1$. Khi đó
$$
v_p(n!) = \sum_{k \geq 1} \left\lfloor \frac{n}{p^k} \right\rfloor = \frac{n - s_p(n)}{p - 1} .
$$
:::

::: proof
Đếm các cặp $(m, k)$ với $1 \leq m \leq n$, $k \geq 1$ và $p^k \mid m$. Với $m$ cố định có $v_p(m)$ cặp như vậy, nên số cặp là $\sum_{m \leq n} v_p(m) = v_p(n!)$. Với $k$ cố định có $\lfloor n/p^k \rfloor$ cặp, mỗi cặp ứng với một bội của $p^k$ đến $n$. Điều này chứng minh đẳng thức thứ nhất. Tổng là hữu hạn, vì các số hạng của nó bằng không khi $p^k > n$.

Với đẳng thức thứ hai, viết $n = \sum_{i=0}^{r} a_i p^i$ với các chữ số $0 \leq a_i < p$. Khi đó $\lfloor n/p^k \rfloor = \sum_{i \geq k} a_i p^{i - k}$, vì các chữ số dưới vị trí $k$ cộng lại nhỏ hơn $p^k$. Lấy tổng theo $k \geq 1$,
$$
\sum_{k \geq 1} \left\lfloor \frac{n}{p^k} \right\rfloor = \sum_{i=1}^{r} a_i (p^{i-1} + \cdots + p + 1) = \sum_{i=0}^{r} a_i \frac{p^i - 1}{p - 1} = \frac{n - s_p(n)}{p - 1} .
$$
:::

::: lean thm:cheb-legendre-formula
:::

Định lý này là **công thức Legendre**, trong lần xuất bản thứ hai của cuốn Essai của ông [@legendre1808]. Kiểm tra: $(30 - 4)/(2 - 1) = 26$. Một số tận cùng bằng số chữ số 0 bằng giá trị nhỏ hơn trong hai số $v_2$ và $v_5$. Vì $v_5(100!) = 20 + 4 = 24$, số $100!$ tận cùng bằng 24 chữ số 0. Dạng thứ hai cho cận $v_p(n!) < n/(p - 1)$. Hàm Go tính theo dạng thứ hai:

```go file=examples/T1/primes/primes.go region=legendre
// FactorialExponent returns v_p(n!), the exponent of the prime p in n!, by
// Legendre's formula in the form (n - s_p(n)) / (p - 1), where s_p(n) is the
// sum of the digits of n in base p.
func FactorialExponent(n, p int) int {
    s := 0
    for m := n; m > 0; m /= p {
        s += m % p
    }
    return (n - s) / (p - 1)
}
```

## Định lý Kummer

Số mũ của $p$ trong một hệ số nhị thức suy ra bằng phép trừ. Vì $\binom{m + n}{m} = (m + n)!/(m!\, n!)$, công thức Legendre cho
$$
v_p \binom{m + n}{m} = \frac{s_p(m) + s_p(n) - s_p(m + n)}{p - 1} .
$$
Cộng $m$ và $n$ trong cơ số $p$ theo cách ở trường học. Một tổng chữ số ít nhất bằng $p$ ở một vị trí nào đó để lại tổng đó trừ $p$ và nhớ 1 sang vị trí kế tiếp. Vậy mỗi lần nhớ làm tổng các chữ số giảm đi $p - 1$. Điều này chứng minh khẳng định tiếp theo.

::: proposition prop:cheb-kummer (Định lý Kummer)
Cho $p$ là một số nguyên tố và $m, n \geq 0$. Khi đó $v_p \binom{m + n}{m}$ là số lần nhớ trong phép cộng $m$ và $n$ trong cơ số $p$.
:::

::: lean prop:cheb-kummer
:::

Đây là **định lý Kummer**, trong bài báo năm 1852 của ông về các luật thuận nghịch [@kummer1852]. Chẳng hạn với $\binom{30}{10}$: trong cơ số 2, $10 = 01010_2$ và $20 = 10100_2$ cộng lại không có lần nhớ nào, nên $\binom{30}{10}$ lẻ. Mặt khác, $10 + 10 = 20$ trong cơ số 3 là $101_3 + 101_3 = 202_3$, không có lần nhớ nào, nên $3 \nmid \binom{20}{10}$.

Một hệ số nhị thức $\binom{n}{k}$ lẻ khi $k$ và $n - k$ cộng lại không có lần nhớ nào trong cơ số 2. Điều này xảy ra khi mỗi chữ số nhị phân 1 của $k$ nằm ở chỗ mà $n$ có chữ số 1. @fig:cheb-kummer cho thấy kết quả: tam giác Pascal modulo 2 là một tam giác gồm các tam giác.

::: figure fig:cheb-kummer {fig=t1-cheb-kummer width=0.7}
Các hàng $n = 0, \dots, 31$ của tam giác Pascal, với các phần tử lẻ được tô. Theo định lý Kummer, $\binom{n}{k}$ lẻ khi và chỉ khi các chữ số nhị phân 1 của $k$ nằm trong số các chữ số 1 của $n$.
:::

::: check chk:cheb-legendre-formula
1. Tính $v_3(100!)$ bằng cả hai dạng của công thức Legendre.
2. $1000!$ tận cùng bằng bao nhiêu chữ số 0?
3. Dùng định lý Kummer để tìm $v_2\binom{32}{16}$ và $v_3\binom{18}{9}$.
:::
