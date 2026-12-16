---
title: "Góc phụ nhau, và sự tăng giảm của các tỉ số"
source: content/S19-trigonometry/01-right-triangles/03-rtt-complement.md
source_hash: "186d6826"
translator: agent
reviewed_by: ""
---

Hãy nhìn lại bảng ở Mục 2. Hàng của côsin là hàng của sin đọc từ phải sang trái: $\cos 20^\circ = \sin 70^\circ$ và $\cos 40^\circ = \sin 50^\circ$. Ngoài ra, sin tăng từ trái sang phải còn côsin giảm. Trong mục này, ta chứng minh cả hai điều đó. Điều thứ hai cho ta biết một góc nhọn được xác định bởi sin của nó, và đây là điều ta cần để tìm góc ở Mục 4.

## Góc phụ nhau

Hai góc nhọn của một tam giác vuông có tổng bằng $90^\circ$, vì tổng ba góc bằng $180^\circ$ (@thm:pll-angle-sum). Vì vậy chúng là hai [[complementary-angles|góc phụ nhau]].

::: proposition prop:rtt-complement (Các tỉ số của hai góc phụ nhau)
Với mọi góc nhọn $A$,
$$ \sin(90^\circ - A) = \cos A, \qquad \cos(90^\circ - A) = \sin A, \qquad \tan(90^\circ - A) = \frac{1}{\tan A} . $$
:::

::: proof
Lấy một tam giác $ABC$ vuông tại $C$ có góc $A$ tại đỉnh $A$. Góc của nó tại $B$ là $90^\circ - A$. Theo @eq:rtt-abc,
$$ \sin B = \frac{b}{c} = \cos A, \qquad \cos B = \frac{a}{c} = \sin A, \qquad \tan B = \frac{b}{a} = \frac{1}{a/b} = \frac{1}{\tan A} . $$
Cạnh đối của $B$ là cạnh kề của $A$, và đó là toàn bộ chứng minh.
:::

Tên gọi “côsin” bắt nguồn từ điều này: côsin của $A$ là sin của góc phụ với $A$. Phần ghi chú ở cuối chương kể lại lịch sử.

::: example ex:rtt-forty-five (Sin của $45^\circ$)
Góc phụ với $45^\circ$ là $45^\circ$, nên @prop:rtt-complement cho $\sin 45^\circ = \cos 45^\circ$. Đặt $s = \sin 45^\circ$. Theo @prop:rtt-basic, $s^2 + s^2 = 1$, nên $s^2 = \frac12$. Vì $s > 0$,
$$ \sin 45^\circ = \cos 45^\circ = \frac{1}{\sqrt 2} = \frac{\sqrt 2}{2} \approx 0.7071, \qquad \tan 45^\circ = 1 . $$
Ta đã tìm được một giá trị chính xác mà không cần máy tính hay hình vẽ. Chương 2 tìm thêm những giá trị như vậy.
:::

## Các tỉ số tăng hoặc giảm theo góc

::: proposition prop:rtt-increasing (Góc lớn hơn, sin lớn hơn)
Cho $A$ và $B$ là các góc nhọn với $A < B$. Khi đó
$$ \tan A < \tan B, \qquad \sin A < \sin B, \qquad \cos A > \cos B . $$
:::

::: proof
Vẽ một đoạn thẳng $OX$ dài 1, và đường thẳng $\ell$ đi qua $X$ vuông góc với $OX$. Ở một phía của $OX$, vẽ các tia từ $O$ tạo với $OX$ các góc $A$ và $B$. Chúng cắt $\ell$ tại các điểm $P$ và $Q$, như trong @fig:rtt-growth (a). Các tam giác $OXP$ và $OXQ$ vuông tại $X$ và có cạnh kề bằng 1, nên $XP = \tan A$ và $XQ = \tan B$.

Giả sử $XQ \le XP$. Khi đó $Q$ nằm trên đoạn thẳng $XP$, nên tia $OQ$ nằm bên trong góc $XOP$ hoặc trên cạnh $OP$ của nó. Khi đó $\angle XOQ \le \angle XOP$, tức là $B \le A$. Điều này sai, nên $XQ > XP$ và $\tan A < \tan B$.

