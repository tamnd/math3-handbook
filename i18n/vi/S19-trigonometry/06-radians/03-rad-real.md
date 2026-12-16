---
title: "Sin và côsin của một số thực"
source: content/S19-trigonometry/06-radians/03-rad-real.md
source_hash: "c7be3e92"
translator: agent
reviewed_by: ""
---

Mỗi số thực là số đo radian của đúng một góc ở vị trí chuẩn, với chiều quay và số vòng quay của nó. Vậy sin và côsin của Chương 5 trở thành các hàm số của số thực. Trong mục này, ta mô tả các hàm số này và viết các quy tắc của Chương 5 theo radian.

## Quấn trục số

Lấy đường thẳng đứng $x = 1$, tiếp xúc với đường tròn đơn vị tại $A = (1, 0)$, và đặt trên nó một trục số với số 0 tại $A$. Quấn đường thẳng này quanh đường tròn, như quấn sợi chỉ quanh một ống chỉ, như ở @fig:rad-wrap. Nửa dương quấn ngược chiều kim đồng hồ và nửa âm quấn theo chiều kim đồng hồ. Số $t$ rơi vào điểm $P(t)$ cách $A$ một khoảng $|t|$ dọc theo đường tròn. Theo @def:rad-radian, đây là điểm của góc $t$ radian.

::: figure fig:rad-wrap {fig=s19-rad-wrap width=0.45}
Trục số $x = 1$ quấn quanh đường tròn đơn vị. Các số 1, 2 và 3 rơi vào góc phần tư thứ nhất, thứ hai và thứ hai. Số $-1$ rơi vào góc phần tư thứ tư.
:::

Đường tròn có độ dài $2\pi \approx 6.28$. Vậy các số $t$ và $t + 2\pi$ rơi vào cùng một điểm. Số 3 rơi vào một điểm ở ngay trước $(-1, 0)$, là điểm của $\pi \approx 3.14$.

::: definition def:rad-trig (Các hàm số lượng giác)
Với mọi số thực $t$, gọi $P(t)$ là điểm của đường tròn đơn vị ứng với góc $t$ radian. Tọa độ của nó là $\cos t$ và $\sin t$:
$$ P(t) = (\cos t, \sin t) . $$
Khi $\cos t \ne 0$, đặt $\tan t = \frac{\sin t}{\cos t}$. Sin, côsin và tang, xem như các hàm số của một số thực, là các **hàm số lượng giác**.
:::

Sin và côsin xác định với mọi số thực. Côsin bằng 0 tại đúng các điểm $(0, 1)$ và $(0, -1)$, tức là với $t = \frac{\pi}{2} + k\pi$, $k$ là một số nguyên. Vậy tập xác định của tang là tập hợp mọi số thực trừ $\frac{\pi}{2} + k\pi$. Theo @prop:uci-bounds, sin và côsin nhận giá trị từ $-1$ đến 1.

::: example ex:rad-values (Giá trị chính xác)
(a) $\frac{5\pi}{6}$ là $150^\circ$, với góc tham chiếu $\frac{\pi}{6}$ ở góc phần tư thứ hai. Vậy $\sin\frac{5\pi}{6} = \frac12$ và $\cos\frac{5\pi}{6} = -\frac{\sqrt3}{2}$.

(b) $-\frac{\pi}{4}$ nằm trong góc phần tư thứ tư, nên $\cos\left(-\frac{\pi}{4}\right) = \frac{\sqrt2}{2}$ và $\tan\left(-\frac{\pi}{4}\right) = -1$.

(c) $7\pi = \pi + 3 \cdot 2\pi$, nên $P(7\pi) = P(\pi) = (-1, 0)$. Khi đó $\sin 7\pi = 0$, $\cos 7\pi = -1$ và $\tan 7\pi = 0$.
:::

## Các quy tắc theo radian

Theo radian, một vòng quay trọn là $2\pi$, nửa vòng là $\pi$ và một phần tư vòng là $\frac{\pi}{2}$. Với các giá trị này, các quy tắc của Chương 5 được viết như sau.

::: proposition prop:rad-repeat (Sự lặp lại)
Với mọi số thực $t$ và mọi số nguyên $k$,
$$ \sin(t + 2k\pi) = \sin t, \qquad \cos(t + 2k\pi) = \cos t , $$
và $\tan(t + k\pi) = \tan t$ ở những chỗ $\tan t$ xác định.
:::

::: proof
Các góc $t$ và $t + 2k\pi$ hơn kém nhau $k$ vòng quay trọn. Vậy chúng có cùng cạnh cuối, và chúng có cùng một điểm trên đường tròn đơn vị. Với tang, $\tan(t + \pi) = \tan t$ theo quy tắc cho $180^\circ + \theta$ sau @thm:uci-symmetry. Hãy dùng quy tắc đó $|k|$ lần, tiến hoặc lùi.
:::

