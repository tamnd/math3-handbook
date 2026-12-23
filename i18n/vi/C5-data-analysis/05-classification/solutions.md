---
title: "Lời giải"
source: content/C5-data-analysis/05-classification/solutions.md
source_hash: "7cd7966d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:clf-opening
1. Nó mắc 37 lỗi trên 400 khối u huấn luyện, nên nó đúng với $363 / 400 = 0.9075$ trong số đó. Trên tập kiểm tra nó đúng với $156 / 169 = 0.923$.
2. Nó xếp mọi khối u ác tính vào loại lành tính, nên nó mắc 59 lỗi, một tỉ lệ bằng 0.349.
3. Một ngưỡng được chọn trên tập kiểm tra thì khớp với tập kiểm tra. Khi đó sai số kiểm tra của nó là một sai số huấn luyện và quá lạc quan đối với các khối u mới.
:::

::: answer chk:clf-bayes
1. Tại $x = 1.4236$ hai số hạng $\pi_k f_k(x)$ bằng nhau, nên $p(x) = 1/2$. Tại $x = 0$, $p(0) = 0.3 e^{-2} / (0.7 + 0.3 e^{-2}) = 0.0548$.
2. Các $p_k(x)$ có tổng bằng 1, nên số lớn nhất ít nhất bằng $1/K$. Do đó $R^* = 1 - E[\max_k p_k(X)] \le 1 - 1/K$.
3. Với $c_0 = 3 c_1$, ngưỡng là $c_0 / (c_0 + c_1) = 3/4$.
:::

::: answer chk:clf-lda
1. Mỗi cặp lớp hòa nhau trên một đường thẳng. Trong trường hợp tổng quát, các biên là ba nửa đường thẳng xuất phát từ một điểm. Nếu ba trung bình nằm trên một đường thẳng, các biên là nhiều nhất hai đường thẳng song song (một đường nếu lớp ở giữa không bao giờ là lớp có xác suất cao nhất).
2. Hai trung bình cho 20 số, hai ma trận hiệp phương sai cho $2 \cdot 55 = 110$ số, và một tiên nghiệm cho 1 số: tổng cộng 131. LDA cần $20 + 55 + 1 = 76$.
3. Cả $w^T B w$ và $w^T S_W w$ đều được nhân với $c^2$. Vậy chỉ hướng của $w_1$ được xác định, còn độ dài của nó là một lựa chọn, chẳng hạn $w_1^T S_W w_1 = 1$.
:::

::: answer chk:clf-logistic
1. Tỉ số odds là $0.8 / 0.2 = 4$ và log odds là $\log 4 = 1.386$.
2. Các lớp chỉ đi vào $\ell$ qua các số hạng $y_i \eta_i$, vốn tuyến tính theo $\beta$. Đạo hàm cấp hai của chúng bằng 0.
3. Có. Ma trận với các hàng $(1, 1)$, $(1, 2)$, $(1, 3)$ có hạng cột đầy đủ. Một $b$ tách được sẽ thỏa mãn $b_0 + b_1 \le 0$, $b_0 + 2 b_1 \ge 0$ và $b_0 + 3 b_1 \le 0$. Bất đẳng thức thứ nhất và thứ ba cho $b_0 + 2 b_1 \le 0$, nên $b_0 + 2 b_1 = 0$. Khi đó $b_0 + b_1 = -b_1 \le 0$ và $b_0 + 3 b_1 = b_1 \le 0$, nên $b_1 = 0$ và $b_0 = 0$. Không có $b \ne 0$ nào tách được, và @thm:clf-logistic-existence áp dụng được.
:::

