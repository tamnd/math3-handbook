---
title: "Bài tập"
source: content/P2-statistics/12-normal-linear-model/exercises.md
source_hash: "afef6fe6"
translator: agent
reviewed_by: ""
---

::: exercise exr:nlm-blue-mean {level=1}
Ba dụng cụ đo cùng một độ dài $\mu$. Các số đo là $10.2$, $9.8$ và $10.6$, với các phương sai sai số $\sigma^2$, $\sigma^2$ và $4\sigma^2$, và các sai số độc lập.

1. Viết mô hình dưới dạng của @sec:nlm-gls, với $X = \mathbf{1}$ và một ma trận $V$ chéo.
2. Tìm các trọng số của ước lượng tuyến tính không chệch tốt nhất của $\mu$, và giá trị của nó.
3. So sánh phương sai của nó với phương sai của trung bình thông thường của ba số đo.
:::

::: exercise exr:nlm-one-coefficient {level=1}
Một hồi quy với $n = 24$ quan sát và $p = 4$ hệ số cho $\hat\beta_3 = 1.5$ với sai số chuẩn $0.6$, và $\operatorname{RSS} = 40$.

1. Tìm thống kê $F$ của $H_0 : \beta_3 = 0$ và các bậc tự do của nó.
2. So sánh nó với $F_{1, 20, 0.05} = 4.351$. $H_0$ có bị bác bỏ ở mức $0.05$ không?
3. Tìm $\operatorname{RSS}_0$ của mô hình bỏ đi cột thứ ba.
:::

::: exercise exr:nlm-cochran-df {level=1}
Một bố trí một nhân tố có năm nhóm với 4, 4, 6, 6 và 10 quan sát.

1. Cho $n$ và các hạng của ba phần của @ex:nlm-one-way-cochran.
2. Cho các bậc tự do của kiểm định $F$ cho các trung bình nhóm bằng nhau.
3. Chứng tỏ rằng hai phần sau phần thứ nhất có các hạng với tổng bằng $n - 1$, và giải thích vì sao.
:::

::: exercise exr:nlm-mle-bias {level=2}
Trong mô hình tuyến tính chuẩn, đặt $m = n - p$ và xét các ước lượng $\frac{\operatorname{RSS}}{c}$ của $\sigma^2$ với $c > 0$.

1. Dùng $\frac{\operatorname{RSS}}{\sigma^2} \sim \chi^2(m)$ để chứng tỏ rằng sai số bình phương trung bình là $\sigma^4\big(\frac{2m}{c^2} + (\frac{m}{c} - 1)^2\big)$.
2. Chứng tỏ rằng $c = m + 2$ cho sai số bình phương trung bình nhỏ nhất.
3. Với $n = 10$ và $p = 3$, so sánh $c = 7$, $c = 9$ và $c = 10$. Giá trị nào ứng với ước lượng hợp lý cực đại?
:::

::: exercise exr:nlm-projection-form {level=2}
Gọi $\mathbf{Z}$ là vectơ chuẩn tắc trong $\mathbb{R}^3$, $J$ là ma trận $3 \times 3$ gồm toàn số một, $A = I - \frac13J$ và $B = \frac13J$.

1. Chứng tỏ rằng $A$ và $B$ đối xứng với $A^2 = A$ và $B^2 = B$, và tìm hạng của chúng.
2. Tìm phân phối của $\mathbf{Z}^{\mathsf T}A\mathbf{Z}$ và $\mathbf{Z}^{\mathsf T}B\mathbf{Z}$, và chứng tỏ rằng chúng độc lập.
3. Viết hai dạng theo $\bar Z$ và các $Z_i - \bar Z$.
:::

::: exercise exr:nlm-noncentral-direct {level=2}
Gọi $\mathbf{Y} \sim \mathcal{N}_r(\boldsymbol{\mu}, I_r)$, và không dùng hàm sinh của @prop:nlm-noncentral-mean.

1. Chứng tỏ rằng $E\,Y_i^2 = 1 + \mu_i^2$, và suy ra $E\lVert\mathbf{Y}\rVert^2 = r + \lVert\boldsymbol{\mu}\rVert^2$.
2. Viết $Y_i^2 = \mu_i^2 + 2\mu_iZ_i + Z_i^2$ với $Z_i$ chuẩn tắc, và chứng tỏ rằng $\operatorname{Var}Y_i^2 = 2 + 4\mu_i^2$.
3. Suy ra phương sai của $\chi^2(r, \lambda)$.
:::

::: exercise exr:nlm-two-rss {level=2}
Một mô hình với $n = 40$ và $p = 6$ có $\operatorname{RSS} = 120$. Khi bỏ đi ba cột của nó, $\operatorname{RSS}_0 = 150$.

