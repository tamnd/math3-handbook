---
title: "Bộ phân loại Bayes"
source: content/C5-data-analysis/05-classification/02-clf-bayes.md
source_hash: "d9f414da"
translator: agent
reviewed_by: ""
---

Giả sử ta biết dữ liệu sinh ra như thế nào. Khi đó quy tắc nào mắc ít lỗi nhất? Câu trả lời là đích nhắm cho mọi phương pháp của chương.

## Quy tắc tốt nhất

Cho $(X, Y)$ là một cặp ngẫu nhiên, với $X$ thuộc $\mathbb{R}^p$ và $Y$ thuộc $\{1, \dots, K\}$. Cho $\pi_k = P(Y = k)$ là xác suất tiên nghiệm của lớp $k$, và cho $X$ với điều kiện $Y = k$ có mật độ $f_k$. Khi đó $X$ có mật độ $f = \sum_l \pi_l f_l$, và theo quy tắc Bayes (@thm:bayes), lớp $k$ có xác suất
$$ p_k(x) = P(Y = k \mid X = x) = \frac{\pi_k f_k(x)}{\sum_{l=1}^K \pi_l f_l(x)} $$ {#eq:clf-posterior}
tại một điểm $x$ với $f(x) > 0$. Với hai lớp, ta viết $p(x) = p_1(x)$.

::: definition def:clf-bayes (Bộ phân loại Bayes)
Tỉ lệ sai của một bộ phân loại $g$ là $R(g) = P(g(X) \ne Y)$, tổn thất kỳ vọng khi một lớp sai tốn 1 và một lớp đúng tốn 0. Một **bộ phân loại Bayes** $g^*$ gán cho $x$ một lớp $k$ có $p_k(x)$ lớn nhất, hay có $\pi_k f_k(x)$ lớn nhất, hai điều này như nhau; khi hòa, ta chọn $k$ nhỏ nhất trong số đó. Tỉ lệ sai $R^* = R(g^*)$ của nó là **sai số Bayes**.
:::

::: lean def:clf-bayes
:::

::: theorem thm:clf-bayes-optimal (Bộ phân loại Bayes là tối ưu)
Mọi bộ phân loại $g$ có các tập $\{x : g(x) = k\}$ là tập Borel đều có $R(g) \ge R^*$, và
$$ R^* = 1 - E\Big[ \max_k p_k(X) \Big] . $$
:::

::: proof
Xác suất để $g$ đúng là
$$ P(g(X) = Y) = \sum_{k=1}^K \int_{\{g = k\}} \pi_k f_k(x) \, dx = \int \pi_{g(x)} f_{g(x)}(x) \, dx = E\big[ p_{g(X)}(X) \big] , $$
vì $\pi_k f_k(x) = p_k(x) f(x)$. Tại mỗi $x$, $p_{g(x)}(x) \le \max_k p_k(x) = p_{g^*(x)}(x)$. Lấy trung bình, ta được $1 - R(g) \le E[\max_k p_k(X)] = 1 - R^*$.
:::

::: lean thm:clf-bayes-optimal
:::

Với hai lớp, $g^*(x) = 1$ khi $p(x) > 1/2$, và $R^* = E[\min(p(X), 1 - p(X))]$. Sai số Bayes là sai số còn lại khi đã biết quy luật: hai khối u có cùng các số đo vẫn có thể khác lớp.

## Hai lớp Gauss

Cho $\pi_0 = 0.7$ và $\pi_1 = 0.3$, và cho $X$ có phân phối chuẩn với phương sai 1, trung bình 0 ở lớp 0 và trung bình 2 ở lớp 1. Khi đó $\pi_1 f_1(x) > \pi_0 f_0(x)$ nghĩa là $\log 0.3 - (x - 2)^2 / 2 > \log 0.7 - x^2 / 2$, tức là
$$ x > 1 + \tfrac12 \log \tfrac73 = 1.4236 . $$
Biên nằm bên phải trung điểm 1, vì lớp 0 xuất hiện thường hơn. Với hàm phân phối chuẩn tắc $\Phi$, sai số Bayes là
$$ R^* = 0.7 \, \big( 1 - \Phi(1.4236) \big) + 0.3 \, \Phi(1.4236 - 2) = 0.0541 + 0.0847 = 0.1387 . $$

@fig:clf-bayes cũng cho thấy 200 cặp mô phỏng: với mỗi cặp, một số ngẫu nhiên đều nhỏ hơn 0.3 cho lớp 1, rồi $X$ được rút từ lớp của nó. Bộ phân loại Bayes xếp sai 22 trong 200 cặp, tỉ lệ 0.11, gần $R^*$ với một mẫu cỡ này.

::: figure fig:clf-bayes {fig=c5-clf-bayes width=0.95}
Hai lớp Gauss trên đường thẳng: $0.7 f_0$ với $f_0$ là mật độ chuẩn có trung bình 0, và $0.3 f_1$ với $f_1$ là mật độ chuẩn có trung bình 2, cả hai có phương sai 1. Bộ phân loại Bayes gọi là lớp 1 ở bên phải đường nét đứt $x = 1.4236$. Phần tô dưới đường cong nhỏ hơn là sai số Bayes 0.1387. Các vạch bên dưới là 200 cặp mô phỏng (hạt giống 20260501), 158 cặp lớp 0 dưới trục và 42 cặp lớp 1 trên trục; bộ phân loại Bayes xếp sai 22 cặp trong số đó.
:::

Ta không bao giờ biết $\pi_k$ và $f_k$. Các phương pháp của chương này ước lượng bộ phân loại Bayes theo ba cách: ước lượng từng $f_k$ (@sec:clf-lda), ước lượng trực tiếp $p_k(x)$ (@sec:clf-logistic), hoặc bỏ phiếu giữa các điểm huấn luyện ở gần (@sec:clf-knn).

## Chi phí không bằng nhau

Bỏ sót một ca ung thư tốn kém hơn một báo động giả. Cho việc gọi một khối u ác tính là lành tính tốn $c_1 > 0$, gọi một khối u lành tính là ác tính tốn $c_0 > 0$, và một lần gọi đúng tốn 0.

::: proposition prop:clf-cost-threshold (Ngưỡng cho chi phí không bằng nhau)
Bộ phân loại có chi phí kỳ vọng nhỏ nhất gọi $x$ là ác tính khi
$$ p(x) > \frac{c_0}{c_0 + c_1} . $$
:::

::: proof
Như trong chứng minh của @thm:clf-bayes-optimal, chi phí kỳ vọng của $g$ là
$$ \int \Big( c_1 \, p(x) \, \mathbf{1}\{g(x) = 0\} + c_0 \, (1 - p(x)) \, \mathbf{1}\{g(x) = 1\} \Big) f(x) \, dx . $$
Tại mỗi $x$, hàm dưới dấu tích phân nhỏ nhất khi $g(x) = 1$ nếu $c_0 (1 - p(x)) < c_1 p(x)$, đó chính là điều kiện đã nêu, và khi $g(x) = 0$ trong trường hợp còn lại.
:::

::: lean prop:clf-cost-threshold
:::

Với $c_0 = c_1$, đây là bộ phân loại Bayes. Nếu bỏ sót một ca ung thư tốn gấp 10 lần một báo động giả, ngưỡng là $1/11 \approx 0.091$. Trong ví dụ Gauss, biên dịch sang trái đến $x = 1 + \frac12 \log \frac{7}{30} = 0.2724$. Xác suất bỏ sót lớp 1 giảm từ 0.0847 xuống 0.0126, còn xác suất báo động giả tăng từ 0.0541 lên 0.2749.

::: check chk:clf-bayes
1. Trong ví dụ Gauss, hãy tìm $p(x)$ tại $x = 1.4236$ và tại $x = 0$.
2. Với $K$ lớp, vì sao $R^* \le 1 - 1/K$?
3. Nếu một báo động giả tốn gấp 3 lần bỏ sót một ca ung thư, ngưỡng trên $p(x)$ là bao nhiêu?
:::
