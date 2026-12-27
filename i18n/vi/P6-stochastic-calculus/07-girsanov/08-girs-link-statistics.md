---
title: "Liên hệ: hàm hợp lý của một độ trôi"
source: content/P6-stochastic-calculus/07-girsanov/08-girs-link-statistics.md
source_hash: "4d69d5bd"
translator: agent
reviewed_by: ""
---

Mục này đọc định lý Girsanov như một phát biểu của P2 Thống kê. Không có phần nào về sau phụ thuộc vào mục này.

## Một hàm hợp lý trên không gian các quỹ đạo {#sec:girs-likelihood link=P2}

Giả sử ta quan sát một quỹ đạo $X_t = \theta t + B_t$ trên $[0, T]$, với một độ trôi chưa biết $\theta \in \mathbb{R}$. Gọi $\mathbb{P}_\theta$ là phân phối của nó trên $C[0, T]$. Không có độ đo Lebesgue trên không gian các quỹ đạo, nên hàm hợp lý của @def:mle-likelihood cần một độ đo tham chiếu khác. Hãy lấy $\mathbb{P}_0$, tức độ đo Wiener. Theo @ex:girs-constant-drift,
$$ \frac{d\mathbb{P}_\theta}{d\mathbb{P}_0}(X) = \exp\Big( \theta X_T - \frac{\theta^2 T}{2} \Big) , $$ {#eq:girs-likelihood}
và đây là hàm hợp lý của $\theta$. Nó chỉ phụ thuộc vào quỹ đạo qua $X_T$, nên giá trị cuối là một thống kê đủ: khi biết $X_T$, quỹ đạo là một cầu Brown có phân phối không phụ thuộc vào $\theta$.

Hàm log hợp lý $\theta X_T - \theta^2 T/2$ là một parabol theo $\theta$, đạt giá trị lớn nhất tại
$$ \hat\theta = \frac{X_T}{T} , $$ {#eq:girs-mle}
tức ước lượng hợp lý cực đại của @def:mle-mle. Dưới $\mathbb{P}_\theta$ nó bằng $\theta + B_T/T$, có phân phối chuẩn với trung bình $\theta$ và phương sai $1/T$ (@exr:girs-mle). Hàm điểm là $X_T - \theta T$, có phương sai $T$, nên thông tin Fisher của quỹ đạo là $T$ (@def:mle-fisher-information). Cận Cramér-Rao $1/T$ của @thm:mle-cramer-rao đạt được. @fig:girs-likelihood cho thấy hàm log hợp lý của một quỹ đạo.

::: figure fig:girs-likelihood {fig=p6-girs-likelihood width=0.95}
(a) Một quỹ đạo của $X_t = 0.5 t + B_t$ trên $[0, 10]$. (b) Hàm log hợp lý $\theta X_{10} - 5 \theta^2$ của nó như một hàm của $\theta$, với điểm cực đại tại $\hat\theta = X_{10}/10$ (dấu chấm) và độ trôi thật $0.5$ (đường nét đứt).
:::

Hàm `DriftEstimates` của `examples/P6/girsanov` rút $10000$ giá trị của $\hat\theta$ với $\theta = 0.5$ và ba độ dài quan sát, với hạt giống $76$.

| $T$ | trung bình của $\hat\theta$ | phương sai của $\hat\theta$ | $1/T$ |
|---|---|---|---|
| $1$ | $0.5086$ | $1.0109$ | $1$ |
| $10$ | $0.5027$ | $0.1011$ | $0.1$ |
| $100$ | $0.5009$ | $0.0101$ | $0.01$ |

Ba dòng này đổi thang cùng $10000$ giá trị chuẩn tắc theo hệ số $1/\sqrt T$, nên chúng không phải là ba lần kiểm tra độc lập.

Chỉ độ dài $T$ có ích. Quan sát cùng một khoảng ở thang mịn hơn không thêm được gì, vì hàm hợp lý chỉ dùng $X_T$. Phương sai của nhiễu có hành vi ngược lại. Nếu $X = \theta t + \sigma B$ thì các phân phối ứng với hai giá trị khác nhau của $\sigma$ kỳ dị lẫn nhau, như với $B$ và $2B$ trong Mục 7.3. Các tổng bình phương số gia theo một lưới mịn cho đúng $\sigma^2 T$, không có sai số. Vậy trên một khoảng hữu hạn, hệ số khuếch tán được biết chính xác từ một quỹ đạo, còn độ trôi chỉ được biết với sai số cỡ $T^{-1/2}$.

Độ phân kỳ Kullback-Leibler của @def:mle-kl giữa hai độ trôi là trung bình của log tỉ số hợp lý,
$$ \mathbb{E}_\theta \log \frac{d\mathbb{P}_\theta}{d\mathbb{P}_{\theta'}} = (\theta - \theta') \, \mathbb{E}_\theta X_T - \frac{(\theta^2 - \theta'^2) T}{2} = \frac{(\theta - \theta')^2 T}{2} . $$
Với một phép tịnh tiến tổng quát $h$ thuộc không gian Cameron-Martin, độ phân kỳ là $\frac12 \int_0^1 h'(s)^2 \, ds$ (@exr:girs-entropy). Cũng tỉ số hợp lý ấy, với một độ trôi phụ thuộc vào trạng thái, là điểm xuất phát của thống kê cho các quá trình khuếch tán [@kutoyants2004].
