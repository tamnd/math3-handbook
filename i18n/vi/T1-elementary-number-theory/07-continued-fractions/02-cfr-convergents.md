---
title: Phân số hội tụ
source: content/T1-elementary-number-theory/07-continued-fractions/02-cfr-convergents.md
source_hash: "fd574725"
translator: agent
reviewed_by: ""
---

Cắt ngắn một khai triển cho ta một dãy các phân số tiến dần đến số đó.

::: definition def:cfr-convergent (Phân số hội tụ)
Cho $x = [a_0; a_1, a_2, \dots]$ là một khai triển hữu hạn hoặc vô hạn. Với mỗi $n$ mà $a_n$ tồn tại, số $c_n = [a_0; a_1, \dots, a_n]$ là **phân số hội tụ** thứ $n$ của $x$.
:::

::: lean def:cfr-convergent
:::

Với $67/29 = [2; 3, 4, 2]$, các phân số hội tụ là $2$, $2 + \frac13 = \frac73$, $[2; 3, 4] = \frac{30}{13}$ và $\frac{67}{29}$. Tính từng phân số từ trong ra ngoài thì chậm. Một hệ thức truy hồi cho tất cả chúng trong một lượt.

::: theorem thm:cfr-recurrence (Hệ thức truy hồi cho các phân số hội tụ) {lean="none: thư viện này có các hệ thức truy hồi cho tử số và mẫu số của các phân số hội tụ, nhưng không có công thức cho giá trị của liên phân số có số hạng cuối là một số thực"}
Cho $a_0, a_1, \dots$ là các số thực với $a_i \geq 1$ khi $i \geq 1$. Đặt $p_{-2} = 0$, $p_{-1} = 1$, $q_{-2} = 1$, $q_{-1} = 0$, và với $n \geq 0$
$$
p_n = a_n p_{n-1} + p_{n-2}, \qquad q_n = a_n q_{n-1} + q_{n-2} .
$$
Khi đó với $n \geq 0$ và mỗi số thực $t \geq 1$,
$$
[a_0; a_1, \dots, a_{n-1}, t] = \frac{t p_{n-1} + p_{n-2}}{t q_{n-1} + q_{n-2}}, \qquad\text{and in particular}\qquad [a_0; a_1, \dots, a_n] = \frac{p_n}{q_n} .
$$
:::

::: proof
Ta dùng quy nạp theo $n$. Với $n = 0$, vế trái là $[t] = t$ và vế phải là $(t \cdot 1 + 0)/(t \cdot 0 + 1) = t$. Giả sử công thức đúng với $n$. Khi đó
$$
\begin{aligned} [a_0; \dots, a_n, t] &= [a_0; \dots, a_{n-1}, a_n + 1/t] = \frac{(a_n + 1/t) p_{n-1} + p_{n-2}}{(a_n + 1/t) q_{n-1} + q_{n-2}} \\ &= \frac{p_n + p_{n-1}/t}{q_n + q_{n-1}/t} = \frac{t p_n + p_{n-1}}{t q_n + q_{n-1}} . \end{aligned}
$$
Trường hợp $t = a_n$ cho $c_n = p_n/q_n$.
:::

Bảng cho $67/29$ bắt đầu bằng hai cột $n = -2, -1$, và mỗi cột mới bằng $a_n$ nhân với cột ngay trước cộng với cột trước đó nữa:

| $n$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- | --- | --- | --- |
| $a_n$ | | | 2 | 3 | 4 | 2 |
| $p_n$ | 0 | 1 | 2 | 7 | 30 | 67 |
| $q_n$ | 1 | 0 | 1 | 3 | 13 | 29 |

Khi các $a_n$ nguyên, hệ thức truy hồi là một tích các ma trận. Bước từ $n - 1$ đến $n$ nhân bên phải với một ma trận có định thức $-1$:
$$
\begin{pmatrix} p_n & p_{n-1} \\ q_n & q_{n-1} \end{pmatrix} = \begin{pmatrix} p_{n-1} & p_{n-2} \\ q_{n-1} & q_{n-2} \end{pmatrix} \begin{pmatrix} a_n & 1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} a_0 & 1 \\ 1 & 0 \end{pmatrix} \cdots \begin{pmatrix} a_n & 1 \\ 1 & 0 \end{pmatrix} .
$$

