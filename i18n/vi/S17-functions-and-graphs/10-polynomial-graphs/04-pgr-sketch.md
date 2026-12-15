---
title: "Vẽ phác đồ thị của một đa thức"
source: content/S17-functions-and-graphs/10-polynomial-graphs/04-pgr-sketch.md
source_hash: "27fd3227"
translator: agent
reviewed_by: ""
---

Bây giờ ta gộp các sự kiện của ba mục đầu lại với nhau. Một hình vẽ phác không phải là một hình vẽ chính xác. Nó cho thấy đúng các nghiệm, đúng dáng điệu tại mỗi nghiệm, đúng các dấu và đúng hai đầu. Cùng với một vài giá trị đã tính, nó là một bức tranh trung thực về hàm số.

## Phương pháp sáu bước

Để vẽ phác đồ thị của một đa thức $p$:

1. Phân tích $p$ thành nhân tử đến mức có thể: dùng nhân tử chung, định lý về nghiệm và nhân tử và định lý về nghiệm hữu tỉ (@thm:rrt-rational-root).
2. Liệt kê các nghiệm thực cùng với bội của chúng.
3. Tính tung độ giao điểm với trục $y$, tức là $p(0)$.
4. Tìm dáng điệu ở hai đầu từ hạng tử cao nhất (@thm:pgr-ends).
5. Lập bảng xét dấu (@thm:pgr-sign-between).
6. Tính thêm vài giá trị, chẳng hạn một giá trị trong mỗi khoảng giữa hai nghiệm. Sau đó vẽ một đường cong trơn qua các điểm, phù hợp với các dấu, cắt trục tại các nghiệm có bội lẻ và tiếp xúc với trục tại các nghiệm có bội chẵn.

Đồ thị của một đa thức không có bước nhảy và không có góc nhọn. Nó là một đường cong trơn liền một nét từ đầu trái đến đầu phải. Những sự kiện này đến từ N1. Ta dùng chúng để vẽ, nhưng mọi khẳng định ta chứng minh đều đến từ đại số.

::: example ex:pgr-sketch-cubic (Một đa thức bậc ba có nghiệm kép)
Vẽ phác đồ thị của $p(x) = x^3 - 3x + 2$.

1. Các nghiệm hữu tỉ khả dĩ là $\pm 1$ và $\pm 2$. Ở đây $p(1) = 0$. Sơ đồ Horner cho $p(x) = (x - 1)(x^2 + x - 2) = (x - 1)^2 (x + 2)$.
2. Các nghiệm là 1, nghiệm kép, và $-2$, nghiệm đơn.
3. $p(0) = 2$.
4. Hạng tử cao nhất là $x^3$: đầu trái hướng xuống, đầu phải hướng lên.
5. Các dấu: $+$ trên $(1, \infty)$, $+$ trên $(-2, 1)$, $-$ trên $(-\infty, -2)$.
6. $p(-1) = -1 + 3 + 2 = 4$, $p(2) = 4$ và $p(-3) = -16$.

Đồ thị đi lên từ phía dưới bên trái, cắt trục tại $-2$, đi lên tới một đỉnh, đi xuống tiếp xúc với trục tại 1, rồi lại đi lên. @fig:pgr-cubic cho thấy đồ thị này.
:::

::: figure fig:pgr-cubic {fig=s17-pgr-cubic width=0.6}
Đồ thị của $y = x^3 - 3x + 2 = (x - 1)^2 (x + 2)$. Nó cắt trục $x$ tại $-2$, tiếp xúc với trục tại 1, và có một đỉnh tại $(-1, 4)$. Đường chấm chấm $y = 4$ tiếp xúc với đồ thị tại $(-1, 4)$ và gặp lại đồ thị tại $(2, 4)$.
:::

## Đỉnh và đáy từ nghiệm kép

Đỉnh của đồ thị bậc ba trong @ex:pgr-sketch-cubic nằm chính xác ở đâu? Giá trị tại $-1$ là 4. Hãy nhìn đường thẳng nằm ngang $y = 4$:
$$ p(x) - 4 = x^3 - 3x - 2 = (x + 1)^2 (x - 2). $$
Số $-1$ là một nghiệm kép của $p(x) - 4$. Với $x < 2$ nhân tử $x - 2$ âm và $(x + 1)^2 \ge 0$, nên $p(x) - 4 \le 0$. Vậy $p(x) \le 4$ với mọi $x < 2$, và dấu bằng chỉ xảy ra tại $x = -1$. Điểm $(-1, 4)$ là điểm cao nhất của đồ thị ở bên trái $x = 2$. Đường thẳng $y = 4$ tiếp xúc với đồ thị tại đó, như trong @fig:pgr-cubic.

::: proposition prop:pgr-level-touch (Một nghiệm kép của p trừ c)
Cho $c$ là một số, và cho $a$ là một nghiệm có bội chẵn của $p(x) - c$. Khi đó gần $a$ đồ thị của $p$ nằm về một phía của đường thẳng $y = c$ và tiếp xúc với nó tại $(a, c)$. Nếu bội là lẻ, đồ thị cắt đường thẳng $y = c$ tại $(a, c)$.
:::

::: proof
Áp dụng @thm:pgr-cross-touch cho đa thức $p(x) - c$. Các giá trị của nó dương ở nơi đồ thị của $p$ nằm trên đường thẳng $y = c$, và âm ở nơi đồ thị nằm dưới.
:::

