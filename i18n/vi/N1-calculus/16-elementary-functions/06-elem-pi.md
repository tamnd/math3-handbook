---
title: Số pi
source: content/N1-calculus/16-elementary-functions/06-elem-pi.md
source_hash: "e33ab05a"
translator: agent
reviewed_by: ""
---

Ở phổ thông, $\pi$ là tỉ số giữa chu vi của một đường tròn và đường kính của nó. Định nghĩa này cần độ dài của một đường cong, thứ mà ta chưa có. Nhưng $\pi$ cũng xuất hiện trong sin và côsin: ở phổ thông, $\cos(\pi/2) = 0$, và $\pi/2$ là không điểm dương đầu tiên của côsin. Ta đảo ngược điều này và dùng nó làm định nghĩa. Trước hết ta phải chứng minh rằng côsin có một không điểm dương đầu tiên.

::: theorem thm:pi-well-defined (Không điểm đầu tiên của cos)
Hàm côsin có đúng một không điểm $z$ trong khoảng $[0, 2]$, và $\cos x > 0$ với $0 \le x < z$. Hơn nữa, $\sqrt 2 < z < 1.5925$.
:::

::: proof
Theo @eq:elem-sin-cos-bounds, $\cos 2 \le 1 - 2 + \tfrac{16}{24} = -\tfrac13 < 0$, trong khi $\cos 0 = 1 > 0$. Hàm côsin liên tục, nên @thm:intermediate-value cho một không điểm trong $(0, 2)$.

Với $0 < x \le 2$, @eq:elem-sin-cos-bounds cho $\sin x \ge x - x^3/6 = x(1 - x^2/6) \ge x(1 - \tfrac46) > 0$. Vậy $\cos' = -\sin < 0$ trên $(0, 2]$, và theo @prop:derivative-sign-monotone, hàm côsin giảm ngặt trên $[0, 2]$. Vậy nó chỉ có một không điểm $z$ ở đó, và nó dương trên $[0, z)$.

Về các cận, $\cos \sqrt 2 \ge 1 - \tfrac22 = 0$, và thực ra $\cos \sqrt 2 > 0$, vì trong chuỗi đan dấu, số hạng $x^4/24$ lớn hơn số hạng tiếp theo. Hàm côsin giảm, nên $z > \sqrt 2$. Đa thức bậc bốn $1 - x^2/2 + x^4/24$ có không điểm trong $[0, 2]$ tại $x^2 = 6 - 2\sqrt 3$, tức là tại $x = 1.59245$, và nó là một cận trên của $\cos$. Vậy $\cos 1.5925 < 0$, và $z < 1.5925$.
:::

::: lean thm:pi-well-defined
:::

::: definition def:pi (Số pi)
**Số pi** là $\pi = 2z$, trong đó $z$ là không điểm của côsin trong $[0, 2]$ ở @thm:pi-well-defined. Vậy $\cos(\pi/2) = 0$, và $2.828 < \pi < 3.185$.
:::

::: lean def:pi
:::

@fig:elem-first-zero-cos minh họa chứng minh: hai tổng riêng của chuỗi côsin kẹp không điểm của nó. Thêm hai số hạng của chuỗi, theo cùng cách đó ta được $1.56990 < \pi/2 < 1.57083$, nên $3.1398 < \pi < 3.1417$. Giá trị đúng là $\pi = 3.14159265\dots$.

::: figure fig:elem-first-zero-cos {fig=n1-first-zero-cos width=0.8}
Trên $[0, 2]$, hàm côsin (tô màu) nằm giữa các tổng riêng $1 - x^2/2$ (nét đứt) và $1 - x^2/2 + x^4/24$ (chấm chấm) của chuỗi của nó. Các không điểm $\sqrt 2 = 1.41421$ và $1.59245$ của chúng kẹp không điểm $\pi/2 = 1.57080$ của côsin.
:::

## Tính tuần hoàn

