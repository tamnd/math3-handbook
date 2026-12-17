---
title: "Đưa về phương trình cơ bản"
source: content/S19-trigonometry/12-trig-equations/03-teq-reduce.md
source_hash: "127ec75f"
translator: agent
reviewed_by: ""
---

Nhiều phương trình lượng giác trở thành phương trình cơ bản sau một vài phép biến đổi đại số. Mục đích luôn như nhau: đi tới một hoặc nhiều phương trình dạng $\sin u = a$, $\cos u = a$ hoặc $\tan u = a$. Trong mục này ta dùng ba công cụ: đặt ẩn phụ, đẳng thức lượng giác và phân tích thành nhân tử.

## Phương trình bậc 2

::: example ex:teq-quadratic (Một phương trình bậc hai theo sin)
Giải $2\sin^2 x - \sin x - 1 = 0$.

Đặt $s = \sin x$. Khi đó $2s^2 - s - 1 = 0$, nên $(2s + 1)(s - 1) = 0$, và $s = 1$ hoặc $s = -\frac12$. Bây giờ ta giải hai phương trình cơ bản. Từ $\sin x = 1$ ta được $x = \frac{\pi}{2} + 2k\pi$. Từ $\sin x = -\frac12$ ta được $x = -\frac{\pi}{6} + 2k\pi$ hoặc $x = \frac{7\pi}{6} + 2k\pi$. Trong $[0, 2\pi)$, các nghiệm là $\frac{\pi}{2}$, $\frac{7\pi}{6}$ và $\frac{11\pi}{6}$.
:::

Một nghiệm $s$ của phương trình bậc hai chỉ cho các nghiệm $x$ nếu $-1 \le s \le 1$. Ví dụ, $\sin^2 x + \sin x - 2 = 0$ cho $(s + 2)(s - 1) = 0$. Nghiệm $s = -2$ không cho gì, và các nghiệm là $x = \frac{\pi}{2} + 2k\pi$.

Nếu một phương trình chứa hai trong các hàm số, một đẳng thức lượng giác có thể khử một trong hai. Chương 8 đã giải một phương trình như vậy ở @ex:idn-equation. Quy tắc $\cos^2 x = 1 - \sin^2 x$ và ba dạng của $\cos 2x$ trong @eq:dha-double là những công cụ thường dùng.

::: example ex:teq-cos2x (Phương trình $\cos 2x = \sin x$)
Viết $\cos 2x = 1 - 2\sin^2 x$. Với $s = \sin x$, phương trình trở thành $1 - 2s^2 = s$, tức là $2s^2 + s - 1 = 0$. Vậy $(2s - 1)(s + 1) = 0$, và $s = \frac12$ hoặc $s = -1$. Nghiệm tổng quát là
$$ x = \frac{\pi}{6} + 2k\pi , \qquad x = \frac{5\pi}{6} + 2k\pi \qquad \text{hoặc} \qquad x = -\frac{\pi}{2} + 2k\pi . $$
:::

## Phân tích thành nhân tử, và mối nguy của phép chia

::: example ex:teq-factor (Phương trình $\sin 2x = \sin x$)
Theo công thức nhân đôi, $2\sin x\cos x = \sin x$. Chuyển mọi số hạng sang một vế và đặt thừa số chung ra ngoài:
$$ \sin x\,(2\cos x - 1) = 0 . $$
Một tích bằng 0 khi và chỉ khi một trong các thừa số của nó bằng 0. Vậy $\sin x = 0$ hoặc $\cos x = \frac12$. Nghiệm tổng quát là $x = k\pi$ hoặc $x = \pm\frac{\pi}{3} + 2k\pi$. Trong $[0, 2\pi)$ có bốn nghiệm: $0$, $\frac{\pi}{3}$, $\pi$ và $\frac{5\pi}{3}$.
:::

::: pitfall pit:teq-divide (Phép chia có thể làm mất nghiệm)
Trong @ex:teq-factor, ta dễ muốn chia $2\sin x\cos x = \sin x$ cho $\sin x$. Điều này cho $\cos x = \frac12$, và các nghiệm $x = k\pi$, nơi $\sin x = 0$, bị mất. Chỉ chia cho một biểu thức khi bạn biết nó khác 0, hoặc hãy xét riêng trường hợp nó bằng 0.
:::

Đôi khi phép chia được phép sau một bước kiểm tra.

::: example ex:teq-homogeneous (Chia cho $\cos^2 x$)
Giải $\sin^2 x - 3\sin x\cos x + 2\cos^2 x = 0$.

Nếu $\cos x = 0$ thì $\sin^2 x = 1$, và vế trái bằng 1, không bằng 0. Vậy không có nghiệm nào có $\cos x = 0$, và ta có thể chia cho $\cos^2 x$. Điều này cho $\tan^2 x - 3\tan x + 2 = 0$, nên $(\tan x - 1)(\tan x - 2) = 0$. Nghiệm tổng quát là $x = \frac{\pi}{4} + k\pi$ hoặc $x = \arctan 2 + k\pi$.
:::

## Bình phương có thể thêm nghiệm

Bình phương hai vế của một phương trình là được phép, nhưng phương trình mới có thể có nhiều nghiệm hơn phương trình cũ. Khi đó mỗi nghiệm phải được thử lại trong phương trình cũ.

::: example ex:teq-square (Bình phương rồi thử lại)
Giải $\sin x + \cos x = 1$.

Bình phương hai vế: $\sin^2 x + 2\sin x\cos x + \cos^2 x = 1$, nên $1 + \sin 2x = 1$ và $\sin 2x = 0$. Điều này cho $2x = k\pi$, tức là $x = \frac{k\pi}{2}$. Trong $[0, 2\pi)$, đó là $0$, $\frac{\pi}{2}$, $\pi$ và $\frac{3\pi}{2}$. Hãy thử chúng trong phương trình cũ. Với $0$ và $\frac{\pi}{2}$, vế trái bằng 1, nhưng với $\pi$ và $\frac{3\pi}{2}$ nó bằng $-1$. Vậy các nghiệm là $x = 2k\pi$ và $x = \frac{\pi}{2} + 2k\pi$.
:::

::: pitfall pit:teq-square (Phương trình đã bình phương có nhiều nghiệm hơn)
Các phương trình $u = 1$ và $u = -1$ có cùng bình phương. Sau khi bình phương, hãy thử mọi nghiệm trong phương trình mà bạn bắt đầu.
:::

::: check chk:teq-reduce
1. Giải $2\cos^2 x + \cos x - 1 = 0$.
2. Giải $\sin 2x = \cos x$. Đừng chia cho $\cos x$.
3. Giải $2\sin^2 x = 3\cos x$. Dùng $\sin^2 x = 1 - \cos^2 x$.
:::
