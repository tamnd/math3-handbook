---
title: "Mô hình hồi quy logistic"
source: content/C5-data-analysis/05-classification/04-clf-logistic.md
source_hash: "067241ad"
translator: agent
reviewed_by: ""
---

Với các lớp Gauss có hiệp phương sai chung, log tỉ số chênh @eq:clf-lda-odds là một hàm affine của $x$. Cách thứ hai để ước lượng bộ phân loại Bayes lấy điều này làm mô hình, và khớp nó mà không cần mô hình nào cho các mật độ $f_k$.

## Mô hình

Ta có $n$ cặp $(x_i, y_i)$ với $y_i \in \{0, 1\}$. Ta đặt một tọa độ đầu tiên bằng 1 trước mỗi vectơ số đo, để $x_i \in \mathbb{R}^q$ với $q = p + 1$, và hệ số đầu tiên là một hệ số chặn. Cho $X$ là ma trận $n \times q$ với các hàng $x_i^T$, và cho $\sigma(t) = 1 / (1 + e^{-t})$ là [[logistic-function|hàm logistic]].

::: definition def:clf-logistic-model (Mô hình hồi quy logistic)
Một **mô hình hồi quy logistic** nói rằng $Y_1, \dots, Y_n$ độc lập, với
$$ P(Y_i = 1) = p_i = \sigma(x_i^T \beta) , \quad \text{that is} \quad \log \frac{p_i}{1 - p_i} = x_i^T \beta , $$
với một vectơ hệ số $\beta \in \mathbb{R}^q$. Bộ phân loại đã khớp gọi $x$ là lớp 1 khi $\sigma(x^T \hat\beta) > 1/2$, tức là khi $x^T \hat\beta > 0$.
:::

::: lean def:clf-logistic-model
:::

Một hệ số $\beta_j$ là lượng thay đổi của log tỉ số chênh khi $x_j$ tăng một đơn vị. Vậy $e^{\beta_j}$ là thừa số mà tỉ số chênh được nhân lên.

