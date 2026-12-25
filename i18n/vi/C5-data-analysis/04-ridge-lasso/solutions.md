---
title: "Lời giải"
source: content/C5-data-analysis/04-ridge-lasso/solutions.md
source_hash: "71629b06"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rgl-opening
1. Sau khi quy tâm, mỗi cột của $X$ và vectơ $y$ đều có trung bình 0. Với một cột hằng, các phương trình chuẩn cho hệ số chặn $\bar y - \bar x^{\mathsf T} b$, trong đó $\bar x$ là vectơ các trung bình cột. Cả hai trung bình đều bằng 0, nên hệ số chặn bằng 0. Phép khớp không cần cột hằng, và khi dự đoán ta cộng lại $\bar y$.
2. Không. Cột tính bằng miligam bằng 1000 lần cột tính bằng gam, và thang đo $s_j$ của nó cũng vậy. Cột đã chuẩn hóa không đổi, nên hệ số của nó cũng không đổi.
3. Phép khớp là một quy tắc cố định cho các mẫu rượu vang mới, và nó không được dùng dữ liệu kiểm tra. Một tập kiểm tra với các trung bình và thang đo riêng của nó sẽ làm thay đổi quy tắc, còn một mẫu rượu vang mới đơn lẻ thì hoàn toàn không có thang đo.
:::

::: answer chk:rgl-ridge
1. Khi đó $H_\lambda = X (nI + \lambda I)^{-1} X^{\mathsf T} = X X^{\mathsf T} / (n + \lambda)$, và $\operatorname{df}(\lambda) = \operatorname{tr}(X^{\mathsf T} X)/(n + \lambda) = pn/(n + \lambda)$.
2. Hướng chính cuối cùng, ứng với giá trị kỳ dị nhỏ nhất. Thừa số của nó là 0.243.
3. Trọng số là $\lambda = \sigma^2/\tau^2$, nên nó tăng gấp đôi. Nhiễu nhiều hơn nghĩa là dữ liệu đáng tin ít hơn so với tiên nghiệm.
:::

::: answer chk:rgl-lasso
1. Kết quả là $(2, 0, 0)$.
2. Nó bằng 0. Theo @eq:rgl-kkt, một hệ số khác không cần $x_j^{\mathsf T} r / n = \pm 0.1$.
3. Tổng bình phương tăng theo $n$, nhưng số hạng phạt thì không. Nếu không có thừa số $1/n$, cùng một $\lambda$ cho số hạng phạt yếu hơn khi có nhiều hàng hơn. Có thừa số này, số hạng thứ nhất là một trung bình, và $\lambda$ có cùng một ý nghĩa với mọi $n$.
:::

::: answer chk:rgl-coordinate
1. Ở đây $a_j = 1$ và $r = y$, nên bước cập nhật là $S_{0.1}(0.3) = 0.2$.
2. Bước cập nhật cần phần dư $r_j = r + x_j b_j$ không có cột $j$. Khi đó $x_j^{\mathsf T} r_j / n = x_j^{\mathsf T} r / n + a_j b_j$.
3. Trên một lưới mịn, các nghiệm tại những trọng số liền kề nằm gần nhau, nên điểm khởi động ấm gần nghiệm mới và chỉ cần ít lượt quét. Trên một lưới thô, điểm khởi đầu ở xa hơn.
:::

::: answer chk:rgl-path
1. Ở đây $x_j^{\mathsf T} y / n$ là hiệp phương sai của phép đo $j$ với chất lượng, với số chia $n$. Cột này có thang đo 1, nên đại lượng này là tương quan nhân với thang đo của $y$. Vậy $\lambda_{\max}$ là thang đo của $y$ nhân với tương quan lớn nhất theo giá trị tuyệt đối.
2. Cho $x_1 = x_2$, và cho $c$ là điểm cực tiểu của lasso với một cột duy nhất $x_1$. Khi đó $(c, 0)$ và $(0, c)$ cho cùng một phép khớp và cùng một chuẩn 1, và cả hai đều là điểm cực tiểu. Mỗi $(tc, (1-t)c)$ với $0 \le t \le 1$ cũng vậy.
3. Bảy: nồng độ cồn, độ axit bay hơi, sulphat, lưu huỳnh đioxit toàn phần, clorua, độ axit cố định và pH. Độ axit cố định đi vào tại 0.0624 và rời đi tại 0.0418, nên nó có mặt tại 0.05.
:::

