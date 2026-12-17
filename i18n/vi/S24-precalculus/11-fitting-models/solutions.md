---
title: Lời giải
source: content/S24-precalculus/11-fitting-models/solutions.md
source_hash: "f91f6da8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fit-differences
1. Các hiệu bậc nhất đều bằng 3, và $y = 5$ tại $x = 0$. Vậy $y = 3x + 5$.
2. Các hiệu bậc nhất là $8, 24, 40, 56$, và các hiệu bậc hai đều bằng 16. Với $h = 2$, $a = \frac{16}{2 \cdot 4} = 2$. Bỏ đi $2x^2$ còn lại $1, 1, 1, 1, 1$, nên $y = 2x^2 + 1$.
3. Theo @prop:fit-degree, chúng đều bằng $3! \cdot 1 \cdot 2^3 = 48$.
4. Các hiệu của $1, 2, 4, 8, 16$ là $1, 2, 4, 8$, lại chính dãy đó. Theo @prop:fit-exp-differences, lấy hiệu của $2^x$ với $h = 1$ là nhân với $2 - 1 = 1$, nên các hiệu không bao giờ trở thành hằng số.
:::

::: answer chk:fit-ratios
1. Các tỉ số đều bằng 3, nên $y = 5 \cdot 3^x$.
2. Các tỉ số đều bằng $\frac14$ với các bước 2, nên $b = \left(\frac14\right)^{1/2} = \frac12$ và $y = 80 \cdot \left(\frac12\right)^x$.
3. $a = 10^{0.3} \approx 2.0$ và $b = 10^{0.05} \approx 1.122$, nên $y \approx 2 \cdot 1.122^x$. Mức tăng khoảng 12 phần trăm cho mỗi đơn vị, và thời gian nhân đôi là $\frac{\log 2}{0.05} \approx 6.0$ đơn vị.
4. Cà phê tiến tới nhiệt độ phòng 20, không phải tới 0. Chỉ có phần vượt quá $T - 20$ co lại theo một thừa số không đổi.
:::

::: answer chk:fit-power-laws
1. Theo @thm:fit-loglog, $y = 10^{0.5}\,x^2 \approx 3.16\,x^2$.
2. Theo @prop:fit-scaling, nhân đôi $x$ thì $y$ được nhân với $2^3 = 8$, và nhân $x$ với 10 thì $y$ được nhân với $10^3 = 1000$.
3. Mỗi lần $x$ nhân đôi thì $y$ được nhân với 4, tức là $2^2$. Vậy đây là mô hình lũy thừa $y = 3x^2$, và quả thật $3 \cdot 8^2 = 192$.
4. Theo định luật Kepler, $T = 4^{3/2} = 8$ năm.
:::

::: answer chk:fit-laws
1. Theo @prop:fit-one-point, $V = 113 \cdot 2^3 = 904$ cm³.
2. (a) Tuyến tính. (b) Hàm mũ. (c) Một mô hình sin. (d) Một mô hình $R + (T_0 - R)\,b^t$ chững lại ở nhiệt độ phòng.
3. $1.04^{1/12} \approx 1.0033$, khoảng $0.33$ phần trăm mỗi tháng.
4. $D = \frac{25 + 5}{2} = 15$ và $A = \frac{25 - 5}{2} = 10$.
:::

::: answer chk:fit-residuals
1. Mô hình cho 3, 5 và 7, nên các phần dư là $0.4$, $-0.2$ và $0.3$.
2. Các phần dư có một quy luật: dương ở hai đầu và âm ở giữa, một chữ U. Hãy thử một mô hình bậc hai, hoặc một đồ thị nửa lôgarit.
3. $10^{-0.02} \approx 0.955$, nên giá trị đo được thấp hơn mô hình khoảng $4.5$ phần trăm.
4. Theo @prop:fit-mean-best, $c$ là số trung bình cộng $\frac{2 + 5 + 8 + 9}{4} = 6$. Giá trị nhỏ nhất là $16 + 1 + 4 + 9 = 30$.
:::

## Bài tập

::: solution exr:fit-which-table
(a) Các hiệu bậc nhất đều bằng 3: $y = 3x + 7$. (b) Các tỉ số đều bằng 3: $y = 2 \cdot 3^x$. (c) Các hiệu bậc nhất là $-1, 3, 7, 11$ và các hiệu bậc hai đều bằng 4, nên $a = 2$. Bỏ đi $2x^2$ còn lại $5, 2, -1, -4, -7$, tức là $-3x + 5$. Vậy $y = 2x^2 - 3x + 5$. (d) Các tỉ số đều bằng $0.75$: $y = 64 \cdot 0.75^x$.
:::

