---
title: Ước lượng hợp lý cực đại
source: content/P2-statistics/04-maximum-likelihood/02-mle-estimators.md
source_hash: "5caebe9b"
translator: agent
reviewed_by: ""
---

Hàm hợp lý xếp hạng các giá trị của tham số theo mức độ chúng giải thích dữ liệu. Giá trị tốt nhất trong bảng xếp hạng đó là giá trị ước lượng tự nhiên. R. A. Fisher đưa ra phương pháp này năm 1922 [@fisher1922; @aldrich1997], và ngày nay nó là phương pháp ước lượng mặc định trong hầu hết thống kê.

## Định nghĩa

::: definition def:mle-mle (Ước lượng hợp lý cực đại)
Cho $L_n$ là hàm hợp lý của một mô hình với không gian tham số $\Theta$. Một **giá trị ước lượng hợp lý cực đại** là một giá trị $\hat\theta \in \Theta$ với
$$ L_n(\hat\theta) = \sup_{\theta \in \Theta} L_n(\theta) . $$
Khi một giá trị như vậy tồn tại với mọi mẫu có thể và được chọn theo một quy tắc cố định $\hat\theta = t(x)$, [[estimator|ước lượng]] $\hat\theta_n = t(X)$ là một **ước lượng hợp lý cực đại** của $\theta$, viết tắt là MLE.
:::

::: lean def:mle-mle
:::

Định nghĩa đòi hỏi một cực đại toàn cục. Nó không nói rằng cực đại tồn tại hay duy nhất. Cả hai điều đều có thể không đúng, và @pit:mle-may-not-exist cho thấy vì sao. Khi $\Theta$ là một tập mở, $\ell_n$ khả vi và $\hat\theta$ là một cực đại ở bên trong, gradient của $\ell_n$ triệt tiêu tại $\hat\theta$. Điều này cho các phương trình hợp lý $\nabla \ell_n(\theta) = 0$. Một nghiệm của các phương trình này là một [[critical-point|điểm tới hạn]]. Nó là MLE chỉ khi nó là một cực đại toàn cục, điều mà ta kiểm tra riêng.

::: example ex:mle-bernoulli
Cho $x_1, \dots, x_n$ là các quan sát Bernoulli với $s = \sum x_i$ lần thành công và $0 < s < n$. Khi đó $\ell_n(p) = s \ln p + (n - s)\ln(1 - p)$ trên $(0, 1)$, và
$$ \ell_n'(p) = \frac{s}{p} - \frac{n - s}{1 - p} , \qquad \ell_n''(p) = -\frac{s}{p^2} - \frac{n - s}{(1-p)^2} < 0 . $$
Đạo hàm triệt tiêu tại $\hat p = \frac sn$. Đạo hàm cấp hai âm ở mọi nơi, nên $\ell_n$ lõm ngặt và $\hat p$ là cực đại duy nhất của nó. Khi $s = 0$, $L_n(p) = (1-p)^n$ lớn nhất tại $p = 0$, và khi $s = n$ nó lớn nhất tại $p = 1$. Trong mọi trường hợp $\hat p = \bar x$. Với các hạt giống, $\hat p = \frac{7}{20} = 0.35$.
:::

Cùng các bước đó cho MLE trong các mô hình Poisson và mũ. Với các số đếm Poisson, $\ell_n(\lambda) = \sum x_i \ln \lambda - n\lambda + c$, với $c$ không chứa $\lambda$, và $\hat\lambda = \bar x$. Với các thời gian giữa các cuộc gọi của @ex:mle-exponential-likelihood, $\ell_5(\lambda) = 5 \ln \lambda - 6.5 \lambda$ có đạo hàm $\frac{5}{\lambda} - 6.5$, nên $\hat\lambda = \frac{5}{6.5} \approx 0.77$ cuộc gọi mỗi phút. Tổng quát, MLE của cường độ của một phân phối mũ là $\frac{1}{\bar t}$.

## Hai tham số

::: example ex:mle-normal
Sara cân mười bao gạo của một cửa hàng, tính bằng kilôgam: 12.1, 9.8, 11.4, 10.6, 13.0, 8.9, 11.9, 10.2, 12.6 và 10.5. Mô hình hóa chúng như một mẫu từ $\mathcal N(\mu, \sigma^2)$ (@def:normal-law) với cả hai tham số chưa biết. Với $W = \sum_i (x_i - \bar x)^2$ và đẳng thức $\sum_i (x_i - \mu)^2 = W + n(\bar x - \mu)^2$,
$$ \ell_n(\mu, \sigma) = -n \ln \sigma - \frac{W + n(\bar x - \mu)^2}{2\sigma^2} - \frac n2 \ln(2\pi) . $$
Với mỗi $\sigma$ cố định, số hạng $n(\bar x - \mu)^2$ nhỏ nhất tại $\mu = \bar x$, nên $\hat\mu = \bar x$. Khi đó $-n\ln\sigma - \frac{W}{2\sigma^2}$ có đạo hàm $-\frac n\sigma + \frac{W}{\sigma^3}$, dương khi $\sigma^2 < \frac Wn$ và âm sau đó. Vậy
$$ \hat\mu = \bar x , \qquad \hat\sigma^2 = \frac Wn = \frac1n \sum_{i=1}^n (x_i - \bar x)^2 . $$
Với dữ liệu của Sara, $\bar x = 11.1$, $W = 15.54$, $\hat\sigma^2 = 1.554$ và $\hat\sigma \approx 1.247$.
:::