Với $\eta_i = x_i^T \beta$, hàm log hợp lý là
$$ \ell(\beta) = \sum_{i=1}^n \big( y_i \log p_i + (1 - y_i) \log (1 - p_i) \big) = \sum_{i=1}^n \big( y_i \eta_i - \log (1 + e^{\eta_i}) \big) . $$ {#eq:clf-loglik}
Đặt $s_i = 2 y_i - 1 \in \{-1, 1\}$. Mỗi số hạng bằng $-\log (1 + e^{-s_i \eta_i})$, nên $-\ell$ là tổng của [[logistic-loss|hàm mất mát logistic]] của C4 (@def:sgd-logistic-loss) tại các lề $s_i \eta_i$. C4 cực tiểu hóa nó bằng gradient ngẫu nhiên; ở đây ta cực đại hóa $\ell$ bằng phương pháp Newton.

::: proposition prop:clf-concave (Hàm log hợp lý là lõm)
Cho $p = (p_1, \dots, p_n)$ và $W = \operatorname{diag}(p_i (1 - p_i))$. Gradient và ma trận Hesse của $\ell$ là
$$ \nabla \ell(\beta) = X^T (y - p) , \qquad \nabla^2 \ell(\beta) = -X^T W X . $$ {#eq:clf-gradient}
Do đó $\ell$ lõm, và lõm chặt khi $X$ có hạng cột đầy đủ.
:::

::: proof
Vì $\sigma' = \sigma (1 - \sigma)$, số hạng $y_i \eta - \log (1 + e^{\eta})$ có đạo hàm $y_i - \sigma(\eta)$ và đạo hàm cấp hai $-\sigma(\eta)(1 - \sigma(\eta))$ theo $\eta$. Với $\eta_i = x_i^T \beta$, quy tắc dây chuyền cho gradient $\sum_i (y_i - p_i) x_i$ và ma trận Hesse $-\sum_i p_i (1 - p_i) x_i x_i^T$. Với $v \in \mathbb{R}^q$,
$$ v^T X^T W X v = \sum_{i=1}^n p_i (1 - p_i) (x_i^T v)^2 \ge 0 . $$
Mỗi trọng số đều dương. Nếu $X$ có hạng cột đầy đủ và $v \ne 0$ thì $X v \ne 0$ và tổng là dương. Áp dụng phép thử [[hessian-matrix|ma trận Hesse]] (@prop:cvxf-hessian-test) cho $-\ell$, ta được các khẳng định.
:::

::: lean prop:clf-concave
:::

Ma trận Hesse không phụ thuộc vào $y$. Điều đó làm cho phương pháp Newton và phương pháp điểm Fisher là cùng một phương pháp trong @sec:clf-irls.

## Khi nào ước lượng tồn tại

Một hàm lõm không nhất thiết đạt cận trên đúng của nó. Ở đây sự thất bại có một nguyên nhân rõ ràng trong dữ liệu.

::: theorem thm:clf-logistic-existence (Albert và Anderson)
Cho $X$ có hạng cột đầy đủ. Ta gọi các lớp là tách được nếu có một $b \ne 0$ với
$$ x_i^T b \ge 0 \text{ for every } y_i = 1 \quad \text{and} \quad x_i^T b \le 0 \text{ for every } y_i = 0 . $$
Sự tách là hoàn toàn nếu mọi bất đẳng thức này đều chặt, và là gần hoàn toàn trong trường hợp còn lại. Ước lượng hợp lý cực đại $\hat\beta$ tồn tại khi và chỉ khi các lớp không tách được, và khi đó nó là duy nhất.
:::

::: proof
Mỗi số hạng của @eq:clf-loglik, $-\log (1 + e^{-s_i \eta_i})$, tăng theo $s_i \eta_i$. Giả sử các lớp được tách bởi $b$. Khi đó $s_i x_i^T b \ge 0$ với mọi $i$, nên $t \mapsto \ell(\beta + t b)$ không giảm trên $t \ge 0$, với mọi $\beta$. Nếu $\beta$ là một điểm cực đại thì $\ell(\beta + t b) = \ell(\beta)$ với mọi $t \in [0, 1]$. Điều này mâu thuẫn với tính lõm chặt của @prop:clf-concave, vì $b \ne 0$.

Giả sử các lớp không tách được. Với một vectơ đơn vị $b$, đặt $g(b) = \max_i (-s_i x_i^T b)$. Khi đó $g(b) > 0$ với mọi vectơ đơn vị $b$: nếu $g(b) \le 0$ thì $b$ sẽ tách các lớp. Vì $g$ liên tục trên mặt cầu đơn vị compact, ta có $g(b) \ge m > 0$ trên đó. Viết $\beta = r b$ với $r = |\beta|$ và $|b| = 1$. Có một $i$ với $s_i \eta_i \le -r m$, nên số hạng của nó nhiều nhất là $-\log (1 + e^{r m}) < -r m$. Mọi số hạng khác đều âm, do đó $\ell(\beta) < -r m$. Vậy tập $\{\beta : \ell(\beta) \ge \ell(0)\}$ nằm trong quả cầu bán kính $-\ell(0) / m = n \log 2 / m$. Tập đó đóng và bị chặn, nên hàm liên tục $\ell$ có một điểm cực đại trên nó, và điểm cực đại này là một điểm cực đại trên $\mathbb{R}^q$. Nó là duy nhất vì $\ell$ lõm chặt.
:::

::: lean thm:clf-logistic-existence
:::

Khi các lớp tách được, $\ell(\beta + t b)$ tiến tới cận trên đúng của nó khi $t \to \infty$. Khi tách hoàn toàn, cận trên đúng đó bằng 0, giá trị của một mô hình gán cho mỗi điểm đúng lớp của nó với xác suất 1.

Trong @fig:clf-separation, hướng $b = (-2, 1, 1)$ có $x_1 + x_2 - 2$ nhiều nhất là $-0.46$ trên lớp 0 và ít nhất là $0.93$ trên lớp 1. Dọc theo hướng đó, $\ell(t b)$ bằng $-27.73$, $-6.40$, $-1.86$, $-0.31$ và $-0.028$ tại $t = 0, 1, 2, 4, 8$. Không có $\beta$ hữu hạn nào là tốt nhất.

::: figure fig:clf-separation {fig=c5-clf-separation width=0.95}
Trái: hai lớp mô phỏng, mỗi lớp 20 điểm (hạt giống 20260503), có phân phối chuẩn với hiệp phương sai $0.25 I$ và các trung bình $(0, 0)$ (đặc) và $(2, 2)$ (rỗng). Đường thẳng $x_1 + x_2 = 2$ tách hoàn toàn hai lớp. Phải: hàm log hợp lý $\ell(t b)$ với $b = (-2, 1, 1)$ tăng từ $-27.73$ tại $t = 0$ về phía 0 và không bao giờ đạt tới 0.
:::

Các khối u cho một trường hợp thật. Với cả 30 số đo, các bước lặp của @sec:clf-irls phân loại đúng cả 400 khối u huấn luyện, nên chúng tách hoàn toàn các lớp. Theo @thm:clf-logistic-existence, ước lượng hợp lý cực đại không tồn tại với 30 số đo. Ba mươi con số cho mỗi khối u cho đủ chỗ để luồn một siêu phẳng giữa 153 điểm ác tính và 247 điểm lành tính.

## Phép khớp trên các khối u

Với 10 số đo trung bình, đã chuẩn hóa như trong @sec:clf-opening, các lớp không tách được và ước lượng tồn tại. Các hệ số lớn nhất là 12.95 cho diện tích, $-11.76$ cho bán kính và 5.36 cho chu vi. Ba đại lượng này cùng đo kích thước của một nhân tế bào, và chúng gần cộng tuyến. Các hệ số lớn trái dấu của chúng phần lớn triệt tiêu nhau, và không hệ số nào có ý nghĩa khi đứng riêng. Hệ số 1.61 của kết cấu dễ đọc hơn: kết cấu tăng một độ lệch chuẩn, các số đo khác giữ nguyên, nhân tỉ số chênh của ác tính lên $e^{1.61} \approx 5.0$. Hệ số chặn là 0.96 và hệ số của các điểm lõm là 2.03.

Bộ phân loại đã khớp mắc 12 lỗi trên 169 khối u kiểm tra và 24 lỗi trên 400 khối u huấn luyện. Trong @fig:clf-logistic, phần lớn các khối u nằm xa $\eta = 0$, nơi xác suất gần 0 hoặc 1. Các lỗi rơi vào dải mà đường cong đi lên.

::: figure fig:clf-logistic {fig=c5-clf-logistic width=0.95}
Xác suất ác tính đã khớp $\sigma(\eta)$ theo bộ dự báo tuyến tính $\eta = x^T \hat\beta$ của 10 số đo trung bình. Các vạch là 169 khối u kiểm tra, ác tính ở trên và lành tính ở dưới; 14 khối u ác tính có $\eta > 15$ nằm ngoài mép phải. Quy tắc $\eta > 0$ gọi 9 khối u lành tính là ác tính và 3 khối u ác tính là lành tính.
:::

::: check chk:clf-logistic
1. Nếu $p = 0.8$, tỉ số chênh và log tỉ số chênh là bao nhiêu?
2. Vì sao ma trận Hesse $-X^T W X$ không phụ thuộc vào các lớp $y_i$?
3. Ba điểm trên một đường thẳng, tại $x = 1, 2, 3$, có các lớp 0, 1, 0. Với một hệ số chặn, ước lượng hợp lý cực đại có tồn tại không?
:::
