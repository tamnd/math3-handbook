---
title: "Biệt thức của một đa thức"
source: content/T2-algebraic-number-theory/02-norm-trace-discriminant/04-nrmd-polynomial.md
source_hash: "672d2e04"
translator: agent
reviewed_by: ""
---

Hầu hết các trường số được cho bằng một đa thức. Cho $f(x)$ là đa thức monic bậc $n$ có hệ số nguyên và bất khả quy trên $\mathbb{Q}$, và cho $a$ là một nghiệm của $f(x)$ và $K = \mathbb{Q}(a)$. Khi đó $1, a, \dots, a^{n-1}$ là một cơ sở gồm các số nguyên của $K$. Có thể đọc biệt thức của nó từ $f(x)$, nên bước đầu tiên của mọi tính toán hoàn toàn không cần đến trường.

## Cơ sở gồm các lũy thừa

A5 định nghĩa biệt thức của một đa thức monic có các nghiệm $a_1, \dots, a_n$ là tích của mọi $(a_i - a_j)^2$ với $i < j$ (A5, @def:cgal-discriminant). Ta viết nó là $\operatorname{disc} f$. Ta cũng viết $\operatorname{disc}\mathbb{Z}[a]$ cho $\operatorname{disc}(1, a, \dots, a^{n-1})$, là điều mà @prop:nrmd-change cho phép.

::: proposition prop:nrmd-power-basis (Biệt thức của một cơ sở gồm các lũy thừa)
Cho $f(x)$ là đa thức tối tiểu của $a$, có hệ số nguyên và bậc $n$. Khi đó
$$ \operatorname{disc}(1, a, \dots, a^{n-1}) = \prod_{i < j} (a_i - a_j)^2 = \operatorname{disc} f = (-1)^{n(n-1)/2} \operatorname{N}\bigl(f'(a)\bigr) . $$ {#eq:nrmd-power-basis}
:::

::: proof
Các phép nhúng được cho bởi $\sigma_i(a) = a_i$ (@prop:nfld-embeddings). Vậy ma trận của @prop:nrmd-square có phần tử $a_i^{\,j-1}$ ở hàng $i$ và cột $j$. Đây là một ma trận Vandermonde, với định thức $\prod_{i<j}(a_j - a_i)$, và bình phương của nó là $\operatorname{disc} f$.

Với đẳng thức cuối cùng, $f(x) = \prod_j (x - a_j)$ cho $f'(a_i) = \prod_{j \ne i}(a_i - a_j)$. Theo @eq:nrmd-absolute, $\operatorname{N}(f'(a)) = \prod_i f'(a_i)$ là tích của $a_i - a_j$ trên mọi cặp có thứ tự $i \neq j$. Hai thứ tự của một cặp cho $-(a_i - a_j)^2$, và có $n(n-1)/2$ cặp.
:::

::: lean prop:nrmd-power-basis
:::

Với $n = 2$ và $f(x) = x^2 + bx + c$ biệt thức là $b^2 - 4c$ quen thuộc. Với $n = 3$ và $x^3 + ax^2 + bx + c$, A5, @prop:cgal-cubic-formula, cho $a^2b^2 - 4b^3 - 4a^3c - 27c^2 + 18abc$.

::: example ex:nrmd-minus-23 (Các hiệu của ba nghiệm)
Cho $f(x) = x^3 - x - 1$. Nó bất khả quy, vì $1$ và $-1$ không phải là nghiệm. Trong @fig:nrmd-roots các nghiệm xấp xỉ $1.3247$ và $-0.6624 \pm 0.5623i$. Hai hiệu dài có độ dài $2.0651$, và hiệu của hai nghiệm phức là $1.1246i$. Tích của các bình phương là âm, vì bình phương của $1.1246i$ là âm và hai bình phương kia là liên hợp phức của nhau. Các con số cho khoảng $-2.0651^4 \cdot 1.1246^2$, tức là $-23.0$. Giá trị chính xác suy ra từ công thức cho $x^3 + px + q$:
$$ -4p^3 - 27q^2 = -4 \cdot (-1) - 27 = -23 . $$
Chuẩn cho cùng số đó. Với một nghiệm $a$, $a f'(a) = 3a^3 - a = 3(a + 1) - a = 2a + 3$, và $\operatorname{N}(a) = 1$. Vậy $\operatorname{N}(f'(a)) = \operatorname{N}(2a + 3) = -8 f(-\tfrac32) = -8 \cdot (-\tfrac{23}{8}) = 23$, và dấu trong @eq:nrmd-power-basis là $(-1)^3$.
:::

