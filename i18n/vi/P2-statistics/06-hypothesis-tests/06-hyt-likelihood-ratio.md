---
title: Kiểm định tỉ số hợp lý
source: content/P2-statistics/06-hypothesis-tests/06-hyt-likelihood-ratio.md
source_hash: "c8fe691a"
translator: agent
reviewed_by: ""
---

Bổ đề Neyman-Pearson bác bỏ khi tỉ số của hai hàm hợp lý lớn. Khi cả hai giả thuyết đều hợp, mỗi hàm hợp lý là một hàm của $\theta$, không phải một số. Bước tự nhiên là so sánh khớp tốt nhất dưới $H_0$ với khớp tốt nhất trên toàn $\Theta$.

::: definition def:hyt-lrt (Kiểm định tỉ số hợp lý)
Cho $L_n$ là [[likelihood-function|hàm hợp lý]] của dữ liệu (@def:mle-likelihood). Thống kê tỉ số hợp lý cho $H_0 : \theta \in \Theta_0$ là
$$ \Lambda_n = \frac{\sup_{\theta \in \Theta_0} L_n(\theta)}{\sup_{\theta \in \Theta} L_n(\theta)} . $$
**Kiểm định tỉ số hợp lý** bác bỏ $H_0$ khi $\Lambda_n$ nhỏ, tức là khi $-2 \ln \Lambda_n$ lớn hơn một giá trị tới hạn.
:::

::: lean def:hyt-lrt
:::

Luôn có $0 \le \Lambda_n \le 1$, vì cận trên đúng trên tập lớn hơn ít nhất cũng lớn bằng. Nếu $\hat\theta_n$ cực đại hóa $L_n$ trên $\Theta$ và $\hat\theta_{0}$ cực đại hóa nó trên $\Theta_0$, thì
$$ -2 \ln \Lambda_n = 2\bigl(\ell_n(\hat\theta_n) - \ell_n(\hat\theta_0)\bigr) , $$
gấp đôi mức giảm của [[log-likelihood|hàm log hợp lý]] mà giả thuyết không áp đặt. Với một giả thuyết không đơn và một giả thuyết đối đơn, kiểm định này là kiểm định của bổ đề Neyman-Pearson. Nói chung nó không phải lúc nào cũng tốt nhất, nhưng nó được định nghĩa trong mọi mô hình có hàm hợp lý, và mức của nó đã biết với các mẫu lớn.

## Kiểm định t là một kiểm định tỉ số hợp lý

::: proposition prop:hyt-t-test-lrt (Kiểm định t như một kiểm định tỉ số hợp lý)
Cho $X_1, \ldots, X_n$ độc lập với phân phối $\mathcal N(\mu, \sigma^2)$, cả hai tham số chưa biết, và cho $H_0 : \mu = \mu_0$. Khi đó
$$ \Lambda_n^{2/n} = \Bigl(1 + \frac{T^2}{n - 1}\Bigr)^{-1} , $$
trong đó $T$ là thống kê của kiểm định t. Vậy kiểm định tỉ số hợp lý là kiểm định t hai phía.
:::

::: proof
Với $\mu$ cố định, hàm log hợp lý $-\frac n2 \ln(2\pi\sigma^2) - \frac{1}{2\sigma^2} \sum_i (x_i - \mu)^2$ lớn nhất tại $\sigma^2 = \frac1n \sum_i (x_i - \mu)^2$, và giá trị lớn nhất của nó là $-\frac n2 \ln\bigl(\frac{2\pi}{n}\sum_i (x_i - \mu)^2\bigr) - \frac n2$. Trên $\Theta$, $\mu$ tốt nhất là $\bar x$; dưới $H_0$ nó là $\mu_0$. Vậy
$$ \Lambda_n = \Bigl(\frac{\sum_i (x_i - \bar x)^2}{\sum_i (x_i - \mu_0)^2}\Bigr)^{n/2} . $$
Ta có $\sum_i (x_i - \mu_0)^2 = \sum_i (x_i - \bar x)^2 + n(\bar x - \mu_0)^2$, và $\sum_i (x_i - \bar x)^2 = (n - 1) s^2$. Do đó
$$ \Lambda_n^{-2/n} = 1 + \frac{n (\bar x - \mu_0)^2}{(n - 1) s^2} = 1 + \frac{T^2}{n - 1} . $$
Vì $\Lambda_n$ giảm theo $|T|$, bác bỏ khi $\Lambda_n$ nhỏ là bác bỏ khi $|T|$ lớn.
:::

