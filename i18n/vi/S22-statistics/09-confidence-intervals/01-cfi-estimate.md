---
title: "Ước lượng và biên sai số"
source: content/S22-statistics/09-confidence-intervals/01-cfi-estimate.md
source_hash: "41b0d025"
translator: agent
reviewed_by: ""
---

Một thống kê ước lượng một tham số. Tỉ lệ mẫu $\hat{p}$ ước lượng $p$, và trung bình mẫu $\bar{x}$ ước lượng $\mu$. Một con số đơn lẻ như vậy là một ước lượng điểm. Theo Chương 8, nó gần như không bao giờ đúng hoàn toàn. Một báo cáo tốt nói rõ nó có thể cách sự thật bao xa.

## Biên sai số

::: definition def:cfi-margin (Biên sai số)
Giả sử một thống kê có phân phối mẫu chuẩn, có tâm tại tham số, với sai số chuẩn $\operatorname{SE}$. **Biên sai số** ở mức 95% là $1.96\operatorname{SE}$. Một ước lượng được báo cáo dưới dạng “ước lượng $\pm$ biên sai số”.
:::

Theo @prop:sdi-95, thống kê cách tham số không quá một biên sai số trong 95% tất cả các mẫu. Vậy biên sai số đo độ lớn của sai số mà sự ngẫu nhiên có thể gây ra trong một mẫu, nếu ta bỏ qua 5% số mẫu hiếm gặp.

::: example ex:cfi-poll-margin (Một cuộc thăm dò 1000 người)
Một cuộc thăm dò hỏi ngẫu nhiên 1000 cử tri, và $\hat{p} = 0.52$. Theo Chương 8, $\operatorname{SE}(\hat{p}) = \sqrt{\frac{p(1 - p)}{n}}$. Ta không biết $p$, nên ta đặt $\hat{p}$ vào chỗ của nó:
$$ \sqrt{\frac{0.52 \cdot 0.48}{1000}} \approx 0.0158 , \qquad 1.96 \cdot 0.0158 \approx 0.031 . $$
Báo cáo là “52% $\pm$ 3.1 điểm phần trăm”.
:::

Một sai số chuẩn có $\hat{p}$ thay cho $p$ là một sai số chuẩn ước lượng. Với các mẫu lớn, hai giá trị này gần nhau, vì $\hat{p}$ gần $p$. Chẳng hạn, với $p = 0.5$ và $n = 1000$, giá trị $\hat{p} = 0.52$ cho 0.0158, và giá trị thật cũng là 0.0158.

## Ước lượng không bị chệch

Một ước lượng tốt thì đúng khi tính trung bình. Chương 8 đã chứng minh điều này cho hai thống kê: $E(\hat{p}) = p$ và $E(\bar{x}) = \mu$.

::: definition def:cfi-unbiased (Ước lượng không chệch)
Một thống kê $T$ là một **ước lượng không chệch** của một tham số $\theta$ nếu $E(T) = \theta$ với mọi tổng thể thuộc loại đang nghiên cứu. Nếu không, hiệu $E(T) - \theta$ là độ chệch của $T$.
:::

Vậy $\hat{p}$ và $\bar{x}$ là không chệch. Chương 3 tính độ lệch chuẩn mẫu $s$ với số chia $n - 1$, chứ không phải $n$. Lý do là định lý sau.

::: theorem thm:cfi-variance-unbiased (Số chia n - 1)
Cho $X_1, \ldots, X_n$ với $n \ge 2$ là các giá trị của một mẫu ngẫu nhiên có hoàn lại từ một tổng thể có trung bình $\mu$ và độ lệch chuẩn $\sigma$, và cho $\bar{x}$ là trung bình của chúng. Khi đó
$$ E\left(\frac{(X_1 - \bar{x})^2 + \cdots + (X_n - \bar{x})^2}{n - 1}\right) = \sigma^2 . $$
Vậy $s^2$ là một ước lượng không chệch của $\sigma^2$.
:::

