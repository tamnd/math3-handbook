---
title: "Đường đi xuống nhanh nhất"
source: content/C8-classical-mechanics/03-variational-principles/01-varp-opening.md
source_hash: "6791f4db"
translator: agent
reviewed_by: ""
---

Tháng 6 năm 1696, Johann Bernoulli hỏi các nhà toán học châu Âu về đường cong đi xuống nhanh nhất giữa hai điểm [@bernoulli1696]. Đường cong đó là **đường đoản thời**, hay brachistochrone, từ các từ Hy Lạp có nghĩa là ngắn nhất và thời gian. Ta viết bài toán của nó dưới dạng một tích phân, và ta tính tích phân đó cho các sợi dây của @fig:varp-opening.

## Thời gian dọc theo một sợi dây

Cho hạt cườm có khối lượng $m$, và đo độ sâu $y$ hướng xuống từ điểm xuất phát. Lực của sợi dây vuông góc với sợi dây và không sinh công. Vậy năng lượng $\frac12 m v^2 - mgy$ giữ nguyên giá trị của nó lúc xuất phát, là $0$, và tốc độ tại độ sâu $y$ là $v = \sqrt{2gy}$.

Cho sợi dây là $\sigma(s) = (x(s), y(s))$ với $0 \le s \le 1$, một đường cong $C^1$ có $\sigma(0) = (0, 0)$ và $y(s) > 0$ với $s > 0$. Một mẩu có độ dài $\lvert\sigma'(s)\rvert \, ds$ mất thời gian $\lvert\sigma'(s)\rvert \, ds/v$. Thời gian đi xuống là
$$ T(\sigma) = \int_0^1 \frac{\lvert\sigma'(s)\rvert}{\sqrt{2g\,y(s)}} \, ds . $$ {#eq:varp-descent-time}
Tại $s = 0$ hàm dưới dấu tích phân không nhất thiết bị chặn, vì hạt cườm xuất phát từ trạng thái nghỉ. Nếu $y'(0) > 0$, thì $y(s) \ge cs$ với một $c > 0$ nào đó và mọi $s \in [0, 1]$. Khi đó hàm dưới dấu tích phân không vượt quá $C/\sqrt s$ với một hằng số $C$, và tích phân suy rộng hội tụ.

Đường thẳng $\sigma(s) = (as, bs)$ đến điểm $(a, b)$, với $a \ge 0$ và $b > 0$, có thời gian
$$ T = \sqrt{\frac{a^2 + b^2}{2gb}} \int_0^1 \frac{ds}{\sqrt s} = \sqrt{\frac{2(a^2 + b^2)}{gb}} . $$ {#eq:varp-line-time}
Với đường xicloit (@def:pmc-cycloid) $x = r(\theta - \sin\theta)$, $y = r(1 - \cos\theta)$, phần tử độ dài là $r\sqrt{2 - 2\cos\theta} \, d\theta$ và tốc độ là $\sqrt{2gr(1 - \cos\theta)}$. Thương của chúng không đổi, bằng $\sqrt{r/g} \, d\theta$. Vậy hạt cườm đến điểm có tham số $\theta_1$ tại thời điểm
$$ T = \theta_1 \sqrt{r/g} . $$ {#eq:varp-cycloid-time}

## Tính thời gian

::: algorithm alg:varp-descent-time (Thời gian đi xuống dọc theo một đường cong)
1. đầu vào: một đường cong $C^1$ $(x(s), y(s))$ trên $[0, 1]$ với $y(0) = 0$, $y'(0) > 0$ và $y > 0$ trên $(0, 1]$; $g > 0$; số nút $n \ge 1$
2. đặt $\Sigma = 0$
3. với $i = 0, \dots, n - 1$: đặt $u = (i + \frac12)/n$ và $s = u^2$, rồi cộng $2u\lvert\sigma'(s)\rvert/\sqrt{2g\,y(s)}$ vào $\Sigma$
4. trả về $\Sigma/n$
:::

Phép thế $s = u^2$ biến @eq:varp-descent-time thành tích phân của $f(u) = 2u\lvert\sigma'(u^2)\rvert/\sqrt{2g\,y(u^2)}$ trên $[0, 1]$. Vì $y(u^2)/u^2 \to y'(0) > 0$, hàm $f$ có giới hạn hữu hạn tại $u = 0$. Vậy $f$ mở rộng được thành một hàm liên tục, và các tổng điểm giữa của nó hội tụ đến tích phân của nó. Các nút không bao giờ bằng $0$, nên bước 3 chia cho một số dương. Hàm `DescentTime` của gói `variational` thực hiện các bước này.

```go file=examples/C8/variational/variational.go region=descent
sum := 0.0
for i := 0; i < n; i++ {
    u := (float64(i) + 0.5) / float64(n)
    s := u * u
    speed := math.Sqrt(2 * g * y(s))
    sum += 2 * u * math.Hypot(dx(s), dy(s)) / speed
}
return sum / float64(n)
```

::: example ex:varp-descent-times (Bốn sợi dây đến một điểm)
Cho $(a, b) = (\pi, 2)$ và $g = 9.81$. Đường xicloit với $r = 1$ đến điểm này tại $\theta_1 = \pi$, là điểm thấp nhất của nó. Để dùng thuật toán, đặt $\theta = \pi\sqrt s$. Khi đó $y'(0) = \pi^2/2 > 0$, và $f$ không đổi.

| Sợi dây | Thời gian tính bằng s |
| --- | --- |
| đường thẳng, @eq:varp-line-time | $1.18904$ |
| cung của đường tròn tâm $(R, 0)$, $R = (\pi^2 + 4)/(2\pi) = 2.20742$ | $1.02848$ |
| parabol $y = 2\sqrt{x/\pi}$ | $1.01287$ |
| đường xicloit, $\pi/\sqrt g$ | $1.00303$ |

Đường thẳng mất nhiều thời gian hơn đường xicloit khoảng $19$ phần trăm. Một đoạn đầu dốc cho tốc độ sớm, và cái lợi đó lớn hơn cái thiệt do đường đi dài hơn. Galileo biết rằng các cung của một đường tròn nhanh hơn các dây cung của chúng, và ông suy ra rằng cung của một đường tròn là đường đi nhanh nhất [@galilei1914, Third Day]. Bảng trên cho thấy không phải như vậy.
:::

Một bảng các ví dụ không thể cho thấy đường xicloit là tốt nhất trong mọi đường cong. Muốn vậy ta cần một điều kiện mà đường cong tốt nhất phải thỏa mãn.

::: check chk:varp-opening
1. Kiểm tra rằng @eq:varp-line-time cho thời gian rơi tự do từ độ cao $b$ khi $a = 0$.
2. Đầu cuối của một sợi dây thẳng phải nằm trên đường thẳng đứng $x = a$, với $a > 0$. Đầu cuối nào cho thời gian nhỏ nhất, và thời gian này là bao nhiêu?
3. Một sợi dây xuất phát theo phương ngang, như $\sigma(s) = (s, s^2)$. @eq:varp-descent-time cho điều gì, và hạt cườm làm gì?
:::
