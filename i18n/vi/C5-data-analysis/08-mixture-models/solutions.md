---
title: "Lời giải"
source: content/C5-data-analysis/08-mixture-models/solutions.md
source_hash: "88a668e6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gmm-opening
1. Loại phun dài có trọng số 0.6924, nên chiếm khoảng 69 phần trăm số lần phun.
2. Một mật độ chuẩn có một bướu, tại trung bình của nó. Trung bình 72.31 nằm trong thung lũng giữa hai bướu của các thời gian chờ, nơi có ít thời gian chờ rơi vào, và đường cong quá thấp ở cả hai bướu.
3. Không. Loại phun dài cũng có mật độ dương tại 54. Độ trách nhiệm là $0.3076 f(54; 54.20, 4.95^2) / f(54) = 0.997$, gần 1 nhưng nhỏ hơn 1.
:::

::: answer chk:gmm-mixtures
1. $d = 2 + 3 \cdot 2 + 3 \cdot 3 = 17$.
2. Mọi số hạng của tổng bên trong đều ít nhất bằng 0, nên tổng ít nhất bằng một số hạng bất kỳ, và hàm lôgarit là hàm tăng.
3. Mật độ lớn nhất tại $x = \mu_j$, ở đó nó bằng $(2\pi)^{-1} \det(\varepsilon I)^{-1/2} = (2\pi\varepsilon)^{-1}$. Vậy phần này không vượt quá $1 / (4\pi\varepsilon)$.
:::

::: answer chk:gmm-em
1. $\mathcal{Z}$ có $2^{299}$ phần tử, và bước E tính $299 \cdot 2 = 598$ độ trách nhiệm.
2. Bất đẳng thức Gibbs (@thm:mle-gibbs): độ phân kỳ Kullback-Leibler ít nhất bằng 0.
3. $F(q, \theta_t) = \ell(\theta_t)$, theo trường hợp đẳng thức trong @prop:gmm-elbo.
:::

::: answer chk:gmm-gaussian
1. $N_1 = 1 + 0.5 + 0 = 1.5$ và $\hat\mu_1 = (1 \cdot 0 + 0.5 \cdot 2 + 0 \cdot 4) / 1.5 = \frac23$.
2. Với một điểm ở xa mọi thành phần, mọi $a_{ij}$ đều là số âm lớn, và $e^{a_{ij}}$ được làm tròn thành 0, nên lôgarit của tổng sẽ là $-\infty$. Khi tách $a_{ij}$ lớn nhất ra, số hạng lớn nhất là $e^0 = 1$, và tổng nằm giữa 1 và $k$.
3. $B = S^{1/2} \Sigma^{-1} S^{1/2}$, và ma trận này bằng $I$ khi $\Sigma = S$.
:::

::: answer chk:gmm-hard
1. $\gamma_{i1} = e^{-1/2} / (e^{-1/2} + e^{-3/2}) = 1 / (1 + e^{-1}) = 0.731$.
2. Điểm đó cần có một tâm gần nhất duy nhất. Khi có hai tâm gần nhất cách đều, hai độ trách nhiệm cùng dần tới $\frac12$.
3. k-means gán cho mỗi con chim một nhãn và không có mô hình xác suất. Các khoảng cách đến các tâm không cho biết mỗi cụm có khả năng đến mức nào.
:::

::: answer chk:gmm-convergence
1. Một kết quả khớp với $k$ thành phần cũng là một kết quả khớp với $k + 1$ thành phần, khi thêm một thành phần có trọng số 0. Vậy giá trị hợp lý lớn nhất trên họ lớn hơn ít nhất cũng bằng giá trị trên họ nhỏ hơn.
2. Bằng $\frac12 \log 221 = 2.70$.
3. Rằng các thành phần chồng lên nhau và hàm hợp lý phẳng theo một hướng nào đó, nên các tham số được xác định kém.
:::

::: answer chk:gmm-missing
1. Mọi $x_i$ đều được quan sát, nên mỗi bước M tính trung bình và phương sai của cùng những số ấy.
2. Tại giới hạn, EM cộng thêm $m \tau^2 = 6 \cdot 373.25 = 2239.5$, vì $E(y_i^2 \mid x_i) = \hat y_i^2 + \tau^2$: một giá trị điền là một phỏng đoán có độ phân tán $\tau^2$.
3. Theo thừa số $m / n = 0.4$, khi đường thẳng đã hội tụ.
:::

