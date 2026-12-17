---
title: "Quy luật lũy thừa và đồ thị log-log"
source: content/S24-precalculus/11-fitting-models/03-fit-power-laws.md
source_hash: "013e02a3"
translator: agent
reviewed_by: ""
---

Trở lại với các hành tinh của câu hỏi mở đầu. Các khoảng cách $a$ của chúng không có bước đều, nên hiệu và tỉ số của bảng nói lên được ít điều. Các tỉ số $\frac{T}{a}$ là $0.62$, $0.85$, $1$, $1.23$, $2.28$ và $3.09$, nên $T$ không tỉ lệ với $a$. Quy luật hiện ra khi ta lấy lôgarit của cả hai đại lượng.

## Mô hình lũy thừa

::: definition def:fit-power-model (Mô hình lũy thừa)
Một **mô hình lũy thừa** là một hàm số
$$ y = a\,x^k \qquad \text{với } x > 0, $$
với các hằng số $a > 0$ và $k$. Số $k$ là *số mũ* của mô hình, và nó có thể âm hay là một phân số.
:::

Các hàm lũy thừa của @sec:twf-powers là các mô hình lũy thừa với $a = 1$. Diện tích của một hình vuông, $A = s^2$, và thể tích của một quả cầu, $V = \frac43\pi r^3$, là các mô hình lũy thừa với $k = 2$ và $k = 3$. Thời gian một lần dao động của con lắc là một mô hình lũy thừa của chiều dài với $k = \frac12$. Cường độ ánh sáng ở khoảng cách $r$ tính từ một ngọn đèn là một mô hình lũy thừa của $r$ với $k = -2$, như @sec:fit-laws chỉ ra.

Mô hình lũy thừa có một phép thử riêng. Một mô hình hàm mũ nhân $y$ với một thừa số cố định khi ta *cộng* một lượng cố định vào $x$. Một mô hình lũy thừa nhân $y$ với một thừa số cố định khi ta *nhân* $x$ với một thừa số cố định.

::: proposition prop:fit-scaling (Phép co giãn trong một mô hình lũy thừa)
Cho $y = a\,x^k$ và $t > 0$. Nếu $x$ được nhân với $t$ thì $y$ được nhân với $t^k$, bất kể giá trị của $x$. Đặc biệt, gấp đôi $x$ thì $y$ được nhân với $2^k$.
:::

::: proof
$a\,(tx)^k = a\,t^k x^k = t^k \cdot a\,x^k$, theo các quy tắc của lũy thừa.
:::

Vậy trong một bảng mà các giá trị $x$ lập thành một cấp số nhân, như $1, 2, 4, 8$, các giá trị $y$ của một mô hình lũy thừa cũng lập thành một cấp số nhân. Với $y = 2x^3$, chúng là $2, 16, 128, 1024$: mỗi lần gấp đôi $x$ thì $y$ được nhân với 8.

## Đồ thị log-log

::: definition def:fit-loglog (Đồ thị log-log)
Cho $(x_1, y_1), \dots, (x_n, y_n)$ là dữ liệu với mọi $x_i > 0$ và mọi $y_i > 0$. **Đồ thị log-log** của dữ liệu là hình vẽ các điểm $(\log x_i, \log y_i)$. Cả hai trục đều mang lôgarit.
:::

::: theorem thm:fit-loglog (Mô hình lũy thừa là đường thẳng trên đồ thị log-log)
Cho $a > 0$. Các điểm $(x, y)$ với $x > 0$ nằm trên đồ thị của mô hình lũy thừa $y = a\,x^k$ khi và chỉ khi các điểm $(\log x, \log y)$ nằm trên đường thẳng $Y = kX + c$ với $c = \log a$. Ngược lại, nếu chúng nằm trên đường thẳng $Y = kX + c$ thì $y = 10^c\,x^k$.
:::

::: proof
Theo quy tắc của tích và của lũy thừa, $\log\left(a\,x^k\right) = \log a + k\log x$. Vậy $y = a\,x^k$ cho $Y = kX + c$ với $X = \log x$, $Y = \log y$ và $c = \log a$. Ngược lại, nếu $\log y = k\log x + c$ thì $y = 10^{k\log x + c} = 10^c \cdot \left(10^{\log x}\right)^k = 10^c\,x^k$.
:::

