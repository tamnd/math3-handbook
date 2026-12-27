---
title: "Giả thuyết"
source: content/T4-elliptic-curves/12-bsd-modularity/03-bsdm-conjecture.md
source_hash: "e1b76da8"
translator: agent
reviewed_by: ""
---

Theo @thm:bsdm-continuation, hàm $L(E, s)$ là hàm nguyên. Mục 12.1 gợi ý rằng một đường cong có hạng $r$ có một không điểm cấp $r$ tại $s = 1$. Mục này phát biểu giả thuyết và kiểm tra nó trên bốn đường cong.

## Hạng giải tích

::: definition def:bsdm-analytic-rank (Hạng giải tích)
Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$. Ta gọi **hạng giải tích** $r_{\mathrm{an}}$ của $E$ là cấp triệt tiêu của $L(E, s)$ tại $s = 1$: số $k \ge 0$ nhỏ nhất với $L^{(k)}(E, 1) \ne 0$.
:::

Cấp này hữu hạn, vì $L(E, s)$ không phải là hàm không: theo @prop:bsdm-convergence, nó dần tới $a_1 = 1$ khi $s \to +\infty$ dọc theo trục thực.

Số gốc quyết định tính chẵn lẻ của $r_{\mathrm{an}}$. Đặt $s = 1 + u$ trong @eq:bsdm-functional-equation. Nó trở thành $\Lambda(E, 1 + u) = w(E)\,\Lambda(E, 1 - u)$, nên $\Lambda(E, 1 + u)$ là một hàm chẵn theo $u$ khi $w(E) = 1$ và là một hàm lẻ khi $w(E) = -1$. Khi đó chuỗi Taylor của nó tại $u = 0$ chỉ có các lũy thừa chẵn hoặc chỉ có các lũy thừa lẻ. Nhân tử $(\sqrt{N}/2\pi)^s\Gamma(s)$ chỉnh hình và khác không tại $s = 1$, nên $\Lambda$ và $L$ triệt tiêu với cùng cấp tại đó. Do đó
$$ w(E) = (-1)^{r_{\mathrm{an}}} . $$ {#eq:bsdm-parity}
Nói riêng, $L(E, 1) = 0$ mỗi khi $w(E) = -1$. Với 37a và 5077a, số gốc bằng $-1$, nên $L(E, 1) = 0$ mà không cần tính toán gì.

## Phát biểu

Birch và Swinnerton-Dyer phát biểu giả thuyết cho các đường cong có phép nhân phức, khi đó thác triển của $L(E, s)$ đã được biết [@birch1965]. Ngày nay nó được phát biểu cho mọi đường cong trên $\mathbb{Q}$. Hai phần của nó tạo thành **giả thuyết Birch và Swinnerton-Dyer**.

::: remark rem:bsdm-weak (Dạng yếu)
Với mọi đường cong eliptic $E$ trên $\mathbb{Q}$, hạng của $E(\mathbb{Q})$ bằng hạng giải tích $r_{\mathrm{an}}$.
:::

Dạng mạnh cần thêm bốn đại lượng. Chu kỳ thực $\Omega_E$ là tích phân của $|\omega|$ trên $E(\mathbb{R})$ với một phương trình tối tiểu (@def:ctor-real-period). Regulator $R_E$ là định thức của $(\tfrac12\langle P_i, P_j \rangle)$ với các phần tử sinh $P_1, \dots, P_r$ của $E(\mathbb{Q})$ theo môđun phần xoắn (Chương 4), và $R_E = 1$ khi $r = 0$. Số Tamagawa $c_p$ là chỉ số $[E(\mathbb{Q}_p) : E_0(\mathbb{Q}_p)]$, trong đó $E_0(\mathbb{Q}_p)$ là nhóm con các điểm rút gọn thành các điểm không kỳ dị [@silverman2009, Chapter VII]. Nó bằng 1 tại các số nguyên tố tốt. Đại lượng cuối cùng là nhóm Tate-Shafarevich Ш$(E)$, mà Chương 5 đã dựng phần 2-xoắn của nó từ các 2-phủ. T16 định nghĩa toàn bộ nhóm bằng đối đồng điều Galois. Tính hữu hạn của nó chưa được biết trong trường hợp tổng quát, nên dạng mạnh giả thiết điều đó.

::: remark rem:bsdm-strong (Dạng mạnh)
Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$ có hạng $r$. Khi đó Ш$(E)$ hữu hạn, có cấp $m$ nào đó, và
$$ \frac{L^{(r)}(E, 1)}{r!} = \frac{m \cdot \Omega_E \cdot R_E \cdot \prod_{p \mid N} c_p}{(\#E(\mathbb{Q})_{\mathrm{tors}})^2} . $$ {#eq:bsdm-strong}
:::

Cả hai dạng đều là nhận xét vì chúng không phải là định lý. Mục 12.6 liệt kê những gì đã được chứng minh. Với bốn đường cong của Mục 12.1, mọi số Tamagawa đều bằng 1 [@cremona1997]. Khi đó @eq:bsdm-strong dự đoán $L^{(r)}(E, 1)/r! = m\,\Omega_E R_E/(\#E(\mathbb{Q})_{\mathrm{tors}})^2$, và các giá trị tính được cho $m$.

## Tính hệ số đầu

Tích Euler vô dụng tại $s = 1$, nhưng tích phân @eq:bsdm-lambda-integral cho các chuỗi hội tụ nhanh. Tại $s = 1$, nhân tử $(\sqrt{N}/2\pi)^s\Gamma(s)$ bằng $A = \sqrt{N}/2\pi$, và
$$ A\,L(E, 1) = \Lambda(E, 1) = (1 + w)\int_1^\infty g(t)\,dt = (1 + w)\sum_{n \ge 1} a_n \frac{e^{-2\pi n/\sqrt{N}}}{2\pi n/\sqrt{N}} . $$
Chia cho $A$,
$$ L(E, 1) = (1 + w)\sum_{n \ge 1} \frac{a_n}{n}e^{-2\pi n/\sqrt{N}} . $$ {#eq:bsdm-l-one}
Với $N = 11$, nhân tử $e^{-2\pi n/\sqrt{N}}$ giảm đi $e^{-1.89}$ ở mỗi bước, và 25 số hạng cho hai mươi chữ số.

Khi $w = -1$, ta lấy đạo hàm @eq:bsdm-lambda-integral thay vào đó. Đạo hàm của nó tại $s = 1$ là $2\int_1^\infty g(t)\log t\,dt$. Vì $L(E, 1) = 0$, quy tắc đạo hàm của tích cho $\Lambda'(E, 1) = A\,L'(E, 1)$. Tích phân từng phần cho $\int_1^\infty e^{-xt}\log t\,dt = E_1(x)/x$, với $E_1$ như dưới đây, vì $\log 1 = 0$ triệt tiêu số hạng biên. Vậy
$$ L'(E, 1) = 2\sum_{n \ge 1} \frac{a_n}{n}E_1\Bigl(\frac{2\pi n}{\sqrt{N}}\Bigr) , \qquad E_1(x) = \int_1^\infty \frac{e^{-xt}}{t}\,dt . $$ {#eq:bsdm-l-prime}
Các bước tương tự đúng với mọi $r$. Giả sử $w = (-1)^r$ và $L^{(k)}(E, 1) = 0$ với $k < r$. Khi đó $\Lambda^{(r)}(E, 1) = A\,L^{(r)}(E, 1)$, vì mọi số hạng khác của quy tắc Leibniz đều chứa một đạo hàm cấp thấp hơn của $L$. Lấy đạo hàm @eq:bsdm-lambda-integral $r$ lần cho $2\int_1^\infty g(t)(\log t)^r\,dt$. Một lần tích phân từng phần biến $(\log t)^r$ thành $r(\log t)^{r - 1}/(xt)$, nên
$$ \frac{L^{(r)}(E, 1)}{r!} = 2\sum_{n \ge 1}\frac{a_n}{n}G_r\Bigl(\frac{2\pi n}{\sqrt{N}}\Bigr) , \qquad G_r(x) = \frac{1}{(r - 1)!}\int_1^\infty e^{-xt}(\log t)^{r - 1}\frac{dt}{t} . $$ {#eq:bsdm-leading}
Với $r = 1$ đây là @eq:bsdm-l-prime, và với $G_0(x) = e^{-x}$ nó bao gồm cả @eq:bsdm-l-one nữa.

::: algorithm alg:bsdm-l-value (Hệ số đầu tại s = 1)
Đầu vào: một phương trình Weierstrass tối tiểu; độ dẫn $N$ của nó; một cấp $r \ge 0$ với $w = (-1)^r$.
1. $M \gets \lfloor 45\sqrt{N}/2\pi \rfloor + 1$, sao cho $e^{-2\pi M/\sqrt{N}} < e^{-45}$
2. tính $a_1, \dots, a_M$ từ $a_p$ bằng @alg:bsdm-ap và @prop:bsdm-local-factor
3. $S \gets 0$
4. với $n = 1, \dots, M$ mà $a_n \ne 0$:
5. | $x \gets 2\pi n/\sqrt{N}$
6. | $S \gets S + (a_n/n)\,G_r(x)$, với $G_r(x)$ tính bằng công thức Simpson sau phép đổi biến $t = e^u$
7. trả về $2S$, chính là $L^{(r)}(E, 1)/r!$ khi $L$ triệt tiêu với cấp ít nhất $r$
:::

Phép đổi biến $t = e^u$ cho $G_r(x) = \frac{1}{(r - 1)!}\int_0^\infty e^{-xe^u}u^{r - 1}\,du$, với một hàm dưới dấu tích phân trơn và giảm nhanh. Hàm `Leading` cài đặt thuật toán.

```go file=examples/T4/lseries/lvalue.go region=lvalue
// Leading returns 2 * sum of (a_n/n) G_r(2 pi n/sqrt N) over n >= 1, where
// G_0(x) = exp(-x) and G_r(x) is the integral of exp(-xt) (log t)^(r-1)/t
// over [1, infinity), divided by (r - 1)!. When the root number is
// (-1)^r and L(E, s) vanishes to order at least r at s = 1, this is
// L^(r)(E, 1)/r!. For r = 0 it is L(E, 1), and for r = 1 it is L'(E, 1).
func Leading(c ecfp.Curve, N int64, r int) float64 {
    M := terms(N)
    a := Coefficients(c, M)
    fact := 1.0
    for i := 2; i < r; i++ {
        fact *= float64(i)
    }
    s := 0.0
    for n := 1; n <= M; n++ {
        if a[n] == 0 {
            continue
        }
        x := 2 * math.Pi * float64(n) / math.Sqrt(float64(N))
        g := math.Exp(-x)
        if r > 0 {
            g = tail(x, -1, r-1) / fact
        }
        s += float64(a[n]) / float64(n) * g
    }
    return 2 * s
}
```

Thuật toán không thể chứng minh rằng các đạo hàm cấp thấp hơn triệt tiêu. Theo @eq:bsdm-parity, cấp triệt tiêu $r$ thỏa mãn $(-1)^r = w$. Với 389a, có $w = 1$, đẳng thức $L(E, 1) = 0$ suy ra từ một phép tính chính xác bằng các ký hiệu modula [@cremona1997, Chapter 2], và khi đó $L'(E, 1) = 0$ theo tính chẵn lẻ. Với 5077a, có $w = -1$, tính chẵn lẻ cho $L(E, 1) = 0$. Đẳng thức $L'(E, 1) = 0$ được Buhler, Gross và Zagier chứng minh bằng định lý của Mục 12.6, và khi đó $L''(E, 1) = 0$ theo tính chẵn lẻ, trong khi bằng số ta chỉ thấy một giá trị nhỏ hơn $10^{-15}$.

## Kiểm tra trên đường cong có độ dẫn 37

::: proposition prop:bsdm-37-check (Dạng mạnh cho 37a, bằng số)
Cho $E$ là $y^2 + y = x^3 - x$ và $P = (0, 0)$. Khi đó $L(E, 1) = 0$, và tới mười chữ số thập phân
$$ L'(E, 1) = 0.3059997738 = \Omega_E \cdot \hat{h}(P) , $$
với $\Omega_E = 5.9869172925$ và $\hat{h}(P) = 0.0511114082$. Nếu $E(\mathbb{Q})$ được sinh bởi $P$, dạng mạnh đúng cho $E$ với $m = 1$, tới độ chính xác này.
:::

::: proof
Số gốc là $w = -1$, nên $L(E, 1) = 0$ theo @eq:bsdm-parity. Áp dụng @eq:bsdm-l-prime với $N = 37$ và 44 số hạng của bước 1. Các ước của $n$ ghép thành cặp $d$ và $n/d$, nên $d(n) \le 2\sqrt{n}$ và $|a_n| \le d(n)\sqrt{n} \le 2n$. Khi đó mỗi số hạng bị bỏ qua không vượt quá $4E_1(x) \le 4e^{-x}/x$, với $x = 2\pi n/\sqrt{37} > 45$. Các số hạng bị bỏ qua tạo thành một phần đuôi hình học có độ lớn dưới $10^{-20}$. Chương trình cho $L'(E, 1) = 0.3059997738$, với sai số làm tròn nhỏ hơn rất nhiều so với chữ số thứ mười.

Chu kỳ thực là giá trị của Chương 8. Chương 4 đã tìm được $\hat{h}(P) = 0.0511114082$, và với $r = 1$ regulator là định thức cỡ $1 \times 1$, tức $\tfrac12\langle P, P \rangle = \hat{h}(P)$. Tích là $5.9869172925 \times 0.0511114082 = 0.3059997738$. Phần xoắn của $E(\mathbb{Q})$ tầm thường và $c_{37} = 1$ [@cremona1997]. Vậy @eq:bsdm-strong đúng với $m = 1$.
:::

Mệnh đề này là một phép tính, không phải một chứng minh. Các định lý của Mục 12.6 chứng minh rằng 37a có hạng 1 và Ш$(E)$ hữu hạn, nhưng không chứng minh được cấp của nó.

## Bốn đường cong

Chương trình cho các số sau, với $r$ là hạng của Mục 12.1, $L^* = L^{(r)}(E, 1)/r!$ và $T = \#E(\mathbb{Q})_{\mathrm{tors}}$.

| Đường cong | $r$ | $w$ | $L^*$ | $\Omega_E$ | $R_E$ | $T$ | $\Omega_E R_E/T^2$ |
|-----|---|---|----------|----------|----------|---|----------|
| 11a3 | 0 | $+1$ | 0.2538418609 | 6.3460465214 | 1 | 5 | 0.2538418609 |
| 37a | 1 | $-1$ | 0.3059997738 | 5.9869172925 | 0.0511114082 | 1 | 0.3059997738 |
| 389a | 2 | $+1$ | 0.7593165003 | 4.9804251217 | 0.1524601779 | 1 | 0.7593165003 |
| 5077a | 3 | $-1$ | 1.7318499001 | 4.1516879831 | 0.4171435588 | 1 | 1.7318499001 |

Các regulator đến từ các phần tử sinh của Mục 12.1, với $\langle P, Q \rangle = \hat{h}(P + Q) - \hat{h}(P) - \hat{h}(Q)$. Chúng khác 0. Ở mọi hàng, cột $L^*$ và cột cuối trùng nhau tới mười chữ số, nên @eq:bsdm-strong dự đoán $m = 1$.

@fig:bsdm-l-graph vẽ $L(E, s)$ gần $s = 1$ bằng hàm `Value`, hàm này tính @eq:bsdm-lambda-integral.

::: figure fig:bsdm-l-graph {fig=t4-bsdm-l-graph width=0.85}
Các giá trị $L(E, s)$ với $s$ thực từ $0.7$ đến $1.5$, cho các đường cong 11a3, 37a, 389a và 5077a có hạng 0, 1, 2 và 3. Mỗi đồ thị có một không điểm tại $s = 1$ với cấp bằng hạng. Nó cắt trục với hạng 1 và 3, tiếp xúc với trục với hạng 2, và nằm phía trên trục với hạng 0.
:::

::: check chk:bsdm-conjecture
1. Một đường cong có $w(E) = 1$ và $L(E, 1) \ne 0$. Dạng yếu dự đoán gì về hạng của nó?
2. Với 11a3, hãy tính $\Omega_E/25$ và so sánh nó với $L(E, 1)$.
3. Vì sao số hạng $n = 1$ chiếm ưu thế trong @eq:bsdm-l-one khi $N$ nhỏ?
:::
