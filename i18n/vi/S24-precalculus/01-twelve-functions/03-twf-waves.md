---
title: "Sin và côsin"
source: content/S24-precalculus/01-twelve-functions/03-twf-waves.md
source_hash: "9ff9a8dd"
translator: agent
reviewed_by: ""
---

Hàm sin và hàm côsin mô tả nhiều thứ lặp đi lặp lại. Chẳng hạn: dao động của một con lắc, độ cao của một ghế ngồi trên vòng đu quay, điện áp ở ổ cắm trên tường, độ dài của ngày trong một năm. Mục này nhắc lại đồ thị của chúng từ S19 và chứng minh mối liên hệ giữa hai hàm số.

## Từ đường tròn đến sóng

Trong sách này, góc được đo bằng radian, như trong S19, và $x$ là một số thực, không phải số độ. Hãy đi một quãng đường $t$ dọc theo đường tròn đơn vị, ngược chiều kim đồng hồ, bắt đầu từ điểm $(1, 0)$. Bạn đến một điểm, và tọa độ của nó là $(\cos t, \sin t)$. Khi $t$ âm, hãy đi theo chiều kim đồng hồ. Vậy $\sin t$ là độ cao của điểm đó, còn $\cos t$ là khoảng cách có dấu từ nó đến trục $y$, tính về bên phải.

@fig:twf-circle-wave chuyển độ cao từ đường tròn sang một đồ thị. Khi $t$ tăng từ 0 đến $2\pi$, điểm đi hết một vòng. Độ cao của nó vẽ nên một con sóng của đồ thị $\sin x$: đi lên từ 0 đến 1, đi xuống qua 0 đến $-1$, rồi trở về 0.

::: figure fig:twf-circle-wave {fig=s24-twf-circle-wave width=0.95}
Độ cao $\sin t$ của điểm $(\cos t, \sin t)$ trên đường tròn đơn vị bằng độ cao của đồ thị $y = \sin x$ tại $x = t$. Ở đây $t = 2$, một góc khoảng $115°$.
:::

Điểm $(\cos t, \sin t)$ nằm trên đường tròn đơn vị, nên $\cos^2 t + \sin^2 t = 1$. Mỗi tọa độ của một điểm trên đường tròn nằm giữa $-1$ và 1. Vậy hàm sin và hàm côsin xác định với mọi số thực, và giá trị của chúng nằm giữa $-1$ và 1. Mỗi giá trị giữa $-1$ và 1 là độ cao của một điểm nào đó trên đường tròn. Vậy tập giá trị của mỗi hàm số là đoạn $-1 \le y \le 1$.

## Chu kỳ và không điểm

Sau thêm một vòng nữa, quãng đường dài $t + 2\pi$ kết thúc tại cùng một điểm với quãng đường dài $t$. Vậy
$$ \sin(x + 2\pi) = \sin x \quad \text{và} \quad \cos(x + 2\pi) = \cos x \quad \text{với mọi } x. $$
Theo ngôn ngữ của S19, hai hàm số này tuần hoàn, và chu kỳ của chúng là $2\pi$: không có số dương nào nhỏ hơn có tính chất này. Đồ thị của mỗi hàm số lặp lại sau mỗi khoảng có độ dài $2\pi$.

Điểm trên đường tròn có độ cao 0 khi nó nằm trên trục $x$, tại $(1, 0)$ hoặc $(-1, 0)$. Điều này xảy ra sau $0$, $1$, $2$, ... nửa vòng, theo chiều nào cũng được, tức là tại các góc $0$, $\pm\pi$, $\pm 2\pi$, ... Vậy $\sin x = 0$ đúng khi $x = k\pi$ với $k$ là một số nguyên. Tương tự, $\cos x = 0$ khi điểm nằm trên trục $y$, tức là đúng khi $x = \frac{\pi}{2} + k\pi$ với $k$ là một số nguyên.

## Tính đối xứng

::: proposition prop:twf-sin-odd (Sin là hàm lẻ, côsin là hàm chẵn)
Với mọi số thực $x$, $\sin(-x) = -\sin x$ và $\cos(-x) = \cos x$.
:::