::: proof
Viết $X_i - \mu = (X_i - \bar{x}) + (\bar{x} - \mu)$ và bình phương:
$$ \sum_i (X_i - \mu)^2 = \sum_i (X_i - \bar{x})^2 + 2(\bar{x} - \mu)\sum_i (X_i - \bar{x}) + n(\bar{x} - \mu)^2 . $$
Tổng ở giữa là $\sum_i X_i - n\bar{x} = 0$. Vậy $\sum_i (X_i - \bar{x})^2 = \sum_i (X_i - \mu)^2 - n(\bar{x} - \mu)^2$. Mỗi $(X_i - \mu)^2$ có giá trị kỳ vọng $\sigma^2$ theo @prop:sdi-one-draw, và $E\big((\bar{x} - \mu)^2\big) = \operatorname{Var}(\bar{x}) = \frac{\sigma^2}{n}$ theo @thm:sdi-mean. Theo tính tuyến tính của kỳ vọng, $E\left(\sum_i (X_i - \bar{x})^2\right) = n\sigma^2 - \sigma^2 = (n - 1)\sigma^2$. Chia cho $n - 1$.
:::

Các giá trị trong một mẫu nằm gần trung bình $\bar{x}$ của chính chúng hơn là gần $\mu$, nên tổng bình phương quanh $\bar{x}$ tính trung bình là quá nhỏ. Số chia $n - 1$ hiệu chỉnh điều này một cách chính xác.

::: example ex:cfi-two-values (Một phép kiểm tra nhỏ)
Một tổng thể có hai phần tử, với các giá trị 0 và 2. Khi đó $\mu = 1$ và $\sigma^2 = 1$. Một mẫu cỡ 2 có hoàn lại là $(0, 0)$, $(0, 2)$, $(2, 0)$ hoặc $(2, 2)$, mỗi mẫu với xác suất $\frac14$. Các giá trị của $s^2$ là 0, 2, 2 và 0, với trung bình 1. Với số chia 2 thay cho 1, ta sẽ được 0, 1, 1 và 0, với trung bình 0.5. Các giá trị của $s$ là 0, $\sqrt2$, $\sqrt2$ và 0, với trung bình $\frac{\sqrt2}{2} \approx 0.71$, nhỏ hơn $\sigma = 1$.
:::

Dòng cuối cho thấy bản thân $s$ không phải là ước lượng không chệch của $\sigma$, dù $s^2$ là ước lượng không chệch của $\sigma^2$. Với các mẫu lớn, độ chệch của $s$ là nhỏ.

## Biên sai số bao gồm những gì

Biên sai số tính đến một loại sai số: sai số ngẫu nhiên của một mẫu ngẫu nhiên. Nó không tính đến sai lệch. Nếu một cuộc thăm dò chỉ hỏi những người có điện thoại bàn ở nhà, hoặc nếu một nửa số người không trả lời, mẫu có thể cách xa tổng thể theo một cách mà không công thức nào thấy được. Chương 1 mô tả các lỗi này: [[selection-bias|sai lệch chọn mẫu]] và [[nonresponse-bias|sai lệch do không trả lời]].

::: pitfall
Một cuộc thăm dò báo cáo “$\pm 3$ điểm” không hứa rằng nó cách sự thật không quá 3 điểm. Lời hứa chỉ đúng với một mẫu ngẫu nhiên, và ngay cả khi đó cũng chỉ ở xấp xỉ 95% tất cả các mẫu. Một cuộc thăm dò có sai lệch với 100000 người có biên sai số rất nhỏ mà vẫn có thể cách xa sự thật.
:::

::: example ex:cfi-mean-margin (Số giờ ngủ)
Trong một cuộc khảo sát giả định, 64 học sinh được chọn ngẫu nhiên cho biết số giờ ngủ của mình. Trung bình là $\bar{x} = 7.1$ giờ, và độ lệch chuẩn mẫu là $s = 1.2$ giờ. Sai số chuẩn ước lượng của $\bar{x}$ là $\frac{1.2}{\sqrt{64}} = 0.15$ giờ, nên biên sai số là $1.96 \cdot 0.15 \approx 0.29$ giờ. Báo cáo là “7.1 giờ $\pm$ 0.29 giờ”.
:::

::: check chk:cfi-estimate
1. Một cuộc khảo sát ngẫu nhiên 400 người cho thấy 25% trong số họ có xe đạp. Tìm biên sai số.
2. Một cuộc khảo sát 1000 người chỉ được làm trên các con phố ở trung tâm một thành phố vào buổi trưa. Nó báo cáo một biên sai số 3 điểm. Biên sai số không bao gồm điều gì?
3. Một mẫu gồm 100 giá trị có $\bar{x} = 52$ và $s = 10$. Tìm biên sai số của $\bar{x}$.
:::
