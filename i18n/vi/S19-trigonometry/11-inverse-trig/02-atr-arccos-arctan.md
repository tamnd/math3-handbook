---
title: "Hàm arccos và hàm arctan"
source: content/S19-trigonometry/11-inverse-trig/02-atr-arccos-arctan.md
source_hash: "cf8e186a"
translator: agent
reviewed_by: ""
---

Với côsin và tang, ta dùng cùng phương pháp. Câu hỏi duy nhất là giữ lại phần nào của tập xác định.

## Hàm arccos

Côsin không đồng biến trên $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$: nó nhận giá trị $\frac12$ tại $-\frac{\pi}{3}$ và tại $\frac{\pi}{3}$. Trên $[0, \pi]$, côsin nghịch biến từ 1 xuống $-1$ (@exr:wav-cos-decreasing). Vậy trên đó nó nhận mỗi giá trị của $[-1, 1]$ đúng một lần.

::: definition def:atr-arccosine (Hàm arccos)
Cho $y$ là một số với $-1 \le y \le 1$. Giá trị của **hàm arccos** tại $y$, viết là $\arccos y$, là góc $x$ với
$$ 0 \le x \le \pi \qquad \text{và} \qquad \cos x = y . $$
Hàm $\arccos$ có tập xác định $[-1, 1]$ và tập giá trị $[0, \pi]$.
:::

Góc $\arccos y$ là giá trị chính trong các nghiệm của $\cos x = y$. Đồ thị của nó là @fig:atr-graphs (a).

::: example ex:atr-arccos (Các giá trị của hàm arccos)
$\arccos\frac12 = \frac{\pi}{3}$ và $\arccos 0 = \frac{\pi}{2}$. Ngoài ra $\arccos\left(-\frac{\sqrt3}{2}\right) = \frac{5\pi}{6}$, vì $\frac{5\pi}{6}$ nằm trong $[0, \pi]$ và côsin của nó bằng $-\frac{\sqrt3}{2}$. Arccos của một số âm lớn hơn $\frac{\pi}{2}$. Nó không bao giờ là một góc âm.
:::

Đây là lý do máy tính tìm một góc tù của tam giác bằng côsin, chứ không bằng sin. Định lý côsin của Chương 4 cho côsin của một góc của tam giác, và arccos của nó là góc đó, dù nhọn hay tù. Sin của một góc tù cũng là sin của một góc nhọn, nên hàm arcsin không phân biệt được hai góc này.

::: proposition prop:atr-arccos-neg (Arccos của một số âm)
Với mọi $y$ trong $[-1, 1]$, $\arccos(-y) = \pi - \arccos y$.
:::

::: proof
Đặt $x = \arccos y$, với $0 \le x \le \pi$. Khi đó $0 \le \pi - x \le \pi$, và $\cos(\pi - x) = -\cos x = -y$ (@thm:uci-symmetry). Vậy $\pi - x$ là arccos của $-y$.
:::

## Hàm arctan

Tang đồng biến trên khoảng mở $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ và nhận mọi giá trị thực trên đó, theo @thm:wav-tangent của Chương 7. Vậy mọi số thực là tang của đúng một góc trong khoảng này.

::: definition def:atr-arctan (Hàm arctan)
Cho $y$ là một số thực. Giá trị của hàm arctan tại $y$, viết là $\arctan y$, là góc $x$ với
$$ -\frac{\pi}{2} < x < \frac{\pi}{2} \qquad \text{và} \qquad \tan x = y . $$
Hàm $\arctan$ có tập xác định $\mathbb{R}$ và tập giá trị $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$.
:::

Đồ thị của hàm arctan là @fig:atr-graphs (b). Các tiệm cận đứng của tang trở thành các đường thẳng nằm ngang $y = \pm\frac{\pi}{2}$. Hàm arctan càng ngày càng gần chúng, nhưng không bao giờ chạm tới. Hàm arctan là hàm số lẻ, giống như hàm arcsin: $\arctan(-y) = -\arctan y$.

::: figure fig:atr-graphs {fig=s19-atr-graphs width=1}
(a) Đồ thị của $y = \arccos x$. Nó nghịch biến từ $\pi$ tại $x = -1$ xuống 0 tại $x = 1$. (b) Đồ thị của $y = \arctan x$. Nó đồng biến và luôn nằm giữa hai đường nét đứt $y = -\frac{\pi}{2}$ và $y = \frac{\pi}{2}$.
:::

::: example ex:atr-arctan (Các giá trị của hàm arctan)
$\arctan 1 = \frac{\pi}{4}$, $\arctan\sqrt3 = \frac{\pi}{3}$ và $\arctan\left(-\frac{1}{\sqrt3}\right) = -\frac{\pi}{6}$. Với máy tính, $\arctan 100 \approx 1.5608$, nhỏ hơn $\frac{\pi}{2} \approx 1.5708$ một chút.
:::

::: example ex:atr-slope (Góc của một con đường)
Một biển báo cho biết một con đường lên cao 12 m trên mỗi 100 m theo phương ngang. Hệ số góc là $0.12$, nên con đường tạo với phương ngang một góc $\arctan 0.12 \approx 6.84^\circ$. Với một đường thẳng có hệ số góc $m$, Chương 5 cho góc nghiêng $\alpha$ với $\tan\alpha = m$ (@prop:uci-slope). Với $m \ge 0$, góc này là $\arctan m$. Với $m < 0$, nó là $\pi + \arctan m$, vì góc nghiêng nằm trong $[0, \pi)$.
:::

::: check chk:atr-arccos-arctan
1. Tìm $\arccos\left(-\frac12\right)$, $\arccos\frac{\sqrt2}{2}$ và $\arctan(-1)$.
2. Vì sao $\arccos\left(\cos\left(-\frac{\pi}{3}\right)\right)$ không bằng $-\frac{\pi}{3}$? Tìm giá trị của nó.
3. Một tam giác có các cạnh 4, 5 và 7. Tìm góc lớn nhất của nó bằng định lý côsin và hàm arccos.
:::
