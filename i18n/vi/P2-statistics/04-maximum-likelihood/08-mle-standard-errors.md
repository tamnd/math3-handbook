---
title: Sai số chuẩn và hàm hợp lý profile
source: content/P2-statistics/04-maximum-likelihood/08-mle-standard-errors.md
source_hash: "0dff1e4e"
translator: agent
reviewed_by: ""
---

Một giá trị ước lượng cần một số đo độ chính xác của nó. Theo @thm:mle-asymptotic-normal, MLE có phương sai xấp xỉ $\frac{1}{n I(\theta_0)}$. Giá trị thật $\theta_0$ chưa biết, nên ta đặt một giá trị ước lượng vào chỗ của nó. Mục này so sánh hai cách làm điều đó, rồi xử lý các mô hình có nhiều hơn một tham số.

## Hai sai số chuẩn

::: definition def:mle-observed-information (Thông tin quan sát)
**Thông tin quan sát** của một mẫu là $J_n(\theta) = -\ell_n''(\theta)$, độ cong của hàm log hợp lý. Tại MLE ta viết $J_n(\hat\theta)$. Với một tham số vectơ, $J_n(\theta) = -\nabla^2 \ell_n(\theta)$ là ma trận Hesse đổi dấu.
:::

::: lean def:mle-observed-information
:::

Thông tin kỳ vọng $I_n(\theta) = E_\theta J_n(\theta)$ là trung bình của thông tin quan sát, theo @thm:mle-information-identity. Cả hai đều dẫn tới một [[standard-error|sai số chuẩn]] của MLE:
$$ \operatorname{se}_I = \frac{1}{\sqrt{I_n(\hat\theta)}} , \qquad \operatorname{se}_J = \frac{1}{\sqrt{J_n(\hat\theta)}} . $$
Nếu $I$ liên tục và $\hat\theta_n$ vững thì $\frac{I(\hat\theta_n)}{I(\theta_0)} \to 1$ theo xác suất. Vậy $\frac{\hat\theta_n - \theta_0}{\operatorname{se}_I}$ dần tới $\mathcal N(0, 1)$ theo @thm:sdist-slutsky, và dưới các điều kiện của @thm:mle-asymptotic-normal điều tương tự đúng với $\operatorname{se}_J$. Khi đó
$$ P_{\theta_0}\big( |\hat\theta_n - \theta_0| \le 1.96 \, \operatorname{se} \big) \to 0.95 , $$
và $\hat\theta_n \pm 1.96 \, \operatorname{se}$ là một khoảng 95% xấp xỉ cho $\theta_0$. Chương 5 nghiên cứu tổng quát những khoảng như vậy.

::: example ex:mle-seeds-se
Với các hạt giống của Minh, $\hat p = 0.35$ và $n = 20$. Trong mô hình Bernoulli, hai thông tin trùng nhau tại MLE: $J_{20}(\hat p) = \frac{7}{\hat p^2} + \frac{13}{(1 - \hat p)^2} = \frac{20}{\hat p(1 - \hat p)} = I_{20}(\hat p)$. Vậy $\operatorname{se} = \sqrt{\frac{0.35 \cdot 0.65}{20}} \approx 0.107$, và khoảng 95% xấp xỉ là $0.35 \pm 0.21$, từ $0.14$ tới $0.56$. Với các thời gian giữa các cuộc gọi của Lan, $I_n(\lambda) = \frac{n}{\lambda^2}$ cho $\operatorname{se} = \frac{\hat\lambda}{\sqrt 5} \approx 0.34$ quanh $\hat\lambda = 0.77$. Năm quan sát cho biết rất ít về một cường độ.
:::

Trong các họ mũ với tham số tự nhiên, hai sai số chuẩn bằng nhau, theo @prop:mle-fisher-scoring. Ở những nơi khác chúng khác nhau. Với dữ liệu Cauchy của Ana, $I_6 = 3$ cho $\operatorname{se}_I = 0.577$. Độ cong tại $\hat\theta = 0.509$ là $J_6(\hat\theta) = 2.55$, cho $\operatorname{se}_J = 0.626$. Độ cong quan sát mô tả mẫu mà ta có. Ở đây bốn trong sáu điểm nằm cách $\hat\theta$ hơn 1, và với phân phối Cauchy những điểm như vậy làm độ cong nhỏ đi.

::: pitfall pit:mle-se-boundary (Một sai số chuẩn bằng 0)
Tom kiểm tra 15 linh kiện và tất cả đều đạt. MLE của tỉ lệ hỏng là $\hat p = 0$, và sai số chuẩn thay thế trực tiếp là $\sqrt{\frac{0 \cdot 1}{15}} = 0$. Khoảng $0 \pm 0$ khẳng định rằng không linh kiện nào bao giờ hỏng, điều mà 15 lần kiểm tra không thể chứng tỏ. Lý thuyết tiệm cận cần $\theta_0$ nằm bên trong $\Theta$ và đủ dữ liệu để có dạng chuẩn. Tại biên, hãy dùng chính hàm hợp lý: $L(p) = (1 - p)^{15}$ giảm xuống $e^{-1.92}$ lần đỉnh của nó tại $p = 1 - e^{-1.92/15} \approx 0.12$.
:::

## Nhiều tham số và tham số phiền nhiễu

