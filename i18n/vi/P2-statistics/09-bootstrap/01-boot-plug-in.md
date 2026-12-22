---
title: Nguyên lý thế vào
source: content/P2-statistics/09-bootstrap/01-boot-plug-in.md
source_hash: "b7a7af4e"
translator: agent
reviewed_by: ""
---

Hầu hết các tham số của một phân phối được tính từ hàm phân phối của nó. Trung bình của $F$ là một tích phân theo $F$, trung vị là một giá trị của hàm phân vị của $F$, và phương sai lại là một tích phân. Nếu thay $F$ bằng hàm phân phối thực nghiệm $F_n$, ta được một ước lượng của tham số. Mục này làm chính xác ý tưởng đó và cho thấy nó cho ra các ước lượng quen thuộc.

## Tham số như phiếm hàm

Cho $\mathcal{F}$ là một tập các hàm phân phối trên $\mathbb{R}$ chứa mọi hàm phân phối thực nghiệm. Trong chương này, $F_n$ là [[empirical-distribution-function|hàm phân phối thực nghiệm]] của dữ liệu (@def:desc-ecdf). Đó là hàm phân phối của phân phối đặt khối lượng $\frac1n$ tại mỗi giá trị dữ liệu, và khối lượng $\frac{k}{n}$ tại một giá trị xuất hiện $k$ lần.

::: definition def:boot-functional (Phiếm hàm thống kê)
Một **phiếm hàm thống kê** là một ánh xạ $T : \mathcal{F} \to \mathbb{R}$. Khi dữ liệu là một [[iid-sample|mẫu độc lập cùng phân phối]] từ $F \in \mathcal{F}$, số $\theta = T(F)$ là tham số mà $T$ mô tả.
:::

::: lean def:boot-functional
:::

::: example ex:boot-functionals (Bốn phiếm hàm)
1. Trung bình: $T(F) = \int x \, dF(x)$, trên các phân phối có $\int |x| \, dF(x) < \infty$. Với một phân phối có mật độ $f$, nó bằng $\int x f(x) \, dx$, và với một phân phối trên các điểm $a_1, \dots, a_k$ với các khối lượng $p_1, \dots, p_k$, nó bằng $\sum_j a_j p_j$.
2. Phương sai: $T(F) = \int (x - \mu_F)^2 \, dF(x)$, trong đó $\mu_F$ là trung bình của $F$.
3. Trung vị: $T(F) = F^{-1}(\frac12)$, giá trị của [[quantile-function|hàm phân vị]] tại $\frac12$ (@def:quantile-function).
4. Hệ số tương quan: với một phân phối $F$ trên $\mathbb{R}^2$ có các phương sai hữu hạn, $T(F)$ là [[correlation|hệ số tương quan]] của hai tọa độ.
:::

Một tham số không phải là hàm của $F$ thì không thể ước lượng từ dữ liệu i.i.d., vì dữ liệu không mang thông tin nào khác. Vậy định nghĩa này bao quát mọi tham số của một mô hình i.i.d.

## Ước lượng thế vào

::: definition def:boot-plug-in (Ước lượng thế vào)
**Nguyên lý thế vào** ước lượng $\theta = T(F)$ bằng $\hat\theta = T(F_n)$, tức là cùng phiếm hàm áp dụng cho hàm phân phối thực nghiệm. Số $T(F_n)$ là ước lượng thế vào của $\theta$.
:::

::: lean def:boot-plug-in
:::

Với trung bình, $T(F_n) = \sum_i x_i \cdot \frac1n = \bar x$. Với phương sai, trung bình của $F_n$ là $\bar x$, nên
$$ T(F_n) = \frac1n \sum_{i=1}^n (x_i - \bar x)^2 = \hat\sigma_n^2 , $$
phương sai với số chia $n$ của @def:desc-sample-variance. Với trung vị, $F_n^{-1}(\frac12)$ là [[sample-quantile|phân vị mẫu]] bậc $\frac12$, bằng $x_{(m)}$ khi $n = 2m$ hoặc $n = 2m - 1$ (@prop:desc-ecdf-quantile). Với hệ số tương quan, phân phối thực nghiệm của các cặp cho hệ số tương quan mẫu $r$.

::: example ex:boot-sleep-plug-in (Dữ liệu giấc ngủ)
Với dữ liệu giấc ngủ, trung bình thế vào là $\bar x = 1.58$ và phương sai thế vào là $\hat\sigma^2 = 1.3616$. Phương sai mẫu là $s^2 = \frac{10}{9} \cdot 1.3616 = 1.5129$, nên $s = 1.230$. Trung vị thế vào là $x_{(5)} = 1.3$, và ở đây trung vị thông thường $\frac12(x_{(5)} + x_{(6)})$ cũng bằng 1.3, vì $x_{(5)} = x_{(6)} = 1.3$.
:::

