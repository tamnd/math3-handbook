---
title: "Bất phương trình chứa giá trị tuyệt đối"
source: content/S24-precalculus/03-inequalities-and-means/02-ieq-absolute.md
source_hash: "319d1784"
translator: agent
reviewed_by: ""
---

Giá trị tuyệt đối $|u|$ là khoảng cách từ $u$ đến 0 trên trục số, và $|x - a|$ là khoảng cách giữa $x$ và $a$. Vì thế một bất phương trình như $|x - 5| < 3$ là một khẳng định về khoảng cách: $x$ cách 5 một khoảng nhỏ hơn 3. Đọc theo cách này cho ngay đáp số, $2 < x < 8$.

## Bên trong và bên ngoài

::: definition def:ieq-abs-inequality (Bất phương trình chứa giá trị tuyệt đối)
Một **bất phương trình chứa giá trị tuyệt đối** là một bất phương trình trong đó ẩn số nằm bên trong một dấu giá trị tuyệt đối, chẳng hạn $|2x - 3| \le 5$ hay $|x - 1| < |x + 3|$.
:::

Những bất phương trình đơn giản nhất so sánh một giá trị tuyệt đối với một số. Nghiệm của chúng đến từ các trường hợp của giá trị tuyệt đối.

::: proposition prop:ieq-abs-interval (Một giá trị tuyệt đối)
Cho $r > 0$ và $u$ là một số thực. Khi đó

1. $|u| < r$ đúng khi $-r < u < r$;
2. $|u| > r$ đúng khi $u < -r$ hoặc $u > r$.

Điều tương tự đúng khi thay $<$ và $>$ bằng $\le$ và $\ge$.
:::

::: proof
Nếu $u \ge 0$ thì $|u| = u$, và $|u| < r$ nghĩa là $u < r$. Vì $u \ge 0 > -r$, với những $u$ như vậy điều này giống như $-r < u < r$. Nếu $u < 0$ thì $|u| = -u$, và $|u| < r$ nghĩa là $-u < r$, tức là $u > -r$. Vì $u < 0 < r$, đây lại là $-r < u < r$. Vậy trong cả hai trường hợp, $|u| < r$ đúng khi $-r < u < r$. Khẳng định thứ hai là phủ định của khẳng định thứ nhất với $\le$: $|u| > r$ sai đúng khi $|u| \le r$, tức là khi $-r \le u \le r$.
:::

Với $u = x - a$, phần đầu nói rằng $|x - a| < r$ là khoảng mở từ $a - r$ đến $a + r$. Số $a$ là tâm của nó và $r$ là bán kính. Mọi khoảng bị chặn đều viết được theo cách này: tâm là trung điểm, và bán kính là một nửa độ dài.

::: example ex:ieq-milestone (Một câu hỏi cột mốc)
Giải $|2x - 3| \le 5$. Theo @prop:ieq-abs-interval với $u = 2x - 3$,
$$ -5 \le 2x - 3 \le 5. $$
Cộng 3 vào cả ba phần, $-2 \le 2x \le 8$, rồi chia cho 2: $-1 \le x \le 4$. Để kiểm tra hai đầu, $|2 \cdot (-1) - 3| = |-5| = 5$ và $|2 \cdot 4 - 3| = 5$.

Đáp số cũng suy ra được từ khoảng cách. Chia cho 2: $|2x - 3| = 2 \left|x - \frac{3}{2}\right|$, nên bất phương trình nói rằng $\left|x - \frac{3}{2}\right| \le \frac{5}{2}$. Các số cách $\frac{3}{2}$ không quá $\frac{5}{2}$ chạy từ $-1$ đến 4.
:::

@fig:ieq-abs-band biểu diễn cùng nghiệm đó trên một đồ thị. Đồ thị của $y = |2x - 3|$ là một hình chữ V có đỉnh tại $\left(\frac{3}{2}, 0\right)$, và nó nằm trong dải bên dưới đường thẳng $y = 5$ đúng trên đoạn từ $x = -1$ đến $x = 4$.

::: figure fig:ieq-abs-band {fig=s24-ieq-abs-band width=0.85}
Đồ thị của $y = |2x - 3|$ và đường thẳng $y = 5$. Đồ thị nằm trên hoặc dưới đường thẳng đúng khi $-1 \le x \le 4$, đoạn tô đậm trên trục $x$.
:::

::: example ex:ieq-tolerance (Một dung sai)
Một nhà máy sản xuất bu lông dài đúng 20 mm, và nó chấp nhận một bu lông nếu độ dài $L$ lệch không quá 0.05 mm. Quy định là $|L - 20| \le 0.05$, tức là $19.95 \le L \le 20.05$. Theo chiều ngược lại, một bộ điều nhiệt giữ nhiệt độ $T$ trong khoảng từ 19 đến 23 độ là giữ nó trong khoảng có tâm 21 và bán kính 2, nên $|T - 21| \le 2$.
:::

