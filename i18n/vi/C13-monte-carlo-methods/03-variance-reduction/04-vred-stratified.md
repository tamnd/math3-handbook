---
title: "Phân tầng"
source: content/C13-monte-carlo-methods/03-variance-reduction/04-vred-stratified.md
source_hash: "c3ddc04c"
translator: agent
reviewed_by: ""
---

Một mẫu thô có thể đặt quá nhiều điểm vào một phần của không gian và quá ít điểm vào một phần khác. Phân tầng loại bỏ khả năng này. Ta cắt không gian thành các mảnh có xác suất đã biết, lấy mẫu riêng trên từng mảnh, rồi gán cho mỗi mảnh một trọng số bằng xác suất của nó.

::: definition def:vred-stratified-estimator (Ước lượng phân tầng) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Cho $A_1, \dots, A_K$ là các tập đo được rời nhau phủ toàn bộ không gian, với các xác suất đã biết $p_k = \pi(A_k) > 0$. Chúng là các *tầng*. Cho $f \in L^2(\pi)$, và cho $\pi_k = \pi(\cdot \mid A_k)$ là phân phối $\pi$ thu hẹp trên $A_k$ rồi chia cho $p_k$. Chọn các số nguyên $n_k \ge 1$ với $\sum_k n_k = n$, và cho mọi $X_{k,i}$, $1 \le i \le n_k$, độc lập với $X_{k,i} \sim \pi_k$. **Ước lượng phân tầng** là

$$ \hat{\theta}_{\mathrm{str}} = \sum_{k=1}^{K} p_k \, \frac{1}{n_k} \sum_{i=1}^{n_k} f(X_{k,i}) . $$

Các số $n_k$ là *phân bổ*.
:::

Đặt $\mu_k = \pi_k(f)$ và $\sigma_k^2 = \pi_k((f - \mu_k)^2)$ là kỳ vọng và phương sai của $f$ trong tầng $k$. Khi đó $\sum_k p_k \mu_k = \theta$, nên ước lượng này không chệch. Các trung bình bên trong độc lập với nhau, và theo @thm:variance-of-sum,

