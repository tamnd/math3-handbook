---
title: "Bài tập"
source: content/C5-data-analysis/04-ridge-lasso/exercises.md
source_hash: "6ca6a64b"
translator: agent
reviewed_by: ""
---

::: exercise exr:rgl-one-variable {level=1}
Cho $X$ có một cột $x \ne 0$. Hãy chứng minh rằng hồi quy ridge cho $\hat\beta_\lambda = x^{\mathsf T} y / (x^{\mathsf T} x + \lambda)$, và rằng giá trị này bằng hệ số bình phương tối thiểu nhân với $\operatorname{df}(\lambda)$. Với $\lambda$ nào thì nó bằng một nửa hệ số bình phương tối thiểu?
:::

::: exercise exr:rgl-soft-numbers {level=1}
Cho $X^{\mathsf T} X = n I$ với ba cột, và cho các hệ số bình phương tối thiểu là $z = (3, -0.5, 1.2)$. Hãy cho nghiệm lasso với $\lambda = 1$, nghiệm ridge với $\lambda = n$, và nghiệm ngưỡng cứng tại 1. Nghiệm nào có chuẩn 1 nhỏ nhất?
:::

::: exercise exr:rgl-augmented {level=1}
Hãy chứng minh rằng ước lượng ridge @eq:rgl-ridge là ước lượng bình phương tối thiểu cho ma trận $X$ được thêm $p$ hàng của $\sqrt{\lambda} I$ vào bên dưới, và vectơ $y$ được thêm $p$ số không. Vì sao ma trận này có các cột độc lập với mọi $X$ khi $\lambda > 0$?
:::

::: exercise exr:rgl-equal-columns {level=1}
Cho $X$ có hai cột bằng nhau $x_1 = x_2 = x$. Hãy chứng minh rằng hồi quy ridge cho chúng các hệ số bằng nhau, mỗi hệ số bằng $\frac12 x^{\mathsf T} y / (x^{\mathsf T} x + \lambda/2)$. So sánh với lasso, phương pháp có thể chia hệ số theo nhiều cách (@exr:rgl-unique).
:::

::: exercise exr:rgl-lambda-max {level=1}
Cho $n = 4$, cho $X$ có các cột $(1, 1, -1, -1)$ và $(1, -1, 1, -1)$, và cho $y = (3, 1, -1, -3)$. Hãy tính $\lambda_{\max}$, và nghiệm lasso với $\lambda = \frac12$. Kiểm tra @eq:rgl-kkt tại nghiệm của bạn.
:::

::: exercise exr:rgl-wine-df {level=1 compute=true}
Hãy tìm trọng số ridge $\lambda$ có $\operatorname{df}(\lambda) = 5$ trên các mẫu rượu vang huấn luyện, bằng phương pháp chia đôi trên @eq:rgl-df. Sai số kiểm tra của nó là bao nhiêu? So sánh nó với mô hình khớp bình phương tối thiểu trên năm phép đo đi vào đường đi lasso đầu tiên.
:::

::: exercise exr:rgl-df-derivative {level=2}
Hãy chứng minh lại @thm:rgl-effective-df mà không dùng SVD của $X$: dùng các trị riêng $\mu_j$ của $X^{\mathsf T} X$ và đẳng thức $\operatorname{tr} H_\lambda = \operatorname{tr}\big( (X^{\mathsf T} X + \lambda I)^{-1} X^{\mathsf T} X \big)$. Sau đó chứng minh rằng $\operatorname{df}'(\lambda) = -\sum_j \mu_j / (\mu_j + \lambda)^2$ và rằng $\operatorname{df}$ lồi trên $[0, \infty)$.
:::

::: exercise exr:rgl-posterior-cov {level=2}
Cho $X$ có hạng $p$ và SVD rút gọn $X = UDV^{\mathsf T}$. Trong phần 2 của @prop:rgl-ridge-prior, hãy viết hiệp phương sai hậu nghiệm $\sigma^2 (X^{\mathsf T} X + \lambda I)^{-1}$ theo $V$ và các $d_j$. Chứng minh rằng với mỗi vectơ đơn vị $w$, phương sai hậu nghiệm của $w^{\mathsf T} \beta$ nhỏ hơn $\sigma^2 w^{\mathsf T} (X^{\mathsf T} X)^{-1} w$. Giới hạn của trung bình hậu nghiệm khi $\tau \to \infty$ là gì?
:::

