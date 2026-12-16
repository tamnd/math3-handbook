---
title: Lời giải
source: content/P2-statistics/04-maximum-likelihood/solutions.md
source_hash: "ecf100fb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mle-likelihood
1. $L_4(\lambda) = \prod_i e^{-\lambda} \frac{\lambda^{x_i}}{x_i!} \propto \lambda^6 e^{-4\lambda}$, vì tổng các số đếm là 6.
2. $L_2(3) = 0$, vì giá trị 5 là không thể khi $\theta = 3$. $L_2(6) = \frac{1}{6^2} = \frac{1}{36}$.
3. $\frac{L(0.2)}{L(0.5)} = 0.4^7 \cdot 1.6^{13} \approx 0.74$, nên $p = 0.5$ hợp lý hơn, với hệ số khoảng 1.36.
:::

::: answer chk:mle-estimators
1. $\hat\lambda = \bar x = 1.5$, và theo @prop:mle-invariance MLE của $e^{-\lambda}$ là $e^{-1.5} \approx 0.22$.
2. $\ell_n(v) = -\frac n2 \log v - \frac{1}{2v} \sum x_i^2$ đạt cực đại tại $\hat v = \frac1n \sum_i x_i^2$.
3. $L_5(\theta) = \theta^{-5}$ khi $\theta < \min_i x_i = 0.8$ và $2\theta > \max_i x_i = 4.7$, và bằng 0 trong các trường hợp còn lại. Không $\theta$ nào thỏa mãn cả hai, nên $L_5 = 0$ ở mọi nơi: dữ liệu mâu thuẫn với mô hình, và không có MLE.
:::

::: answer chk:mle-information
1. $\log f = \log\lambda - \lambda x$, nên $S(\lambda; x) = \frac1\lambda - x$, và $I(\lambda) = \operatorname{Var} X = \frac{1}{\lambda^2}$.
2. $E\big(\frac X\lambda - 1\big)^2 = \frac{\operatorname{Var} X}{\lambda^2} = \frac{1}{\lambda}$, như trong ví dụ.
3. $I_{40}(0.1) = \frac{40}{0.1 \cdot 0.9} \approx 444$, theo @prop:mle-information-additive.
:::

::: answer chk:mle-cramer-rao
1. Cận là $\frac{p(1-p)}{n}$, và $\bar X$ đạt cận đó.
2. $\frac{\sigma^2}{n} = \frac{4}{25} = 0.16$.
3. Không. $\operatorname{Var} X_1 = \lambda$, gấp năm lần cận $\frac\lambda5$.
:::

::: answer chk:mle-consistency
1. $D = \frac12 \log 2 + \frac12 \log\frac23 \approx 0.144$. Theo thứ tự ngược lại, $\frac14 \log\frac12 + \frac34 \log\frac32 \approx 0.131$.
2. Nếu $f_{\theta_j} = f_{\theta_0}$ thì $\ell_n(\theta_j) = \ell_n(\theta_0)$ với mọi mẫu, và hàm hợp lý không thể phân biệt hai giá trị.
3. Có: $\ell_n(\mu) = -\frac12 \sum_i (x_i - \mu)^2 + c$ có $\ell_n'' = -n < 0$.
:::

::: answer chk:mle-asymptotic
1. $\frac{1}{I(p)} = p(1-p)$. Với $g(p) = \log\frac{p}{1-p}$, $g'(p) = \frac{1}{p(1-p)}$, nên phương sai tiệm cận là $\frac{g'(p)^2}{I(p)} = \frac{1}{p(1-p)}$.
2. Với $g(\lambda) = e^{-\lambda}$ và $I = \frac1\lambda$, giới hạn là $\mathcal N(0, \lambda e^{-2\lambda})$.
3. Giá $(0, \theta)$ phụ thuộc vào $\theta$, nên các điều kiện chính quy không thỏa mãn. MLE hội tụ với tốc độ $\frac1n$, không phải $\frac{1}{\sqrt n}$.
:::

