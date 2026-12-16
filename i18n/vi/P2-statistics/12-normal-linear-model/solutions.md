---
title: "Lời giải"
source: content/P2-statistics/12-normal-linear-model/solutions.md
source_hash: "8a9fd96d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nlm-model
1. $\hat{\sigma}^2 = \frac{24}{12} = 2$ và $s^2 = \frac{24}{8} = 3$.
2. Theo @eq:nlm-split, với mỗi $\sigma^2$ cố định, hàm hợp lý lớn nhất tại nơi $\lVert\mathbf{y} - X\mathbf{b}\rVert^2$ nhỏ nhất, và điểm này không phụ thuộc vào $\sigma^2$.
3. Phần dư $\mathbf{y} - X\hat{\boldsymbol{\beta}}$ trực giao với không gian cột của $X$, còn $X(\hat{\boldsymbol{\beta}} - \mathbf{b})$ nằm trong không gian đó.
:::

::: answer chk:nlm-linear-unbiased
1. Có, các trọng số $\frac14, \frac12, \frac14$ có tổng bằng 1. Phương sai là $\sigma^2(\frac1{16} + \frac14 + \frac1{16}) = 0.375\sigma^2$, so với $\frac13\sigma^2$ của trung bình.
2. $\sum_i c_i = \frac{-1 - 1 + 1 + 1}{6} = 0$ và $\sum_i c_ix_i = \frac{-1 - 2 + 4 + 5}{6} = 1$.
3. Có: $(2, 1, 1) = (1, 1, 0) + (1, 0, 1)$ nằm trong không gian hàng. Nó là tổng của hai trung bình nhóm.
:::

::: answer chk:nlm-gauss-markov
1. Với $\mathbf{a} = (1, 3)$, ước lượng qua hai điểm đầu mút cho $\sigma^2(1.325 - 2.25 + 1.125) = 0.2\sigma^2$ và bình phương tối thiểu cho $\sigma^2(1.1 - 1.8 + 0.9) = 0.2\sigma^2$. Cả hai đều bằng $\operatorname{Var}\bar Y$.
2. Tính không chệch: ước lượng ridge có kỳ vọng $(X^{\mathsf T}X + \lambda I)^{-1}X^{\mathsf T}X\boldsymbol{\beta} \ne \boldsymbol{\beta}$.
3. Công thức $\operatorname{Var}\mathbf{c}^{\mathsf T}\mathbf{Y} = \sigma^2\lVert\mathbf{c}\rVert^2$ cần điều kiện đó. Với một ma trận hiệp phương sai khác, phương sai được đo bằng một dạng toàn phương khác, và phép tách trực giao không còn cho giá trị nhỏ nhất.
:::

::: answer chk:nlm-gls
1. Các trọng số tỉ lệ với $1, \frac14, \frac14$, nên chúng là $\frac23, \frac16, \frac16$.
2. $\operatorname{Cov}V^{-1/2}\boldsymbol{\varepsilon} = V^{-1/2}(\sigma^2V)V^{-1/2} = \sigma^2 I_n$.
3. Hệ số góc có trọng số, với $0.247\sigma^2$ so với $0.3\sigma^2$. Hệ số góc thông thường có phương sai lớn hơn $1.22$ lần.
:::

::: answer chk:nlm-quadratic-forms
1. Không. Ma trận $\begin{pmatrix} 1 & 0.5 \\ 0.5 & 1 \end{pmatrix}$ có các trị riêng $1.5$ và $0.5$, không phải 0 và 1.
2. Kỳ vọng là $4 + 6 = 10$ và phương sai là $8 + 24 = 32$.
3. $\bar Z = \mathbf{b}^{\mathsf T}\mathbf{Z}$ với $\mathbf{b} = \frac1n\mathbf{1}$, và $\sum_i(Z_i - \bar Z)^2 = \mathbf{Z}^{\mathsf T}A\mathbf{Z}$ với $A = I - \frac1n\mathbf{1}\mathbf{1}^{\mathsf T}$. Vì $A\mathbf{b} = \mathbf{0}$, mệnh đề áp dụng được.
:::

