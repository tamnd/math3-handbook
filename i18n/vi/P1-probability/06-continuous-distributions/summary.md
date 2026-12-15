---
title: Tóm tắt
source: content/P1-probability/06-continuous-distributions/summary.md
source_hash: "55fdd991"
translator: agent
reviewed_by: ""
---

- $\operatorname{Unif}(a, b)$ có mật độ $1/(b - a)$ trên $[a, b]$, kỳ vọng $(a + b)/2$ và phương sai $(b - a)^2/12$ (@def:uniform-law, @prop:cl-uniform-facts).
- $\operatorname{Exp}(\lambda)$ có đuôi $e^{-\lambda t}$, kỳ vọng $1/\lambda$ và phương sai $1/\lambda^2$ (@def:exponential-law, @prop:cl-exponential-moments). Nó là giới hạn của các phân phối hình học đã co tỉ lệ (@prop:exponential-geometric-limit), và là phân phối duy nhất trên $[0, \infty)$ không có trí nhớ (@thm:exponential-memoryless, @exr:cl-memoryless-characterization).
- $\mathcal{N}(\mu, \sigma^2)$ có kỳ vọng $\mu$ và phương sai $\sigma^2$, và ảnh của một biến chuẩn qua một ánh xạ affine là một biến chuẩn (@def:normal-law, @thm:normal-density-integrates, @thm:normal-affine). Vậy mọi xác suất của phân phối chuẩn đều là một giá trị của $\Phi$ (@eq:cl-normal-standardize). Công thức Simpson tính được $\Phi$.
- $\operatorname{Gamma}(\alpha, \lambda)$ có kỳ vọng $\alpha/\lambda$ và phương sai $\alpha/\lambda^2$. Với $\alpha = r$ nguyên, nó là phân phối của thời gian chờ biến cố thứ $r$ (@def:gamma-law, @thm:gamma-mean-variance). $\operatorname{Beta}(\alpha, \beta)$ sống trên $[0, 1]$ và có kỳ vọng $\alpha/(\alpha + \beta)$ (@def:beta-law, @prop:cl-beta-moments).
- Bình phương của một biến chuẩn tắc có phân phối $\chi^2(1)$, và $\chi^2(k) = \operatorname{Gamma}(\frac k2, \frac12)$ (@def:cl-chi-squared). Phân phối Cauchy là phân phối của $x_0 + \gamma \tan\Theta$ với một góc $\Theta$ có phân phối đều, và nó không có kỳ vọng (@prop:cl-cauchy-tangent).
- Để lấy mẫu một phân phối có hàm phân phối $F$, áp dụng $F^{-1}$ cho một số ngẫu nhiên đều (@thm:quantile-transform, @sec:cl-sampling).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Unif}(a, b)$ | phân phối đều | @sec:cl-uniform |
| $\operatorname{Exp}(\lambda)$ | phân phối mũ | @sec:cl-exponential |
| $\mathcal{N}(\mu, \sigma^2)$ | phân phối chuẩn | @sec:cl-normal |
| $\varphi(x)$ | mật độ chuẩn tắc | @sec:cl-normal |
| $\Phi(x)$ | hàm phân phối chuẩn tắc | @sec:cl-normal |
| $\operatorname{Gamma}(\alpha, \lambda)$ | phân phối gamma | @sec:cl-gamma-beta |
| $\mathrm{B}(\alpha, \beta)$ | hàm beta | @sec:cl-gamma-beta |
| $\operatorname{Beta}(\alpha, \beta)$ | phân phối beta | @sec:cl-gamma-beta |
| $\chi^2(k)$ | phân phối khi bình phương | @sec:cl-normal-functions |
| $\operatorname{Cauchy}(x_0, \gamma)$ | phân phối Cauchy | @sec:cl-normal-functions |