::: answer chk:rgl-choose
1. Các sai số kiểm tra dọc theo đường đi là những giá trị ước lượng có nhiễu, và ta lấy giá trị nhỏ nhất trong rất nhiều giá trị như vậy. Giá trị nhỏ nhất của chúng có xu hướng nằm dưới sai số thật của phép khớp được chọn. Tập kiểm tra cũng đã chọn trọng số, nên nó không còn độc lập với phép khớp nữa.
2. Không. Mức cải thiện vào khoảng 0.6 sai số chuẩn, và một mức cải thiện cỡ đó thường đến từ nhiễu của tập kiểm tra.
3. Phép khớp là $\hat y = (\mathbf{1}\mathbf{1}^{\mathsf T}/n) y$, và vết của $\mathbf{1}\mathbf{1}^{\mathsf T}/n$ bằng 1. Trong chương này $y$ đã được quy tâm, trung bình không được tính, và phép khớp này có 0 bậc tự do ngoài trung bình.
:::

::: answer chk:rgl-recovery
1. Cận bằng 0, nên $X\hat\beta_\lambda = 0$. Thật vậy $y = \varepsilon$, và điều kiện về $\lambda$ cho $\lambda \ge 2\lambda_{\max}$. Theo @prop:rgl-lambda-max, lasso trả về 0.
2. Khi đó $X_S^{\mathsf T} x_j = 0$ với mỗi $j \notin S$, nên mỗi vectơ trong định nghĩa bằng 0. Chuẩn 1 của nó là $0 = 1 - 1$.
3. $2 \cdot 10 \cdot \ln 190 \approx 105$ hàng.
:::

## Bài tập

::: solution exr:rgl-one-variable
Với một cột, @eq:rgl-ridge là $(x^{\mathsf T} x + \lambda) b = x^{\mathsf T} y$. Hệ số bình phương tối thiểu là $x^{\mathsf T} y / x^{\mathsf T} x$, nên $\hat\beta_\lambda$ bằng hệ số này nhân với $x^{\mathsf T} x / (x^{\mathsf T} x + \lambda)$. Giá trị kỳ dị duy nhất là $d = \lVert x \rVert$, và @eq:rgl-df cho $\operatorname{df}(\lambda) = d^2/(d^2 + \lambda)$, cũng chính thừa số đó. Nó bằng $\frac12$ khi $\lambda = x^{\mathsf T} x$.
:::

::: solution exr:rgl-soft-numbers
Theo @thm:rgl-orthonormal, lasso cho $S_1(z) = (2, 0, 0.2)$. Hồi quy ridge cho $nz/(n + n) = z/2 = (1.5, -0.25, 0.6)$. Ngưỡng cứng tại 1 giữ các phần tử có $\lvert z_j \rvert > 1$ và cho $(3, 0, 1.2)$. Các chuẩn 1 là 2.2, 2.35 và 4.2, nên lasso có chuẩn nhỏ nhất. Hồi quy ridge giữ cả ba phần tử, còn ngưỡng cứng giữ nguyên vẹn các phần tử lớn.
:::

::: solution exr:rgl-augmented
Cho $\tilde X$ và $\tilde y$ là ma trận và vectơ đã xếp chồng. Khi đó $\tilde X^{\mathsf T} \tilde X = X^{\mathsf T} X + \lambda I$ và $\tilde X^{\mathsf T} \tilde y = X^{\mathsf T} y$, nên các phương trình chuẩn của $\tilde X$ chính là @eq:rgl-ridge. Nếu $\tilde X v = 0$, thì $p$ hàng cuối cho $\sqrt{\lambda} v = 0$, nên $v = 0$. Vì vậy mọi bộ giải bình phương tối thiểu đều tính được hồi quy ridge.
:::

