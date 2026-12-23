---
title: "Các ellipsoid tin cậy"
source: content/P2-statistics/12-normal-linear-model/08-nlm-ellipsoids.md
source_hash: "52276ee6"
translator: agent
reviewed_by: ""
---

Một [[confidence-interval|khoảng tin cậy]] cho mỗi hệ số trả lời từng câu hỏi một. Ta thường muốn một khẳng định về nhiều hệ số cùng lúc: những cặp $(\beta_0, \beta_1)$ nào phù hợp với dữ liệu, hay những đường thẳng nào có thể là đường thẳng thật. Đảo ngược kiểm định $F$ cho một miền trong $\mathbb{R}^p$ cho cả vectơ $\boldsymbol{\beta}$. Miền này là một ellipsoid, và bóng của nó trên các đường thẳng cho những khoảng đúng đồng thời với mọi tổ hợp tuyến tính.

## Ellipsoid

Viết $G = (X^{\mathsf T}X)^{-1}$, như trong @sec:nlm-f-test.

::: definition def:nlm-confidence-ellipsoid (Ellipsoid tin cậy)
Trong mô hình tuyến tính chuẩn, **ellipsoid tin cậy** cho $\boldsymbol{\beta}$ ở mức $1 - \alpha$ là tập
$$ E_\alpha = \big\{\mathbf{b} \in \mathbb{R}^p : (\hat{\boldsymbol{\beta}} - \mathbf{b})^{\mathsf T}X^{\mathsf T}X(\hat{\boldsymbol{\beta}} - \mathbf{b}) \le p\,s^2F_{p, n-p, \alpha}\big\} . $$ {#eq:nlm-ellipsoid}
Với $q$ tổ hợp độc lập $C\boldsymbol{\beta}$, ellipsoid là $\{\mathbf{d} \in \mathbb{R}^q : (C\hat{\boldsymbol{\beta}} - \mathbf{d})^{\mathsf T}M^{-1}(C\hat{\boldsymbol{\beta}} - \mathbf{d}) \le q\,s^2F_{q, n-p, \alpha}\}$, với $M = CGC^{\mathsf T}$.
:::

::: lean def:nlm-confidence-ellipsoid
:::

::: proposition prop:nlm-ellipsoid (Ellipsoid có độ phủ đúng)
Trong mô hình tuyến tính chuẩn, $\mathbb{P}(\boldsymbol{\beta} \in E_\alpha) = 1 - \alpha$ với mọi $\boldsymbol{\beta}$ và $\sigma^2$. Điều tương tự đúng với ellipsoid của $C\boldsymbol{\beta}$.
:::

::: proof
Theo @thm:ols-normal-inference, $\hat{\boldsymbol{\beta}} - \boldsymbol{\beta} \sim \mathcal{N}_p(\mathbf{0}, \sigma^2G)$. Vậy $\frac{1}{\sigma^2}(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})^{\mathsf T}G^{-1}(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta}) = \lVert\sigma^{-1}G^{-1/2}(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})\rVert^2 \sim \chi^2(p)$, vì vectơ bên trong là chuẩn tắc. Nó là một hàm của $\hat{\boldsymbol{\beta}}$, nên nó độc lập với $\frac{\operatorname{RSS}}{\sigma^2} \sim \chi^2(n - p)$. Do đó tỉ số
$$ \frac{(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})^{\mathsf T}X^{\mathsf T}X(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})/p}{s^2} $$
có phân phối $F(p, n - p)$, và $\boldsymbol{\beta} \in E_\alpha$ đúng khi tỉ số này không vượt quá $F_{p, n-p, \alpha}$. Với $C\boldsymbol{\beta}$, hãy dùng $C\hat{\boldsymbol{\beta}} - C\boldsymbol{\beta} \sim \mathcal{N}_q(\mathbf{0}, \sigma^2M)$ theo cùng cách.
:::

::: lean prop:nlm-ellipsoid
:::

Ellipsoid là tập các giá trị $\mathbf{b}$ mà kiểm định $F$ của $H_0 : \boldsymbol{\beta} = \mathbf{b}$ không bác bỏ, như trong tính đối ngẫu giữa kiểm định và tập tin cậy (@thm:hyt-duality). Theo @eq:nlm-split, nó cũng là tập các $\mathbf{b}$ với $\lVert\mathbf{y} - X\mathbf{b}\rVert^2 \le \operatorname{RSS}(1 + \frac{p}{n - p}F_{p, n-p, \alpha})$: các vectơ hệ số có phép khớp không tệ hơn nhiều so với phép khớp tốt nhất.

