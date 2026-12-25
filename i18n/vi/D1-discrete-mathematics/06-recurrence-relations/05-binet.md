---
title: Công thức Binet và tỉ số vàng
source: content/D1-discrete-mathematics/06-recurrence-relations/05-binet.md
source_hash: "1213a52d"
translator: agent
reviewed_by: ""
---

Quy tắc Fibonacci $F_n = F_{n-1} + F_{n-2}$ có đa thức đặc trưng $x^2 - x - 1$. Theo công thức nghiệm của phương trình bậc hai, các nghiệm của nó là $(1 \pm \sqrt{5})/2$. Nghiệm lớn hơn có một tên gọi riêng.

## Tỉ số vàng

::: definition def:golden-ratio (Tỉ số vàng)
**Tỉ số vàng** là số $\phi = \frac{1 + \sqrt{5}}{2} \approx 1.618$. Ta viết $\psi = \frac{1 - \sqrt{5}}{2} \approx -0.618$ cho nghiệm còn lại của $x^2 - x - 1$.
:::

::: lean def:golden-ratio
:::

Hai nghiệm của $x^2 - x - 1$ có tổng bằng 1 và tích bằng $-1$, nên
$$ \phi^2 = \phi + 1 , \qquad \psi^2 = \psi + 1 , \qquad \phi + \psi = 1 , \qquad \phi \psi = -1 , \qquad \phi - \psi = \sqrt{5} . $$ {#eq:rec-phi-facts}
Đặc biệt $\psi = -1/\phi$, nên $\lvert \psi \rvert < 1$. Tên gọi này đến từ hình học. Một hình chữ nhật có các cạnh $\phi$ và 1 có một hình dạng đặc biệt. Cắt bỏ một hình vuông cạnh 1. Phần còn lại là một hình chữ nhật có các cạnh 1 và $\phi - 1 = 1/\phi$, có cùng hình dạng với hình chữ nhật ban đầu. @fig:rec-spiral vẽ các hình chữ nhật ghép từ những hình vuông có cạnh là các số Fibonacci, với hình dạng ngày càng gần hình dạng này.

::: figure fig:rec-spiral {fig=d1-golden-spiral width=0.7}
Các hình vuông có cạnh 1, 1, 2, 3, 5, 8 và 13 lấp đầy một hình chữ nhật 21 nhân 13. Mỗi hình vuông nằm trên một cạnh dài của hình chữ nhật tạo bởi các hình vuông trước nó, và một phần tư đường tròn trong mỗi hình vuông tạo thành một đường xoắn ốc. Sau $k$ hình vuông, hình chữ nhật có các cạnh $F_k$ và $F_{k+1}$.
:::

## Công thức Binet

::: theorem thm:binet (Công thức Binet)
Với mọi $n \ge 0$,
$$ F_n = \frac{\phi^n - \psi^n}{\sqrt{5}} . $$ {#eq:rec-binet}
:::

::: proof
Các nghiệm $\phi$ và $\psi$ của $x^2 - x - 1$ phân biệt. Theo @thm:distinct-roots-solution, $F_n = b_1 \phi^n + b_2 \psi^n$ với các số $b_1$ và $b_2$ nào đó. Các giá trị ban đầu cho $b_1 + b_2 = F_0 = 0$ và $b_1 \phi + b_2 \psi = F_1 = 1$. Vậy $b_2 = -b_1$ và $b_1 (\phi - \psi) = 1$, tức là $b_1 = 1/\sqrt{5}$.
:::

::: lean thm:binet
:::

F1 Chương 7 chứng minh cùng công thức này bằng quy nạp mạnh (@exr:ind-binet), nhưng chứng minh ở đó cần biết công thức trước. Ở đây công thức tự xuất hiện từ phương pháp. Đó là một công thức lạ: vế phải chứa căn bậc hai của 5, nhưng giá trị của nó là một số nguyên với mọi $n$. Số hạng thứ hai nhỏ, và điều này cho một công thức đơn giản hơn.

::: proposition prop:rec-fib-nearest (Số nguyên gần nhất)
Với mọi $n \ge 0$, $F_n$ là số nguyên gần $\phi^n / \sqrt{5}$ nhất.
:::

::: proof
Theo @eq:rec-binet, $F_n - \phi^n/\sqrt{5} = -\psi^n/\sqrt{5}$. Vì $\lvert \psi \rvert < 1$ và $\sqrt{5} > 2$, hiệu này có giá trị tuyệt đối nhỏ hơn $\frac12$.
:::

::: lean prop:rec-fib-nearest
:::

Vậy $F_n$ tăng như một lũy thừa của $\phi$, gấp khoảng 1.618 lần sau mỗi bước, như @fig:rec-growth đã cho thấy. Tính theo chữ số thập phân, $F_n$ có khoảng $n \log_{10} \phi \approx 0.209 n$ chữ số: $F_{100} = 354224848179261915075$ có 21 chữ số. Thương của hai số liền nhau tiến gần tới $\phi$, như trong @fig:rec-ratio.

::: proposition prop:rec-fib-ratio (Thương của hai số liền nhau)
Với mọi $n \ge 0$, $F_{n+1} - \phi F_n = \psi^n$. Vậy với $n \ge 1$,
$$ \frac{F_{n+1}}{F_n} - \phi = \frac{\psi^n}{F_n} , $$
số này âm khi $n$ lẻ, dương khi $n$ chẵn, và có giá trị tuyệt đối nhỏ hơn $0.62^n$.
:::

::: proof
Theo @eq:rec-binet, $\sqrt{5} (F_{n+1} - \phi F_n) = \phi^{n+1} - \psi^{n+1} - \phi^{n+1} + \phi \psi^n = \psi^n (\phi - \psi) = \sqrt{5} \, \psi^n$. Chia cho $F_n \ge 1$. Dấu là dấu của $\psi^n$, và $\lvert \psi \rvert < 0.62$.
:::

::: lean prop:rec-fib-ratio
:::

::: figure fig:rec-ratio {fig=d1-fibonacci-ratio width=0.85}
Các thương $F_{n+1}/F_n$ với $n = 1$ đến 12. Chúng nằm dưới đường nét đứt tại $\phi$ khi $n$ lẻ và nằm trên nó khi $n$ chẵn. Từ $n = 9$ trở đi, chúng khác $\phi$ ít hơn 0.001.
:::

Hiệu $\psi^n / F_n$ nhỏ đi khoảng $\phi^2 \approx 2.6$ lần sau mỗi bước. Vậy các thương $F_{n+1}/F_n$ tiến gần $\phi$ tùy ý, và N1 sẽ nói rằng chúng dần tới $\phi$.

## Phương pháp nhân đôi nhanh

Làm thế nào để tính $F_n$ với $n$ lớn, chẳng hạn $n = 10^6$? Vòng lặp của F1 (@alg:fib-iter) thực hiện $n$ phép cộng. @prop:rec-fib-nearest trông nhanh hơn, nhưng nó cần $\phi$ chính xác tới khoảng $0.209n$ chữ số, trong khi số dấu phẩy động chỉ có khoảng 16 chữ số. Cách thứ ba nhảy từ $F_k$ tới $F_{2k}$.

::: proposition prop:rec-doubling (Công thức nhân đôi)
Với mọi $m \ge 1$ và $n \ge 0$, $F_{m+n} = F_m F_{n+1} + F_{m-1} F_n$. Đặc biệt, với mọi $k \ge 0$,
$$ F_{2k} = F_k (2F_{k+1} - F_k) , \qquad F_{2k+1} = F_k^2 + F_{k+1}^2 . $$
:::

::: proof
Cố định $m \ge 1$ và dùng quy nạp mạnh theo $n$. Với $n = 0$, vế phải là $F_m \cdot 1 + F_{m-1} \cdot 0 = F_m$, và với $n = 1$ nó là $F_m + F_{m-1} = F_{m+1}$. Nếu công thức đúng với $n$ và $n + 1$, cộng hai đẳng thức: các vế trái cho $F_{m+n} + F_{m+n+1} = F_{m+n+2}$, và các vế phải cho $F_m F_{n+3} + F_{m-1} F_{n+2}$. Đây là công thức với $n + 2$.

Với $m = n = k \ge 1$, công thức cho $F_{2k} = F_k F_{k+1} + F_{k-1} F_k = F_k (F_{k+1} + F_{k-1})$, và $F_{k-1} = F_{k+1} - F_k$. Với $m = k + 1$ và $n = k$, nó cho $F_{2k+1} = F_{k+1}^2 + F_k^2$. Cả hai cũng đúng với $k = 0$, vì $F_0 = 0$ và $F_1 = 1$.
:::

::: lean prop:rec-doubling
:::

Các công thức nhân đôi đưa cặp $(F_k, F_{k+1})$ tới $(F_{2k}, F_{2k+1})$, và sau đó một phép cộng cho $(F_{2k+1}, F_{2k+2})$. Viết $n$ trong cơ số 2 và đọc các bit của nó từ trái sang. Nếu $k$ là số tạo bởi các bit đã đọc, bit tiếp theo $\beta$ biến $k$ thành $2k + \beta$.

::: algorithm alg:fast-doubling (Nhân đôi nhanh)
1. cho $n \in \mathbb{N}$ với các bit $\beta_{\ell-1} \dots \beta_1 \beta_0$ trong cơ số 2
2. đặt $(a, b) = (0, 1)$
3. với $i$ từ $\ell - 1$ giảm xuống 0
4. | đặt $(c, d) = \bigl( a(2b - a), \; a^2 + b^2 \bigr)$
5. | nếu $\beta_i = 1$ thì đặt $(a, b) = (d, c + d)$, ngược lại đặt $(a, b) = (c, d)$
6. trả về $a$
:::

::: lean alg:fast-doubling
:::

Trước mỗi vòng, $(a, b) = (F_k, F_{k+1})$, trong đó $k$ là số tạo bởi các bit đã đọc; lúc bắt đầu $k = 0$. Theo @prop:rec-doubling, vòng lặp đặt $(a, b) = (F_{2k+\beta_i}, F_{2k+\beta_i+1})$, và đây là bất biến cho $k$ tiếp theo. Sau vòng cuối, $k = n$. Vòng lặp chạy $\ell \approx \log_2 n$ lần, mỗi lần với một vài phép nhân. Trong Go, với các số nguyên lớn của gói `math/big`:

```go file=examples/D1/fibonacci/fibonacci.go region=doubling
a, b := big.NewInt(0), big.NewInt(1) // a = F_k and b = F_{k+1}, for k = 0
for i := bits.Len(uint(n)) - 1; i >= 0; i-- {
    t := new(big.Int).Lsh(b, 1)
    t.Sub(t, a)
    c := new(big.Int).Mul(a, t) // F_{2k} = F_k (2 F_{k+1} - F_k)
    d := new(big.Int).Mul(a, a)
    d.Add(d, new(big.Int).Mul(b, b)) // F_{2k+1} = F_k^2 + F_{k+1}^2
    if n>>i&1 == 1 {
        c.Add(c, d) // F_{2k+2} = F_{2k} + F_{2k+1}
        c, d = d, c // now k becomes 2k + 1
    }
    a, b = c, d // k is now 2k or 2k + 1: the bits of n read so far
}
return a
```

Các kiểm thử của `examples/D1/fibonacci` so sánh phương pháp nhân đôi nhanh với vòng lặp khi $n \le 2000$ và kiểm tra đẳng thức Cassini khi $n \le 300$. Chúng cũng tính $\phi^n/\sqrt{5}$ trong `float64` rồi làm tròn, như trong @prop:rec-fib-nearest, và tìm $n$ đầu tiên mà kết quả sai. Ví dụ trong gói in ra $F_{100}$ và số bit của $F_{300}$, rồi in $n$ đó cùng $F_n$ đúng và giá trị đã làm tròn, và sau đó một chu kỳ mà @exr:rec-pisano giải thích:

```text
354224848179261915075 208
76 3416454622906707 3416454622906706
60
```

Vậy công thức dấu phẩy động sai lần đầu tại $n = 76$, khi $F_{76}$ có 16 chữ số. Một `float64` chứa 53 bit, khoảng 16 chữ số thập phân, và sai số nhỏ trong giá trị đã lưu của $\phi$ tăng lên theo lũy thừa. Công thức là chính xác, nhưng máy tính không tính nó một cách chính xác.

::: check chk:rec-binet
1. Dùng @eq:rec-phi-facts để tính $\phi^3$ và $\phi^4$ dưới dạng $a + b\phi$ với các số nguyên $a$ và $b$.
2. Dùng @prop:rec-fib-nearest và $\phi^{10} \approx 122.99$ để tìm $F_{10}$.
3. Tính $F_{10}$, $F_{11}$, $F_{20}$ và $F_{21}$ từ $F_5 = 5$ và $F_6 = 8$ bằng các công thức nhân đôi.
:::