::: solution exr:rgl-equal-columns
Phép khớp chỉ phụ thuộc vào $s = b_1 + b_2$. Với $s$ cố định, $b_1^2 + b_2^2$ nhỏ nhất tại $b_1 = b_2 = s/2$, nơi nó bằng $s^2/2$. Vậy $s$ cực tiểu hóa $\lVert y - xs \rVert^2 + \frac{\lambda}{2} s^2$, và điều này cho $s = x^{\mathsf T} y / (x^{\mathsf T} x + \lambda/2)$. Hồi quy ridge chia đều hệ số cho hai cột. Lasso có cùng phép khớp, nhưng mọi cách chia $s$ thành hai phần cùng dấu đều là điểm cực tiểu, nên nó không có lý do gì để giữ cả hai cột.
:::

::: solution exr:rgl-lambda-max
Hai cột trực giao, và mỗi cột có bình phương độ dài bằng 4, nên $X^{\mathsf T} X / n = I$. Ngoài ra $X^{\mathsf T} y / n = (8, 4)/4 = (2, 1)$, nên $\lambda_{\max} = 2$. Theo @thm:rgl-orthonormal, lasso tại $\frac12$ là $(S_{1/2}(2), S_{1/2}(1)) = (1.5, 0.5)$. Phần dư là $r = y - 1.5 x_1 - 0.5 x_2 = (1, 0, 0, -1)$. Khi đó $x_1^{\mathsf T} r / 4 = \frac12$ và $x_2^{\mathsf T} r / 4 = \frac12$, đúng bằng $\lambda$ nhân với dấu của hai hệ số dương, như @eq:rgl-kkt đòi hỏi.
:::

::: solution exr:rgl-wine-df
Hàm $\operatorname{df}$ giảm từ 11 xuống 0, nên phép chia đôi trên $\log \lambda$ tìm được một trọng số duy nhất. Đó là $\lambda \approx 997$, và sai số kiểm tra của nó là 0.447. Năm phép đo đầu tiên trên đường đi của lasso là nồng độ cồn, độ axit bay hơi, sulphat, lưu huỳnh đioxit toàn phần và clorua. Bình phương tối thiểu trên năm phép đo này có sai số kiểm tra 0.435. Vậy năm phép đo được chọn dự đoán tốt hơn hồi quy ridge với năm bậc tự do trải ra trên cả mười một phép đo. Tại $\lambda = 997$, hồi quy ridge cũng co mạnh các hệ số của những phép đo mạnh.
:::

::: solution exr:rgl-df-derivative
Cho $X^{\mathsf T} X = W M W^{\mathsf T}$ với $W$ trực giao và $M = \operatorname{diag}(\mu_1, \dots, \mu_p)$. Vết bất biến qua các phép hoán vị vòng, nên $\operatorname{tr} H_\lambda = \operatorname{tr}\big( (X^{\mathsf T} X + \lambda I)^{-1} X^{\mathsf T} X \big)$. Ma trận trong vết là $W (M + \lambda I)^{-1} M W^{\mathsf T}$, và vết của nó là $\sum_j \mu_j / (\mu_j + \lambda)$. Đây là @eq:rgl-df với $\mu_j = d_j^2$. Mỗi số hạng có đạo hàm $-\mu_j/(\mu_j + \lambda)^2$, và đạo hàm cấp hai $2\mu_j/(\mu_j + \lambda)^3 \ge 0$. Vậy $\operatorname{df}$ giảm và lồi.
:::

