---
title: Nghiệm từ liên phân số
source: content/T1-elementary-number-theory/08-pell/03-pell-from-cf.md
source_hash: "04dab620"
translator: agent
reviewed_by: ""
---

Mỗi nghiệm dương làm cho $x/y$ là một xấp xỉ gần của $\sqrt d$. Mục này chứng tỏ rằng các nghiệm chính là một số phân số hội tụ nhất định của $\sqrt d$, và do đó nghiệm luôn tồn tại.

## Mỗi nghiệm là một phân số hội tụ

::: lemma lem:pell-convergent (Các nghiệm là phân số hội tụ)
Nếu $x, y \geq 1$ và $x^2 - d y^2 = \pm 1$, thì $x/y$ là một phân số hội tụ $p_n/q_n$ của $\sqrt d$, với $x = p_n$ và $y = q_n$.
:::

::: proof
Vì $d \geq 2$ và $y \geq 1$, ta có $x^2 \geq d y^2 - 1 \geq y^2$, nên $x \geq y$. Khi đó $x + y\sqrt d \geq y(1 + \sqrt 2) > 2y$, và
$$
\left| \frac{x}{y} - \sqrt d \right| = \frac{1}{y(x + y\sqrt d)} < \frac{1}{2y^2} .
$$
Theo tiêu chuẩn Legendre (@thm:cfr-legendre-criterion), $x/y$ là một phân số hội tụ. Mọi ước chung của $x$ và $y$ đều chia hết $x^2 - d y^2 = \pm 1$, nên $x/y$ ở dạng tối giản, giống như $p_n/q_n$. Cả hai mẫu số đều dương, nên $x = p_n$ và $y = q_n$.
:::

## Những phân số hội tụ nào là nghiệm

Khai triển $\sqrt d$ bằng hệ thức truy hồi với số nguyên của @prop:cfr-sqrt-algorithm, bắt đầu từ $P_0 = 0$ và $Q_0 = 1$. Các thương đầy đủ là $x_n = (P_n + \sqrt d)/Q_n$, và chu kỳ có độ dài $k$. Giá trị của $p_n^2 - d q_n^2$ được đọc ra từ bảng.

::: lemma lem:pell-norm-q (Chuẩn của các phân số hội tụ)
Với mọi $n \geq 0$, $p_n^2 - d q_n^2 = (-1)^{n+1} Q_{n+1}$.
:::

::: proof
Theo @thm:cfr-recurrence, $\sqrt d = (x_{n+1} p_n + p_{n-1})/(x_{n+1} q_n + q_{n-1})$. Viết $P = P_{n+1}$ và $Q = Q_{n+1}$, đặt $x_{n+1} = (P + \sqrt d)/Q$, và khử mẫu:
$$
d q_n + (P q_n + Q q_{n-1}) \sqrt d = (P p_n + Q p_{n-1}) + p_n \sqrt d .
$$
Vì $\sqrt d$ vô tỉ, $d q_n = P p_n + Q p_{n-1}$ và $p_n = P q_n + Q q_{n-1}$. Do đó
$$
p_n^2 - d q_n^2 = p_n (P q_n + Q q_{n-1}) - q_n (P p_n + Q p_{n-1}) = Q (p_n q_{n-1} - p_{n-1} q_n) ,
$$
và $p_n q_{n-1} - p_{n-1} q_n = (-1)^{n-1}$ theo @prop:cfr-determinant.
:::

::: lemma lem:pell-q-one (Khi $Q_j = 1$)
Với $j \geq 1$ ta có $Q_j > 0$, và $Q_j = 1$ khi và chỉ khi $k$ chia hết $j$.
:::

::: proof
Theo @sec:cfr-periodic, $x_1 = 1/(\sqrt d - a_0)$ có khai triển tuần hoàn thuần túy. Mỗi $x_j$ về sau cũng vậy, và theo @prop:cfr-galois mỗi $x_j$ với $j \geq 1$ là rút gọn. Một $x_j$ rút gọn có $x_j - x_j' = 2\sqrt d/Q_j > 0$, nên $Q_j > 0$. Nếu $Q_j = 1$, thì $-1 < x_j' = P_j - \sqrt d < 0$ buộc $P_j = a_0$, nên $x_j = a_0 + \sqrt d = 2a_0 + (x_0 - a_0)$. Khi đó $x_j$ và $x_0$ có cùng các thương riêng sau thương riêng đầu tiên, nên $a_{j+i} = a_i$ với mọi $i \geq 1$, và $k$ chia hết $j$. Ngược lại, $x_k = a_0 + \sqrt d$ theo @sec:cfr-periodic, nên $Q_k = 1$, và chu kỳ lặp lại điều này tại mỗi bội của $k$.
:::

