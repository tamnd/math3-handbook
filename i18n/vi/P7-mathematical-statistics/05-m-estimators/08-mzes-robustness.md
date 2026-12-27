---
title: "Tính bền vững"
source: content/P7-mathematical-statistics/05-m-estimators/08-mzes-robustness.md
source_hash: "1d518f54"
translator: agent
reviewed_by: ""
---

Một vài giá trị sai có thể làm một ước lượng thay đổi bao nhiêu? Từ đây trở đi, $\theta$ là một số thực, và $k$ là hằng số của ước lượng Huber.

## Ảnh hưởng của một giá trị

Cho $T$ là một ánh xạ từ các phân phối vào các số. Chẳng hạn, $T(P)$ là trung vị của $P$. Ước lượng là $T(P_n)$. **Hàm ảnh hưởng** của $T$ tại $P$ là đạo hàm
$$ \operatorname{IF}(x) = \lim_{t \downarrow 0} \frac{T((1 - t) P + t \delta_x) - T(P)}{t} , $$ {#eq:mzes-influence}
tại những $x$ mà đạo hàm này tồn tại, trong đó $\delta_x$ là phân phối có toàn bộ khối lượng tại $x$. Giá trị tuyệt đối lớn nhất $\sup_x \lvert \operatorname{IF}(x) \rvert$ của hàm này là **độ nhạy với sai số thô**. Frank Hampel đã đưa ra đường cong này [@hampel1974].

Cho $T(P)$ là một không điểm $\theta_0$ của $P \psi_\theta$. Ta tìm không điểm $\theta(t)$ của $(1 - t) P \psi_\theta + t \psi_\theta(x)$. Nếu $P \psi_\theta$ và $\psi_\theta(x)$ khả vi liên tục theo $\theta$ ở gần $\theta_0$, và $V \ne 0$, thì định lý hàm ẩn (@thm:implicit-function) cho một hàm khả vi $\theta(t)$ với $-V \theta'(0) + \psi_{\theta_0}(x) = 0$. Vậy $\operatorname{IF}(x) = V^{-1} \psi_{\theta_0}(x)$. Đây chính là hàm trong @eq:mzes-linear. Vậy với các ước lượng của Mục 5.4, phương sai của phân phối giới hạn là $P \operatorname{IF}^2$. Theo bảng dưới đây, công thức này cũng đúng cho trung vị và cho ước lượng Huber tại phân phối chuẩn tắc. Với một ánh xạ $T$ tổng quát, hàm ảnh hưởng không chứng minh được một phân phối giới hạn nào.

::: example ex:mzes-influence (Năm hàm ảnh hưởng tại phân phối chuẩn tắc)
Gọi $z = 0.6745$ là tứ phân vị trên của $N(0, 1)$. @fig:mzes-influence cho thấy năm hàm này.

| Ước lượng | $\operatorname{IF}(x)$ | Độ nhạy |
| --- | --- | --- |
| trung bình | $x$ | $\infty$ |
| trung vị | $\operatorname{sgn}(x) / (2 \varphi_0(0))$ | $1.253$ |
| trung bình cắt tỉa, $\alpha = \frac14$ | $2 \max(-z, \min(z, x))$ | $1.349$ |
| Huber, $k = 1.345$ | $\max(-k, \min(k, x)) / (2 \Phi(k) - 1)$ | $1.637$ |
| MAD | $\operatorname{sgn}(\lvert x \rvert - z) / (4 \varphi_0(z))$ | $0.787$ |

Với trung vị và $x > 0$, giá trị mới $\theta$ của trung vị thỏa mãn $(1 - t) \Phi(\theta) = \frac12$, nên $\theta \approx \frac{t}{2 \varphi_0(0)}$. Hàm ảnh hưởng của trung bình cắt tỉa bị cắt ở hai phía chứ không bằng $0$ ở phía ngoài, vì một giá trị ở xa làm dịch chuyển ngưỡng cắt.
:::

::: figure fig:mzes-influence {fig=p7-mzes-influence width=0.95 panels=2}
Các hàm ảnh hưởng tại $N(0, 1)$. (a) Bốn ước lượng của tâm: trung bình (đường mảnh đi qua mọi độ cao), trung vị (bậc thang), trung bình cắt tỉa một phần tư ở mỗi phía (nét đứt) và ước lượng Huber với $k = 1.345$ (nét đậm). (b) MAD, một ước lượng của tham số tỉ lệ.
:::

## Tỉ lệ dữ liệu sai

Thay $m$ trong số $n$ dữ liệu bằng các số tùy ý. Gọi $m$ là số nhỏ nhất mà với nó, ước lượng có thể trở nên không xác định hoặc có giá trị tuyệt đối lớn tùy ý. Điểm sụp đổ của ước lượng đối với dữ liệu này là $\frac mn$. Hampel đã nghiên cứu số này cho các phân phối [@hampel1971]. Ở đây, ước lượng Huber là tâm của khoảng gồm mọi không điểm của $\sum_i \max(-c, \min(c, x_i - \theta))$, với một ngưỡng cố định $c > 0$ hoặc với $c = 1.4826 \, k \operatorname{MAD}$. Nếu MAD bằng $0$, ta lấy trung vị.

::: proposition prop:mzes-breakdown (Các điểm sụp đổ) {lean="none: Mathlib có trung vị của một phân phối, nhưng không có điểm sụp đổ"}
Với mọi bộ $n$ dữ liệu, các điểm sụp đổ là:

1. trung bình: $\frac1n$; trung vị: $\lceil \frac n2 \rceil / n$; trung bình cắt tỉa của @def:desc-trimmed-mean: $(g + 1)/n$ với $g = \lfloor \alpha n \rfloor$;
2. MAD, với $n \ge 2$: $\lceil \frac n2 \rceil / n$. Nếu các dữ liệu đôi một khác nhau thì số nhỏ nhất các giá trị bị thay có thể làm MAD bằng $0$ là $\lfloor \frac n2 \rfloor$;
3. ước lượng Huber, với ngưỡng cố định hoặc với MAD: $\lceil \frac n2 \rceil / n$.
:::

::: proof
Gọi $a$ là giá trị lớn nhất của các $\lvert x_i \rvert$. Ta gọi các giá trị bị thay là xấu và các giá trị còn lại là tốt.

*Phần 1.* Một giá trị xấu có thể đưa trung bình đi xa không giới hạn. Nếu có $g$ giá trị xấu thì mỗi giá trị còn lại sau khi cắt tỉa nằm giữa hai giá trị tốt, nên trung bình cắt tỉa nằm trong $[-a, a]$. Nếu $g + 1$ giá trị bằng $t$ thì ít nhất một giá trị trong số đó còn lại, và trung bình cắt tỉa tăng theo $t$. Tương tự, trung vị nằm trong $[-a, a]$ nếu có ít hơn $\frac n2$ giá trị xấu. Với $\lceil \frac n2 \rceil$ giá trị bằng $t$, trung vị ít nhất là $\frac12 (t - a)$ khi $t \ge a$.

*Phần 2.* Với ít hơn $\frac n2$ giá trị xấu, trung vị nằm trong $[-a, a]$, và hơn một nửa các khoảng cách đến trung vị nhiều nhất là $2a$. Vậy MAD nhiều nhất là $2a$. Bây giờ cho $\lceil \frac n2 \rceil$ giá trị là $t, 2t, 3t, \ldots$ với $t$ lớn. Khi $n$ chẵn, trung vị nhiều nhất là $\frac12 (t + a)$ và ít nhất là $\frac12 (t - a)$, và mọi khoảng cách ít nhất là $\frac12 (t - a) - a$. Khi $n$ lẻ, trung vị là $t$, và tất cả các khoảng cách, trừ một, đều ít nhất là $t - a$. Trong cả hai trường hợp, MAD tăng theo $t$. MAD bằng $0$ khi và chỉ khi có hơn $\frac n2$ giá trị bằng trung vị. Với các dữ liệu đôi một khác nhau, muốn vậy phải có một giá trị tốt và $\lfloor \frac n2 \rfloor$ bản sao của nó.

*Phần 3.* Giả sử có $m < \frac n2$ giá trị xấu. Theo phần 2, MAD nhiều nhất là $2a$, nên ngưỡng $c$ bị chặn trong cả hai trường hợp. Với $\theta > a + c$, các số hạng tốt của tổng đều bằng $-c$, và tổng nhiều nhất là $-(n - m) c + m c < 0$. Phía bên kia cũng như vậy. Vậy mọi không điểm nằm trong $[-a - c, a + c]$. Nếu ngưỡng bằng $0$ thì trung vị nằm trong $[-a, a]$.

Bây giờ cho $\lceil \frac n2 \rceil$ giá trị bằng $t > 3a$. Nếu MAD bằng $0$ thì ước lượng là trung vị, và trung vị tăng theo $t$. Nếu MAD khác $0$, gọi $c > 0$ là ngưỡng và cho $\theta < \frac12 (t - a)$. Ghép mỗi giá trị tốt $x$ với một giá trị $t$ thành một cặp. Vì $t - \theta > \theta - x$, hai số hạng của một cặp có tổng ít nhất là $0$, và tổng này chỉ bằng $0$ nếu $x - \theta \le -c$. Vậy tổng trên toàn bộ dữ liệu ít nhất là $0$ với các $\theta$ này, và một không điểm $\theta < \frac12 (t - a)$ thỏa mãn $\theta \ge x + c > -a$. Do đó khoảng các không điểm kết thúc tại $\frac12 (t - a)$ hoặc xa hơn và bắt đầu sau $-a$. Tâm của khoảng này ít nhất là $\frac14 (t - 3a)$, và số này tăng theo $t$.
:::

Với MAD, cả hai hướng đều quan trọng: một tham số tỉ lệ bằng $0$ cũng vô dụng như một tham số tỉ lệ vô hạn, và trong dữ liệu làm tròn có nhiều giá trị bằng nhau.

## Tâm và tham số tỉ lệ cùng lúc

Trong thực tế, ta cũng phải ước lượng tham số tỉ lệ. Cho $\psi_1$ là hàm lẻ, cho $\psi_2$ là hàm chẵn, và cho $\theta$ và $\sigma$ là nghiệm của $P_n \psi_1(\frac{x - \theta}{\sigma}) = 0$ và $P_n \psi_2(\frac{x - \theta}{\sigma}) = 0$. Với một phân phối đối xứng quanh $\theta_0$, kỳ vọng của $\psi_1 \psi_2$ là $0$. Với các hàm trơn, các đạo hàm chéo trong $V$ là kỳ vọng của các hàm lẻ $u \psi_1'(u)$ và $\psi_2'(u)$, nên chúng cũng bằng $0$. Vậy $V$ và $S$ là các ma trận đường chéo, và sai số của tham số tỉ lệ không đi vào phân phối giới hạn của tâm. @exr:mzes-huber-scale chứng minh kết quả này cho ước lượng Huber với một ước lượng bất kỳ của tham số tỉ lệ có sai số cấp $1/\sqrt n$. Với các phân phối lệch, tham số tỉ lệ có thể có ảnh hưởng.

::: check chk:mzes-robustness
1. Với những $n$ nào thì điểm sụp đổ của trung vị đúng bằng $\frac12$?
2. Dữ liệu của Newcomb có $n = 66$. Trung bình cắt tỉa với $\alpha = 0.1$ chịu được bao nhiêu giá trị sai?
3. Một nửa của một mẫu các số đếm bằng $0$. Điều gì có thể xảy ra với MAD?
:::
