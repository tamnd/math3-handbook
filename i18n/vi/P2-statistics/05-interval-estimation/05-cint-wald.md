---
title: Khoảng cho mẫu lớn từ hàm hợp lý
source: content/P2-statistics/05-interval-estimation/05-cint-wald.md
source_hash: "47872993"
translator: agent
reviewed_by: ""
---

Các đại lượng trục có phân phối chính xác rất hiếm. Chương 4 cho một đại lượng trục xấp xỉ trong mọi mô hình chính quy: [[maximum-likelihood-estimator|ước lượng hợp lý cực đại]] $\hat\theta_n$ xấp xỉ chuẩn với phương sai $\frac{1}{n I(\theta)}$ (@thm:mle-asymptotic-normal). Mục này biến sự kiện đó thành các khoảng, và cho thấy một phép đổi tham số có thể cải thiện chúng như thế nào.

::: theorem thm:cint-wald-asymptotic (Khoảng Wald) {lean="none: dựa trên thm:mle-asymptotic-normal"}
Giả sử các điều kiện của @thm:mle-asymptotic-normal được thỏa mãn, và [[fisher-information|thông tin Fisher]] $I$ liên tục và dương trên $\Theta$. Khi đó với mọi $\theta \in \Theta$,
$$ P_\theta\Bigl( \hat\theta_n - \frac{z_{\alpha/2}}{\sqrt{n I(\hat\theta_n)}} \le \theta \le \hat\theta_n + \frac{z_{\alpha/2}}{\sqrt{n I(\hat\theta_n)}} \Bigr) \to 1 - \alpha \quad (n \to \infty) . $$
Kết quả vẫn đúng khi thay $n I(\hat\theta_n)$ bằng thông tin quan sát $J_n(\hat\theta_n)$, với điều kiện $\frac{J_n(\hat\theta_n)}{n} \to I(\theta)$ theo xác suất.
:::

::: proof
Theo @thm:mle-asymptotic-normal, $\sqrt{n I(\theta)}(\hat\theta_n - \theta)$ hội tụ theo phân phối tới $\mathcal N(0, 1)$. Ước lượng là vững và $I$ liên tục và dương, nên $\sqrt{I(\hat\theta_n) / I(\theta)} \to 1$ theo xác suất. Theo định lý Slutsky (@thm:sdist-slutsky), tích $Z_n = \sqrt{n I(\hat\theta_n)} (\hat\theta_n - \theta)$ hội tụ theo phân phối tới $\mathcal N(0, 1)$. Biến cố trong phát biểu là $\{|Z_n| \le z_{\alpha/2}\}$. Hàm phân phối chuẩn liên tục, nên xác suất của biến cố này dần tới $\Phi(z_{\alpha/2}) - \Phi(-z_{\alpha/2}) = 1 - \alpha$ theo @def:convergence-in-distribution. Chứng minh với $J_n$ cũng như vậy.
:::

Khoảng $\hat\theta_n \pm z_{\alpha/2} \operatorname{se}$, với sai số chuẩn lấy từ thông tin, là khoảng Wald của một mô hình tổng quát. Với mô hình nhị thức, $I(p) = \frac{1}{p(1-p)}$, và nó là khoảng của @sec:cint-proportion. Định lý chỉ hứa hẹn mức ở giới hạn, và mục đó đã cho thấy sự hội tụ có thể chậm đến mức nào.

::: example ex:cint-horse-kicks (Những cú ngựa đá)
200 quân đoàn-năm của Bortkiewicz có trung bình $\bar x = 0.61$ người chết (@ex:desc-horse-kicks). Trong mô hình Poisson, $\hat\lambda = \bar x$ và $I(\lambda) = \frac1\lambda$, nên sai số chuẩn là $\sqrt{\frac{0.61}{200}} = 0.0552$. Khoảng Wald 95 phần trăm là $0.61 \pm 0.108 = [0.502, 0.718]$ người chết mỗi quân đoàn-năm.
:::

## Hàm của tham số

Để ước lượng $g(\theta)$ với một hàm khả vi $g$ có $g'(\theta) \ne 0$, ta dùng [[delta-method|phương pháp delta]] (@prop:sdist-delta-method). Ước lượng hợp lý cực đại của $g(\theta)$ là $g(\hat\theta_n)$, theo tính bất biến, và sai số chuẩn của nó là $\lvert g'(\hat\theta_n) \rvert \operatorname{se}$. Khoảng
$$ g(\hat\theta_n) \pm z_{\alpha/2} \lvert g'(\hat\theta_n) \rvert \operatorname{se} $$
có mức tiệm cận $1 - \alpha$, theo lập luận của @thm:cint-wald-asymptotic.

