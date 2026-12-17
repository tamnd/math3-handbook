---
title: "Giải tam giác bất kỳ"
source: content/S19-trigonometry/04-sine-cosine-laws/04-law-solving.md
source_hash: "24bbf0bf"
translator: agent
reviewed_by: ""
---

Giải một tam giác là tìm ba cạnh và ba góc của nó từ các yếu tố mà ta biết. Chương 1 đã giải tam giác vuông. Giờ đây ta có thể giải mọi tam giác. Các trường hợp bằng nhau của S16 cho ta biết ba yếu tố nào xác định một tam giác, và hai định lý tính các yếu tố còn lại.

## Bốn trường hợp

| Các yếu tố đã biết | Trường hợp của S16 | Bước đầu tiên | Sau đó |
| --- | --- | --- | --- |
| ba cạnh (c.c.c) | @thm:cgr-sss | định lý côsin cho một góc | định lý côsin cho góc thứ hai |
| hai cạnh và góc xen giữa (c.g.c) | @def:cgr-axiom-sas | định lý côsin cho cạnh thứ ba | định lý côsin cho góc thứ hai |
| hai góc và một cạnh (g.c.g hoặc g.g.c) | @thm:cgr-asa, @thm:pll-aas | tổng các góc cho góc thứ ba | định lý sin cho hai cạnh |
| hai cạnh và một góc đối diện với một trong hai cạnh đó (c.c.g) | không có | định lý sin cho góc thứ hai | không, một hoặc hai tam giác |

Trong mọi trường hợp, góc thứ ba được tính từ tổng các góc $A + B + C = 180^\circ$. Khi có thể, hãy dùng các số đã cho, không dùng các kết quả đã làm tròn. Khi đó sai số không tăng lên từ bước này sang bước khác.

Định lý sin cho một góc qua sin của nó, và @pit:law-one-sine áp dụng được: góc đó có thể nhọn hoặc tù. Định lý côsin cho một góc qua côsin của nó, và điều này xác định góc (@prop:law-cosine-fixes). Vì vậy trong các trường hợp c.c.c và c.g.c, hãy dùng định lý côsin để tìm góc. Nếu bạn dùng định lý sin ở đó, chỉ dùng nó cho một góc đối diện với một cạnh không phải là cạnh dài nhất. Góc như vậy là góc nhọn, vì một tam giác có nhiều nhất một góc không nhọn (@cor:pll-one-obtuse) và góc đó đối diện với cạnh dài nhất (@thm:iso-larger-side).

::: example ex:law-sas (Hai cạnh và góc xen giữa)
Giải tam giác có $b = 8$, $c = 5$ và $A = 110^\circ$.

Theo định lý côsin, $a^2 = 64 + 25 - 80 \cos 110^\circ \approx 89 + 27.36 = 116.36$, nên $a \approx 10.79$. Cạnh $c = 5$ không phải là cạnh dài nhất, nên $C$ nhọn, và định lý sin cho $\sin C = \frac{5 \sin 110^\circ}{10.79} \approx 0.4355$, nên $C \approx 25.82^\circ$. Khi đó $B \approx 180^\circ - 110^\circ - 25.82^\circ = 44.18^\circ$.
:::

## Hai cạnh và một góc đối diện với một trong hai cạnh đó

Không có trường hợp bằng nhau c.c.g, và lý do nằm trong @fig:law-ssa. Cho góc $A$ và các cạnh $b = CA$ và $a = CB$. Vẽ góc $A$ và đánh dấu $C$ trên một cạnh của góc, cách $A$ một khoảng $b$. Điểm $B$ nằm trên cạnh kia của góc và cách $C$ một khoảng $a$. Vậy $B$ nằm trên đường tròn tâm $C$ bán kính $a$. Đường tròn này có thể cắt cạnh của góc tại hai điểm, tại một điểm hoặc không cắt.

::: figure fig:law-ssa {fig=s19-law-ssa width=0.9}
Góc $A = 30^\circ$ với $b = CA = 10$ và $a = 6$. Đường cao hạ từ $C$ bằng 5. Đường tròn tâm $C$ bán kính 6 cắt cạnh kia của góc tại $B_1$ và tại $B_2$, nên có hai tam giác có các yếu tố này.
:::

::: proposition prop:law-ssa (Trường hợp không xác định duy nhất)
Cho góc $A$ và các cạnh $a$ và $b$, và đặt $h = b \sin A$.

1. Nếu $A$ nhọn: không có tam giác nào khi $a < h$, có một tam giác vuông khi $a = h$, có hai tam giác khi $h < a < b$, và có một tam giác khi $a \ge b$.
2. Nếu $A$ vuông hoặc tù: có một tam giác khi $a > b$, và không có tam giác nào khi $a \le b$.
:::

