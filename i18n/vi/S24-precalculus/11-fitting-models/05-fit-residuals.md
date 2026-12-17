---
title: "Một mô hình khớp tốt đến đâu?"
source: content/S24-precalculus/11-fitting-models/05-fit-residuals.md
source_hash: "5dc94bb0"
translator: agent
reviewed_by: ""
---

Dữ liệu thực không bao giờ nằm đúng trên một đường cong. Sau khi chọn một mô hình, ta hỏi nó khớp tốt đến đâu, và liệu ta có thể dùng nó bên ngoài dữ liệu hay không.

## Phần dư

::: definition def:fit-residual (Phần dư)
Cho $y = f(x)$ là một mô hình, và cho $(x_i, y_i)$ là một điểm của dữ liệu. *Phần dư* của điểm đó là giá trị đo được trừ đi giá trị của mô hình:
$$ r_i = y_i - f(x_i). $$
:::

Với một [[trend-line|đường xu hướng]], đây là sai số của một điểm trong S14. Phần dư dương khi điểm nằm phía trên đồ thị của mô hình, và âm khi điểm nằm phía dưới. Một đồ thị biểu diễn các phần dư $r_i$ theo các $x_i$ được gọi là đồ thị phần dư. Nó cho thấy những gì mô hình bỏ sót, trên một thang đủ lớn để nhìn thấy.

Một mô hình tốt để lại các phần dư nhỏ và không có quy luật: dấu của chúng lẫn lộn, và chúng trông giống như nhiễu. Một quy luật trong các phần dư có nghĩa là mô hình có hình dạng sai.

## Một đường thẳng vẽ bằng tay

::: example ex:fit-line-stopping (Một đường thẳng qua các quãng đường dừng xe)
Giả sử ta không nhận ra đường cong trong các quãng đường dừng xe của @ex:fit-stopping và khớp một đường thẳng bằng phương pháp hai nhóm, @prop:trd-groups. Nửa bên trái có điểm trung bình $\left(40, \frac{64}{3}\right)$, và nửa bên phải có $\left(100, \frac{244}{3}\right)$. Đường thẳng qua hai điểm đó có hệ số góc $\frac{180/3}{60} = 1$, nên nó là
$$ d = v - \tfrac{56}{3}. $$
Nó đi qua điểm trung bình $\left(70, \frac{154}{3}\right)$ của cả sáu điểm, nên theo @prop:trd-means các phần dư của nó có tổng bằng 0. Chúng là
$$ \tfrac{20}{3}, \quad -\tfrac{4}{3}, \quad -\tfrac{16}{3}, \quad -\tfrac{16}{3}, \quad -\tfrac{4}{3}, \quad \tfrac{20}{3}. $$
Chúng không nhỏ, và chúng có một hình dạng rõ ràng: dương ở hai đầu và âm ở giữa.
:::

@fig:fit-residuals thể hiện đường thẳng và đồ thị phần dư của nó. Chữ U trong các phần dư chính là đường cong mà đường thẳng đã bỏ sót.

::: figure fig:fit-residuals {fig=s24-fit-residuals width=0.9}
(a) Đường thẳng hai nhóm qua các quãng đường dừng xe, với một đoạn thẳng đứng từ mỗi điểm tới đường thẳng. (b) Đồ thị phần dư. Các phần dư tạo thành một chữ U, nên dữ liệu uốn cong ra xa đường thẳng.
:::

Chữ U không phải là ngẫu nhiên. Khi dữ liệu nằm trên một parabol, các phần dư của mọi đường thẳng cũng nằm trên một parabol.

::: proposition prop:fit-u-shape (Một đường thẳng qua một parabol)
Cho dữ liệu nằm trên parabol $y = ax^2 + bx + c$ với $a > 0$, và cho $y = mx + k$ là một đường thẳng bất kỳ. Khi đó các phần dư là các giá trị của hàm số bậc hai $r(x) = ax^2 + (b - m)x + (c - k)$. Dấu của chúng đổi nhiều nhất hai lần dọc theo bảng. Nếu dấu đổi hai lần, các phần dư dương ở cả hai đầu và âm ở giữa.
:::

::: proof
Phần dư tại $x_i$ là $ax_i^2 + bx_i + c - (mx_i + k) = r(x_i)$. Hàm bậc hai $r$ có nhiều nhất hai nghiệm. Giữa hai nghiệm kề nhau, và bên ngoài chúng, $r$ giữ nguyên dấu, vì nó là một hàm liên tục. Vậy khi $x_i$ tăng, dấu của $r(x_i)$ đổi nhiều nhất hai lần. Vì $a > 0$, giá trị $r(x)$ dương với mọi $x$ đủ xa về bên trái hoặc về bên phải. Vậy nếu có hai lần đổi dấu thì các dấu là $+, -, +$.
:::