::: answer chk:mle-computing
1. $S_n = \frac T\lambda - n$ và $\ell_n'' = -\frac{T}{\lambda^2}$, nên phương pháp Newton cho $\lambda_1 = 2\lambda_0 - \frac{n\lambda_0^2}{T}$, bằng $\bar x$ chỉ khi $\lambda_0 = \bar x$. Phương pháp điểm Fisher với $I_n = \frac n\lambda$ cho $\lambda_1 = \frac Tn = \bar x$ từ mọi điểm xuất phát.
2. Giữa các đỉnh, $\ell$ lồi, với $\ell'' > 0$, và bước Newton $-\frac{S}{\ell''}$ khi đó hướng xuống dốc, về phía một cực tiểu. Bước điểm Fisher $\frac{S}{I_n}$ cùng dấu với $S$, nên nó hướng lên dốc.
3. Mỗi $r_i$ gần 1, nên $w_{k+1}$ gần 1 bất kể $w_k$ là bao nhiêu.
:::

::: answer chk:mle-standard-errors
1. $I_4(\hat\lambda) = \frac{4}{1.5}$ và $J_4(\hat\lambda) = \frac{T}{\hat\lambda^2} = \frac{6}{2.25} = \frac{4}{1.5}$, nên cả hai cho $\operatorname{se} = \sqrt{0.375} \approx 0.61$.
2. $I^{-1} = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$, nên phương sai tiệm cận là 1. Khi $\theta_2$ đã biết, nó là $\frac{1}{2}$.
3. Với $\sigma$ lớn, số hạng $-10\log\sigma$ giảm chậm; với $\sigma$ nhỏ, số hạng $-\frac{W}{2\sigma^2}$ giảm nhanh. Đường cong dốc hơn ở bên trái.
:::

## Bài tập

::: solution exr:mle-three-models
1. $\hat p = \frac{7}{20} = 0.35$, với $\ell'' < 0$ như trong @ex:mle-bernoulli.
2. $\ell_8(\lambda) = 16 \log\lambda - 8\lambda + c$, nên $\hat\lambda = 2$, và $\ell_8'' = -\frac{16}{\lambda^2} < 0$.
3. Tổng là 15, nên $\ell_4(\lambda) = 4\log\lambda - 15\lambda$ và $\hat\lambda = \frac{4}{15} \approx 0.267$ mỗi năm, với $\ell_4'' = -\frac{4}{\lambda^2} < 0$.
:::

::: solution exr:mle-uniform-max
1. $M \le t$ đúng khi và chỉ khi mọi $X_i \le t$, nên $P(M \le t) = (\frac t\theta)^n$. Mật độ là $\frac{n t^{n-1}}{\theta^n}$, và $E M = \int_0^\theta \frac{n t^n}{\theta^n} \, dt = \frac{n}{n+1}\theta$.
2. Theo tính bất biến, MLE của $\frac\theta2$ là $\frac{4.7}{2} = 2.35$. Trung bình mẫu là $2.94$, chính là giá trị ước lượng mômen của $\frac\theta2$.
3. Nó bị chệch, vì $E M < \theta$. Nó vững: $P(M \le \theta - \varepsilon) = (1 - \frac\varepsilon\theta)^n \to 0$.
:::

::: solution exr:mle-bernoulli-information
1. Xem @ex:mle-information-examples.
2. $p(1-p)$ lớn nhất tại $p = \frac12$, nên thông tin nhỏ nhất tại đó, với giá trị 4.
3. Sai số chuẩn là $\sqrt{\frac{p(1-p)}{n}} \le \frac{1}{2\sqrt n}$, không vượt quá $0.02$ khi $n \ge 625$.
:::

::: solution exr:mle-normal-hessian
1. $\ell_n = -\frac n2 \log v - \frac{1}{2v}\sum_i (x_i - \mu)^2 + c$. Các phương trình $\frac1v \sum_i (x_i - \mu) = 0$ và $-\frac{n}{2v} + \frac{1}{2v^2} \sum_i (x_i - \mu)^2 = 0$ cho $\hat\mu = \bar x$ và $\hat v = \frac Wn$.
2. Các đạo hàm cấp hai là $-\frac nv$, $-\frac{1}{v^2}\sum_i(x_i - \mu)$ và $\frac{n}{2v^2} - \frac{1}{v^3}\sum_i (x_i - \mu)^2$. Tại MLE chúng bằng $-\frac{n}{\hat v}$, $0$ và $-\frac{n}{2\hat v^2}$. Một ma trận đường chéo với các phần tử âm thì xác định âm.
3. Theo $(\mu, \sigma)$, ma trận Hesse tại MLE là ma trận đường chéo với các phần tử $-\frac{n}{\hat\sigma^2}$ và $-\frac{2n}{\hat\sigma^2}$. Cả hai đều âm, như trong @ex:mle-normal.
:::

