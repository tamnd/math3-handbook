---
title: "Hồi quy ridge"
source: content/C5-data-analysis/04-ridge-lasso/02-rgl-ridge.md
source_hash: "1e54515a"
translator: agent
reviewed_by: ""
---

Hồi quy ridge thêm một số hạng phạt lên bình phương độ dài của vectơ hệ số. Mục này nhắc lại nó từ P2, đo mức co của nó theo các hướng chính, và đếm số tham số hiệu dụng của nó.

## Ước lượng

Cho $\lambda > 0$. Ước lượng ridge của @def:ols-ridge là điểm cực tiểu duy nhất của $\lVert y - Xb \rVert^2 + \lambda \lVert b \rVert^2$,
$$ \hat\beta_\lambda = (X^{\mathsf T} X + \lambda I)^{-1} X^{\mathsf T} y . $$ {#eq:rgl-ridge}
Ma trận $X^{\mathsf T} X + \lambda I$ xác định dương, nên nghịch đảo tồn tại với mọi $X$. Ta phạt các hệ số đã chuẩn hóa và để hệ số chặn $\bar y$ ra ngoài số hạng phạt, như @pit:ols-ridge-scale khuyên. Trong C3 cùng bài toán này là [[tikhonov-regularization|chỉnh hóa Tikhonov]] với số hạng phạt $\lambda^2 \lVert x \rVert^2$, nên trọng số $\lambda$ của chương này là $\lambda^2$ của @thm:svdc-filter.

Các giá trị khớp là $X \hat\beta_\lambda = H_\lambda y$ với ma trận mũ ridge
$$ H_\lambda = X (X^{\mathsf T} X + \lambda I)^{-1} X^{\mathsf T} . $$ {#eq:rgl-hat}
Tại $\lambda = 0$ nó là [[hat-matrix|ma trận mũ]] của bình phương tối thiểu, phép chiếu trực giao lên không gian cột của $X$.

## Co theo các hướng chính

Cho $X = U D V^{\mathsf T}$ là một phân tích giá trị kỳ dị rút gọn, với các giá trị kỳ dị $d_1 \ge \dots \ge d_p > 0$, các cột $u_j$ của $U$ và $v_j$ của $V$. Các cột của $X$ có trung bình 0, nên các $v_j$ là các hướng chính của các mẫu rượu vang huấn luyện và $X v_j = d_j u_j$ là các điểm thành phần chính của chúng (@def:eym-scores). Theo @prop:ols-ridge-svd,
$$ X \hat\beta_\lambda = \sum_{j=1}^p \frac{d_j^2}{d_j^2 + \lambda} \, u_j u_j^{\mathsf T} y . $$ {#eq:rgl-ridge-svd}
Bình phương tối thiểu giữ toàn bộ thành phần $u_j u_j^{\mathsf T} y$ của $y$ theo mỗi điểm thành phần chính. Hồi quy ridge nhân thành phần đó với thừa số co $d_j^2 / (d_j^2 + \lambda)$. Thừa số co gần 1 ở chỗ $d_j^2$ lớn so với $\lambda$, và gần 0 ở chỗ nó nhỏ.

Trên các mẫu rượu vang, $d_1^2 = 3707$ và $d_{11}^2 = 71.9$, nên số điều kiện của $X$ là 7.18. @fig:rgl-shrink vẽ các thừa số co cho ba trọng số. Tại $\lambda = 224$, trọng số mà @sec:rgl-choose chọn, thừa số co giảm từ 0.943 cho hướng thứ nhất xuống 0.243 cho hướng cuối cùng.

::: figure fig:rgl-shrink {fig=c5-rgl-shrink width=0.8}
Các thừa số co $d_j^2/(d_j^2 + \lambda)$ của hồi quy ridge trên các mẫu rượu vang huấn luyện, theo các hướng chính $j = 1, \dots, 11$, với $\lambda = 100$, 224 và 1000.
:::

Phương sai của điểm thành phần chính $j$ là $d_j^2/n$, nên các hướng cuối là các hướng mà các mẫu rượu vang biến thiên ít nhất. Ở đó dữ liệu cho biết ít nhất về $y$, và phép khớp bình phương tối thiểu có nhiều nhiễu nhất. Hồi quy ridge tin các hướng này ít nhất.

## Số bậc tự do hiệu dụng

Bình phương tối thiểu với $p$ cột độc lập khớp $p$ tham số, và vết của ma trận mũ của nó là $p$. Hồi quy ridge khớp cùng $p$ hệ số đó, nhưng số hạng phạt kìm chúng lại. Vết đếm xem trên thực tế nó khớp bao nhiêu tham số.

::: definition def:rgl-effective-df (Số bậc tự do hiệu dụng)
**Số bậc tự do hiệu dụng** của hồi quy ridge với trọng số $\lambda \ge 0$ là $\operatorname{df}(\lambda) = \operatorname{tr} H_\lambda$.
:::

::: lean def:rgl-effective-df
:::

::: theorem thm:rgl-effective-df (Số bậc tự do của hồi quy ridge)
Cho $X$ có hạng $p$. Khi đó
$$ \operatorname{df}(\lambda) = \sum_{j=1}^p \frac{d_j^2}{d_j^2 + \lambda} . $$ {#eq:rgl-df}
Vậy $\operatorname{df}(0) = p$, hàm $\operatorname{df}$ giảm ngặt trên $[0, \infty)$, và $\operatorname{df}(\lambda) \to 0$ khi $\lambda \to \infty$.
:::

::: proof
Từ $X = UDV^{\mathsf T}$ và $V^{\mathsf T} V = V V^{\mathsf T} = I$ ta được $X^{\mathsf T} X + \lambda I = V (D^2 + \lambda I) V^{\mathsf T}$. Nghịch đảo của nó là $V (D^2 + \lambda I)^{-1} V^{\mathsf T}$, nên
$$ H_\lambda = U D V^{\mathsf T} V (D^2 + \lambda I)^{-1} V^{\mathsf T} V D U^{\mathsf T} = U \operatorname{diag}\Big( \frac{d_j^2}{d_j^2 + \lambda} \Big) U^{\mathsf T} . $$
Vết thỏa mãn $\operatorname{tr}(AB) = \operatorname{tr}(BA)$, và $U^{\mathsf T} U = I$. Vậy $\operatorname{tr} H_\lambda$ là vết của ma trận đường chéo, chính là @eq:rgl-df. Mỗi số hạng bằng 1 tại $\lambda = 0$ vì $d_j > 0$. Mỗi số hạng giảm ngặt theo $\lambda$ và tiến về 0, và tổng cũng vậy.
:::

::: lean thm:rgl-effective-df
:::

Vậy trọng số $\lambda$ đưa mô hình từ bình phương tối thiểu với $p$ tham số đến dự đoán hằng $\bar y$ không có tham số nào. @fig:rgl-ridge-path vẽ các hệ số ridge theo $\operatorname{df}(\lambda)$ thay cho $\lambda$. Thang này không phụ thuộc vào đơn vị của $\lambda$. Trên các mẫu rượu vang $\operatorname{df}(100) = 9.24$, $\operatorname{df}(224) = 8.07$ và $\operatorname{df}(1000) = 4.99$.

::: figure fig:rgl-ridge-path {fig=c5-rgl-ridge-path width=0.85}
Các hệ số ridge của các mẫu rượu vang huấn luyện theo số bậc tự do hiệu dụng. Đầu bên phải là bình phương tối thiểu, và đầu bên trái là $b = 0$. Năm phép đo có màu: nồng độ cồn, độ axit bay hơi, sulphat, khối lượng riêng và độ axit cố định. Đường nét đứt đánh dấu $\lambda = 224$.
:::

Không phải mọi hệ số đều di chuyển về phía 0. Tại $\lambda = 224$ nồng độ cồn giảm từ 0.317 xuống 0.247, nhưng khối lượng riêng chuyển từ $-0.011$ sang $-0.058$ và độ axit cố định từ 0.026 lên 0.049. Hồi quy ridge co phép khớp theo các hướng chính, và một hệ số là một tổng trên tất cả các hướng đó. Các cột tương quan với nhau có xu hướng nhận các hệ số gần nhau.

## Độ chệch, phương sai và một tiên nghiệm

Phép co phải trả giá bằng một độ chệch, và đổi lại được một phương sai nhỏ hơn. Theo @thm:ols-ridge-mse một $\lambda > 0$ nào đó cho tổng sai số bình phương trung bình nhỏ hơn bình phương tối thiểu, với mọi $\beta$ thật. Trọng số tốt nhất phụ thuộc vào $\beta$ và $\sigma^2$, những đại lượng ta không biết.

Hai cách hiểu khác về ước lượng này có ích. Cách thứ nhất thay số hạng phạt bằng một quả cầu, và cách thứ hai thay nó bằng một [[prior-distribution|phân phối tiên nghiệm]].

::: proposition prop:rgl-ridge-prior (Hai cách hiểu hồi quy ridge) {lean="none: thư viện này chỉ có cách hiểu với một hình cầu, chưa có cách hiểu với phân phối tiên nghiệm chuẩn"}
Cho $\lambda > 0$.

1. Cho $t = \lVert \hat\beta_\lambda \rVert$. Khi đó $\hat\beta_\lambda$ cực tiểu hóa $\lVert y - Xb \rVert^2$ trên quả cầu $\lVert b \rVert \le t$.
2. Cho $y = X\beta + \varepsilon$ với $\varepsilon \sim N(0, \sigma^2 I)$, và cho $\beta$ tiên nghiệm $N(0, \tau^2 I)$. Khi đó [[posterior-distribution|phân phối hậu nghiệm]] của $\beta$ là phân phối chuẩn, và trung bình cũng như mốt của nó là $\hat\beta_\lambda$ với $\lambda = \sigma^2 / \tau^2$.
:::

::: proof
1. Cho $\lVert b \rVert \le t$ và giả sử $\lVert y - Xb \rVert^2 < \lVert y - X\hat\beta_\lambda \rVert^2$. Khi đó
$$ \lVert y - Xb \rVert^2 + \lambda \lVert b \rVert^2 < \lVert y - X\hat\beta_\lambda \rVert^2 + \lambda t^2 , $$
và vế phải là hàm mục tiêu có phạt tại $\hat\beta_\lambda$. Điều này mâu thuẫn với tính cực tiểu của $\hat\beta_\lambda$.

2. Mật độ hậu nghiệm tỉ lệ với hàm hợp lý nhân với tiên nghiệm. Sai khác một hằng số, lôgarit của nó là
$$ -\frac{1}{2\sigma^2} \lVert y - Xb \rVert^2 - \frac{1}{2\tau^2} \lVert b \rVert^2 = -\frac{1}{2\sigma^2} \Big( \lVert y - Xb \rVert^2 + \lambda \lVert b \rVert^2 \Big) . $$
Khai triển biểu thức trong ngoặc: nó bằng $b^{\mathsf T} (X^{\mathsf T} X + \lambda I) b - 2 b^{\mathsf T} X^{\mathsf T} y + \lVert y \rVert^2$. Bổ sung thành bình phương với $M = X^{\mathsf T} X + \lambda I$. Biểu thức trong ngoặc bằng $(b - \hat\beta_\lambda)^{\mathsf T} M (b - \hat\beta_\lambda)$ cộng với một số hạng không chứa $b$. Vậy phân phối hậu nghiệm là $N(\hat\beta_\lambda, \sigma^2 M^{-1})$. Một mật độ chuẩn có trung bình tại điểm cực đại của nó.
:::

Một phương sai tiên nghiệm $\tau^2$ lớn nghĩa là một niềm tin yếu rằng các hệ số nhỏ, và nó cho một $\lambda$ nhỏ. @exr:rgl-prior-lasso tìm tiên nghiệm cho ra lasso.

## Tính đường đi

Theo @prop:ols-ridge-svd, một phân tích giá trị kỳ dị cho ước lượng với mọi trọng số cùng một lúc.

::: algorithm alg:rgl-ridge (Đường đi ridge bằng SVD)
Đầu vào: ma trận chuẩn hóa $X$ cỡ $n \times p$ có hạng $p$, biến đáp ứng đã quy tâm $y$, và các trọng số $\lambda_1, \dots, \lambda_m \ge 0$.
1. tính SVD rút gọn $X = U D V^{\mathsf T}$ (@thm:svd)
2. $c \leftarrow U^{\mathsf T} y$
3. với $k = 1, \dots, m$:
4. | $\hat\beta_{\lambda_k} \leftarrow V w$ với $w_j = d_j c_j / (d_j^2 + \lambda_k)$
5. | $\operatorname{df}(\lambda_k) \leftarrow \sum_j d_j^2 / (d_j^2 + \lambda_k)$
6. trả về các hệ số và số bậc tự do
:::

SVD tốn $O(np^2)$ phép tính, và sau đó mỗi trọng số tốn $O(p^2)$. Kiểu `Ridge` của `examples/C5/shrink/ridge.go` lưu $D$, $V$ và $c$, và các phương thức `Coef`, `Shrink` và `DF` của nó trả về các hệ số, các thừa số co và số bậc tự do.

::: check chk:rgl-ridge
1. $H_\lambda$ và $\operatorname{df}(\lambda)$ bằng bao nhiêu khi $X^{\mathsf T} X = n I$?
2. Trên các mẫu rượu vang, hồi quy ridge với $\lambda = 224$ co hướng chính nào nhiều nhất, và với thừa số co nào?
3. Trong cách hiểu qua phân phối hậu nghiệm, điều gì xảy ra với $\lambda$ khi phương sai nhiễu $\sigma^2$ tăng gấp đôi?
:::
