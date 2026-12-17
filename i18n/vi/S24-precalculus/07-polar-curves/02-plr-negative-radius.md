---
title: "Nhiều tên cho một điểm"
source: content/S24-precalculus/07-polar-curves/02-plr-negative-radius.md
source_hash: "10017a8a"
translator: agent
reviewed_by: ""
---

Trong tọa độ Descartes, mỗi điểm có đúng một cặp $(x, y)$. Trong tọa độ cực thì điều này không còn đúng. Một con tàu cách 5 km ở góc $\frac{\pi}{9}$ cũng cách 5 km ở góc $\frac{\pi}{9} + 2\pi$, vì một vòng quay trọn của chùm tia radar đưa nó trở lại cùng một tia. Mục này liệt kê mọi tên cực của một điểm, và cho phép $r$ âm.

## Các vòng quay trọn

Theo @def:plr-coordinates, góc $\theta$ có thể là một góc bất kỳ có cạnh cuối là tia $OP$. Cộng thêm $2\pi$ không làm thay đổi tia, nên $(r, \theta)$ và $(r, \theta + 2\pi k)$ là tên của cùng một điểm với mọi số nguyên $k$. Cực là trường hợp cực đoan: $(0, \theta)$ là tên của nó với mọi $\theta$.

## Bán kính âm

Các phương trình cực đơn giản hơn nếu $r$ cũng được phép âm. Ý tưởng là quay mặt về hướng $\theta$ rồi đi lùi một quãng $|r|$.

::: definition def:plr-negative (Bán kính âm)
Với $r < 0$, cặp $(r, \theta)$ là tên của điểm có tọa độ cực $(|r|, \theta + \pi)$. Điểm đó cách $O$ một khoảng $|r|$, nằm trên tia đối của tia ứng với góc $\theta$.
:::

Các công thức chuyển đổi của @prop:plr-convert vẫn đúng. Với $r < 0$, điểm đó là
$$ \big(|r|\cos(\theta + \pi),\ |r|\sin(\theta + \pi)\big) = \big(-|r|\cos\theta,\ -|r|\sin\theta\big) = (r\cos\theta,\ r\sin\theta). $$
Vậy từ nay, mỗi cặp số thực $(r, \theta)$ là tên của điểm $(r\cos\theta, r\sin\theta)$, và khoảng cách từ điểm đó đến $O$ là $|r|$.

::: pitfall pit:plr-negative-direction (Bán kính âm chỉ về hướng ngược lại)
Điểm có tên $\left(-2, \frac{\pi}{3}\right)$ không nằm theo hướng $\frac{\pi}{3}$. Nó nằm theo hướng ngược lại $\frac{4\pi}{3}$, trong góc phần tư thứ ba: $\left(-2\cos\frac{\pi}{3}, -2\sin\frac{\pi}{3}\right) = (-1, -\sqrt{3})$.
:::

Bây giờ ta có thể liệt kê mọi tên của một điểm.

::: proposition prop:plr-names (Mọi tên của một điểm)
Cho $P \neq O$ có tên $(r, \theta)$. Các cặp là tên của $P$ chính là
$$ (r,\ \theta + 2\pi k) \quad\text{và}\quad (-r,\ \theta + \pi + 2\pi k), \qquad k \text{ là số nguyên}. $$
:::

::: proof
Cả hai loại đều là tên của $P$: loại thứ nhất vì $\cos$ và $\sin$ lặp lại sau $2\pi$, loại thứ hai vì $-r\cos(\theta + \pi) = r\cos\theta$ và $-r\sin(\theta + \pi) = r\sin\theta$.

Ngược lại, cho $(s, \varphi)$ là tên của $P$. Khoảng cách đến $O$ cho $|s| = |r|$, nên $s = r$ hoặc $s = -r$, và $s \neq 0$. Nếu $s = r$ thì $r\cos\varphi = r\cos\theta$ và $r\sin\varphi = r\sin\theta$. Chia cho $r$: các góc $\varphi$ và $\theta$ có cùng côsin và cùng sin. Như trong @sec:argument, khi đó chúng sai khác nhau một số nguyên vòng quay trọn, nên $\varphi = \theta + 2\pi k$. Nếu $s = -r$ thì $\cos\varphi = -\cos\theta = \cos(\theta + \pi)$, và điều tương tự đúng với sin, nên $\varphi = \theta + \pi + 2\pi k$.
:::

