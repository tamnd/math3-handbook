---
title: "Bài tập"
source: content/C5-data-analysis/05-classification/exercises.md
source_hash: "d458d121"
translator: agent
reviewed_by: ""
---

::: exercise exr:clf-bayes-1d {level=1}
Lớp 0 có phân phối chuẩn với trung bình $a$ và lớp 1 có phân phối chuẩn với trung bình $b > a$, cả hai có phương sai $s^2$, và các tiên nghiệm bằng nhau. Hãy tìm bộ phân loại Bayes và chứng minh rằng $R^* = \Phi(-(b - a) / (2 s))$.
:::

::: exercise exr:clf-logit {level=1}
Hãy tìm logit $\log (p / (1 - p))$ của $p = 0.1$, $0.5$ và $0.99$. Chứng minh rằng logit là hàm ngược của hàm logistic $\sigma$, và rằng $\sigma(-t) = 1 - \sigma(t)$.
:::

::: exercise exr:clf-sens-spec {level=1}
Từ ma trận nhầm lẫn của @sec:clf-opening, hãy tìm độ nhạy, độ đặc hiệu và tỉ lệ sai của quy tắc ngưỡng. Một bệnh nhân có khối u lành tính sẽ quan tâm nhất đến con số nào?
:::

::: exercise exr:clf-penguins-two {level=1 compute=true}
Hãy giữ lại các con chim cánh cụt Adelie và Chinstrap cùng chiều dài mỏ và độ sâu mỏ của chúng. Khớp LDA và mô hình logistic, vẽ cả hai biên lên trên các điểm, và đếm số lỗi huấn luyện của mỗi phương pháp.
:::

::: exercise exr:clf-cost-matrix {level=2}
Cho việc gọi một điểm của lớp $k$ là lớp $l$ tốn $C_{kl} \ge 0$, với $C_{kk} = 0$. Hãy chứng minh rằng chi phí kỳ vọng nhỏ nhất đạt được khi gọi $x$ là một lớp $l$ làm cực tiểu $\sum_k C_{kl} \, p_k(x)$. Chứng minh rằng điều này cho @prop:clf-cost-threshold khi $K = 2$.
:::

::: exercise exr:clf-concave {level=2}
Hãy chứng minh chiều ngược lại trong @prop:clf-concave: nếu $X$ không có hạng cột đầy đủ thì $\ell$ không lõm ngặt. Khi đó các điểm cực đại trông như thế nào, nếu có?
:::

::: exercise exr:clf-softmax-hessian {level=2}
Hãy chứng minh @prop:clf-softmax-hessian. Để có tính nửa xác định, hãy chứng minh rằng với một điểm, ma trận $\operatorname{diag}(p) - p p^T$ là ma trận hiệp phương sai của một vectơ đơn vị ngẫu nhiên $e_Y$ với $P(Y = k) = p_k$.
:::

::: exercise exr:clf-first-step-midpoint {level=2}
Trong @prop:clf-first-step, cho hai lớp có cỡ bằng nhau, $n_0 = n_1$. Hãy chứng minh rằng quy tắc của bước IRLS đầu tiên từ $\beta = 0$ gọi $x$ là lớp 1 khi và chỉ khi LDA cũng vậy.
:::

::: exercise exr:clf-auc-small {level=2}
Năm điểm dương có các điểm số 0.9, 0.8, 0.6, 0.6, 0.3 và bốn điểm âm có 0.7, 0.6, 0.2, 0.1. Hãy vẽ đường cong ROC, và tìm AUC bằng cả @alg:clf-roc lẫn cách đếm các cặp.
:::

::: exercise exr:clf-digits-k {level=2 compute=true}
Trên các chữ số với cách chia của @sec:clf-irls, hãy tìm số lỗi kiểm tra của k-NN với $k = 1, \dots, 15$. Sau đó chuẩn hóa mỗi điểm ảnh bằng các trung bình và độ lệch chuẩn huấn luyện, bỏ qua các điểm ảnh không đổi, và làm lại. Vì sao chuẩn hóa không giúp ích ở đây?
:::

::: exercise exr:clf-ridge-path {level=2 compute=true}
Hãy khớp mô hình logistic có phạt @eq:clf-ridge trên cả 30 số đo của các khối u huấn luyện với $\lambda = 10^{-3}, 10^{-2}, \dots, 10^{2}$. Vẽ $|\beta|$, số bước IRLS và số lỗi kiểm tra theo $\lambda$.
:::