::: proposition prop:rad-symmetry (Các phép đối xứng theo radian)
Với mọi số thực $t$:

(a) $\sin(-t) = -\sin t$ và $\cos(-t) = \cos t$;

(b) $\sin(\pi - t) = \sin t$ và $\cos(\pi - t) = -\cos t$;

(c) $\sin(\pi + t) = -\sin t$ và $\cos(\pi + t) = -\cos t$;

(d) $\sin\left(\frac{\pi}{2} - t\right) = \cos t$ và $\cos\left(\frac{\pi}{2} - t\right) = \sin t$;

(e) $\sin\left(t + \frac{\pi}{2}\right) = \cos t$ và $\cos\left(t + \frac{\pi}{2}\right) = -\sin t$.
:::

::: proof
Các quy tắc (a) đến (d) là các quy tắc của @thm:uci-symmetry, và quy tắc (e) là @prop:uci-quarter, với $180^\circ = \pi$ và $90^\circ = \frac{\pi}{2}$.
:::

Quy tắc (a) nói rằng sin là một hàm số lẻ (@def:eo-odd) và côsin là một hàm số chẵn (@def:eo-even). Tập xác định của chúng, tập hợp mọi số thực, là một tập đối xứng. Chương 7 cho thấy các sự kiện này trên đồ thị.

::: proposition prop:rad-turn (Phép quay dời các điểm dọc theo đường tròn)
Phép quay quanh $O$ một góc $\varphi$ biến điểm $P(t)$ thành điểm $P(t + \varphi)$, với mọi số thực $t$ và $\varphi$.
:::

::: proof
Điểm $P(t)$ là nơi một điểm xuất phát từ $A = (1, 0)$ dừng lại sau một phép quay góc $t$. Phép quay góc $\varphi$ biến $A$ thành $P(\varphi)$. Thực hiện hai phép quay lần lượt: trước hết quay góc $\varphi$, rồi quay góc $t$. Điểm xuất phát từ $A$ đi tới $P(\varphi)$ rồi đi thêm một quãng $t$ dọc theo đường tròn, theo dấu của $t$. Tổng cộng, nó đi một quãng có dấu $\varphi + t$, nên nó dừng lại tại $P(t + \varphi)$. Các phép quay quanh cùng một tâm giao hoán với nhau, nên thứ tự của hai phép quay không quan trọng.
:::

## Giá trị bằng máy tính

Ở chế độ radian, máy tính cho $\sin 1 \approx 0.841$ và $\cos 1 \approx 0.540$. Góc 1 nằm trong góc phần tư thứ nhất, vì $0 < 1 < \frac{\pi}{2} \approx 1.571$, nên cả hai giá trị đều dương. Trước khi dùng máy tính, hãy tìm góc phần tư. Nó cho bạn biết các dấu.

::: example ex:rad-order (Số nào lớn nhất?)
Sắp xếp $\sin 1$, $\sin 2$ và $\sin 3$ theo thứ tự mà không dùng máy tính.

Theo quy tắc (b), $\sin 2 = \sin(\pi - 2)$ và $\sin 3 = \sin(\pi - 3)$, trong đó $\pi - 2 \approx 1.14$ và $\pi - 3 \approx 0.14$. Ba số 0,14; 1 và 1,14 nằm giữa 0 và $\frac{\pi}{2}$. Ở đó, sin tăng, theo @prop:rtt-increasing. Vậy $\sin 3 < \sin 1 < \sin 2$. Máy tính cho $0.141 < 0.841 < 0.909$.
:::

::: pitfall pit:rad-pi-180 (Số $\pi$ không phải là 180)
Góc $\pi$ là nửa vòng quay, và nửa vòng quay là $180^\circ$. Nhưng số $\pi$ xấp xỉ 3,14, không phải 180. Vậy $\sin\pi = \sin 180^\circ = 0$, nhưng $\sin 180$, sin của 180 radian, xấp xỉ $-0.801$. Chỉ viết “$\pi = 180^\circ$” khi có ký hiệu độ.
:::

::: check chk:rad-real
1. Tìm các giá trị chính xác: $\sin\frac{4\pi}{3}$, $\cos\frac{7\pi}{4}$, $\tan\left(-\frac{\pi}{6}\right)$, $\cos 5\pi$.
2. $P(4)$ nằm trong góc phần tư nào? Nêu dấu của $\sin 4$, $\cos 4$ và $\tan 4$.
3. Rút gọn $\sin(t + 4\pi) + \sin(-t)$ và $\cos(\pi - t) + \cos t$.
:::