::: solution exr:rgl-posterior-cov
Ở đây $V$ trực giao, và $X^{\mathsf T} X + \lambda I = V (D^2 + \lambda I) V^{\mathsf T}$. Vậy hiệp phương sai hậu nghiệm là $\sigma^2 \sum_j v_j v_j^{\mathsf T} / (d_j^2 + \lambda)$. Với một vectơ đơn vị $w$, phương sai hậu nghiệm của $w^{\mathsf T} \beta$ là $\sigma^2 \sum_j (v_j^{\mathsf T} w)^2 / (d_j^2 + \lambda)$. Mỗi số hạng không quá $\sigma^2 (v_j^{\mathsf T} w)^2 / d_j^2$, và có một $v_j^{\mathsf T} w$ khác 0, nên tổng nhỏ hơn $\sigma^2 w^{\mathsf T} (X^{\mathsf T} X)^{-1} w$. Khi $\tau \to \infty$, $\lambda = \sigma^2/\tau^2 \to 0$, và trung bình $\hat\beta_\lambda = \sum_j d_j (u_j^{\mathsf T} y) v_j / (d_j^2 + \lambda)$ dần tới giá trị ước lượng bình phương tối thiểu $\sum_j (u_j^{\mathsf T} y) v_j / d_j$.
:::

::: solution exr:rgl-prior-lasso
Lôgarit của mật độ hậu nghiệm, sai khác một hằng số, là
$$ -\frac{1}{2\sigma^2} \lVert y - Xb \rVert^2 - \frac{1}{\tau} \lVert b \rVert_1 = -\frac{n}{\sigma^2} \Big( \frac{1}{2n} \lVert y - Xb \rVert^2 + \frac{\sigma^2}{n\tau} \lVert b \rVert_1 \Big) . $$
Mốt cực đại hóa biểu thức này, nên nó cực tiểu hóa @eq:rgl-lasso với $\lambda = \sigma^2/(n\tau)$. Trong mô hình có một hệ số, mốt là $S_\lambda(y)$ với $\lambda = \sigma^2/\tau$, và nó bằng 0 khi $\lvert y \rvert \le \sigma^2/\tau$. Mật độ hậu nghiệm $\pi(b)$ dương khắp nơi. Với $y > 0$ và $b > 0$, $\pi(b)/\pi(-b) = e^{2yb/\sigma^2} > 1$. Vậy khối lượng xác suất ở phía dương lấn át khối lượng ở phía âm, và trung bình là dương. Trường hợp $y < 0$ là ảnh đối xứng. Trung bình lấy trung bình trên toàn bộ phân phối hậu nghiệm và không có lý do gì để bằng đúng 0.
:::

::: solution exr:rgl-orthonormal-net
Với $X^{\mathsf T} X = nI$, số hạng thứ nhất là $\frac{1}{2n}\lVert y \rVert^2 - z^{\mathsf T} b + \frac12 \lVert b \rVert^2$. Vậy lưới đàn hồi là một hằng số cộng với một tổng theo $j$ của
$$ \frac{1 + \lambda(1 - \alpha)}{2} b_j^2 - z_j b_j + \lambda\alpha \lvert b_j \rvert . $$
Chia cho $1 + \lambda(1 - \alpha)$. Khi đó mỗi số hạng là @eq:prox-soft với ngưỡng $\lambda\alpha / (1 + \lambda(1 - \alpha))$ tại điểm $z_j / (1 + \lambda(1 - \alpha))$. Kết quả là công thức cần tìm. Một hệ số bằng 0 đúng khi $\lvert z_j \rvert \le \lambda\alpha$, như với lasso có trọng số $\lambda\alpha$. Các hệ số còn lại được lấy ngưỡng mềm rồi chia cho $1 + \lambda(1 - \alpha)$, như trong hồi quy ridge.
:::

::: solution exr:rgl-elastic-update
Cố định mọi hệ số trừ $b_j$. Như trong chứng minh của @prop:rgl-coordinate-update, hàm mục tiêu theo $b_j$, sai khác một hằng số, là
$$ \frac{1}{2} \Big( \frac{\lVert x_j \rVert^2}{n} + \lambda(1 - \alpha) \Big) b_j^2 - \frac{x_j^{\mathsf T} r_j}{n} b_j + \lambda\alpha \lvert b_j \rvert . $$
Lời giải của @exr:rgl-orthonormal-net với một tọa độ cho công thức cần tìm. Với hai cột bằng nhau $x_j = x_k$, hoán đổi $b_j$ và $b_k$ trong một điểm cực tiểu $\hat b$. Phép khớp và cả hai số hạng phạt không đổi, nên kết quả cũng là một điểm cực tiểu. Với $\alpha < 1$, hàm mục tiêu lồi ngặt, vì số hạng $\lambda(1 - \alpha) \lVert b \rVert^2/2$ lồi ngặt. Vậy điểm cực tiểu là duy nhất, và $\hat b_j = \hat b_k$.
:::

