---
title: "Cắt góc"
source: content/N20-geometric-measure-theory/11-minimizing-hypersurfaces/01-mnsr-opening.md
source_hash: "7d7db303"
translator: agent
reviewed_by: ""
---

Cho $E$ là một hình quạt trong mặt phẳng, gồm các điểm nằm giữa hai tia từ $0$ với góc $\theta$, trong đó $0 < \theta < 180°$. Có tập nào có biên ngắn hơn và chỉ khác $E$ ở gần $0$ không? Đánh dấu các điểm $a$ và $b$ trên hai tia ở khoảng cách $t$ từ $0$, rồi bỏ đi tam giác có các đỉnh $0$, $a$ và $b$. Biên mất hai đoạn thẳng có độ dài $t$ và được thêm đoạn thẳng từ $a$ tới $b$, như trong @fig:mnsr-opening. Đoạn thẳng này có độ dài $2t \sin \frac\theta2$. Vậy nhát cắt tiết kiệm độ dài
$$ s(\theta) \, t = 2t \Big( 1 - \sin \frac\theta2 \Big) > 0 . $$ {#eq:mnsr-saved}

| $\theta$ | $30°$ | $60°$ | $90°$ | $120°$ | $150°$ | $179°$ |
| --- | --- | --- | --- | --- | --- | --- |
| $s(\theta)$ | $1.48236$ | $1.00000$ | $0.58579$ | $0.26795$ | $0.06815$ | $0.00008$ |

Phần tiết kiệm là nhỏ với một góc rộng, nhưng nó không bao giờ bằng $0$. Nếu góc của $E$ lớn hơn $180°$, ta lấp góc thay vì cắt: phần bù là một hình quạt với góc $360° - \theta$. Vậy một tập có một điểm góc trên biên không có chu vi nhỏ nhất, kể cả khi ta chỉ cho phép thay đổi trong một hình tròn nhỏ.

*Một cạnh trong không gian.* Tập $E \times \mathbb{R}$ là một hình nêm. Một nhát cắt dọc theo cả cạnh làm thay đổi tập này ở rất xa. Vì vậy ta chỉ cắt một lăng trụ có độ dài $\ell$ dọc theo cạnh. Việc này tiết kiệm $\ell \, s(\theta) \, t$, và cái giá phải trả là hai tam giác ở hai đầu của lăng trụ, mỗi tam giác có diện tích $\frac12 t^2 \sin \theta$. Nhát cắt có lợi ngay khi
$$ \ell > t \, \frac{\sin \theta}{s(\theta)} . $$ {#eq:mnsr-prism}
Với $\theta = 90°$, cận này là $1.70711 \, t$. Vậy tích với một đường thẳng thừa hưởng khiếm khuyết của góc, với cái giá là hai mặt đáy.

::: example ex:mnsr-cross (Hai cách sửa một chữ thập)
Cho $E = \{ x_1 x_2 > 0 \}$. Biên của nó là một chữ thập gồm hai đường thẳng, và trong hình tròn đơn vị biên có độ dài $4$. Điểm $0$ là đỉnh của bốn hình quạt với góc $90°$. Ta có thể cắt hai góc của $E$. Khi đó biên trong hình tròn gồm các đoạn thẳng từ $(1, 0)$ tới $(0, 1)$ và từ $(-1, 0)$ tới $(0, -1)$. Hoặc ta lấp hai góc của phần bù, bằng các đoạn thẳng từ $(-1, 0)$ tới $(0, 1)$ và từ $(1, 0)$ tới $(0, -1)$. Cả hai tập đều có biên dài $2\sqrt2 = 2.82843$ trong hình tròn. Cách sửa thứ nhất tách hai phần của $E$, còn cách thứ hai nối chúng lại (@fig:mnsr-cross).
:::

::: example ex:mnsr-double-cone (Một nón kép trong không gian)
Cho $a, h > 0$, và cho $E = \{ x \in \mathbb{R}^3 : h \sqrt{x_1^2 + x_2^2} < a |x_3| \}$ là nón kép trên hai đường tròn bán kính $a$ ở các độ cao $\pm h$. Bỏ khỏi $E$ phần có $|x_3| \le h$. Biên mất mặt bên của hai nón, và được thêm hai hình tròn. Mặt bên có diện tích $2\pi a \sqrt{a^2 + h^2}$, còn hai hình tròn có diện tích $2\pi a^2$, tức là nhỏ hơn. Vậy nón kép không có chu vi nhỏ nhất, với mọi cách chọn $a$ và $h$. Với $a = h = 1$, các diện tích là $8.88577$ và $6.28319$.
:::

*Có phải mọi nón kỳ dị đều thất bại theo cách này?* Câu hỏi này quyết định một biên có chu vi nhỏ nhất trơn đến mức nào, vì ta thấy một nón ở giới hạn nếu phóng to biên tại một điểm. Ta chứng minh rằng $\mathbb{R}^2$ và $\mathbb{R}^3$ không có nón kỳ dị nào với chu vi nhỏ nhất. Ta cũng chứng minh rằng nón kỳ dị đầu tiên trong $\mathbb{R}^N$ chặn số chiều của tập kỳ dị trong mọi số chiều cao hơn. Chương 12 tìm ra số $N$.

::: figure fig:mnsr-cross {fig=n20-mnsr-cross width=0.95}
(a) Chữ thập $\{ x_1 x_2 > 0 \}$ trong hình tròn đơn vị. (b) Các góc của tập được cắt. (c) Các góc của phần bù được lấp. Biên trong hình tròn có độ dài $4$ trong (a) và $2.83$ trong (b) và (c).
:::

::: check chk:mnsr-opening
1. Với góc nào thì nhát cắt tiết kiệm một nửa độ dài $2t$?
2. Nhát cắt trong @eq:mnsr-saved dùng các khoảng cách bằng nhau trên hai tia. Thay vào đó, hãy lấy các khoảng cách $t$ và $t'$. Bất đẳng thức nào cho thấy nhát cắt vẫn tiết kiệm được một phần?
3. Vì sao ta không dùng một nhát cắt vô hạn dọc theo cạnh của hình nêm?
:::