::: answer chk:clf-irls
1. $p_i = 1/2$ và $w_i = 1/4$, nên $z_i = 0 + (1 - 1/2) / (1/4) = 2$.
2. Dọc theo một hướng tách, mọi $p_i$ tiến tới $y_i$, nên gradient $X^T (y - p)$ tiến tới 0 trong khi $|\beta|$ tăng lên. Phép kiểm tra thấy một gradient nhỏ ở xa mọi điểm cực đại, vì không có điểm cực đại nào tồn tại.
3. Hãy nhân tử số và mẫu số của mỗi thành phần với $e^{-c}$.
:::

::: answer chk:clf-knn
1. Mỗi điểm huấn luyện có khoảng cách 0 tới chính nó và khoảng cách dương tới các điểm khác. Vậy nó là láng giềng gần nhất của chính nó và nhận lớp của chính nó.
2. Mọi điểm nhận lớp chiếm đa số của tập huấn luyện, với thế hòa được phá theo lớp của điểm gần nhất.
3. Từ $0.05$ đến $2 \cdot 0.05 \cdot 0.95 = 0.095$.
:::

::: answer chk:clf-roc
1. Đường cong đi từ $(0, 0)$ lên $(0, 1)$ rồi sang ngang tới $(1, 1)$, và AUC bằng 1.
2. Hàm $e^s$ tăng, nên $e^{s_i} > e^c$ đúng khi và chỉ khi $s_i > c$, và thứ tự cùng các thế hòa của các điểm số không đổi. Các điểm $(F, T)$ vẫn như cũ.
3. Mọi điểm đều được xếp là dương tính. Độ nhạy bằng 1 và độ đặc hiệu bằng 0.
:::

## Bài tập

::: solution exr:clf-bayes-1d
Với các tiên nghiệm bằng nhau, lớp 1 thắng khi $f_1(x) > f_0(x)$, tức là $(x - b)^2 < (x - a)^2$, tức là $x > m = (a + b)/2$. Một điểm lớp 0 bị phân loại sai khi nó vượt quá $m$, với xác suất $1 - \Phi((m - a)/s) = \Phi(-(b - a)/(2 s))$. Một điểm lớp 1 bị phân loại sai khi nó nằm dưới $m$, với cùng xác suất đó. Với trọng số $1/2$ cho mỗi lớp, $R^* = \Phi(-(b - a)/(2 s))$.
:::

::: solution exr:clf-logit
Các logit là $\log (1/9) = -2.197$, $0$ và $\log 99 = 4.595$. Với $t = \log (p / (1 - p))$, $\sigma(t) = 1 / (1 + (1 - p)/p) = p$. Cuối cùng, $1 - \sigma(t) = e^{-t} / (1 + e^{-t}) = 1 / (e^t + 1) = \sigma(-t)$.
:::

::: solution exr:clf-sens-spec
Độ nhạy là $56 / 59 = 0.949$, độ đặc hiệu là $100 / 110 = 0.909$, và tỉ lệ lỗi là $13 / 169 = 0.077$. Một bệnh nhân có khối u lành tính quan tâm đến độ đặc hiệu: 10 trong 110 bệnh nhân như vậy nhận một báo động giả.
:::

::: hint exr:clf-penguins-two
Có 151 con chim cánh cụt Adelie và 68 con Chinstrap có đủ cả hai số đo mỏ. Hãy chuẩn hóa hai số đo trước. Nếu IRLS không ổn định được, hãy kiểm tra xem hai lớp có tách được không bằng @thm:clf-logistic-existence.
:::

::: solution exr:clf-cost-matrix
Như trong chứng minh của @thm:clf-bayes-optimal, chi phí kỳ vọng của $g$ là $\int \sum_k C_{k g(x)} \, p_k(x) f(x) \, dx$. Tại mỗi $x$, biểu thức dưới dấu tích phân nhỏ nhất khi $g(x)$ cực tiểu hóa $\sum_k C_{kl} \, p_k(x)$ theo $l$. Với $K = 2$, đặt $c_0 = C_{01}$ và $c_1 = C_{10}$. Chọn lớp 1 tốn $c_0 (1 - p(x))$ và chọn lớp 0 tốn $c_1 p(x)$, nên lớp 1 thắng khi $p(x) > c_0 / (c_0 + c_1)$.
:::