::: lean prop:hyt-t-test-lrt
:::

Vậy kiểm định t, mà Student tìm ra từ phân phối của thống kê của ông, cũng suy ra từ một quy tắc tổng quát. Kiểm định t hai mẫu và kiểm định F của @sec:hyt-t-tests cũng là các kiểm định tỉ số hợp lý theo cùng cách (@exr:hyt-t-lrt).

## Định lý Wilks

Trong kiểm định t, phân phối của $\Lambda_n$ là chính xác. Trong hầu hết các mô hình thì không, nhưng với $n$ lớn, phân phối của $-2 \ln \Lambda_n$ dưới $H_0$ không phụ thuộc vào mô hình.

::: theorem thm:hyt-wilks (Wilks) {lean="none: dựa trên thm:mle-asymptotic-normal"}
1. Cho $\Theta \subseteq \mathbb R$ là một khoảng mở, cho mô hình thỏa mãn các điều kiện của @thm:mle-asymptotic-normal, và cho $H_0 : \theta = \theta_0$. Dưới $\theta_0$, $-2 \ln \Lambda_n$ hội tụ theo phân phối tới $\chi^2(1)$.
2. Cho $\Theta \subseteq \mathbb R^k$ mở, và cho $\Theta_0$ là tập mà tại đó $r$ hàm trơn của $\theta$ triệt tiêu, với các gradient độc lập. Dưới các điều kiện chính quy và với $\theta_0 \in \Theta_0$, $-2 \ln \Lambda_n$ hội tụ theo phân phối tới $\chi^2(r)$ dưới $\theta_0$.
:::

::: proof
Ta chứng minh phần 1. Ở đây $\Theta_0 = \{\theta_0\}$, nên $-2 \ln \Lambda_n = 2\bigl(\ell_n(\hat\theta_n) - \ell_n(\theta_0)\bigr)$, thống kê của @prop:cint-likelihood-asymptotic. Chứng minh ở đó cho các biến cố $B_n$ với $P(B_n) \to 1$ và các biến $W_n$ với $W_n \to \mathcal N(0, 1)$ theo phân phối, sao cho $-2 \ln \Lambda_n = W_n^2$ trên $B_n$. Ánh xạ $w \mapsto w^2$ liên tục, nên $W_n^2 \to \chi^2(1)$ theo phân phối. Hiệu $-2 \ln \Lambda_n - W_n^2$ bằng 0 trên $B_n$, nên nó dần tới 0 theo xác suất, và định lý Slutsky (@thm:sdist-slutsky) cho giới hạn.
:::

Đây là **định lý Wilks**. S. S. Wilks công bố trường hợp tổng quát năm 1938, cho các giả thuyết hợp [@wilks1938]; Neyman và Pearson đã dùng tỉ số hợp lý trong lý thuyết kiểm định của họ từ năm 1928 [@miller2026l]. Phần 2 được chứng minh trong P7 bằng một khai triển Taylor theo $k$ biến. Số bậc tự do đếm các tham số mà $H_0$ cố định: $r = \dim \Theta - \dim \Theta_0$. Kiểm định bác bỏ khi $-2 \ln \Lambda_n > \chi^2_{r, \alpha}$ có kích thước gần $\alpha$ với $n$ lớn.

