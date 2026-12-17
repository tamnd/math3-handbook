---
title: "Hàm arcsin"
source: content/S19-trigonometry/11-inverse-trig/01-atr-arcsine.md
source_hash: "d86f75e4"
translator: agent
reviewed_by: ""
---

Sin không là đơn ánh: nhiều góc có cùng sin. Theo phép thử đường thẳng nằm ngang của S17 (@thm:finv-horizontal-line), nó không có hàm số ngược trên toàn bộ $\mathbb{R}$. Ta làm như S17 đã làm với $x^2$ (@prop:finv-quadratic): ta chỉ giữ một phần của tập xác định mà trên đó hàm số là đơn ánh.

## Một phần của tập xác định

Ta muốn một phần là một khoảng, chứa các góc dương nhỏ, và trên đó sin nhận mỗi giá trị từ $-1$ đến 1 đúng một lần. Đoạn $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ làm được điều này. Trên đoạn đó sin đồng biến từ $-1$ đến 1 (@prop:wav-increasing), như phần được tô màu của @fig:atr-opening cho thấy. Vậy mỗi số $y$ trong $[-1, 1]$ là sin của đúng một góc trong đoạn này.

::: definition def:atr-arcsine (Hàm arcsin)
Cho $y$ là một số với $-1 \le y \le 1$. Giá trị của **hàm arcsin** tại $y$, viết là $\arcsin y$, là góc $x$ với
$$ -\frac{\pi}{2} \le x \le \frac{\pi}{2} \qquad \text{và} \qquad \sin x = y . $$
Hàm $\arcsin$ có tập xác định $[-1, 1]$ và tập giá trị $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$. Nó là hàm số ngược của thu hẹp của sin trên $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$.
:::

Phương trình $\sin x = y$ có vô số nghiệm, và $\arcsin y$ là một trong số đó. Nó là **giá trị chính**: nghiệm mà ta chọn theo một quy tắc cố định, ở đây là quy tắc lấy nghiệm trong $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$. Chương 12 tìm mọi nghiệm khác từ giá trị chính.

::: example ex:atr-values (Giá trị chính xác)
$\arcsin\frac12 = \frac{\pi}{6}$, vì $\sin\frac{\pi}{6} = \frac12$ và $\frac{\pi}{6}$ nằm trong $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$. Góc $\frac{5\pi}{6}$ cũng có sin bằng $\frac12$, nhưng nó không nằm trong đoạn này.

$\arcsin\left(-\frac{\sqrt2}{2}\right) = -\frac{\pi}{4}$, vì $\sin\left(-\frac{\pi}{4}\right) = -\frac{\sqrt2}{2}$. Kết quả là số âm. Góc $\frac{5\pi}{4}$ có cùng sin, nhưng nó không nằm trong đoạn này.

$\arcsin 1 = \frac{\pi}{2}$, $\arcsin 0 = 0$ và $\arcsin(-1) = -\frac{\pi}{2}$. Số $\arcsin 2$ không tồn tại, vì không có sin nào lớn hơn 1.
:::

## Phím trên máy tính

Trên hầu hết máy tính, phím cho arcsin mang nhãn $\sin^{-1}$. Ở đây $-1$ chỉ hàm số ngược, không phải lũy thừa. Trong cuốn sách này ta viết $\arcsin$, và ta chỉ đọc nhãn $\sin^{-1}$ trên phím máy tính.

::: example ex:atr-calculator (Chiếc thang)
Với chiếc thang ở phần mở đầu, $\arcsin 0.8 \approx 0.9273$ tính bằng radian, hay $53.13^\circ$ tính bằng độ. Hãy chọn chế độ của máy tính trước. Kết quả của máy tính luôn nằm giữa $-90^\circ$ và $90^\circ$, hay giữa $-\frac{\pi}{2}$ và $\frac{\pi}{2}$ khi tính bằng radian.
:::

::: pitfall pit:atr-reciprocal (Hàm số ngược không phải là nghịch đảo)
Hàm $\arcsin$ không phải là $\frac{1}{\sin}$. Hãy thử với một số: $\arcsin 1 = \frac{\pi}{2} \approx 1.57$, nhưng $\frac{1}{\sin 1} \approx 1.19$. Số mũ trong $\sin^2 x$ là lũy thừa, nên $\sin^{-1} x$ trông giống $(\sin x)^{-1}$. Đây là lý do cuốn sách viết $\arcsin x$.
:::

## Đồ thị

Theo @thm:finv-mirror, đồ thị của một hàm số ngược là ảnh đối xứng của đồ thị của hàm số qua đường thẳng $y = x$. @fig:atr-arcsine cho thấy hai đồ thị.

::: figure fig:atr-arcsine {fig=s19-atr-arcsine width=0.6}
Đồ thị của sin trên $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ và ảnh đối xứng của nó qua đường nét đứt $y = x$, tức là đồ thị của $\arcsin$. Hàm arcsin đồng biến từ $-\frac{\pi}{2}$ tại $x = -1$ đến $\frac{\pi}{2}$ tại $x = 1$.
:::

Đồ thị của hàm arcsin đối xứng qua gốc tọa độ. Đây là quy tắc tiếp theo.

::: proposition prop:atr-arcsine-odd (Hàm arcsin là hàm số lẻ)
Với mọi $y$ trong $[-1, 1]$, $\arcsin(-y) = -\arcsin y$.
:::

::: proof
Đặt $x = \arcsin y$. Khi đó $-x$ cũng nằm trong $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$, và $\sin(-x) = -\sin x = -y$. Vậy $-x$ là góc trong định nghĩa ứng với $-y$, và $\arcsin(-y) = -x$.
:::

## Các quy tắc triệt tiêu

Theo @prop:finv-cancel, một hàm số và hàm số ngược của nó triệt tiêu lẫn nhau. Với hàm arcsin, điều này nói rằng:
$$ \sin(\arcsin y) = y \quad \text{với } -1 \le y \le 1 , \qquad \arcsin(\sin x) = x \quad \text{với } -\frac{\pi}{2} \le x \le \frac{\pi}{2} . $$ {#eq:atr-cancel}
Quy tắc thứ nhất đúng với mọi $y$ mà $\arcsin y$ tồn tại. Quy tắc thứ hai chỉ đúng trên tập xác định đã thu hẹp.

::: example ex:atr-outside (Bên ngoài đoạn)
Tìm $\arcsin\left(\sin\frac{5\pi}{6}\right)$.

Góc $\frac{5\pi}{6}$ không nằm trong $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$, nên kết quả không phải là $\frac{5\pi}{6}$. Ta có $\sin\frac{5\pi}{6} = \frac12$, và $\arcsin\frac12 = \frac{\pi}{6}$. Vậy $\arcsin\left(\sin\frac{5\pi}{6}\right) = \frac{\pi}{6}$.
:::

::: pitfall pit:atr-cancel (Hàm arcsin không phải lúc nào cũng triệt tiêu sin)
Quy tắc $\arcsin(\sin x) = x$ chỉ đúng với $x$ trong $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$. Với các $x$ khác, giá trị $\arcsin(\sin x)$ là góc trong đoạn này có cùng sin với $x$.
:::

::: check chk:atr-arcsine
1. Tìm $\arcsin\frac{\sqrt3}{2}$, $\arcsin\left(-\frac12\right)$ và $\arcsin\left(-1\right)$.
2. Tìm $\sin\left(\arcsin 0.3\right)$ và $\arcsin\left(\sin\frac{2\pi}{3}\right)$.
3. Dùng máy tính để tìm $\arcsin 0.25$ tính bằng độ và bằng radian.
:::
