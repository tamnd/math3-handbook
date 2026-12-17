---
title: "Nghiệm trong một khoảng"
source: content/S19-trigonometry/12-trig-equations/02-teq-interval.md
source_hash: "4426958f"
translator: agent
reviewed_by: ""
---

Phần lớn các bài toán hỏi các nghiệm trong một khoảng, chẳng hạn $[0, 2\pi)$ hoặc các giờ trong một ngày. Phương pháp gồm ba bước:

1. vẽ phác đồ thị và đường thẳng, và đếm số điểm mà chúng gặp nhau;
2. tìm nghiệm tổng quát;
3. thử các giá trị $k = 0, \pm1, \pm2, \ldots$ và giữ lại các nghiệm nằm trong khoảng.

Số nghiệm tìm được ở bước 3 phải khớp với số điểm đếm được ở bước 1.

## Phương trình với $kx$ hoặc $x + c$

Nếu ẩn xuất hiện dưới dạng $2x$ hoặc $x - \frac{\pi}{4}$, trước hết ta giải theo biểu thức này rồi mới giải theo $x$.

::: example ex:teq-double (Phương trình $\sin 2x = \frac{\sqrt3}{2}$)
Tìm các nghiệm trong $[0, 2\pi)$.

Hàm số $\sin 2x$ có chu kỳ $\pi$, nên nó tạo thành hai làn sóng trên $[0, 2\pi)$. Mỗi làn sóng gặp đường thẳng $y = \frac{\sqrt3}{2}$ hai lần, như trong @fig:teq-interval. Ta chờ đợi bốn nghiệm.

Theo @thm:teq-sine với $u = 2x$, $2x = \frac{\pi}{3} + 2k\pi$ hoặc $2x = \frac{2\pi}{3} + 2k\pi$. Vậy
$$ x = \frac{\pi}{6} + k\pi \qquad \text{hoặc} \qquad x = \frac{\pi}{3} + k\pi . $$
Các giá trị $k = 0$ và $k = 1$ cho $\frac{\pi}{6}$, $\frac{\pi}{3}$, $\frac{7\pi}{6}$ và $\frac{4\pi}{3}$. Các giá trị khác của $k$ cho những số nằm ngoài $[0, 2\pi)$.
:::

::: figure fig:teq-interval {fig=s19-teq-interval width=0.85}
Đồ thị của $y = \sin 2x$ trên $[0, 2\pi]$ và đường thẳng $y = \frac{\sqrt3}{2}$. Chúng gặp nhau tại bốn điểm.
:::

::: pitfall pit:teq-divide-late (Hãy chia cả chu kỳ)
Trong @ex:teq-double, số hạng $2k\pi$ trở thành $k\pi$ sau khi chia cho 2. Nếu bạn viết $x = \frac{\pi}{6} + 2k\pi$, bạn chỉ tìm được hai trong bốn nghiệm trong $[0, 2\pi)$.
:::

## Thủy triều

Bây giờ ta trả lời câu hỏi ở phần mở đầu.

::: example ex:teq-tide (Khi nào thuyền có thể vào cảng?)
Đặt $u = \frac{2\pi(t - 3)}{12.4}$. Phương trình là $\cos u = -\frac{0.7}{1.9}$, và máy tính cho $\beta = \arccos\left(-\frac{0.7}{1.9}\right) \approx 1.9481$. Theo @thm:teq-cosine, $u = \pm\beta + 2k\pi$. Nhân với $\frac{12.4}{2\pi}$ và cộng thêm 3:
$$ t \approx 3 \pm 3.8446 + 12.4k . $$
Trong $[0, 24]$, điều này cho $t \approx 6.84$, $11.56$, $19.24$ và $23.96$, khớp với bốn điểm của @fig:teq-tide. Độ sâu nhỏ hơn 2 m từ khoảng 6 giờ 51 đến 11 giờ 33 và từ khoảng 19 giờ 15 đến 23 giờ 57. Thuyền có thể vào cảng vào mọi thời điểm khác trong ngày.
:::

## Các giá trị bằng nhau

Thường thì cả hai vế của một phương trình đều là giá trị của sin, như trong $\sin 3x = \sin x$. Khi đó ta không cần hàm arcsin.

::: proposition prop:teq-equal (Sin bằng nhau và côsin bằng nhau)
Với mọi số thực $u$ và $v$:

(a) $\sin u = \sin v$ khi và chỉ khi $u = v + 2k\pi$ hoặc $u = \pi - v + 2k\pi$ với một số nguyên $k$;

(b) $\cos u = \cos v$ khi và chỉ khi $u = \pm v + 2k\pi$ với một số nguyên $k$.
:::

::: proof
(a) Đặt $a = \sin v$ và $\alpha = \arcsin a$. Theo @thm:teq-sine, $v$ thuộc một trong hai họ nghiệm của @eq:teq-sine. Nếu $v = \alpha + 2m\pi$, các họ nghiệm ứng với $v$ chính là các họ nghiệm ứng với $\alpha$. Nếu $v = \pi - \alpha + 2m\pi$, thì $\alpha = \pi - v + 2m\pi$, và hai họ nghiệm đổi chỗ cho nhau. Trong cả hai trường hợp, @thm:teq-sine cho (a). Chứng minh của (b) tương tự, với @thm:teq-cosine.
:::

::: example ex:teq-equal (Phương trình $\sin 3x = \sin x$)
Theo @prop:teq-equal, $3x = x + 2k\pi$ hoặc $3x = \pi - x + 2k\pi$. Trường hợp thứ nhất cho $x = k\pi$, và trường hợp thứ hai cho $4x = \pi + 2k\pi$, nên $x = \frac{\pi}{4} + \frac{k\pi}{2}$. Trong $[0, 2\pi)$ có sáu nghiệm: $0$, $\pi$, $\frac{\pi}{4}$, $\frac{3\pi}{4}$, $\frac{5\pi}{4}$ và $\frac{7\pi}{4}$.
:::

Một phương trình như $\sin x = \cos 2x$ cũng thuộc loại này, vì $\cos 2x = \sin\left(\frac{\pi}{2} - 2x\right)$. Mục 3 giải nó theo một cách khác.

## Các góc của tam giác

Trong một tam giác, mọi góc đều nằm trong $(0, \pi)$. Trong khoảng này, $\sin A = a$ với $0 < a < 1$ có hai nghiệm, $\alpha$ và $\pi - \alpha$. Ví dụ, $\sin A = 0.6$ cho $A \approx 36.87^\circ$ hoặc $A \approx 143.13^\circ$. Đây là lý do hai cạnh và một góc đối diện một trong hai cạnh đó có thể cho hai tam giác (@prop:law-ssa). Phương trình $\cos A = a$ chỉ có một nghiệm trong $(0, \pi)$, đó là $\arccos a$.

::: check chk:teq-interval
1. Tìm các nghiệm của $\cos 2x = \frac12$ trong $[0, 2\pi)$. Từ một hình phác, bạn chờ đợi bao nhiêu nghiệm?
2. Tìm các nghiệm của $\tan\left(x - \frac{\pi}{4}\right) = 1$ trong $[0, 2\pi)$.
3. Giải $\cos 3x = \cos x$.
:::