Như vậy một đồ thị phần dư có hình chữ U, hoặc hình chữ U úp ngược khi $a < 0$, nói rằng: hãy thử một mô hình bậc hai, hoặc một mô hình hàm mũ. Hãy vẽ lại dữ liệu theo cách của @sec:fit-ratios hoặc @sec:fit-power-laws và xem nó có thẳng ra hay không.

## Phần dư trên thang lôgarit

Trong đồ thị của $\log(T - 20)$ cho cốc cà phê của @ex:fit-cooling, các phần dư có độ lớn nhiều nhất là $0.003$, và dấu của chúng lẫn lộn. Trên một thang lôgarit, một phần dư có ý nghĩa riêng của nó.

::: proposition prop:fit-log-residual (Một phần dư lôgarit là một thừa số)
Cho một mô hình cho $\log y \approx \ell(x)$, và cho một điểm có phần dư $\rho = \log y_i - \ell(x_i)$. Khi đó
$$ y_i = 10^{\rho} \cdot 10^{\ell(x_i)}. $$
Vậy giá trị đo được bằng $10^{\rho}$ lần giá trị của mô hình. Một phần dư $0.01$ có nghĩa là một giá trị cao hơn mô hình khoảng $2.3$ phần trăm, và một phần dư $-0.01$ có nghĩa là thấp hơn khoảng $2.3$ phần trăm.
:::

::: proof
$y_i = 10^{\log y_i} = 10^{\ell(x_i) + \rho} = 10^{\rho} \cdot 10^{\ell(x_i)}$ theo các quy tắc của lũy thừa. Và $10^{0.01} \approx 1.023$, còn $10^{-0.01} \approx 0.977$.
:::

Vậy trên một đồ thị nửa lôgarit hay đồ thị log-log, các phần dư bằng nhau có nghĩa là các tỉ lệ phần trăm bằng nhau, không phải các lượng bằng nhau.

## Ngoại suy

Dùng một mô hình bên trong phạm vi của dữ liệu được gọi là nội suy. Dùng nó bên ngoài phạm vi đó là ngoại suy, và việc này có rủi ro. Dữ liệu không nói gì về những gì xảy ra bên ngoài phạm vi của chúng.

Mô hình hàm mũ $P = 3.929 \cdot 1.346^n$ của @ex:fit-census khớp với các cuộc điều tra dân số từ 1790 đến 1860 với sai lệch trong vòng 2 phần trăm. Với những năm sau đó nó cho:

| Năm | 1870 | 1900 | 1950 | 2000 |
|---|---|---|---|---|
| Mô hình, tính bằng triệu | 42.3 | 103.2 | 456 | 2015 |
| Điều tra dân số, tính bằng triệu | 38.6 | 76.2 | 151.3 | 281.4 |

@fig:fit-extrapolate cho thấy mô hình và số liệu điều tra dân số tách xa nhau thế nào. Cuộc Nội chiến từ 1861 đến 1865 làm chậm sự tăng trưởng, và về sau tỉ lệ sinh giảm. Sự tăng trưởng 35 phần trăm mỗi thập kỷ đã không kéo dài.

::: figure fig:fit-extrapolate {fig=s24-fit-extrapolate width=0.85}
Mô hình hàm mũ được khớp với các cuộc điều tra dân số từ 1790 đến 1860 (chấm đặc) và các cuộc điều tra dân số từ 1870 đến 1950 (chấm rỗng). Bên ngoài phạm vi của dữ liệu, mô hình chạy xa khỏi các số đếm.
:::

::: pitfall pit:fit-extrapolate (Khớp tốt không phải là một định luật)
Một mô hình khớp tốt với dữ liệu của nó vẫn có thể thất bại bên ngoài chúng. Trước khi ngoại suy, hãy hỏi liệu có một định luật đứng sau mô hình hay không. Mô hình điều tra dân số không có định luật nào đứng sau, chỉ có một thói quen tăng trưởng, và nó thất bại trong vòng 40 năm. Định luật $T = a^{3/2}$ của Kepler được tìm ra từ sáu hành tinh, vậy mà nó cho $84.06$ năm với Sao Thiên Vương, đo được là $84.01$, và $164.9$ năm với Sao Hải Vương, đo được là $164.8$. Về sau Newton giải thích nó bằng lực hấp dẫn. Một định luật tìm ra từ dữ liệu có được sự tin cậy khi nó tiếp tục đúng trên dữ liệu mới.
:::

