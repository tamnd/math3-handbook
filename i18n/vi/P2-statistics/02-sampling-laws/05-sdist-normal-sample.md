---
title: Mẫu chuẩn
source: content/P2-statistics/02-sampling-laws/05-sdist-normal-sample.md
source_hash: "36e44dd3"
translator: agent
reviewed_by: ""
---

Bây giờ ta có thể chứng minh sự kiện nằm sau khung bên trái của @fig:sdist-opening. Cho $X_1, \ldots, X_n$ là i.i.d. có phân phối $\mathcal{N}(\mu, \sigma^2)$. Vectơ dữ liệu $\mathbf{X} = (X_1, \ldots, X_n)^{\mathsf T}$ có phân phối $\mathcal{N}_n(\mu\mathbf{1}, \sigma^2 I)$: nó bằng $\mu\mathbf{1} + \sigma\mathbf{Z}$ với $\mathbf{Z}$ là một vectơ chuẩn tắc. Trung bình mẫu và phương sai mẫu là hai phần trong cách tách $\mathbf{X}$ theo đường thẳng của $\mathbf{1}$ và phần bù trực giao của nó, mà @fig:sdist-helmert đã vẽ cho $n = 3$.

## Định lý

::: theorem thm:sdist-normal-sample (Trung bình và phương sai của một mẫu chuẩn)
Cho $X_1, \ldots, X_n$ là i.i.d. có phân phối $\mathcal{N}(\mu, \sigma^2)$ với $n \ge 2$, và cho $\overline{X}$ và $S^2$ là trung bình mẫu và phương sai mẫu. Khi đó

1. $\overline{X} \sim \mathcal{N}(\mu, \frac{\sigma^2}{n})$;
2. $\frac{(n - 1)S^2}{\sigma^2} \sim \chi^2(n - 1)$;
3. $\overline{X}$ và $S^2$ độc lập.
:::

::: proof
Viết $\mathbf{X} = \mu\mathbf{1} + \sigma\mathbf{Z}$, trong đó $\mathbf{Z} = \frac{\mathbf{X} - \mu\mathbf{1}}{\sigma}$ là một vectơ chuẩn tắc trong $\mathbb{R}^n$. Đặt $P = \frac1n \mathbf{1}\mathbf{1}^{\mathsf T}$, ma trận cỡ $n \times n$ có mọi phần tử bằng $\frac1n$. Đó là ma trận chiếu lên đường thẳng sinh bởi $\mathbf{1}$ (@prop:orth-projection-formula), có hạng 1. Với mọi vectơ $\mathbf{z}$, $P\mathbf{z} = \overline{z}\mathbf{1}$, trong đó $\overline{z}$ là trung bình các thành phần, và $(I - P)\mathbf{z} = \mathbf{z} - \overline{z}\mathbf{1}$ là vectơ các độ lệch.

Áp dụng điều này cho $\mathbf{Z}$. Vì $\overline{X} = \mu + \sigma\overline{Z}$ và $X_i - \overline{X} = \sigma(Z_i - \overline{Z})$,
$$ \overline{X} = \mu + \frac{\sigma}{n} \mathbf{1}^{\mathsf T}P\mathbf{Z} , \qquad \frac{(n - 1)S^2}{\sigma^2} = \sum_{i=1}^n (Z_i - \overline{Z})^2 = \lVert (I - P)\mathbf{Z} \rVert^2 . $$
Theo @thm:sdist-projection-chi-squared với $r = 1$, $\lVert (I - P)\mathbf{Z} \rVert^2 \sim \chi^2(n - 1)$, đó là phần 2. Theo cùng định lý đó, $P\mathbf{Z}$ và $(I - P)\mathbf{Z}$ độc lập. Trung bình $\overline{X}$ là một hàm của $P\mathbf{Z}$ và $S^2$ là một hàm của $(I - P)\mathbf{Z}$, nên chúng độc lập (@prop:jd-functions-independent). Đây là phần 3. Phần 1 suy ra từ @thm:sdist-mvn-affine, vì $\overline{X} = \frac1n \mathbf{1}^{\mathsf T}\mathbf{X}$ là một hàm tuyến tính của một vectơ chuẩn, với kỳ vọng và phương sai của @prop:sdist-mean-of-mean.
:::

Tổng của $n$ độ lệch $X_i - \overline{X}$ bằng 0, nên chúng nằm trong một không gian con có số chiều $n - 1$: đó là nguồn gốc của $n - 1$. Ma trận Helmert của @sec:sdist-orthogonal cho một cơ sở như vậy, và @exr:sdist-normal-sample-helmert làm lại chứng minh với ma trận đó.