::: exercise exr:rgl-prior-lasso {level=2}
Trong phần 2 của @prop:rgl-ridge-prior, hãy cho mỗi $\beta_j$ tiên nghiệm Laplace độc lập với mật độ $\frac{1}{2\tau} e^{-\lvert b \rvert / \tau}$. Chứng minh rằng mốt hậu nghiệm là nghiệm của @eq:rgl-lasso với $\lambda = \sigma^2 / (n\tau)$. Trong mô hình có một hệ số, $X = \mathbf{1}$ và $n = 1$, hãy giải thích vì sao trung bình hậu nghiệm khác 0 khi $y \ne 0$, trong khi mốt bằng 0 với $\lvert y \rvert$ nhỏ.
:::

::: exercise exr:rgl-orthonormal-net {level=2}
Cho $X^{\mathsf T} X = nI$ và $z = X^{\mathsf T} y / n$. Hãy chứng minh rằng lưới đàn hồi @eq:rgl-elastic-net có nghiệm
$$ \hat b_j = \frac{S_{\lambda\alpha}(z_j)}{1 + \lambda(1 - \alpha)} . $$
So sánh nó với @thm:rgl-orthonormal: những hệ số nào bằng 0, và các hệ số còn lại bị co như thế nào?
:::

::: exercise exr:rgl-elastic-update {level=2}
Hãy chứng minh rằng bước cập nhật theo tọa độ của lưới đàn hồi là
$$ b_j = \frac{S_{\lambda\alpha}\big( x_j^{\mathsf T} r_j / n \big)}{\lVert x_j \rVert^2 / n + \lambda(1 - \alpha)} , $$
theo ký hiệu của @prop:rgl-coordinate-update. Chứng minh rằng hai cột bằng nhau nhận các hệ số bằng nhau tại điểm cực tiểu khi $\alpha < 1$.
:::

::: exercise exr:rgl-wine-raw {level=2 compute=true}
Hãy khớp đường đi lasso của các mẫu rượu vang bằng LARS với các phép đo đã quy tâm theo đơn vị gốc của chúng, không chia cho $s_j$. Bốn phép đo nào đi vào đầu tiên, và $\lambda_{\max}$ bằng bao nhiêu? So sánh với @fig:rgl-lasso-path và giải thích sự khác biệt bằng @pit:ols-ridge-scale.
:::

::: exercise exr:rgl-wine-seed {level=2 compute=true}
Hãy làm lại @fig:rgl-test-error với tập kiểm tra được rút theo cùng quy tắc với hạt giống 5. Những trọng số nào có sai số kiểm tra nhỏ nhất, và lasso được chọn giữ lại những phép đo nào? Bốn phép đo đầu tiên của đường đi lasso có thay đổi không?
:::

::: exercise exr:rgl-wine-path {level=2 compute=true}
Hãy viết phương pháp hạ theo tọa độ với khởi động ấm cho 100 trọng số của @sec:rgl-coordinate. Ghi lại thứ tự các hệ số rời khỏi 0 và sai số kiểm tra tại mỗi trọng số, và kiểm tra thứ tự đó với các điểm gãy của @sec:rgl-path. Mỗi trọng số cần bao nhiêu lượt quét?
:::

