---
title: "Tỉ số không đổi và đồ thị nửa lôgarit"
source: content/S24-precalculus/11-fitting-models/02-fit-ratios.md
source_hash: "7381b73a"
translator: agent
reviewed_by: ""
---

Tài khoản tiết kiệm ở cuối @sec:fit-differences tăng theo cùng một thừa số 1.1 mỗi năm, và các hiệu của nó không bao giờ ổn định. Với kiểu tăng trưởng này, ta chia thay vì trừ. Sau đó ta lấy lôgarit, phép biến phép chia trở lại thành phép trừ và biến đường cong thành một đường thẳng.

## Tỉ số không đổi

::: proposition prop:fit-ratios (Mô hình hàm mũ từ bảng)
Cho một bảng có bước đều $h$ và các giá trị dương $y_i$. Các điểm của nó nằm trên đồ thị của một [[exponential-model|mô hình hàm mũ]] $y = a \cdot b^x$, với $a > 0$ và $b > 0$, khi và chỉ khi mọi tỉ số $\frac{y_{i+1}}{y_i}$ bằng cùng một số $r$. Khi đó $b = r^{1/h}$ và $a = y_1 \, b^{-x_1}$.
:::

::: proof
Nếu $y_i = a\,b^{x_i}$ với mọi $i$ thì $\frac{y_{i+1}}{y_i} = \frac{a\,b^{x_i + h}}{a\,b^{x_i}} = b^h$ với mọi $i$.

Ngược lại, cho mọi tỉ số bằng $r$. Khi đó các giá trị lập thành một [[geometric-sequence|cấp số nhân]], và $y_i = y_1 r^{i-1}$. Với $i - 1 = \frac{x_i - x_1}{h}$ và $b = r^{1/h}$, điều này là $y_i = y_1\,b^{x_i - x_1} = \left(y_1 b^{-x_1}\right) b^{x_i}$.
:::

Vậy những bước đều của $x$ nhân $y$ với cùng một thừa số nghĩa là một mô hình hàm mũ, cũng như những bước đều cộng thêm cùng một lượng nghĩa là một mô hình tuyến tính. Các hiệu của một mô hình hàm mũ lại cho thấy cùng quy luật ấy.

::: proposition prop:fit-exp-differences (Hiệu của một hàm mũ)
Cho một bảng có bước đều $h$ và $y_i = a\,b^{x_i}$. Khi đó $y_{i+1} - y_i = (b^h - 1)\,y_i$. Vậy các hiệu bậc nhất tỉ lệ với các giá trị, và chúng lập thành một cấp số nhân với cùng công bội $b^h$.
:::

::: proof
$y_{i+1} - y_i = a\,b^{x_i}\,b^h - a\,b^{x_i} = (b^h - 1)\,a\,b^{x_i} = (b^h - 1)\,y_i$. Mỗi hiệu là cùng một bội của một giá trị, nên tỉ số của hai hiệu kề nhau là tỉ số $b^h$ của hai giá trị kề nhau.
:::

Đó là lý do tài khoản tiết kiệm có các hiệu 100, 110, 121, mỗi hiệu bằng một phần mười của một giá trị, và là lý do mỗi hàng hiệu lặp lại sự tăng trưởng của hàng phía trên.

## Đồ thị nửa lôgarit

Tỉ số của các giá trị đo được không bao giờ bằng nhau chính xác. Một hình vẽ cho thấy ngay chúng có gần bằng nhau không, nếu ta vẽ đúng đại lượng.

::: definition def:fit-semilog (Đồ thị nửa lôgarit)
Cho $(x_1, y_1), \dots, (x_n, y_n)$ là dữ liệu với mọi $y_i > 0$. **Đồ thị nửa lôgarit** của dữ liệu là hình vẽ các điểm $(x_i, \log y_i)$. Trục ngang có thang thông thường, còn trục dọc mang $\log y$.
:::

Ở đây $\log$ là [[logarithm|lôgarit]] thập phân, cơ số 10, như trong S18. Nếu trục dọc được đánh dấu bằng các giá trị của $y$ tại các độ cao $\log y$ thì hình vẽ là [[semi-log-graph|đồ thị nửa lôgarit]] của S18, vẽ trên giấy nửa lôgarit. Hình ảnh như nhau, chỉ các nhãn khác nhau.