::: solution exr:clf-concave
Hàm log hợp lý chỉ phụ thuộc vào $\beta$ qua $X \beta$. Nếu $X v = 0$ với một $v \ne 0$ nào đó, thì $\ell(\beta + t v) = \ell(\beta)$ với mọi $t$, nên $\ell$ là hằng trên một đường thẳng và không lõm ngặt. Mỗi số hạng của @eq:clf-loglik lõm ngặt theo $\eta_i$, nên $\eta \mapsto \ell$ lõm ngặt theo $\eta = X \beta$. Nếu $\hat\beta$ là một điểm cực đại, mọi điểm cực đại đều có cùng $X \beta = X \hat\beta$, và tập các điểm cực đại là $\hat\beta + \ker X$.
:::

::: solution exr:clf-softmax-hessian
Số hạng của điểm $i$ là $\ell_i = \eta_{i y_i} - \log \sum_l e^{\eta_{il}}$. Đạo hàm của nó theo $\eta_{ik}$ là $\mathbf{1}\{y_i = k\} - p_{ik}$, và $\partial p_{ik} / \partial \eta_{il} = p_{ik} (\delta_{kl} - p_{il})$. Vì $\partial \eta_{ik} / \partial \beta_k = x_i$, quy tắc dây chuyền cho gradient và các khối. Với $v = (v_1, \dots, v_K)$, đặt $a_k = x_i^T v_k$. Điểm $i$ đóng góp vào $-v^T \nabla^2 \ell \, v$ lượng
$$ \sum_{k, l} a_k \, p_{ik} (\delta_{kl} - p_{il}) \, a_l = \sum_k p_{ik} a_k^2 - \Big( \sum_k p_{ik} a_k \Big)^2 , $$
tức là phương sai của $a_Y$ khi $P(Y = k) = p_{ik}$. Nó ít nhất bằng 0. Dưới dạng ma trận, $\operatorname{diag}(p) - p p^T = E[e_Y e_Y^T] - E[e_Y] E[e_Y]^T$, ma trận hiệp phương sai của $e_Y$.
:::

::: solution exr:clf-first-step-midpoint
Hệ số chặn bình phương tối thiểu là $a = \bar r - \gamma^T \bar x$. Ở đây $\bar r = 4 n_1 / n - 2 = 0$ và $\bar x = (\hat\mu_0 + \hat\mu_1) / 2$. Vậy bước đầu tiên chọn lớp 1 khi $\gamma^T \big( x - \frac12 (\hat\mu_0 + \hat\mu_1) \big) > 0$. Theo @prop:clf-first-step và $S_W = (n - 2) \hat\Sigma$, các hệ số góc là $\gamma = c' \hat\Sigma^{-1} d$ với $c' > 0$. Vậy quy tắc là $w^T x - \frac12 (\hat\mu_1 + \hat\mu_0)^T w > 0$ với $w = \hat\Sigma^{-1} d$. Đây là quy tắc LDA của @eq:clf-lda-odds, có số hạng $\log (\hat\pi_1 / \hat\pi_0)$ bằng 0 khi hai lớp có cỡ bằng nhau.
:::

::: solution exr:clf-auc-small
Theo thứ tự giảm dần, các nhóm là 0.9 (dương tính), 0.8 (dương tính), 0.7 (âm tính), 0.6 (hai dương tính và một âm tính), 0.3 (dương tính), 0.2 và 0.1 (âm tính), với $n_1 = 5$ và $n_0 = 4$. Đường cong đi lên tới $(0, 0.4)$, sang ngang tới $(0.25, 0.4)$, chéo lên tới $(0.5, 0.8)$, lên tới $(0.5, 1)$ rồi sang ngang tới $(1, 1)$. Các diện tích là $0.1 + 0.15 + 0.25 + 0.25 = 0.75$. Tính theo cặp, các điểm dương tính thắng $4, 4, 2.5, 2.5, 2$ điểm âm tính, với tổng bằng 15, và $15 / 20 = 0.75$.
:::

