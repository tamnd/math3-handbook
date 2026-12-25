---
title: "Khi các giả định không thỏa"
source: content/P2-statistics/12-normal-linear-model/09-nlm-robustness.md
source_hash: "7b274594"
translator: agent
reviewed_by: ""
---

Mô hình tuyến tính chuẩn đưa ra ba giả định về các sai số: kỳ vọng bằng không, ma trận hiệp phương sai $\sigma^2 I_n$, và phân phối chuẩn. Các sai số thật hiếm khi có phân phối chuẩn chính xác, và phương sai của chúng thường không bằng nhau. Mục này sắp xếp các kết quả của chương theo điều mà chúng cần, và đưa ra một cách sửa cho trường hợp phương sai không bằng nhau.

## Không có tính chuẩn

Định lý Gauss-Markov và các mômen của @thm:ols-moments chỉ cần hai giả định đầu. Vậy khi không có tính chuẩn, $\hat{\boldsymbol{\beta}}$ vẫn không chệch với ma trận hiệp phương sai $\sigma^2(X^{\mathsf T}X)^{-1}$, nó vẫn là ước lượng tuyến tính không chệch tốt nhất, và $s^2$ vẫn không chệch. Điều không còn đúng là phân phối chính xác: $\frac{\operatorname{RSS}}{\sigma^2}$ không còn là $\chi^2(n - p)$, $\hat{\boldsymbol{\beta}}$ không còn có phân phối chuẩn, và thống kê $F$ không còn có phân phối $F(q, n - p)$.

Với mẫu lớn, phân phối chính xác quay lại dưới dạng một giới hạn. Ước lượng $\hat{\boldsymbol{\beta}} - \boldsymbol{\beta} = G X^{\mathsf T}\boldsymbol{\varepsilon}$ là một tổng có trọng số của các sai số độc lập, và một định lý giới hạn trung tâm làm nó gần chuẩn khi không có trọng số đơn lẻ nào áp đảo. Các trọng số được đo bằng các [[hat-value|giá trị mũ]] $h_{ii}$.

::: proposition prop:nlm-large-sample (Kiểm định F với mẫu lớn) {lean="none: chứng minh cần định lý giới hạn trung tâm cho các mảng tam giác trong nhiều chiều, mà Mathlib không có"}
Giả sử các sai số độc lập và cùng phân phối với kỳ vọng 0 và phương sai hữu hạn $\sigma^2$, và thiết kế thay đổi theo $n$ sao cho $\max_i h_{ii} \to 0$ khi $n \to \infty$, với $p$ và $C$ cố định. Khi đó dưới $H_0 : C\boldsymbol{\beta} = \mathbf{0}$, thống kê $qF$ hội tụ theo phân phối về $\chi^2(q)$, và kiểm định $F$ mức $\alpha$ có xác suất bác bỏ tiến về $\alpha$.
:::

Ta không chứng minh mệnh đề ở đây. Chứng minh dùng định lý giới hạn trung tâm Lindeberg cho các tổng có trọng số $\mathbf{a}^{\mathsf T}X^{\mathsf T}\boldsymbol{\varepsilon}$, và luật số lớn cho $s^2$. P7 Thống kê toán học trình bày chứng minh này. Điều kiện về các giá trị mũ là cần thiết. Nếu một quan sát giữ giá trị mũ gần 1, thì sai số của nó có trọng số lớn trong ước lượng. Phân phối của ước lượng vẫn gần phân phối của sai số đó, dù $n$ bằng bao nhiêu.

Vì $qF(q, m)$ tiến về $\chi^2(q)$ khi $m \to \infty$, các điểm $F$ và các điểm khi bình phương khớp nhau với mẫu lớn. Kiểm định $F$ chính xác dưới tính chuẩn và xấp xỉ đúng khi không có nó, nên nó là lựa chọn an toàn trong cả hai trường hợp.

## Phương sai không bằng nhau

