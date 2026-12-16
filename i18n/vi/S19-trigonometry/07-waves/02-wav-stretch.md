---
title: "Biên độ và chu kỳ"
source: content/S19-trigonometry/07-waves/02-wav-stretch.md
source_hash: "ec0d1683"
translator: agent
reviewed_by: ""
---

Làn sóng của vòng quay dao động 10 m phía trên và phía dưới đường thẳng qua tâm, và nó lặp lại sau mỗi 8 phút. Làn sóng $y = \sin x$ dao động 1 đơn vị và lặp lại sau mỗi $2\pi$. Trong mục này, ta thay đổi hai số này bằng các phép co giãn của S17.

## Biên độ

::: definition def:wav-amplitude (Biên độ)
Cho $f$ là một hàm số tuần hoàn có giá trị lớn nhất $M$ và giá trị nhỏ nhất $m$. **Biên độ** của $f$ là số $\frac{M - m}{2}$.
:::

Biên độ bằng một nửa độ cao từ điểm thấp nhất của làn sóng đến điểm cao nhất. Với sin và côsin, $M = 1$ và $m = -1$, nên biên độ bằng 1. Với vòng quay, $M = 22$ và $m = 2$, nên biên độ bằng 10, chính là bán kính của vòng quay.

Cho $A > 0$. Đồ thị của $y = A\sin x$ là đồ thị của $y = \sin x$ giãn theo hệ số $A$ theo phương của trục $y$ (@thm:tr-vertical-stretch). Mọi độ cao được nhân với $A$, nên làn sóng đi từ $-A$ đến $A$, và biên độ của nó bằng $A$. Các nghiệm giữ nguyên vị trí. @fig:wav-stretch (a) vẽ $y = 2\sin x$. Với $A < 0$, đồ thị của $y = A\sin x$ là đồ thị của $y = |A|\sin x$ đối xứng qua trục $x$ (@thm:tr-mirror-x). Nó cũng đi từ $-|A|$ đến $|A|$, nên biên độ bằng $|A|$.

## Chu kỳ

Cho $B > 0$. Theo @thm:tr-horizontal-stretch, đồ thị của $y = \sin Bx$ là đồ thị của $y = \sin x$ với mỗi điểm $(p, q)$ được chuyển đến $\left(\frac{p}{B}, q\right)$. Với $B > 1$, đồ thị bị ép về phía trục $y$, và với $B < 1$, nó bị kéo ra xa trục $y$. Một làn sóng trọn của sin chạy từ 0 đến $2\pi$. Vậy một làn sóng trọn của $y = \sin Bx$ chạy từ 0 đến $\frac{2\pi}{B}$. @fig:wav-stretch (b) vẽ $y = \sin 2x$, với hai làn sóng ở chỗ sin chỉ có một.

::: figure fig:wav-stretch {fig=s19-wav-stretch width=0.95}
(a) Đồ thị của $y = 2\sin x$: biên độ bằng 2 và chu kỳ vẫn là $2\pi$. (b) Đồ thị của $y = \sin 2x$: biên độ vẫn bằng 1 và chu kỳ là $\pi$. Đồ thị nét đứt là $y = \sin x$.
:::

::: theorem thm:wav-stretch (Biên độ và chu kỳ của $A\sin Bx$)
Cho $A \ne 0$ và $B > 0$. Các hàm số $f(x) = A\sin Bx$ và $g(x) = A\cos Bx$ là hàm số tuần hoàn, với chu kỳ $\frac{2\pi}{B}$ và biên độ $|A|$.
:::

::: proof
Ta chứng minh cho $f$; chứng minh cho $g$ giống như vậy với côsin. Trước hết, $\frac{2\pi}{B}$ là một chu kỳ:
$$ f\left(x + \frac{2\pi}{B}\right) = A\sin(Bx + 2\pi) = A\sin Bx = f(x) . $$
Bây giờ cho $p > 0$ là một chu kỳ bất kỳ của $f$. Khi đó $A\sin(Bx + Bp) = A\sin Bx$ với mọi $x$. Chia cho $A$ và đặt $u = Bx$. Khi $x$ chạy khắp các số thực thì $u$ cũng vậy. Vậy $\sin(u + Bp) = \sin u$ với mọi $u$, và $Bp$ là một chu kỳ của sin. Theo @thm:wav-period, $Bp \ge 2\pi$, nên $p \ge \frac{2\pi}{B}$. Do đó $\frac{2\pi}{B}$ là chu kỳ nhỏ nhất.