Theo @prop:sdist-chi-squared-mgf, $\frac{(n - 1)S^2}{\sigma^2}$ có kỳ vọng $n - 1$, điều này lại cho $\mathbb{E}[S^2] = \sigma^2$, và có phương sai $2(n - 1)$, điều này cho
$$ \operatorname{Var}(S^2) = \frac{\sigma^4}{(n - 1)^2} \cdot 2(n - 1) = \frac{2\sigma^4}{n - 1} . $$ {#eq:sdist-var-s2}
Với $n = 10$, độ lệch chuẩn của $S^2$ là $\sigma^2\sqrt{2/9} \approx 0.47\sigma^2$.

::: example ex:sdist-bottles (Một máy rót chai)
Máy của Kenji rót vào các chai những thể tích có phân phối $\mathcal{N}(\mu, \sigma^2)$ với $\sigma = 2$ ml. Mỗi giờ, Kenji đo $n = 10$ chai.

1. Xác suất để $\overline{X}$ cách $\mu$ không quá 1 ml là $\mathbb{P}(|Z| \le \frac{1}{2/\sqrt{10}}) = 2\Phi(1.581) - 1 \approx 0.886$.
2. Kenji muốn một ngưỡng cảnh báo $c$ cho độ lệch chuẩn mẫu $S$ với $\mathbb{P}(S > c) = 0.025$ khi máy chạy tốt. Theo phần 2 của định lý, $\frac{9S^2}{4} \sim \chi^2(9)$, và $\chi^2_{9,0.025} = 19.023$. Vậy $c^2 = \frac{4 \cdot 19.023}{9} = 8.455$ và $c \approx 2.91$ ml.
3. Xác suất để trong cùng một giờ, trung bình cách $\mu$ không quá 1 ml và $S \le 2.91$, là tích $0.886 \cdot 0.975 \approx 0.864$, theo phần 3.
:::

## Chỉ phân phối chuẩn có tính chất này

Khung bên phải của @fig:sdist-opening cho thấy phần 3 sai với phân phối mũ: ở đó $\operatorname{Cov}(\overline{X}, S^2) = \frac{\mu_3}{n}$, với mômen trung tâm bậc ba $\mu_3$ (@exr:sdist-var-s2). Tính độc lập đặc trưng cho phân phối chuẩn. Năm 1942, Eugene Lukacs chứng minh rằng nếu $X_1, \ldots, X_n$ là i.i.d. có phương sai hữu hạn, $n \ge 2$, và $\overline{X}$ và $S^2$ độc lập, thì phân phối của $X_1$ là chuẩn [@lukacs1942]. Lukacs ghi chú rằng R. C. Geary đã chứng minh điều này năm 1936 khi mọi mômen đều hữu hạn. Ta phát biểu kết quả mà không chứng minh.

::: pitfall pit:sdist-variance-not-robust (Phân phối khi bình phương của $S^2$ cần dữ liệu chuẩn)
Với một phân phối có mômen bậc bốn hữu hạn và độ nhọn vượt chuẩn $\kappa = \frac{\mathbb{E}[(X - \mu)^4]}{\sigma^4} - 3$, một phép tính dài hơn theo kiểu của @prop:sdist-unbiased-s2 cho
$$ \operatorname{Var}(S^2) = \sigma^4 \Big(\frac{2}{n - 1} + \frac{\kappa}{n}\Big) . $$
Với dữ liệu chuẩn, $\kappa = 0$ và đây là @eq:sdist-var-s2. Với dữ liệu mũ, $\kappa = 6$, và với $n = 10$ phương sai là $0.82\sigma^4$ thay vì $0.22\sigma^4$, lớn gần gấp bốn lần. Tỉ số của hai số hạng không tiến về 0 khi $n$ tăng, nên các khoảng tin cậy và kiểm định cho $\sigma^2$ dùng phần 2 đều sai với các phân phối có đuôi nặng, ngay cả với mẫu lớn. Các thủ tục $t$ cho $\mu$ hoạt động tốt hơn nhiều (@sec:sdist-large-samples).
:::

::: check chk:sdist-normal-sample
1. Cho $X_1, \ldots, X_{16}$ là i.i.d. có phân phối $\mathcal{N}(50, 64)$. Hãy cho biết phân phối của $\overline{X}$ và của $\frac{15S^2}{64}$. $\mathbb{E}[S^2]$ và $\operatorname{Var}(S^2)$ bằng bao nhiêu?
2. Trong chứng minh, ma trận chiếu nào cho các độ lệch, và vết của nó bằng bao nhiêu?
3. Ana nói: “Với mọi mẫu, trung bình và phương sai không tương quan, vì chúng đo những thứ khác nhau.” Hãy đưa ra một phân phối mà với nó Ana sai.
:::