::: solution exr:mle-function
1. $\hat\lambda = \frac{4}{15}$, nên MLE của trung vị là $3.75 \log 2 \approx 2.60$ năm.
2. $P(X > 5) = e^{-5\lambda}$, với MLE $e^{-5 \cdot 4/15} = e^{-4/3} \approx 0.264$.
3. Với $g(\lambda) = e^{-5\lambda}$, $g'(\lambda) = -5e^{-5\lambda}$ và $I(\lambda) = \frac{1}{\lambda^2}$, phương sai tiệm cận của $\sqrt n(g(\hat\lambda) - g(\lambda))$ là $25\lambda^2 e^{-10\lambda}$. Sai số chuẩn thay thế trực tiếp với $n = 4$ vào khoảng $0.18$.
:::

::: solution exr:mle-normal-information
1. Đạo hàm cấp hai của $\log f$ theo $\mu$ là $-\frac{1}{\sigma^2}$, nên $I = \frac{1}{\sigma^2}$, và $\operatorname{Var}\bar X = \frac{\sigma^2}{n}$ chính là cận.
2. $\log f = -\frac12 \log v - \frac{x^2}{2v} + c$ có đạo hàm cấp hai $\frac{1}{2v^2} - \frac{x^2}{v^3}$, với trung bình $-\frac{1}{2v^2}$. Vậy $I(v) = \frac{1}{2v^2}$. MLE là $\hat v = \frac1n \sum_i X_i^2$, không chệch với phương sai $\frac{2v^2}{n}$, chính là cận. Nó hiệu quả.
3. Với $v = \sigma^2$, $\frac{dv}{d\sigma} = 2\sigma$, nên $I(\sigma) = \frac{4\sigma^2}{2\sigma^4} = \frac{2}{\sigma^2}$.
:::

::: solution exr:mle-poisson-cr
1. $\frac\lambda n$ cho $\lambda$, và $\frac{\lambda e^{-2\lambda}}{n}$ cho $e^{-\lambda}$.
2. $E(1 - \frac1n)^T = e^{n\lambda(-1/n)} = e^{-\lambda}$.
3. $E(1 - \frac1n)^{2T} = e^{n\lambda((1 - 1/n)^2 - 1)} = e^{-2\lambda + \lambda/n}$, nên phương sai là $e^{-2\lambda}(e^{\lambda/n} - 1)$. Vì $e^u - 1 > u$ với $u > 0$, nó lớn hơn $e^{-2\lambda}\frac\lambda n$.
:::

::: solution exr:mle-kl-normal
1. $\log\frac{f_1}{f_2} = \log\frac{\sigma_2}{\sigma_1} - \frac{(x - \mu_1)^2}{2\sigma_1^2} + \frac{(x - \mu_2)^2}{2\sigma_2^2}$. Dưới $f_1$, $E(X - \mu_1)^2 = \sigma_1^2$ và $E(X - \mu_2)^2 = \sigma_1^2 + (\mu_1 - \mu_2)^2$. Lấy trung bình.
2. $\frac{(\mu_1 - \mu_2)^2}{2\sigma^2}$.
3. $D(\mathcal N(0, 1) \,\|\, \mathcal N(0, 4)) = \log 2 + \frac18 - \frac12 \approx 0.318$, và theo thứ tự ngược lại $-\log 2 + 2 - \frac12 \approx 0.807$.
:::

