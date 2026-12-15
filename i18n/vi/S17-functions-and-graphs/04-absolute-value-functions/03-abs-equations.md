---
title: "Phương trình và bất phương trình chứa giá trị tuyệt đối"
source: content/S17-functions-and-graphs/04-absolute-value-functions/03-abs-equations.md
source_hash: "d6a3c0a3"
translator: agent
reviewed_by: ""
---

Một phương trình chứa giá trị tuyệt đối che giấu nhiều phương trình không có dấu giá trị tuyệt đối. Trong mục này ta tìm chúng theo hai cách: bằng hình ảnh của một khoảng cách, và bằng cách xét các trường hợp. Mỗi cách có chỗ dùng riêng, và cách xét các trường hợp cần một bước kiểm tra ở cuối.

## Một giá trị tuyệt đối và một số

Các phương trình và bất phương trình đơn giản nhất so sánh $|u|$ với một số $c$. Ở đây $u$ đại diện cho một biểu thức bất kỳ, chẳng hạn $2x - 5$.

::: proposition prop:abs-basic (Một giá trị tuyệt đối)
Cho $u$ là một số thực và cho $c > 0$.

1. $|u| = c$ khi và chỉ khi $u = c$ hoặc $u = -c$.
2. $|u| < c$ khi và chỉ khi $-c < u < c$.
3. $|u| > c$ khi và chỉ khi $u < -c$ hoặc $u > c$.

Ngoài ra $|u| = 0$ khi và chỉ khi $u = 0$, và $|u| = c$ vô nghiệm khi $c < 0$.
:::

::: proof
Ta dùng @prop:abs-cases. Nếu $u \ge 0$ thì $|u| = u$. Các mệnh đề trở thành $u = c$, $u < c$ và $u > c$, và chúng khớp với các vế phải khi $u \ge 0$, vì $-c < 0 \le u$. Nếu $u < 0$ thì $|u| = -u$. Các mệnh đề trở thành $-u = c$, $-u < c$ và $-u > c$, tức là $u = -c$, $u > -c$ và $u < -c$ theo @prop:ine-moves. Chúng khớp với các vế phải khi $u < 0$, vì $u < 0 < c$. Hai khẳng định cuối suy ra từ $|u| \ge 0$ và từ @prop:opp-abs-rules.
:::

Hình ảnh ở đây là một khoảng cách đến 0. Các số có $|u| < 2$ là các số cách 0 chưa đến 2 đơn vị, tức là khoảng $(-2, 2)$. Các số có $|u| > 2$ nằm bên ngoài khoảng đóng $[-2, 2]$. Với $\le$ và $\ge$ thay cho $<$ và $>$, các đầu mút được thêm vào các tập đó.

::: example ex:abs-solve-eq (Một phương trình)
Giải $|2x - 5| = 3$.

Theo @prop:abs-basic, $2x - 5 = 3$ hoặc $2x - 5 = -3$. Vậy $x = 4$ hoặc $x = 1$. Kiểm tra: $|8 - 5| = 3$ và $|2 - 5| = 3$.

Bằng khoảng cách: $|2x - 5| = 2\left|x - \frac52\right|$ theo @prop:abs-product. Phương trình nói rằng $x$ cách $\frac52$ đúng $\frac32$ đơn vị. Điều này cho cùng hai số đó.
:::

::: example ex:abs-solve-ineq (Hai bất phương trình)
(a) Giải $|x - 1| < 2$. Các số $x$ cách 1 chưa đến 2 đơn vị tạo thành khoảng mở $(-1, 3)$. Theo @prop:abs-basic: $-2 < x - 1 < 2$, nên $-1 < x < 3$.

(b) Giải $|3 - 2x| \ge 5$. Theo @prop:abs-basic với $\ge$, $3 - 2x \le -5$ hoặc $3 - 2x \ge 5$. Bất phương trình thứ nhất cho $-2x \le -8$, nên $x \ge 4$. Bất phương trình thứ hai cho $-2x \ge 2$, nên $x \le -1$. Tập nghiệm gồm mọi $x$ với $x \le -1$ hoặc $x \ge 4$. Thử lại: $x = 0$ cho $|3| = 3 < 5$, nên 0 không phải là một nghiệm, đúng như đáp số nói.
:::

## Hai giá trị tuyệt đối

::: proposition prop:abs-equal (Hai giá trị tuyệt đối bằng nhau)
Với mọi số thực $u$ và $v$, $|u| = |v|$ khi và chỉ khi $u = v$ hoặc $u = -v$.
:::

::: proof
Cả hai vế đều dương hoặc bằng 0. Như ở bước cuối của chứng minh @thm:abs-triangle, $|u| = |v|$ đúng khi và chỉ khi $|u|^2 = |v|^2$, tức là khi $u^2 = v^2$. Điều này có nghĩa là $(u - v)(u + v) = 0$, nên $u = v$ hoặc $u = -v$.
:::

::: example ex:abs-midpoint (Điểm ở chính giữa)
Giải $|x - 1| = |x + 3|$.

