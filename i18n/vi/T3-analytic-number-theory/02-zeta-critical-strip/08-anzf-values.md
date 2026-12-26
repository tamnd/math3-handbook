---
title: "Các giá trị đặc biệt và dấu"
source: content/T3-analytic-number-theory/02-zeta-critical-strip/08-anzf-values.md
source_hash: "9e175de1"
translator: agent
reviewed_by: ""
---

Còn hai điều chưa xong: giá trị $\zeta'(0)$ trong hằng số $B$, và một chứng minh rằng không có không điểm nào nằm thấp hơn không điểm đầu tiên mà ta thấy.

## Các giá trị trên đường thẳng thực

::: proposition prop:anzf-zeta-prime-zero (Các giá trị tại 0)
$\zeta(0) = -\frac12$ và $\zeta'(0) = -\frac12 \log 2\pi$.
:::

::: proof
Giá trị thứ nhất có trong @ex:anzf-zero-value. Với giá trị thứ hai, lấy đạo hàm @eq:anzf-zeta-first tại $s = 0$. Số hạng đầu cho $-1$. Số hạng cuối là $\frac{s (s + 1)}{2}$ nhân với một hàm chỉnh hình, và thừa số này triệt tiêu tại $0$ với đạo hàm $\frac12$. Vậy $\zeta'(0) = -1 + \frac12 J$ với $J = \int_1^\infty \frac{\{x\} - \{x\}^2}{x^2} \, dx$. Cùng tích phân đó có trong công thức Stirling. Trong @eq:anzf-stirling, phép tịnh tiến $x \mapsto x - 1$ cho $R(1) = \frac12 J$. Vì $\log \Gamma(1) = 0$, công thức tại $z = 1$ nói rằng $0 = -1 + \frac12 \log 2\pi + \frac12 J$. Vậy $\zeta'(0) = -1 + 1 - \frac12 \log 2\pi$.
:::

