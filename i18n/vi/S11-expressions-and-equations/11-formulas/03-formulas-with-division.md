---
title: Công thức có phép chia
source: content/S11-expressions-and-equations/11-formulas/03-formulas-with-division.md
source_hash: "ce4c03a1"
translator: agent
reviewed_by: ""
---

Một chuyến đi dài $120$ km. Thời gian đi phụ thuộc vào tốc độ. Với $60$ km mỗi giờ thì mất $2$ giờ, và với $40$ km mỗi giờ thì mất $3$ giờ. @fig:for-speed-table liệt kê thêm các tốc độ khác.

::: figure fig:for-speed-table {fig=s11-for-speed-table width=0.85}
Thời gian $t$ tính bằng giờ của một chuyến đi dài $120$ km với tốc độ $v$ tính bằng km mỗi giờ. Trong mỗi cột, $v \cdot t = 120$. Với $v = 0$ thì không có thời gian nào: chiếc xe không bao giờ tới nơi.
:::

Tốc độ bằng quãng đường chia cho thời gian: $v = \frac{d}{t}$. Trong mỗi cột của bảng, $v \cdot t = 120$. Vậy thời gian bằng quãng đường chia cho tốc độ: $t = \frac{120}{v}$. Bây giờ ta làm phép đổi biến chính này bằng chữ.

::: example ex:for-time-subject (Lấy t làm biến chính của v = d/t)
Đổi biến chính của $v = \frac{d}{t}$ thành $t$. Ở đây $t > 0$ và $v > 0$.

$$
\begin{aligned} v&=\frac{d}{t}&& \text{bắt đầu}\\ vt&=d&& \text{nhân với } t\\ t&=\frac{d}{v}&& \text{chia cho } v \end{aligned}
$$

Thử lại với bảng: $d = 120$ và $v = 40$ cho $t = \frac{120}{40} = 3$. Hãy che vế phải và làm lại các bước.
:::

Chữ $t$ nằm dưới gạch phân số. Bước đầu tiên đưa nó lên: nhân hai vế với $t$. Khi đó $t$ là một thừa số, và chia cho $v$ thì nó đứng riêng một mình.

::: proposition prop:for-divide-subject (Đổi biến chính của v = d/t)
Cho $d$, $v$, $t$ là các số với $t \ne 0$ và $v \ne 0$. Khi đó $v = \frac{d}{t}$ đúng khi và chỉ khi $t = \frac{d}{v}$ đúng.
:::

::: proof
Giả sử $v = \frac{d}{t}$. Nhân hai vế với $t$: $vt = d$. Chia hai vế cho $v$, điều này được phép vì $v \ne 0$: $t = \frac{d}{v}$. Bây giờ giả sử $t = \frac{d}{v}$. Nhân hai vế với $v$: $tv = d$. Chia hai vế cho $t$, điều này được phép vì $t \ne 0$: $v = \frac{d}{t}$.
:::

::: lean prop:for-divide-subject
:::

## Một cách giúp ghi nhớ

Nhiều người học vẽ tam giác như trong @fig:for-triangle. Hãy che chữ mà bạn muốn tìm. Hai chữ còn lại cho thấy công thức: đứng cạnh nhau nghĩa là nhân, đứng trên dưới nghĩa là chia.

::: figure fig:for-triangle {fig=s11-for-triangle width=0.85}
(a) Tam giác với $d$ ở trên và $v$, $t$ ở dưới. (b) Che $d$: bạn thấy $vt$. (c) Che $v$: bạn thấy $d$ trên $t$. (d) Che $t$: bạn thấy $d$ trên $v$.
:::

Tam giác giúp bạn nhớ, nhưng nó không phải là lý do. Lý do là hai bước biến đổi trong chứng minh: nhân hai vế, chia hai vế. Tam giác chỉ dùng được cho công thức có một tích của hai chữ, như $d = vt$ hay $A = lw$. Nó không dùng được cho $F = 1.8C + 32$, vì công thức đó còn cộng thêm một số. Các bước biến đổi hai vế thì dùng được cho mọi công thức.

::: pitfall pit:for-divide-zero (Đừng chia cho một chữ có thể bằng 0)
Hãy xem lập luận sai sau: $0 \cdot 2 = 0 \cdot 5$, nên chia hai vế cho $0$, và $2 = 5$. Phép chia cho $0$ là bước sai. Khi bạn chia hai vế cho một chữ, chữ đó phải khác $0$. Từ $A = lw$ ta được $w = \frac{A}{l}$ chỉ khi $l \ne 0$. Với chuyến đi, $t = \frac{120}{v}$ không có giá trị tại $v = 0$, như cột cuối của @fig:for-speed-table cho thấy.
:::

::: pitfall pit:for-wrong-inverse (Dùng đúng phép toán ngược)
Từ $v = \frac{d}{t}$, một số người học viết $t = dv$ hoặc $t = \frac{v}{d}$. Thử với $d = 120$, $t = 2$ và $v = 60$. Khi đó $dv = 7200$ và $\frac{v}{d} = 0.5$, nhưng $t = 2$. Chỉ có $t = \frac{d}{v} = \frac{120}{60} = 2$ là qua được phép thử. Thử với các số giúp phát hiện lỗi rất nhanh.
:::

::: example ex:for-mean (Lấy b làm biến chính của công thức trung bình cộng)
Trung bình cộng của hai điểm số $a$ và $b$ là $m = \frac{a + b}{2}$. Hãy lấy $b$ làm biến chính.

$$
\begin{aligned} m&=\frac{a+b}{2}&& \text{bắt đầu}\\ 2m&=a+b&& \text{nhân với 2}\\ 2m-a&=b&& \text{trừ } a\\ b&=2m-a&& \text{đổi chiều} \end{aligned}
$$

Thử lại: nếu $a = 12$ và bạn muốn trung bình cộng là $m = 15$, bạn cần $b = 30 - 12 = 18$. Kiểm tra: $\frac{12 + 18}{2} = 15$.
:::

::: check chk:for-division
1. Lấy $d$ làm biến chính của $v = \frac{d}{t}$.
2. Một chuyến đi dài $150$ km mất $t$ giờ với tốc độ $50$ km mỗi giờ. Tìm $t$ bằng một công thức.
3. Lấy $l$ làm biến chính của $A = lw$. Với giá trị nào của $w$ thì việc này không được phép?
4. Một người bạn viết $t = \frac{v}{d}$ từ $v = \frac{d}{t}$. Hãy dùng các số để chỉ ra rằng điều đó sai.
:::
