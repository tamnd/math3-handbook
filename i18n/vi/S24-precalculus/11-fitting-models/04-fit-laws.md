---
title: "Mô hình từ định luật"
source: content/S24-precalculus/11-fitting-models/04-fit-laws.md
source_hash: "16c6206b"
translator: agent
reviewed_by: ""
---

Cho đến giờ dữ liệu đến trước, và ta tìm một hàm số khớp với chúng. Nhiều khi ta biết một định luật trước khi đo bất cứ thứ gì: tốc độ không đổi, tiền tăng theo một tỉ lệ phần trăm cố định, ánh sáng tỏa ra trên một mặt cầu. Khi đó định luật cho ta biết họ hàm của mô hình, và một hay hai phép đo cho các hằng số của nó.

## Lập luận tỉ lệ

Nhiều định luật nói rằng một đại lượng tỉ lệ với một lũy thừa của một đại lượng khác. “Quãng đường tỉ lệ với thời gian” là [[proportional-relationship|quan hệ tỉ lệ thuận]] $d = kt$. “Diện tích tỉ lệ với bình phương của chiều dài” nói rằng $A = kL^2$. “Lực tỉ lệ nghịch với bình phương của khoảng cách” nói rằng $F = \frac{k}{r^2}$, mở rộng [[inverse-proportion|tỉ lệ nghịch]] của S9. Cả ba đều là mô hình lũy thừa với số mũ đã biết.

::: proposition prop:fit-one-point (Một phép đo xác định hằng số)
Cho $y = k\,x^n$ với số mũ $n$ đã biết, và cho một phép đo cho $y_1$ tại $x_1 > 0$. Khi đó $k = \frac{y_1}{x_1^n}$, và
$$ y = y_1 \left(\frac{x}{x_1}\right)^n \qquad \text{với mọi } x > 0. $$
:::

::: proof
Phép đo cho $y_1 = k\,x_1^n$, nên $k = \frac{y_1}{x_1^n}$. Khi đó $y = \frac{y_1}{x_1^n}\,x^n = y_1\left(\frac{x}{x_1}\right)^n$.
:::

Dạng thứ hai là dạng nên dùng trong thực hành. Nó hoàn toàn không cần hằng số, chỉ cần tỉ số $\frac{x}{x_1}$ và số mũ.

::: example ex:fit-free-fall (Rơi tự do)
Galileo phát hiện rằng một vật rơi từ trạng thái đứng yên đi được một quãng đường tỉ lệ với bình phương của thời gian [@galilei1914]. Vậy $d = kt^2$. Một hòn đá thả từ một cây cầu rơi được $19.6$ mét trong 2 giây. Trong 3 giây nó rơi được $19.6 \cdot \left(\frac32\right)^2 = 44.1$ mét. Với $k = \frac{19.6}{4} = 4.9$, hòn đá rơi được lần lượt $4.9$, $14.7$, $24.5$ và $34.3$ mét trong bốn giây đầu tiên. Các quãng này tỉ lệ $1 : 3 : 5 : 7$, như Galileo đã quan sát, và các hiệu của chúng đều bằng $9.8$. Vậy bảng của $d$ có hiệu bậc hai không đổi, như @thm:fit-quadratic dự đoán.
:::

::: example ex:fit-inverse-square (Định luật nghịch đảo bình phương)
Một ngọn đèn phát ánh sáng đều theo mọi hướng. Ở khoảng cách $r$, ánh sáng tỏa ra trên một mặt cầu có diện tích $4\pi r^2$. Cùng một lượng ánh sáng đi qua mọi mặt cầu như thế, nên cường độ của nó trên mỗi mét vuông là
$$ I = \frac{P}{4\pi r^2}, $$
trong đó $P$ là công suất của ngọn đèn. Đây là một mô hình lũy thừa của $r$ với $k = -2$. Một ngọn đèn cho 400 lux ở $0.5$ mét thì cho $400 \cdot 3^{-2} \approx 44$ lux ở $1.5$ mét, xa gấp ba lần.
:::

## Định luật tăng trưởng và suy giảm

Một định luật nói về một tỉ lệ phần trăm cố định cho một mô hình hàm mũ, như [[compound-interest|lãi kép]] của S9 và các mô hình hàm mũ của S18.

::: proposition prop:fit-percent (Thay đổi theo tỉ lệ phần trăm không đổi)
Cho một đại lượng $Q$ thay đổi theo cùng một tỉ lệ phần trăm $p$ trong mỗi khoảng thời gian có độ dài $h$, sao cho $Q(t + h) = \left(1 + \frac{p}{100}\right) Q(t)$. Khi đó tại các thời điểm $t = 0, h, 2h, \dots$,
$$ Q(t) = Q(0) \cdot b^t \qquad \text{với } b = \left(1 + \frac{p}{100}\right)^{1/h}. $$
Với một sự giảm, $p$ âm.
:::