::: example ex:cint-no-death (Một năm không có người chết)
Với những cú ngựa đá, xác suất để một quân đoàn-năm không có người chết là $g(\lambda) = e^{-\lambda}$. Giá trị ước lượng của nó là $e^{-0.61} = 0.543$, với sai số chuẩn $e^{-0.61} \cdot 0.0552 = 0.0300$. Khoảng 95 phần trăm là $[0.485, 0.602]$. Tỉ lệ quan sát được, 109 trên 200, là 0.545, gần với giá trị của mô hình.
:::

## Phép biến đổi ổn định phương sai

Trong khoảng Wald, sai số chuẩn được ước lượng, và giá trị ước lượng kém ở những chỗ phương sai thay đổi nhanh theo $\theta$. Một phép đổi tham số có thể làm cho phương sai thành hằng số, để không còn gì phải ước lượng.

::: proposition prop:cint-variance-stabilizing (Ổn định phương sai)
Cho $\sqrt n(\hat\theta_n - \theta) \to \mathcal N(0, v(\theta))$ theo phân phối với mọi $\theta$, với $v$ liên tục và dương. Cho $g$ thỏa mãn $g'(\theta) = \frac{1}{\sqrt{v(\theta)}}$. Khi đó $\sqrt n\bigl(g(\hat\theta_n) - g(\theta)\bigr) \to \mathcal N(0, 1)$, và
$$ \Bigl\{ \theta : \lvert g(\hat\theta_n) - g(\theta) \rvert \le \frac{z_{\alpha/2}}{\sqrt n} \Bigr\} $$
là một tập tin cậy có mức tiệm cận $1 - \alpha$.
:::

::: proof
Theo phương pháp delta, phân phối giới hạn là $\mathcal N(0, g'(\theta)^2 v(\theta)) = \mathcal N(0, 1)$. Khi đó biến $\sqrt n\bigl(g(\hat\theta_n) - g(\theta)\bigr)$ là một đại lượng trục xấp xỉ, và xác suất của biến cố dần tới $1 - \alpha$ như trong @thm:cint-wald-asymptotic. Vì $g$ tăng ngặt, tập này là khoảng có các đầu mút $g^{-1}\bigl(g(\hat\theta_n) \pm \frac{z_{\alpha/2}}{\sqrt n}\bigr)$, cắt theo miền giá trị của $g$.
:::

::: lean prop:cint-variance-stabilizing
:::

Một ánh xạ $g$ có tính chất này là một **phép biến đổi ổn định phương sai**. Có hai trường hợp kinh điển.

- Với trung bình Poisson, $v(\lambda) = \lambda$ và $g(\lambda) = 2\sqrt\lambda$. Khoảng là $\bigl(\sqrt{\bar X} \pm \frac{z_{\alpha/2}}{2\sqrt n}\bigr)^2$. Với những cú ngựa đá, nó là $(0.781 \pm 0.069)^2 = [0.507, 0.723]$, dịch một chút sang phải so với khoảng Wald.
- Với một tỉ lệ, $v(p) = p(1 - p)$ và $g(p) = \arcsin\sqrt p$, vì $\frac{d}{dp} \arcsin\sqrt p = \frac{1}{2\sqrt{p(1-p)}}$; thừa số hằng $\frac12$ chỉ đổi tỉ lệ. Khoảng cho $\arcsin\sqrt p$ là $\arcsin\sqrt{\hat p} \pm \frac{z_{\alpha/2}}{2\sqrt n}$. Với hạt giống của Minh, nó cho $p \in [0.162, 0.567]$, và nó không bao giờ ra khỏi $[0, 1]$.

@fig:cint-stabilize cho thấy tác dụng này trên phân phối nhị thức với $n = 30$. Độ lệch chuẩn của $\hat p$ thay đổi từ 0 đến 0.091, trong khi độ lệch chuẩn của $\arcsin\sqrt{\hat p}$ ở gần $\frac{1}{2\sqrt{30}} = 0.091$ với hầu hết các $p$.

::: figure fig:cint-stabilize {fig=p2-cint-stabilize width=1}
Độ lệch chuẩn chính xác của $\hat p$ (màu nhạt) và của $\arcsin\sqrt{\hat p}$ (màu nhấn) với $n = 30$, theo $p$. Đường thứ nhất là $\sqrt{p(1-p)/30}$, lớn nhất tại $p = \frac12$. Đường thứ hai ở gần đường nét đứt $\frac{1}{2\sqrt{30}} = 0.091$, trừ ở gần hai đầu.
:::

::: check chk:cint-wald
1. Một mẫu gồm 50 thời gian chờ có phân phối mũ có trung bình 2.4 phút. Hãy đưa ra khoảng Wald 95 phần trăm cho cường độ $\lambda$, với $I(\lambda) = \frac{1}{\lambda^2}$.
2. Tìm phép biến đổi ổn định phương sai cho cường độ của phân phối mũ.
3. Dùng nó để đưa ra một khoảng 95 phần trăm cho $\lambda$ từ cùng dữ liệu đó.
:::