Như vậy một đỉnh hay một đáy thể hiện ra thành một nghiệm kép của $p(x) - c$, trong đó $c$ là giá trị tại đỉnh hay đáy đó. Để tìm $c$ trong trường hợp tổng quát ta cần đạo hàm của N1. Nhưng khi đồ thị cho ta một dự đoán tốt về $c$, đại số có thể xác nhận nó, như ở trên.

## Đa thức chẵn và đa thức lẻ

Tính đối xứng giảm một nửa công việc. Một đa thức chẵn có đồ thị đối xứng qua trục $y$, và một đa thức lẻ có đồ thị đối xứng qua gốc tọa độ (@prop:eo-polynomial).

::: example ex:pgr-sketch-quartic (Một đa thức bậc bốn chẵn)
Vẽ phác đồ thị của $p(x) = x^4 - 5x^2 + 4$.

Đa thức này chẵn. Đặt $u = x^2$: $u^2 - 5u + 4 = (u - 1)(u - 4)$. Vậy
$$ p(x) = (x^2 - 1)(x^2 - 4) = (x + 2)(x + 1)(x - 1)(x - 2). $$
Có bốn nghiệm đơn, $\pm 1$ và $\pm 2$. Tung độ gốc là $p(0) = 4$. Hạng tử cao nhất $x^4$ làm cả hai đầu hướng lên. Các dấu từ phải sang: $+$ trên $(2, \infty)$, $-$ trên $(1, 2)$, $+$ trên $(-1, 1)$, $-$ trên $(-2, -1)$, $+$ trên $(-\infty, -2)$.

Để tìm các đáy, ta hoàn thành bình phương theo $u$: $p = \left(x^2 - \frac52\right)^2 - \frac94$. Vậy $p(x) \ge -\frac94$, và dấu bằng xảy ra khi và chỉ khi $x^2 = \frac52$, tức là $x = \pm \sqrt{2.5} \approx \pm 1.58$. Đồ thị trong @fig:pgr-quartic có hình chữ W.
:::

::: figure fig:pgr-quartic {fig=s17-pgr-quartic width=0.6}
Đồ thị của $y = x^4 - 5x^2 + 4$, đối xứng qua trục $y$. Nó cắt trục $x$ tại $\pm 1$ và $\pm 2$, đi qua điểm $(0, 4)$ trên trục tung, và có các điểm thấp nhất tại $x = \pm\sqrt{2.5}$, ở đó $y = -\frac94$.
:::

::: example ex:pgr-sketch-negative (Hệ số cao nhất âm)
Vẽ phác đồ thị của $p(x) = -x^3 + 3x^2 - 4$.

Các nghiệm khả dĩ là $\pm 1$, $\pm 2$ và $\pm 4$. Ở đây $p(-1) = 1 + 3 - 4 = 0$. Chia cho $x + 1$ ta được $p(x) = (x + 1)(-x^2 + 4x - 4) = -(x + 1)(x - 2)^2$. Các nghiệm là $-1$, nghiệm đơn, và 2, nghiệm kép. Tung độ gốc là $-4$. Hạng tử cao nhất $-x^3$ cho: đầu trái hướng lên, đầu phải hướng xuống. Các dấu: $-$ trên $(2, \infty)$, $-$ trên $(-1, 2)$, $+$ trên $(-\infty, -1)$. Đồ thị cắt trục tại $-1$, đi xuống dưới trục, quay lên tiếp xúc với trục tại 2 từ phía dưới, rồi lại đi xuống. Vì 2 là một nghiệm kép của $p(x) - 0$, điểm $(2, 0)$ là một đỉnh theo @prop:pgr-level-touch.
:::

## Đồ thị đổi chiều bao nhiêu lần?

Một đường thẳng nằm ngang gặp đồ thị của một đa thức bậc $n$ không quá $n$ lần (@cor:rft-horizontal). Điều này hạn chế các chỗ uốn lượn. Một đồ thị bậc ba không thể trông giống chữ W: một chữ W cắt một đường thẳng nằm ngang nào đó bốn lần. Trong N1, đạo hàm cho thấy đồ thị bậc $n$ đổi chiều không quá $n - 1$ lần. Để vẽ phác, cận về số giao điểm là đủ để loại bỏ phần lớn các hình vẽ sai.

::: pitfall pit:pgr-midpoint (Đỉnh không nằm ở chính giữa)
Người ta dễ đặt một đỉnh hay một đáy ở chính giữa hai nghiệm. Với $x^3 - 3x + 2$ các nghiệm là $-2$ và 1, và điểm chính giữa là $-0.5$. Nhưng $p(-0.5) = 3.375$, trong khi đỉnh là $p(-1) = 4$. Hãy dùng các giá trị đã tính, hoặc phương pháp nghiệm kép, chứ đừng dùng điểm chính giữa. Với một tam thức bậc hai, điểm chính giữa là đúng, nhờ tính đối xứng của parabol. Với các bậc cao hơn, nó thường sai.
:::

::: check chk:pgr-sketch
1. Vẽ phác đồ thị của $x^3 - x^2 - 4x + 4$. Hãy phân tích nó thành nhân tử trước.
2. Vẽ phác đồ thị của $x^2 (x - 3)$, và chứng minh rằng $(2, -4)$ là điểm thấp nhất của đồ thị với $x > 0$. Gợi ý: phân tích $x^2 (x - 3) + 4$ thành nhân tử.
3. Giải thích vì sao đồ thị của một đa thức bậc 4 không thể cắt trục $x$ đúng ba lần và đồng thời có một nghiệm thứ tư tại đó nó tiếp xúc với trục.
:::