::: exercise exr:clf-lean-sigmoid {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng hàm logistic thỏa mãn $\sigma(-x) = 1 - \sigma(x)$. Mathlib định nghĩa `Real.sigmoid x = (1 + exp (-x))⁻¹`.

```lean
import Mathlib.Analysis.SpecialFunctions.Sigmoid

theorem clf_sigmoid_neg (x : ℝ) : Real.sigmoid (-x) = 1 - Real.sigmoid x := by
  sorry
```
:::

::: lean exr:clf-lean-sigmoid
:::

::: exercise exr:clf-tumour-four {level=2 compute=true}
Với 10 số đo trung bình và cách chia của @sec:clf-opening, hãy tính số lỗi kiểm tra của LDA, QDA, mô hình logistic và 5-NN. Sau đó làm lại với cả 30 số đo, với mô hình logistic được phạt bởi $\lambda = 1$.
:::

::: exercise exr:clf-excess-risk {level=3}
Với hai lớp, hãy chứng minh rằng mọi bộ phân loại $g$ có $R(g) - R^* = E\big[ |2 p(X) - 1| \, \mathbf{1}\{g(X) \ne g^*(X)\} \big]$. Suy ra rằng nếu $\hat p$ ước lượng $p$ và $g$ gọi lớp 1 khi $\hat p > 1/2$ thì $R(g) - R^* \le 2 E |\hat p(X) - p(X)|$.
:::

::: exercise exr:clf-fisher-nearest-mean {level=3}
Hãy co giãn các hướng của @thm:clf-fisher để $w_j^T S_W w_j = 1$. Chứng minh rằng $S_W^{-1} = \sum_j w_j w_j^T$, và rằng $w_j^T \hat\mu_k$ như nhau với mọi $k$ khi $\lambda_j = 0$. Suy ra rằng LDA với các tiên nghiệm bằng nhau gọi $x$ là lớp có trung bình gần nhất trong $K - 1$ tọa độ biệt thức đầu tiên.
:::

::: exercise exr:clf-separation-limits {level=3}
Bốn điểm trên một đường thẳng, với một hệ số chặn, là $x = -1$ và $x = 0$ thuộc lớp 0, và $x = 0$ và $x = 1$ thuộc lớp 1. Hãy chứng minh rằng sự tách là gần hoàn toàn, và rằng $\sup \ell = -2 \log 2$ không đạt được. Khi tách hoàn toàn, chứng minh rằng $\sup \ell = 0$.
:::

::: exercise exr:clf-auc-ranks {level=3}
Hãy xếp hạng cả $n$ điểm số từ nhỏ nhất đến lớn nhất, cho các điểm số bằng nhau hạng trung bình của chúng, và cho $S_1$ là tổng các hạng của các điểm dương. Chứng minh rằng AUC bằng $\big( S_1 - n_1 (n_1 + 1) / 2 \big) / (n_0 n_1)$.
:::

::: exercise exr:clf-cover-hart {level=4 source=cover1967}
Hãy giả sử giới hạn $R_{\mathrm{NN}} = E[2 p(X)(1 - p(X))]$ của @prop:clf-cover-hart. Chứng minh các cận $R^* \le R_{\mathrm{NN}} \le 2 R^* (1 - R^*)$ bằng bất đẳng thức Jensen. Với $K$ lớp, giới hạn là $E[1 - \sum_k p_k(X)^2]$; chứng minh $R_{\mathrm{NN}} \le R^* (2 - K R^* / (K - 1))$.
:::

::: exercise exr:clf-albert-anderson {level=4 source=albert1984}
Hãy bỏ điều kiện về hạng của @thm:clf-logistic-existence. Chứng minh rằng $\ell$ có một điểm cực đại khi và chỉ khi không có $b$ nào với $X b \ne 0$ tách các lớp, và rằng khi đó các điểm cực đại tạo thành một tập $\hat\beta + \ker X$.
:::

## Cùng trao đổi

- Một bộ phân loại khối u mắc 9 lỗi trên 169. Bạn có muốn biết nó mắc loại lỗi nào trước khi tin nó không?
- Mô hình logistic cho một xác suất. Một bác sĩ nên giải thích xác suất ác tính 0.3 cho bệnh nhân như thế nào?
- Các khối u đến từ một bệnh viện vào những năm 1990. Điều gì có thể thay đổi nếu bộ phân loại được dùng cho các khối u từ một bệnh viện khác ngày nay?