Về biên độ, $Bx$ chạy khắp các số thực. Vậy theo @prop:wav-range, $\sin Bx$ nhận mọi giá trị từ $-1$ đến 1 và không nhận giá trị nào khác. Khi đó $A\sin Bx$ nhận mọi giá trị từ $-|A|$ đến $|A|$. Vậy $M = |A|$, $m = -|A|$ và biên độ bằng $\frac{M - m}{2} = |A|$.
:::

Số $B$ là số làn sóng trọn trong một khoảng có độ dài $2\pi$. Số làn sóng trong một đơn vị của $x$ là $\frac{B}{2\pi}$, nghịch đảo của chu kỳ. Trong vật lý, số này là tần số. $B$ lớn cho làn sóng ngắn và tần số cao.

Nếu $B < 0$, hãy viết $\sin Bx = -\sin(|B| x)$, vì sin là hàm số lẻ. Vậy $y = A\sin Bx$ là $y = -A\sin|B|x$, với chu kỳ $\frac{2\pi}{|B|}$. Với côsin, $\cos Bx = \cos|B|x$, vì côsin là hàm số chẵn.

::: example ex:wav-stretch (Đọc $A$ và $B$)
(a) $y = 3\sin\frac{x}{2}$ có biên độ 3 và chu kỳ $\frac{2\pi}{1/2} = 4\pi$. Nó tăng từ 0 lên 3 tại $x = \pi$, giảm xuống 0 tại $x = 2\pi$, đạt $-3$ tại $x = 3\pi$ và trở về 0 tại $x = 4\pi$.

(b) $y = -2\cos 3x$ có biên độ 2 và chu kỳ $\frac{2\pi}{3}$. Tại $x = 0$, nó bằng $-2$, giá trị nhỏ nhất của nó. Nó đạt giá trị lớn nhất 2 tại $x = \frac{\pi}{3}$, sau đó nửa chu kỳ.

(c) Độ cao của ghế trên vòng quay, $h(t) = 12 + 10\sin\frac{\pi t}{4}$, có $A = 10$ và $B = \frac{\pi}{4}$. Chu kỳ của nó là $\frac{2\pi}{\pi/4} = 8$ phút, đúng như mong đợi.
:::

::: example ex:wav-tone (Một âm)
Một âm thoa cho nốt La làm áp suất không khí gần tai dao động 440 lần mỗi giây. Một mô hình của sự thay đổi áp suất là $y = a\sin(880\pi t)$, với $t$ tính bằng giây. Chu kỳ là $\frac{2\pi}{880\pi} = \frac{1}{440}$ s. Một âm to hơn có biên độ $a$ lớn hơn, và một âm cao hơn có chu kỳ ngắn hơn.
:::

## Vẽ một chu kỳ

Để vẽ $y = A\sin Bx$ với $A > 0$ và $B > 0$, hãy tìm chu kỳ $T = \frac{2\pi}{B}$. Chia đoạn $[0, T]$ thành bốn phần bằng nhau. Tại năm điểm $0$, $\frac{T}{4}$, $\frac{T}{2}$, $\frac{3T}{4}$ và $T$, hàm số nhận các giá trị $0$, $A$, $0$, $-A$, $0$. Nối các điểm này theo hình dạng của sin, và lặp lại đoạn đó. Với $y = A\cos Bx$, năm giá trị là $A$, $0$, $-A$, $0$, $A$.

::: example ex:wav-five (Năm điểm)
Với $y = 4\cos\frac{\pi x}{3}$, chu kỳ là $T = \frac{2\pi}{\pi/3} = 6$. Năm điểm là $(0, 4)$, $(1.5, 0)$, $(3, -4)$, $(4.5, 0)$ và $(6, 4)$.
:::

::: check chk:wav-stretch
1. Cho biết biên độ và chu kỳ của $y = 5\sin 4x$, của $y = -\frac12\cos\frac{x}{3}$ và của $y = 2\sin \pi x$.
2. Tìm $B > 0$ sao cho $y = \sin Bx$ có chu kỳ 10.
3. Một hàm số có giá trị lớn nhất 7 và giá trị nhỏ nhất $-3$. Biên độ của nó bằng bao nhiêu?
:::
