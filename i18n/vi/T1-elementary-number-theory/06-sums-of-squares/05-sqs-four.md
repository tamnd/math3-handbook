---
title: Bốn bình phương
source: content/T1-elementary-number-theory/06-sums-of-squares/05-sqs-four.md
source_hash: "133d6099"
translator: agent
reviewed_by: ""
---

Số 7 không là tổng của ba bình phương: các số chính phương nhỏ hơn 7 là 0, 1 và 4, và không có ba số nào trong chúng cộng lại bằng 7. Nhưng $7 = 2^2 + 1^2 + 1^2 + 1^2$. Bachet phỏng đoán vào năm 1621 rằng mọi số nguyên dương là tổng của bốn bình phương, và Fermat tuyên bố có một chứng minh mà ông không bao giờ công bố [@weil1984]. Lagrange đưa ra chứng minh đầu tiên vào năm 1770 [@lagrange1770].

## Đẳng thức Euler

Như với hai bình phương, bước đầu tiên là một đẳng thức. Euler tìm ra nó vào năm 1748, khi nghiên cứu bài toán này [@weil1984].

::: proposition prop:sqs-euler-identity (Đẳng thức bốn bình phương Euler)
Với mọi số $a, b, c, d, w, x, y, z$,
$$
\begin{aligned} (a^2 + b^2 + c^2 + d^2)(w^2 + x^2 + y^2 + z^2) = {} & (aw + bx + cy + dz)^2 + (ax - bw + cz - dy)^2 \\ & + (ay - bz - cw + dx)^2 + (az + by - cx - dw)^2 . \end{aligned}
$$
:::

::: proof
Khai triển vế phải. Các bình phương cho 16 tích $a^2 w^2, a^2 x^2, \dots, d^2 z^2$ của vế trái. Mỗi số hạng trong 24 số hạng chéo, chẳng hạn $2 aw \cdot bx$ trong bình phương thứ nhất, xuất hiện thêm một lần nữa với dấu ngược lại, ở đây là $-2 ax \cdot bw$ trong bình phương thứ hai. Vậy các số hạng chéo triệt tiêu nhau.
:::

::: lean prop:sqs-euler-identity
:::

Vậy tích của các tổng bốn bình phương là một tổng bốn bình phương. Vì $1 = 1^2 + 0^2 + 0^2 + 0^2$ và $2 = 1^2 + 1^2 + 0^2 + 0^2$, ta chỉ cần xét các số nguyên tố lẻ.

## Định lý Lagrange

::: theorem thm:sqs-four-squares (Định lý bốn bình phương Lagrange)
Mọi số nguyên không âm là tổng của bốn bình phương của các số nguyên.
:::