## Bài tập

::: solution exr:gmm-resp-hand
Hai mật độ chuẩn có chung hằng số, nên
$$ \gamma_1(x) = \frac{e^{-x^2/2}}{e^{-x^2/2} + e^{-(x - 2)^2/2}} = \frac{1}{1 + e^{(x^2 - (x - 2)^2)/2}} = \frac{1}{1 + e^{2x - 2}} . $$
Tại $x = 1.5$ giá trị này là $1 / (1 + e) = 0.269$, và $\gamma_2 = 0.731$.
:::

::: solution exr:gmm-density-hand
Với $\varphi(1) = 0.24197$ cho mật độ chuẩn tắc, thành phần thứ hai có mật độ $\frac12 \varphi\big(\frac{1 - 3}{2}\big) = 0.12099$ tại 1. Vậy $f(1) = 0.3 \cdot 0.24197 + 0.7 \cdot 0.12099 = 0.07259 + 0.08469 = 0.1573$. Thành phần thứ hai có độ trách nhiệm lớn hơn, $0.08469 / 0.1573 = 0.538$, dù trung bình của nó ở xa hơn, vì nó có trọng số và độ phân tán lớn hơn.
:::

::: solution exr:gmm-params-hand
Cả bốn đều có $k - 1$ trọng số và $kp$ tọa độ trung bình. Các ma trận hiệp phương sai thêm vào (a) $kp(p+1)/2$, (b) $kp$, (c) $k$ và (d) $p(p+1)/2$. Với $k = 3$ và $p = 4$ các tổng là 44, 26, 17 và 24.
:::