::: proof
Các giá trị $Q(0), Q(h), Q(2h), \dots$ lập thành một cấp số nhân có công bội $r = 1 + \frac{p}{100}$, nên $Q(jh) = Q(0)\,r^j$. Với $t = jh$ ta được $r^j = r^{t/h} = \left(r^{1/h}\right)^t = b^t$.
:::

Dùng $Q(0) \cdot b^t$ cả ở giữa các khoảng trọn vẹn là một giả thiết bổ sung. Nó phù hợp với dân số và các nguyên tử phóng xạ.

Isaac Newton phát biểu một định luật nguội đi năm 1701: một vật nóng nguội đi với tốc độ tỉ lệ với phần nhiệt độ của nó vượt quá nhiệt độ của môi trường xung quanh [@newton1701]. Nói theo tỉ lệ phần trăm, phần vượt quá mất cùng một phần của chính nó trong mỗi phút.

::: proposition prop:fit-newton (Định luật nguội đi của Newton)
Cho một vật nguội đi trong một căn phòng ở nhiệt độ $R$, và cho phần vượt quá $T - R$ của nó co lại theo cùng một thừa số $b$, với $0 < b < 1$, trong mỗi phút. Khi đó tại các phút trọn vẹn $t$,
$$ T(t) = R + (T_0 - R)\,b^t, $$
trong đó $T_0$ là nhiệt độ tại $t = 0$.
:::

::: proof
Phần vượt quá $E(t) = T(t) - R$ thỏa mãn $E(t + 1) = b\,E(t)$. Vậy $E(0), E(1), E(2), \dots$ là một cấp số nhân có công bội $b$, và $E(t) = E(0)\,b^t = (T_0 - R)\,b^t$. Cộng thêm $R$ ta được công thức.
:::

Mô hình của cốc cà phê trong @ex:fit-cooling có dạng này, với $R = 20$, $T_0 = 90$ và $b = 0.968$. Định luật giải thích vì sao ta đã phải trừ nhiệt độ phòng: định luật nói về phần vượt quá, không nói về nhiệt độ.

## Kiểm tra đơn vị

Hai vế của một mô hình phải có cùng đơn vị, và các số hạng của một tổng cũng vậy. Trong $d = 0.3v + 0.005v^2$, với $v$ tính bằng km/h, số $0.3$ có đơn vị mét trên km/h. Trong $a \cdot b^t$, thừa số $b$ thuộc về một khoảng thời gian: 3 phần trăm một năm là $b = 1.03$ mỗi năm, nhưng là $1.03^{1/12} \approx 1.0025$ mỗi tháng. Đầu vào của $\sin$ và $\log$ phải là một số thuần túy. Đơn vị thậm chí còn tìm ra được một định luật.

::: example ex:fit-pendulum (Một định luật từ đơn vị của nó)
Thời gian $T$ của một lần dao động của con lắc phụ thuộc vào chiều dài $L$ của nó, tính bằng mét, vào lực hút của trọng trường $g$, tính bằng mét trên giây bình phương, và không phụ thuộc vào gì khác. Giả sử $T = C\,L^p\,g^q$ với một số thuần túy $C$. Đơn vị cho
$$ \text{s} = \text{m}^p \cdot \text{m}^q\,\text{s}^{-2q}. $$
Giây cho $1 = -2q$, còn mét cho $0 = p + q$. Vậy $q = -\frac12$ và $p = \frac12$, và $T = C\sqrt{\frac{L}{g}}$. Như vậy đơn vị cho thấy một con lắc dài gấp bốn lần thì dao động chậm gấp hai lần. Vật lý tìm ra $C = 2\pi$ với các dao động nhỏ.
:::

## Mô hình tuần hoàn

Những tình huống lặp lại đòi hỏi một [[sinusoid|hàm sin tổng quát]]. Số giờ có ánh sáng ban ngày, độ cao của thủy triều và nhiệt độ trong một năm đều lên xuống với một chu kỳ cố định $P$. Một mô hình sin có dạng
$$ y = D + A\sin\left(\frac{2\pi}{P}(t - t_0)\right), $$
với đường trung bình $D$, [[amplitude|biên độ]] $A > 0$, chu kỳ $P$ và độ dịch $t_0$, như trong @sec:twf-waves.