@fig:mle-normal-surface vẽ hàm log hợp lý như một bản đồ đường mức. MLE của phương sai là ước lượng chệch $\hat\sigma_n^2$ của Chương 3, không phải phương sai mẫu $S^2 = \frac{W}{n-1}$. MLE không có nghĩa vụ phải không chệch. [[hessian-matrix|Ma trận Hesse]] tại cực đại là ma trận đường chéo với các phần tử $-\frac{n}{\hat\sigma^2}$ và $-\frac{2n}{\hat\sigma^2}$ trong tọa độ $(\mu, \sigma)$ (@exr:mle-normal-hessian), nên tiêu chuẩn đạo hàm cấp hai xác nhận một cực đại địa phương ngặt (@thm:second-derivative-test-rn).

::: figure fig:mle-normal-surface {fig=p2-mle-normal-surface width=1}
Các đường mức của hàm log hợp lý chuẩn $\ell(\mu, \sigma)$ với mười khối lượng của Sara, ở các mức thấp hơn cực đại $0.5$, $2$ và $4.5$. Cực đại nằm tại $(\bar x, \hat\sigma) = (11.1, 1.247)$. Các đường mức rộng hơn ở phía trên so với phía dưới, vì một $\sigma$ lớn giải thích dữ liệu tốt hơn một $\sigma$ nhỏ.
:::

## Cực đại tại biên

::: example ex:mle-uniform
Tom rút năm số từ phân phối đều trên $(0, \theta)$ (@def:uniform-law): 2.1, 4.7, 0.8, 3.9 và 3.2. Hàm mật độ là $\frac1\theta$ trên $(0, \theta)$, nên
$$ L_5(\theta) = \prod_{i=1}^5 \frac{1}{\theta} \, 1\{x_i < \theta\} = \theta^{-5} \, 1\{\theta > \max_i x_i\} . $$
Hàm hợp lý bằng 0 khi $\theta \le 4.7$, vì khi đó giá trị 4.7 là không thể, và nó giảm khi $\theta > 4.7$. Cận trên đúng của nó là giới hạn tại $\theta = 4.7$. Nếu ta lấy hàm mật độ trên đoạn đóng $[0, \theta]$ thì cận trên đúng đạt được, và $\hat\theta = \max_i x_i = 4.7$.
:::

@fig:mle-uniform cho thấy vì sao giải tích thất bại ở đây. Đạo hàm của $L_5$ không bao giờ bằng 0, và cực đại nằm tại điểm mà $L_5$ nhảy. MLE $\max_i X_i$ bị chệch xuống, vì nó không bao giờ vượt quá $\theta$. Chương 3 đã hiệu chỉnh nó thành $\frac{n+1}{n} \max_i X_i$ (@prop:pest-uniform-max).

::: figure fig:mle-uniform {fig=p2-mle-uniform width=1}
Hàm hợp lý của $\theta$ với năm lần rút từ phân phối đều trên $(0, \theta)$, nhân với $10^3$. Nó bằng 0 ở bên trái giá trị lớn nhất 4.7, nhảy tại đó rồi giảm. Cực đại nằm tại bước nhảy, nơi đạo hàm không bằng 0.
:::

## Các hàm của tham số

Ta thường muốn một hàm của tham số, như xác suất $e^{-\lambda}$ không có biến cố nào trong một mô hình Poisson, hoặc độ lệch chuẩn $\sigma$ thay cho phương sai. MLE xử lý những trường hợp này mà không tốn thêm gì. Với một ánh xạ $g$ không phải một đối một, định nghĩa hàm hợp lý cảm sinh của một giá trị $\gamma$ là $L^*(\gamma) = \sup\{ L_n(\theta) : g(\theta) = \gamma \}$, và gọi một điểm cực đại của $L^*$ là một MLE của $\gamma = g(\theta)$.

::: proposition prop:mle-invariance (Tính bất biến)
Nếu $\hat\theta$ là một MLE của $\theta$ thì $g(\hat\theta)$ là một MLE của $g(\theta)$, với mọi hàm $g$ trên $\Theta$.
:::