Với một tham số $\theta \in \mathbb R^k$, ma trận hiệp phương sai tiệm cận là $\frac1n I(\theta_0)^{-1}$, và sai số chuẩn của tọa độ $\hat\theta_j$ là căn bậc hai của phần tử đường chéo $(I_n(\hat\theta)^{-1})_{jj}$ hoặc $(J_n(\hat\theta)^{-1})_{jj}$. Thường chỉ một tọa độ làm ta quan tâm, và các tọa độ khác là tham số phiền nhiễu. Trong mô hình gamma của @ex:mle-gamma-shape, thông tin của một quan sát theo $(a, b)$ là
$$ I(a, b) = \begin{pmatrix} \psi'(a) & -1/b \\ -1/b & a/b^2 \end{pmatrix} , \qquad (I^{-1})_{11} = \frac{a}{a\psi'(a) - 1} . $$
Với mẫu mô phỏng có $n = 500$ và $\hat a = 2.623$, điều này cho $\operatorname{se}(\hat a) = 0.157$, giá trị mà `GammaFit` trả về. Nếu cường độ đã biết, sai số chuẩn sẽ là $\frac{1}{\sqrt{n\psi'(\hat a)}} = 0.066$. Việc không biết $b$ làm sai số của $a$ tăng hơn gấp đôi, vì hai tham số bù trừ cho nhau: một hình dạng lớn hơn cùng một cường độ lớn hơn giữ nguyên trung bình $\frac ab$.

## Hàm hợp lý profile

::: definition def:mle-profile (Hàm hợp lý profile)
Cho tham số là $(\psi, \lambda)$, trong đó $\psi$ là tham số ta quan tâm và $\lambda$ là một tham số phiền nhiễu. **Hàm hợp lý profile** của $\psi$ là
$$ \ell_p(\psi) = \sup_{\lambda} \ell_n(\psi, \lambda) . $$
:::

::: lean def:mle-profile
:::

Cực đại của $\ell_p$ nằm tại MLE $\hat\psi$, vì cực đại hóa theo $\lambda$ rồi theo $\psi$ là cực đại hóa theo cả hai. Trong mô hình gamma, $n\,p(a)$ của @ex:mle-gamma-shape là hàm log hợp lý profile của tham số hình dạng. Độ cong $n(\psi'(\hat a) - \frac{1}{\hat a})$ của nó là nghịch đảo của $(I_n^{-1})_{11}$ ở trên. Điều này đúng tổng quát: độ cong của hàm profile tại cực đại của nó cho sai số chuẩn có tính đến các tham số phiền nhiễu.

Hàm profile cũng cho các khoảng không cần xấp xỉ chuẩn. Tập các giá trị nằm trong phạm vi $1.92$ so với đỉnh,
$$ \{ \psi : \ell_p(\psi) \ge \ell_p(\hat\psi) - 1.92 \} , $$
là một khoảng 95% xấp xỉ. Số $1.92$ là một nửa của $3.84$, phân vị 0.95 của phân phối khi bình phương với một bậc tự do. Chương 6 giải thích vì sao. Khi $\ell_p$ là một parabol, tập này là khoảng $\hat\psi \pm 1.96\,\operatorname{se}$. Khi $\ell_p$ bị xiên, tập này đi theo độ xiên.

::: example ex:mle-profile-sigma
Với mười khối lượng của Sara, lấy $\psi = \sigma$ và tham số phiền nhiễu $\mu$. Với mỗi $\sigma$, giá trị $\mu$ tốt nhất là $\bar x$, nên $\ell_p(\sigma) = -10 \ln\sigma - \frac{15.54}{2\sigma^2}$, sai khác một hằng số. Nó lớn nhất tại $\hat\sigma = 1.247$. @fig:mle-profile vẽ hàm này. Tập các giá trị trong phạm vi 1.92 so với đỉnh là khoảng từ $0.850$ tới $2.081$. Sai số chuẩn thay thế trực tiếp, từ $I(\sigma) = \frac{2}{\sigma^2}$ cho một quan sát, là $\frac{\hat\sigma}{\sqrt{20}} = 0.279$, và $\hat\sigma \pm 1.96 \cdot 0.279$ là khoảng từ $0.700$ tới $1.793$. Khoảng profile vươn xa hơn lên phía trên, nơi hàm hợp lý giảm chậm, và ít xa hơn xuống phía dưới.
:::

::: figure fig:mle-profile {fig=p2-mle-profile width=1}
Hàm log hợp lý profile của $\sigma$ với mười khối lượng của Sara, được dịch để cực đại bằng 0. Các giá trị của $\sigma$ trong phạm vi 1.92 so với đỉnh tạo thành khoảng từ 0.85 tới 2.08, không đối xứng quanh $\hat\sigma = 1.25$.
:::

Với các hạt giống, cùng quy tắc đó cho $\ell(p) = 7\ln p + 13 \ln(1 - p)$ cho khoảng từ $0.168$ tới $0.568$, gần với khoảng $0.14$ tới $0.56$ từ sai số chuẩn, nhưng dịch ra xa 0. Hai phương pháp trùng nhau khi mẫu lớn, và hàm profile tốt hơn khi mẫu nhỏ hoặc tham số gần một biên.

::: check chk:mle-standard-errors
1. Bốn số đếm 2, 0, 3, 1 của Kenji có $\hat\lambda = 1.5$. Tìm $\operatorname{se}_I$ và $\operatorname{se}_J$.
2. Trong một mô hình với $I(\theta) = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ cho một quan sát, tìm phương sai tiệm cận của $\hat\theta_1$, và phương sai đó khi $\theta_2$ đã biết.
3. Vì sao khoảng profile cho $\sigma$ trong @ex:mle-profile-sigma dài hơn ở phía trên $\hat\sigma$ so với phía dưới?
:::
