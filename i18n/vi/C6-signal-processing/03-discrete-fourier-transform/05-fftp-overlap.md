---
title: "Tích chập dài"
source: content/C6-signal-processing/03-discrete-fourier-transform/05-fftp-overlap.md
source_hash: "2b2436d0"
translator: agent
reviewed_by: ""
---

Một bộ lọc có $M + 1$ hệ số tác động lên một tín hiệu theo $y[n] = \sum_{m=0}^{M} h[m]\, x[n - m]$. Việc này tốn $M + 1$ phép nhân cho mỗi mẫu. Một phép biến đổi cho cả tín hiệu thì rẻ hơn, nhưng một cuộc điện thoại đang diễn ra thì chưa có mẫu cuối cùng. Ta cắt tín hiệu thành các khối.

::: proposition prop:fftp-overlap-add (Chồng và cộng) {lean="none: the block decomposition of a convolution with the overlaps of the blocks is a bookkeeping of finite sums with no short proof from Mathlib"}
Cho $h$ là một bộ lọc có $h[n] = 0$ với $n < 0$ và với $n > M$. Cho $x$ là một tín hiệu có $x[n] = 0$ với $n < 0$, cho $B \ge 1$, và cho
$$ x_j[n] = \begin{cases} x[n] & \text{nếu } jB \le n < (j+1)B , \\ 0 & \text{trong trường hợp còn lại,} \end{cases} \qquad j = 0, 1, 2, \dots $$

(a) $y = h * x$ bằng $\sum_{j \ge 0} h * x_j$, và tại mỗi $n$ chỉ có hữu hạn số hạng khác không.

(b) $h * x_j$ bằng không bên ngoài $jB \le n < (j+1)B + M$.

(c) Cho $L \ge B + M$. Khi đó các giá trị của $h * x_j$ từ $n = jB$ đến $jB + L - 1$ là tích chập vòng độ dài $L$ của bộ lọc $h[0], \dots, h[M]$ và khối $x[jB], \dots, x[jB + B - 1]$, cả hai được nối thêm các số không.
:::

::: proof
(a) $x = \sum_j x_j$ với nhiều nhất một số hạng khác không tại mỗi $n$, và $y[n]$ là một tổng hữu hạn các $h[m]\, x[n - m]$.

(b) Nếu $h[m]\, x_j[n - m] \ne 0$ thì $0 \le m \le M$ và $jB \le n - m \le (j+1)B - 1$. Cộng hai điều này lại.

(c) Đây là @prop:tgi-zero-padding cho hai tín hiệu hữu hạn có độ dài $M + 1$ và $B$, mà tích chập của chúng có độ dài $B + M \le L$.
:::

Đầu ra của hai khối kề nhau chồng lên nhau ở $M$ chỗ, và ở đó ta cộng chúng lại. Đây là **phương pháp cộng chồng**, và @fig:fftp-overlap cho thấy nó với ba khối.

::: algorithm alg:fftp-overlap-add (Phương pháp cộng chồng)
Đầu vào: một tín hiệu $x$ có $x[n] = 0$ với $n < 0$, một bộ lọc $h[0], \dots, h[M]$, một độ dài $L > M$.

1. $B \leftarrow L - M$, và $H \leftarrow$ biến đổi của $h$ được nối thêm các số không đến độ dài $L$
2. $y \leftarrow 0$
3. với $j = 0, 1, 2, \dots$ chừng nào tín hiệu còn
4. | $V \leftarrow$ biến đổi của $x[jB], \dots, x[jB + B - 1]$ được nối thêm các số không đến độ dài $L$
5. | $v \leftarrow$ biến đổi ngược của $H[k] V[k]$
6. | $y[jB + n] \leftarrow y[jB + n] + v[n]$ với $n = 0, \dots, L - 1$
7. | các giá trị $y[jB], \dots, y[jB + B - 1]$ không còn thay đổi nữa
:::

```go file=examples/C6/fft/overlap.go region=overlap
B := L - len(h) + 1
H := Mixed(complexes(h, L))
y := make([]float64, len(x)+len(h)-1)
for s := 0; s < len(x); s += B {
    Y := Mixed(complexes(x[s:min(s+B, len(x))], L))
    for k := range Y {
        Y[k] *= H[k]
    }
    for n, v := range Inverse(Y) {
        if s+n < len(y) {
            y[s+n] += real(v)
        }
    }
}
return y
```

::: figure fig:fftp-overlap {fig=c6-fftp-overlap width=1}
Một tín hiệu 60 mẫu được lọc bằng 9 hệ số $h[n] = \frac19$ theo các khối có $B = 20$. Phần trên: tín hiệu và các nhát cắt. Ở giữa: ba đầu ra $h * x_j$, mỗi đầu ra có 28 giá trị, xếp cái nọ dưới cái kia (đường liền, nét đứt và chấm chấm). Phần dưới: tổng của chúng, tức là $h * x$. Ở những chỗ tô bóng, hai đầu ra chồng lên nhau.
:::

Các khối nên dài bao nhiêu? Mỗi khối cần hai biến đổi độ dài $L$ và $L$ phép nhân, và nó cho $B = L - M$ giá trị hoàn chỉnh. Với cơ số 2, số phép nhân phức cho mỗi mẫu đầu ra là
$$ \frac{L \log_2 L + L}{L - M} . $$ {#eq:fftp-block-cost}
Một $L$ nhỏ lãng phí ở phần chồng lên nhau, còn một $L$ lớn phải trả cho lôgarit. Với một bộ lọc có 129 hệ số, tức là $M = 128$, số phép nhân như sau:

| $L$ | 256 | 512 | 1024 | 2048 | 4096 |
| --- | --- | --- | --- | --- | --- |
| $B$ | 128 | 384 | 896 | 1920 | 3968 |
| số phép nhân mỗi mẫu | 18.00 | 13.33 | 12.57 | 12.80 | 13.42 |

Lũy thừa tốt nhất của 2 là $L = 1024$, và quanh cực tiểu, chi phí thay đổi rất ít. Một phép nhân phức gồm bốn phép nhân thực, nên đó là $50.3$ phép nhân thực cho mỗi mẫu, so với $129$ của tổng trực tiếp. Tín hiệu và bộ lọc đều thực, nên một biến đổi phức có thể mang hai khối, một khối trong phần thực và một khối trong phần ảo. Khi đó con số này giảm còn $25.1$.

Cái giá phải trả là độ trễ. Giá trị $y[jB]$ chỉ có thể đi ra sau khi cả khối $j$ đã đến. Ở tốc độ 8000 mẫu mỗi giây, một khối 896 mẫu mất $0.112$ giây. Với một cuộc gọi, đó là một khoảng thời gian dài, và một khối ngắn hơn có thể tốt hơn dù tốn nhiều phép tính hơn.

::: check chk:fftp-overlap
1. Một bộ lọc có 3 hệ số và $B = 4$. Những đầu ra $y[n]$ nào nhận đóng góp từ hai khối?
2. Điều gì hỏng nếu bạn dùng $L = B$ ở bước 4?
3. Độ trễ là bao lâu với $129$ hệ số và $L = 4096$ ở tốc độ 8000 mẫu mỗi giây?
:::