Hình dạng của nó đến từ $X^{\mathsf T}X$. Gọi $\mathbf{u}_1, \dots, \mathbf{u}_p$ là các vectơ riêng trực chuẩn của $X^{\mathsf T}X$ với các trị riêng $\lambda_1, \dots, \lambda_p$ (@cor:principal-axes). Các trục của $E_\alpha$ hướng theo các $\mathbf{u}_j$, và nửa độ dài của trục $j$ là $\sqrt{p\,s^2F_{p, n-p, \alpha}/\lambda_j}$. Các trị riêng nhỏ cho các trục dài: dữ liệu không phân biệt được các vectơ $\mathbf{b}$ khác nhau theo hướng $\mathbf{u}_j$.

::: example ex:nlm-spring-ellipse (Elip của lò xo)
Với lò xo, $X^{\mathsf T}X = \begin{pmatrix} 5 & 15 \\ 15 & 55 \end{pmatrix}$ có các trị riêng $0.845$ và $59.155$. Với $s^2 = 0.633$ và $F_{2, 3, 0.05} = 9.552$, cận là $2 \cdot 0.633 \cdot 9.552 = 12.10$. Các nửa trục là $\sqrt{12.10/0.845} = 3.78$ và $\sqrt{12.10/59.155} = 0.452$. Trục dài hướng theo $(-0.964, 0.267)$: một hệ số chặn lớn hơn cùng một hệ số góc nhỏ hơn khớp gần như tốt bằng, vì mọi tải trọng đều dương.
:::

## Các khoảng cho mọi tổ hợp

::: proposition prop:nlm-scheffe-shadows (Các khoảng Scheffé)
Trong mô hình tuyến tính chuẩn, với xác suất $1 - \alpha$, mọi $\mathbf{a} \in \mathbb{R}^p$ thỏa
$$ \big|\mathbf{a}^{\mathsf T}\hat{\boldsymbol{\beta}} - \mathbf{a}^{\mathsf T}\boldsymbol{\beta}\big| \le \sqrt{p\,F_{p, n-p, \alpha}}\;s\sqrt{\mathbf{a}^{\mathsf T}G\mathbf{a}} . $$ {#eq:nlm-scheffe}
Khoảng $\{\mathbf{a}^{\mathsf T}\mathbf{b} : \mathbf{b} \in E_\alpha\}$ là bóng của ellipsoid trên hướng $\mathbf{a}$, và nó chính là khoảng @eq:nlm-scheffe.
:::

::: proof
Đặt $k = p\,s^2F_{p, n-p, \alpha}$ và $\mathbf{u} = \mathbf{b} - \hat{\boldsymbol{\beta}}$. Trên $\mathbb{R}^p$, $\langle\mathbf{v}, \mathbf{w}\rangle = \mathbf{v}^{\mathsf T}G^{-1}\mathbf{w}$ là một tích trong, vì $G^{-1} = X^{\mathsf T}X$ xác định dương. Với tích trong này, $\mathbf{a}^{\mathsf T}\mathbf{u} = \langle G\mathbf{a}, \mathbf{u}\rangle$ và $\langle G\mathbf{a}, G\mathbf{a}\rangle = \mathbf{a}^{\mathsf T}G\mathbf{a}$. Theo bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz),
$$ |\mathbf{a}^{\mathsf T}\mathbf{u}| \le \sqrt{\mathbf{a}^{\mathsf T}G\mathbf{a}}\,\sqrt{\mathbf{u}^{\mathsf T}G^{-1}\mathbf{u}} , $$
với đẳng thức khi $\mathbf{u}$ là một bội của $G\mathbf{a}$. Vậy giá trị lớn nhất của $\mathbf{a}^{\mathsf T}\mathbf{u}$ trên $\mathbf{u}^{\mathsf T}G^{-1}\mathbf{u} \le k$ là $\sqrt{k\,\mathbf{a}^{\mathsf T}G\mathbf{a}}$, điều này chứng minh khẳng định về bóng. Nếu $\boldsymbol{\beta} \in E_\alpha$, thì $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$ nằm trong mọi bóng, nên @eq:nlm-scheffe đúng với mọi $\mathbf{a}$. Ngược lại, nếu @eq:nlm-scheffe đúng với mọi $\mathbf{a}$, lấy $\mathbf{a} = G^{-1}(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})$: khi đó $\mathbf{a}^{\mathsf T}G\mathbf{a} = Q$ và $|\mathbf{a}^{\mathsf T}(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})| = Q$, trong đó $Q = (\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})^{\mathsf T}G^{-1}(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})$, nên $Q \le \sqrt{kQ}$ và $Q \le k$. Hai biến cố bằng nhau, và biến cố thứ nhất có xác suất $1 - \alpha$ theo @prop:nlm-ellipsoid.
:::