::: solution exr:rgl-wine-raw
Theo đơn vị gốc, $\lambda_{\max} = 4.896$, do lưu huỳnh đioxit toàn phần quyết định. Bốn phép đo đầu tiên đi vào là lưu huỳnh đioxit toàn phần, nồng độ cồn, lưu huỳnh đioxit tự do và độ axit cố định. Trong @fig:rgl-lasso-path chúng là nồng độ cồn, độ axit bay hơi, sulphat và lưu huỳnh đioxit toàn phần. Một cột gốc bằng $s_j$ nhân với cột đã chuẩn hóa, nên hiệp phương sai của nó với $y$ lớn gấp $s_j$ lần. Thang đo của hai loại lưu huỳnh đioxit vào khoảng 34 và 10 mg mỗi lít, còn của độ axit bay hơi là 0.18 g mỗi lít. Vậy số hạng phạt rẻ đối với các cột có thang đo lớn. Đây là @pit:ols-ridge-scale cho chuẩn 1: việc chọn đơn vị quyết định lasso giữ lại những phép đo nào.
:::

::: solution exr:rgl-wine-seed
Với hạt giống 5, tập kiểm tra thay đổi, và các trung bình cùng thang đo trên tập huấn luyện cũng vậy. Lasso có sai số kiểm tra nhỏ nhất 0.435 tại $\lambda \approx 0.0062$. Nó giữ mười phép đo, tất cả trừ khối lượng riêng. Hồi quy ridge có sai số kiểm tra nhỏ nhất 0.430 tại $\lambda = 10^{2.45} \approx 282$. Bình phương tối thiểu có 0.437, và dự đoán bằng trung bình có 0.617. Bốn phép đo đầu tiên trên đường đi của lasso là nồng độ cồn, độ axit bay hơi, sulphat và lưu huỳnh đioxit toàn phần, như trước. Đường đi ổn định ở đoạn đầu, nhưng trọng số được chọn và số phép đo được giữ thì không.
:::

::: solution exr:rgl-wine-path
Phương thức `Path` của `examples/C5/shrink/cd.go` làm việc này với dung sai $10^{-12}$. Các hệ số rời khỏi 0 theo thứ tự các điểm gãy của @sec:rgl-path: nồng độ cồn, độ axit bay hơi, sulphat, lưu huỳnh đioxit toàn phần, clorua, độ axit cố định và pH, rồi đến lưu huỳnh đioxit tự do, axit citric, đường dư và khối lượng riêng. Độ axit cố định trở về 0 gần 0.042 và rời khỏi 0 lần nữa gần 0.0068. Các sai số kiểm tra là đường cong lasso của @fig:rgl-test-error, với giá trị nhỏ nhất 0.432 tại 0.0298. Toàn bộ đường đi tốn 4938 lượt quét. Các trọng số đầu tiên cần 1 hoặc 2 lượt quét, và con số này tăng lên khi có thêm cột đi vào. 19 trọng số cuối, sau khi khối lượng riêng đi vào, cần khoảng 140 lượt mỗi trọng số. Khối lượng riêng có hệ số phóng đại phương sai lớn, và hạ theo tọa độ chậm dọc theo các cột tương quan với nhau.
:::

::: solution exr:rgl-lean
Ma trận Gram nửa xác định dương theo `Matrix.posSemidef_conjTranspose_mul_self`, như trong @exr:dmx-lean. Ma trận $tI$ xác định dương khi $t > 0$, theo `Matrix.PosDef.one.smul`. Tổng của một ma trận nửa xác định dương và một ma trận xác định dương là xác định dương. Chứng minh đã chạy qua với Mathlib của cuốn sổ tay.