::: theorem thm:fit-semilog (Mô hình hàm mũ là đường thẳng trên đồ thị nửa lôgarit)
Cho $a > 0$ và $b > 0$. Các điểm $(x, y)$ nằm trên đồ thị của $y = a \cdot b^x$ khi và chỉ khi các điểm $(x, \log y)$ nằm trên đường thẳng $Y = mx + c$ với
$$ m = \log b, \qquad c = \log a. $$
Ngược lại, nếu các điểm $(x, \log y)$ nằm trên đường thẳng $Y = mx + c$ thì $y = 10^c \cdot \left(10^m\right)^x$.
:::

::: proof
Theo quy tắc của tích và của lũy thừa, @thm:logl-product và @thm:logl-power, $\log\left(a\,b^x\right) = \log a + x \log b$. Vậy $y = a\,b^x$ cho $\log y = mx + c$ với $m$ và $c$ như đã nêu. Ngược lại, $\log y = mx + c$ nghĩa là $y = 10^{mx + c} = 10^c \cdot \left(10^m\right)^x$, theo định nghĩa của lôgarit và các quy tắc của lũy thừa.
:::

Đường thẳng cho ta biết mô hình. Hệ số góc $m$ của nó cho hệ số tăng trưởng $b = 10^m$ ứng với mỗi đơn vị của $x$, và độ cao $c$ của nó tại $x = 0$ cho giá trị ban đầu $a = 10^c$. Một đường thẳng đi lên, $m > 0$, nghĩa là tăng $100(b - 1)$ phần trăm ứng với mỗi đơn vị. [[doubling-time|Thời gian nhân đôi]] là độ dời ngang mà trên đó đường thẳng đi lên một lượng $\log 2$, nên nó bằng $\frac{\log 2}{m}$. Một đường thẳng đi xuống, $m < 0$, nghĩa là suy giảm, với [[half-life|chu kỳ bán rã]] $\frac{\log 2}{-m}$.

## Dân số

::: example ex:fit-census (Hoa Kỳ, 1790 đến 1860)
Các cuộc điều tra dân số của Hoa Kỳ đếm được những số dân sau, tính bằng triệu người [@forstall1996].

| năm | 1790 | 1800 | 1810 | 1820 | 1830 | 1840 | 1850 | 1860 |
|---|---|---|---|---|---|---|---|---|
| $P$ | 3.929 | 5.308 | 7.240 | 9.638 | 12.866 | 17.069 | 23.192 | 31.443 |
| $\log P$ | 0.594 | 0.725 | 0.860 | 0.984 | 1.109 | 1.232 | 1.365 | 1.498 |

Tỉ số của các số đếm kề nhau là $1.351$, $1.364$, $1.331$, $1.335$, $1.327$, $1.359$ và $1.356$. Chúng gần nhau, nên một mô hình hàm mũ là một phỏng đoán tốt. Cho $n$ là số thập kỷ sau năm 1790. Đường thẳng đi qua điểm đầu và điểm cuối của đồ thị nửa lôgarit có hệ số góc
$$ m = \frac{1.498 - 0.594}{7} = 0.129 \text{ mỗi thập kỷ}. $$
Vậy $b = 10^{0.129} = 1.346$ mỗi thập kỷ, và mô hình là $P = 3.929 \cdot 1.346^n$ triệu người. Theo năm, thừa số là $1.346^{1/10} = 1.030$, tức là tăng 3 phần trăm mỗi năm. Thời gian nhân đôi là $\frac{0.301}{0.129} = 2.33$ thập kỷ, khoảng 23 năm.
:::

@fig:fit-census thể hiện đồ thị nửa lôgarit. Mọi điểm đều cách đường thẳng không quá $0.015$, và một độ cao $0.015$ ứng với thừa số $10^{0.015} = 1.035$. Vậy mọi số đếm đều cách mô hình không quá 4 phần trăm.