Khoảng hợp lý của Chương 5 là tập các $\theta_0$ mà kiểm định này chấp nhận, với $\chi^2_{1, 0.05} = 3.841$. @sec:hyt-duality làm cho mối liên hệ giữa kiểm định và khoảng trở nên tổng quát.

::: example ex:hyt-kenji-lrt (Lại là những chiếc xe của Kenji)
Kiểm định $H_0 : \lambda = 0.8$ đối với $\lambda \ne 0.8$, với 12 xe trong mười phút. Với $\ell(\lambda) = 12 \ln \lambda - 10 \lambda$ và $\hat\lambda = 1.2$,
$$ -2 \ln \Lambda = 2\Bigl(12 \ln \frac{1.2}{0.8} - 10\,(1.2 - 0.8)\Bigr) = 1.731 . $$
Giá trị p từ $\chi^2(1)$ là $P(\chi^2(1) > 1.731) = 0.188$. Giá trị p một phía chính xác của @ex:hyt-kenji-ump là 0.112, nên gấp đôi nó cho 0.224 với một câu hỏi hai phía. Với mười hai số đếm, phép xấp xỉ còn thô, nhưng cả hai đều đồng ý rằng dữ liệu không bác bỏ 0.8.
:::

$n$ phải lớn đến mức nào? @fig:hyt-wilks kiểm định cường độ của một mẫu mũ. Với $H_0 : \lambda = 1$, hàm log hợp lý $n \ln \lambda - \lambda n \bar x$ đạt cực đại tại $\hat\lambda = \frac{1}{\bar x}$, và
$$ -2 \ln \Lambda_n = 2n\,(\bar x - 1 - \ln \bar x) . $$
Với $n = 10$, phân phối mô phỏng đã gần với $\chi^2(1)$.

::: figure fig:hyt-wilks {fig=p2-hyt-wilks width=1}
Biểu đồ tần số ghép nhóm của $-2 \ln \Lambda_n = 2n(\bar x - 1 - \ln \bar x)$ từ 20,000 mẫu mũ mô phỏng cỡ $n = 10$ với cường độ 1, hạt giống cố định, so với mật độ $\chi^2(1)$. Tỉ lệ các giá trị lớn hơn $\chi^2_{1, 0.05} = 3.841$ là 0.053, gần 0.05.
:::

::: pitfall pit:hyt-wilks-boundary (Định lý Wilks không đúng trên biên)
Định lý cần $\theta_0$ nằm bên trong $\Theta$. Cho $X_1, \ldots, X_n$ có phân phối $\mathcal N(\mu, 1)$ với $\mu \ge 0$ đã biết, và kiểm định $\mu = 0$. Giá trị ước lượng là $\hat\mu = \max(\bar x, 0)$, và $-2 \ln \Lambda_n = n \max(\bar x, 0)^2$. Dưới $H_0$, đại lượng này bằng 0 với xác suất $\frac12$, và có phân phối $\chi^2(1)$ khi biết $\bar x > 0$. Giới hạn là một nửa khối lượng điểm tại 0 và một nửa $\chi^2(1)$. Kiểm định với $\chi^2_{1, 0.05}$ có kích thước 0.025, không phải 0.05. Điều tương tự xảy ra khi $H_0$ nói rằng một phương sai bằng 0.
:::

::: check chk:hyt-likelihood-ratio
1. Với một số đếm nhị thức $x$ trong $n$ phép thử và $H_0 : p = p_0$, viết $-2 \ln \Lambda$ như một hàm của $x$, $n$ và $p_0$.
2. Một mô hình có 5 tham số, và $H_0$ cố định hai tham số và đặt tham số thứ ba bằng tham số thứ tư. Phân phối giới hạn của $-2 \ln \Lambda_n$ có bao nhiêu bậc tự do?
3. Trong kiểm định t với $n = 10$, tìm giá trị của $\Lambda_n$ ứng với $|T| = t_{9, 0.025} = 2.262$.
:::
