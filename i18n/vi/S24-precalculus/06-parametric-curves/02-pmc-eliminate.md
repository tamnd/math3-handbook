---
title: "Từ phương trình tham số đến một phương trình"
source: content/S24-precalculus/06-parametric-curves/02-pmc-eliminate.md
source_hash: "af71c499"
translator: agent
reviewed_by: ""
---

Phương trình tham số cho biết điểm ở đâu tại mỗi thời điểm. Ta cũng thường muốn có quỹ đạo dưới dạng một đường cong quen thuộc, cho bởi một phương trình theo $x$ và $y$. Để tìm nó, ta loại bỏ $t$.

::: definition def:pmc-eliminate (Khử tham số)
**Khử tham số** của một đường cong tham số $x = f(t)$, $y = g(t)$ là tìm một phương trình theo $x$ và $y$, không chứa $t$, mà mọi điểm của đường cong đều thỏa mãn.
:::

Có hai cách thường dùng. Nếu giải được một trong hai phương trình theo $t$, hãy thế nó vào phương trình kia. Nếu $t$ nằm bên trong một hàm sin và một hàm côsin, hãy dùng một hằng đẳng thức như $\cos^2 t + \sin^2 t = 1$.

## Giải theo tham số

::: example ex:pmc-line (Một đường thẳng)
Với $x = 1 + 2t$, $y = 3 - t$, phương trình thứ hai cho $t = 3 - y$. Khi đó $x = 1 + 2(3 - y) = 7 - 2y$, tức là
$$ x + 2y = 7. $$
Đây là đường thẳng của @sec:pmc-motion. Mọi điểm của đường thẳng đều được đi tới, vì mọi số thực $y$ đều đến từ $t = 3 - y$.
:::

::: example ex:pmc-sideways (Một parabol nằm nghiêng)
Với $x = t^2$, $y = 2t$, phương trình thứ hai cho $t = \frac{y}{2}$, nên
$$ x = \frac{y^2}{4}, \qquad\text{hay}\qquad y^2 = 4x. $$
Đây là một parabol mở sang phải, có đỉnh ở gốc tọa độ. Nó không phải là đồ thị của một hàm số theo $x$, nhưng nó là đồ thị của một hàm số theo $y$. Mọi điểm của nó đều được đi tới, vì mọi số thực $y$ đều bằng $2t$ với $t = \frac{y}{2}$.
:::

## Dùng một hằng đẳng thức

Với $x = 3\cos t$, $y = 2\sin t$ ta có $\cos t = \frac{x}{3}$ và $\sin t = \frac{y}{2}$. Hằng đẳng thức $\cos^2 t + \sin^2 t = 1$ loại bỏ $t$ và cho đường elip $\frac{x^2}{9} + \frac{y^2}{4} = 1$, như trong @sec:pmc-motion. Tương tự, một phép dời tâm cho mọi đường tròn và mọi đường elip có các trục nằm ngang và thẳng đứng.

::: proposition prop:pmc-standard (Các cách tham số hóa chuẩn)
(a) Đoạn thẳng từ $P = (p_1, p_2)$ đến $Q = (q_1, q_2)$ là quỹ đạo của
$$ x = (1 - t)p_1 + tq_1, \qquad y = (1 - t)p_2 + tq_2, \qquad 0 \le t \le 1. $$
(b) Đường tròn có tâm $(h, k)$ và bán kính $r$ là quỹ đạo của $x = h + r\cos t$, $y = k + r\sin t$, $0 \le t < 2\pi$.

(c) Đường elip $\frac{(x - h)^2}{a^2} + \frac{(y - k)^2}{b^2} = 1$ là quỹ đạo của $x = h + a\cos t$, $y = k + b\sin t$, $0 \le t < 2\pi$.
:::

::: proof
(a) Viết dưới dạng vectơ, điểm đó là $(1 - t)\mathbf{p} + t\mathbf{q} = \mathbf{p} + t(\mathbf{q} - \mathbf{p})$. Đây là đường thẳng đi qua $P$ với vectơ chỉ phương $\mathbf{q} - \mathbf{p}$, và $0 \le t \le 1$ cho phần từ $P$ (tại $t = 0$) đến $Q$ (tại $t = 1$).