::: hint exr:clf-digits-k
Số lỗi của 1-NN, 3-NN và 5-NN là 7, 9 và 9. Nhiều điểm ảnh ở viền gần như luôn bằng 0. Việc chuẩn hóa chia chúng cho một độ lệch chuẩn nhỏ, và khi đó một chút nhiễu ở đó có sức nặng ngang với các nét của chữ số.
:::

::: hint exr:clf-ridge-path
Với $\lambda = 0.1$, 1 và 10, IRLS cần 11, 9 và 8 bước, và mỗi phép khớp mắc 2 lỗi kiểm tra. Khi $\lambda$ giảm về 0, $|\beta|$ tăng không bị chặn, vì các lớp tách được.
:::

::: solution exr:clf-lean-sigmoid
Mathlib có đồng nhất thức này dưới tên `Real.sigmoid_neg`.

```lean
import Mathlib.Analysis.SpecialFunctions.Sigmoid

theorem clf_sigmoid_neg (x : ℝ) : Real.sigmoid (-x) = 1 - Real.sigmoid x :=
  Real.sigmoid_neg x
```
:::

::: hint exr:clf-tumour-four
Với 10 số đo trung bình, số lỗi kiểm tra là 9, 10, 12 và 12. Với cả 30 số đo, LDA mắc 7 lỗi, QDA mắc 8 và mô hình logistic có phạt mắc 2.
:::

::: solution exr:clf-excess-risk
Theo chứng minh của @thm:clf-bayes-optimal, $1 - R(g) = E[p_{g(X)}(X)]$, nên $R(g) - R^* = E[p_{g^*(X)}(X) - p_{g(X)}(X)]$. Ở nơi $g = g^*$ hiệu này bằng 0. Ở nơi chúng khác nhau, hiệu bằng $\max(p, 1 - p) - \min(p, 1 - p) = |2 p - 1|$. Với khẳng định thứ hai, giả sử $g(x) \ne g^*(x)$. Khi đó $p(x)$ và $\hat p(x)$ nằm ở hai phía đối nhau của $1/2$, hoặc một trong hai bằng nó, nên $|2 p - 1| = 2 |p - \tfrac12| \le 2 |p - \hat p|$.
:::

::: solution exr:clf-fisher-nearest-mean
Với $w_j = L^{-T} v_j$, ta có $w_j^T S_W w_j = v_j^T v_j = 1$, và $\sum_j w_j w_j^T = L^{-T} \big( \sum_j v_j v_j^T \big) L^{-1} = L^{-T} L^{-1} = S_W^{-1}$. Nếu $\lambda_j = 0$, thì $0 = w_j^T B w_j = \sum_k n_k (w_j^T (\hat\mu_k - \bar x))^2$, nên $w_j^T \hat\mu_k = w_j^T \bar x$ với mọi $k$. Với các tiên nghiệm bằng nhau, LDA cực tiểu hóa
$$ (x - \hat\mu_k)^T \hat\Sigma^{-1} (x - \hat\mu_k) = (n - K) \sum_j \big( w_j^T x - w_j^T \hat\mu_k \big)^2 . $$
Các số hạng có $\lambda_j = 0$ không phụ thuộc vào $k$. Có nhiều nhất $K - 1$ trị riêng dương, nên $K - 1$ tọa độ đầu tiên quyết định.
:::