::: proof
Quãng đường dài $-x$ đi cùng khoảng cách với quãng đường dài $x$, nhưng theo chiều kim đồng hồ. Vì vậy nó kết thúc tại điểm đối xứng với điểm cuối của quãng đường dài $x$ qua trục $x$. Phép đối xứng qua trục $x$ biến $(a, b)$ thành $(a, -b)$. Vậy $(\cos(-x), \sin(-x)) = (\cos x, -\sin x)$.
:::

## Côsin là sin bị tịnh tiến

Các đồ thị của $\sin x$ và $\cos x$ trong @fig:twf-waves có cùng hình dạng. Côsin đạt đỉnh tại $x = 0$, sớm hơn một phần tư chu kỳ so với sin, vốn đạt đỉnh tại $x = \frac{\pi}{2}$.

::: proposition prop:twf-shift (Côsin là sin bị tịnh tiến)
Với mọi số thực $x$, $\cos x = \sin\left(x + \frac{\pi}{2}\right)$. Vậy đồ thị của $\cos x$ là đồ thị của $\sin x$ tịnh tiến sang trái $\frac{\pi}{2}$.
:::

::: proof
Theo công thức cộng của S19,
$$ \sin\left(x + \frac{\pi}{2}\right) = \sin x \cos \frac{\pi}{2} + \cos x \sin \frac{\pi}{2} = \sin x \cdot 0 + \cos x \cdot 1 = \cos x. $$
Theo S17, đồ thị của $y = f(x + c)$ với $c > 0$ là đồ thị của $y = f(x)$ tịnh tiến sang trái $c$.
:::

::: figure fig:twf-waves {fig=s24-twf-waves width=1.0}
Đồ thị của $y = \sin x$ và $y = \cos x$ từ $-2\pi$ đến $2\pi$. Mũi tên chỉ phép tịnh tiến một đoạn $\frac{\pi}{2}$ đưa đỉnh của sin đến đỉnh của côsin. Dấu ngoặc nhọn đánh dấu một chu kỳ.
:::

## Sóng bị kéo giãn

S19 đã kéo giãn sóng sin theo hai hướng. Đồ thị của $y = A \sin(Bx)$ với $A > 0$ và $B > 0$ có biên độ $A$: giá trị của nó chạy từ $-A$ đến $A$. Chu kỳ của nó là $\frac{2\pi}{B}$, vì $B x$ chạy qua một khoảng có độ dài $2\pi$ khi $x$ chạy qua một khoảng có độ dài $\frac{2\pi}{B}$.

::: example ex:twf-stretch (Một sóng bị kéo giãn)
Hàm số $3 \sin 2x$ có biên độ 3 và chu kỳ $\frac{2\pi}{2} = \pi$. Các không điểm của nó nằm tại những chỗ $2x = k\pi$, tức là tại $x = \frac{k\pi}{2}$. Nó đạt giá trị lớn nhất 3 tại những chỗ $2x = \frac{\pi}{2} + 2k\pi$, tức là tại $x = \frac{\pi}{4} + k\pi$.
:::

Mọi hàm số có dạng $A \sin(Bx + C) + D$ đều là một hàm sin tổng quát, theo cách gọi của S19. Chương 2 dựng các sóng như vậy từ $\sin x$ từng bước một, bằng các phép biến đổi của S17.

::: pitfall pit:twf-degrees (Radian, không phải độ)
Một máy tính ở chế độ độ cho $\sin 30 = 0.5$. Trong sách này $\sin 30$ là sin của 30 radian, và $\sin 30 \approx -0.988$. Các công thức của chương này, chẳng hạn chu kỳ $2\pi$, chỉ đúng khi dùng radian. Trước khi tính, hãy kiểm tra chế độ của máy tính.
:::

::: check chk:twf-waves
1. Tìm mọi $x$ giữa $-2\pi$ và $2\pi$ sao cho $\cos x = 0$, và đánh dấu chúng trên @fig:twf-waves.
2. Cho biết biên độ, chu kỳ và các không điểm của $2 \cos 3x$.
3. Dùng @prop:twf-shift để chứng minh rằng $\sin x = \cos\left(x - \frac{\pi}{2}\right)$. Sau đó dùng @prop:twf-sin-odd để chứng minh rằng $\sin x = \cos\left(\frac{\pi}{2} - x\right)$.
:::