::: answer chk:nlm-cochran
1. $\chi^2(1)$, $\chi^2(4)$ và $\chi^2(15)$, độc lập.
2. Chúng có thể có tổng bằng $I_5$, chẳng hạn $\operatorname{diag}(1, 1, 0, 0, 0)$, $\operatorname{diag}(0, 0, 1, \frac12, 0)$ và $\operatorname{diag}(0, 0, 0, \frac12, 1)$. Chúng không thể đều là phép chiếu, vì theo chiều ngược lại, khi đó tổng các hạng sẽ là 5, không phải 6.
3. $1$, $3$ và $20$.
:::

::: answer chk:nlm-f-test
1. $F = \frac{12/2}{50/25} = 3$, với các bậc tự do 2 và 25.
2. $\operatorname{RSS}_0$ là một cực tiểu trên tập nhỏ hơn gồm các vectơ $\mathbf{b}$ với $C\mathbf{b} = \mathbf{0}$.
3. $\lambda = \frac{1}{\sigma^2}\sum_i n_i(\mu_i - \bar\mu)^2$ tuyến tính theo cỡ các nhóm khi các trung bình cố định.
:::

::: answer chk:nlm-ellipsoids
1. $\sqrt{3 \cdot 3.10} = 3.05$, khoảng $1.46$ lần $t_{20, 0.025}$.
2. $X^{\mathsf T}X$ có trị riêng nhỏ $0.845$, vì các tải trọng đều dương và các cột $\mathbf{1}$ và $\mathbf{x}$ hướng theo những phương gần nhau.
3. Rộng hơn. Dải dùng $\sqrt{2F_{2, n-2, \alpha}}$, lớn hơn $t_{n-2, \alpha/2}$, để phủ mọi $x$ cùng lúc.
:::

::: answer chk:nlm-robustness
1. Không cần tính chuẩn: tính không chệch của $\hat{\boldsymbol{\beta}}$ và $s^2$, ma trận hiệp phương sai $\sigma^2(X^{\mathsf T}X)^{-1}$ và các định lý của Gauss, Markov và Aitken. Các phân phối $t$, khi bình phương và $F$ chính xác, và do đó các mức và độ phủ chính xác, cần tính chuẩn.
2. Không. Giá trị mũ lớn nhất không tiến về 0, nên phân phối của $F$ phụ thuộc vào phân phối của sai số tại điểm đó.
3. $(1 - 0.6)\sigma^2 = 0.4\sigma^2$.
:::

## Bài tập

::: solution exr:nlm-blue-mean
1. $\mathbf{Y} = \mathbf{1}\mu + \boldsymbol{\varepsilon}$ với $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2\operatorname{diag}(1, 1, 4)$.
2. Các trọng số tỉ lệ với $1, 1, \frac14$, nên chúng là $\frac49, \frac49, \frac19$, và giá trị ước lượng là $\frac{4 \cdot 10.2 + 4 \cdot 9.8 + 10.6}{9} = 10.067$.
3. Phương sai là $\sigma^2(\frac{16}{81} + \frac{16}{81} + \frac{4}{81}) = \frac{4}{9}\sigma^2 = 0.444\sigma^2$. Trung bình thông thường có $\frac{1 + 1 + 4}{9}\sigma^2 = 0.667\sigma^2$.
:::

::: solution exr:nlm-one-coefficient
1. $T = \frac{1.5}{0.6} = 2.5$, nên $F = 6.25$, với các bậc tự do 1 và 20.
2. $6.25 > 4.351$, nên $H_0$ bị bác bỏ. Giá trị p là $0.021$.
3. $s^2 = \frac{40}{20} = 2$, và phần 1 của @thm:nlm-f-test cho $\operatorname{RSS}_0 - \operatorname{RSS} = qFs^2 = 12.5$, nên $\operatorname{RSS}_0 = 52.5$.
:::

::: solution exr:nlm-cochran-df
1. $n = 30$, và các hạng là 1, 4 và 25.
2. 4 và 25.
3. $4 + 25 = 29 = n - 1$. Hai phần tách không gian con trực giao với $\mathbf{1}$, có số chiều $n - 1$; tổng của hai tổng bình phương là $\sum_{i,j}(Y_{ij} - \bar Y)^2$.
:::