Từ không điểm của côsin, ta có mọi giá trị quen thuộc. Theo @prop:sin-sq-add-cos-sq, $\sin^2(\pi/2) = 1$, và $\sin(\pi/2) > 0$ theo chứng minh ở trên, nên $\sin(\pi/2) = 1$. Các công thức cộng với $y = \pi/2$ cho
$$ \sin\Bigl(x + \frac\pi2\Bigr) = \cos x , \qquad \cos\Bigl(x + \frac\pi2\Bigr) = -\sin x . $$ {#eq:elem-quarter-turn}
Áp dụng điều này hai lần và bốn lần:
$$ \sin(x + \pi) = -\sin x , \quad \cos(x + \pi) = -\cos x , \quad \sin(x + 2\pi) = \sin x , \quad \cos(x + 2\pi) = \cos x . $$ {#eq:elem-periodic}

::: proposition prop:elem-periodic (Chu kỳ và không điểm)
1. $\sin$ và $\cos$ có chu kỳ $2\pi$, và không có chu kỳ dương nào nhỏ hơn.
2. $\sin x = 0$ khi và chỉ khi $x = k\pi$ với một số nguyên $k$, và $\cos x = 0$ khi và chỉ khi $x = \pi/2 + k\pi$.
3. $\sin \pi = 0$, $\cos \pi = -1$, $\sin(3\pi/2) = -1$ và $\cos(3\pi/2) = 0$.
:::

::: proof
Phần 3 suy ra từ @eq:elem-quarter-turn với $x = \pi/2$ và $x = \pi$. Với phần 2: hàm côsin là hàm chẵn và dương trên $[0, \pi/2)$, nên nó dương trên $(-\pi/2, \pi/2)$. Vì $\sin x = \cos(x - \pi/2)$ theo @eq:elem-quarter-turn, hàm sin dương trên $(0, \pi)$. Từ $\sin(x + \pi) = -\sin x$, nó âm trên $(\pi, 2\pi)$. Vậy trong $[0, 2\pi)$, hàm sin chỉ bằng 0 tại 0 và $\pi$, và theo tính tuần hoàn, các không điểm của nó là các $k\pi$. Từ đó suy ra các không điểm của $\cos x = \sin(x + \pi/2)$. Với phần 1, chu kỳ $2\pi$ có trong @eq:elem-periodic. Nếu $p > 0$ là một chu kỳ của $\sin$, thì $\sin p = \sin 0 = 0$, nên $p = k\pi$ với $k \ge 1$. Với $p = \pi$, $\sin(x + \pi) = -\sin x$ khác $\sin x$ tại $x = \pi/2$; vậy $p \ge 2\pi$. Với côsin cũng vậy.
:::

::: lean prop:elem-periodic
:::

@fig:elem-sin-cos cho thấy hai hàm trên hai chu kỳ. Đồ thị của $\cos$ là đồ thị của $\sin$ dịch sang trái $\pi/2$, đó chính là @eq:elem-quarter-turn.

::: figure fig:elem-sin-cos {fig=n1-sin-cos width=1}
$\sin x$ (tô màu) và $\cos x$ (nét đứt) trên $[-2\pi, 2\pi]$, được tính từ chuỗi của chúng. Các không điểm của hàm sin là các bội của $\pi$, còn các không điểm của hàm côsin là các bội lẻ của $\pi/2$.
:::

## Đường tròn

Theo @prop:sin-sq-add-cos-sq, điểm $(\cos t, \sin t)$ nằm trên đường tròn đơn vị $x^2 + y^2 = 1$. Khi $t$ chạy từ 0 đến $2\pi$, điểm này chạy đúng một vòng quanh đường tròn.

::: proposition prop:elem-circle (Đường tròn đơn vị)
Với mỗi điểm $(a, b)$ có $a^2 + b^2 = 1$, có đúng một $t \in [0, 2\pi)$ sao cho $(\cos t, \sin t) = (a, b)$.
:::

::: proof
Trên $[0, \pi]$, hàm côsin liên tục và giảm ngặt từ $\cos 0 = 1$ đến $\cos \pi = -1$, vì $\cos' = -\sin < 0$ trên $(0, \pi)$. Vậy có đúng một $s \in [0, \pi]$ với $\cos s = a$, và $\sin s = \sqrt{1 - a^2} = |b|$, vì $\sin s \ge 0$. Nếu $b \ge 0$, lấy $t = s$. Nếu $b < 0$, thì $s \ne 0, \pi$; lấy $t = 2\pi - s \in (\pi, 2\pi)$, khi đó $\cos t = \cos s = a$ và $\sin t = -\sin s = b$. Về tính duy nhất: một $t \in [0, \pi]$ có $\sin t \ge 0$ và được xác định bởi $\cos t = a$; một $t \in (\pi, 2\pi)$ có $\sin t < 0$, và $2\pi - t \in (0, \pi)$ được xác định bởi $\cos(2\pi - t) = a$.
:::

::: lean prop:elem-circle
:::

@fig:elem-unit-circle cho thấy điểm ứng với $t = 1$, tại $(\cos 1, \sin 1) = (0.5403, 0.8415)$. Trong N2, ta tính độ dài của cung tròn từ $(1, 0)$ đến $(\cos t, \sin t)$ và thấy rằng nó bằng $t$. Khi đó $t$ là số đo góc tính bằng radian, chu vi của đường tròn đơn vị là $2\pi$, và định nghĩa $\pi$ ở phổ thông trùng với định nghĩa của ta. Cho đến lúc đó, góc là số $t$ của @prop:elem-circle.

::: figure fig:elem-unit-circle {fig=n1-unit-circle width=0.5}
Các điểm $(\cos t, \sin t)$ với $t = k\pi/6$, $k = 0, \dots, 11$, trên đường tròn đơn vị, và điểm ứng với $t = 1$. Cạnh nằm ngang của nó có độ dài $\cos 1$, và cạnh thẳng đứng có độ dài $\sin 1$.
:::

## Tính hàm sin

Phương pháp của @alg:exp-series cũng dùng được cho hàm sin, với chu kỳ thay cho $\ln 2$. Viết $x = k\pi/2 + r$ với $k$ nguyên và $|r| \le \pi/4$. Khi đó @eq:elem-quarter-turn, áp dụng $k$ lần, cho $\sin x$ là một trong các số $\sin r$, $\cos r$, $-\sin r$, $-\cos r$, tùy theo số dư của $k$ khi chia cho 4.

::: algorithm alg:sin-series (Tính sin bằng rút gọn đối số và chuỗi)
1. đầu vào: một số thực $x$
2. đặt $k$ = số nguyên gần $x/(\pi/2)$ nhất, và $r = x - k\pi/2$, sao cho $|r| \le \pi/4$
3. tính $\sin r$ và $\cos r$ từ 12 số hạng của chuỗi của chúng, cộng từ số hạng nhỏ nhất đến số hạng lớn nhất
4. tùy theo số dư của $k$ khi chia cho 4, trả về $\sin r$, $\cos r$, $-\sin r$ hoặc $-\cos r$
:::

::: lean alg:sin-series
:::

Với $|r| \le \pi/4$, số hạng đầu tiên bị bỏ đi không vượt quá $(\pi/4)^{24}/24! = 4.9 \times 10^{-27}$. Hàm Go `Sin` lưu $\pi/2$ thành tổng của ba số `float64`, vì lý do đã nêu với $\ln 2$.

```go file=examples/N1/elementary/elementary.go region=sin
k := math.Round(x / (math.Pi / 2)) // x = k pi/2 + r with |r| <= pi/4
r := ((x - k*pio2A) - k*pio2B) - k*pio2C
s, c := sinCosSeries(r)
switch int(math.Mod(k, 4)+4) % 4 {
case 0:
    return s // sin(r)
case 1:
    return c // sin(r + pi/2) = cos r
case 2:
    return -s // sin(r + pi) = -sin r
default:
    return -c // sin(r + 3pi/2) = -cos r
}
```

Các phép kiểm thử so sánh `Sin` với `math.Sin` tại khoảng 200000 điểm của $[-10^5, 10^5]$, và sai số lớn nhất là 1 đơn vị ở chữ số cuối. Một vài giá trị:

| $x$ | $k$ | $k \bmod 4$ | `Sin(x)` | số đơn vị lệch so với `math.Sin` |
| ------ | ------ | -------- | ------------------------- | -------------- |
| 1 | 1 | 1 | $0.8414709848078965$ | 0 |
| 2 | 1 | 1 | $0.90929742682568171$ | 1 |
| 10 | 6 | 2 | $-0.54402111088936989$ | 0 |
| 100 | 64 | 0 | $-0.50636564110975879$ | 0 |
| 1000 | 637 | 1 | $0.82687954053200263$ | 0 |

::: check chk:elem-pi
1. Dùng @eq:elem-quarter-turn để tìm $\sin(5\pi/2)$ và $\cos(7\pi/2)$.
2. Vì sao $\sin x > 0$ với $0 < x \le 2$? Bất đẳng thức nào của chứng minh cho thấy điều đó?
3. Với $x = 10$, tìm $r$ của @alg:sin-series, và kiểm tra rằng $\sin 10 = -\sin r$.
:::