```lean
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Algebra.Order.Star.Real

open Matrix

example {n p : ℕ} (X : Matrix (Fin n) (Fin p) ℝ) {t : ℝ} (ht : 0 < t) :
    (Xᵀ * X + t • (1 : Matrix (Fin p) (Fin p) ℝ)).PosDef := by
  have h : (Xᵀ * X).PosSemidef := by
    simpa using Matrix.posSemidef_conjTranspose_mul_self X
  exact Matrix.PosDef.posSemidef_add h (Matrix.PosDef.one.smul ht)
```
:::

::: solution exr:rgl-kkt-direct
Cho $r = y - X\hat b$ và $c_j = x_j^{\mathsf T} r / n$. Khi đó
$$ F(\hat b + t e_j) - F(\hat b) = -t c_j + \frac{t^2}{2n} \lVert x_j \rVert^2 + \lambda \big( \lvert \hat b_j + t \rvert - \lvert \hat b_j \rvert \big) . $$
Cho $\hat b$ là điểm cực tiểu. Nếu $\hat b_j \ne 0$, thì với $t$ nhỏ số hạng cuối là $\lambda t \operatorname{sign} \hat b_j$. Chia cho $t > 0$ và cho $t < 0$, rồi cho $t \to 0$: ta được $c_j \le \lambda \operatorname{sign} \hat b_j$ và $c_j \ge \lambda \operatorname{sign} \hat b_j$. Nếu $\hat b_j = 0$, số hạng cuối là $\lambda \lvert t \rvert$, và các giới hạn như trên cho $c_j \le \lambda$ và $c_j \ge -\lambda$.

Với chiều ngược lại, cho $g = c/\lambda$. Theo @eq:rgl-kkt, $\lvert g_j \rvert \le 1$ với mỗi $j$ và $g^{\mathsf T} \hat b = \lVert \hat b \rVert_1$. Vậy $g^{\mathsf T} b \le \lVert b \rVert_1$ với mọi $b$. Khai triển bình phương:
$$ F(b) - F(\hat b) = \frac{1}{2n} \lVert X(b - \hat b) \rVert^2 - \lambda g^{\mathsf T} (b - \hat b) + \lambda \big( \lVert b \rVert_1 - \lVert \hat b \rVert_1 \big) . $$
Hai số hạng cuối cộng lại thành $\lambda( \lVert b \rVert_1 - g^{\mathsf T} b ) \ge 0$. Điều này cho bất đẳng thức, và $\hat b$ là điểm cực tiểu.
:::

::: solution exr:rgl-unique
Theo @prop:rgl-fit-unique, mọi điểm cực tiểu có cùng một phép khớp, nên có cùng phần dư $r$ và cùng tập $E$. Theo @eq:rgl-kkt, một hệ số khác không có $\lvert x_j^{\mathsf T} r \rvert / n = \lambda$, nên mọi điểm cực tiểu đều bằng 0 bên ngoài $E$. Khi đó hai điểm cực tiểu $b$ và $b'$ thỏa $X_E b_E = X_E b'_E$, và các cột độc lập cho $b_E = b'_E$. Trên $E$, @eq:rgl-kkt có dạng $X_E^{\mathsf T} (y - X_E b_E) = n\lambda s$ với $s_j = x_j^{\mathsf T} r / (n\lambda)$, và giải ra ta được @eq:rgl-piece với $A = E$. Một số phần tử của $b_E$ có thể bằng 0. Với ví dụ, cho $x_1 = x_2 = x$ với $\lVert x \rVert^2 = n$, và $y = x$. Với $0 < \lambda < 1$, $E = \{1, 2\}$, và mọi $(t, 1 - \lambda - t)$ với $0 \le t \le 1 - \lambda$ đều là điểm cực tiểu.
:::