::: solution exr:fit-quadratic-table
Các hiệu bậc nhất là $58, 98, 138, 178$, và các hiệu bậc hai đều bằng 40. Với $h = 10$, $a = \frac{40}{2 \cdot 100} = 0.2$. Bỏ đi $0.2x^2$ còn lại $6, 4, 2, 0, -2$, giảm 2 sau mỗi bước 10. Đây là đường thẳng $-0.2x + 8$. Vậy $y = 0.2x^2 - 0.2x + 8$.
:::

::: solution exr:fit-ball
Các hiệu bậc nhất là $4.775$, $2.325$, $-0.125$ và $-2.575$, và các hiệu bậc hai đều bằng $-2.45$. Với $h = 0.5$, $a = \frac{-2.45}{2 \cdot 0.25} = -4.9$. Cộng $4.9t^2$ vào các độ cao ta được $1.5, 7.5, 13.5, 19.5, 25.5$, tức là $12t + 1.5$. Vậy $h = 1.5 + 12t - 4.9t^2$. Đỉnh ở tại $t = \frac{12}{9.8} \approx 1.22$ giây, và điểm cao nhất là $1.5 + \frac{12^2}{4 \cdot 4.9} \approx 8.85$ mét.
:::

::: solution exr:fit-iodine
Các tỉ số là $0.841$, $0.841$, $0.842$ và $0.840$, đều khoảng $0.841$ cho 2 ngày. Vậy $b = 0.841^{1/2} \approx 0.917$ mỗi ngày. Số lần đếm giảm từ 1000 xuống 500 trong 8 ngày, nên chu kỳ bán rã là 8 ngày. Quả thật $0.917^8 \approx 0.50$.
:::

::: solution exr:fit-semilog-read
Đường thẳng là $\log y = 1.2 + 0.08x$. Theo @thm:fit-semilog, $a = 10^{1.2} \approx 15.8$ và $b = 10^{0.08} \approx 1.202$. Vậy $y \approx 15.8 \cdot 1.202^x$, mức tăng khoảng 20 phần trăm cho mỗi bước. Thời gian nhân đôi là $\frac{\log 2}{0.08} \approx 3.76$.
:::

::: solution exr:fit-power-table
Các thừa số là $\frac{14.1}{5} = 2.82$, $\frac{40}{14.1} = 2.84$ và $\frac{113}{40} = 2.83$. Chúng đều gần $2^{1.5} \approx 2.83$. Theo @prop:fit-scaling, $k = 1.5$, và $y = 5$ tại $x = 1$ cho $y = 5x^{1.5}$.
:::

::: solution exr:fit-moons
Hệ số góc là $\frac{\log(16.689/1.769)}{\log(1882.7/421.7)} = \frac{0.9747}{0.6498} \approx 1.500$. Các giá trị của $\frac{T^2}{a^3}$ là $41.73$, $41.74$, $41.74$ và $41.74$, nhân với $10^{-9}$. Định luật Kepler $T^2 = Ca^3$ đúng với các mặt trăng của Sao Mộc cũng như với các hành tinh, với một hằng số $C$ khác.
:::

::: solution exr:fit-soup
Phần vượt quá giảm từ 65 xuống 40 trong 10 phút, một thừa số $\frac{40}{65}$. Súp ở 40 độ khi phần vượt quá bằng 20, tức là khi $\left(\frac{40}{65}\right)^{t/10} = \frac{20}{65}$. Lấy lôgarit, $t = 10 \cdot \frac{\log(20/65)}{\log(40/65)} \approx 24.3$ phút.
:::

::: solution exr:fit-tide
Theo @prop:fit-sine, $D = \frac{5.2 + 1.0}{2} = 3.1$ và $A = \frac{5.2 - 1.0}{2} = 2.1$. Hàm côsin lớn nhất khi đầu vào của nó bằng 0, nên $t_0 = 3$ và
$$ h = 3.1 + 2.1\cos\left(\frac{2\pi}{12.4}(t - 3)\right). $$
Lúc giữa trưa, $t = 12$, độ cao là $3.1 + 2.1\cos(4.560) \approx 2.78$ m. Lần triều cường tiếp theo đến tại $t = 15.4$, lúc 15:24.
:::

::: solution exr:fit-six-points
Nhóm bên trái có điểm trung bình $(2, 5.033)$, và nhóm bên phải có $(5, 10.967)$. Đường thẳng qua hai điểm đó là $y \approx 1.978x + 1.078$. Các phần dư là $0.044$, $-0.233$, $0.189$, $-0.089$, $0.133$ và $-0.044$. Chúng nhỏ, có tổng bằng 0, và dấu của chúng xen kẽ. Đồ thị phần dư không cho thấy quy luật nào, nên một đường thẳng là một mô hình tốt.
:::

