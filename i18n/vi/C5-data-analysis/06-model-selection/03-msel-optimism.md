---
title: "Độ lạc quan của sai số huấn luyện"
source: content/C5-data-analysis/06-model-selection/03-msel-optimism.md
source_hash: "3db2b01e"
translator: agent
reviewed_by: ""
---

Sai số huấn luyện quá nhỏ vì mỗi giá trị khớp đã nhìn thấy biến đáp ứng của chính nó. Mục này đo xem nó nhỏ đi bao nhiêu, và biến câu trả lời thành một hiệu chỉnh: tiêu chuẩn Cp của Mallows.

## Sai số trong mẫu và độ lạc quan

Giữ thiết kế $x_1, \dots, x_n$ cố định, và cho $y_i = f(x_i) + \varepsilon_i$, trong đó các $\varepsilon_i$ không tương quan, có trung bình 0 và phương sai $\sigma^2$. Cho $y^0$ là một vectơ biến đáp ứng thứ hai tại cùng các điểm đó, độc lập với $y$ và có cùng phân phối. Phép khớp dùng $y$ và cho các giá trị khớp $\hat y_i = \hat f(x_i)$.

::: definition def:msel-optimism (Độ lạc quan)
Sai số trong mẫu của mô hình khớp là
$$ \operatorname{Err}_{\text{in}} = \frac{1}{n} \sum_{i=1}^n E\big[(y^0_i - \hat y_i)^2 \mid y\big] . $$
Ta gọi $\operatorname{op} = \operatorname{Err}_{\text{in}} - \overline{\operatorname{err}}$ là **độ lạc quan của sai số huấn luyện**, và trung bình $\omega = E\,\operatorname{op}$ của nó theo $y$ là độ lạc quan kỳ vọng.
:::

::: lean def:msel-optimism
:::

Sai số trong mẫu đòi hỏi các biến đáp ứng mới tại các điểm cũ, chứ không phải các điểm mới. Nó là mục tiêu đúng cho một thiết kế cố định, và là một chỉ dẫn tốt cho việc chọn mô hình nói chung.