::: solution exr:gmm-one-normal-bounded
1. Với $k = 1$ mọi độ trách nhiệm đều bằng 1, nên $Q(\theta \mid \theta') = \ell(\theta)$, và @thm:gmm-m-step nói rằng $\ell$ lớn nhất tại $\mu = \bar x$ và $\Sigma = S$. Tại đó các dạng toàn phương có tổng $\sum_i (x_i - \bar x)^{\mathsf T} S^{-1} (x_i - \bar x) = n \operatorname{tr}(S^{-1} S) = np$, nên $\ell = -\frac n2 \log\det(2\pi S) - \frac{np}{2}$.
2. Giả sử mọi điểm thỏa mãn $v^{\mathsf T} x_i = c$ với $\lVert v \rVert = 1$. Lấy $\mu = \bar x$ và $\Sigma_s = (I - v v^{\mathsf T}) + s^2 v v^{\mathsf T}$. Khi đó $\det\Sigma_s = s^2$ và $\Sigma_s^{-1} = (I - v v^{\mathsf T}) + s^{-2} v v^{\mathsf T}$. Vì $v^{\mathsf T}(x_i - \bar x) = 0$, các dạng toàn phương không phụ thuộc vào $s$, và $\ell = c' - n \log s \to \infty$ khi $s \to 0$.
:::

::: solution exr:gmm-elbo-kl
Ở đây $F(q, \theta) = E \log Y$ và
$$ E \, Y = \sum_{z} q(z) \frac{f(x, z; \theta)}{q(z)} = f(x; \theta) . $$
Hàm lôgarit là hàm lõm, nên bất đẳng thức Jensen cho $E \log Y \le \log E \, Y = \ell(\theta)$. Với trường hợp đẳng thức, cách này cần dạng ngặt của bất đẳng thức Jensen, từ phần 3 của @exr:exp-jensen-cases: với một hàm lõm ngặt, đẳng thức chỉ xảy ra khi $Y$ là hằng số. Khi đó $f(x, z; \theta) = c \, q(z)$ với mọi $z$, lấy tổng theo $z$ cho $c = f(x; \theta)$, và $q = f(\cdot \mid x; \theta)$.
:::

::: solution exr:gmm-label-switching
1. $\pi f(x; \mu, \sigma^2) + (1 - \pi) f(x; \mu, \sigma^2) = f(x; \mu, \sigma^2)$ với mọi $\pi$. Vậy cả một đoạn tham số cho cùng một mật độ, và mô hình không khả định ở đó, kể cả khi bỏ qua thứ tự của các thành phần. Dữ liệu không thể ước lượng $\pi$ tại một điểm như vậy.
2. Trung bình có các trọng số $\frac12, \frac12$, cả hai trung bình bằng $\frac12(\mu_1 + \mu_2)$ và cả hai phương sai bằng $\frac12(\sigma_1^2 + \sigma_2^2)$. Hai thành phần của nó bằng nhau, nên nó là một phân phối chuẩn. Với các thời gian chờ, phân phối này là $\mathcal{N}(67.28, 40.44)$, có một bướu nằm trong thung lũng của dữ liệu. Các lần chạy trả về $\theta$ và $\theta^\sigma$ mô tả cùng một kết quả khớp, nên phải ghép các thành phần với nhau, chẳng hạn bằng cách sắp xếp các trung bình, trước khi lấy bất kỳ trung bình nào.
:::

::: solution exr:gmm-weights-lagrange
Đặt $L = \sum_j N_j \log \pi_j - \lambda (\sum_j \pi_j - 1)$. Khi đó $\partial L / \partial \pi_j = N_j / \pi_j - \lambda = 0$ cho $\pi_j = N_j / \lambda$, và ràng buộc cho $\lambda = \sum_j N_j = n$. Vậy $\pi_j = N_j / n > 0$, và các ràng buộc $\pi_j \ge 0$ được thỏa mãn. Điều kiện Lagrange chỉ cho một điểm tới hạn. Ở đây đó là một cực đại vì $\sum_j N_j \log \pi_j$ là một [[concave-function|hàm lõm]] trên tập lồi các trọng số. Chứng minh bằng $\log u \le u - 1$ so sánh trực tiếp $\hat\pi$ với mọi điểm khác, nên nó không cần đạo hàm cũng không cần kiểm tra cấp hai.
:::

::: solution exr:gmm-fisher
1. $\nabla \ell(\theta') = \sum_z \nabla_\theta f(x, z; \theta') / f(x; \theta')$, một tổng hữu hạn các đạo hàm. Gradient của $Q(\cdot \mid \theta')$ tại $\theta'$ là
$$ \sum_z f(z \mid x; \theta') \frac{\nabla_\theta f(x, z; \theta')}{f(x, z; \theta')} = \sum_z \frac{\nabla_\theta f(x, z; \theta')}{f(x; \theta')} , $$
cũng là tổng ấy.
2. Tại một điểm cực đại nằm ở phần trong, gradient của $Q(\cdot \mid \theta')$ bằng 0, nên $\nabla \ell(\theta') = 0$ theo phần 1.
3. Theo phần 1, bước này là $\theta_{t+1} = \theta_t + s \nabla \ell(\theta_t)$, phép đi lên theo gradient trên $\ell$.
:::

::: solution exr:gmm-m-step-calculus
1. Với $P = \Sigma^{-1}$, phần của $Q_j$ phụ thuộc vào $\mu$ và $P$ là $\frac12 \sum_i \gamma_{ij} \big( \log\det P - (x_i - \mu)^{\mathsf T} P (x_i - \mu) \big)$. Gradient theo $\mu$ là $\sum_i \gamma_{ij} P (x_i - \mu)$, bằng 0 tại $\mu = \hat\mu_j$. Với $\partial \log\det P / \partial P = P^{-1}$ và $\partial \operatorname{tr}(P A) / \partial P = A$, gradient theo $P$ là $\frac12 \big( N_j P^{-1} - \sum_i \gamma_{ij} (x_i - \mu)(x_i - \mu)^{\mathsf T} \big)$, bằng 0 tại $P^{-1} = \hat\Sigma_j$. Các trọng số suy ra từ @exr:gmm-weights-lagrange.
2. Viết $\phi(P) = -\log\det P + \operatorname{tr}(P S)$. Dọc theo một đường thẳng $P + tA$, ta có $-\log\det(P + tA) = -\log\det P - \sum_l \log(1 + t \nu_l)$, trong đó $\nu_l$ là các trị riêng của $P^{-1/2} A P^{-1/2}$, và biểu thức này lồi theo $t$. Vậy $\phi$ lồi, và với mọi $P^*$ và $P$ trong tập, $\phi(P) \ge \phi(P^*) + \operatorname{tr}\big( \nabla\phi(P^*) (P - P^*) \big)$. Lấy $P^* = \Sigma_\varepsilon^{-1}$. Khi đó $\nabla\phi(P^*) = S - \Sigma_\varepsilon = -K$ với $K = U \operatorname{diag}(\max(\lambda_l, \varepsilon) - \lambda_l) U^{\mathsf T}$, một ma trận nửa xác định dương. Mỗi phần tử chéo của $K$ bằng 0 trừ khi $\max(\lambda_l, \varepsilon) = \varepsilon$, nên $K (P^* - \varepsilon^{-1} I) = 0$. Do đó
$$ \phi(P) - \phi(P^*) \ge \operatorname{tr}\big( K (P^* - P) \big) = \operatorname{tr}\big( K (\varepsilon^{-1} I - P) \big) \ge 0 , $$
vì vết của tích hai ma trận nửa xác định dương ít nhất bằng 0, và $\varepsilon^{-1} I - P$ nửa xác định dương với mọi $P$ trong tập. Vì $g(\Sigma) = \phi(\Sigma^{-1})$, ma trận $\Sigma_\varepsilon$ cực tiểu hóa $g$ trên tập đó.
:::

::: solution exr:gmm-hard-unequal
1. Chia tử số và mẫu số của $\gamma_{ij}$ cho $\pi_c \exp(-d_{ic} / (2\sigma^2))$. Mỗi số hạng với $l \ne c$ trở thành $(\pi_l / \pi_c) \exp(-(d_{il} - d_{ic}) / (2\sigma^2))$, vẫn dần tới 0, vì một thừa số cố định không làm thay đổi giới hạn.
2. $\gamma_1(x) = \frac12$ khi $\pi_1 e^{-\lVert x - \mu_1 \rVert^2 / (2\sigma^2)} = \pi_2 e^{-\lVert x - \mu_2 \rVert^2 / (2\sigma^2)}$, tức là $\lVert x - \mu_1 \rVert^2 - \lVert x - \mu_2 \rVert^2 = 2\sigma^2 \log(\pi_1 / \pi_2)$. Với trung điểm $c = \frac12(\mu_1 + \mu_2)$, vế trái bằng $2 (x - c)^{\mathsf T} (\mu_2 - \mu_1)$. Vậy tập này là siêu phẳng $(x - c)^{\mathsf T} u = \sigma^2 \log(\pi_1 / \pi_2) / \lVert \mu_2 - \mu_1 \rVert$, với $u$ là vectơ đơn vị đi từ $\mu_1$ về phía $\mu_2$. Khi $\pi_1 > \pi_2$, siêu phẳng dịch về phía $\mu_2$, nên thành phần nặng hơn chiếm nhiều không gian hơn. Độ dịch dần tới 0 cùng với $\sigma$.
:::

::: solution exr:gmm-missing-factor
1. Với $i \in \mathcal{M}$, mật độ quan sát được là $\int f(x_i) f(y \mid x_i) \, dy = f(x_i)$. Vậy hàm hợp lý là $\prod_i f(x_i; \mu_x, \sigma_{xx}) \prod_{i \in O} f(y_i \mid x_i; \alpha, \beta, \tau^2)$. Ánh xạ từ $(\mu_x, \sigma_{xx}, \alpha, \beta, \tau^2)$ đến năm mômen, với $\mu_y = \alpha + \beta \mu_x$, $\sigma_{xy} = \beta \sigma_{xx}$ và $\sigma_{yy} = \tau^2 + \beta^2 \sigma_{xx}$, là đơn ánh, và hai thừa số không có tham số chung. Thừa số thứ nhất là một mẫu chuẩn, được cực đại hóa bởi $\bar x$ và $\frac1n \sum_i d_i^2$. Thừa số thứ hai là một mô hình tuyến tính chuẩn trên $n - m$ chỉ số của $O$, được cực đại hóa bởi đường bình phương tối thiểu và $\tau^2 = \mathrm{RSS}_O / (n - m)$.
2. Đây là các giá trị tại giới hạn trong @thm:gmm-missing-normal, nên EM hội tụ tới ước lượng hợp lý cực đại.
3. $\hat\mu_y = 104.19$ và hệ số tương quan $\hat\sigma_{xy} / (\hat\sigma_{xx} \hat\sigma_{yy})^{1/2} = 0.8639$.
:::

::: solution exr:gmm-dlr-rate
Vì $M(\theta')$ cực đại hóa $Q(\cdot \mid \theta')$, ta có $\nabla_1 Q(M(\theta'), \theta') = 0$ với $\theta'$ gần $\theta^*$, trong đó $\nabla_1$ là gradient theo đối số thứ nhất. Lấy đạo hàm tại $\theta^*$, với $M(\theta^*) = \theta^*$: $\nabla_{11} Q \, J + \nabla_{12} Q = 0$, nên $J = I_c^{-1} \nabla_{12} Q(\theta^* \mid \theta^*)$. Viết $Q(\theta \mid \theta') = \ell(\theta) + H(\theta \mid \theta')$ như trong chứng minh của @thm:gmm-em-ascent. Khi đó $\nabla_{12} Q = \nabla_{12} H$. Theo @exr:gmm-fisher với $H$ thay cho $Q$, $\nabla_1 H(\theta' \mid \theta') = \sum_z \nabla_\theta f(z \mid x; \theta') = 0$ với mọi $\theta'$, và đạo hàm của đồng nhất thức này cho $\nabla_{11} H + \nabla_{12} H = 0$ tại $(\theta^*, \theta^*)$. Vậy $\nabla_{12} Q = I_m$ với $I_m = -\nabla_{11} H(\theta^* \mid \theta^*)$, một ma trận nửa xác định dương vì $H(\cdot \mid \theta^*)$ lớn nhất tại $\theta^*$ theo bất đẳng thức Gibbs. Ngoài ra $I_c = I_o + I_m$. Vậy $J = I_c^{-1} I_m = I - I_c^{-1} I_o$. Ma trận $J$ có cùng các trị riêng với ma trận đối xứng $I_c^{-1/2} I_m I_c^{-1/2} = I - I_c^{-1/2} I_o I_c^{-1/2}$. Dạng thứ nhất nửa xác định dương, nên các trị riêng ít nhất bằng 0. Dạng thứ hai là $I$ trừ một ma trận xác định dương, nên chúng nhỏ hơn 1. Ma trận $I_m$ là thông tin Fisher của các biến ẩn khi đã biết dữ liệu: lượng thông tin mà một mẫu đầy đủ sẽ thêm vào.
:::

::: solution exr:gmm-wu
Bước M có một điểm cực đại tại mọi $\theta_t$, nên dãy tồn tại. Mọi $\theta_t$ nằm trong tập compact $K = \{\ell \ge \ell(\theta_0)\}$, theo @thm:gmm-em-ascent, và $\ell(\theta_t)$ tăng tới một giới hạn $\ell^*$, hữu hạn vì $\ell$ liên tục trên $K$. Cho $\theta_{t_s} \to \bar\theta$. Chuyển sang một dãy con nữa, ta có $\theta_{t_s + 1} \to \tilde\theta$ trong $K$. Với mọi $\theta$, $Q(\theta_{t_s + 1} \mid \theta_{t_s}) \ge Q(\theta \mid \theta_{t_s})$, và tính liên tục cho $Q(\tilde\theta \mid \bar\theta) \ge Q(\theta \mid \bar\theta)$: ánh xạ của bước M là đóng. Theo tính liên tục, $\ell(\tilde\theta) = \ell(\bar\theta) = \ell^*$. Áp dụng @thm:gmm-em-ascent cho bước từ $\bar\theta$ đến $\tilde\theta$: $0 = \ell(\tilde\theta) - \ell(\bar\theta) \ge Q(\tilde\theta \mid \bar\theta) - Q(\bar\theta \mid \bar\theta) \ge 0$. Vậy $\bar\theta$ cũng cực đại hóa $Q(\cdot \mid \bar\theta)$, và vì $\Theta$ mở và $f(x, z; \theta)$ khả vi theo $\theta$, phần 2 của @exr:gmm-fisher cho thấy $\bar\theta$ là một điểm tới hạn của $\ell$, với $\ell(\bar\theta) = \ell^*$.
:::

::: solution exr:gmm-bic-faithful
Chương trình in ra các giá trị của bảng trong @sec:gmm-convergence. Với $k = 3$, các trọng số và các trung bình, xếp theo thời gian chờ trung bình, là 0.362 tại $(55.18, 4.56)$, 0.324 tại $(79.19, 3.84)$ và 0.314 tại $(84.49, 1.89)$. Với $k = 4$ chúng là 0.240 tại $(52.10, 4.52)$, 0.327 tại $(72.48, 4.40)$, 0.133 tại $(79.50, 2.98)$ và 0.300 tại $(84.63, 1.89)$. Thành phần của các lần phun dài, vốn rộng theo thời gian chờ tại $k = 2$, tách thành các lần phun sau thời gian chờ ngắn và các lần phun sau thời gian chờ dài. Các lần phun ngắn vẫn ở cùng nhau.
:::

::: solution exr:gmm-waits-bic
Các giá trị log hợp lý là $-1210.49$, $-1157.54$, $-1156.28$ và $-1150.34$, và các giá trị BIC là 2432.38, 2343.59, 2358.17 và 2363.39, nên $k = 2$ có BIC nhỏ nhất. Tại $k = 4$ quy tắc loại bỏ 3 trong 20 lần chạy. Mỗi lần kết thúc tại $\ell = -1141.51$, với các trọng số 0.0636, 0.2594, 0.6736 và 0.0033 và các trung bình 49.52, 55.96, 80.59 và 108.00. Các phương sai là 1.04, 27.27, 48.06 và $10^{-6}$. Thành phần cuối cùng nằm trên thời gian chờ dài nhất, 108 phút, chỉ xuất hiện một lần. Trọng số của nó là $1/299 < 2/299$ và phương sai của nó nằm ở ngưỡng sàn: đó là gai nhọn của phần 1 trong @thm:gmm-unbounded. BIC của nó là 2345.72. Với ngưỡng sàn $10^{-7}$, phương sai giảm xuống $10^{-7}$. Gai nhọn chứa một điểm và có một trị riêng, nên $\ell$ tăng thêm $\frac12 \log 10 = 1.15$ và BIC giảm $\log 10 = 2.30$ xuống 2343.41, thấp hơn giá trị với $k = 2$. Không có quy tắc, việc chọn $k$ sẽ phụ thuộc vào ngưỡng sàn.
:::

::: solution exr:gmm-penguins-doubt
Đánh số 342 con chim có đủ số đo từ 0, theo thứ tự trong tệp dữ liệu. Các con chim 72 và 130 là Adelie, với độ trách nhiệm lớn nhất 0.711 và 0.797. Các con chim 277, 282, 304, 306, 328 và 338 là Chinstrap, với 0.881, 0.662, 0.832, 0.553, 0.621 và 0.898. Độ trách nhiệm của chúng đối với cụm Gentoo bằng 0 khi làm tròn đến ba chữ số, nên sự phân vân là giữa Adelie và Chinstrap. Chỉ số Rand hiệu chỉnh của hỗn hợp và k-means là 0.8242.
:::

::: solution exr:gmm-auto-rate
Chương trình tìm được
$$ J = \begin{pmatrix} 0.015075 & -7.0516 \\ -9.858 \cdot 10^{-6} & 0.009077 \end{pmatrix} , $$
với các trị riêng 0.020937 và 0.003216, so với $m / n = 0.015075$. Các sai số của $\beta$ là $-3.58 \cdot 10^{-4}$ lúc ban đầu và $-6.02 \cdot 10^{-6}$, $-1.21 \cdot 10^{-7}$, $-2.52 \cdot 10^{-9}$, $-5.28 \cdot 10^{-11}$ và $-1.11 \cdot 10^{-12}$ sau năm bước. Các tỉ số là 0.0168, 0.0201, 0.0208, 0.0209 và 0.0209, và chúng dần tới trị riêng lớn nhất. Trị riêng này lớn hơn $m / n$ vì các xe có giá trị bị thiếu đều nhẹ: các $d_i$ của chúng có tổng $-2807$, nên $C$ liên kết hệ số chặn với hệ số góc.
:::

::: solution exr:gmm-lean-log
```lean
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith

theorem gmm_log_le_sub_one (x : ℝ) (hx : 0 < x) : Real.log x ≤ x - 1 :=
  Real.log_le_sub_one_of_pos hx

theorem gmm_log_le_sub_one' (x : ℝ) (hx : 0 < x) : Real.log x ≤ x - 1 := by
  have h := Real.add_one_le_exp (Real.log x)
  rw [Real.exp_log hx] at h
  linarith
```
Chứng minh thứ hai áp dụng $y + 1 \le e^y$ tại $y = \log x$, cho $\log x + 1 \le e^{\log x} = x$, và `linarith` chuyển số 1 sang vế kia. Với $x = \pi_j / \hat\pi_j$, bất đẳng thức này cho các trọng số của @thm:gmm-m-step, và với $x = Y$ nó cho bước đi từ bất đẳng thức Jensen đến bất đẳng thức Gibbs.
:::