::: figure fig:fit-census {fig=s24-fit-census width=0.85}
Đồ thị nửa lôgarit của dân số Hoa Kỳ từ 1790 đến 1860, với đường thẳng đi qua điểm đầu và điểm cuối. Mỗi thập kỷ đường thẳng đi lên $0.129$, ứng với thừa số $1.346$.
:::

## Sự nguội đi

Một cốc cà phê ở 90 độ đặt trong một căn phòng ở 20 độ. Một lớp học đọc nhiệt độ $T$ của nó cứ mỗi 5 phút.

| $t$ (phút) | 0 | 5 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|
| $T$ | 90.0 | 79.6 | 70.4 | 63.1 | 56.4 | 51.2 | 46.5 |
| $T - 20$ | 70.0 | 59.6 | 50.4 | 43.1 | 36.4 | 31.2 | 26.5 |

Tỉ số của các nhiệt độ là $0.884$, $0.884$, $0.896$, $0.894$, $0.908$ và $0.908$. Chúng trôi dần lên, nên bản thân $T$ không tuân theo một mô hình hàm mũ. Điều đó không có gì lạ: một mô hình hàm mũ với $b < 1$ suy giảm về 0, nhưng cà phê nguội dần về nhiệt độ phòng 20 độ. Phần vượt quá $T - 20$ so với phòng có các tỉ số $0.851$, $0.846$, $0.855$, $0.845$, $0.857$ và $0.849$, đều gần $0.85$.

::: example ex:fit-cooling (Một mô hình cho cốc cà phê)
Đồ thị nửa lôgarit của phần vượt quá $E = T - 20$ có độ cao $\log 70 = 1.845$ tại $t = 0$ và $\log 26.5 = 1.423$ tại $t = 30$. Đường thẳng đi qua hai điểm đó có hệ số góc
$$ m = \frac{1.423 - 1.845}{30} = -0.0141 \text{ mỗi phút}, $$
nên $b = 10^{-0.0141} = 0.968$. Phần vượt quá mất 3.2 phần trăm của chính nó mỗi phút, và chu kỳ bán rã của nó là $\frac{0.301}{0.0141} = 21$ phút. Mô hình là
$$ T = 20 + 70 \cdot 0.968^t. $$
Tại $t = 15$ nó cho $63.0$ độ, gần với giá trị đo được $63.1$.
:::

@fig:fit-cooling cho thấy vì sao mức nền quan trọng. Lôgarit của $T - 20$ nằm trên một đường thẳng, còn lôgarit của $T$ thì cong.

::: figure fig:fit-cooling {fig=s24-fit-cooling width=0.9}
(a) Nhiệt độ của cà phê giảm dần về nhiệt độ phòng, vẽ bằng nét đứt. (b) Trên đồ thị nửa lôgarit, các điểm $(t, \log(T - 20))$ nằm trên một đường thẳng, còn các điểm $(t, \log T)$ cong đi và thoải dần.
:::

::: pitfall pit:fit-level (Trừ mức nền trước)
Một đại lượng dần ổn định ở một giá trị $L \ne 0$ thì bản thân nó không theo hàm mũ, nhưng khoảng cách $|y - L|$ của nó đến mức đó có thể theo hàm mũ. Hãy lấy lôgarit của $y - L$, không phải của $y$. Cũng thế, một đồ thị nửa lôgarit không có chỗ cho các giá trị bằng 0 hay âm, như @pit:hlf-no-zero của S18 cảnh báo.
:::

::: check chk:fit-ratios
1. Bảng có $x = 0, 1, 2, 3$ và $y = 5, 15, 45, 135$. Tìm một mô hình.
2. Bảng có $x = 0, 2, 4, 6$ và $y = 80, 20, 5, 1.25$. Tìm một mô hình dạng $y = a \cdot b^x$.
3. Đồ thị nửa lôgarit của một bộ dữ liệu nằm trên đường thẳng $\log y = 0.3 + 0.05x$. Tìm mô hình, mức tăng tính bằng phần trăm ứng với mỗi đơn vị của $x$, và thời gian nhân đôi.
4. Vì sao ta đã trừ 20 khỏi các nhiệt độ của cà phê trước khi lấy lôgarit?
:::