Với $d = 61$, bảng của @prop:cfr-sqrt-algorithm có các mẫu số
$$
Q_0, Q_1, \dots, Q_{11} = 1, 12, 3, 4, 9, 5, 5, 9, 4, 3, 12, 1 ,
$$
và các phân số hội tụ cho $p_n^2 - 61 q_n^2 = -12, 3, -4, 9, -5, 5, -9, 4, -3, 12, -1$ với $n = 0, \dots, 10$. Cặp $(p_{10}, q_{10}) = (29718, 3805)$ là nghiệm của $x^2 - 61 y^2 = -1$.

::: theorem thm:pell-from-cf (Nghiệm từ chu kỳ)
Cho chu kỳ của $\sqrt d$ có độ dài $k$. Các nghiệm dương của $x^2 - d y^2 = \pm 1$ chính là các cặp $(p_{jk-1}, q_{jk-1})$ với $j = 1, 2, 3, \dots$, và
$$
p_{jk-1}^2 - d q_{jk-1}^2 = (-1)^{jk} .
$$
:::

::: proof
Theo @lem:pell-convergent, mỗi nghiệm dương là một cặp $(p_n, q_n)$ nào đó. Theo @lem:pell-norm-q, $p_n^2 - d q_n^2 = \pm 1$ có nghĩa là $Q_{n+1} = 1$, vì $Q_{n+1} > 0$. Theo @lem:pell-q-one, điều này xảy ra khi và chỉ khi $n + 1 = jk$, và khi đó dấu là $(-1)^{n+1} = (-1)^{jk}$.
:::

::: theorem thm:pell-existence (Lagrange)
Phương trình Pell $x^2 - d y^2 = 1$ có một nghiệm dương với mọi $d$ dương không chính phương.
:::

::: proof
Lấy $j = 2$ trong @thm:pell-from-cf: khi đó $(-1)^{2k} = 1$, nên $(p_{2k-1}, q_{2k-1})$ là nghiệm của phương trình.
:::

::: lean thm:pell-existence
:::

Nếu $k$ chẵn, chu kỳ đầu tiên đã cho $p_{k-1}^2 - d q_{k-1}^2 = 1$. Nếu $k$ lẻ, cuối chu kỳ đầu tiên cho $-1$ và cuối chu kỳ thứ hai cho $+1$. Với $d = 61$, có $k = 11$, phân số hội tụ $p_{21}/q_{21}$ là $1766319049/226153980$. @fig:pell-sizes cho thấy số chữ số của nghiệm nhỏ nhất với $d \leq 200$.

::: figure fig:pell-sizes {fig=t1-pell-sizes width=0.95}
Số chữ số của $x_1$, nghiệm dương nhỏ nhất của $x^2 - d y^2 = 1$, với các số không chính phương $d \leq 200$. Các kỷ lục là $d = 61$ với 10 chữ số, $d = 109$ với 15 chữ số và $d = 181$ với 19 chữ số.
:::

::: algorithm alg:pell-fundamental (Nghiệm nhỏ nhất từ liên phân số)
1. cho $d > 0$, không chính phương
2. tính $a_0$ và chu kỳ $a_1, \dots, a_k$ của $\sqrt d$ theo @prop:cfr-sqrt-algorithm
3. nếu $k$ lẻ, lặp lại chu kỳ một lần, để nó có $2k$ số hạng
4. chạy hệ thức truy hồi của @thm:cfr-recurrence đến số hạng áp chót
5. trả về phân số hội tụ cuối cùng $(p, q)$
:::

Hàm Go `Fundamental` dùng gói `contfrac` của Chương 7 và các số nguyên lớn:

```go file=examples/T1/pell/pell.go region=fundamental
// Fundamental returns the fundamental solution (x, y) of x^2 - d y^2 = 1 for
// d > 0 not a square. With k the length of the period of the square root of
// d, it is the convergent p_{k-1}/q_{k-1} if k is even and p_{2k-1}/q_{2k-1}
// if k is odd.
func Fundamental(d int64) (x, y *big.Int) {
    a0, period := contfrac.Sqrt(d)
    k := len(period)
    a := []int64{a0}
    a = append(a, period...)
    if k%2 == 1 {
        a = append(a, period...)
    }
    p, q := contfrac.Convergents(contfrac.Ints(a[:len(a)-1]))
    return p[len(p)-1], q[len(q)-1]
}
```

Các phép kiểm thử kiểm tra với mọi $d \leq 2000$ rằng kết quả là nghiệm của phương trình, và chúng kiểm tra các giá trị với $d = 61$ và $d = 109$.

::: check chk:pell-from-cf
1. Dùng $\sqrt 7 = [2; \overline{1, 1, 1, 4}]$ để tìm nghiệm dương nhỏ nhất của $x^2 - 7y^2 = 1$.
2. Với $d = 13$, chu kỳ có độ dài 5. Những phân số hội tụ nào là nghiệm của $x^2 - 13y^2 = -1$, và những phân số hội tụ nào là nghiệm của $x^2 - 13 y^2 = 1$?
3. Vì sao $x^2 - d y^2 = 2$ không thể xử lý bằng @lem:pell-convergent ở dạng hiện tại của nó?
:::