::: solution exr:rgl-path-two
Hệ số thứ nhất đi vào tại $\lambda_1 = c_1$, và trên khúc thứ nhất $b = (c_1 - \lambda, 0)$. Hiệp phương sai của cột thứ hai với phần dư là $c_2 - \rho(c_1 - \lambda)$. Nó đạt $+\lambda$ tại $\lambda_2 = (c_2 - \rho c_1)/(1 - \rho)$, giá trị này nằm trong $(0, c_1)$ khi $c_2 > \rho c_1$. Nó đạt $-\lambda$ tại $\lambda_2 = (\rho c_1 - c_2)/(1 + \rho)$, giá trị này dương khi $c_2 < \rho c_1$. Với $c_2 = \rho c_1$, hệ số thứ hai giữ giá trị 0 cho đến tận $\lambda = 0$. Dưới $\lambda_2$, @eq:rgl-piece với các dấu $(1, s_2)$ cho
$$ b_1 = \frac{c_1 - \rho c_2 - \lambda(1 - \rho s_2)}{1 - \rho^2} , \qquad b_2 = \frac{c_2 - \rho c_1 - \lambda(s_2 - \rho)}{1 - \rho^2} . $$
Tại $\lambda_2$ công thức này cho $b_2 = 0$, và $b_2$ có dấu $s_2$ dưới $\lambda_2$. Có thể kiểm tra rằng $b_1 > 0$ trên $[0, \lambda_2]$, nên không còn điểm gãy nào nữa. Khi $c_2 < \rho c_1$, cột thứ nhất đã giải thích nhiều hơn hiệp phương sai $c_2$, và hệ số thứ hai hiệu chỉnh điều đó bằng một dấu âm.
:::

::: solution exr:rgl-fast-rate
Viết $\Delta = \hat\beta_\lambda - \beta^*$. Trên $S$, $\lvert \hat\beta_j \rvert \ge \lvert \beta^*_j \rvert - \lvert \Delta_j \rvert$, và ngoài $S$, $\hat\beta_j = \Delta_j$. Điều này cho bất đẳng thức của bài tập. Theo bất đẳng thức Hölder và điều kiện về $\lambda$, @eq:rgl-basic cho
$$ \frac{1}{2n} \lVert X\Delta \rVert^2 \le \frac{\lambda}{2} \lVert \Delta \rVert_1 + \lambda \Big( \sum_{j \in S} \lvert \Delta_j \rvert - \sum_{j \notin S} \lvert \Delta_j \rvert \Big) = \frac{3\lambda}{2} \sum_{j \in S} \lvert \Delta_j \rvert - \frac{\lambda}{2} \sum_{j \notin S} \lvert \Delta_j \rvert . $$
Vế trái ít nhất bằng 0, nên $\Delta$ nằm trong nón. Bỏ số hạng cuối, rồi dùng $\sum_{j \in S} \lvert \Delta_j \rvert \le \sqrt{k} \lVert \Delta \rVert$ và điều kiện:
$$ \kappa \lVert \Delta \rVert^2 \le \frac{1}{n} \lVert X\Delta \rVert^2 \le 3\lambda\sqrt{k} \lVert \Delta \rVert . $$
Vậy $\lVert \Delta \rVert \le 3\sqrt{k}\lambda/\kappa$, và khi đó $\frac1n \lVert X\Delta \rVert^2 \le 3\lambda\sqrt{k} \cdot 3\sqrt{k}\lambda/\kappa = 9k\lambda^2/\kappa$.
:::