::: proof
Cho cạnh thứ hai của góc là tia đi từ $A$ dọc theo chiều dương của trục $x$, với $A$ tại gốc tọa độ. Khi đó $C = (b \cos A, b \sin A) = (p, h)$ với $p = b \cos A$, như trong chứng minh của @thm:law-cosines. Một điểm $B = (x, 0)$ có $CB = a$ khi $(x - p)^2 + h^2 = a^2$. Tam giác tồn tại khi $x > 0$, vì $B$ phải nằm trên tia và khác $A$.

Nếu $a < h$, phương trình vô nghiệm. Nếu $a = h$, nó có một nghiệm $x = p$, và góc tại $B$ là góc vuông. Nếu $a > h$, nó có hai nghiệm $x = p \pm k$ với $k = \sqrt{a^2 - h^2}$. Nghiệm lớn hơn dương khi $p + k > 0$, và nghiệm nhỏ hơn dương khi $p - k > 0$.

Cho $A$ nhọn, nên $p > 0$, và cho $a > h$. Khi đó $p + k > 0$, nên có ít nhất một tam giác. Hơn nữa, $p - k > 0$ có nghĩa là $k < p$, tức là $a^2 - h^2 < p^2$, hay $a^2 < p^2 + h^2 = b^2$. Vậy nghiệm thứ hai cho một tam giác thứ hai đúng khi $a < b$.

Cho $A$ vuông hoặc tù, nên $p \le 0$. Khi đó $p - k < 0$, và $p + k > 0$ có nghĩa là $k > -p \ge 0$, tức là $a^2 - h^2 > p^2$, hay $a > b$.
:::

Tên gọi **trường hợp không xác định duy nhất** cho c.c.g xuất phát từ hai tam giác này. Trong trường hợp có hai tam giác, các góc tại $B_1$ và $B_2$ bù nhau: tam giác $CB_1B_2$ cân, nên các góc ở đáy của nó bằng nhau, và góc $AB_1C$ bù với một trong hai góc đó. Đây là cặp góc có cùng một giá trị sin ở Mục 1.

::: example ex:law-two (Hai tam giác)
Giải tam giác có $A = 30^\circ$, $b = 10$ và $a = 6$ (@fig:law-ssa).

Ở đây $h = 10 \sin 30^\circ = 5$, và $5 < 6 < 10$, nên có hai tam giác. Theo định lý sin, $\sin B = \frac{10 \sin 30^\circ}{6} = \frac56$. Vậy $B \approx 56.44^\circ$ hoặc $B \approx 123.56^\circ$.

Trong tam giác thứ nhất, $C \approx 180^\circ - 30^\circ - 56.44^\circ = 93.56^\circ$, và $c = \frac{6 \sin 93.56^\circ}{\sin 30^\circ} \approx 11.98$. Trong tam giác thứ hai, $C \approx 26.44^\circ$, và $c \approx 5.34$.
:::

::: example ex:law-one (Chỉ một tam giác)
Giải tam giác có $A = 30^\circ$, $b = 10$ và $a = 12$.

Bây giờ $a \ge b$, nên có một tam giác. Định lý sin cho $\sin B = \frac{10 \cdot \frac12}{12} = \frac{5}{12}$, nên $B \approx 24.62^\circ$ hoặc $B \approx 155.38^\circ$. Giá trị thứ hai không thể xảy ra, vì $30^\circ + 155.38^\circ > 180^\circ$. Vậy $B \approx 24.62^\circ$, $C \approx 125.38^\circ$ và $c = \frac{12 \sin 125.38^\circ}{\sin 30^\circ} \approx 19.57$.
:::

::: pitfall pit:law-ssa-calculator (Máy tính chỉ cho một góc)
Trong trường hợp c.c.g, máy tính cầm tay chỉ cho góc nhọn $B$. Luôn kiểm tra cả góc tù $180^\circ - B$: nó cho một tam giác thứ hai khi $A + (180^\circ - B) < 180^\circ$, tức là khi $B > A$. Nếu $\sin B > 1$ thì không có tam giác nào cả.
:::

::: check chk:law-solving
1. Có bao nhiêu tam giác có $A = 50^\circ$, $b = 10$ và $a = 8$? Còn với $a = 7$ thì sao?
2. Giải tam giác có $a = 7$, $b = 8$ và $c = 9$.
3. Giải tam giác có $A = 120^\circ$, $a = 14$ và $b = 10$.
:::