Hệ số góc của đường thẳng là số mũ $k$, và độ cao của đường thẳng tại $X = 0$, tức là tại $x = 1$, là $\log a$. @fig:fit-powers thể hiện năm hàm lũy thừa. Trên các trục thông thường, chúng là những đường cong đi qua $(1, 1)$. Trên đồ thị log-log, chúng là những đường thẳng đi qua gốc tọa độ, và hệ số góc của chúng là số mũ của chúng.

::: figure fig:fit-powers {fig=s24-fit-powers width=0.9}
(a) Đồ thị của $x^{-1}$, $x^{1/2}$, $x$, $x^2$ và $x^3$ đều đi qua $(1, 1)$. (b) Trên đồ thị log-log, mỗi đồ thị là một đường thẳng qua gốc tọa độ, với hệ số góc $-1$, $\frac12$, 1, 2 hay 3.
:::

## Định luật thứ ba của Kepler

::: example ex:fit-kepler (Các hành tinh trên đồ thị log-log)
Lôgarit của các khoảng cách và chu kỳ của sáu hành tinh như sau.

| hành tinh | Sao Thủy | Sao Kim | Trái Đất | Sao Hỏa | Sao Mộc | Sao Thổ |
|---|---|---|---|---|---|---|
| $\log a$ | $-0.412$ | $-0.141$ | 0 | 0.183 | 0.716 | 0.979 |
| $\log T$ | $-0.618$ | $-0.211$ | 0 | 0.274 | 1.074 | 1.469 |

Đường thẳng đi qua Sao Thủy và Sao Thổ có hệ số góc
$$ k = \frac{1.469 - (-0.618)}{0.979 - (-0.412)} = \frac{2.087}{1.391} = 1.500. $$
Trái Đất nằm ở gốc tọa độ, nên đường thẳng đi qua $(0, 0)$, và $c = 0$. Theo @thm:fit-loglog mô hình là $T = a^{3/2}$. Bình phương hai vế ta được
$$ T^2 = a^3. $$
Với mỗi hành tinh, $T^2$ và $a^3$ khớp nhau với sai lệch không quá 0.3 phần trăm.
:::

Đây là định luật thứ ba của Kepler: bình phương của các chu kỳ tỉ lệ với lập phương của các khoảng cách. Ông tìm ra nó năm 1618 và công bố nó một năm sau [@oconnor1999ke]. @sec:fdx-orbits đã dùng nó để tìm chu kỳ của sao chổi Halley. @fig:fit-kepler thể hiện sáu hành tinh trên đường thẳng của chúng, cùng với Sao Thiên Vương và Sao Hải Vương, được tìm ra muộn hơn nhiều. Sao Thiên Vương có $a = 19.19$, và định luật dự đoán $19.19^{3/2} = 84.1$ năm, trong khi chu kỳ đo được là $84.0$ năm.

::: figure fig:fit-kepler {fig=s24-fit-kepler width=0.85}
Đồ thị log-log của các hành tinh. Sáu hành tinh mà Kepler biết nằm trên đường thẳng có hệ số góc $\frac32$ đi qua gốc tọa độ, và Sao Thiên Vương và Sao Hải Vương, vẽ bằng chấm rỗng, cũng vậy.
:::

## Phép co giãn trong tự nhiên

Các mô hình lũy thừa có số mũ là những phân số đơn giản đến từ hình học. Nếu một vật thể được phóng to theo thừa số $t$ theo mọi phương thì mỗi độ dài được nhân với $t$, mỗi diện tích được nhân với $t^2$ và thể tích được nhân với $t^3$. Vậy giữa các vật có cùng hình dạng, diện tích bề mặt là một mô hình lũy thừa của thể tích, $S = c\,V^{2/3}$.

::: example ex:fit-giant (Vì sao người khổng lồ sẽ gãy xương)
Galileo hỏi vì sao động vật và cây cối không thể lớn đến bất kỳ kích thước nào mà vẫn giữ cùng hình dạng [@galilei1914]. Một người khổng lồ cao gấp mười lần một người đàn ông, với cùng hình dạng, sẽ nặng gấp $10^3 = 1000$ lần. Xương của anh ta sẽ dày gấp mười lần, với tiết diện lớn gấp $10^2 = 100$ lần. Mỗi xentimét vuông xương sẽ chịu tải gấp $\frac{1000}{100} = 10$ lần, và xương sẽ gãy. Các động vật lớn có xương dày hơn so với kích thước của chúng.
:::