::: figure fig:nrmd-roots {fig=t2-nrmd-roots width=0.62}
Ba nghiệm của $x^3 - x - 1$ trong mặt phẳng phức và độ dài các hiệu của chúng. Tích của ba độ dài là $\sqrt{23}$, khoảng $4.796$. Biệt thức là $-23$.
:::

Tính toán cuối cùng dùng một sự kiện giúp tiết kiệm công sức. Với $u$ và $v$ hữu tỉ, $v \neq 0$,
$$ \operatorname{N}(u - va) = \prod_i (u - va_i) = v^n f(u/v) . $$ {#eq:nrmd-norm-linear}
Vậy chuẩn của các biểu thức bậc nhất theo $a$ là các giá trị của $f(x)$. Cùng phương pháp đó cho biệt thức của mọi tam thức có dạng sau.

::: proposition prop:nrmd-trinomial (Biệt thức của một tam thức) {lean="none: Mathlib không có công thức đóng cho biệt thức của một tam thức, và chứng minh qua chuẩn của đạo hàm tại một nghiệm thì dài"}
Với $n \ge 2$,
$$ \operatorname{disc}(x^n + ax + b) = (-1)^{n(n-1)/2}\bigl( n^n b^{n-1} + (-1)^{n-1}(n-1)^{n-1}a^n \bigr) . $$ {#eq:nrmd-trinomial}
:::

@exr:nrmd-trinomial yêu cầu một chứng minh. Trong công thức này $a$ và $b$ là các hệ số. Với $n = 2$ nó cho $a^2 - 4b$.

::: example ex:nrmd-2869 (Một trường bậc 5)
Đa thức $x^5 - x - 1$ bất khả quy, vì nó bất khả quy modulo 5. Thật vậy, $x^5 - x - 1$ không có nghiệm modulo 5, vì $c^5 - c = 0$ với mọi $c$, và A5, @prop:kumm-artin-schreier, áp dụng được. Với $n = 5$ và $a = b = -1$, dấu là $(-1)^{10} = 1$, và
$$ \operatorname{disc}(x^5 - x - 1) = 5^5 - 4^4 = 3125 - 256 = 2869 = 19 \cdot 151 . $$
Tính bằng các vết sẽ cần một định thức cỡ 5.
:::

Cả hai biệt thức của mục này, $-23$ và $2869$, đều không có ước chính phương. Trong mục tiếp theo, điều này làm cho hai vành $\mathbb{Z}[a]$ bằng $\mathcal{O}_K$.

## Tính biệt thức bằng một chương trình

Một chương trình không cần nghiệm và không cần xấp xỉ. Vết của các tích là các số nguyên, và có thể tính định thức của một ma trận nguyên bằng một phép khử trong đó mọi phép chia đều hết.

::: algorithm alg:nrmd-discriminant (Biệt thức từ dạng vết)
Đầu vào: một trường `K` bậc $n$, và một cơ sở `w` của $K$ gồm các số nguyên của $K$. Đầu ra: số nguyên $\operatorname{disc}(w_1, \dots, w_n)$.

```go file=examples/T2/disc/disc.go region=discriminant
m := make([][]*big.Int, len(w))
for i := range w {
    for j := range w {
        t := K.Trace(K.Mul(w[i], w[j])) // an integer
        m[i] = append(m[i], t.Num())
    }
}
return Det(m)
```
:::

::: lean alg:nrmd-discriminant
:::

Vết của một phần tử $c_0 + c_1a + \dots + c_{n-1}a^{n-1}$ là $\sum_i c_i\operatorname{Tr}(a^i)$, nên chương trình tính $n$ vết của các lũy thừa một lần. Các phép thử cho $-23$, $2869$ và các biệt thức khác của chương này.

::: check chk:nrmd-polynomial
1. Tính $\operatorname{disc}(x^3 - 10)$ từ @eq:nrmd-trinomial.
2. Cho $a$ là một nghiệm của $f(x) = x^3 - x - 1$. Tìm $\operatorname{N}(a - 2)$ và $\operatorname{N}(a + 1)$. $a + 1$ có phải là một phần tử khả nghịch không?
3. Vì sao $\mathbb{Z}[a]$ và $\mathbb{Z}[a + 5]$ có cùng biệt thức?
:::