::: solution exr:fit-salary
Sau $n$ năm, công việc A trả $30\,000 + 1500n$ và công việc B trả $30\,000 \cdot 1.04^n$. Sau 11 năm chúng trả 46 500 và khoảng 46 184, và sau 12 năm là 48 000 và khoảng 48 031. Vậy công việc B lần đầu tiên trả nhiều hơn vào năm thứ 12. Mức tăng ở công việc A luôn là 1500, còn mức tăng ở công việc B là 4 phần trăm của một mức lương đang tăng. Từ 37 500 trở đi, mức tăng đó lớn hơn 1500, và nó tiếp tục tăng, nên B phải vượt A.
:::

::: hint exr:fit-room
Các phần vượt quá $T_0 - R$, $T_1 - R$ và $T_2 - R$ lập thành một cấp số nhân, nên bình phương của số ở giữa bằng tích của hai số còn lại.
:::

::: solution exr:fit-room
Theo @prop:fit-newton, các phần vượt quá có các tỉ số bằng nhau, nên $(50 - R)^2 = (80 - R)(35 - R)$. Từ đó $2500 - 100R = 2800 - 115R$, nên $15R = 300$ và $R = 20$. Trong trường hợp tổng quát, $(T_1 - R)^2 = (T_0 - R)(T_2 - R)$ cho $T_1^2 - 2T_1R = T_0T_2 - (T_0 + T_2)R$, nên $R(T_0 + T_2 - 2T_1) = T_0T_2 - T_1^2$. Thừa số $T_0 + T_2 - 2T_1$ là hiệu bậc hai của các nhiệt độ. Nó khác 0, vì các phần vượt quá lập thành một cấp số nhân có công bội khác 1.
:::

::: hint exr:fit-wrong-plot
Các điểm log-log là $(\log x, \log y)$. Với $\log 2 \approx 0.301$, mọi lôgarit đều là bội của $0.301$.
:::

::: solution exr:fit-wrong-plot
Các điểm $(\log x, \log 2^x)$ là $(0, 0.301)$, $(0.301, 0.602)$, $(0.602, 1.204)$ và $(0.903, 2.408)$. Hệ số góc của ba đoạn là 1, 2 và 4, nên các điểm nằm trên một đường cong uốn lên. Với $y = x^2$, các điểm nửa lôgarit $(x, \log x^2)$ là $(1, 0)$, $(2, 0.602)$, $(3, 0.954)$ và $(4, 1.204)$. Các hệ số góc là $0.602$, $0.352$ và $0.250$, nên các điểm này nằm trên một đường cong uốn xuống.
:::

::: hint exr:fit-hooke
Khai triển mỗi bình phương $(y_i - mx_i)^2$. Kết quả là một hàm số bậc hai của $m$, và giá trị nhỏ nhất của nó nằm tại đỉnh.
:::

::: solution exr:fit-hooke
$(y_i - mx_i)^2 = y_i^2 - 2mx_iy_i + m^2x_i^2$. Cộng theo $i$ ta được công thức của $S(m)$. Đó là một hàm số bậc hai của $m$ với hệ số cao nhất dương $\sum x_i^2$, nên giá trị nhỏ nhất của nó nằm tại đỉnh $m = \frac{2\sum x_iy_i}{2\sum x_i^2} = \frac{\sum x_iy_i}{\sum x_i^2}$. Với lò xo, $\sum x_iy_i = 2.0 + 8.2 + 17.7 + 32.4 = 60.3$ và $\sum x_i^2 = 30$, nên $m = 2.01$ cm mỗi niutơn.
:::

::: hint exr:fit-converse
Dùng quy nạp theo $k$. Bỏ đi $ax^k$ với $a = \frac{s}{k!\,h^k}$, và xét các hiệu bậc $k$ của phần còn lại.
:::

::: solution exr:fit-converse
Ta chứng minh bằng quy nạp theo $k \ge 0$: nếu mọi hiệu bậc $k$ đều bằng $s$ thì các điểm nằm trên một đa thức bậc nhiều nhất $k$, và có bậc đúng bằng $k$ khi $s \ne 0$. Với $k = 0$, các giá trị đều bằng $s$, một đa thức hằng.

Cho $k \ge 1$, và đặt $a = \frac{s}{k!\,h^k}$. Đặt $z_i = y_i - ax_i^k$. Các hiệu của hiệu hai bảng là hiệu của các hiệu của hai bảng đó. Theo @prop:fit-degree, mọi hiệu bậc $k$ của $ax_i^k$ đều bằng $k!\,a\,h^k = s$, nên mọi hiệu bậc $k$ của các $z_i$ đều bằng 0. Khi đó các hiệu bậc $(k-1)$ của các $z_i$ đều bằng cùng một số. Theo giả thiết quy nạp, các $z_i$ là các giá trị của một đa thức $q$ bậc nhiều nhất $k - 1$. Vậy $y_i = ax_i^k + q(x_i)$, một đa thức bậc $k$ khi $a \ne 0$, tức là khi $s \ne 0$.
:::