1. Tìm $F$ và các bậc tự do của nó.
2. Mô hình rút gọn có bị bác bỏ ở mức $0.05$ không, biết $F_{3, 34, 0.05} = 2.883$?
3. Biểu diễn $F$ qua $R^2$ và $R_0^2$ của hai mô hình, khi cả hai đều chứa hệ số chặn.
:::

::: exercise exr:nlm-wh-anscombe {level=2}
Tập dữ liệu thứ nhất của Anscombe có $n = 11$, $\bar x = 9$, $S_{xx} = 110$, đường thẳng $\hat y = 3.0001 + 0.5001x$ và $s = 1.2366$ (@ex:ols-anscombe-bands). Dùng $F_{2, 9, 0.05} = 4.2565$ và $t_{9, 0.025} = 2.2622$.

1. Tìm hệ số nhân của dải Working-Hotelling.
2. Tìm các nửa độ rộng của dải và của khoảng theo từng điểm tại $x = 9$ và tại $x = 14$.
3. Vì sao các nửa độ rộng tại $x = 4$ và $x = 14$ bằng nhau?
:::

::: exercise exr:nlm-m-positive {level=2}
Gọi $G$ là một ma trận $p \times p$ xác định dương và $C$ là một ma trận $q \times p$ có hạng $q$. Chứng tỏ rằng $M = CGC^{\mathsf T}$ xác định dương. Chứng minh dùng hạng của $C$ ở đâu?
:::

::: exercise exr:nlm-ellipsoid-order {level=3}
Gọi $\Sigma_1$ và $\Sigma_2$ là các ma trận $p \times p$ xác định dương với $\Sigma_2 - \Sigma_1$ nửa xác định dương, và $E_i = \{\mathbf{u} : \mathbf{u}^{\mathsf T}\Sigma_i^{-1}\mathbf{u} \le k\}$ với một $k > 0$ nào đó.

1. Dùng chứng minh của @prop:nlm-scheffe-shadows để chứng tỏ rằng $\mathbf{u} \in E_i$ khi và chỉ khi $|\mathbf{a}^{\mathsf T}\mathbf{u}| \le \sqrt{k\,\mathbf{a}^{\mathsf T}\Sigma_i\mathbf{a}}$ với mọi $\mathbf{a}$.
2. Suy ra $E_1 \subseteq E_2$.
3. Áp dụng điều này cho các ước lượng của @ex:nlm-endpoint, và giải thích hai điểm tiếp xúc trong @fig:nlm-gauss-markov.
:::

::: exercise exr:nlm-restricted {level=3}
Gọi $\tilde{\boldsymbol{\beta}} = \hat{\boldsymbol{\beta}} - GC^{\mathsf T}M^{-1}C\hat{\boldsymbol{\beta}}$ là ước lượng có ràng buộc trong chứng minh của @thm:nlm-f-test.

1. Tìm lại $\tilde{\boldsymbol{\beta}}$ bằng một nhân tử Lagrange cho ràng buộc $C\mathbf{b} = \mathbf{0}$.
2. Chứng tỏ rằng $\operatorname{Cov}\tilde{\boldsymbol{\beta}} = \sigma^2(G - GC^{\mathsf T}M^{-1}CG)$.
3. Chứng tỏ rằng dưới $H_0$, $\tilde{\boldsymbol{\beta}}$ không chệch và ma trận hiệp phương sai của nó không lớn hơn ma trận hiệp phương sai của $\hat{\boldsymbol{\beta}}$ theo thứ tự của các ma trận nửa xác định dương. Vì sao điều này không mâu thuẫn với @thm:nlm-gauss-markov?
:::

::: exercise exr:nlm-three-tests {level=3}
Trong bối cảnh của @thm:nlm-f-test, đặt $\rho = \frac{\operatorname{RSS}_0}{\operatorname{RSS}}$. Ba thống kê mẫu lớn là thống kê Wald $W = n(\rho - 1)$, thống kê tỉ số hợp lý $\mathrm{LR} = n\log\rho$ và thống kê điểm $\mathrm{LM} = n(1 - \frac1\rho)$.

1. Chứng tỏ rằng $W \ge \mathrm{LR} \ge \mathrm{LM}$.
2. Chứng tỏ rằng mỗi thống kê là một hàm tăng của $F$.
3. Giải thích vì sao ba kiểm định cho cùng các quyết định khi mỗi kiểm định dùng giá trị tới hạn chính xác của nó, và cho các quyết định khác nhau khi mỗi kiểm định dùng $\chi^2_{q, \alpha}$.
:::