(c) Điểm đó thỏa mãn $\frac{(x - h)^2}{a^2} + \frac{(y - k)^2}{b^2} = \cos^2 t + \sin^2 t = 1$. Ngược lại, nếu $(x, y)$ nằm trên đường elip thì điểm $\left(\frac{x - h}{a}, \frac{y - k}{b}\right)$ nằm trên đường tròn đơn vị, nên nó bằng $(\cos t, \sin t)$ với đúng một $t$ thỏa $0 \le t < 2\pi$. Phần (b) là phần (c) với $a = b = r$.
:::

Tại $t = \frac{1}{2}$, phần (a) cho trung điểm $\left(\frac{p_1 + q_1}{2}, \frac{p_2 + q_2}{2}\right)$, và tại $t = \frac{1}{3}$ cho điểm nằm ở một phần ba quãng đường từ $P$ đến $Q$.

Đường hypebol cần một hằng đẳng thức khác. Chia $\cos^2 t + \sin^2 t = 1$ cho $\cos^2 t$ ta được $1 + \tan^2 t = \frac{1}{\cos^2 t}$. Vậy điểm
$$ x = \frac{1}{\cos t}, \qquad y = \tan t, \qquad -\frac{\pi}{2} < t < \frac{\pi}{2} $$
thỏa mãn $x^2 - y^2 = 1$. Trên khoảng này $\cos t > 0$, nên $x \ge 1$, và điểm chạy dọc theo nhánh phải của đường hypebol của @sec:con-hyperbola, từ dưới lên trên. @exr:con-hyperbola-param đã cho một cách khác để chạy dọc theo cùng nhánh đó.

## Phép khử có thể làm mất gì

::: pitfall pit:pmc-lost (Hãy kiểm tra miền giá trị của $x$ và $y$)
Khử $t$ cho một phương trình mà đường cong thỏa mãn, nhưng đường cong có thể chỉ phủ một phần quỹ đạo của phương trình đó. Lấy $x = \sin^2 t$, $y = \cos^2 t$. Cộng lại ta được $x + y = 1$, một đường thẳng. Nhưng $x = \sin^2 t$ luôn nằm giữa 0 và 1, nên điểm không bao giờ rời đoạn thẳng từ $(0, 1)$ đến $(1, 0)$; nó chuyển động tới lui dọc theo đoạn đó, như @fig:pmc-lost cho thấy. Tương tự, $x = t^2$, $y = t^4$ cho $y = x^2$, nhưng $x = t^2 \ge 0$, nên chỉ nửa phải của parabol được vạch ra. Sau khi khử, luôn tìm các giá trị mà $x$ và $y$ có thể nhận.
:::

::: figure fig:pmc-lost {fig=s24-pmc-lost width=0.85}
Hai đường cong chỉ vạch ra một phần của đường cong tìm được khi khử $t$ (nét đứt). (a) $x = \sin^2 t$, $y = \cos^2 t$ nằm trên đoạn thẳng của $x + y = 1$ giữa hai trục. (b) $x = t^2$, $y = t^4$ chỉ vạch ra nửa phải của $y = x^2$.
:::

Đây là một ví dụ nữa, mà ta sẽ gặp lại trong @sec:pmc-lissajous.

::: example ex:pmc-double (Một parabol từ một góc nhân đôi)
Khử $t$ từ $x = \cos t$, $y = \cos 2t$. Công thức nhân đôi $\cos 2t = 2\cos^2 t - 1$ cho
$$ y = 2x^2 - 1. $$
Vì $x = \cos t$ nằm giữa $-1$ và 1, đường cong chỉ vạch ra cung của parabol này với $-1 \le x \le 1$. Nó chạy từ $(1, 1)$ xuống đỉnh $(0, -1)$ rồi lên $(-1, 1)$ khi $t$ chạy từ 0 đến $\pi$. Sau đó nó quay lại theo đúng đường cũ.
:::

::: check chk:pmc-eliminate
1. Khử $t$ từ $x = 2t + 1$, $y = 4t - 3$.
2. Khử $t$ từ $x = \sqrt{t}$, $y = t + 1$, và cho biết phần nào của đường cong được vạch ra.
3. $x = 2 + 3\cos t$, $y = -1 + 3\sin t$ là đường cong nào?
4. Viết phương trình tham số cho đoạn thẳng từ $(1, 2)$ đến $(4, 8)$. Điểm nào nằm ở một phần ba quãng đường?
:::
