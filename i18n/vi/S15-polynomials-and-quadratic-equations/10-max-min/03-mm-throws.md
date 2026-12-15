---
title: "Quả bóng lên cao bao nhiêu?"
source: content/S15-polynomials-and-quadratic-equations/10-max-min/03-mm-throws.md
source_hash: "30896693"
translator: agent
reviewed_by: ""
---

Một quả bóng được ném thẳng lên chậm dần, dừng lại trong một khoảnh khắc ở điểm cao nhất, rồi rơi trở lại. Ở gần mặt đất của Trái Đất, độ cao của nó sau $t$ giây xấp xỉ bằng
$$ h(t) = h_0 + vt - 5t^2 \ \text{mét}. $$
Ở đây $h_0$ là độ cao, tính bằng mét, tại đó quả bóng rời tay, và $v$ là vận tốc hướng lên của nó tại thời điểm đó, tính bằng mét trên giây. Số $5$ là một nửa gia tốc của một vật rơi, khoảng $10\ \text{m}/\text{s}^2$, và mô hình này không tính đến không khí. Chương 9 đã gặp cùng mô hình này với vòi phun nước.

## Điểm cao nhất

::: proposition prop:mm-throw (Điểm cao nhất của một cú ném)
Cho $v > 0$, và cho $h(t) = h_0 + vt - 5t^2$.

1. Độ cao lớn nhất là $h_0 + \frac{v^2}{20}$, tại thời điểm $t = \frac{v}{10}$.
2. Với mọi $s$, độ cao tại các thời điểm $\frac{v}{10} - s$ và $\frac{v}{10} + s$ bằng nhau.
:::

::: proof
Ở đây $a = -5 < 0$, và đỉnh nằm tại $t = -\frac{v}{2 \cdot (-5)} = \frac{v}{10}$. Theo @thm:mm-quadratic-extreme độ cao lớn nhất là
$$ h\left(\frac{v}{10}\right) = h_0 + \frac{v^2}{10} - \frac{5v^2}{100} = h_0 + \frac{v^2}{20}. $$
Với phần 2, viết $h$ ở dạng đỉnh: $h(t) = -5\left(t - \frac{v}{10}\right)^2 + h_0 + \frac{v^2}{20}$. Tại $t = \frac{v}{10} \pm s$ bình phương bằng $s^2$ với cả hai dấu, nên hai độ cao bằng nhau.
:::

Phần 2 nói rằng quả bóng cần cùng một khoảng thời gian để đi lên từ một độ cao tới điểm cao nhất và để rơi từ điểm cao nhất trở lại độ cao đó.

::: example ex:mm-throw
Một quả bóng rời tay ở độ cao 1.5 m với vận tốc 20 m/s hướng lên. Khi đó $h(t) = 1.5 + 20t - 5t^2$ (@fig:mm-ball).

Điểm cao nhất: $t = \frac{20}{10} = 2$ s, và $h = 1.5 + \frac{400}{20} = 21.5$ m.

Trở lại độ cao của bàn tay: theo phần 2, tại $t = 4$ s, vì $0$ là 2 s trước điểm cao nhất.

Chạm đất: $1.5 + 20t - 5t^2 = 0$, tức là $5t^2 - 20t - 1.5 = 0$. Dạng đỉnh cho $5(t - 2)^2 = 21.5$, nên $(t - 2)^2 = 4.3$. Thời điểm này ở sau cú ném, nên $t = 2 + \sqrt{4.3} \approx 4.07$ s.
:::

::: figure fig:mm-ball {fig=s15-mm-ball width=0.8}
Độ cao $h = 1.5 + 20t - 5t^2$ của quả bóng theo thời gian. Điểm cao nhất là $(2, 21.5)$. Quả bóng ở độ cao của bàn tay, 1.5 m, tại $t = 0$ và $t = 4$, và chạm đất gần $t = 4.07$ s.
:::

::: pitfall pit:mm-graph-not-path
@fig:mm-ball không phải là hình vẽ đường đi của quả bóng. Quả bóng chuyển động thẳng lên và xuống trên một đường thẳng đứng. Parabol là đồ thị của độ cao theo thời gian.
:::

## Vận tốc và độ cao

Độ cao lớn nhất so với bàn tay là $\frac{v^2}{20}$. Nó tăng theo bình phương của vận tốc.

::: example ex:mm-speed
(a) Quả bóng phải rời tay với vận tốc bao nhiêu để lên cao 5 m so với bàn tay? Ta cần $\frac{v^2}{20} = 5$, nên $v^2 = 100$ và $v = 10$ m/s.

(b) Với vận tốc gấp đôi, 20 m/s, quả bóng lên cao $\frac{400}{20} = 20$ m so với bàn tay. Vận tốc gấp đôi cho độ cao gấp bốn lần.
:::

::: example ex:mm-time-above
Quả bóng của @ex:mm-throw ở cao hơn 16.5 m trong bao lâu?

Giải $1.5 + 20t - 5t^2 = 16.5$: $5t^2 - 20t + 15 = 0$, tức là $t^2 - 4t + 3 = 0$, với các nghiệm $1$ và $3$. Giữa hai thời điểm này quả bóng ở cao hơn 16.5 m, vì parabol quay xuống dưới. Vậy nó ở cao hơn trong $3 - 1 = 2$ s. Hai thời điểm đối xứng qua điểm cao nhất, $t = 2$, đúng như phần 2 của @prop:mm-throw nói.
:::

::: pitfall pit:mm-negative-time
Phương trình $h(t) = 0$ trong @ex:mm-throw còn có nghiệm $2 - \sqrt{4.3} \approx -0.07$. Đây không phải là một thời điểm của chuyến bay, vì chuyến bay bắt đầu tại $t = 0$. Luôn kiểm tra các giá trị cho phép.
:::

::: check chk:mm-throws
1. Một hòn đá được ném lên từ mặt đất với vận tốc 15 m/s. Tìm độ cao lớn nhất của nó và thời điểm nó chạm đất.
2. Một quả bóng có độ cao lớn nhất là 45 m so với bàn tay. Nó đã rời tay với vận tốc bao nhiêu?
3. Quả bóng của @ex:mm-throw ở độ cao 16.5 m tại $t = 1$. Khi nào nó lại ở độ cao này, mà không cần tính toán?
:::