Phần thứ hai của @prop:ieq-abs-interval nói về bên ngoài. Nghiệm của $|x + 1| > 2$ là tập các số cách $-1$ hơn 2: hoặc $x + 1 < -2$, nên $x < -3$, hoặc $x + 1 > 2$, nên $x > 1$. Đáp số gồm hai phần, và không thể viết nó thành một chuỗi bất đẳng thức duy nhất.

::: pitfall pit:ieq-abs-or (Hai phần không phải là một chuỗi)
Đáp số của $|x + 1| > 2$ là “$x < -3$ hoặc $x > 1$”. Viết nó thành $-3 > x > 1$ là sai: chuỗi này nói rằng $x$ nhỏ hơn $-3$ và đồng thời lớn hơn 1, điều mà không số nào thỏa mãn. Tương tự, $|x + 1| > 2$ không trở thành $-2 > x + 1 > 2$. Hãy dùng chữ “hoặc”, hay viết hợp của hai khoảng.
:::

## Hai giá trị tuyệt đối

Khi cả hai vế đều có giá trị tuyệt đối, khoảng cách vẫn giúp được. Bất phương trình $|x - 1| < |x + 3|$ nói rằng $x$ gần 1 hơn gần $-3$. Trung điểm của 1 và $-3$ là $-1$, và các số gần 1 hơn là các số nằm bên phải nó: $x > -1$.

::: example ex:ieq-two-abs (Bình phương hai giá trị tuyệt đối)
Để chứng minh đáp số của $|x - 1| < |x + 3|$ bằng đại số, để ý rằng cả hai vế đều không âm. Theo @prop:ieq-squares, bất phương trình đúng khi
$$ (x - 1)^2 < (x + 3)^2, \qquad x^2 - 2x + 1 < x^2 + 6x + 9, \qquad -8 < 8x, $$
tức là khi $x > -1$. Đây là phương pháp [[equivalent-inequalities|bất phương trình tương đương]] từ S17: bình phương là an toàn vì cả hai vế đều là giá trị tuyệt đối.
:::

Một tổng của hai khoảng cách cần xét các trường hợp. Xét
$$ |x - 1| + |x + 3| \le 6. $$
Vế trái là khoảng cách từ $x$ đến 1 cộng với khoảng cách từ $x$ đến $-3$. Nếu $x$ nằm giữa $-3$ và 1, hai khoảng cách cộng lại bằng khoảng cách từ $-3$ đến 1, tức là 4. Nếu $x$ nằm bên ngoài, tổng lớn hơn. @fig:ieq-sum-distances vẽ đồ thị của vế trái: một đáy phẳng ở độ cao 4 giữa $-3$ và 1, và các đường thẳng có hệ số góc $\pm 2$ ở hai bên.

::: figure fig:ieq-sum-distances {fig=s24-ieq-sum-distances width=0.85}
Đồ thị của $y = |x - 1| + |x + 3|$. Giữa $-3$ và 1 giá trị là 4. Bên ngoài, nó tăng với hệ số góc 2 ở mỗi bên, và đạt 6 tại $x = -4$ và $x = 2$. Vậy $|x - 1| + |x + 3| \le 6$ đúng khi $-4 \le x \le 2$.
:::

::: example ex:ieq-sum-cases (Tổng của hai khoảng cách)
Giải $|x - 1| + |x + 3| \le 6$. Các số $-3$ và 1 chia trục số thành ba phần.

1. Với $x < -3$, cả $x - 1$ và $x + 3$ đều âm. Vế trái là $-(x - 1) - (x + 3) = -2x - 2$, và $-2x - 2 \le 6$ cho $x \ge -4$. Vậy $-4 \le x < -3$.
2. Với $-3 \le x \le 1$, vế trái là $-(x - 1) + (x + 3) = 4 \le 6$. Mọi $x$ này đều là nghiệm.
3. Với $x > 1$, vế trái là $(x - 1) + (x + 3) = 2x + 2$, và $2x + 2 \le 6$ cho $x \le 2$. Vậy $1 < x \le 2$.

Gộp lại, đáp số là $-4 \le x \le 2$, như @fig:ieq-sum-distances cho thấy. Trong mặt phẳng, các điểm có tổng khoảng cách đến hai điểm cố định bằng một hằng số tạo thành một đường elip. Chương 4 bắt đầu từ sự kiện đó.
:::

::: check chk:ieq-absolute
1. Giải $|3x + 2| < 7$, và viết đáp số dưới dạng một khoảng.
2. Viết khoảng $-4 \le x \le 10$ dưới dạng $|x - c| \le r$.
3. Giải $|x - 2| \ge 5$.
4. Giải $|x - 4| \le |x|$.
:::
