---
title: "Giá bán tốt nhất"
source: content/S15-polynomials-and-quadratic-equations/10-max-min/04-mm-best-price.md
source_hash: "e70a059e"
translator: agent
reviewed_by: ""
---

Một câu lạc bộ của trường bán những cốc nước ép tại một hội chợ. Giá cao mang lại nhiều tiền cho mỗi cốc, nhưng ít người mua. Giá thấp mang lại nhiều người mua, nhưng ít tiền cho mỗi cốc. Ở đâu đó ở giữa là giá bán tốt nhất. Ta tính tiền bằng xu.

## Doanh thu

Từ những hội chợ trước, câu lạc bộ biết rằng: với giá $p$ xu một cốc, họ bán được khoảng $100 - 2p$ cốc, với $0 \le p \le 50$. Số tiền thu về là doanh thu, bằng giá nhân với số cốc bán được:
$$ R(p) = p(100 - 2p). $$

::: example ex:mm-revenue
Tìm giá cho doanh thu lớn nhất.

Các nghiệm của $R$ là $0$ và $50$, nên theo @prop:par-factored-axis đỉnh nằm tại $p = 25$. Ở đây $a = -2 < 0$, nên $R(25) = 25 \cdot 50 = 1250$ xu là doanh thu lớn nhất (@fig:mm-revenue, hình (a)). Với giá này câu lạc bộ bán được 50 cốc.
:::

::: figure fig:mm-revenue {fig=s15-mm-revenue width=1}
(a) Doanh thu $R(p) = p(100 - 2p)$, với điểm cao nhất $(25, 1250)$. (b) Lợi nhuận $(p - 10)(100 - 2p)$, với điểm cao nhất $(30, 800)$. Chi phí nước ép đẩy giá bán tốt nhất lên.
:::

## Lợi nhuận

Nước ép tốn của câu lạc bộ 10 xu một cốc. Lợi nhuận là doanh thu trừ chi phí:
$$ G(p) = p(100 - 2p) - 10(100 - 2p) = (p - 10)(100 - 2p). $$

::: example ex:mm-profit
Tìm giá cho lợi nhuận lớn nhất.

Các nghiệm của $G$ là $10$ và $50$. Tại $p = 10$ mỗi cốc không mang lại gì, và tại $p = 50$ không ai mua. Đỉnh nằm chính giữa: $p = 30$. Lợi nhuận lớn nhất là $G(30) = 20 \cdot 40 = 800$ xu, với 40 cốc bán được (@fig:mm-revenue, hình (b)).
:::

Chi phí 10 xu một cốc đã đẩy giá bán tốt nhất từ 25 lên 30, tức là tăng một nửa chi phí. Điều này đúng trong trường hợp tổng quát.

::: proposition prop:mm-best-price (Giá bán tốt nhất)
Cho $N > 0$, $k > 0$ và $0 \le c < \frac{N}{k}$. Giả sử với giá $p$ số lượng bán được là $N - kp$, và mỗi sản phẩm có chi phí $c$. Khi đó lợi nhuận $(p - c)(N - kp)$ lớn nhất tại giá
$$ p = \frac{1}{2}\left(c + \frac{N}{k}\right), $$
nằm chính giữa chi phí và giá mà tại đó không còn bán được.
:::

::: proof
Lợi nhuận là $-k(p - c)\left(p - \frac{N}{k}\right)$, một hàm số bậc hai có hệ số cao nhất $-k < 0$ và các nghiệm $c$ và $\frac{N}{k}$. Theo @prop:par-factored-axis đỉnh của nó nằm tại trung bình cộng của hai nghiệm, và theo @thm:mm-quadratic-extreme đỉnh cho giá trị lớn nhất.
:::

Khi $c = 0$ lợi nhuận chính là doanh thu, và giá bán tốt nhất là $\frac{N}{2k}$. Chi phí $c$ cộng thêm $\frac{c}{2}$ vào giá đó. Vậy người bán chuyển một nửa chi phí sang người mua, chứ không phải toàn bộ.

## Số bước nguyên

::: example ex:mm-cinema
Một rạp chiếu phim bán vé giá 50 xu và có 300 khách mỗi ngày. Một cuộc khảo sát cho biết mỗi lần tăng giá 5 xu thì mất 20 khách. Giá chỉ thay đổi theo từng bước 5 xu. Giá nào cho doanh thu lớn nhất?

Sau $n$ bước, giá là $50 + 5n$ và số khách là $300 - 20n$. Doanh thu là
$$ R(n) = (50 + 5n)(300 - 20n) = 100(10 + n)(15 - n). $$
Các nghiệm là $-10$ và $15$, nên đỉnh nằm tại $n = 2.5$. Nhưng $n$ phải là một số nguyên. Các giá trị tại $n = 2$ và $n = 3$ cách trục đối xứng như nhau, nên chúng bằng nhau: $100 \cdot 12 \cdot 13 = 100 \cdot 13 \cdot 12 = 15\,600$ xu. Giá 60 xu và giá 65 xu đều cho doanh thu lớn nhất (@fig:mm-cinema).
:::

::: figure fig:mm-cinema {fig=s15-mm-cinema width=0.8}
Doanh thu của rạp chiếu phim sau $n$ bước 5 xu. Chỉ cho phép $n$ nguyên (các chấm). Đỉnh của parabol nằm tại $n = 2.5$, giữa hai bước cho phép có doanh thu bằng nhau.
:::

::: pitfall pit:mm-round
Khi biến phải là một số nguyên, đừng làm tròn đỉnh một cách máy móc. Hãy so sánh các số nguyên ở hai phía của đỉnh. Số nào gần trục đối xứng hơn thì thắng, và khi cả hai cách đều nhau, cả hai cùng thắng.
:::

::: check chk:mm-best-price
1. Với giá $p$, một cửa hàng bán được $200 - 4p$ chiếc mũ. Tìm giá cho doanh thu lớn nhất, và doanh thu đó.
2. Những chiếc mũ ở câu 1 có chi phí 20 xu một chiếc đối với cửa hàng. Dùng @prop:mm-best-price để tìm giá bán tốt nhất cho lợi nhuận.
3. Một chuyến đi bằng xe buýt có giá 30 xu cho mỗi người trong 20 học sinh. Với mỗi học sinh thêm vào, giá cho mọi người giảm 1 xu. Bao nhiêu học sinh cho công ty xe buýt doanh thu lớn nhất?
:::
