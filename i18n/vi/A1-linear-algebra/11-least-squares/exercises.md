---
title: Bài tập
source: content/A1-linear-algebra/11-least-squares/exercises.md
source_hash: "522fc351"
translator: agent
reviewed_by: ""
---

::: exercise exr:lsq-normal-small {level=1}
Viết hệ phương trình chuẩn, tìm nghiệm bình phương tối thiểu $\hat{\mathbf{x}}$ và phần dư $\mathbf{r}$, rồi kiểm tra rằng $A^{\mathsf T}\mathbf{r} = \mathbf{0}$.

1. $A = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{bmatrix}$ và $\mathbf{b} = (1, 2, 4)$.
2. $A = \begin{bmatrix} 1 & 2 \\ 1 & 0 \\ 1 & 1 \\ 1 & 3 \end{bmatrix}$ và $\mathbf{b} = (3, 1, 2, 5)$.
3. $A$ chỉ có một cột $(1, 2, 2)$ và $\mathbf{b} = (3, 0, 3)$.
:::

::: exercise exr:lsq-regression-points {level=1}
Dùng các công thức @eq:lsq-regression-line, tìm đường hồi quy $y = \hat c + \hat d\,t$ của các điểm sau và tổng bình phương các phần dư.

1. $(1, 1)$, $(2, 3)$ và $(3, 4)$.
2. $(-1, 0)$, $(0, 1)$, $(1, 3)$ và $(2, 4)$.
3. $(0, 5)$, $(1, 3)$, $(2, 2)$, $(3, 0)$ và $(4, 0)$.
:::

::: exercise exr:lsq-is-solution {level=1}
Cho $A$ là ma trận có các cột $(1, 1, 1)$ và $(0, 1, 2)$, và cho $\mathbf{b} = (0, 3, 3)$. Không giải hệ phương trình chuẩn, hãy xác định xem vectơ nào trong các vectơ $\mathbf{x} = (1, 1)$, $\mathbf{x} = (\tfrac12, \tfrac32)$ và $\mathbf{x} = (0, 2)$ là nghiệm bình phương tối thiểu. Dùng phép thử $A^{\mathsf T}(\mathbf{b} - A\mathbf{x}) = \mathbf{0}$.
:::

::: exercise exr:lsq-through-origin {level=1}
Định luật Hooke nói rằng khi không treo vật nặng, độ giãn của lò xo so với chiều dài tự nhiên bằng 0, nên độ giãn là $y = d\,t$ với khối lượng $t$. Dùng @ex:lsq-through-origin, khớp mô hình này với dữ liệu $(1, 0.9)$, $(2, 2.1)$, $(3, 2.9)$ và $(4, 4.2)$. Sau đó khớp cả $y = c + d\,t$ và so sánh hai tổng bình phương các phần dư. Tổng nào nhỏ hơn, và vì sao nó nhất thiết phải nhỏ hơn?
:::

::: exercise exr:lsq-parabola {level=2}
Khớp một parabol $y = c_0 + c_1 t + c_2 t^2$ với các điểm $(-1, 2)$, $(0, 0)$, $(1, 1)$ và $(2, 4)$. Viết $A$, $A^{\mathsf T}A$ và $A^{\mathsf T}\mathbf{y}$, giải hệ phương trình chuẩn, và tìm tổng bình phương các phần dư. Vì sao tổng này nhỏ hơn tổng của đường hồi quy của cùng các điểm đó?
:::

::: exercise exr:lsq-projection-matrix {level=2}
Cho $A$ là ma trận có các cột $(1, 1, 1)$ và $(0, 1, 2)$.

1. Tính $P = A(A^{\mathsf T}A)^{-1}A^{\mathsf T}$, và kiểm tra rằng $P^2 = P$ và $P^{\mathsf T} = P$.
2. Tính $I - P$ và chứng minh rằng đó là ma trận chiếu lên đường thẳng đi qua $(1, -2, 1)$. Vì sao đường thẳng đó là $C(A)^{\perp}$?
3. Dùng $P$ để tìm giá trị khớp $A\hat{\mathbf{x}}$ và phần dư với $\mathbf{b} = (0, 3, 3)$.
:::

::: exercise exr:lsq-weighted {level=2}
Trong bình phương tối thiểu có trọng số, phương trình thứ $i$ có một trọng số $w_i > 0$, và $\hat{\mathbf{x}}$ làm cho $\sum_i w_i r_i^2$ nhỏ nhất. Gọi $W$ là ma trận đường chéo của các trọng số.

1. Nhân phương trình thứ $i$ với $\sqrt{w_i}$, và chứng minh rằng nghiệm bình phương tối thiểu thông thường của hệ mới làm cho $\sum w_i r_i^2$ nhỏ nhất. Suy ra hệ phương trình chuẩn có trọng số $A^{\mathsf T}WA\hat{\mathbf{x}} = A^{\mathsf T}W\mathbf{b}$.
2. Tìm nghiệm bình phương tối thiểu có trọng số của $x = 5.1$, $x = 4.9$, $x = 5.3$ với các trọng số $1$, $1$ và $2$.
3. Giải thích kết quả của @pit:lsq-scaling bằng trọng số: phương trình $2x = 6$ cho $x = 3$ trọng số nào?
:::

