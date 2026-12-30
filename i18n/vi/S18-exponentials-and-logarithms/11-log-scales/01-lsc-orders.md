---
title: Bậc độ lớn
source: content/S18-exponentials-and-logarithms/11-log-scales/01-lsc-orders.md
source_hash: "506ddbae"
translator: agent
reviewed_by: ""
---

Một con vi khuẩn dài khoảng 2 micromét, tức là $2 \cdot 10^{-6}$ m. Trái Đất có đường kính khoảng $1.27 \cdot 10^7$ m. Hãy thử biểu diễn cả hai độ dài này, cùng với một vài độ dài ở giữa, trên một trục số thông thường. @fig:lsc-linear (a) cho thấy kết quả: con vi khuẩn, một con kiến, một người, tháp Eiffel và đỉnh Everest đều nằm ở vạch 0. Trên trục này, Everest chưa đi được một phần nghìn quãng đường tới Trái Đất.

::: figure fig:lsc-linear {fig=s18-lsc-linear width=1}
Sáu độ dài tính bằng mét trên hai thang. (a) Trên một thang tuyến tính từ 0 đến 13 triệu mét, năm độ dài rơi vào 0. (b) Trên một thang lôgarit, mỗi độ dài $x$ nằm ở $\log x$, và sáu độ dài tách xa nhau.
:::

Trong @fig:lsc-linear (b), mỗi độ dài $x$ được đặt ở vị trí $\log x$. Con vi khuẩn ở $\log(2 \cdot 10^{-6}) \approx -5.7$, người ở $\log 1.7 \approx 0.23$ và Trái Đất ở $\log(1.27 \cdot 10^7) \approx 7.1$. Bây giờ cả sáu độ dài đều thấy được, và trục số cho ta biết có bao nhiêu thừa số 10 ngăn cách chúng.

## Thang lôgarit

::: definition def:lsc-scale (Thang lôgarit)
Chọn một độ dài $k > 0$. Một **thang lôgarit** đặt mỗi số $x > 0$ ở khoảng cách $k \log x$ tính từ vạch của số 1. Các số lớn hơn 1 nằm về bên phải, và các số nằm giữa 0 và 1 nằm về bên trái.
:::

Chương 7 đã vẽ thang này trong @fig:logd-common, và Chương 8 đã dùng nó cho thước trượt. Các vạch $1, 10, 100, 1000$ nằm ở các khoảng cách $0, k, 2k, 3k$. Vạch $0.1$ nằm ở $-k$. Không có vạch nào cho 0 hoặc cho các số âm, vì $\log x$ chỉ tồn tại khi $x > 0$.

::: proposition prop:lsc-ratios (Tỉ số bằng nhau, khoảng cách bằng nhau)
Trên một thang lôgarit với độ dài $k$, khoảng cách từ vạch của $x$ đến vạch của $y$ là $k \log \frac{y}{x}$, với mọi $x, y > 0$. Vậy hai cặp số có cùng tỉ số thì cách nhau cùng một khoảng, và nhân một số với 10 làm vạch của nó dời đi $k$.
:::

::: proof
Vạch của $y$ ở $k \log y$ và vạch của $x$ ở $k \log x$. Khoảng cách là $k \log y - k \log x = k \log \frac{y}{x}$, theo quy tắc thương (@thm:logl-quotient). Khoảng cách này chỉ phụ thuộc vào tỉ số $\frac{y}{x}$. Với $y = 10x$ nó bằng $k \log 10 = k$.
:::

Trên một trục số thông thường, các bước bằng nhau cộng thêm cùng một số. Trên một thang lôgarit, các bước bằng nhau nhân với cùng một số. Đó là ý nghĩa của tên chương.

## Bậc độ lớn

Khi hai số cách xa nhau, ta thường chỉ quan tâm đến lũy thừa của 10 gần mỗi số nhất.

::: definition def:lsc-order (Bậc độ lớn)
**Bậc độ lớn** của một số $x > 0$ là số nguyên $n$ gần $\log x$ nhất. Nếu $\log x$ nằm đúng giữa hai số nguyên, ta lấy số lớn hơn. Hai số khác nhau $m$ bậc độ lớn khi bậc độ lớn của chúng khác nhau $m$.
:::

Vậy $10^n$ là lũy thừa của 10 gần $x$ nhất trên một thang lôgarit. Chẳng hạn, $\log 450 \approx 2.65$, nên 450 có bậc độ lớn 3, và 1000 là lũy thừa của 10 gần nhất. Một người và Trái Đất khác nhau $7 - 0 = 7$ bậc độ lớn, vì $\log 1.7 \approx 0.23$ làm tròn thành 0 và $\log(1.27 \cdot 10^7) \approx 7.10$ làm tròn thành 7.

Ranh giới giữa bậc 2 và bậc 3 nằm ở đâu? Nó nằm ở $\log x = 2.5$, tức là ở $x = 10^{2.5} = 100\sqrt{10} \approx 316$. Tổng quát:

::: proposition prop:lsc-cut (Các ranh giới tại $\sqrt{10}$)
Một số $x > 0$ có bậc độ lớn $n$ khi và chỉ khi
$$ 10^{n - 1/2} \le x < 10^{n + 1/2}, \qquad \text{tức là} \qquad \frac{10^n}{\sqrt{10}} \le x < 10^n \sqrt{10}. $$
:::