::: proposition prop:cfr-determinant (Đẳng thức định thức)
Với $n \geq -1$, $p_n q_{n-1} - p_{n-1} q_n = (-1)^{n-1}$. Với $n \geq 0$, $p_n q_{n-2} - p_{n-2} q_n = (-1)^n a_n$. Nếu các $a_n$ là số nguyên, thì $\gcd(p_n, q_n) = 1$, nên mỗi phân số hội tụ $p_n/q_n$ đều tối giản, và
$$
\frac{p_n}{q_n} - \frac{p_{n-1}}{q_{n-1}} = \frac{(-1)^{n-1}}{q_n q_{n-1}} \qquad (n \geq 1) .
$$
:::

::: proof
Với $n = -1$, $p_{-1} q_{-2} - p_{-2} q_{-1} = 1 = (-1)^{-2}$. Hệ thức truy hồi cho $p_n q_{n-1} - p_{n-1} q_n = (a_n p_{n-1} + p_{n-2}) q_{n-1} - p_{n-1}(a_n q_{n-1} + q_{n-2}) = -(p_{n-1} q_{n-2} - p_{n-2} q_{n-1})$, nên dấu đổi ở mỗi bước. Phép thế tương tự cho $p_n q_{n-2} - p_{n-2} q_n = a_n (p_{n-1} q_{n-2} - p_{n-2} q_{n-1}) = (-1)^n a_n$. Một ước chung của $p_n$ và $q_n$ chia hết $\pm 1$. Chia đẳng thức thứ nhất cho $q_n q_{n-1}$ để được khẳng định cuối.
:::

::: lean prop:cfr-determinant
:::

Với $67/29$, đẳng thức tại $n = 3$ là $67 \cdot 13 - 30 \cdot 29 = 1$. Đây là đẳng thức Bézout cho 67 và 29, đọc ra từ bảng mà không cần chạy ngược thuật toán Euclid. Vậy $x = 13$, $y = 30$ là nghiệm của $67x - 29y = 1$. Khi đó $x = 13c$, $y = 30c$ là nghiệm của $67x - 29y = c$. Nếu $(x, y)$ là một nghiệm khác, thì $67(x - 13c) = 29(y - 30c)$, nên $29 \mid x - 13c$ theo bổ đề Euclid. Vậy các nghiệm là $x = 13c + 29t$, $y = 30c + 67t$ với $t \in \mathbb{Z}$.

Tổng quát, nếu $a/b = [a_0; \dots, a_n]$ tối giản với $b > 0$, thì $p_n = a$, $q_n = b$, và $a q_{n-1} - b p_{n-1} = (-1)^{n-1}$. Các phân số hội tụ sớm cần đến số nguyên lớn, vì các $q_n$ tăng ít nhất nhanh như các số Fibonacci. Mã Go dùng `math/big`.

```go file=examples/T1/contfrac/contfrac.go region=convergents
// Convergents returns the numerators p_n and the denominators q_n of the
// convergents of [a_0; a_1, ...], from p_{-1} = 1, q_{-1} = 0, p_0 = a_0 and
// q_0 = 1 by p_n = a_n p_{n-1} + p_{n-2} and q_n = a_n q_{n-1} + q_{n-2}.
func Convergents(a []*big.Int) (p, q []*big.Int) {
    p0, q0 := big.NewInt(1), big.NewInt(0)
    p1, q1 := new(big.Int).Set(a[0]), big.NewInt(1)
    p, q = []*big.Int{p1}, []*big.Int{q1}
    for _, an := range a[1:] {
        p2 := new(big.Int).Add(new(big.Int).Mul(an, p1), p0)
        q2 := new(big.Int).Add(new(big.Int).Mul(an, q1), q0)
        p0, q0, p1, q1 = p1, q1, p2, q2
        p, q = append(p, p2), append(q, q2)
    }
    return p, q
}
```

::: check chk:cfr-convergents
1. Tính các phân số hội tụ của $[2; 3, 1, 4]$ bằng bảng, và kiểm tra đẳng thức định thức tại $n = 3$.
2. Dùng kết quả đó để giải $43x - 19y = 1$.
3. Vì sao $q_n \geq q_{n-1}$ với $n \geq 1$, và $q_n > q_{n-1}$ với $n \geq 2$?
:::