::: exercise exr:lsq-qr-hand {level=2}
Cho $A$ là ma trận có các cột $(1, 2, 2)$ và $(3, 0, 3)$, và cho $\mathbf{b} = (1, 1, 1)$.

1. Tìm $A = QR$ bằng Gram-Schmidt.
2. Giải $R\hat{\mathbf{x}} = Q^{\mathsf T}\mathbf{b}$, và kiểm tra đáp số bằng hệ phương trình chuẩn.
3. Tìm tổng bình phương sai số nhỏ nhất dưới dạng $\lVert \mathbf{b} \rVert^2 - \lVert Q^{\mathsf T}\mathbf{b} \rVert^2$, và giải thích công thức này bằng @eq:lsq-qr-split.
:::

::: exercise exr:lsq-exponential {level=2}
Một đại lượng tăng theo quy luật $y = C e^{kt}$. Dữ liệu là $(0, 2)$, $(1, 3)$ và $(2, 7)$.

1. Lấy logarit để được mô hình tuyến tính $\ln y = \ln C + k\,t$, rồi khớp nó bằng một đường hồi quy. Tính $C$ và $k$ chính xác đến ba chữ số.
2. Phép khớp ở phần 1 làm cho các sai số của $\ln y$ nhỏ, chứ không phải các sai số của $y$. Hãy giải thích vì sao nó coi trọng các giá trị nhỏ của $y$ hơn so với một phép khớp trực tiếp $y$.
:::

::: exercise exr:lsq-fourier-small {level=2}
Lấy $N = 6$ và các mẫu $\mathbf{f} = (3, 1, 1, 1, 1, 1)$ tại $t_k = k\pi/3$.

1. Tìm các hệ số Fourier rời rạc $a_0$, $a_1$, $b_1$, $a_2$ và $b_2$.
2. Dùng @thm:lsq-best-trigonometric, tìm tổng bình phương sai số của các đa thức lượng giác tốt nhất bậc 1 và bậc 2.
3. Phần còn lại của $\mathbf{f}$ sau bậc 2 là một bội của $\mathbf{c}_3 = (1, -1, 1, -1, 1, -1)$. Tìm bội đó, và dùng @pit:lsq-aliasing giải thích vì sao hệ số của $\mathbf{c}_3$ là $\frac{1}{N}\mathbf{f} \cdot \mathbf{c}_3$ chứ không phải $\frac{2}{N}\mathbf{f} \cdot \mathbf{c}_3$.
:::

::: exercise exr:lsq-gram-volume {level=2}
Dùng @prop:lsq-gram-determinant, tìm thể tích 3 chiều của hình hộp nhiều chiều trong $\mathbb{R}^4$ có các cạnh $(1, 0, 0, 1)$, $(0, 1, 0, 1)$ và $(0, 0, 1, 1)$. Sau đó tìm diện tích của mặt có hai cạnh đầu tiên, và kiểm tra lại bằng công thức $\lVert \mathbf{a}_1 \rVert^2\lVert \mathbf{a}_2 \rVert^2 - (\mathbf{a}_1 \cdot \mathbf{a}_2)^2$.
:::

::: exercise exr:lsq-condition-diagonal {level=2}
Cho $A$ là ma trận có các cột $(2, 0, 0)$ và $(0, \tfrac12, 0)$.

1. Tìm $\sigma_{\max}$, $\sigma_{\min}$ và $\kappa(A)$.
2. Với $\mathbf{b} = (2, 0, 1)$, tìm $\hat{\mathbf{x}}$ và $\mathbf{p}$. Với $\delta\mathbf{b} = (0, 0.01, 0)$, tìm $\delta\hat{\mathbf{x}}$, và chứng minh rằng @eq:lsq-sensitivity xảy ra dấu bằng.
3. Chứng minh rằng một ma trận có các cột trực giao và cùng độ dài thì có $\kappa(A) = 1$.
:::

::: exercise exr:lsq-normal-proof {level=3 lean=true}
Chứng minh @thm:normal-equations mà không dùng @prop:lsq-projection. Đặt $\mathbf{r} = \mathbf{b} - A\hat{\mathbf{x}}$, và khai triển $\lVert \mathbf{b} - A(\hat{\mathbf{x}} + \mathbf{y}) \rVert^2$ với mỗi $\mathbf{y}$ thuộc $\mathbb{R}^n$. Chứng minh rằng $\hat{\mathbf{x}}$ là nghiệm bình phương tối thiểu khi và chỉ khi $A^{\mathsf T}\mathbf{r} = \mathbf{0}$.
:::

::: exercise exr:lsq-ata-proof {level=3 lean=true}
Chứng minh chi tiết @thm:ata-invertible.