::: solution exr:nlm-mle-bias
1. $E\frac{\operatorname{RSS}}{c} = \frac{m\sigma^2}{c}$ và $\operatorname{Var}\frac{\operatorname{RSS}}{c} = \frac{2m\sigma^4}{c^2}$. Sai số bình phương trung bình là phương sai cộng bình phương độ chệch (@thm:pest-bias-variance).
2. Với $u = \frac1c$, cực tiểu hóa $2mu^2 + (mu - 1)^2$. Đạo hàm $4mu + 2m(mu - 1)$ triệt tiêu tại $u = \frac{1}{m + 2}$.
3. $m = 7$. Các giá trị là $\frac27\sigma^4 = 0.286\sigma^4$ với $c = 7$, $0.222\sigma^4$ với $c = 9$ và $0.230\sigma^4$ với $c = 10$. Ước lượng hợp lý cực đại có $c = n = 10$, và nó tốt hơn ước lượng không chệch $s^2$.
:::

::: solution exr:nlm-projection-form
1. $J^2 = 3J$, nên $A^2 = I - \frac23J + \frac19J^2 = A$ và $B^2 = \frac19J^2 = B$. Các hạng bằng các vết, là 2 và 1.
2. $\chi^2(2)$ và $\chi^2(1)$ theo @thm:nlm-idempotent-chi-squared. $AB = \frac13J - \frac19J^2 = 0$, nên chúng độc lập theo @prop:nlm-craig.
3. $\mathbf{Z}^{\mathsf T}B\mathbf{Z} = \frac13(Z_1 + Z_2 + Z_3)^2 = 3\bar Z^2$ và $\mathbf{Z}^{\mathsf T}A\mathbf{Z} = \sum_i Z_i^2 - 3\bar Z^2 = \sum_i(Z_i - \bar Z)^2$.
:::

::: solution exr:nlm-noncentral-direct
1. $E\,Y_i^2 = \operatorname{Var}Y_i + (EY_i)^2 = 1 + \mu_i^2$. Cộng theo $i$.
2. $\operatorname{Var}(2\mu_iZ_i + Z_i^2) = 4\mu_i^2 + 2 + 4\mu_i\operatorname{Cov}(Z_i, Z_i^2)$, và $\operatorname{Cov}(Z_i, Z_i^2) = EZ_i^3 = 0$.
3. Các $Y_i^2$ độc lập, nên phương sai là $\sum_i(2 + 4\mu_i^2) = 2r + 4\lambda$.
:::

::: solution exr:nlm-two-rss
1. $F = \frac{30/3}{120/34} = 2.833$, với các bậc tự do 3 và 34.
2. Không: $2.833 < 2.883$. Giá trị p là $0.053$.
3. $\operatorname{RSS} = \operatorname{TSS}(1 - R^2)$ và $\operatorname{RSS}_0 = \operatorname{TSS}(1 - R_0^2)$, nên $F = \frac{(R^2 - R_0^2)/q}{(1 - R^2)/(n - p)}$.
:::

::: solution exr:nlm-wh-anscombe
1. $\sqrt{2 \cdot 4.2565} = 2.918$.
2. Tại $x = 9$, $q = \frac1{11}$, và các nửa độ rộng là $2.918 \cdot 1.2366 \cdot 0.3015 = 1.088$ cho dải và $0.843$ cho khoảng theo từng điểm. Tại $x = 14$, $q = \frac1{11} + \frac{25}{110} = 0.318$, và chúng là $2.035$ và $1.578$.
3. $q(x)$ phụ thuộc vào $(x - \bar x)^2$, và cả hai điểm đều cách $\bar x = 9$ một khoảng 5.
:::