Trên $(0, 1)$ hàm zeta nhận giá trị âm. Với $K = 0$ và $N = 1$, phần dư trong @eq:anzf-zeta-em nằm giữa $0$ và $\frac\sigma{12}$, nên
$$ \zeta(\sigma) \le \frac{1}{\sigma - 1} + \frac12 + \frac{\sigma}{12} < -1 + \frac12 + \frac1{12} < 0 \qquad (0 < \sigma < 1) . $$ {#eq:anzf-negative}
Chẳng hạn, $\zeta(\frac12) = -1.4603545\ldots$ Vậy một không điểm không tầm thường không bao giờ là số thực.

Tại các số nguyên chẵn dương, $\zeta(2k)$ là một bội hữu tỉ của $\pi^{2k}$ theo @eq:gz-zeta-even, và tại các số nguyên âm các giá trị là hữu tỉ (@prop:gz-zeta-bernoulli). Tại các số nguyên lẻ $3, 5, 7, \dots$ người ta chưa biết công thức nào như vậy. Công thức @eq:anzf-zeta-em với $N = 10$ và $K = 5$ cho $\zeta(3) = 1.2020569031596$ với sai số dưới $2 \cdot 10^{-14}$. Apéry chứng minh rằng $\zeta(3)$ là vô tỉ [@apery1979]. Ta nêu điều này không kèm chứng minh. Tính đến tháng 12 năm 2026, chưa có chứng minh nào đã được bình duyệt cho thấy $\zeta(5)$ là vô tỉ. Một bản thảo của OpenAI, đề ngày 9 tháng 12 năm 2026, tuyên bố rằng $\pi, \zeta(3), \zeta(5), \zeta(7), \dots$ độc lập đại số [@openai2026q], và chương này không dùng đến nó.

## Không có không điểm nào dưới độ cao 14

Một lần đổi dấu cho thấy một không điểm. Làm sao chứng minh rằng một miền không có không điểm nào? Tổng theo các không điểm là $0.0230957\ldots$, mọi số hạng của nó đều dương, và một không điểm ở độ cao nhỏ sẽ đóng góp một số hạng lớn. Vậy vài không điểm đã biết không để lại chỗ cho một không điểm thấp.

::: proposition prop:anzf-no-low-zero (Không có không điểm thấp)
$\zeta$ không có không điểm không tầm thường $\rho$ nào với $|\gamma_\rho| \le 14$.
:::

::: proof
Ta tìm mười không điểm ở trên độ cao $14$ và trừ các số hạng của chúng khỏi tổng. Các không điểm ở dưới $14$ sẽ xuất hiện ít nhất hai cái một lúc, và hai cái là quá nhiều.

*Bước 1: mười không điểm.* Hàm Hardy $Z(t) = e^{i\vartheta(t)} \zeta(\frac12 + it)$ của @eq:gz-hardy-z nhận giá trị thực. Góc của nó là $\vartheta(t) = \operatorname{Im} \log\Gamma(\frac14 + \frac{it}{2}) - \frac t2 \log \pi$. Chúng tôi đã tính $Z(t)$ tại mười một điểm.

| $t$ | $14$ | $14.2$ | $21.1$ | $25.1$ | $30.5$ | $33$ |
|---|---|---|---|---|---|---|
| $Z(t)$ | $-0.106$ | $0.052$ | $-0.088$ | $0.124$ | $-0.096$ | $0.091$ |

| $t$ | $37.6$ | $41$ | $43.4$ | $48.1$ | $49.8$ |
|---|---|---|---|---|---|
| $Z(t)$ | $-0.027$ | $0.120$ | $-0.137$ | $0.142$ | $-0.037$ |

Các giá trị của $\zeta$ có được từ @eq:anzf-zeta-em với $N = 20$ và $K = 6$, và cận cho sai số nhỏ hơn $2 \cdot 10^{-6}$ tại mọi điểm. Góc có được từ số hạng chính của @eq:anzf-stirling tại $z = \frac14 + \frac{it}{2}$. Theo @eq:anzf-stirling-bound với $\delta = \frac\pi2$, sai số của nó không vượt quá $\frac{1}{6|z|} \le 0.024$. Một sai số của góc làm giá trị thay đổi không quá sai số đó nhân với $|\zeta(\frac12 + it)|$. Vậy mỗi dấu trong bảng đã được chứng minh.

Các dấu xen kẽ nhau. Vậy $Z$ có một không điểm giữa hai điểm kề nhau bất kỳ, và $\zeta$ có mười không điểm khác nhau trên đường tới hạn. Nếu $p$ là đầu mút phải của khoảng chứa nó, thì một không điểm $\frac12 + i\gamma_\rho$ và liên hợp của nó đóng góp $\frac{1}{1/4 + \gamma_\rho^2} \ge \frac{1}{1/4 + p^2}$ vào tổng của các $\operatorname{Re} \frac1\rho$. Mười đầu mút phải $14.2, 21.1, \dots, 49.8$ cho tổng cộng ít nhất là $0.01344$. Theo @eq:anzf-b-sum và @eq:anzf-b-value, tổng theo mọi không điểm nhỏ hơn $0.02310$. Vậy tất cả các không điểm còn lại đóng góp tổng cộng ít hơn $0.00966$.

*Bước 2: các không điểm trên đường tới hạn ở dưới 14.* Tại $s = \frac12 + it$ ta có $s (s - 1) = -(\frac14 + t^2)$, và @eq:anzf-xi cho
$$ \xi\big( \tfrac12 + it \big) = -\tfrac12 \big( \tfrac14 + t^2 \big) \, \pi^{-1/4} \, \big| \Gamma\big( \tfrac14 + \tfrac{it}{2} \big) \big| \, Z(t) . $$ {#eq:anzf-xi-hardy}
Vậy $\xi(\frac12 + 14i) > 0$, vì $Z(14) < 0$. Ngoài ra $\xi(\frac12) > 0$, vì $\zeta(\frac12) < 0$. Một hàm thực đổi dấu đúng tại các không điểm cấp lẻ của nó. Vậy số các không điểm với $0 < t < 14$, đếm theo cấp của chúng, là số chẵn. Nếu số này khác $0$, thì có ít nhất hai không điểm, và cùng với các liên hợp chúng đóng góp ít nhất là $\frac{2}{1/4 + 14^2} = 0.01019\ldots$ Số này lớn hơn $0.00966$. Vậy không có không điểm nào như thế.

*Bước 3: các không điểm ngoài đường tới hạn.* Cho $\rho = \beta_\rho + i\gamma_\rho$ là một không điểm như vậy với $|\gamma_\rho| \le 14$. Theo @eq:anzf-negative, nó không phải là số thực. Vậy theo @prop:anzf-zeros có bốn không điểm khác nhau $\beta_\rho \pm i\gamma_\rho$ và $1 - \beta_\rho \pm i\gamma_\rho$. Chúng đóng góp
$$ \frac{2\beta_\rho}{\beta_\rho^2 + \gamma_\rho^2} + \frac{2 (1 - \beta_\rho)}{(1 - \beta_\rho)^2 + \gamma_\rho^2} \ge \frac{2\beta_\rho + 2 (1 - \beta_\rho)}{1 + \gamma_\rho^2} \ge \frac{2}{197} = 0.01015\ldots $$
Số này lớn hơn $0.00966$, nên không có không điểm nào như thế.
:::

Không điểm đầu tiên nằm tại $14.1347\ldots$ Chứng minh không dùng bảng không điểm nào, chỉ dùng mười một giá trị của $\zeta$ với các sai số đã được chứng minh. Mục 7.3 đếm các không điểm tới một độ cao tùy ý bằng nguyên lý acgumen.

::: check chk:anzf-values
1. Giả sử ta chỉ biết rằng $\zeta$ có không điểm ở gần $14.13$. Khi đó Bước 3 cho cận nào của $|\gamma_\rho|$ với các không điểm nằm ngoài đường tới hạn?
2. Vì sao chứng minh này cần các số hạng $\operatorname{Re} \frac1\rho$ dương?
3. $\zeta(\sigma)$ có dấu gì trên $(1, \infty)$, $(0, 1)$ và $(-2, 0)$?
:::
