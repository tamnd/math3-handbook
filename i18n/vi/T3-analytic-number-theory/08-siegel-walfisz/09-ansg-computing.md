---
title: "Tính toán"
source: content/T3-analytic-number-theory/08-siegel-walfisz/09-ansg-computing.md
source_hash: "f22be600"
translator: agent
reviewed_by: ""
---

## Mọi giá trị L từ các số lớp

Công thức số lớp biến các giá trị $L(1, \chi_D)$ thành một phép đếm các bộ ba, và chỉ một lần chạy tìm được chúng cho mọi biệt thức tới một giới hạn.

::: algorithm alg:ansg-class-number (Số lớp và các giá trị tại 1)
**Đầu vào:** một giới hạn $X \ge 3$.

1. Đặt $h(n) = 0$ với $0 \le n \le X$.
2. Với mọi số nguyên $0 \le b \le a \le c$ sao cho $a \ge 1$ và $n = 4ac - b^2 \le X$:
   | Nếu $0 < b < a < c$, cộng $2$ vào $h(n)$, cho hai dạng với $b$ và với $-b$.
   | Ngược lại, cộng $1$ vào $h(n)$.
3. Với mỗi biệt thức cơ bản $D = -n$, tính $L(1, \chi_D) = \frac{2 \pi h(n)}{w \sqrt n}$, trong đó $w = 6$ với $D = -3$, $w = 4$ với $D = -4$ và $w = 2$ trong các trường hợp khác.

**Đầu ra:** $h(D)$ và $L(1, \chi_D)$ với mọi biệt thức cơ bản thỏa mãn $-X \le D < 0$.
:::

```go file=examples/T3/siegel/classnumber.go region=classnumbers
h := make([]int32, X+1)
for a := 1; 3*a*a <= X; a++ {
    for b := 0; b <= a; b++ {
        for c := a; 4*a*c-b*b <= X; c++ {
            if 0 < b && b < a && a < c {
                h[4*a*c-b*b] += 2 // the forms with b and with -b
            } else {
                h[4*a*c-b*b]++
            }
        }
    }
}
return h
```

Vòng lặp này cần khoảng $X^{3/2}$ bước. Với $X = 10^6$, có $303\,968$ biệt thức cơ bản. Lệnh `go test -v ./T3/siegel -args -long` trong thư mục `examples` chạy toàn bộ danh sách. Lần chạy này tốn khoảng $10$ giây thời gian bộ xử lý. Các phép kiểm tra thông thường dừng ở $X = 10^5$.

Sau $-163$, giá trị nhỏ hơn đầu tiên là $L(1, \chi_{-85507}) = 0.2364$, với $h = 22$. Giá trị nhỏ nhất tới $10^6$ là $L(1, \chi_{-991027}) = 0.1988$, với $h = 63$. @fig:ansg-l-one cho thấy các $|D|$ nhỏ.

::: figure fig:ansg-l-one {fig=t3-ansg-l-one width=0.95}
Các giá trị $L(1, \chi_D)$ với các biệt thức cơ bản $|D| \le 1000$, bên trái là $D < 0$ và bên phải là $D > 0$. Các vòng tròn đánh dấu giá trị nhỏ nhất ở mỗi bên, tại $D = -163$ và tại $D = 437$.
:::

Giá trị tại $-991027$ vẫn lớn hơn $\frac{1}{2 \log \log |D|}$. Với $|D|$ lớn, định lý Siegel cho phép những giá trị nhỏ hơn nhiều, như $e^{-\sqrt{\log |D|}}$. @exr:ansg-compute xem xét thang này. Trong danh sách, các số lớp $1, 2, 3, 4, 5$ xuất hiện lần cuối tại $D = -163$, $-427$, $-907$, $-1555$ và $-2683$.

## Đếm số cách biểu diễn

::: algorithm alg:ansg-representations (Một số nguyên tố cộng một số không có ước chính phương)
**Đầu vào:** một số nguyên $n \ge 3$.

1. Đánh dấu mọi $m \le n$ là không có ước chính phương. Với mỗi $d \ge 2$ thỏa mãn $d^2 \le n$, xóa dấu của mọi bội của $d^2$.
2. Đặt $R = 0$. Với mỗi số nguyên tố $p < n$, cộng $1$ vào $R$ nếu $n - p$ vẫn còn dấu.

**Đầu ra:** $R(n)$, số cách viết $n$ thành tổng của một số nguyên tố và một số không có ước chính phương.
:::

```go file=examples/T3/siegel/representations.go region=representations
free, count := PowerFree(n, k), 0
progressions.EachPrime(n-1, func(p int) {
    if free[n-p] {
        count++
    }
})
return count
```

Ở đây $k = 2$. Với $k = 3$, chương trình đếm với các số không có ước lập phương, như trong @exr:ansg-cubefree.

## Sai số trong phạm vi của định lý

Với $A = 2$ và một $x$ cho trước, ta lấy mọi $q \le \log^2 x$ và mọi lớp nguyên tố cùng nhau với $q$, rồi tìm giá trị lớn nhất của $\big| \psi(x; q, a) - \frac{x}{\varphi(q)} \big|$.

| $x$ | $q$ lớn nhất | sai số lớn nhất | tại $q$ và $a$ | $\sqrt x$ | $x e^{-\sqrt{\log x}}$ |
|---|---|---|---|---|---|
| $10^3$ | $47$ | $20.2$ | $34$, $33$ | $31.6$ | $72.2$ |
| $10^4$ | $84$ | $63.0$ | $16$, $5$ | $100$ | $480.8$ |
| $10^5$ | $132$ | $186.8$ | $53$, $29$ | $316.2$ | $3360.5$ |
| $10^6$ | $190$ | $726.9$ | $34$, $13$ | $1000$ | $24308.7$ |

Sai số lớn nhất luôn nhỏ hơn $\sqrt x$. Cột cuối có dạng của cận trong định lý, nhưng với $1$ thay cho hằng số rất nhỏ $\kappa$. Vậy định lý yếu hơn rất nhiều so với những gì ta thấy. Giá trị của nó là ở chỗ nó đúng với mọi $x$ và mọi $q$ trong phạm vi này, không cần giả thuyết nào.

::: check chk:ansg-computing
1. Làm theo @alg:ansg-class-number với $X = 8$. Những bộ ba $(a, b, c)$ nào xuất hiện, và ta được những số lớp nào?
2. Vì sao vòng lặp đầu tiên của chương trình dừng ở $3a^2 \le X$?
3. Số lớp của $-991027$ là $63$. Nó sẽ vào khoảng bao nhiêu nếu $L(1, \chi_D)$ bằng $1$?
:::