::: proof
Đặt $\hat\gamma = g(\hat\theta)$. Với mọi giá trị $\gamma$, mỗi $\theta$ với $g(\theta) = \gamma$ có $L_n(\theta) \le L_n(\hat\theta)$, nên $L^*(\gamma) \le L_n(\hat\theta)$. Và $\hat\theta$ là một trong các $\theta$ với $g(\theta) = \hat\gamma$, nên $L^*(\hat\gamma) \ge L_n(\hat\theta)$. Do đó $L^*(\hat\gamma) = L_n(\hat\theta) \ge L^*(\gamma)$ với mọi $\gamma$.
:::

::: lean prop:mle-invariance
:::

Vậy MLE của $\sigma$ trong @ex:mle-normal là $\sqrt{\hat\sigma^2} \approx 1.247$, và MLE của xác suất không có cuộc gọi nào trong một phút, trong @ex:mle-exponential-likelihood, là $e^{-\hat\lambda} = e^{-0.77} \approx 0.46$. Các ước lượng không chệch không có quy tắc như vậy, như Chương 3 đã chỉ ra với $S$ và $\sigma$ (@pit:pest-bias-not-invariant).

## Họ mũ

Trong một [[exponential-family|họ mũ]], phương trình hợp lý có một dạng đơn giản.

::: proposition prop:mle-expfam (MLE trong một họ mũ)
Cho $f(x; \eta) = h(x) \exp(\eta \, T(x) - A(\eta))$ là một họ một tham số ở dạng tự nhiên (@def:pest-exponential-family), với không gian tham số tự nhiên là một khoảng mở $N$. Với một mẫu $x_1, \dots, x_n$, hàm log hợp lý $\ell_n$ lõm trên $N$. Một điểm $\hat\eta \in N$ là một MLE khi và chỉ khi
$$ A'(\hat\eta) = \frac1n \sum_{i=1}^n T(x_i) , $$
tức là khi trung bình của $T$ dưới $\hat\eta$ bằng trung bình mẫu của $T$.
:::

::: proof
Sai khác một hằng số, $\ell_n(\eta) = \eta \sum_i T(x_i) - n A(\eta)$. Theo @prop:pest-expfam-moments, $A''(\eta) = \operatorname{Var}_\eta T \ge 0$, nên $\ell_n'' = -nA'' \le 0$ và $\ell_n$ lõm. Một hàm lõm khả vi trên một khoảng mở đạt cực đại tại $\hat\eta$ đúng khi đạo hàm của nó bằng 0 tại đó, và $\ell_n'(\eta) = \sum_i T(x_i) - nA'(\eta)$. Lại theo @prop:pest-expfam-moments, $A'(\eta) = E_\eta T$.
:::

::: lean prop:mle-expfam
:::

Phương trình $E_{\hat\eta} T = \bar T$ là phương trình của [[method-of-moments|phương pháp mômen]] cho thống kê $T$. Vậy trong một họ mũ, MLE và ước lượng mômen dựa trên $T$ trùng nhau. Với phân phối Poisson, $T(x) = x$ và phương trình là $\lambda = \bar x$. Phương trình có thể không có nghiệm, như cạm bẫy sau cho thấy.

::: pitfall pit:mle-may-not-exist (Cực đại có thể không tồn tại)
Viết mô hình Bernoulli với tham số tự nhiên $\eta = \ln \frac{p}{1-p}$ trong $\mathbb R$. Nếu cả $n$ lần thử đều thất bại thì $L_n = (1 + e^\eta)^{-n}$ tăng khi $\eta \to -\infty$ và không có cực đại trong $\mathbb R$. Phương trình $A'(\eta) = 0$ không có nghiệm, vì $A'(\eta) = \frac{e^\eta}{1 + e^\eta} > 0$. Với mẫu nhỏ và biến cố hiếm, điều này xảy ra thường xuyên. Một trường hợp tệ hơn là hỗn hợp của hai phân phối chuẩn với các phương sai chưa biết: đặt tâm của một thành phần tại $x_1$, và cho độ lệch chuẩn của nó dần tới 0. Hàm hợp lý dần tới $\infty$, nên không có MLE nào. Hãy kiểm tra rằng cực đại tồn tại trước khi tin một chương trình báo cáo một cực đại.
:::

::: check chk:mle-estimators
1. Tìm MLE của $\lambda$ với các số đếm 2, 0, 3, 1 của Kenji, và MLE của xác suất $e^{-\lambda}$ của một phút không có ô tô nào.
2. Với một mẫu chuẩn có trung bình đã biết bằng 0, tìm MLE của $\sigma^2$.
3. Năm số của Tom được cho là có phân phối đều trên $(\theta, 2\theta)$. Viết hàm hợp lý và tìm MLE.
:::
