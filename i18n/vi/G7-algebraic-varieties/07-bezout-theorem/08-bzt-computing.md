---
title: "Tính các số giao"
source: content/G7-algebraic-varieties/07-bezout-theorem/08-bzt-computing.md
source_hash: "a1d6bc8f"
translator: agent
reviewed_by: ""
---


## Bảy quy tắc thành một chương trình

Chứng minh của @thm:bzt-rules là một thuật toán, nhưng nó giả thiết rằng số giao hữu hạn. Một chương trình không biết trước điều này. Ở đây @thm:bzt-bezout giúp ta: nếu $f$ và $g$ có bậc $d$ và $e$ và $i_p(f, g)$ hữu hạn thì $i_p(f, g) \le de$. Để thấy điều này, chia $f$ và $g$ cho ước chung lớn nhất của chúng. Nó khác $0$ tại $p$, vậy số giao vẫn như cũ. Sau đó dùng định lý cho hai thương.

::: algorithm alg:bzt-number (Số giao tại gốc tọa độ)
*Đầu vào:* các đa thức khác không $f, g \in k[x, y]$ bậc $d$ và $e$. *Đầu ra:* $i_0(f, g)$, một số nguyên hoặc $\infty$.

1. Đặt $n = 0$.
2. Nếu $f(0, 0) \ne 0$ hoặc $g(0, 0) \ne 0$, trả về $n$.
3. Cho $r$ và $s$ là các bậc của $f(x, 0)$ và $g(x, 0)$, với $-1$ cho đa thức không. Nếu $r > s$, đổi chỗ $f$ và $g$.
4. Nếu $r = s = -1$, trả về $\infty$.
5. Nếu $r = -1$, cộng cấp của không điểm của $g(x, 0)$ tại $0$ vào $n$, và thay $f$ bằng $f/y$.
6. Nếu $r \ge 0$, thay $g$ bằng $g - cx^{s - r}f$, trong đó $c$ làm triệt tiêu hạng tử cao nhất của $g(x, 0)$. Nếu kết quả là $0$, trả về $\infty$.
7. Nếu $n > de$, trả về $\infty$. Nếu không, quay lại bước 2.
:::

```go file=examples/G7/bezout/bezout.go region=number
n := 0
for n <= limit {
    if f[[3]int{}] != 0 || g[[3]int{}] != 0 { // a constant term
        return n
    }
    r, a := f.bottom() // the degree of f(x, 0) and its leading coefficient
    s, b := g.bottom() // the degree is -1 if y divides the polynomial
    if r > s {
        f, g, r, s, a, b = g, f, s, r, b, a
    }
    if r < 0 && s < 0 {
        return Infinite // y divides both
    }
    if r < 0 { // f = y f_1, and i(y, g) is the order of g(x, 0)
        n += g.order()
        f = f.shift(0, -1)
        continue
    }
    g = g.minus(f.shift(s-r, 0), b*inverse(a, p), p)
    if len(g) == 0 {
        return Infinite // f divides g
    }
}
return Infinite
```

Bước 5 cộng ít nhất $1$ vào $n$. Bước 6 làm giảm $r + s$, vậy nó chỉ xảy ra hữu hạn lần liên tiếp. Do đó thuật toán kết thúc. Trong bước 4 đường thẳng $y = 0$ là một thành phần chung, và kết quả $0$ trong bước 6 nghĩa là $f$ chia hết $g$. Các bước khác đi theo các quy tắc, vậy đầu ra là đúng.

Mọi bước đều ở lại trong trường của các hệ số, và chúng cho số giao trên một trường đóng đại số chứa trường đó. Chương trình tính trên $\mathbb{F}_p$. Với một điểm khác, trước hết nó đổi tọa độ. Trên $\mathbb{F}_{101}$ nó tìm được $4$ và $5$ cho hai điểm của @ex:bzt-cusp-node, $14$ cho @ex:bzt-fourteen và $16$ cho @pit:bzt-points.

## Mọi số giao từ một kết thức

Theo @prop:bzt-resultant, các số giao của mọi điểm chung có được từ một định thức của ma trận Sylvester (A5, @exr:splf-sylvester).

::: algorithm alg:bzt-resultant (Kết thức bằng nội suy)
*Đầu vào:* các dạng $F$ và $G$ bậc $d, e \ge 1$ với hệ số trong $\mathbb{F}_p$, trong đó $de < p$ và $[0 : 1 : 0]$ không nằm trên đường nào trong hai đường. *Đầu ra:* đa thức $R(x, 1)$ với $R = \operatorname{Res}_y(F, G)$.

1. Với $a = 0, 1, \dots, de$ tính định thức của ma trận Sylvester của $F(a, y, 1)$ và $G(a, y, 1)$. Đây là $R(a, 1)$.
2. Trả về đa thức bậc nhiều nhất $de$ có các giá trị này.
:::

```go file=examples/G7/bezout/bezout.go region=resultant
values := make([]int, d*e+1)
for a := range values {
    values[a] = sylvester(f.column(a, d, p), g.column(a, e, p), p)
}
return interpolate(values, p)
```

Bước 1 đúng vì các hệ số của $y^d$ trong $F$ và của $y^e$ trong $G$ là hằng số. Vậy cỡ của ma trận là như nhau với mọi $a$. Trong bước 2 cả $de + 1$ số $a$ là khác nhau trong $\mathbb{F}_p$, vì $de < p$.

Nếu $R = 0$ thì các đường cong có một thành phần chung. Nếu không, chia $R(x, 1)$ cho $x - a$ nhiều lần nhất có thể, với mỗi $a \in \mathbb{F}_p$. Điều này cho cấp của $R$ tại $[a : 1]$, và cấp tại $[1 : 0]$ là $de - \deg R(x, 1)$. Nhân tử còn lại không có không điểm trong $\mathbb{F}_p$ và ứng với các điểm chung nằm ngoài $\mathbb{P}^2(\mathbb{F}_p)$.

Với @ex:bzt-ellipses chương trình trả về các hệ số của $9(5x^2 - 4)^2$. Chúng tôi cũng thử cả hai chương trình trên $100$ cặp đường cong ngẫu nhiên có bậc từ $1$ đến $4$ trên $\mathbb{F}_{101}$. Các quy tắc cho các số giao tại các điểm chung trong $\mathbb{P}^2(\mathbb{F}_{101})$. Với kết thức chúng tôi đổi tọa độ cho đến khi các cấp của nó tại các không điểm trong $\mathbb{P}^1(\mathbb{F}_{101})$ có cùng tổng với các số này. Điều này xảy ra khi không điểm chung nào ngoài $\mathbb{P}^2(\mathbb{F}_{101})$ nằm trên một không điểm như thế. Bậc của $R$ là $de$ trong mọi trường hợp.

::: check chk:bzt-computing
1. Chạy theo @alg:bzt-number với $f = y^2 - x^2$ và $g = y^2 - x^3$.
2. Chạy theo nó với $f = x + xy$ và $g = x + x^2$. Điều gì sẽ xảy ra nếu không có bước 7?
3. Hai đường conic trên $\mathbb{F}_{101}$ có kết thức $R(x, 1) = (x - 3)q(x)$, trong đó $q$ bất khả quy trên $\mathbb{F}_{101}$ và có bậc $3$. Hai đường conic có bao nhiêu điểm chung, và bao nhiêu điểm trong số đó nằm trong $\mathbb{P}^2(\mathbb{F}_{101})$?
:::