::: exercise exr:nlm-independence-converse {level=3}
Gọi $\mathbf{Z}$ là vectơ chuẩn tắc trong $\mathbb{R}^n$, và $A$, $B$ là các ma trận chiếu sao cho $\mathbf{Z}^{\mathsf T}A\mathbf{Z}$ và $\mathbf{Z}^{\mathsf T}B\mathbf{Z}$ độc lập.

1. Chứng tỏ rằng $\operatorname{Var}\mathbf{Z}^{\mathsf T}S\mathbf{Z} = 2\operatorname{tr}S^2$ với mọi $S$ đối xứng.
2. Áp dụng điều này cho $S = A + B$, và suy ra $\operatorname{tr}(AB) = 0$.
3. Chứng tỏ rằng $\operatorname{tr}(AB) = \operatorname{tr}\big((BA)^{\mathsf T}BA\big)$, và kết luận rằng $AB = 0$.
:::

::: exercise exr:nlm-cochran-1934 {level=4 source=cochran1934}
Đọc phần đầu bài báo năm 1934 của Cochran [@cochran1934]. Phát biểu định lý của ông về các dạng toàn phương theo ký hiệu của @thm:nlm-cochran. Ông giả định những điều kiện nào, và chứng minh của ông khác chứng minh bằng tổng trực tiếp của chương này như thế nào? Sau đó tìm ứng dụng của ông vào phân tích hiệp phương sai, và cho biết nó dùng phép tách nào của $\mathbb{R}^n$.
:::

::: exercise exr:nlm-aitken-1936 {level=4 source=aitken1936}
Đọc bài báo năm 1936 của Aitken [@aitken1936]. Tìm ước lượng của ông cho các quan sát tương quan và viết nó dưới dạng @eq:nlm-gls. Sau đó theo dõi chứng minh của ông rằng nó có phương sai nhỏ nhất, và so sánh với chứng minh bằng phép làm trắng của @thm:nlm-aitken.
:::

::: exercise exr:nlm-plackett-1950 {level=4 source=plackett1950}
Bài báo năm 1950 của Plackett đưa ra các định lý về bình phương tối thiểu [@plackett1950], trong đó có một cách cập nhật ước lượng khi thêm một quan sát. Đặt $A = X^{\mathsf T}X$ và thêm một hàng $\mathbf{x}$ với đáp ứng $y$.

1. Chứng tỏ rằng $(A + \mathbf{x}\mathbf{x}^{\mathsf T})^{-1} = A^{-1} - \frac{A^{-1}\mathbf{x}\mathbf{x}^{\mathsf T}A^{-1}}{1 + \mathbf{x}^{\mathsf T}A^{-1}\mathbf{x}}$.
2. Chứng tỏ rằng ước lượng mới là $\hat{\boldsymbol{\beta}} + \mathbf{k}(y - \mathbf{x}^{\mathsf T}\hat{\boldsymbol{\beta}})$ với $\mathbf{k} = \frac{A^{-1}\mathbf{x}}{1 + \mathbf{x}^{\mathsf T}A^{-1}\mathbf{x}}$.
3. So sánh các công thức của bạn với các công thức trong bài báo.
:::

::: exercise exr:nlm-compute {level=2 compute=true}
Dùng các gói `examples/P2/linmodel` và `examples/P2/dist`.

1. Xây dựng thiết kế gồm ba nhóm, mỗi nhóm 5 phần tử, bằng `OneWay`. Mô phỏng 4000 giá trị của $F$ với các trung bình nhóm bằng nhau và $\sigma = 1$ bằng `SimulateF`, và tính khoảng cách `KS` của chúng tới $F(2, 12)$. So sánh nó với $\frac{1.36}{\sqrt{4000}}$.
2. Mô phỏng lại với các trung bình nhóm $0$, $1.5$ và $3$ và $\sigma = 2$. Tìm tỉ lệ các giá trị lớn hơn $F_{2, 12, 0.05}$, và so sánh nó với `FPower(0.05, 2, 12, 5.625)`.
3. Tìm cỡ nhóm chung nhỏ nhất cho lực $0.9$ với các trung bình này.
:::

## Cùng trao đổi

- Bình phương tối thiểu là ước lượng tuyến tính không chệch tốt nhất. Vì sao nhiều nhà thống kê vẫn chọn một ước lượng chệch hoặc phi tuyến cho một số dữ liệu?
- Một nghiên cứu báo cáo một kiểm định $F$ tổng thể có ý nghĩa, rồi chọn hiệu lớn nhất giữa các trung bình nhóm làm tiêu đề. Các tác giả nên dùng những khoảng nào của @sec:nlm-ellipsoids, và vì sao?
- Một nhà kinh tế học luôn báo cáo các sai số chuẩn sandwich, kể cả với 15 quan sát. Bạn sẽ nói gì với người đó?