Với côsin, chia đẳng thức $\sin^2 A + \cos^2 A = 1$ của @prop:rtt-basic cho $\cos^2 A$. Theo (b) của cùng mệnh đề đó, ta được
$$ \tan^2 A + 1 = \frac{1}{\cos^2 A} , $$
và điều tương tự đúng với $B$. Bây giờ $0 < \tan A < \tan B$ cho $\tan^2 A + 1 < \tan^2 B + 1$, nên $\frac{1}{\cos^2 A} < \frac{1}{\cos^2 B}$ và $\cos^2 A > \cos^2 B$. Cả hai côsin đều dương, nên $\cos A > \cos B$. Cuối cùng, $\sin^2 A = 1 - \cos^2 A < 1 - \cos^2 B = \sin^2 B$, và cả hai sin đều dương, nên $\sin A < \sin B$.
:::

::: figure fig:rtt-growth {fig=s19-rtt-growth width=1}
(a) Các tia tạo các góc $A < B$ cắt đường thẳng $\ell$ tại $P$ và $Q$, với $XP = \tan A < XQ = \tan B$. (b) Sin (nét liền) tăng và côsin (nét đứt) giảm khi góc đi từ $0^\circ$ đến $90^\circ$. Hai đường cong cắt nhau tại $45^\circ$, ở độ cao $\frac{\sqrt2}{2} \approx 0.71$.
:::

::: corollary cor:rtt-one-angle (Một tỉ số xác định góc)
Hai góc nhọn có cùng sin thì bằng nhau. Điều tương tự đúng với hai góc nhọn có cùng côsin, hoặc có cùng tang.
:::

::: proof
Giả sử $\sin A = \sin B$. Nếu $A < B$ thì $\sin A < \sin B$ theo @prop:rtt-increasing, và nếu $B < A$ thì $\sin B < \sin A$. Cả hai đều sai, nên $A = B$. Chứng minh cho côsin và tang cũng như vậy.
:::

Vậy với một số $s$ thỏa mãn $0 < s < 1$, có nhiều nhất một góc nhọn có sin bằng $s$. Cũng có ít nhất một góc như vậy: vẽ một tam giác vuông có cạnh huyền 1 và một cạnh góc vuông $s$, rồi xét góc đối diện với cạnh góc vuông đó. Máy tính cầm tay tìm góc này cho ta, như Mục 4 cho thấy.

::: pitfall pit:rtt-not-proportional (Sin không tỉ lệ với góc)
Sin tăng theo góc, nhưng không tăng đều. Gấp đôi góc không làm sin gấp đôi: $\sin 30^\circ = 0.5$, nhưng $\sin 60^\circ \approx 0.866$, không phải 1. Trong @fig:rtt-growth (b), đường cong của sin bị uốn cong, và nó không phải là một đường thẳng đi qua gốc tọa độ.
:::

::: example ex:rtt-compare (So sánh không cần máy tính)
Số nào lớn hơn, $\sin 35^\circ$ hay $\cos 35^\circ$? Theo @prop:rtt-complement, $\cos 35^\circ = \sin 55^\circ$. Vì $35^\circ < 55^\circ$, @prop:rtt-increasing cho $\sin 35^\circ < \sin 55^\circ = \cos 35^\circ$. Tương tự, $\sin A < \cos A$ với mọi góc nhọn $A < 45^\circ$, và $\sin A > \cos A$ với mọi góc nhọn $A > 45^\circ$.
:::

::: check chk:rtt-complement
1. Viết $\cos 72^\circ$ dưới dạng sin của một góc, và viết $\tan 25^\circ$ qua tang của một góc khác.
2. Không dùng máy tính, hãy sắp xếp theo thứ tự: $\sin 20^\circ$, $\cos 20^\circ$, $\sin 50^\circ$.
3. Tính $\tan A \cdot \tan(90^\circ - A)$ với mọi góc nhọn $A$.
:::
