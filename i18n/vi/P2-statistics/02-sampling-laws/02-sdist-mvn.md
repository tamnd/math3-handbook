---
title: Phân phối chuẩn nhiều chiều
source: content/P2-statistics/02-sampling-laws/02-sdist-mvn.md
source_hash: "01f2a2de"
translator: agent
reviewed_by: ""
---

Một mẫu $X_1, \ldots, X_n$ là một vectơ ngẫu nhiên $\mathbf{X}$ trong $\mathbb{R}^n$. Để nghiên cứu $\overline{X}$ và $S^2$ cùng lúc, ta cần phân phối đồng thời của $\mathbf{X}$ và của các ảnh tuyến tính của nó. Với các mẫu chuẩn, các phân phối chuẩn nhiều chiều chứa tất cả những phân phối này. P1 đã gặp trường hợp hai biến (@def:bivariate-normal); mục này xây dựng trường hợp tổng quát từ các biến chuẩn tắc độc lập, như P1 đã xây dựng $\mathcal{N}(\mu, \sigma^2)$ dưới dạng $\mu + \sigma Z$.

## Vectơ kỳ vọng và ma trận hiệp phương sai

Vectơ là vectơ cột, viết bằng chữ đậm, và $\mathbf{a}^{\mathsf T}$ là chuyển vị. Cho $\mathbf{X} = (X_1, \ldots, X_p)^{\mathsf T}$ là một vectơ ngẫu nhiên có các thành phần với phương sai hữu hạn. Kỳ vọng của nó là vectơ $\mathbb{E}[\mathbf{X}]$ có các thành phần $\mathbb{E}[X_i]$. **Ma trận hiệp phương sai** của nó là ma trận cỡ $p \times p$
$$ \operatorname{Cov}(\mathbf{X}) = \mathbb{E}\big[(\mathbf{X} - \mathbb{E}\mathbf{X})(\mathbf{X} - \mathbb{E}\mathbf{X})^{\mathsf T}\big] , $$
có phần tử $(i, j)$ là $\operatorname{Cov}(X_i, X_j)$ (@def:covariance). Đường chéo chứa các phương sai. Ma trận này đối xứng, vì $\operatorname{Cov}(X_i, X_j) = \operatorname{Cov}(X_j, X_i)$.