Bây giờ giả sử các sai số độc lập với kỳ vọng 0 và các phương sai $\sigma_1^2, \dots, \sigma_n^2$, có thể khác nhau. Hiện tượng này được gọi là phương sai sai số thay đổi. Theo @eq:nlm-ols-wrong-cov với $\sigma^2V = \operatorname{diag}(\sigma_i^2)$, ma trận hiệp phương sai của $\hat{\boldsymbol{\beta}}$ là
$$ \operatorname{Cov}\hat{\boldsymbol{\beta}} = G\Big(\sum_{i=1}^n \sigma_i^2\mathbf{x}_i\mathbf{x}_i^{\mathsf T}\Big)G , \qquad G = (X^{\mathsf T}X)^{-1} . $$ {#eq:nlm-sandwich-true}
Ước lượng cổ điển $s^2G$ giả định mọi $\sigma_i^2$ bằng nhau, và nó có thể quá nhỏ hoặc quá lớn. Nếu các phương sai đã biết, @thm:nlm-aitken sẽ áp dụng được. Khi chúng chưa biết, ta vẫn có thể ước lượng @eq:nlm-sandwich-true. Công thức có ma trận $G$ ở hai bên một phần ở giữa, điều này cho tên gọi của ước lượng dưới đây.

::: proposition prop:nlm-sandwich (Ước lượng sandwich)
Giả sử các sai số độc lập với kỳ vọng 0 và các phương sai $\sigma_i^2$, và gọi $\mathbf{e} = (I - H)\mathbf{Y}$ là các phần dư.

1. $E\,e_i^2 = (1 - h_{ii})^2\sigma_i^2 + \sum_{j \ne i} h_{ij}^2\sigma_j^2$. Nếu mọi $\sigma_j^2 = \sigma^2$, giá trị này là $(1 - h_{ii})\sigma^2$.
2. **Ước lượng sandwich** $\hat V = G\big(\sum_i e_i^2\mathbf{x}_i\mathbf{x}_i^{\mathsf T}\big)G$ của @eq:nlm-sandwich-true thỏa
$$ E\hat V = G\Big(\sum_{i=1}^n E(e_i^2)\,\mathbf{x}_i\mathbf{x}_i^{\mathsf T}\Big)G . $$
:::

::: proof
1. Vì $(I - H)X = 0$, $\mathbf{e} = (I - H)\boldsymbol{\varepsilon}$, nên $e_i = \sum_j(\delta_{ij} - h_{ij})\varepsilon_j$, trong đó $\delta_{ij}$ bằng 1 khi $i = j$ và bằng 0 trong các trường hợp khác. Các $\varepsilon_j$ độc lập với kỳ vọng 0, nên $E\,e_i^2 = \sum_j(\delta_{ij} - h_{ij})^2\sigma_j^2$, đó chính là công thức. Với các phương sai bằng nhau, nó bằng $\sigma^2(1 - 2h_{ii} + \sum_j h_{ij}^2) = \sigma^2(1 - h_{ii})$, vì $\sum_j h_{ij}^2 = (H^2)_{ii} = h_{ii}$.
2. Ma trận $\hat V$ tuyến tính theo các số $e_i^2$, với các hệ số ma trận cố định. Hãy lấy kỳ vọng của từng số hạng.
:::

::: lean prop:nlm-sandwich
:::

Khi mọi $h_{ij}$ nhỏ, $E\,e_i^2$ gần $\sigma_i^2$, và $\hat V$ gần giá trị thật về trung bình. Dưới các điều kiện của @prop:nlm-large-sample với các phương sai không bằng nhau nhưng bị chặn, các khoảng $\hat\beta_j \pm z_{\alpha/2}\sqrt{\hat V_{jj}}$ có độ phủ gần $1 - \alpha$ khi $n$ lớn, dù cấu trúc của các phương sai thế nào. Halbert White chứng minh một kết quả loại này vào năm 1980 và cùng với nó đưa ra một kiểm định cho các phương sai không bằng nhau [@white1980].

::: example ex:nlm-spring-sandwich (Các sai số chuẩn sandwich cho lò xo)
Các phần dư của lò xo là $\mathbf{e} = (-0.2, -0.1, 1.0, -0.9, 0.2)$, với các giá trị mũ $0.6, 0.3, 0.2, 0.3, 0.6$. Ma trận ở giữa là $\sum_i e_i^2\mathbf{x}_i\mathbf{x}_i^{\mathsf T} = \begin{pmatrix} 1.9 & 6.5 \\ 6.5 & 23.04 \end{pmatrix}$, và
$$ \hat V = \begin{pmatrix} 0.0826 & -0.0302 \\ -0.0302 & 0.0114 \end{pmatrix} . $$
Các sai số chuẩn sandwich là $0.287$ và $0.107$, so với các giá trị cổ điển $0.835$ và $0.252$. Ở đây chúng nhỏ hơn nhiều vì hai phần dư lớn nằm tại $x = 3$ và $x = 4$, gần giữa, nơi chúng ít làm thay đổi hệ số góc. Hai điểm đầu mút có giá trị mũ $0.6$, và các phần dư của chúng bị co lại theo hệ số $1 - h_{ii} = 0.4$ về trung bình.
:::

@fig:nlm-sandwich cho thấy cả hai nửa của câu chuyện. Các phương sai không bằng nhau làm khoảng cổ điển sai ở mọi cỡ mẫu, và thêm dữ liệu cũng không giúp được. Khoảng sandwich đúng với mẫu lớn, nhưng với mẫu nhỏ nó quá ngắn, như ví dụ đã cho thấy.

::: figure fig:nlm-sandwich {fig=p2-nlm-sandwich width=1}
Độ phủ của khoảng $t$ danh nghĩa 95 phần trăm cho hệ số góc khi các phương sai không bằng nhau, theo cỡ mẫu, từ 4000 lần mô phỏng tại mỗi $n$ (hạt giống 3). Thiết kế có $x_i = \frac{i - 0.5}{n}$ trên $(0, 1)$, kỳ vọng $1 + 2x$, và độ lệch chuẩn của sai số $0.1 + 2x^2$, lớn nhất ở đầu bên phải. Khoảng cổ điển giữ ở mức gần 89 phần trăm với mọi $n$. Khoảng sandwich tệ hơn khi $n = 10$ và tiến tới 95 phần trăm khi $n$ tăng.
:::

::: pitfall pit:nlm-sandwich-small-n (Các sai số chuẩn sandwich quá nhỏ với mẫu nhỏ)
Theo phần 1 của @prop:nlm-sandwich, các phần dư tại những điểm có giá trị mũ lớn bị co lại, nên ước lượng sandwich bị chệch xuống. Với $n = 10$ hay 20 độ chệch lớn, và các khoảng phủ ít thường xuyên hơn mức chúng tuyên bố. Các chương trình cung cấp những hiệu chỉnh chia $e_i^2$ cho $1 - h_{ii}$, hoặc nhân $\hat V$ với $\frac{n}{n - p}$; hãy dùng một trong số đó với mẫu nhỏ, và đừng tin phiên bản nào khi có một giá trị mũ gần 1.
:::

::: check chk:nlm-robustness
1. Những kết quả nào của chương này đúng khi không có sai số chuẩn, và những kết quả nào không?
2. Một thiết kế gồm $n = 100$ hàng có một giá trị mũ $0.9$. @prop:nlm-large-sample có bảo vệ kiểm định $F$ không?
3. Trong @ex:nlm-spring-sandwich, hãy tính $E\,e_1^2$ khi các phương sai bằng nhau.
:::