$$ \operatorname{Var} \hat{\theta}_{\mathrm{str}} = \sum_{k=1}^{K} \frac{p_k^2 \sigma_k^2}{n_k} . $$ {#eq:vred-stratified-variance}

## Phân bổ tỉ lệ

Cách chọn đơn giản nhất là chia cho mỗi tầng một phần số điểm bằng xác suất của nó.

::: proposition prop:vred-proportional (Phân bổ tỉ lệ không bao giờ thua) {lean="none: elementary; not stated in Mathlib"}
Cho $n_k = p_k n$ với mọi $k$. Khi đó

$$ \operatorname{Var} \hat{\theta}_{\mathrm{str}} = \frac{1}{n} \sum_{k=1}^{K} p_k \sigma_k^2 = \frac{\sigma^2}{n} - \frac{1}{n} \sum_{k=1}^{K} p_k (\mu_k - \theta)^2 \le \frac{\sigma^2}{n} . $$
:::

::: proof
Đẳng thức thứ nhất là @eq:vred-stratified-variance với $n_k = p_k n$. Với đẳng thức thứ hai, ta tách tích phân theo các tầng. Với mỗi $k$, $\pi_k((f - \theta)^2) = \sigma_k^2 + (\mu_k - \theta)^2$, vì số hạng chéo $2(\mu_k - \theta)\pi_k(f - \mu_k)$ bằng 0. Vậy

$$ \sigma^2 = \pi((f - \theta)^2) = \sum_k p_k \, \pi_k((f - \theta)^2) = \sum_k p_k \sigma_k^2 + \sum_k p_k (\mu_k - \theta)^2 . $$
:::

Phần lợi là phương sai của các kỳ vọng trong từng tầng. Phân bổ tỉ lệ loại bỏ phần phương sai đến từ sự khác nhau giữa các tầng, và giữ lại phần phương sai bên trong chúng. Nói chung $p_k n$ không phải là số nguyên. Khi đó chương trình làm tròn theo các phần dư lớn nhất, và @eq:vred-stratified-variance cho phương sai chính xác của phân bổ đã làm tròn.

## Phân bổ Neyman

Nếu ta biết các $\sigma_k$, ta có thể làm tốt hơn: đặt nhiều điểm hơn ở nơi $f$ biến thiên nhiều hơn.

::: proposition prop:vred-neyman (Phân bổ Neyman) {lean="none: elementary; not stated in Mathlib"}
Cho mọi $\sigma_k > 0$. Trong các số thực $n_k > 0$ với $\sum_k n_k = n$, tổng $\sum_k p_k^2 \sigma_k^2/n_k$ nhỏ nhất tại

$$ n_k = n \, \frac{p_k \sigma_k}{\sum_j p_j \sigma_j} , \qquad \text{với giá trị nhỏ nhất } \frac{1}{n} \Big( \sum_{k=1}^{K} p_k \sigma_k \Big)^2 . $$
:::

::: proof
Theo bất đẳng thức Cauchy-Schwarz,

$$ \Big( \sum_k p_k \sigma_k \Big)^2 = \Big( \sum_k \frac{p_k \sigma_k}{\sqrt{n_k}} \sqrt{n_k} \Big)^2 \le \sum_k \frac{p_k^2 \sigma_k^2}{n_k} \sum_k n_k = n \sum_k \frac{p_k^2 \sigma_k^2}{n_k} . $$

Dấu bằng xảy ra khi các vectơ $(p_k \sigma_k/\sqrt{n_k})_k$ và $(\sqrt{n_k})_k$ tỉ lệ với nhau, tức là khi $n_k$ tỉ lệ với $p_k \sigma_k$. Cùng với $\sum_k n_k = n$, đây là phân bổ đã phát biểu.
:::

Phân bổ trong mệnh đề này là **phân bổ Neyman**. Phương sai của nó không bao giờ lớn hơn phương sai của phân bổ tỉ lệ:

$$ \frac{1}{n} \sum_k p_k \sigma_k^2 - \frac{1}{n} \Big( \sum_k p_k \sigma_k \Big)^2 = \frac{1}{n} \sum_k p_k (\sigma_k - \bar{\sigma})^2 \ge 0 , \qquad \bar{\sigma} = \sum_k p_k \sigma_k . $$

Vậy phân bổ tỉ lệ loại bỏ phương sai giữa các tầng, còn phân bổ Neyman loại bỏ thêm độ phân tán của các $\sigma_k$. Nếu một số $\sigma_k = 0$, nhưng không phải tất cả, thì mệnh đề với $n_k > 0$ không có giá trị nhỏ nhất, nhưng cận dưới đúng vẫn là $(\sum_k p_k \sigma_k)^2/n$. Trong thực tế, một tầng với $\sigma_k = 0$ nhận một điểm, để ước lượng vẫn không chệch.

## Một ví dụ

*Một hàm bậc thang.* Cho $f = \mathbf{1}\{x > 3/4\}$ trên $[0, 1]$, với các tầng $[0, \frac{1}{2})$ và $[\frac{1}{2}, 1]$. Khi đó $\theta = \frac{1}{4}$ và $\sigma^2 = \frac{3}{16}$. Trong tầng thứ nhất $f = 0$, nên $\sigma_1 = 0$. Trong tầng thứ hai, $f$ là hàm chỉ thị của một nửa tầng, nên $\sigma_2^2 = \frac{1}{4}$. Với $n$ điểm, phương sai nhân $n$ bằng $\frac{3}{16}$ cho lấy mẫu thô, bằng $\frac{1}{2} \cdot \frac{1}{4} = \frac{1}{8}$ cho phân bổ tỉ lệ, và bằng $(\frac{1}{2} \cdot \frac{1}{2})^2 = \frac{1}{16}$ cho phân bổ Neyman. Phân bổ Neyman đặt tất cả các điểm vào tầng thứ hai. Với $n = 100$ chia thành 1 và 99, @eq:vred-stratified-variance cho $\frac{1}{4} \cdot \frac{1}{4}/99 = 0.000631$. Chương trình chạy $10^5$ giá trị ước lượng với hạt giống $(7, 1)$, và phương sai mẫu của chúng là $0.0006315 \pm 0.0000028$.

Phân bổ Neyman cần các $\sigma_k$, mà ta hiếm khi biết. Một lần chạy thử nhỏ có thể ước lượng chúng, và @exr:vred-pilot hỏi việc này tốn bao nhiêu. Nếu ta chỉ gán các tầng sau khi lấy mẫu, ta được phép hậu phân tầng, chủ đề của @exr:vred-post-stratification.

::: check chk:vred-stratified

1. Cho $K = 2$, $p_1 = p_2 = \frac{1}{2}$, $\sigma_1 = 1$ và $\sigma_2 = 3$. Hãy cho phân bổ Neyman với $n = 100$ và phương sai của nó, và phương sai của phân bổ tỉ lệ.
2. Vì sao mỗi $n_k$ phải ít nhất bằng 1?
3. Phân tầng với phân bổ tỉ lệ có thể tệ hơn lấy mẫu thô không?
:::