Trung vị thông thường của một mẫu có cỡ chẵn, tức trung bình của hai giá trị ở giữa, không hẳn là một ước lượng thế vào. Bootstrap không cần dạng thế vào: nó hoạt động với mọi thống kê $\hat\theta = s(x_1, \dots, x_n)$. Dạng thế vào giúp ta thấy vì sao nó hoạt động.

## Độ chệch của một ước lượng thế vào

Một ước lượng thế vào thường bị chệch. Trường hợp đơn giản nhất là phương sai.

::: proposition prop:boot-plug-in-variance (Phương sai thế vào)
Cho $X_1, \dots, X_n$ là i.i.d. với phương sai $\sigma^2$, và cho $\hat\sigma_n^2 = T(F_n)$ là phương sai thế vào. Khi đó
$$ E\, \hat\sigma_n^2 = \frac{n-1}{n} \sigma^2 , \qquad b(\sigma^2) = -\frac{\sigma^2}{n} . $$
Ước lượng thế vào của phương sai $\frac{\sigma^2}{n}$ của $\bar X_n$ là $\frac{\hat\sigma_n^2}{n}$.
:::

::: proof
Theo @def:desc-sample-variance, $\hat\sigma_n^2 = \frac{n-1}{n} S_n^2$, và $E\, S_n^2 = \sigma^2$ (Chương 3). Vậy $E\, \hat\sigma_n^2 = \frac{n-1}{n} \sigma^2$, và độ chệch theo @def:pest-bias là $\frac{n-1}{n}\sigma^2 - \sigma^2 = -\frac{\sigma^2}{n}$. Phương sai của $\bar X_n$ là phiếm hàm $F \mapsto \frac1n \operatorname{Var}_F(X)$, và giá trị thế vào của nó là $\frac1n \hat\sigma_n^2$.
:::

::: lean prop:boot-plug-in-variance
:::

Độ chệch có bậc $\frac1n$, còn sai số chuẩn của $\hat\sigma_n^2$ có bậc $\frac{1}{\sqrt n}$. Vậy khi $n$ lớn, độ chệch nhỏ so với sai số ngẫu nhiên. Khuôn mẫu này thường gặp ở các phiếm hàm trơn, và Mục 7 dùng nó để khử độ chệch.

## Vì sao nguyên lý thế vào hoạt động

Định lý Glivenko-Cantelli (@thm:desc-glivenko-cantelli) nói rằng
$$ \sup_x |F_n(x) - F(x)| \to 0 \quad \text{hầu chắc chắn.} $$
Vậy nếu $T$ liên tục tại $F$ đối với khoảng cách $\sup_x |G(x) - H(x)|$, thì $T(F_n) \to T(F)$ hầu chắc chắn, và ước lượng thế vào là vững (@def:pest-consistent). Trung vị là một phiếm hàm như vậy khi $F$ liên tục và tăng ngặt gần trung vị của nó: khi đó $F_n^{-1}(\frac12) \to F^{-1}(\frac12)$.

::: pitfall pit:boot-plug-in-continuity (Trung bình không phải là một phiếm hàm liên tục)
Trung bình không liên tục đối với khoảng cách sup. Dời khối lượng $\varepsilon$ của một phân phối tới điểm $\frac{1}{\varepsilon^2}$: hàm phân phối dịch chuyển nhiều nhất $\varepsilon$, nhưng trung bình dịch chuyển khoảng $\frac1\varepsilon$. Trung bình thế vào $\bar x$ vẫn vững, theo luật mạnh số lớn, nhưng lý do không phải là định lý Glivenko-Cantelli. Một vài giá trị lớn nằm xa ngoài đuôi có thể đẩy $\bar x$ đi rất xa, và $F_n$ không thấy được rủi ro đó.
:::

Nguyên lý thế vào cho một ước lượng, nhưng không cho độ chính xác của nó. Độ chính xác là một tính chất của [[sampling-distribution|phân phối mẫu]] của $\hat\theta$ (@def:sdist-sampling-distribution), và phân phối này cũng là một hàm của $F$. Mục tiếp theo áp dụng nguyên lý thế vào cho nó.

::: check chk:boot-plug-in
1. Tìm ước lượng thế vào của $P(X > 1.5)$ cho dữ liệu giấc ngủ.
2. Với dữ liệu 1, 2, 6, tìm phương sai thế vào và phương sai mẫu.
3. Ước lượng thế vào của $E X^2$ có không chệch không? Ước lượng thế vào của $(E X)^2$ có không chệch không?
:::