::: solution exr:mle-hardy-weinberg
1. $\ell = (2n_1 + n_2)\log\theta + (n_2 + 2n_3)\log(1 - \theta) + c$, hàm log hợp lý của $2n_1 + n_2$ lần thành công trong $2n$ phép thử. Vậy $\hat\theta = \frac{2n_1 + n_2}{2n}$.
2. Một người cho hàm điểm $\frac{Y}{\theta} - \frac{2 - Y}{1 - \theta}$, trong đó $Y$, số gen A, có phân phối $\operatorname{Bin}(2, \theta)$. Phương sai của nó là $\frac{2}{\theta(1 - \theta)}$.
3. $\hat\theta = \frac{596 + 489}{2000} = 0.5425$ và $\operatorname{se} = \sqrt{\frac{0.5425 \cdot 0.4575}{2000}} \approx 0.011$.
:::

::: solution exr:mle-gamma-compute
1. Phương pháp Newton trên `GammaProfile` và phương pháp điểm Fisher với thông tin $\psi'(a) - \frac1a$ đi các bước giống nhau, vì độ cong của hàm profile không phụ thuộc vào dữ liệu ngoài $a$. Từ điểm xuất phát mômen, chỉ vài bước là đạt dung sai $10^{-10}$.
2. Với $\psi'(2.5) \approx 0.490$, công thức cho phương sai $0.111$ khi $n = 100$, tức độ lệch chuẩn $0.33$. Phương sai mô phỏng sẽ gần giá trị đó, và lớn hơn một chút, vì $\hat a$ có độ chệch cỡ $\frac1n$.
3. Công thức cho $\frac{2 \cdot 2.5 \cdot 3.5}{100} = 0.175$ với ước lượng mômen. Tỉ số $\frac{0.111}{0.175} \approx 0.63$ là hiệu quả tiệm cận của ước lượng mômen: nó cần khoảng $1.6$ lần số quan sát so với MLE để có cùng độ chính xác.
:::

::: solution exr:mle-biased-bound
1. Trong chứng minh của @thm:mle-cramer-rao, thay $g'(\theta)$ bằng $\frac{d}{d\theta} E_\theta T = g'(\theta) + b'(\theta)$, và $T - g(\theta)$ bằng $T - E_\theta T$.
2. $T$ có độ chệch $-\frac{\lambda}{n+1}$, nên $g' + b' = \frac{n}{n+1}$, và cận là $\frac{n\lambda}{(n+1)^2}$. Phương sai của $T$ là $\frac{n^2}{(n+1)^2} \cdot \frac\lambda n$, bằng cận. Cả hai đều nhỏ hơn $\frac\lambda n$.
3. Sai số bình phương trung bình là $\frac{n\lambda + \lambda^2}{(n+1)^2}$, nhỏ hơn $\frac\lambda n$ khi $n^2 + n\lambda < (n+1)^2$, tức là $\lambda < 2 + \frac1n$. Cận $\frac\lambda n$ chỉ áp dụng cho các ước lượng không chệch.
:::

::: hint exr:mle-gibbs-discrete
1. Áp dụng $\log u \le u - 1$ cho $u = \frac{g(x)}{f(x)}$, nhân với $f(x)$ và cộng trên các $x$ có $f(x) > 0$. 2. Cố định $p$ và đặt $h(q) = D - 2(p - q)^2$. Khi đó $h(p) = 0$ và $h'(q) = (q - p)\big(\frac{1}{q(1-q)} - 4\big)$, cùng dấu với $q - p$ vì $q(1 - q) \le \frac14$.
:::

::: solution exr:mle-exponential-asymptotic
1. $\sqrt n(\bar X_n - \frac1\lambda) \to \mathcal N(0, \frac{1}{\lambda^2})$, và $g(u) = \frac1u$ có $g'(\frac1\lambda)^2 = \lambda^4$, nên giới hạn là $\mathcal N(0, \lambda^2)$. Định lý cho $\frac{1}{I(\lambda)} = \lambda^2$, cùng kết quả.
2. Với $G \sim \operatorname{Gamma}(n, \lambda)$, $E G^{-1} = \frac{\lambda}{n-1}$ và $E G^{-2} = \frac{\lambda^2}{(n-1)(n-2)}$, từ tích phân gamma. Nhân với $n$ và $n^2$, rồi trừ bình phương của trung bình.
3. $E\frac{n-1}{G} = \lambda$ và $\operatorname{Var}\frac{n-1}{G} = \frac{\lambda^2}{n-2}$, lớn hơn cận $\frac{\lambda^2}{n}$. Vậy nó không hiệu quả, nhưng $n$ lần phương sai của nó dần tới $\lambda^2$, nên nó hiệu quả tiệm cận.
:::

