---
title: Thuật toán Euclid dưới dạng liên phân số
source: content/T1-elementary-number-theory/07-continued-fractions/01-cfr-finite.md
source_hash: "056dd0fb"
translator: agent
reviewed_by: ""
---

Thuật toán Euclid trên 67 và 29 chạy như sau:
$$
\begin{aligned} 67 &= 2 \cdot 29 + 9, & 29 &= 3 \cdot 9 + 2, & 9 &= 4 \cdot 2 + 1, & 2 &= 2 \cdot 1 + 0 . \end{aligned}
$$
Mỗi bước cho $\frac{a}{b} = q + \frac{r}{b} = q + 1 \big/ \frac{b}{r}$. Vậy $\frac{67}{29} = 2 + 1 \big/ \frac{29}{9}$, rồi $\frac{29}{9} = 3 + 1 \big/ \frac{9}{2}$, rồi $\frac{9}{2} = 4 + \frac{1}{2}$. Gộp lại, các đẳng thức này cho khai triển ở phần mở đầu chương.

::: definition def:cfr-continued-fraction (Liên phân số)
Cho $a_0$ là một số thực và $a_1, \dots, a_n$ là các số thực với $a_i \geq 1$. Giá trị của **liên phân số** $[a_0; a_1, \dots, a_n]$ được định nghĩa bằng đệ quy theo $n$:
$$
[a_0] = a_0, \qquad [a_0; a_1, \dots, a_n] = a_0 + \frac{1}{[a_1; a_2, \dots, a_n]} .
$$
Đó là một liên phân số đơn giản nếu mọi $a_i$ đều là số nguyên.
:::

::: lean def:cfr-continued-fraction
:::

Phép đệ quy cũng cho $[a_0; a_1, \dots, a_n] = [a_0; \dots, a_{n-2}, a_{n-1} + 1/a_n]$, theo quy nạp trên $n$. Vậy $67/29 = [2; 3, 4, 2]$. Một liên phân số có các phần tử nguyên là một số hữu tỉ. Ngược lại, mỗi số thực có một khai triển, tìm được bằng cách lấy phần nguyên rồi lật ngược phần còn lại.

::: definition def:cfr-partial-quotient (Thương riêng)
Cho $x$ là một số thực. Đặt $x_0 = x$. Với $k \geq 0$, đặt $a_k = \lfloor x_k \rfloor$, và nếu $x_k \neq a_k$, đặt $x_{k+1} = 1/(x_k - a_k)$. Các số nguyên $a_k$ là các **thương riêng** của $x$, và các số $x_k$ là các thương đầy đủ của nó. Nếu có $x_n$ là số nguyên, quá trình dừng ở đó.
:::

::: lean def:cfr-partial-quotient
:::

Vì $0 < x_k - a_k < 1$, mỗi $x_{k+1} > 1$, nên $a_k \geq 1$ với $k \geq 1$. Định nghĩa cho $x_k = a_k + 1/x_{k+1}$, nên
$$
x = [a_0; a_1, \dots, a_{k-1}, x_k]
$$
với mỗi $k$ mà $x_k$ được định nghĩa. Với một số hữu tỉ $x = a/b$ với $b > 0$, các bước chính là các bước của thuật toán Euclid. Phần nguyên của $a/b$ là thương $q$ của phép chia $a = qb + r$, và $1/(a/b - q) = b/r$.

::: algorithm alg:cfr-expand (Khai triển của một số hữu tỉ)
1. cho các số nguyên $a$ và $b > 0$
2. khi $b \neq 0$
3. | đặt $q = \lfloor a/b \rfloor$ và $r = a - qb$
4. | xuất ra $q$
5. | thay $(a, b)$ bằng $(b, r)$
:::

Phần nguyên quan trọng với các số âm: $-7/3 = -3 + 2/3$, nên $-7/3 = [-3; 1, 2]$. Gói Go `contfrac` làm theo thuật toán này. Go làm tròn phép chia nguyên về phía 0, nên mã nguồn sửa lại thương khi $a$ âm.

```go file=examples/T1/contfrac/contfrac.go region=expand
// Expand returns the partial quotients of a/b for b > 0, by Euclid's
// algorithm. The last partial quotient is at least 2 unless a/b is an integer.
func Expand(a, b int64) []int64 {
    var out []int64
    for b != 0 {
        q := a / b
        if a%b != 0 && a < 0 {
            q-- // Go rounds toward zero; we want the floor
        }
        out = append(out, q)
        a, b = b, a-q*b
    }
    return out
}
```

::: proposition prop:cfr-rational-finite (Khai triển hữu hạn là các số hữu tỉ)
Khai triển của một số thực $x$ dừng khi và chỉ khi $x$ hữu tỉ. Một số hữu tỉ có đúng hai khai triển thành liên phân số đơn giản hữu hạn. Khai triển của @def:cfr-partial-quotient kết thúc bằng $a_n \geq 2$ hoặc có $n = 0$, và khai triển kia là $[a_0; a_1, \dots, a_n - 1, 1]$.
:::

::: proof
Nếu $x = a/b$ hữu tỉ, thì các bước là thuật toán Euclid trên $a$ và $b$, và các số dư giảm dần, nên chúng đạt đến 0. Nếu $x$ vô tỉ, thì mỗi $x_k$ đều vô tỉ, vì $x_k = a_k + 1/x_{k+1}$. Vậy không có $x_k$ nào là số nguyên, và khai triển không bao giờ dừng. Nếu nó dừng tại $x_n = a_n$ với $n \geq 1$, thì $a_n = x_n > 1$, nên $a_n \geq 2$. Đẳng thức $a_n = (a_n - 1) + 1/1$ cho khai triển thứ hai.

Về tính duy nhất, cho $x = [b_0; b_1, \dots, b_m]$ với các số nguyên $b_i$, $b_i \geq 1$ với $i \geq 1$, và $b_m \geq 2$ nếu $m \geq 1$. Khi đó $y = [b_1; \dots, b_m] > 1$, theo quy nạp trên $m$. Vậy $x = b_0 + 1/y$ với $0 < 1/y < 1$, và $b_0 = \lfloor x \rfloor = a_0$ và $y = x_1$. Theo quy nạp trên $m$, $(b_1, \dots, b_m) = (a_1, \dots, a_n)$. Một khai triển kết thúc bằng 1 trở thành một khai triển kết thúc bằng một phần tử $\geq 2$ khi ta gộp hai phần tử cuối của nó, nên không có khai triển nào khác.
:::

::: lean prop:cfr-rational-finite
:::

::: check chk:cfr-finite
1. Khai triển $43/19$ và $19/43$ thành liên phân số. Hai khai triển khác nhau như thế nào?
2. Tính giá trị của $[1; 2, 3, 4]$.
3. Đưa ra cả hai khai triển hữu hạn của $5/3$.
:::