Cho $B$ là một ma trận cỡ $q \times p$ và $\mathbf{c}$ là một vectơ trong $\mathbb{R}^q$. Kỳ vọng có tính tuyến tính, nên $\mathbb{E}[B\mathbf{X} + \mathbf{c}] = B \, \mathbb{E}[\mathbf{X}] + \mathbf{c}$. Vectơ $B\mathbf{X} + \mathbf{c}$ trừ đi kỳ vọng của nó là $B(\mathbf{X} - \mathbb{E}\mathbf{X})$, nên
$$ \operatorname{Cov}(B\mathbf{X} + \mathbf{c}) = \mathbb{E}\big[B(\mathbf{X} - \mathbb{E}\mathbf{X})(\mathbf{X} - \mathbb{E}\mathbf{X})^{\mathsf T} B^{\mathsf T}\big] = B \operatorname{Cov}(\mathbf{X}) \, B^{\mathsf T} . $$ {#eq:sdist-cov-rule}
Với $B = \mathbf{a}^{\mathsf T}$ là một hàng duy nhất, quy tắc cho $\operatorname{Var}(\mathbf{a}^{\mathsf T}\mathbf{X}) = \mathbf{a}^{\mathsf T} \operatorname{Cov}(\mathbf{X}) \, \mathbf{a}$. Phương sai không bao giờ âm, nên một ma trận hiệp phương sai là nửa xác định dương (@def:positive-semidefinite), như ma trận hiệp phương sai mẫu của A1 (@thm:covariance-psd). Nó suy biến khi một tổ hợp $\mathbf{a}^{\mathsf T}\mathbf{X}$ nào đó có phương sai 0, tức là khi $\mathbf{X}$ nằm trong một siêu phẳng với xác suất 1.

## Định nghĩa

Một vectơ chuẩn tắc trong $\mathbb{R}^k$ là một vectơ $\mathbf{Z} = (Z_1, \ldots, Z_k)^{\mathsf T}$ gồm các biến chuẩn tắc độc lập. Kỳ vọng của nó là $\mathbf{0}$ và ma trận hiệp phương sai của nó là ma trận đơn vị $I_k$.

::: definition def:sdist-mvn (Phân phối chuẩn nhiều chiều)
Một vectơ ngẫu nhiên $\mathbf{X}$ trong $\mathbb{R}^p$ có **phân phối chuẩn nhiều chiều** nếu $\mathbf{X} = \boldsymbol{\mu} + A\mathbf{Z}$ với một vectơ $\boldsymbol{\mu}$ trong $\mathbb{R}^p$, một ma trận $A$ cỡ $p \times k$ và một vectơ chuẩn tắc $\mathbf{Z}$ trong $\mathbb{R}^k$. Với $\Sigma = AA^{\mathsf T}$, ta viết $\mathbf{X} \sim \mathcal{N}_p(\boldsymbol{\mu}, \Sigma)$.
:::

Theo @eq:sdist-cov-rule, $\boldsymbol{\mu}$ là kỳ vọng của $\mathbf{X}$ và $\Sigma = A I_k A^{\mathsf T}$ là ma trận hiệp phương sai của nó. Nhiều ma trận $A$ cho cùng một $\Sigma$; hàm sinh mômen cho thấy phân phối chỉ phụ thuộc vào $\Sigma$. Với một vectơ ngẫu nhiên, hàm này là $M_{\mathbf{X}}(\mathbf{t}) = \mathbb{E}[e^{\mathbf{t}^{\mathsf T}\mathbf{X}}]$ với $\mathbf{t}$ trong $\mathbb{R}^p$. Đặt $\mathbf{s} = A^{\mathsf T}\mathbf{t}$, để $\mathbf{t}^{\mathsf T} A \mathbf{Z} = \mathbf{s}^{\mathsf T}\mathbf{Z} = \sum_j s_j Z_j$. Các $Z_j$ độc lập, và $\mathbb{E}[e^{sZ_j}] = e^{s^2/2}$ (@prop:mgf-normal), nên
$$ M_{\mathbf{X}}(\mathbf{t}) = e^{\mathbf{t}^{\mathsf T}\boldsymbol{\mu}} \prod_{j=1}^k e^{s_j^2 / 2} = \exp\Big(\mathbf{t}^{\mathsf T}\boldsymbol{\mu} + \frac12 \mathbf{t}^{\mathsf T}\Sigma\mathbf{t}\Big) , $$ {#eq:sdist-mvn-mgf}
vì $\sum_j s_j^2 = \mathbf{s}^{\mathsf T}\mathbf{s} = \mathbf{t}^{\mathsf T}AA^{\mathsf T}\mathbf{t}$. Hàm sinh mômen chỉ phụ thuộc vào $\boldsymbol{\mu}$ và $\Sigma$. Định lý duy nhất (@thm:mgf-uniqueness) đúng cho các vectơ ngẫu nhiên: hai vectơ có hàm sinh mômen hữu hạn và bằng nhau gần $\mathbf{0}$ thì có cùng phân phối. Ta dùng định lý này mà không chứng minh; chứng minh đi qua các hàm đặc trưng trong $\mathbb{R}^p$ [@billingsley1995]. Vậy phân phối $\mathcal{N}_p(\boldsymbol{\mu}, \Sigma)$ được định nghĩa tốt.

Về câu hỏi thứ hai, mọi $\Sigma$ nửa xác định dương đều xuất hiện. Định lý phổ (@thm:spectral-real) viết $\Sigma = Q\Lambda Q^{\mathsf T}$ với $Q$ trực giao và $\Lambda$ chéo có các phần tử $\lambda_i \ge 0$. Ma trận $A = Q\Lambda^{1/2}$, với các phần tử $\sqrt{\lambda_i}$ trên đường chéo của $\Lambda^{1/2}$, thỏa $AA^{\mathsf T} = \Sigma$. Khi $\Sigma$ xác định dương, thừa số Cholesky (@thm:cholesky) là một lựa chọn khác, và đó là lựa chọn mà các chương trình dùng để mô phỏng các vectơ chuẩn.

## Ánh xạ affine

::: theorem thm:sdist-mvn-affine (Ảnh affine của vectơ chuẩn)
Cho $\mathbf{X} \sim \mathcal{N}_p(\boldsymbol{\mu}, \Sigma)$, cho $B$ là một ma trận cỡ $q \times p$ và cho $\mathbf{c}$ là một vectơ trong $\mathbb{R}^q$. Khi đó
$$ B\mathbf{X} + \mathbf{c} \sim \mathcal{N}_q(B\boldsymbol{\mu} + \mathbf{c}, \, B\Sigma B^{\mathsf T}) . $$
Nói riêng, mỗi thành phần $X_i$ có phân phối $\mathcal{N}(\mu_i, \Sigma_{ii})$, và mỗi tổ hợp $\mathbf{a}^{\mathsf T}\mathbf{X}$ có phân phối $\mathcal{N}(\mathbf{a}^{\mathsf T}\boldsymbol{\mu}, \mathbf{a}^{\mathsf T}\Sigma\mathbf{a})$.
:::

::: proof
Viết $\mathbf{X} = \boldsymbol{\mu} + A\mathbf{Z}$ với $AA^{\mathsf T} = \Sigma$. Khi đó $B\mathbf{X} + \mathbf{c} = (B\boldsymbol{\mu} + \mathbf{c}) + (BA)\mathbf{Z}$, có dạng của @def:sdist-mvn với ma trận $BA$. Ma trận hiệp phương sai của nó là $BA(BA)^{\mathsf T} = BAA^{\mathsf T}B^{\mathsf T} = B\Sigma B^{\mathsf T}$. Với các trường hợp riêng, lấy $B$ là hàng $\mathbf{e}_i^{\mathsf T}$ hoặc hàng $\mathbf{a}^{\mathsf T}$, với $\mathbf{c} = \mathbf{0}$.
:::

Định lý nói rằng họ phân phối này đóng với các ánh xạ affine, và các tham số biến đổi theo các quy tắc của @eq:sdist-cov-rule. Với $p = 1$, đó là quy tắc nói rằng $a X + b$ có phân phối chuẩn (@thm:normal-affine). @fig:sdist-affine cho thấy ánh xạ tác động lên một đám mây điểm.

::: figure fig:sdist-affine {fig=p2-sdist-affine width=1}
Bên trái: 1500 lần rút một vectơ chuẩn tắc $\mathbf{Z}$ trong mặt phẳng, cùng đường tròn $\lVert \mathbf{z} \rVert = 2$. Bên phải: ảnh $\boldsymbol{\mu} + A\mathbf{Z}$ của cùng các điểm đó, với $\boldsymbol{\mu} = (1, 2)^{\mathsf T}$ và các hàng $(1.5, 0)$ và $(0.9, 0.6)$ của $A$, cùng ảnh của đường tròn. Ma trận hiệp phương sai là $\Sigma = AA^{\mathsf T}$ với các hàng $(2.25, 1.35)$ và $(1.35, 1.17)$. Ma trận hiệp phương sai mẫu của 1500 điểm ảnh lệch khỏi $\Sigma$ không quá 0.05 ở mỗi phần tử.
:::

::: example ex:sdist-two-tests (Bài kiểm tra nào được điểm cao hơn?)
Điểm của một học sinh ở hai bài kiểm tra là $(X_1, X_2) \sim \mathcal{N}_2(\boldsymbol{\mu}, \Sigma)$ với $\boldsymbol{\mu} = (60, 65)^{\mathsf T}$, các độ lệch chuẩn 10 và 12, và hệ số tương quan 0.6. Vậy $\Sigma$ có các hàng $(100, 72)$ và $(72, 144)$. Xác suất để Minh, một học sinh được chọn ngẫu nhiên, đạt điểm cao hơn ở bài thứ hai là bao nhiêu? Hiệu số là $X_2 - X_1 = \mathbf{a}^{\mathsf T}\mathbf{X}$ với $\mathbf{a} = (-1, 1)^{\mathsf T}$. Theo @thm:sdist-mvn-affine, nó có phân phối chuẩn với kỳ vọng $65 - 60 = 5$ và phương sai
$$ \mathbf{a}^{\mathsf T}\Sigma\mathbf{a} = 100 - 2 \cdot 72 + 144 = 100 . $$
Vậy $\mathbb{P}(X_2 > X_1) = \mathbb{P}(\mathcal{N}(5, 100) > 0) = \Phi(0.5) \approx 0.691$.
:::

## Mật độ

Khi $\Sigma$ suy biến, $\mathbf{X}$ nằm trên một không gian con affine thực sự của $\mathbb{R}^p$, và nó không có mật độ. Khi $\Sigma$ xác định dương, nó có mật độ.

::: proposition prop:sdist-mvn-density (Mật độ của một vectơ chuẩn)
Cho $\mathbf{X} \sim \mathcal{N}_p(\boldsymbol{\mu}, \Sigma)$ với $\Sigma$ xác định dương. Khi đó $\mathbf{X}$ có mật độ
$$ f(\mathbf{x}) = \frac{1}{(2\pi)^{p/2} \sqrt{\det \Sigma}} \exp\Big(-\frac12 (\mathbf{x} - \boldsymbol{\mu})^{\mathsf T}\Sigma^{-1}(\mathbf{x} - \boldsymbol{\mu})\Big) , \qquad \mathbf{x} \in \mathbb{R}^p . $$ {#eq:sdist-mvn-density}
:::

::: proof
Vì phân phối chỉ phụ thuộc vào $\boldsymbol{\mu}$ và $\Sigma$, ta có thể lấy $\mathbf{X} = \boldsymbol{\mu} + A\mathbf{Z}$ với $A$ vuông khả nghịch, chẳng hạn thừa số Cholesky, để $k = p$. Vectơ $\mathbf{Z}$ có mật độ $(2\pi)^{-p/2} e^{-\mathbf{z}^{\mathsf T}\mathbf{z}/2}$. Ánh xạ $\mathbf{z} \mapsto \boldsymbol{\mu} + A\mathbf{z}$ là một song ánh của $\mathbb{R}^p$ với ánh xạ ngược $\mathbf{x} \mapsto A^{-1}(\mathbf{x} - \boldsymbol{\mu})$, có ma trận Jacobi là $A^{-1}$. Theo phép đổi biến (@thm:change-of-variables), ở dạng của @thm:jd-change-of-variables cho $p$ biến, $\mathbf{X}$ có mật độ
$$ f(\mathbf{x}) = (2\pi)^{-p/2} \exp\Big(-\frac12 \lVert A^{-1}(\mathbf{x} - \boldsymbol{\mu}) \rVert^2\Big) \, |\det A^{-1}| . $$
Bây giờ $\lVert A^{-1}\mathbf{y} \rVert^2 = \mathbf{y}^{\mathsf T}(A^{-1})^{\mathsf T}A^{-1}\mathbf{y} = \mathbf{y}^{\mathsf T}(AA^{\mathsf T})^{-1}\mathbf{y} = \mathbf{y}^{\mathsf T}\Sigma^{-1}\mathbf{y}$, và $\det \Sigma = (\det A)^2$, nên $|\det A^{-1}| = (\det \Sigma)^{-1/2}$.
:::

Với $p = 2$, @eq:sdist-mvn-density là mật độ chuẩn hai chiều của P1 (@def:bivariate-normal). Mật độ không đổi trên các tập mà dạng toàn phương $(\mathbf{x} - \boldsymbol{\mu})^{\mathsf T}\Sigma^{-1}(\mathbf{x} - \boldsymbol{\mu})$ không đổi. Với $\Sigma = Q\Lambda Q^{\mathsf T}$, các tập này là những ellipsoid tâm $\boldsymbol{\mu}$ có các trục hướng theo các vectơ riêng của $\Sigma$, với nửa độ dài tỉ lệ với $\sqrt{\lambda_i}$. @fig:sdist-mvn-contours vẽ chúng trong mặt phẳng.

::: figure fig:sdist-mvn-contours {fig=p2-sdist-mvn-contours width=1}
Các đường mức của ba mật độ chuẩn trong mặt phẳng, mỗi mật độ ở các mức mà $(\mathbf{x} - \boldsymbol{\mu})^{\mathsf T}\Sigma^{-1}(\mathbf{x} - \boldsymbol{\mu}) = 1, 4, 9$. Các đoạn thẳng là các trục của ellipse: các vectơ riêng của $\Sigma$ nhân với $\sqrt{\lambda_i}$. Bên trái: $\Sigma = I$, các đường tròn. Ở giữa: $\Sigma$ chéo với các phần tử 2 và 0.5. Bên phải: $\Sigma$ với các phương sai 1 và hệ số tương quan 0.8, có các trị riêng 1.8 và 0.2 và các trục nằm dọc theo các đường chéo.
:::

## Các thành phần không tương quan thì độc lập

Với các biến ngẫu nhiên bất kỳ, độc lập kéo theo hiệp phương sai bằng không, còn chiều ngược lại thì sai. Với các thành phần của một vectơ chuẩn, chiều ngược lại đúng.

::: theorem thm:sdist-mvn-independence (Các khối không tương quan của một vectơ chuẩn thì độc lập)
Cho $\mathbf{X} \sim \mathcal{N}_p(\boldsymbol{\mu}, \Sigma)$, và tách $\mathbf{X}$ thành hai khối $\mathbf{X}_1$ trong $\mathbb{R}^{p_1}$ và $\mathbf{X}_2$ trong $\mathbb{R}^{p_2}$, với $\Sigma$ được tách theo cùng cách thành các khối $\Sigma_{11}$, $\Sigma_{12}$, $\Sigma_{21}$ và $\Sigma_{22}$. Khi đó $\mathbf{X}_1$ và $\mathbf{X}_2$ độc lập khi và chỉ khi $\Sigma_{12} = 0$, tức là khi mỗi thành phần của $\mathbf{X}_1$ không tương quan với mỗi thành phần của $\mathbf{X}_2$. Điều tương tự đúng với nhiều hơn hai khối.
:::

::: proof
Nếu các khối độc lập thì hiệp phương sai của một thành phần của khối này với một thành phần của khối kia bằng 0 (@thm:expectation-product-independent). Ngược lại, cho $\Sigma_{12} = 0$; khi đó $\Sigma_{21} = \Sigma_{12}^{\mathsf T} = 0$. Tách $\mathbf{t}$ thành $\mathbf{t}_1$ và $\mathbf{t}_2$. Dạng toàn phương trong @eq:sdist-mvn-mgf không có số hạng chéo: $\mathbf{t}^{\mathsf T}\Sigma\mathbf{t} = \mathbf{t}_1^{\mathsf T}\Sigma_{11}\mathbf{t}_1 + \mathbf{t}_2^{\mathsf T}\Sigma_{22}\mathbf{t}_2$. Vậy
$$ M_{\mathbf{X}}(\mathbf{t}) = \exp\Big(\mathbf{t}_1^{\mathsf T}\boldsymbol{\mu}_1 + \frac12 \mathbf{t}_1^{\mathsf T}\Sigma_{11}\mathbf{t}_1\Big) \exp\Big(\mathbf{t}_2^{\mathsf T}\boldsymbol{\mu}_2 + \frac12 \mathbf{t}_2^{\mathsf T}\Sigma_{22}\mathbf{t}_2\Big) . $$
Theo @thm:sdist-mvn-affine, $\mathbf{X}_1 \sim \mathcal{N}_{p_1}(\boldsymbol{\mu}_1, \Sigma_{11})$ và $\mathbf{X}_2 \sim \mathcal{N}_{p_2}(\boldsymbol{\mu}_2, \Sigma_{22})$. Cho $\mathbf{Y}_1$ và $\mathbf{Y}_2$ là hai vectơ độc lập có hai phân phối này. Hàm sinh mômen của cặp $(\mathbf{Y}_1, \mathbf{Y}_2)$ là tích các hàm sinh mômen của chúng, chính là vế phải ở trên. Theo tính duy nhất, hai khối của $\mathbf{X}$ độc lập.
:::

Với các khối cỡ 1: các thành phần của một vectơ chuẩn có $\Sigma$ chéo là độc lập. P1 đã chứng minh điều này cho hai thành phần từ mật độ (@thm:jd-bivariate-normal-independence). Định lý cần phân phối đồng thời là chuẩn, như lỗi hay gặp tiếp theo cho thấy.

::: pitfall pit:sdist-normal-margins (Các thành phần chuẩn chưa tạo thành một vectơ chuẩn)
Cho $Z$ có phân phối chuẩn tắc và cho $\varepsilon = \pm 1$ với các xác suất $\frac12$, độc lập với $Z$. Đặt $W = \varepsilon Z$. Khi đó $W$ có phân phối chuẩn tắc, và $\operatorname{Cov}(Z, W) = \mathbb{E}[\varepsilon] \, \mathbb{E}[Z^2] = 0$. Nhưng $|W| = |Z|$, nên chúng không độc lập. Vectơ $(Z, W)$ không có phân phối chuẩn: $Z + W$ bằng 0 với xác suất $\frac12$, trái với @thm:sdist-mvn-affine. P1 đã nêu cùng ý này ở @pit:jd-normal-marginals.
:::

::: check chk:sdist-mvn
1. Cho $\mathbf{X} \sim \mathcal{N}_3(\mathbf{0}, I_3)$. Hãy cho biết phân phối của $X_1 + X_2 + X_3$ và phân phối của cặp $(X_1 + X_2, X_1 - X_2)$. Hai thành phần của cặp này có độc lập không?
2. Ma trận có các hàng $(1, 2)$ và $(2, 1)$ có thể là ma trận hiệp phương sai của một vectơ ngẫu nhiên không?
3. Cho $\mathbf{X} \sim \mathcal{N}_2(\mathbf{0}, \Sigma)$ với các phương sai 4 và 9 và hiệp phương sai 3. Tìm số $b$ để $X_2 - bX_1$ độc lập với $X_1$.
:::