Theo @prop:abs-equal, $x - 1 = x + 3$ hoặc $x - 1 = -(x + 3)$. Phương trình thứ nhất cho $-1 = 3$, sai với mọi $x$. Phương trình thứ hai cho $2x = -2$, nên $x = -1$. Bằng khoảng cách: $x$ cách 1 xa bằng cách $-3$, nên $x$ là trung điểm $\frac{1 + (-3)}{2} = -1$.
:::

## Các trường hợp và bước kiểm tra

Khi vế kia không phải là một số, ta chia trục số thành các trường hợp. Trong mỗi trường hợp ta bỏ dấu giá trị tuyệt đối bằng @prop:abs-cases. Một nghiệm của một trường hợp chỉ được tính khi nó nằm trong phạm vi của trường hợp đó.

::: example ex:abs-cases-eq (Một chữ V và một đường thẳng)
Giải $|x - 2| = 2x - 1$.

Trường hợp $x \ge 2$: phương trình là $x - 2 = 2x - 1$, nên $x = -1$. Nhưng $-1$ không nằm trong phạm vi $x \ge 2$ của trường hợp này. Ta loại nó.

Trường hợp $x < 2$: phương trình là $2 - x = 2x - 1$, nên $x = 1$. Số này nằm trong phạm vi $x < 2$.

Vậy nghiệm duy nhất là $x = 1$. Kiểm tra: $|1 - 2| = 1$ và $2 \cdot 1 - 1 = 1$. @fig:abs-meet cho thấy vì sao chỉ có một nghiệm: đường thẳng $y = 2x - 1$ cắt chữ V của $y = |x - 2|$ một lần. Số bị loại $-1$ là chỗ đường thẳng cắt phần kéo dài nét chấm của nửa bên phải chữ V.
:::

::: figure fig:abs-meet {fig=s17-abs-meet width=0.65}
Chữ V của $y = |x - 2|$ (nét liền), đường thẳng $y = 2x - 1$ (nét đứt) và điểm chung của chúng $(1, 1)$. Đường thẳng nét chấm $y = x - 2$ cắt đường nét đứt tại $(-1, -3)$, một điểm không nằm trên chữ V.
:::

## Tổng các giá trị tuyệt đối

Với hai giá trị tuyệt đối, trục số bị chia thành ba phần tại hai nghiệm của các biểu thức bên trong dấu giá trị tuyệt đối. Ta gọi các nghiệm này là các điểm chia.

::: example ex:abs-sum-eq (Tổng của hai khoảng cách)
Giải $|x - 1| + |x + 2| = 5$.

Các điểm chia là 1 và $-2$. Ta bỏ dấu giá trị tuyệt đối trên từng phần bằng @prop:abs-cases.

Với $x \ge 1$: $(x - 1) + (x + 2) = 2x + 1$. Phương trình $2x + 1 = 5$ cho $x = 2$, nằm trong phạm vi.

Với $-2 \le x < 1$: $(1 - x) + (x + 2) = 3$. Phương trình $3 = 5$ vô nghiệm.

Với $x < -2$: $(1 - x) + (-x - 2) = -2x - 1$. Phương trình $-2x - 1 = 5$ cho $x = -3$, nằm trong phạm vi.

Vậy $x = 2$ hoặc $x = -3$. Hình ảnh khoảng cách cũng cho kết quả như vậy. Vế trái là tổng các khoảng cách từ $x$ đến 1 và đến $-2$. Với $x$ nằm giữa $-2$ và 1, tổng này là độ dài 3 của đoạn thẳng. Ở bên ngoài, nó tăng thêm 2 với mỗi bước dài 1 ra xa đoạn thẳng. @fig:abs-sum cho thấy đồ thị với phần đáy nằm ngang của nó.
:::

::: figure fig:abs-sum {fig=s17-abs-sum width=0.65}
Đồ thị của $y = |x - 1| + |x + 2|$: hệ số góc là $-2$ với $x < -2$, 0 trên $[-2, 1]$ và 2 với $x > 1$. Đường thẳng $y = 5$ cắt nó tại $x = -3$ và $x = 2$.
:::

::: pitfall pit:abs-forget-check (Giữ lại nghiệm của trường hợp sai)
Trong @ex:abs-cases-eq, trường hợp $x \ge 2$ cho $x = -1$. Phần đại số của trường hợp đó đúng, nhưng $-1$ không thỏa mãn điều kiện của trường hợp, và $|-1 - 2| = 3 \ne -3$. Mỗi trường hợp là một cặp: một phương trình và một phạm vi. Chỉ giữ lại một nghiệm khi nó thỏa mãn cả hai.
:::

::: check chk:abs-equations
1. Giải $|3x + 1| = 8$ và $|3x + 1| = -8$.
2. Giải $|2x - 3| \le 7$ và $|x + 4| > 1$. Viết các đáp số dưới dạng khoảng.
3. Giải $|2x - 1| = |x + 5|$.
4. Giải $|x + 1| = 3x - 5$ bằng cách xét các trường hợp, và kiểm tra đáp số của bạn.
:::