::: proposition prop:fit-sine (Đọc một mô hình sin)
Mô hình sin ở trên có giá trị lớn nhất $D + A$ và giá trị nhỏ nhất $D - A$. Vậy
$$ D = \frac{\max + \min}{2}, \qquad A = \frac{\max - \min}{2}. $$
Nó cắt đường trung bình theo chiều đi lên tại $t = t_0$ và đạt giá trị lớn nhất một phần tư chu kỳ sau đó.
:::

::: proof
Hàm sin nhận các giá trị trong $[-1, 1]$, nên $y$ nhận các giá trị trong $[D - A, D + A]$. Cộng và trừ $D + A = \max$ và $D - A = \min$ cho ta $D$ và $A$. Tại $t = t_0$, đầu vào của hàm sin là 0, nơi hàm sin bằng 0 và đang đi lên, và tại $t = t_0 + \frac{P}{4}$ đầu vào là $\frac{\pi}{2}$, nơi hàm sin bằng 1.
:::

::: example ex:fit-daylight (Ánh sáng ban ngày ở London)
Ở London, ngày dài nhất có khoảng $16.6$ giờ ánh sáng ban ngày và ngày ngắn nhất khoảng $7.8$ giờ. Vậy $D = 12.2$ và $A = 4.4$. Chu kỳ là $P = 365$ ngày. Ngày và đêm dài bằng nhau vào điểm xuân phân, khoảng ngày thứ 80 của năm, nên $t_0 = 80$, và số giờ ánh sáng ban ngày vào ngày $t$ là
$$ H(t) = 12.2 + 4.4\sin\left(\frac{2\pi}{365}(t - 80)\right). $$
Vào ngày 1 tháng 5, ngày thứ 121, mô hình cho $12.2 + 4.4\sin(0.706) \approx 15.1$ giờ.
:::

@fig:fit-daylight thể hiện mô hình trong một năm. Giá trị lớn nhất của nó đến một phần tư chu kỳ sau ngày thứ 80, vào khoảng ngày thứ 171, cuối tháng Sáu.

::: figure fig:fit-daylight {fig=s24-fit-daylight width=0.85}
Mô hình sin của @ex:fit-daylight cho số giờ ánh sáng ban ngày ở London. Đường trung bình ở mức $12.2$ giờ, và sóng dao động $4.4$ giờ lên trên và xuống dưới nó.
:::

## Chọn một mô hình

Mô tả của một tình huống thường gọi tên họ hàm của mô hình của nó. Một tốc độ không đổi cho một đường thẳng, và một tốc độ thay đổi không đổi của tốc độ, như trong rơi tự do, cho một hàm bậc hai. Một tỉ lệ phần trăm không đổi cho một hàm mũ, và một phần vượt quá một mức nền co lại theo một tỉ lệ phần trăm không đổi cho $L + (y_0 - L)\,b^t$. Sự co giãn theo kích thước cho một mô hình lũy thừa, và một tình huống lặp lại cho một mô hình sin. Sự tăng trưởng bắt đầu như một hàm mũ rồi chững lại dưới một mức trần đòi hỏi [[logistic-function|mô hình logistic]] của @def:twf-logistic.

::: pitfall pit:fit-same-start (Các giá trị đầu không quyết định được)
Một thị trấn có 10 000 người. Một kế hoạch nói rằng nó tăng 500 người mỗi năm, và một kế hoạch khác nói rằng nó tăng 5 phần trăm mỗi năm. Cả hai đều cho 10 500 sau một năm. Sau 10 năm, chúng cho 15 000 và khoảng 16 300, và sau 30 năm, 25 000 và khoảng 43 200. Vài giá trị lúc đầu không thể phân biệt hai mô hình, nhưng nguyên nhân của sự tăng trưởng thì có thể. Hãy hỏi định luật là gì trước khi tin vào đường cong.
:::

::: check chk:fit-laws
1. Thể tích của một quả cầu tỉ lệ với lập phương của bán kính. Một quả cầu bán kính 3 cm có thể tích 113 cm³. Tìm thể tích của một quả cầu bán kính 6 cm.
2. Gọi tên họ hàm của một mô hình cho mỗi đại lượng. (a) Nước trong một bể được đổ đầy với 12 lít mỗi phút. (b) Một khoản nợ tăng 1 phần trăm mỗi tháng. (c) Độ cao của thủy triều. (d) Một tách trà nguội đi trong một căn phòng.
3. Một quần thể tăng 4 phần trăm mỗi năm. Tìm hệ số tăng trưởng của nó mỗi tháng.
4. Một mô hình sin có giá trị lớn nhất 25, giá trị nhỏ nhất 5 và chu kỳ 12 tháng. Tìm $D$ và $A$.
:::