::: solution exr:nlm-m-positive
$M$ đối xứng, và $\mathbf{u}^{\mathsf T}M\mathbf{u} = (C^{\mathsf T}\mathbf{u})^{\mathsf T}G(C^{\mathsf T}\mathbf{u}) \ge 0$, với đẳng thức chỉ khi $C^{\mathsf T}\mathbf{u} = \mathbf{0}$. $q$ hàng của $C$ độc lập tuyến tính vì $C$ có hạng $q$, nên $C^{\mathsf T}\mathbf{u} = \mathbf{0}$ buộc $\mathbf{u} = \mathbf{0}$. Không có điều kiện về hạng, $M$ chỉ nửa xác định dương.
:::

::: solution exr:nlm-ellipsoid-order
1. Với tích trong $\mathbf{v}^{\mathsf T}\Sigma_i^{-1}\mathbf{w}$, bất đẳng thức Cauchy-Schwarz cho $|\mathbf{a}^{\mathsf T}\mathbf{u}| \le \sqrt{\mathbf{a}^{\mathsf T}\Sigma_i\mathbf{a}}\sqrt{\mathbf{u}^{\mathsf T}\Sigma_i^{-1}\mathbf{u}}$, nên $\mathbf{u} \in E_i$ kéo theo cận đó. Ngược lại, lấy $\mathbf{a} = \Sigma_i^{-1}\mathbf{u}$ và $Q = \mathbf{u}^{\mathsf T}\Sigma_i^{-1}\mathbf{u}$: cận trở thành $Q \le \sqrt{kQ}$, nên $Q \le k$.
2. Nếu $\mathbf{u} \in E_1$, thì $|\mathbf{a}^{\mathsf T}\mathbf{u}| \le \sqrt{k\,\mathbf{a}^{\mathsf T}\Sigma_1\mathbf{a}} \le \sqrt{k\,\mathbf{a}^{\mathsf T}\Sigma_2\mathbf{a}}$ với mọi $\mathbf{a}$, nên $\mathbf{u} \in E_2$.
3. Lấy $\Sigma_1 = \operatorname{Cov}\hat{\boldsymbol{\beta}}$ và $\Sigma_2 = \operatorname{Cov}\tilde{\boldsymbol{\beta}}$. Với $\mathbf{a} = (1, 3)$, $\Sigma_2\mathbf{a} = \Sigma_1\mathbf{a}$, nên hai elip có cùng hai tiếp tuyến với pháp tuyến $\mathbf{a}$, và cùng các tiếp điểm $\pm\frac{\sqrt k\,\Sigma_1\mathbf{a}}{\sqrt{\mathbf{a}^{\mathsf T}\Sigma_1\mathbf{a}}}$.
:::

::: solution exr:nlm-restricted
1. Cho gradient của $\lVert\mathbf{y} - X\mathbf{b}\rVert^2 + 2\boldsymbol{\mu}^{\mathsf T}C\mathbf{b}$ bằng không: $X^{\mathsf T}X\mathbf{b} = X^{\mathsf T}\mathbf{y} - C^{\mathsf T}\boldsymbol{\mu}$, nên $\mathbf{b} = \hat{\boldsymbol{\beta}} - GC^{\mathsf T}\boldsymbol{\mu}$. Ràng buộc cho $M\boldsymbol{\mu} = C\hat{\boldsymbol{\beta}}$.
2. $\tilde{\boldsymbol{\beta}} = K\hat{\boldsymbol{\beta}}$ với $K = I - GC^{\mathsf T}M^{-1}C$, nên $\operatorname{Cov}\tilde{\boldsymbol{\beta}} = \sigma^2KGK^{\mathsf T}$. Khai triển và dùng $CGC^{\mathsf T} = M$: hai trong các số hạng chéo triệt tiêu số hạng cuối, và còn lại $\sigma^2(G - GC^{\mathsf T}M^{-1}CG)$.
3. $E\tilde{\boldsymbol{\beta}} = K\boldsymbol{\beta} = \boldsymbol{\beta} - GC^{\mathsf T}M^{-1}C\boldsymbol{\beta} = \boldsymbol{\beta}$ khi $C\boldsymbol{\beta} = \mathbf{0}$, và hiệu của các ma trận hiệp phương sai là $\sigma^2GC^{\mathsf T}M^{-1}CG$, một ma trận nửa xác định dương. Định lý so sánh các ước lượng không chệch với mọi $\boldsymbol{\beta}$, còn $\tilde{\boldsymbol{\beta}}$ chỉ không chệch dưới $H_0$. Trong mô hình rút gọn, nó là ước lượng bình phương tối thiểu.
:::

