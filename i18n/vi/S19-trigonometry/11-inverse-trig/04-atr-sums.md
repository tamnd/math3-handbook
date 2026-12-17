---
title: "Tổng các arctan"
source: content/S19-trigonometry/11-inverse-trig/04-atr-sums.md
source_hash: "ab61d8b8"
translator: agent
reviewed_by: ""
---

Tang của một tổng có một công thức, @eq:afm-tan-sum của Chương 9:
$$ \tan(a + b) = \frac{\tan a + \tan b}{1 - \tan a \tan b} . $$
Nếu đặt $a = \arctan x$ và $b = \arctan y$, ta được một quy tắc cho tổng của hai arctan. Ta phải kiểm tra một điều: hàm arctan cho một góc trong $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$, nhưng $a + b$ có thể nằm ngoài khoảng này.

## Quy tắc cho tổng

::: theorem thm:atr-arctan-sum (Tổng các arctan)
Cho $x$ và $y$ là các số thực với $xy < 1$. Khi đó
$$ \arctan x + \arctan y = \arctan\frac{x + y}{1 - xy} . $$ {#eq:atr-arctan-sum}
:::

::: proof
Đặt $a = \arctan x$ và $b = \arctan y$. Khi đó $-\pi < a + b < \pi$, và $\cos a > 0$, $\cos b > 0$. Theo công thức cộng của Chương 9,
$$ \cos(a + b) = \cos a \cos b - \sin a \sin b = \cos a \cos b \,(1 - \tan a \tan b) = \cos a \cos b \,(1 - xy) . $$
Vì $xy < 1$ nên biểu thức này dương. Một góc trong $(-\pi, \pi)$ có côsin dương thì nằm trong $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$. Theo @thm:afm-tangent, $\tan(a + b) = \frac{x + y}{1 - xy}$. Vậy $a + b$ là góc trong $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$ có tang này, tức là arctan của nó.
:::

::: example ex:atr-grid (Một tổng trên giấy kẻ ô vuông)
Theo @thm:atr-arctan-sum, với $xy = \frac16 < 1$,
$$ \arctan\frac12 + \arctan\frac13 = \arctan\frac{\frac12 + \frac13}{1 - \frac16} = \arctan 1 = \frac{\pi}{4} . $$
@fig:atr-grid cho thấy điều này trên giấy kẻ ô vuông. Góc $a$ tại $O$ tới điểm $P = (6, 2)$ là $\arctan\frac13$. Tại $P$ ta rẽ một góc vuông tới $Q = (5, 5)$. Khi đó $PQ = \frac12 OP$, nên góc $b$ tại $O$ giữa $OP$ và $OQ$ là $\arctan\frac12$. Điểm $Q$ nằm trên đường thẳng $y = x$, nên $a + b = \frac{\pi}{4}$.
:::

::: figure fig:atr-grid {fig=s19-atr-grid width=0.55}
Các góc $a = \arctan\frac13$ và $b = \arctan\frac12$ tại $O$. Tam giác $OPQ$ vuông tại $P$, và $Q$ nằm trên đường thẳng $y = x$. Vậy $a + b = \frac{\pi}{4}$.
:::

::: pitfall pit:atr-sum-branch (Hãy kiểm tra điều kiện)
Công thức cho $\arctan 2 + \arctan 3 = \arctan\frac{5}{1 - 6} = \arctan(-1) = -\frac{\pi}{4}$. Điều này sai: cả hai arctan đều dương, nên tổng dương. Ở đây $xy = 6 > 1$, và định lý không áp dụng được. Tổng đúng là $\pi - \frac{\pi}{4} = \frac{3\pi}{4}$, như @exr:atr-arctan-sum-cases cho thấy.
:::

## Công thức Machin

Năm 1706, John Machin dùng tổng các arctan để tính 100 chữ số của $\pi$. Công thức của ông là
$$ \frac{\pi}{4} = 4\arctan\frac15 - \arctan\frac{1}{239} . $$ {#eq:atr-machin}
Trong @exr:dha-double-tan của Chương 10, ta đã tìm ra bước chính. Đặt $a = \arctan\frac15$. Khi đó $\tan 2a = \frac{5}{12}$, $\tan 4a = \frac{120}{119}$ và $\tan\left(4a - \frac{\pi}{4}\right) = \frac{1}{239}$.

Từ tang ta chỉ tìm được góc nếu góc đó nằm trong $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$. Vì $0 < a < \arctan 1 = \frac{\pi}{4}$, ta có $0 < 4a < \pi$, và do đó $-\frac{\pi}{4} < 4a - \frac{\pi}{4} < \frac{3\pi}{4}$. Tang của $4a - \frac{\pi}{4}$ dương và góc này lớn hơn $-\frac{\pi}{4}$, nên góc nằm trong $\left(0, \frac{\pi}{2}\right)$. Như vậy $4a - \frac{\pi}{4} = \arctan\frac{1}{239}$, chính là công thức. Máy tính cho $4a - \frac{\pi}{4} \approx 0.00418$.

Vì sao điều này có ích? Với $x$ nhỏ, arctan của $x$ gần với $x$, và N1 cho một chuỗi để tính nó. Chuỗi này tính nhanh khi $x$ nhỏ, chẳng hạn $\frac15$ và $\frac{1}{239}$. Các công thức kiểu này là phương pháp chính để tính $\pi$ cho đến khi có máy tính điện tử [@maor1998].

::: check chk:atr-sums
1. Chứng tỏ rằng $\arctan\frac14 + \arctan\frac35 = \frac{\pi}{4}$.
2. Viết $\arctan\frac{1}{2} + \arctan\frac{1}{4}$ thành một arctan.
3. @thm:atr-arctan-sum có áp dụng được cho $\arctan(-2) + \arctan(-3)$ không? Tìm tổng.
:::