1. Chứng minh $N(A^{\mathsf T}A) = N(A)$.
2. Từ @thm:rank-nullity, suy ra $\operatorname{rank}(A^{\mathsf T}A) = \operatorname{rank} A$.
3. Chứng minh rằng $C(A^{\mathsf T}A) = C(A^{\mathsf T})$, do đó $A^{\mathsf T}\mathbf{b}$ luôn nằm trong không gian cột của $A^{\mathsf T}A$. Giải thích vì sao điều này cho một chứng minh thứ hai rằng hệ phương trình chuẩn luôn có nghiệm.
:::

::: exercise exr:lsq-mean-minimizes {level=3}
Cho $b_1, \dots, b_m$ là các số có trung bình $\bar b$.

1. Chứng minh rằng $\sum_i (b_i - x)^2 = \sum_i (b_i - \bar b)^2 + m(x - \bar b)^2$ với mọi số $x$, và suy ra trung bình là nghiệm bình phương tối thiểu duy nhất của $x = b_1, \dots, x = b_m$.
2. Chứng minh rằng đây chính là @thm:best-approximation cho đường thẳng đi qua $\mathbf{1} = (1, \dots, 1)$ trong $\mathbb{R}^m$.
3. Chứng minh rằng đường hồi quy của @def:regression-line có $\hat c = \bar y$ khi $\bar t = 0$, và giải thích vì sao việc tịnh tiến $t$ để có $\bar t = 0$ làm cho các cột của $A$ trực giao.
:::

::: exercise exr:lsq-residual-fit {level=3}
Cho $\hat{\mathbf{x}}$ là một nghiệm bình phương tối thiểu của $A\mathbf{x} = \mathbf{b}$ với giá trị khớp $\mathbf{p} = A\hat{\mathbf{x}}$ và phần dư $\mathbf{r}$.

1. Chứng minh rằng $\mathbf{r} \cdot \mathbf{p} = 0$ và $\lVert \mathbf{b} \rVert^2 = \lVert \mathbf{p} \rVert^2 + \lVert \mathbf{r} \rVert^2$.
2. Chứng minh rằng tổng các phần dư bằng 0 mỗi khi $\mathbf{1}$ nằm trong $C(A)$, chẳng hạn khi mô hình có số hạng tự do.
3. Cho một ví dụ về phép khớp $y = d\,t$ có tổng các phần dư khác 0.
:::

::: exercise exr:lsq-history {level=4 source=stigler1981}
Đọc bài viết của [@stigler1981] về sự ra đời của phương pháp bình phương tối thiểu.

1. Legendre và Gauss đưa ra những lý do khác nhau cho phương pháp này. Hãy trình bày mỗi lý do trong vài câu, dùng ngôn ngữ của chương này khi có thể.
2. Gauss suy ra luật chuẩn của sai số từ giả thiết rằng trung bình của nhiều lần đo một đại lượng là giá trị có khả năng xảy ra cao nhất của nó. Hãy giải thích @ex:lsq-mean nằm ở đâu trong lập luận này.
3. Hãy giải thích Stigler cân nhắc những bằng chứng nào cho khẳng định rằng Gauss đã dùng phương pháp này trước năm 1805, và ông kết luận gì.
:::

::: exercise exr:lsq-outlier {level=4 compute=true source=huber1981}
Lấy các điểm $t_i = 0, 1, \dots, 9$ và $y_i = 1 + 2t_i$, rồi cộng một sai số nhỏ vào mỗi $y_i$. Sau đó cộng $20$ vào $y_9$, tạo ra một số đo hỏng.

1. Khớp đường hồi quy khi có và khi không có số đo hỏng, rồi xem nó dịch chuyển bao xa.
2. Khớp một đường thẳng bằng phương pháp độ lệch tuyệt đối nhỏ nhất, tức là làm cho $\sum |r_i|$ nhỏ nhất. Dùng sự kiện là có một đường thẳng tốt nhất đi qua hai điểm dữ liệu: thử mọi cặp điểm. So sánh với phần 1.
3. Dùng @ex:lsq-other-measures giải thích sự khác biệt: một điểm có thể làm mỗi phép khớp dịch chuyển bao nhiêu? [@huber1981] gọi đây là độ nhạy với giá trị ngoại lai và xây dựng các ước lượng nằm giữa hai phương pháp.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao trung bình của nhiều lần đo là giá trị đơn lẻ tốt nhất theo bình phương tối thiểu. Dùng hình ảnh các hình vuông dựng trên các phần dư trong @fig:residuals-squares.
- Cùng một người bạn, hãy thảo luận xem khi nào một phép khớp có tổng bình phương các phần dư nhỏ hơn lại là một mô hình tồi hơn. Dùng @fig:polyfit-degrees, và nghĩ về việc dự đoán một điểm mới.
- Hãy giải thích vì sao bình phương các sai số, chứ không lấy giá trị tuyệt đối của chúng, cho các phương trình tuyến tính để tìm phép khớp tốt nhất.
- Một dự án nhỏ: thu thập mười cặp số mà bạn nghĩ là có liên hệ với nhau, chẳng hạn số giờ có ánh sáng ban ngày và ngày trong năm, hoặc chiều cao và sải tay của những người bạn quen. Khớp một đường thẳng bằng @alg:polyfit, vẽ các phần dư, và quyết định xem đường thẳng có phải là một mô hình tốt không.