## Phương pháp bình phương nhỏ nhất

Hai người khớp một đường thẳng bằng mắt sẽ vẽ hai đường thẳng khác nhau. Để thống nhất, ta cần một quy tắc nói rằng đường thẳng nào là tốt nhất. Quy tắc được dùng từ khoảng năm 1800 là làm cho tổng bình phương của các phần dư,
$$ S = r_1^2 + r_2^2 + \dots + r_n^2, $$
nhỏ nhất có thể. Adrien-Marie Legendre công bố phương pháp bình phương nhỏ nhất này năm 1805 [@legendre1805], và Carl Friedrich Gauss công bố nó năm 1809 trong một cuốn sách về quỹ đạo của các hành tinh [@gauss1809]. Các bình phương làm cho mọi phần dư được tính là dương, và chúng phạt những sai lệch lớn nặng hơn những sai lệch nhỏ. Trường hợp đơn giản nhất đã cho thấy phương pháp hoạt động thế nào.

::: proposition prop:fit-mean-best (Số trung bình cộng là hằng số tốt nhất)
Cho $y_1, \dots, y_n$ là các số có [[mean|số trung bình cộng]] $q$. Với một số $c$, đặt
$$ S(c) = (y_1 - c)^2 + (y_2 - c)^2 + \dots + (y_n - c)^2. $$
Khi đó $S(c) = S(q) + n(q - c)^2$. Vậy $S(c)$ nhỏ nhất tại $c = q$, và chỉ tại đó.
:::

::: proof
Viết $y_i - c = (y_i - q) + (q - c)$. Bình phương lên ta được
$$ (y_i - c)^2 = (y_i - q)^2 + 2(q - c)(y_i - q) + (q - c)^2. $$
Cộng các đẳng thức này với $i = 1, \dots, n$. Các số hạng đầu cho $S(q)$, và các số hạng cuối cho $n(q - c)^2$. Các số hạng giữa cho $2(q - c)\left((y_1 + \dots + y_n) - nq\right) = 0$, vì $y_1 + \dots + y_n = nq$. Vậy $S(c) = S(q) + n(q - c)^2$. Số hạng cuối không âm, và nó bằng 0 chỉ khi $c = q$.
:::

::: corollary cor:fit-through-mean (Đường thẳng tốt nhất đi qua điểm trung bình)
Cho $(x_1, y_1), \dots, (x_n, y_n)$ là các điểm có điểm trung bình $(p, q)$, và cố định một hệ số góc $m$. Trong các đường thẳng $y = mx + k$ có hệ số góc này, tổng bình phương của các phần dư nhỏ nhất với đường thẳng đi qua $(p, q)$.
:::

::: proof
Các phần dư của đường thẳng là $z_i - k$ với $z_i = y_i - mx_i$. Các số $z_i$ có số trung bình cộng $q - mp$. Theo @prop:fit-mean-best, tổng bình phương của $z_i - k$ nhỏ nhất tại $k = q - mp$, tức là khi $q = mp + k$ và đường thẳng đi qua $(p, q)$.
:::

Vậy đường thẳng tốt nhất đi qua điểm trung bình, giống như đường thẳng hai nhóm. Việc còn lại là chọn hệ số góc. Các sách thống kê tìm nó bằng cùng một kiểu đại số. Với các quãng đường dừng xe, hệ số góc tốt nhất là 1, giống như với đường thẳng hai nhóm, và ngay cả đường thẳng tốt nhất cũng để lại một chữ U.

::: check chk:fit-residuals
1. Mô hình là $y = 2x + 1$, và dữ liệu là $(1, 3.4)$, $(2, 4.8)$ và $(3, 7.3)$. Tìm các phần dư.
2. Các phần dư của một đường thẳng, theo thứ tự của $x$, có các dấu $+, +, -, -, -, +, +$. Điều này cho bạn biết gì, và bạn sẽ thử gì tiếp theo?
3. Trên một đồ thị nửa lôgarit, một điểm có phần dư $-0.02$. Giá trị đo được thấp hơn mô hình khoảng bao nhiêu phần trăm?
4. Tìm số $c$ làm cho $(2 - c)^2 + (5 - c)^2 + (8 - c)^2 + (9 - c)^2$ nhỏ nhất có thể, và tìm giá trị nhỏ nhất đó.
:::
