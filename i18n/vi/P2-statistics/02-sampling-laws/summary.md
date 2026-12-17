---
title: Tóm tắt
source: content/P2-statistics/02-sampling-laws/summary.md
source_hash: d01ea9f2
translator: agent
reviewed_by: ""
---

- Một thống kê là một hàm của mẫu không chứa tham số chưa biết; phân phối của nó là phân phối mẫu của nó (@def:sdist-statistic, @def:sdist-sampling-distribution). Với mọi mẫu i.i.d., $\mathbb{E}[\overline{X}_n] = \mu$, $\operatorname{Var}(\overline{X}_n) = \frac{\sigma^2}{n}$ và $\mathbb{E}[S_n^2] = \sigma^2$ (@prop:sdist-mean-of-mean, @prop:sdist-unbiased-s2).
- Một vectơ chuẩn có dạng $\boldsymbol\mu + A\mathbf{Z}$; phân phối $\mathcal{N}_p(\boldsymbol\mu, \Sigma)$ của nó chỉ phụ thuộc vào $\boldsymbol\mu$ và $\Sigma = AA^{\mathsf T}$ (@def:sdist-mvn). Ảnh affine của các vectơ chuẩn là vectơ chuẩn, và các khối không tương quan thì độc lập (@thm:sdist-mvn-affine, @thm:sdist-mvn-independence).
- Các ánh xạ trực giao giữ nguyên phân phối chuẩn tắc, nên các hình chiếu lên những không gian con trực giao với nhau là độc lập (@prop:sdist-orthogonal-invariance, @cor:sdist-independent-projections).
- $\chi^2(k)$ là phân phối của $\lVert \mathbf{Z} \rVert^2$ trong $\mathbb{R}^k$, có kỳ vọng $k$ và phương sai $2k$, và $\mathbf{Z}^{\mathsf T}P\mathbf{Z} \sim \chi^2(r)$ với một phép chiếu $P$ hạng $r$ (@prop:sdist-chi-squared-mgf, @thm:sdist-projection-chi-squared). Hàm phân phối của nó là $P(\frac k2, \frac x2)$ (@alg:sdist-incomplete-gamma).
- Với một mẫu chuẩn, $\overline{X}_n$ và $S_n^2$ độc lập, $\overline{X}_n \sim \mathcal{N}(\mu, \frac{\sigma^2}{n})$ và $\frac{(n - 1)S_n^2}{\sigma^2} \sim \chi^2(n - 1)$ (@thm:sdist-normal-sample).
- $\frac{Z}{\sqrt{V/k}} \sim t(k)$, và trung bình chuẩn hóa Student của một mẫu chuẩn có phân phối $t(n - 1)$ (@def:sdist-t, @cor:sdist-t-normal-sample). $\frac{U/m}{V/n} \sim F(m, n)$, và $T^2 \sim F(1, k)$ (@def:sdist-f, @prop:sdist-t-squared-f). Hàm phân phối của chúng là các giá trị của $I_x(a, b)$ (@alg:sdist-incomplete-beta), và các điểm của chúng được tính bằng @alg:sdist-quantile.
- Định lý Slutsky làm cho trung bình chuẩn hóa Student của mọi mẫu có phương sai hữu hạn xấp xỉ chuẩn (@thm:sdist-slutsky, @cor:sdist-studentized-mean). Nếu $\sqrt n(Y_n - \theta) \xrightarrow{d} \mathcal{N}(0, \tau^2)$ thì phương pháp delta cho $\sqrt n(g(Y_n) - g(\theta)) \xrightarrow{d} \mathcal{N}(0, g'(\theta)^2\tau^2)$ (@prop:sdist-delta-method).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{N}_p(\boldsymbol\mu, \Sigma)$ | phân phối chuẩn trên $\mathbb{R}^p$ | @sec:sdist-mvn |
| $\Sigma$ | ma trận hiệp phương sai của một vectơ ngẫu nhiên | @sec:sdist-mvn |
| $H$ | ma trận Helmert | @sec:sdist-orthogonal |
| $z_\alpha$ | điểm $\alpha$ trên của $\mathcal{N}(0, 1)$ | @sec:sdist-chi-squared |
| $\chi^2_{k,\alpha}$ | điểm $\alpha$ trên của $\chi^2(k)$ | @sec:sdist-chi-squared |
| $P(a, x)$, $Q(a, x)$ | các hàm gamma không đầy đủ chuẩn hóa | @sec:sdist-chi-squared |
| $t(k)$ | phân phối $t$ với $k$ bậc tự do | @sec:sdist-t |
| $t_{k,\alpha}$ | điểm $\alpha$ trên của $t(k)$ | @sec:sdist-t |
| $F(m, n)$ | phân phối $F$ với $m$ và $n$ bậc tự do | @sec:sdist-f |
| $F_{m,n,\alpha}$ | điểm $\alpha$ trên của $F(m, n)$ | @sec:sdist-f |
| $I_x(a, b)$ | hàm beta không đầy đủ chuẩn hóa | @sec:sdist-f |