Tốc độ mà một động vật dùng năng lượng khi nghỉ, tức là tốc độ trao đổi chất $P$ của nó, phụ thuộc vào khối lượng $m$ của nó. Một cơ thể mất nhiệt qua bề mặt, nên ta có thể chờ đợi mô hình lũy thừa $P = a\,m^{2/3}$. Năm 1932 Max Kleiber so sánh dữ liệu của các động vật từ chuột đến bò đực trên một đồ thị log-log và thay vào đó tìm thấy một hệ số góc gần $\frac34$ [@kleiber1932].

::: example ex:fit-kleiber (Chuột nhắt và voi)
Định luật Kleiber thường được viết là $P \approx 70\,m^{3/4}$, với $m$ tính bằng kilôgam và $P$ tính bằng kilôcalo mỗi ngày. Với một con chuột nhắt nặng $0.02$ kg, nó cho $70 \cdot 0.02^{3/4} \approx 3.7$ kilôcalo mỗi ngày, và với một con voi nặng 4000 kg, nó cho khoảng $35\,000$. Con voi có khối lượng gấp $200\,000$ lần, nhưng theo @prop:fit-scaling nó chỉ dùng năng lượng gấp $200\,000^{3/4} \approx 9500$ lần. Tính trên mỗi kilôgam, con chuột đốt gấp $200\,000^{1/4} \approx 21$ lần con voi.
:::

::: pitfall pit:fit-straight-piece (Một khúc thẳng ngắn chứng minh được ít điều)
Trên một khoảng ngắn của $x$, nhiều đường cong trông thẳng trên đồ thị log-log, cũng như trên các trục thông thường. Dữ liệu trải trên một thừa số 2 của $x$ hầu như không kiểm tra được một mô hình lũy thừa. Các hành tinh của Kepler trải trên một thừa số 25 về khoảng cách, và các động vật của Kleiber trải trên một thừa số hơn $10\,000$ về khối lượng. Một mô hình hàm mũ cũng uốn lên trên trong một đồ thị log-log.
:::

## Đồ thị nào làm thẳng mô hình nào

Ba loại đồ thị kiểm tra ba họ hàm. Một đường thẳng trên các trục thông thường nghĩa là một mô hình tuyến tính, một đường thẳng trên đồ thị nửa lôgarit nghĩa là một mô hình hàm mũ, và một đường thẳng trên đồ thị log-log nghĩa là một mô hình lũy thừa. Trường hợp thứ tư hoàn chỉnh quy luật: một đường thẳng trên đồ thị của $y$ theo $\log x$ nghĩa là một mô hình $y = c + k\log x$, một mô hình lôgarit, trong đó nhân $x$ với một thừa số thì cộng một lượng cố định vào $y$.

| thay đổi của $x$ | thay đổi của $y$ | mô hình | đồ thị thẳng |
|---|---|---|---|
| cộng $h$ | cộng $d$ | $y = mx + c$ | $y$ theo $x$ |
| cộng $h$ | nhân với $r$ | $y = a\,b^x$ | $\log y$ theo $x$ |
| nhân với $t$ | nhân với $t^k$ | $y = a\,x^k$ | $\log y$ theo $\log x$ |
| nhân với $t$ | cộng $k\log t$ | $y = c + k\log x$ | $y$ theo $\log x$ |

::: check chk:fit-power-laws
1. Đồ thị log-log của một bộ dữ liệu nằm trên đường thẳng $\log y = 2\log x + 0.5$. Tìm mô hình.
2. Với $y = 5x^3$, $y$ thay đổi theo thừa số nào khi $x$ gấp đôi? Khi $x$ được nhân với 10?
3. Bảng có $x = 1, 2, 4, 8$ và $y = 3, 12, 48, 192$. Mô hình là hàm mũ hay lũy thừa? Tìm nó.
4. Một hành tinh quay quanh một ngôi sao giống Mặt Trời ở khoảng cách gấp 4 lần khoảng cách từ Trái Đất đến Mặt Trời. Tìm chu kỳ của nó.
:::
