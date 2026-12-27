---
title: "Một giả thuyết nằm trên biên"
source: content/P7-mathematical-statistics/06-delta-method/08-dlth-boundary.md
source_hash: "f19f06ec"
translator: agent
reviewed_by: ""
---

Phương sai giữa các lô không thể âm. Giả thuyết phương sai này bằng $0$ đặt tham số thật lên biên của tập tham số, và ta không áp dụng được @thm:dlth-wilks. P2 đã tính một trường hợp (@pit:hyt-wilks-boundary).

Giả sử mô hình tồn tại trên một hình cầu $B$ quanh $\theta_0$ và thỏa mãn các điều kiện của @cor:mzes-mle ở đó. Nhưng ta chỉ cho phép các tham số với $\theta_1 \ge 0$: tập tham số $\Theta$ có $\Theta \cap B = \{ \theta \in B : \theta_1 \ge 0 \}$. Giả thuyết là $\theta_1 = 0$, nên $\Theta_0 = \{ \theta \in \Theta : \theta_1 = 0 \}$.

::: theorem thm:dlth-boundary (Một tham số trên biên) {lean="none: không có trong Mathlib"}
Cho $\theta_0 \in \Theta_0$ là tham số thật. Cho $\hat\theta$ và $\hat\theta^0$ là các ước lượng vững và là các điểm gần cực đại của $\ell_n$ trên $\Theta$ và trên $\Theta_0$, như trong Mục 6.6. Khi đó $Q_n^L \Rightarrow \max(Z, 0)^2$ với $Z$ chuẩn tắc. Hàm phân phối của giới hạn là
$$ \tfrac12 + \tfrac12 P(\chi^2_1 \le x) \qquad (x \ge 0) . $$ {#eq:dlth-half-mass}
:::

::: proof
Cho $\theta_0 = 0$. @lem:dlth-quadratic đúng với mô hình trên $B$. Gần $0$, các tập $\Theta$ và $\Theta_0$ là nửa không gian $C = \{ h_1 \ge 0 \}$ và không gian con $C_0 = \{ h_1 = 0 \}$. Bước 2 của chứng minh trước chỉ dùng điều kiện $0$ thuộc cả hai tập, nên $\hat h$ và $\hat h^0$ là $O_P(1)$, và @eq:dlth-square đúng với chúng. Các điểm $\hat w$ và $\hat w^0$ thuộc $I^{1/2} C$ và $I^{1/2} C_0$ với xác suất tiến tới $1$. Ta so sánh mỗi điểm với điểm gần $Z_n$ nhất trong tập của nó. Với xác suất tiến tới $1$, các điểm gần nhất này ứng với các tham số thuộc $B \cap \Theta$ và $B \cap \Theta_0$. Với $d$ là khoảng cách từ một điểm đến một tập, ta được
$$ Q_n^L = d(Z_n, I^{1/2} C_0)^2 - d(Z_n, I^{1/2} C)^2 + o_P(1) . $$ {#eq:dlth-cones}
Gọi $\nu$ là vectơ đơn vị theo hướng của $I^{-1/2} e_1$. Vì $e_1^{\mathsf T} I^{-1/2} I^{1/2} h = h_1$, hai tập là $\{ w : \nu^{\mathsf T} w = 0 \}$ và $\{ w : \nu^{\mathsf T} w \ge 0 \}$. Vậy hiệu của các bình phương là $(\nu^{\mathsf T} Z_n)^2 - \min(\nu^{\mathsf T} Z_n, 0)^2 = \max(\nu^{\mathsf T} Z_n, 0)^2$. Biến $\nu^{\mathsf T} Z_n$ có phân phối giới hạn $N(0, 1)$, và ánh xạ $z \mapsto \max(z, 0)^2$ liên tục.
:::

Trong khoảng một nửa số mẫu, thống kê này gần bằng $0$. Với một kiểm định có mức $5$ phần trăm, ta cần $\frac12 P(\chi^2_1 > c) = 0.05$. Vậy $c = 1.645^2 = 2.706$ chứ không phải $3.841$ (@fig:dlth-boundary). Với một giá trị dương của thống kê, giá trị p của $\chi^2_1$ phải được chia đôi. Với giá trị $0$, giá trị p là $1$.

::: figure fig:dlth-boundary {fig=p7-dlth-boundary width=0.85}
Hàm phân phối @eq:dlth-half-mass (nét liền) bắt đầu ở độ cao $\frac12$. Hàm phân phối của $\chi^2_1$ (nét đứt) bắt đầu ở $0$. Hai hàm này đạt độ cao $0.95$ tại $2.706$ và tại $3.841$.
:::

::: example ex:dlth-batches (Phương sai giữa các lô)
Cho $y_{ij} = \mu + b_i + e_{ij}$ với $m$ lô, mỗi lô có $K$ giá trị, trong đó các biến $b_i \sim N(0, \sigma_b^2)$ và $e_{ij} \sim N(0, \sigma^2)$ độc lập. Một quan sát là một lô, tức một vectơ chuẩn. Ma trận hiệp phương sai của vectơ này có các phần tử $\sigma_b^2$, và cộng thêm $\sigma^2$ trên đường chéo. Đây là một ma trận hiệp phương sai với mọi $\sigma_b^2 > -\sigma^2/K$. Vậy định lý đúng với $\sigma_b^2 = 0$ và $m \to \infty$.

Tỉ lệ $\frac12$ là một giới hạn. Ước lượng của $\sigma_b^2$ bằng $0$ khi và chỉ khi thống kê $F$ giữa các lô không vượt quá $\frac{m}{m - 1}$. Nếu giá trị thật của $\sigma_b^2$ là $0$, thì với $m = 6$ và $K = 5$, biến cố này có xác suất $P(F_{5, 24} \le 1.2) = 0.661$.
:::

::: example ex:dlth-mixture (Có một thành phần thứ hai không?)
Cho mật độ là $(1 - \theta) f + \theta g$ với hai mật độ đã biết và khác nhau $f$ và $g$, và $\theta \ge 0$. Hàm điểm tại $\theta = 0$ là $\frac gf - 1$. Với $\theta < 0$, biểu thức này có thể không phải là một mật độ. Nhưng chứng minh chỉ dùng khai triển @eq:dlth-quadratic với $\theta \ge 0$, và khai triển này đúng nếu $\int g^2/f < \infty$. Vậy giới hạn vẫn là @eq:dlth-half-mass. Nếu $g$ có các tham số tự do, thì dưới $\theta = 0$ dữ liệu không cho biết gì về các tham số này, và phân phối giới hạn thuộc loại khác; xem bài tổng quan [@brazzalemameli2024].
:::

*Nhiều điều kiện về dấu.* Theo @eq:dlth-cones, giới hạn phụ thuộc vào hình dạng của tập tham số gần $\theta_0$. Cho hai tham số thỏa mãn $\theta_1, \theta_2 \ge 0$, và cho giả thuyết là $\theta_1 = \theta_2 = 0$ với $k = 2$. Khi đó $I^{1/2} C$ là một hình quạt có góc $\alpha$, với $\cos \alpha = I_{12}/\sqrt{I_{11} I_{22}}$. Theo @exr:dlth-quarter, giới hạn là một hỗn hợp của $\chi^2_0$ (điểm $0$), $\chi^2_1$ và $\chi^2_2$ với các trọng số
$$ \frac{\pi - \alpha}{2 \pi} , \qquad \frac12 , \qquad \frac{\alpha}{2 \pi} . $$ {#eq:dlth-weights}
Ở đây $\pi$ là số $3.14\ldots$, không phải là một vectơ xác suất. Một hỗn hợp của các phân phối $\chi^2_j$ với các trọng số như vậy là một **phân phối khi bình phương trộn**.

::: check chk:dlth-boundary
1. Thống kê có giá trị $3.1$. Tính giá trị p theo phân phối đúng và theo phân phối sai.
2. Với $\alpha$ nào các trọng số là $\frac14, \frac12, \frac14$? Khi đó ta biết gì về $I$?
3. Vì sao kiểm định không có ràng buộc $\theta_1 \ge 0$ không gặp vấn đề này?
:::