::: solution exr:clf-separation-limits
Các hàng của ma trận thiết kế là $(1, -1)$, $(1, 0)$, $(1, 0)$, $(1, 1)$. Vectơ $b = (0, 1)$ cho $x_i^T b = -1, 0$ trên lớp 0 và $0, 1$ trên lớp 1, nên nó tách hai lớp, với dấu bằng tại hai điểm $x = 0$. Hai điểm tại $x = 0$ có cùng $\eta = \beta_0$, mỗi điểm thuộc một lớp, nên các số hạng của chúng có tổng $\log \sigma(\beta_0) + \log (1 - \sigma(\beta_0)) \le -2 \log 2$. Do đó $\ell \le -2 \log 2$. Dọc theo $\beta = (0, t)$, hai số hạng còn lại tiến tới 0 và tổng tiến tới $-2 \log 2$. Không tồn tại điểm cực đại, theo @thm:clf-logistic-existence. Không có $b$ nào tách hoàn toàn: hai điểm $x = 0$ cần $b_0 < 0$ cho lớp 0 và $b_0 > 0$ cho lớp 1. Khi tách hoàn toàn bởi $b$, mỗi số hạng $-\log (1 + e^{-t s_i x_i^T b})$ tiến tới 0 khi $t \to \infty$, và $\ell < 0$ luôn đúng, nên $\sup \ell = 0$.
:::

::: solution exr:clf-auc-ranks
Hạng của một điểm số là số các điểm số nhỏ hơn nó cộng với $(t + 1)/2$, trong đó $t$ đếm các điểm số bằng nó, kể cả chính nó. Với một điểm dương tính $i$, hãy tách các số đếm này thành phần âm tính và phần dương tính. Phần âm tính cho $N_i = \#\{\text{negatives below}\} + \frac12 \#\{\text{negatives tied}\}$, và tổng các $N_i$ là số cặp $n_0 n_1 \cdot \mathrm{AUC}$ của @eq:clf-auc. Phần dương tính cho hạng của $i$ chỉ trong các điểm dương tính, và các hạng này có tổng $n_1 (n_1 + 1)/2$.
:::

::: solution exr:clf-cover-hart
Đặt $m = \min(p, 1 - p) \le 1/2$, để $R^* = E[m]$ và $2 p (1 - p) = 2 m (1 - m)$. Vì $1 - m \ge 1/2$, $2 m (1 - m) \ge m$, điều này cho $R^* \le R_{\mathrm{NN}}$. Hàm $m \mapsto 2 m (1 - m)$ lõm, nên bất đẳng thức Jensen cho $E[2 m (1 - m)] \le 2 E[m] (1 - E[m])$. Với $K$ lớp, đặt $r = 1 - \max_k p_k$, nên $R^* = E[r]$. $K - 1$ hậu nghiệm còn lại có tổng $r$, nên theo Cauchy và Schwarz, tổng bình phương của chúng ít nhất bằng $r^2 / (K - 1)$. Khi đó $1 - \sum_k p_k^2 \le 1 - (1 - r)^2 - r^2 / (K - 1) = 2 r - K r^2 / (K - 1)$. Biểu thức này lõm theo $r$, và bất đẳng thức Jensen cho $R_{\mathrm{NN}} \le R^* (2 - K R^* / (K - 1))$.
:::

::: solution exr:clf-albert-anderson
Cho các cột của một ma trận $n \times r$ là $X_1$ là một cơ sở của không gian cột của $X$. Mỗi $X \beta$ bằng $X_1 \gamma$ với đúng một $\gamma$, và $\ell(\beta)$ chỉ phụ thuộc vào $\gamma$. Một $b$ với $X b \ne 0$ tách được khi và chỉ khi $\gamma \ne 0$ với $X_1 \gamma = X b$ tách được đối với $X_1$. Vì $X_1$ có hạng cột đầy đủ, @thm:clf-logistic-existence áp dụng được cho nó. Định lý cho một điểm cực đại $\hat\gamma$ đúng khi không có $b$ nào như vậy, và $\hat\gamma$ là duy nhất. Khi đó các điểm cực đại của $\ell$ là các $\beta$ với $X \beta = X_1 \hat\gamma$, tức là tập $\hat\beta + \ker X$.
:::