::: proof
Theo định nghĩa, $x$ có bậc $n$ đúng khi $n - \frac12 \le \log x < n + \frac12$. Các hàm số $\log$ và $t \mapsto 10^t$ đều đồng biến (@thm:logd-inverse), nên điều này đúng đúng khi $10^{n - 1/2} \le 10^{\log x} = x < 10^{n + 1/2}$. Cuối cùng $10^{1/2} = \sqrt{10} \approx 3.16$.
:::

@fig:lsc-orders cho thấy các số có bậc 3. Chúng chạy từ khoảng 316 đến khoảng 3162, và trên một trục số thông thường 1000 không nằm ở giữa chúng. Nó nằm ở giữa chúng trên thang lôgarit.

::: figure fig:lsc-orders {fig=s18-lsc-orders width=1}
Các số có bậc độ lớn 3 nằm trong dải tô màu, từ $10^{2.5} \approx 316$ đến $10^{3.5} \approx 3162$. Các số 450 và 2500 làm tròn thành 1000, và 4000 làm tròn thành 10000.
:::

::: pitfall pit:lsc-order-exponent
Trong [[scientific-notation|ký hiệu khoa học]], $4000 = 4 \cdot 10^3$ có số mũ 3, nhưng bậc độ lớn của nó là 4, vì $4 > \sqrt{10}$. Một số sách dùng số mũ trong ký hiệu khoa học làm bậc độ lớn. Hai thói quen này cho cùng kết quả khi thừa số đầu nhỏ hơn khoảng 3,16. Khi sự khác nhau là quan trọng, hãy nói rõ bạn dùng cách nào.
:::

::: example ex:lsc-heartbeats (Ước lượng số nhịp tim)
Một trái tim đập khoảng 70 lần một phút. Trong một cuộc đời 80 năm, nó đập khoảng bao nhiêu lần?

Ta nhân: $70 \cdot 60 \cdot 24 \cdot 365 \cdot 80 \approx 2.94 \cdot 10^9$. Vì $\log(2.94 \cdot 10^9) \approx 9.47$, bậc độ lớn là 9. Một cuộc đời 60 năm cho lôgarit $9.34$ và cùng bậc đó. Nhưng $9.47$ gần ranh giới $9.5$: một cuộc đời 95 năm cho $9.54$, và bậc độ lớn của nó là 10. Cả ba kết quả đều nằm giữa 2 tỉ và 4 tỉ, nên ở gần một ranh giới, chính con số cho biết nhiều hơn bậc độ lớn của nó.
:::

## Điểm giữa của một thang lôgarit

Điểm giữa của các vạch 1 và 100 trên một thang lôgarit ở đâu? Trên một trục số thông thường, điểm giữa là $\frac{1 + 100}{2} = 50.5$. Trên thang lôgarit, nó là 10, vì 10 cách mỗi đầu một thừa số 10.

::: proposition prop:lsc-middle (Điểm giữa là trung bình nhân)
Cho $a, b > 0$. Trên một thang lôgarit, điểm nằm chính giữa các vạch của $a$ và $b$ là vạch của $\sqrt{ab}$.
:::

::: proof
Điểm chính giữa nằm ở khoảng cách $\frac{k \log a + k \log b}{2}$. Theo các quy tắc lôgarit (@thm:logl-product và @thm:logl-power),
$$ \frac{\log a + \log b}{2} = \frac12 \log(ab) = \log (ab)^{1/2} = \log \sqrt{ab}. $$
Vậy điểm chính giữa là vạch của $\sqrt{ab}$.
:::

Số $\sqrt{ab}$ là trung bình nhân của $a$ và $b$. Nó cách mỗi đầu cùng một thừa số: $\frac{\sqrt{ab}}{a} = \frac{b}{\sqrt{ab}}$. Chẳng hạn, điểm giữa của một âm thanh có cường độ $10^{-6}$ và một âm thanh có cường độ $10^{-2}$ oát trên mét vuông là cường độ $10^{-4}$.

## Hai trục lôgarit

Một đồ thị có thể dùng thang lôgarit trên cả hai trục. Cho $y = c x^k$ với $c > 0$ và $x > 0$. Các quy tắc lôgarit cho $\log y = \log c + k \log x$. Vậy trên một đồ thị với $\log x$ theo chiều ngang và $\log y$ theo chiều dọc, lũy thừa $y = c x^k$ trở thành một đường thẳng có hệ số góc $k$. Chẳng hạn, thể tích $y = x^3$ của một hình lập phương cho một đường thẳng có hệ số góc 3. Các nhà khoa học dùng những đồ thị như vậy để tìm số mũ $k$ của một định luật từ dữ liệu.

::: check chk:lsc-orders
1. Tìm bậc độ lớn của 2500; 0,004 và $8 \cdot 10^{-5}$.
2. Trên một thang lôgarit với $k = 5$ cm, các vạch của 3 và 300 cách nhau bao xa? Của 7 và 70?
3. Điểm giữa của 4 và 400 trên một thang lôgarit là gì? Của 2 và 50?
4. Số mũ của 2500 trong ký hiệu khoa học là 3. Bậc độ lớn của nó cũng là 3 phải không?
:::
