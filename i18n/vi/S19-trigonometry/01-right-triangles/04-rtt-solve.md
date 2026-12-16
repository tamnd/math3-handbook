---
title: "Giải tam giác vuông"
source: content/S19-trigonometry/01-right-triangles/04-rtt-solve.md
source_hash: "3f1c91cf"
translator: agent
reviewed_by: ""
---

Bây giờ ta có thể trả lời câu hỏi về cái thang. Cái thang là cạnh huyền, dài 5 m, và chiều cao trên tường là cạnh đối của góc $70^\circ$. Vậy chiều cao là $5 \sin 70^\circ$. Trong mục này, ta tìm tất cả các yếu tố của một tam giác vuông theo cách đó, và ta cũng đi theo chiều ngược lại: từ các cạnh tới các góc.

## Giải một tam giác nghĩa là gì

Một tam giác có sáu yếu tố: ba cạnh và ba góc. **Giải tam giác** là tìm cả sáu yếu tố từ những yếu tố đã cho. Với một tam giác vuông, một góc bằng $90^\circ$. Thêm hai yếu tố nữa sẽ xác định tam giác nếu ít nhất một trong hai yếu tố đó là một cạnh:

1. một cạnh và một góc nhọn, hoặc
2. hai cạnh.

Hai góc nhọn không xác định một tam giác vuông. Mọi tam giác vuông có các góc $40^\circ$ và $50^\circ$ đều đồng dạng, nhưng chúng có thể có kích thước bất kỳ.

## Một cạnh và một góc

Khi một góc nhọn $A$ đã cho, góc nhọn còn lại là $90^\circ - A$. Với các cạnh, ta dùng các quy tắc của Mục 2: cạnh đối là $c \sin A$, cạnh kề là $c \cos A$, và cạnh đối bằng cạnh kề nhân với $\tan A$.

::: example ex:rtt-ladder (Cái thang)
Một cái thang dài 5 m tạo với mặt đất một góc $70^\circ$, như trong @fig:rtt-opening. Cạnh huyền là $c = 5$. Chiều cao trên tường là cạnh đối của góc $70^\circ$, và khoảng cách từ tường tới chân thang là cạnh kề:
$$ h = 5 \sin 70^\circ \approx 5 \cdot 0.9397 \approx 4.70 \text{ m}, \qquad d = 5 \cos 70^\circ \approx 1.71 \text{ m} . $$
Góc ở đầu trên của thang là $90^\circ - 70^\circ = 20^\circ$. Kiểm tra bằng định lý Pythagore: $4.698^2 + 1.710^2 \approx 22.07 + 2.92 = 24.99 \approx 25 = 5^2$.
:::

Hãy chọn tỉ số chứa cạnh bạn đã biết và cạnh bạn cần tìm. Nếu bạn biết cạnh kề và cần tìm cạnh đối, hãy dùng tang. Nếu bạn biết cạnh huyền, hãy dùng sin hoặc côsin.

::: example ex:rtt-roof (Mái nhà)
Một mái nhà dốc lên theo góc $32^\circ$, và nửa chiều rộng theo phương ngang của nó là 4,5 m. Nóc nhà cao hơn đỉnh tường bao nhiêu, và một thanh kèo dài bao nhiêu?

Nửa chiều rộng là cạnh kề của góc $32^\circ$. Chiều cao là cạnh đối, nên $h = 4.5 \tan 32^\circ \approx 4.5 \cdot 0.6249 \approx 2.81$ m. Thanh kèo là cạnh huyền $c$, với $4.5 = c \cos 32^\circ$, nên $c = \frac{4.5}{\cos 32^\circ} \approx \frac{4.5}{0.8480} \approx 5.31$ m.
:::

## Hai cạnh: tìm một góc

Khi hai cạnh đã cho, cạnh thứ ba có từ định lý Pythagore, và tỉ số giữa hai cạnh cho sin, côsin hoặc tang của một góc. Sau đó ta cần chính góc đó. Theo @cor:rtt-one-angle, có đúng một góc nhọn có sin cho trước nằm giữa 0 và 1, nên câu hỏi có một đáp số.