::: example ex:plr-names (Bốn tên)
Điểm $P = (1, \sqrt{3})$ có $r = 2$ và $\theta = \frac{\pi}{3}$. Các tên của nó với $-2\pi \le \theta < 2\pi$ là
$$ \left(2, \tfrac{\pi}{3}\right), \quad \left(2, -\tfrac{5\pi}{3}\right), \quad \left(-2, \tfrac{4\pi}{3}\right), \quad \left(-2, -\tfrac{2\pi}{3}\right). $$
@fig:plr-names cho thấy các tên với $r = -2$ đến được $P$ như thế nào: quay mặt dọc theo tia ứng với $\frac{4\pi}{3}$ rồi đi lùi qua $O$.
:::

::: figure fig:plr-names {fig=s24-plr-names width=0.4}
Điểm $P = (1, \sqrt{3})$ và hai trong các tên của nó. Tên $\left(2, \frac{\pi}{3}\right)$ đi tới 2 đơn vị dọc theo tia ứng với $\frac{\pi}{3}$. Tên $\left(-2, \frac{4\pi}{3}\right)$ quay mặt dọc theo tia nét đứt ứng với $\frac{4\pi}{3}$ rồi đi lùi 2 đơn vị, qua $O$, đến cùng điểm $P$.
:::

## Phương trình theo $r$ và $\theta$

Vì $x = r\cos\theta$, $y = r\sin\theta$ và $x^2 + y^2 = r^2$ đúng với mọi tên của một điểm, một phương trình theo $x$ và $y$ có thể viết lại theo $r$ và $\theta$, và ngược lại. Vì một điểm có nhiều tên, ta cần một quy tắc để đọc một phương trình theo $r$ và $\theta$. Quy tắc là: một điểm thỏa mãn một phương trình như vậy nếu ít nhất một trong các tên của nó thỏa mãn phương trình.

Chẳng hạn, phương trình $r = 3$ mô tả đường tròn bán kính 3 tâm $O$. Điểm $(-3, 0)$ có tên $(-3, 0)$, không thỏa mãn $r = 3$, nhưng nó cũng có tên $(3, \pi)$, thỏa mãn phương trình. Vậy $(-3, 0)$ nằm trên đường tròn, đúng như mong đợi. Phương trình $r = -3$ mô tả cùng đường tròn đó, vì $(r, \theta)$ thỏa mãn $r = 3$ đúng khi $(-r, \theta + \pi)$ thỏa mãn $r = -3$.

Phương trình $\theta = \frac{\pi}{4}$ mô tả mọi điểm $\left(r, \frac{\pi}{4}\right)$ với $r$ là một số thực bất kỳ. Với $r$ âm, đây không chỉ là một tia: nó là cả đường thẳng $y = x$ đi qua $O$.

::: proposition prop:plr-circle-pole (Đường tròn đi qua cực)
Cho $a \neq 0$. Đường tròn tâm $(a, 0)$ bán kính $|a|$ được mô tả bởi
$$ r = 2a\cos\theta. $$
Tương tự, $r = 2b\sin\theta$ với $b \neq 0$ mô tả đường tròn tâm $(0, b)$ bán kính $|b|$.
:::

::: proof
Một điểm $(x, y)$ nằm trên đường tròn khi $(x - a)^2 + y^2 = a^2$, tức là khi $x^2 + y^2 = 2ax$. Với một tên bất kỳ $(r, \theta)$ của điểm đó, điều này trở thành $r^2 = 2ar\cos\theta$, hay $r(r - 2a\cos\theta) = 0$.

Nếu một điểm $P \neq O$ nằm trên đường tròn thì mọi tên của nó có $r \neq 0$, nên mọi tên đều thỏa mãn $r = 2a\cos\theta$. Cực nằm trên đường tròn, và tên $\left(0, \frac{\pi}{2}\right)$ của nó thỏa mãn $r = 2a\cos\theta$. Ngược lại, nếu một tên của một điểm thỏa mãn $r = 2a\cos\theta$ thì nó thỏa mãn $r^2 = 2ar\cos\theta$, nên điểm đó nằm trên đường tròn. Khẳng định thứ hai được chứng minh tương tự, với $y$ thay cho $x$.
:::

::: check chk:plr-names
1. Cho thêm hai tên của điểm $\left(3, \frac{\pi}{4}\right)$, một trong hai tên có $r$ âm.
2. Tìm tọa độ Descartes của điểm có tên $\left(-4, \frac{\pi}{2}\right)$.
3. Viết phương trình $x^2 + y^2 = 6y$ dưới dạng cực, và cho biết đó là đường cong nào.
4. Điểm $P$ có tên $(-2, 0)$. Nó có nằm trên đường cong $r = 2$ không? Trên đường cong $\theta = 0$ thì sao?
:::