::: lean prop:nlm-scheffe-shadows
:::

Các khoảng đúng với mọi $\mathbf{a}$, kể cả những $\mathbf{a}$ được chọn sau khi xem dữ liệu. Cái giá phải trả là hệ số nhân $\sqrt{p\,F_{p, n-p, \alpha}}$ thay cho $t_{n-p, \alpha/2}$. Nếu các tổ hợp cần quan tâm nằm trong một không gian con có số chiều $d$, chẳng hạn không gian $k - 1$ chiều của các [[contrast|tương phản]] của $k$ trung bình nhóm, cùng chứng minh đó cho hệ số nhân $\sqrt{d\,F_{d, n-p, \alpha}}$. Henry Scheffé công bố phương pháp này cho mọi tương phản trong phân tích phương sai vào năm 1953 [@scheffe1953], và Chương 11 dùng nó dưới tên [[scheffe-method|phương pháp Scheffé]] (@thm:anova-scheffe).

::: example ex:nlm-three-intervals (Ba loại khoảng cho lò xo)
Với lò xo, $n - p = 3$. Các khoảng 95 phần trăm riêng lẻ dùng $t_{3, 0.025} = 3.182$. Các khoảng cho hai hệ số với hiệu chỉnh Bonferroni dùng $t_{3, 0.0125} = 4.177$. Các khoảng Scheffé dùng $\sqrt{2 \cdot 9.552} = 4.371$. Với các sai số chuẩn $0.835$ và $0.252$:

| Phương pháp | Hệ số nhân | $\beta_0$ | $\beta_1$ |
| --- | --- | --- | --- |
| $t$ riêng lẻ | 3.182 | $[-1.36, 3.96]$ | $[0.10, 1.70]$ |
| Bonferroni | 4.177 | $[-2.19, 4.79]$ | $[-0.15, 1.95]$ |
| Scheffé | 4.371 | $[-2.35, 4.95]$ | $[-0.20, 2.00]$ |

Với hai hệ số cố định, các khoảng Bonferroni ngắn hơn các khoảng Scheffé. Các khoảng Scheffé phủ mọi tổ hợp $\mathbf{a}^{\mathsf T}\boldsymbol{\beta}$, còn các khoảng Bonferroni chỉ phủ hai tổ hợp đã được chọn trước.
:::

::: pitfall pit:nlm-separate-intervals (Các khoảng riêng lẻ không phải là một miền đồng thời)
Hai khoảng 95 phần trăm riêng lẻ tạo thành một hình chữ nhật, và hình chữ nhật đó không có độ phủ 95 phần trăm. Độ phủ có thể thấp tới 90 phần trăm. Nó cũng có hình dạng sai. Khi $\hat\beta_0$ và $\hat\beta_1$ tương quan, như trong @fig:nlm-ellipsoid, hai góc của hình chữ nhật chứa những cặp khớp dữ liệu kém. Hình chữ nhật cũng bỏ sót những cặp gần hai đầu trục dài vốn khớp tốt. Để có một khẳng định đồng thời, hãy dùng elip.
:::

::: figure fig:nlm-ellipsoid {fig=p2-nlm-ellipsoid width=1}
Elip tin cậy 95 phần trăm cho $(\beta_0, \beta_1)$ của lò xo, có tâm tại $(1.3, 0.9)$. Hình chữ nhật nét đứt được tạo bởi các khoảng Scheffé, tức bóng của elip trên hai trục, và nó tiếp xúc với elip ở cả bốn cạnh. Hình chữ nhật nét chấm được tạo bởi các khoảng Bonferroni. Hai góc của nó nằm xa bên ngoài elip: đó là những cặp giá trị mà không đường thẳng nào gần dữ liệu ủng hộ.
:::