::: solution exr:rgl-tibshirani
1. Cho $\hat b$ là điểm cực tiểu của @eq:rgl-lasso, và cho $t = \lVert \hat b \rVert_1$. Với mỗi $b$ có $\lVert b \rVert_1 \le t$, $F(b) \ge F(\hat b)$ cho $\frac{1}{2n}\lVert y - Xb \rVert^2 \ge \frac{1}{2n}\lVert y - X\hat b \rVert^2 + \lambda(t - \lVert b \rVert_1) \ge \frac{1}{2n}\lVert y - X\hat b \rVert^2$. Vậy $\hat b$ giải bài toán có ràng buộc. Mọi nghiệm $b'$ của bài toán có ràng buộc cũng là điểm cực tiểu của @eq:rgl-lasso: $\lVert y - Xb' \rVert^2 \le \lVert y - X\hat b \rVert^2$ và $\lVert b' \rVert_1 \le t$ cho $F(b') \le F(\hat b)$. Vậy hai bài toán có cùng tập nghiệm. Ngược lại, cho $0 < t$ nhỏ hơn chuẩn 1 nhỏ nhất của một nghiệm bình phương tối thiểu, và cho $\hat b$ giải bài toán có ràng buộc. Ràng buộc là lồi và có một điểm trong, nên điều kiện KKT cho một nhân tử $\lambda \ge 0$ sao cho $\hat b$ cực tiểu hóa $\frac{1}{2n}\lVert y - Xb \rVert^2 + \lambda \lVert b \rVert_1$. Nếu $\lambda = 0$, thì $\hat b$ sẽ là một nghiệm bình phương tối thiểu với $\lVert \hat b \rVert_1 \le t$, điều này không thể xảy ra. Vậy $\lambda > 0$, và điều kiện bù yếu cho $\lVert \hat b \rVert_1 = t$. Khi đó nửa đầu với $\lambda$ này cho thấy hai bài toán có cùng tập nghiệm.
2. Với mỗi $s$, $s^{\mathsf T} b \le \lVert b \rVert_1$, với dấu bằng khi $s_j = \operatorname{sign} b_j$. Vậy $\lVert b \rVert_1 = \max_s s^{\mathsf T} b$. Bài toán cực tiểu hóa một hàm bậc hai lồi dưới $2^p$ ràng buộc tuyến tính.
3. Theo @thm:rgl-orthonormal, $\lVert \hat\beta_\lambda \rVert_1 = \sum_j (\lvert z_j \rvert - \lambda)_+$. Hàm này liên tục và tuyến tính từng khúc theo $\lambda$, và nó giảm ngặt cho đến khi chạm 0. Cho trước $t$, sắp xếp $\lvert z_{(1)} \rvert \ge \dots \ge \lvert z_{(p)} \rvert$, đặt $z_{(p+1)} = 0$, và lấy $m$ nhỏ nhất với $\sum_{i \le m} (\lvert z_{(i)} \rvert - \lvert z_{(m+1)} \rvert) \ge t$. Khi đó $\lambda = \big( \sum_{i \le m} \lvert z_{(i)} \rvert - t \big)/m$.
:::

::: solution exr:rgl-lars
1. Cho $c = X^{\mathsf T} (y - Xb)/n$. Một bước $b_A \leftarrow b_A + \gamma d_A$ làm $c_A$ thay đổi một lượng $-\gamma X_A^{\mathsf T} X_A d_A / n = -\gamma s$. Mỗi $c_j$ hoạt động có dấu $s_j$ và độ lớn $C$, nên mỗi độ lớn trở thành $C - \gamma$.
2. Một hiệp phương sai không hoạt động trở thành $c_k - \gamma a_k$, và biến tương ứng đi vào khi độ lớn của nó bằng $C - \gamma$. Phương trình $c_k - \gamma a_k = C - \gamma$ cho $\gamma = (C - c_k)/(1 - a_k)$, và $c_k - \gamma a_k = -(C - \gamma)$ cho $\gamma = (C + c_k)/(1 + a_k)$. Biến đi vào tại giá trị dương đầu tiên trong các giá trị này.
3. Nếu không có dòng 9, một hệ số hoạt động có thể đi qua 0 trên một khúc trong khi hiệp phương sai của nó vẫn giữ dấu $s_j$. Sau điểm đó $b_j$ có dấu $-s_j$, và $c_j = \lambda s_j$ không phải là $\lambda \operatorname{sign} b_j$, nên @eq:rgl-kkt không thỏa. Trước lần đi qua đầu tiên như vậy, đường đi LARS thỏa @eq:rgl-kkt tại mọi $\lambda$, nên nó là một nghiệm lasso. Ở những nơi điểm cực tiểu của lasso là duy nhất, hai đường đi trùng nhau.
:::