::: solution exr:mle-cauchy-two
1. Hàm điểm là $\frac{2(-a - \theta)}{1 + (a + \theta)^2} + \frac{2(a - \theta)}{1 + (a - \theta)^2}$. Cho nó bằng 0 và khai triển, ta được $2\theta(a^2 - 1 - \theta^2) = 0$.
2. Hàm hợp lý đối xứng quanh 0, nên $\pm\sqrt{a^2 - 1}$ có cùng giá trị. Tại $\theta = 0$, đạo hàm cấp hai của $\ell$ là $\frac{4(a^2 - 1)}{(1 + a^2)^2} > 0$, một cực tiểu địa phương. Hàm hợp lý dần tới 0 khi $|\theta| \to \infty$, nên hai nghiệm còn lại là các cực đại toàn cục.
3. Với $a \le 1$, nghiệm duy nhất là 0, và đó là MLE duy nhất.
:::

::: solution exr:mle-laplace-median
1. $\ell_n(\theta) = -\sum_i |x_i - \theta| + c$. Độ dốc của $\sum_i |x_i - \theta|$ là số các $x_i$ nhỏ hơn $\theta$ trừ số các $x_i$ lớn hơn, nên tổng nhỏ nhất tại một trung vị. Với $n$ lẻ, trung vị là một điểm.
2. $E\operatorname{sign}(X - \theta) = P(X > \theta) - P(X < \theta) = 0$, và $\operatorname{sign}^2 = 1$ với xác suất 1, nên $I = 1$.
3. $f(\theta) = \frac12$ cho $\frac{1}{4f(\theta)^2} = 1 = \frac{1}{I}$. Định lý không áp dụng được vì $\log f$ không có đạo hàm tại $x = \theta$.
:::

::: solution exr:mle-fisher-likelihood
1. $\int_0^1 p^7(1-p)^{13} \, dp = \frac{7! \, 13!}{21!}$, và $\binom{20}{7}\frac{7! \, 13!}{21!} = \frac{20!}{21!} = \frac{1}{21}$.
2. Mật độ hậu nghiệm là một hằng số nhân với hàm hợp lý, nên mốt của nó là $\hat p = 0.35$.
3. MLE của $\phi$ là $\log\frac{0.35}{0.65} \approx -0.619$ theo tính bất biến. Với $p = \frac{e^\phi}{1 + e^\phi}$ và $\frac{dp}{d\phi} = p(1-p)$, mật độ của $\phi$ tỉ lệ với $p^8(1-p)^{14}$. Mốt của nó nằm tại $p = \frac{8}{22}$, tức là $\phi = \log\frac{8}{14} \approx -0.560$. Một mật độ thay đổi theo tham số; một hàm hợp lý thì không.
:::

::: solution exr:mle-rao-cramer
1. $\operatorname{Cov}(T, S_{n,j}) = \frac{\partial}{\partial\theta_j} E_\theta T = u_j$, như trong chứng minh cho một tham số. Lấy tổ hợp tuyến tính.
2. Bất đẳng thức Cauchy-Schwarz cho $(c \cdot u)^2 \le \operatorname{Var} T \operatorname{Var}(c \cdot S_n) = \operatorname{Var} T \; c^\top I_n c$. Chọn $c = I_n^{-1} u$: khi đó $c \cdot u = c^\top I_n c = u^\top I_n^{-1} u$.
3. $I_n = n \operatorname{diag}(\frac{1}{\sigma^2}, \frac{1}{2\sigma^4})$, nên các cận là $\frac{\sigma^2}{n}$ cho $\mu$ và $\frac{2\sigma^4}{n}$ cho $\sigma^2$. $\bar X$ đạt cận của nó. $S^2$ có phương sai $\frac{2\sigma^4}{n-1}$ và không đạt cận, dù nó là ước lượng không chệch phương sai nhỏ nhất.
:::