::: solution exr:nlm-three-tests
1. Với $x > 0$, $x - 1 \ge \log x \ge 1 - \frac1x$. Áp dụng điều này với $x = \rho$ và nhân với $n$.
2. $\rho = 1 + \frac{qF}{n - p}$ tăng theo $F$, và mỗi thống kê tăng theo $\rho$.
3. Mỗi kiểm định bác bỏ khi $F$ vượt một hằng số, và mức chính xác buộc hằng số đó là $F_{q, n-p, \alpha}$. Với điểm chung $\chi^2_{q, \alpha}$, các bất đẳng thức của phần 1 làm $W$ bác bỏ thường xuyên nhất và $\mathrm{LM}$ ít thường xuyên nhất.
:::

::: solution exr:nlm-independence-converse
1. Theo @eq:nlm-weighted-sum, phương sai là $2\sum_j\lambda_j^2 = 2\operatorname{tr}S^2$.
2. Tính độc lập cho $\operatorname{Var}(Q_A + Q_B) = 2\operatorname{tr}A^2 + 2\operatorname{tr}B^2$. Phần 1 cho $2\operatorname{tr}(A + B)^2 = 2\operatorname{tr}A^2 + 2\operatorname{tr}B^2 + 4\operatorname{tr}(AB)$. Vậy $\operatorname{tr}(AB) = 0$.
3. $\operatorname{tr}((BA)^{\mathsf T}BA) = \operatorname{tr}(AB^2A) = \operatorname{tr}(ABA) = \operatorname{tr}(A^2B) = \operatorname{tr}(AB)$. Vế trái là tổng bình phương các phần tử của $BA$, nên $BA = 0$ và $AB = (BA)^{\mathsf T} = 0$.
:::

::: hint exr:nlm-cochran-1934
Hãy tìm điều kiện về hạng của các dạng cộng lại thành tổng bình phương toàn phần, và so sánh nó với điều kiện $\sum_i r_i = n$ của @thm:nlm-cochran. Với phân tích hiệp phương sai, hãy tìm xem ông cộng những dạng nào và mỗi dạng có bao nhiêu bậc tự do.
:::

::: hint exr:nlm-aitken-1936
Hãy tìm ma trận đặt trọng số cho các phần dư trong tổng bình phương của ông; nó đóng vai trò của $V^{-1}$. Chứng minh của ông so sánh phương sai của một tổ hợp tuyến tính không chệch bất kỳ với phương sai của ước lượng của ông, như trong phần 1 của @thm:nlm-gauss-markov.
:::

::: hint exr:nlm-plackett-1950
Với phần 1, nhân vế phải với $A + \mathbf{x}\mathbf{x}^{\mathsf T}$ và rút gọn. Với phần 2, viết ước lượng mới thành $(A + \mathbf{x}\mathbf{x}^{\mathsf T})^{-1}(X^{\mathsf T}\mathbf{y} + \mathbf{x}y)$ và dùng phần 1; vectơ $\mathbf{k}$ gom các số hạng lại.
:::

::: solution exr:nlm-compute
1. Cận là $\frac{1.36}{\sqrt{4000}} = 0.0215$, và khoảng cách nên nằm dưới cận này với khoảng 95 phần trăm các hạt giống. Phép kiểm thử `TestSimulatedFUnderNull` chạy cùng phép kiểm tra với $\sigma = 2$ và hạt giống 12.
2. Ở đây $\lambda = 5.625$, và tỉ lệ các giá trị lớn hơn $F_{2, 12, 0.05} = 3.885$ nên cách $0.449$ không quá khoảng $0.02$.
3. Với $n$ phần tử mỗi nhóm, $\lambda = 1.125n$ và các bậc tự do là 2 và $3n - 3$. Lực là $0.891$ với $n = 12$ và $0.917$ với $n = 13$, nên cần 13 phần tử mỗi nhóm.
:::