::: theorem thm:msel-optimism (Độ lạc quan là một hiệp phương sai)
Nếu mỗi $\hat y_i$ có mômen bậc hai hữu hạn, thì
$$ \omega = \frac{2}{n} \sum_{i=1}^n \operatorname{Cov}(\hat y_i, y_i) . $$ {#eq:msel-optimism}
:::

::: proof
Đặt $f_i = f(x_i)$. Vì $y^0_i - f_i$ có trung bình 0 và độc lập với $\hat y_i$,
$$ E(y^0_i - \hat y_i)^2 = E(y^0_i - f_i)^2 + E(f_i - \hat y_i)^2 = \sigma^2 + E(f_i - \hat y_i)^2 . $$
Với biến đáp ứng cũ, $y_i - \hat y_i = \varepsilon_i + (f_i - \hat y_i)$, nên
$$ E(y_i - \hat y_i)^2 = \sigma^2 + E(f_i - \hat y_i)^2 - 2 E(\varepsilon_i \hat y_i) . $$
Vì $E\varepsilon_i = 0$, ta có $E(\varepsilon_i \hat y_i) = \operatorname{Cov}(\varepsilon_i, \hat y_i) = \operatorname{Cov}(y_i, \hat y_i)$. Trừ đẳng thức thứ hai khỏi đẳng thức thứ nhất, cộng theo $i$ và chia cho $n$.
:::

::: lean thm:msel-optimism
:::

Một mô hình khớp càng bám sát $y_i$ thì hiệp phương sai của $\hat y_i$ với $y_i$ càng lớn, và độ lạc quan càng lớn. Một mô hình khớp bỏ qua $y$ có $\omega = 0$.

## Bộ làm trơn tuyến tính và số bậc tự do

Với một bộ làm trơn tuyến tính tại các điểm thiết kế, $\hat y = S y$, trong đó ma trận $n \times n$ $S$ phụ thuộc vào thiết kế nhưng không phụ thuộc vào $y$. Ma trận mũ của bình phương tối thiểu là một ví dụ, và ma trận $H_\lambda$ của hồi quy ridge là một ví dụ khác.

::: proposition prop:msel-smoother-optimism (Độ lạc quan của một bộ làm trơn tuyến tính)
Nếu $\hat y = S y$ với một ma trận cố định $S$, thì $\omega = 2\sigma^2 \operatorname{tr}(S)/n$.
:::

::: proof
Ma trận hiệp phương sai của $y$ là $\sigma^2 I$, nên $\operatorname{Cov}(\hat y_i, y_i) = \sum_j S_{ij} \operatorname{Cov}(y_j, y_i) = \sigma^2 S_{ii}$. Cộng theo $i$ và dùng @thm:msel-optimism.
:::

::: lean prop:msel-smoother-optimism
:::

Vậy vết của $S$ đếm số tham số mà một phép khớp tuyến tính tiêu tốn. Với bình phương tối thiểu có $p$ cột, nó bằng $p$. Với hồi quy ridge, nó là số bậc tự do hiệu dụng của @def:rgl-effective-df. @eq:msel-optimism mở rộng cách đếm này cho mọi phép khớp, dưới dạng $\operatorname{df} = \sum_i \operatorname{Cov}(\hat y_i, y_i)/\sigma^2$.

## Tiêu chuẩn Cp của Mallows

::: definition def:msel-cp (Tiêu chuẩn Cp của Mallows)
Cho $\hat y = Sy$ là một bộ làm trơn tuyến tính, và cho $\hat\sigma^2$ là một ước lượng của $\sigma^2$. Khi đó **tiêu chuẩn Cp của Mallows** là
$$ C_p = \overline{\operatorname{err}} + \frac{2\hat\sigma^2}{n} \operatorname{tr} S . $$ {#eq:msel-cp}
:::

::: lean def:msel-cp
:::

Mallows viết tiêu chuẩn này dưới dạng $\operatorname{RSS}/\hat\sigma^2 - n + 2p$ với $p = \operatorname{tr} S$. Đại lượng này bằng $n/\hat\sigma^2$ nhân với Cp ở trên, trừ đi $n$, nên cả hai dạng chọn cùng một mô hình.

::: theorem thm:msel-cp-unbiased (Cp không chệch)
Nếu $\hat y = Sy$ với một ma trận cố định $S$ và $E\hat\sigma^2 = \sigma^2$, thì $E\,C_p = E\,\operatorname{Err}_{\text{in}}$.
:::

::: proof
Theo định nghĩa của độ lạc quan, $E\,\operatorname{Err}_{\text{in}} = E\,\overline{\operatorname{err}} + \omega$. Theo @prop:msel-smoother-optimism, $\omega = 2\sigma^2 \operatorname{tr}(S)/n = E\big[2\hat\sigma^2 \operatorname{tr}(S)/n\big]$, vì $\operatorname{tr} S$ là một số cố định.
:::

::: lean thm:msel-cp-unbiased
:::

Định lý chỉ đòi hỏi về trung bình của $\hat\sigma^2$. Nếu mô hình tuyến tính đúng với mô hình lớn nhất đang xét, thì $\hat\sigma^2 = \operatorname{RSS}/(n - p)$ của mô hình đó có trung bình $\sigma^2$, và ta dùng nó cho mọi mô hình nhỏ hơn.

Ta kiểm tra định lý trên thiết kế mô phỏng của @sec:msel-bias-variance với đa thức bậc 5 và $\sigma^2 = 0.25$ đã biết. Từ hạt giống 5 ta rút 2000 cặp vectơ biến đáp ứng $y$ và $y^0$. Trên các cặp này, trung bình của $C_p$ là 0.279 và trung bình sai số trên $y^0$ là 0.281. Sai số chuẩn của hiệu trung bình là 0.0017, nên hai giá trị trùng nhau trong phạm vi sai số mô phỏng. Phép kiểm thử `TestCpSimulation` kiểm tra điều này.

## Hồi quy ridge với các mẫu rượu vang

Chương 4 đã khớp hồi quy ridge với 1199 mẫu rượu vang huấn luyện, [[standardized-data|đã chuẩn hóa]] như trong @def:dmx-standardized của Chương 1, và đo nó trên 400 mẫu rượu vang kiểm tra. Hệ số chặn $\bar y$ cũng là một tham số được khớp, nên vết của bộ làm trơn là $1 + \operatorname{df}(\lambda)$. Với $\hat\sigma^2 = 0.416$ từ bình phương tối thiểu với mười một phép đo, @fig:msel-optimism theo dõi ba sai số dọc theo các trọng số $\lambda = 10^{k/20}$, $k = -40, \dots, 120$.

::: figure fig:msel-optimism {fig=c5-msel-optimism width=0.85}
Hồi quy ridge trên 1199 mẫu rượu vang huấn luyện: sai số huấn luyện, sai số kiểm tra trên 400 mẫu rượu vang kiểm tra và tiêu chuẩn Cp của Mallows theo số bậc tự do hiệu dụng. Sai số huấn luyện giảm suốt cho đến bình phương tối thiểu. Cp luôn ở gần sai số kiểm tra và nhỏ nhất tại $\operatorname{df} = 10.2$.
:::

Tại $\lambda = 10^6$ mô hình khớp gần như là $\bar y$: sai số huấn luyện là 0.656 và sai số kiểm tra 0.634. Tại $\lambda = 10^{-2}$ mô hình khớp gần như là bình phương tối thiểu, với sai số kiểm tra 0.436, cao hơn sai số huấn luyện 0.024. Khoảng cách này là ngoài mẫu, vì các mẫu rượu vang kiểm tra là các điểm mới. Giá trị $2\hat\sigma^2 \cdot 12/1199 = 0.008$ là độ lạc quan trong mẫu, ứng với các biến đáp ứng mới tại cùng các hàng, nên hai con số đo những thứ khác nhau.

Cp nhỏ nhất tại $\lambda = 35.5$ với $\operatorname{df} = 10.2$. Tại đó nó bằng 0.420, sai số huấn luyện là 0.412 và sai số kiểm tra 0.433. Đây là lựa chọn của @sec:rgl-choose. Việc đếm hệ số chặn cộng hằng số $2\hat\sigma^2/n$ vào Cp, nên nó không làm dịch chuyển điểm nhỏ nhất. Sai số kiểm tra nhỏ nhất trên đường đi, 0.430 tại $\operatorname{df} = 8.07$, nằm ngoài tầm với của mọi quy tắc trung thực, vì nó dùng tập kiểm tra.

::: check chk:msel-optimism
1. Một mô hình khớp đặt $\hat y = y$. Sai số huấn luyện, vết và độ lạc quan của nó là gì?
2. Vì sao @thm:msel-cp-unbiased không còn đúng với lasso khi thay $\operatorname{tr} S$ bằng số hệ số khác không, ít nhất là với chứng minh đã cho ở đây?
3. Cp của hai mô hình chênh nhau 0.001 với $n = 1199$ và $\hat\sigma^2 = 0.416$. Bạn có chọn mô hình có Cp nhỏ hơn không?
:::