Máy tính cầm tay tìm góc này bằng chức năng thứ hai của phím sin. Tương tự, chức năng thứ hai của các phím cos và tan cho góc nhọn có côsin hoặc tang cho trước. Nhãn trên các phím này dùng một ký hiệu mà Chương 11 giải thích. Ở đây ta chỉ dùng các phím đó để đi ngược từ một tỉ số về một góc.

::: example ex:rtt-ramp (Đường dốc)
Một đường dốc cho xe lăn cao lên 0,5 m trên quãng nằm ngang dài 6 m, như trong @fig:rtt-ramp. Tìm góc dốc và chiều dài của nó.

Độ cao là cạnh đối của góc dốc $A$, và quãng nằm ngang là cạnh kề. Vậy $\tan A = \frac{0.5}{6} \approx 0.08333$. Chức năng thứ hai của phím tan cho $A \approx 4.76^\circ$. Chiều dài là $\sqrt{6^2 + 0.5^2} = \sqrt{36.25} \approx 6.02$ m. Nhiều quy chuẩn xây dựng yêu cầu độ dốc không quá 1 trên 12, và đường dốc này có đúng độ dốc đó: $\frac{0.5}{6} = \frac{1}{12}$.
:::

::: figure fig:rtt-ramp {fig=s19-rtt-ramp width=0.9}
Một đường dốc cao lên 0,5 m trên quãng nằm ngang dài 6 m. Góc $A$ của nó có $\tan A = \frac{1}{12}$, nên $A \approx 4.76^\circ$. Tỉ lệ theo phương thẳng đứng bằng tỉ lệ theo phương ngang.
:::

::: example ex:rtt-isosceles (Các góc của một tam giác cân)
Một tam giác có các cạnh 10, 10 và 12. Tìm các góc và diện tích của nó.

Đường cao kẻ từ đỉnh nằm giữa hai cạnh bằng nhau chia tam giác thành hai tam giác vuông có cạnh huyền 10 và một cạnh góc vuông 6. Góc ở đáy $A$ có cạnh kề 6, nên $\cos A = \frac{6}{10} = 0.6$ và $A \approx 53.13^\circ$. Góc ở đỉnh là $180^\circ - 2A \approx 73.74^\circ$. Chiều cao là $\sqrt{100 - 36} = 8$, nên diện tích là $\frac12 \cdot 12 \cdot 8 = 48$.
:::

## Hai lỗi hay gặp với máy tính cầm tay

::: pitfall pit:rtt-mode (Độ hay radian)
Máy tính cầm tay đo góc bằng độ hoặc bằng radian, một đơn vị của Chương 6. Ở chế độ radian, bấm phím sin rồi 70 cho khoảng 0,774, không phải 0,940. Máy tính không đưa ra cảnh báo nào. Trước mỗi phép tính, hãy kiểm tra chế độ bằng một giá trị bạn đã biết: ở chế độ độ, $\sin 30^\circ = 0.5$.
:::

::: pitfall pit:rtt-rounding (Làm tròn ở bước cuối)
Hãy giữ giá trị đầy đủ trong máy tính cho tới bước cuối cùng, và chỉ làm tròn đáp số. Trong @ex:rtt-ramp, góc làm tròn thành $4.8^\circ$ cho lại độ cao $6 \tan 4.8^\circ \approx 0.504$ m, không phải 0,5 m. Một sai số nhỏ ở một góc có thể gây ra sai số lớn ở một cạnh dài.
:::

::: check chk:rtt-solve
1. Một tam giác vuông có cạnh huyền 20 và một góc nhọn $35^\circ$. Tìm các cạnh góc vuông của nó.
2. Một tam giác vuông có hai cạnh góc vuông 7 và 9. Tìm các góc nhọn của nó.
3. Một con diều bay trên một sợi dây thẳng dài 60 m, tạo với mặt đất một góc $50^\circ$. Bàn tay cầm dây cách mặt đất 1,5 m. Con diều cao bao nhiêu?
:::
