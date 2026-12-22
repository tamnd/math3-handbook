---
title: Phương pháp điểm yên ngựa
source: content/D2-combinatorics/11-coefficient-asymptotics/05-acf-saddle-point.md
source_hash: "80639cb7"
translator: agent
reviewed_by: ""
---

## Hệ số như một tích phân {#sec:acf-saddle-point-link link=N1}

Mục này nối chương với các tích phân và các [[power-series|chuỗi lũy thừa]] của N1. Cận điểm yên ngựa của @sec:acf-saddle-bound lớn hơn giá trị thật một thừa số tăng như một lũy thừa của $n$. Một tích phân tìm ra thừa số còn thiếu. Cho $A(z) = \sum a_k z^k$ có bán kính $R > 0$, và cho $0 < r < R$. Trên đường tròn $z = r e^{i\theta}$,
$$ a_n = \frac{1}{2\pi} \int_{-\pi}^{\pi} \frac{A(r e^{i\theta})}{r^n e^{i n \theta}} \, d\theta . $$ {#eq:acf-cauchy}
Để thấy điều này, khai triển $A(r e^{i\theta}) = \sum_k a_k r^k e^{i k \theta}$. Chuỗi hội tụ đều theo $\theta$, vì các số hạng của nó bị chặn bởi $\lvert a_k \rvert r^k$ và $\sum \lvert a_k \rvert r^k$ hội tụ, nên có thể lấy tích phân từng số hạng. Tích phân của $e^{i(k - n)\theta}$ trên $[-\pi, \pi]$ bằng $2\pi$ khi $k = n$ và bằng 0 trong các trường hợp khác, và chỉ còn lại $a_n$. Trong giải tích phức, @eq:acf-cauchy là công thức Cauchy cho các hệ số, tức là tích phân của $A(z)/z^{n+1}$ quanh đường tròn chia cho $2\pi i$.

Công thức đúng với mọi $r$, và cách chọn $r$ quyết định nó có hữu ích hay không. Với các $a_k$ không âm, hàm dưới dấu tích phân có giá trị tuyệt đối nhiều nhất là $A(r)/r^n$, và điều này lại cho @thm:acf-saddle-bound. Tại điểm yên ngựa $r = r_n$, hàm dưới dấu tích phân có một đỉnh nhọn tại $\theta = 0$, và tích phân gần với tích phân của một hàm Gauss. @fig:acf-saddle-surface cho thấy giá trị tuyệt đối $\lvert e^z / z^{n+1} \rvert$ với $n = 5$. Dọc trục thực nó có cực tiểu tại $z = n + 1 = 6$, và dọc đường tròn qua điểm này nó có cực đại. Vậy điểm này là một điểm yên ngựa của mặt. Tích phân dọc đường tròn vượt qua đèo tại điểm thấp nhất của đèo, và gần như toàn bộ giá trị của nó đến từ vùng gần đèo. Ước lượng một hệ số bằng tích phân trên đường tròn đi qua điểm yên ngựa là **phương pháp điểm yên ngựa**.

::: figure fig:acf-saddle-surface {fig=d2-acf-saddle-surface width=0.9}
Mặt $\lvert e^z / z^6 \rvert$ trên nửa mặt phẳng phải gần trục thực, cắt ở một độ cao cố định. Dọc trục thực, độ cao có cực tiểu tại $z = 6$, điểm tô màu, và dọc đường tròn $\lvert z \rvert = 6$, vẽ trên mặt, nó có cực đại tại đó. Đường tròn vượt qua đèo nằm giữa hai vùng cao.
:::

## Xấp xỉ Gauss

Cho $a_k \ge 0$, và đặt $f(s) = \log A(e^s)$ với $s < \log R$ thực. Với $r = e^s$, các hàm của @sec:acf-saddle-bound là các đạo hàm
$$ f'(s) = \frac{r A'(r)}{A(r)} = a(r), \qquad f''(s) = r \, a'(r) = b(r) . $$
Hàm dưới dấu tích phân của @eq:acf-cauchy là $\exp\bigl(f(s + i\theta) - n(s + i\theta)\bigr)$, và công thức Taylor theo $\theta$ cho
$$ f(s + i\theta) - n (s + i \theta) = f(s) - n s + i \bigl( a(r) - n \bigr) \theta - \frac{b(r)}{2} \theta^2 + O(\theta^3) . $$
Tại điểm yên ngựa $a(r) = n$, số hạng tuyến tính bằng 0, và với $\theta$ nhỏ hàm dưới dấu tích phân gần với $\bigl(A(r)/r^n\bigr) e^{-b \theta^2/2}$. Khi đó tích phân Gauss $\int_{-\infty}^{\infty} e^{-b\theta^2/2} \, d\theta = \sqrt{2\pi / b}$ của N1 dự đoán
$$ a_n \approx \frac{A(r_n)}{r_n^n \sqrt{2\pi \, b(r_n)}} . $$ {#eq:acf-saddle-estimate}
So với cận điểm yên ngựa, ước lượng này chia cho $\sqrt{2 \pi b(r_n)}$. Nhắc lại từ @eq:acf-saddle-variance rằng $b(r)$ là một phương sai. Các trọng số $a_k r^k / A(r)$ tạo thành một phân phối của $k$ với trung bình $n$, và ước lượng nói rằng phân phối này đặt khối lượng $1/\sqrt{2\pi b}$ lên trung bình của nó, như một phân phối chuẩn với phương sai $b$. Đây là dạng địa phương của định lý giới hạn trung tâm trong P1.

Dự đoán đúng khi đỉnh hẹp và phần còn lại của đường tròn đóng góp ít. W. K. Hayman tìm ra các điều kiện năm 1956 [@hayman1956].

::: theorem thm:acf-saddle-point (Định lý điểm yên ngựa của Hayman) {lean="none: Hayman's theorem, long"}
Cho $A(z) = \sum a_k z^k$ có bán kính $R$ với $0 < R \le \infty$ và $A(r) > 0$ với $r$ gần $R$. Giả sử có một hàm $\delta(r)$ với $0 < \delta(r) < \pi$ sao cho, khi $r \to R$:

1. $b(r) \to \infty$;
2. $A(r e^{i\theta}) \sim A(r) \, e^{i \theta a(r) - \theta^2 b(r)/2}$ đều với $\lvert \theta \rvert \le \delta(r)$;
3. $A(r e^{i\theta}) \sqrt{b(r)} / A(r) \to 0$ đều với $\delta(r) \le \lvert \theta \rvert \le \pi$.

Khi đó @eq:acf-saddle-estimate đúng với $\sim$ thay cho $\approx$, trong đó $r_n$ là nghiệm của $a(r_n) = n$.
:::

Một hàm có các tính chất này được gọi là [chấp nhận được]{.idx} theo nghĩa Hayman. Ta phát biểu định lý mà không chứng minh, và [@flajolet2009, Section VIII.5] chứng minh nó. Hayman cũng chứng minh rằng $e^z$ chấp nhận được, rằng $e^{A(z)}$ chấp nhận được khi $A$ chấp nhận được, và rằng $e^{P(z)}$ chấp nhận được với một đa thức thực $P$ khi các hệ số của $e^{P(z)}$ dương từ một chỉ số nào đó trở đi. Điều này bao gồm ba ví dụ dưới đây. Với $e^z$ các điều kiện dễ kiểm tra, và chứng minh của trường hợp tổng quát đi theo cùng hướng.

::: corollary cor:acf-stirling (Công thức Stirling)
$n! \sim \sqrt{2\pi n} \, (n/e)^n$.
:::

::: proof
Với $A(z) = e^z$, $a(r) = b(r) = r$ và $r_n = n$, và @eq:acf-cauchy trở thành
$$ \frac{1}{n!} = \frac{e^n}{n^n} \cdot \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{n g(\theta)} \, d\theta , \qquad g(\theta) = e^{i\theta} - 1 - i\theta . $$
Theo công thức Taylor, $g(\theta) = -\theta^2/2 + E(\theta)$ với $\lvert E(\theta) \rvert \le \lvert \theta \rvert^3 / 6$, và phần thực của $g$ là $\cos\theta - 1 \le -2\theta^2/\pi^2$ với $\lvert \theta \rvert \le \pi$. Tách tích phân tại $\lvert \theta \rvert = \delta = n^{-2/5}$. Với $\lvert \theta \rvert \le \delta$, $n \lvert E(\theta) \rvert \le n^{-1/5}/6$, nên hàm dưới dấu tích phân là $e^{-n\theta^2/2} \bigl(1 + O(n^{-1/5})\bigr)$. Tích phân của $e^{-n\theta^2/2}$ trên $\lvert \theta \rvert \le \delta$ khác $\sqrt{2\pi/n}$ ít hơn $2\sqrt{2\pi/n} \, e^{-n^{1/5}/2}$, theo chặn $e^{-x^2/2}$ cho khối lượng của một phân phối chuẩn tắc vượt quá $x$, ở đây với $x = \delta \sqrt n = n^{1/10}$. Với $\delta \le \lvert \theta \rvert \le \pi$, hàm dưới dấu tích phân nhiều nhất là $e^{-2 n^{1/5}/\pi^2}$, tức là $o(1/\sqrt n)$. Vậy tích phân bằng $\sqrt{2\pi/n} \, (1 + o(1))$, và $1/n! \sim e^n / \bigl(n^n \sqrt{2\pi n}\bigr)$.
:::

::: lean cor:acf-stirling
:::

N1 chứng minh cùng công thức này bằng tích Wallis (@thm:stirling). Ở đây nó là trường hợp đơn giản nhất của một phương pháp tổng quát. @fig:acf-gaussian cho thấy hàm dưới dấu tích phân và hàm Gauss của nó. Cận điểm yên ngựa $n! \ge (n/e)^n$ là công thức khi thiếu thừa số $\sqrt{2\pi n}$, và tỉ số $n!/\bigl(\sqrt{2\pi n}(n/e)^n\bigr)$ bằng $1.0168$ khi $n = 5$ và $1.0084$ khi $n = 10$.

::: figure fig:acf-gaussian {fig=d2-acf-gaussian width=0.9}
Giá trị tuyệt đối $e^{n(\cos\theta - 1)}$ của hàm dưới dấu tích phân cho $e^z$ trên đường tròn $\lvert z \rvert = n$, chia cho giá trị của nó tại $\theta = 0$, với $n = 5$ và $n = 30$, cùng các hàm Gauss $e^{-n\theta^2/2}$ vẽ nét đứt. Đỉnh hẹp lại như $1/\sqrt n$, và với $n = 30$ hai đường cong khó phân biệt.
:::

::: example ex:acf-bell (Các số Bell)
Với $e^{e^z - 1}$, $a(r) = r e^r$ và $b(r) = r (1 + r) e^r$. Với $r_n e^{r_n} = n$,
$$ B_n \sim n! \, \frac{e^{e^{r_n} - 1}}{r_n^n \sqrt{2\pi n (1 + r_n)}} . $$
Đây là công thức của L. Moser và M. Wyman [@moserwyman1955]. Nó gấp $1.0268$ lần $B_{10}$, $1.0072$ lần $B_{50}$ và $1.0041$ lần $B_{100}$. Điểm yên ngựa $r_n$ gần với $\log n - \log\log n$, và công thức cho thấy $\log B_n = n \log n - n \log \log n - n + o(n)$.
:::

::: example ex:acf-involutions (Phép đối hợp)
Các [[involution|phép đối hợp]] của $[n]$ có hàm sinh mũ $e^{z + z^2/2}$ (@eq:lbl-involutions). Ở đây $a(r) = r + r^2$ và $b(r) = r + 2r^2$, và điểm yên ngựa là nghiệm của $r + r^2 = n$. Ước lượng @eq:acf-saddle-estimate, nhân với $n!$, gấp $1.0141$ lần $t_{10} = 9496$ và $1.0016$ lần $t_{100}$. Khai triển nó theo $n$ cho dạng đóng $t_n \sim (n/e)^{n/2} e^{\sqrt n} / (\sqrt 2 \, e^{1/4})$, trong @exr:acf-involutions.
:::

Điểm yên ngựa là nghiệm của một phương trình một ẩn, và phương pháp Newton tìm ra nó. Hàm $s \mapsto \log a(e^s)$ tăng với đạo hàm $b(e^s)/a(e^s)$, và nó tăng chậm, nên phương pháp Newton cho phương trình $\log a(e^s) = \log n$ theo $s = \log r$ hội tụ từ một điểm xuất phát thô. Thuật toán như sau.

::: algorithm alg:acf-saddle (Điểm yên ngựa bằng phương pháp Newton)
1. đầu vào: $n$, các hàm $\log A$, $a$ và $b$, một điểm xuất phát $s_0$
2. $s \gets s_0$
3. lặp cho tới khi $\lvert \log a(e^s) - \log n \rvert < 10^{-14}$:
4. | $s \gets s - \bigl(\log a(e^s) - \log n\bigr) \, a(e^s) / b(e^s)$
5. $r \gets e^s$
6. trả về $\log A(r) - n \log r - \tfrac12 \log\bigl(2\pi b(r)\bigr)$, logarit của @eq:acf-saddle-estimate
:::

Hàm `SaddleLog` trong `examples/D2/asymptotics` chạy thuật toán này. Nó làm việc với logarit, vì $r^n$ tràn số `float64` với các số Bell khi vượt quá $n = 464$:

```go file=examples/D2/asymptotics/saddle.go region=saddle
s, logn := s0, math.Log(float64(n))
for range 200 {
    r = math.Exp(s)
    g := math.Log(f.Mean(r)) - logn
    if math.Abs(g) < 1e-14 {
        break
    }
    s -= g * f.Mean(r) / f.Var(r) // the derivative of log a(e^s) is b/a
}
r = math.Exp(s)
est = f.LogA(r) - float64(n)*s - 0.5*math.Log(2*math.Pi*f.Var(r))
```

::: check chk:acf-saddle-point-link
1. Với $A(z) = e^{2z}$, tìm $r_n$ và $b(r_n)$, và kiểm tra rằng @eq:acf-saddle-estimate cho $2^n/n!$ sai khác bởi công thức Stirling.
2. Tìm ước lượng điểm yên ngựa của $B_5 = 52$, với $r_5 \approx 1.3267$.
3. Vì sao @eq:acf-saddle-estimate không đúng với $A(z) = 1/(1 - z)$? Điều kiện nào của @thm:acf-saddle-point không thỏa mãn?
:::