::: exercise exr:rgl-lean {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng $X^{\mathsf T} X + t I$ xác định dương với mọi ma trận thực $X$ và mọi $t > 0$. Vậy ước lượng ridge @eq:rgl-ridge tồn tại. Hãy dùng `Matrix.posSemidef_conjTranspose_mul_self` và `Matrix.PosDef.posSemidef_add`.

```lean
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Algebra.Order.Star.Real

open Matrix

example {n p : ℕ} (X : Matrix (Fin n) (Fin p) ℝ) {t : ℝ} (ht : 0 < t) :
    (Xᵀ * X + t • (1 : Matrix (Fin p) (Fin p) ℝ)).PosDef := by
  sorry
```
:::

::: lean exr:rgl-lean
:::

::: exercise exr:rgl-kkt-direct {level=3}
Hãy chứng minh @thm:rgl-lasso-kkt mà không dùng dưới vi phân. Với chiều "chỉ khi", hãy so sánh $F(\hat b + t e_j)$ với $F(\hat b)$ với $t$ nhỏ mang cả hai dấu. Với chiều "khi", hãy chứng minh từ @eq:rgl-kkt rằng $F(b) - F(\hat b) \ge \frac{1}{2n} \lVert X(b - \hat b) \rVert^2$ với mọi $b$.
:::

::: exercise exr:rgl-unique {level=3}
Cho $E$ là tập của @prop:rgl-fit-unique, và giả sử các cột của $X_E$ độc lập tuyến tính. Hãy chứng minh rằng lasso có một điểm cực tiểu duy nhất, và rằng đó là vectơ của @eq:rgl-piece với $A = E$ và các dấu $s_j = x_j^{\mathsf T} r / (n\lambda)$. Cho một ví dụ với hai cột trong đó $X_E$ có các cột phụ thuộc và điểm cực tiểu không duy nhất.
:::

::: exercise exr:rgl-path-two {level=3}
Cho $X^{\mathsf T} X / n = \begin{bmatrix} 1 & \rho \\ \rho & 1 \end{bmatrix}$ với $0 < \rho < 1$, và $X^{\mathsf T} y / n = (c_1, c_2)$ với $c_1 > c_2 > 0$. Hãy tính toàn bộ đường đi lasso bằng @eq:rgl-piece: điểm gãy nơi hệ số thứ hai đi vào, và hai khúc. Chứng minh rằng hệ số thứ hai đi vào với dấu dương nếu $c_2 > \rho c_1$ và với dấu âm nếu $c_2 < \rho c_1$, mặc dù cột của nó có hiệp phương sai dương với $y$.
:::

::: exercise exr:rgl-fast-rate {level=3}
Hãy chứng minh @prop:rgl-fast-rate. Từ @eq:rgl-basic và $\lVert \beta^* \rVert_1 - \lVert \hat\beta_\lambda \rVert_1 \le \sum_{j \in S} \lvert \Delta_j \rvert - \sum_{j \notin S} \lvert \Delta_j \rvert$, hãy chứng minh rằng $\Delta$ nằm trong nón của @def:rgl-restricted-eigenvalue. Sau đó dùng $\sum_{j \in S} \lvert \Delta_j \rvert \le \sqrt{k} \lVert \Delta \rVert$.
:::

::: exercise exr:rgl-tibshirani {level=4 source=tibshirani1996}
R. Tibshirani định nghĩa lasso là bình phương tối thiểu với ràng buộc $\lVert b \rVert_1 \le t$.

1. Hãy chứng minh rằng với mỗi $\lambda > 0$ có một $t$ cho cùng các nghiệm, và rằng với mỗi $t > 0$ nhỏ hơn chuẩn 1 nhỏ nhất của một nghiệm bình phương tối thiểu có một $\lambda$ như vậy. Hãy dùng @thm:rgl-lasso-kkt và [[karush-kuhn-tucker-conditions|điều kiện KKT]].
2. Chứng minh rằng $\lVert b \rVert_1 \le t$ đúng khi và chỉ khi $s^{\mathsf T} b \le t$ với mọi $2^p$ vectơ dấu $s$, nên bài toán là một quy hoạch toàn phương.
3. Với các cột trực chuẩn, hãy tìm $\lambda$ như một hàm của $t$.
:::

::: exercise exr:rgl-lars {level=4 source=efron2004}
Hồi quy góc nhỏ nhất không có sửa đổi lasso không bao giờ loại bỏ một biến.

1. Hãy chứng minh rằng dọc theo hướng $d_A$ của @alg:rgl-lars, mọi hiệp phương sai hoạt động giảm với cùng tốc độ, nên chúng vẫn bằng nhau về giá trị tuyệt đối.
2. Hãy suy ra bước của dòng 4: với $C = \lambda$, biến tiếp theo đi vào tại $\gamma = \min^+ \{ (C - c_k)/(1 - a_k), (C + c_k)/(1 + a_k) \}$ trên các $k \notin A$, trong đó $\min^+$ lấy giá trị dương nhỏ nhất.
3. Chứng minh rằng không có dòng 9 thì một hệ số có thể đổi dấu trên một khúc, và khi đó kết quả vi phạm @eq:rgl-kkt. Kết luận rằng hai đường đi trùng nhau cho đến lần đổi dấu đầu tiên như vậy.
:::

## Cùng trao đổi

- Trên các mẫu rượu vang, lasso và hồi quy ridge dự đoán không tốt hơn bình phương tối thiểu, trong phạm vi nhiễu của 400 mẫu rượu vang kiểm tra. Một mô hình đơn giản hơn với sáu phép đo có đáng để báo cáo khi nó dự đoán tốt như vậy không, và vì sao?
- Lasso chọn sáu phép đo với một cách chia và mười phép đo với một cách chia khác. Điều này nói gì về việc đọc các phép đo được chọn như nguyên nhân của chất lượng?
- Các định lý của @sec:rgl-recovery giả định có một $\beta^*$ thưa thật. Đó có phải là một niềm tin hợp lý về hóa học của rượu vang không?