## Dải Working-Hotelling

Với một đường thẳng, $p = 2$, và các tổ hợp $\beta_0 + \beta_1x$ với mọi $x$ thực là các giá trị của đường thẳng thật. Các khoảng Scheffé cho những tổ hợp này tạo thành một dải đúng đồng thời cho cả đường thẳng.

::: proposition prop:nlm-working-hotelling (Dải Working-Hotelling)
Trong mô hình chuẩn $Y_i = \beta_0 + \beta_1x_i + \varepsilon_i$, với $q(x) = \frac1n + \frac{(x - \bar x)^2}{S_{xx}}$, xác suất để
$$ \beta_0 + \beta_1x \in \hat\beta_0 + \hat\beta_1x \pm \sqrt{2F_{2, n-2, \alpha}}\;s\sqrt{q(x)} \quad\text{với mọi } x \in \mathbb{R} $$
ít nhất bằng $1 - \alpha$.
:::

::: proof
Lấy $\mathbf{a} = (1, x)$ trong @prop:nlm-scheffe-shadows với $p = 2$. Khi đó $\mathbf{a}^{\mathsf T}G\mathbf{a} = q(x)$ theo @prop:ols-mean-response. Biến cố của @prop:nlm-scheffe-shadows có xác suất $1 - \alpha$, và nó kéo theo biến cố của dải.
:::

::: lean prop:nlm-working-hotelling
:::

Tập mọi đường thẳng nằm trong dải chính là tập mọi đường thẳng có $(\beta_0, \beta_1)$ trong elip, như @fig:nlm-working-hotelling cho thấy với lò xo. **Dải Working-Hotelling** được Holbrook Working và Harold Hotelling đưa ra vào năm 1929 [@working1929].

::: figure fig:nlm-working-hotelling {fig=p2-nlm-working-hotelling width=1}
Dữ liệu lò xo, đường bình phương tối thiểu, các khoảng 95 phần trăm theo từng điểm cho đáp ứng trung bình (dải trong) và dải Working-Hotelling 95 phần trăm (dải ngoài). Cả hai dải hẹp nhất tại $\bar x = 3$. Các đường mảnh được vẽ từ những điểm trên biên của elip tin cậy, và mỗi đường đều nằm trong dải ngoài.
:::

Tại $x = 3$, $q = 0.2$ và các nửa độ rộng là $3.182 \cdot 0.796 \cdot \sqrt{0.2} = 1.133$ cho khoảng theo từng điểm và $4.371 \cdot 0.796 \cdot \sqrt{0.2} = 1.556$ cho dải. Tại $x = 0$ và $x = 6$, $q = 1.1$, và chúng là $2.656$ và $3.648$. Dải rộng hơn theo hệ số $\frac{4.371}{3.182} = 1.37$ tại mọi $x$.

## Tính toán

Hàm `Ellipse` của `linmodel` vẽ biên của elip cho $(\beta_i, \beta_j)$. Gọi $S$ là khối $2 \times 2$ của $s^2G$ cho hai hệ số này, $L$ là thừa số Cholesky của nó, và $r = \sqrt{2F_{2, n-p, \alpha}}$. Ánh xạ $\mathbf{w} \mapsto L\mathbf{w}$ biến đường tròn bán kính $r$ thành elip $\mathbf{u}^{\mathsf T}S^{-1}\mathbf{u} = r^2$, vì $(L\mathbf{w})^{\mathsf T}(LL^{\mathsf T})^{-1}L\mathbf{w} = \lVert\mathbf{w}\rVert^2$.

Các hàm `Scheffe` và `WorkingHotelling` tính @eq:nlm-scheffe và dải. Một phép kiểm thử kiểm tra rằng giá trị lớn nhất của $\beta_1$ trên các điểm của elip là đầu mút trên của khoảng Scheffé cho $\beta_1$.

::: check chk:nlm-ellipsoids
1. Một mô hình có $p = 3$, $n = 23$ và $F_{3, 20, 0.05} = 3.10$. Hãy tìm hệ số nhân Scheffé, và so sánh nó với $t_{20, 0.025} = 2.086$.
2. Vì sao elip tin cậy của @ex:nlm-spring-ellipse dài và mảnh?
3. Tại một $x$ cố định, dải Working-Hotelling rộng hơn hay hẹp hơn khoảng theo từng điểm?
:::