::: proof
Cho $p$ là một số nguyên tố lẻ. Trước hết ta tìm một bội của $p$ là tổng của bốn bình phương. $(p + 1)/2$ số $x^2$ với $0 \leq x \leq (p - 1)/2$ đôi một khác nhau modulo $p$, vì $x^2 \equiv x'^2$ cho $p \mid (x - x')(x + x')$, và $0 < x + x' < p$ trừ khi $x = x' = 0$. $(p + 1)/2$ số $-1 - y^2$ cũng vậy. Gộp lại, chúng là $p + 1$ số, nhiều hơn $p$ thặng dư, nên theo nguyên lý chuồng bồ câu có $x^2 \equiv -1 - y^2$ nào đó. Khi đó
$$
m p = x^2 + y^2 + 1^2 + 0^2 \quad \text{with} \quad 0 < m p \leq 2 \bigl( \tfrac{p}{2} \bigr)^2 + 1 < p^2 ,
$$
nên $0 < m < p$.

Bây giờ gọi $m$ là số nguyên dương nhỏ nhất sao cho $mp$ là tổng của bốn bình phương, nên $m < p$. Ta chứng minh $m = 1$. Giả sử $m > 1$, và cho $mp = a^2 + b^2 + c^2 + d^2$.

Nếu $m$ chẵn, thì có một số chẵn các số lẻ trong $a, b, c, d$, nên ta có thể sắp xếp chúng sao cho $a \equiv b$ và $c \equiv d \pmod 2$. Khi đó
$$
\frac{m}{2} \, p = \Bigl( \frac{a + b}{2} \Bigr)^2 + \Bigl( \frac{a - b}{2} \Bigr)^2 + \Bigl( \frac{c + d}{2} \Bigr)^2 + \Bigl( \frac{c - d}{2} \Bigr)^2 ,
$$
là một tổng của bốn bình phương của các số nguyên, mâu thuẫn với cách chọn $m$.

Nếu $m$ lẻ, thì $m \geq 3$. Chọn $w \equiv a$, $x \equiv b$, $y \equiv c$, $z \equiv d \pmod m$ với $|w|, |x|, |y|, |z| < m/2$. Khi đó $w^2 + x^2 + y^2 + z^2 \equiv mp \equiv 0 \pmod m$, nên nó bằng $m r$ với $0 \leq r < m$. Nếu $r = 0$, thì $w = x = y = z = 0$, nên $m$ chia hết $a, b, c, d$, và $m^2 \mid mp$. Khi đó $m \mid p$, điều không thể xảy ra với $1 < m < p$. Vậy $0 < r < m$. Theo đẳng thức Euler, $(mp)(mr) = m^2 r p$ là tổng của bốn bình phương ở vế phải. Mỗi số hạng trong bốn số hạng đó chia hết cho $m$: số hạng thứ nhất $\equiv a^2 + b^2 + c^2 + d^2 \equiv 0$, số hạng thứ hai $\equiv ab - ba + cd - dc = 0$, và cứ thế. Chia mỗi số hạng cho $m$ thì viết được $rp$ dưới dạng tổng của bốn bình phương, với $0 < r < m$. Điều này mâu thuẫn với cách chọn $m$.

Vậy $m = 1$, và $p$ là tổng của bốn bình phương. Mọi $n \geq 2$ là tích của các số nguyên tố, nên nó là tổng của bốn bình phương theo đẳng thức Euler, còn với $0$ và $1$ thì điều này hiển nhiên.
:::

::: lean thm:sqs-four-squares
:::

Đây là **định lý bốn bình phương**. Chứng minh là một phép xuống thang: từ một biểu diễn của $mp$, nó dựng một biểu diễn của $rp$ với $r < m$. Chương 9 dùng phương pháp xuống thang để chứng minh một số phương trình không có nghiệm.

Với $n$ nhỏ, một phép tìm kiếm nhanh chóng tìm ra bốn bình phương. Hàm `FourSquares` của gói `squares` thử $a \geq b \geq c \geq d$ từ trên xuống, với $d$ lấy từ một căn bậc hai nguyên. Phép kiểm thử của nó kiểm tra mọi $n \leq 10^4$.

```go file=examples/T1/squares/squares.go region=four
    for a := isqrt(n); ; a-- {
        for b := min(a, isqrt(n-a*a)); ; b-- {
            m := n - a*a - b*b // left for c^2 + d^2, with c >= d
            for c := min(b, isqrt(m)); 2*c*c >= m; c-- {
                d := isqrt(m - c*c)
                if d*d == m-c*c {
                    return [4]uint64{a, b, c, d}
                }
                if c == 0 {
                    break
                }
            }
            if b == 0 {
                break
            }
        }
    }
```

Số các biểu diễn cũng có một công thức. Gọi $r_4(n)$ là số bộ bốn $(a, b, c, d) \in \mathbb{Z}^4$ với $a^2 + b^2 + c^2 + d^2 = n$. Năm 1829, Jacobi chứng minh rằng
$$
r_4(n) = 8 \sum_{d \mid n, \ 4 \nmid d} d
$$
với $n \geq 1$ [@hardy2008]. Chẳng hạn $r_4(1) = 8$, từ $\pm 1$ ở một trong bốn vị trí, và $r_4(2) = 8 (1 + 2) = 24$. Tổng này ít nhất bằng $8$, nên công thức cho một chứng minh thứ hai của định lý Lagrange.

::: check chk:sqs-four
1. Viết 15, 23 và 30 dưới dạng tổng của bốn bình phương.
2. Với $p = 11$, tìm $x$ và $y$ với $x^2 + y^2 + 1 \equiv 0 \pmod{11}$, như trong bước đầu tiên của chứng minh.
3. Tính $r_4(3)$ từ công thức Jacobi, và kiểm tra bằng cách liệt kê.
:::
