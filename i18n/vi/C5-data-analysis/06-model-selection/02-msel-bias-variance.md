---
title: "Độ chệch và phương sai"
source: content/C5-data-analysis/06-model-selection/02-msel-bias-variance.md
source_hash: "8a57257a"
translator: agent
reviewed_by: ""
---

Tại một điểm cố định, sai số kiểm tra tách thành ba phần: nhiễu mà không mô hình khớp nào loại bỏ được, bình phương độ chệch của mô hình khớp và phương sai của nó. Mục này chứng minh cách tách đó và tính các phần trên dữ liệu mô phỏng mà ta biết hàm thật.

## Phân tích tại một điểm

Cho $Y = f(x) + \varepsilon$, trong đó $f$ là hàm hồi quy thật và nhiễu $\varepsilon$ có trung bình 0 và phương sai $\sigma^2$. Giá trị khớp $\hat f(x_0)$ tại một điểm cố định $x_0$ là ngẫu nhiên, vì dữ liệu huấn luyện là ngẫu nhiên.

::: theorem thm:msel-bias-variance (Phân tích độ chệch và phương sai)
Cho $Y^0 = f(x_0) + \varepsilon^0$ là một biến đáp ứng mới tại $x_0$, trong đó $\varepsilon^0$ có trung bình 0 và phương sai $\sigma^2$ và độc lập với dữ liệu huấn luyện, và cho $E \hat f(x_0)^2 < \infty$. Khi đó
$$ E\big(Y^0 - \hat f(x_0)\big)^2 = \sigma^2 + \big(f(x_0) - E \hat f(x_0)\big)^2 + \operatorname{Var} \hat f(x_0) . $$ {#eq:msel-bias-variance}
:::

::: proof
Đặt $c = \hat f(x_0)$ và $m = f(x_0)$. Với mọi số thực,
$$ (y - c)^2 = (y - m)^2 + 2(y - m)(m - c) + (m - c)^2 . $$
Với $y = Y^0$ ta có $y - m = \varepsilon^0$. Trung bình của $(y - m)^2$ là $\sigma^2$. Thừa số $m - c$ chỉ phụ thuộc vào dữ liệu huấn luyện, nên nó độc lập với $\varepsilon^0$, và trung bình của số hạng giữa là $2\,E\varepsilon^0\,E(m - c) = 0$. Trung bình của số hạng cuối là sai số bình phương trung bình của $c$ như một bộ ước lượng của $m$. Theo @thm:pest-bias-variance nó bằng $\operatorname{Var} c + (m - E c)^2$.
:::

::: lean thm:msel-bias-variance
:::

Ba số hạng hành xử khác nhau. Nhiễu $\sigma^2$ không phụ thuộc vào mô hình khớp. Bình phương độ chệch $\big(f(x_0) - E\hat f(x_0)\big)^2$ đo khoảng cách từ mô hình khớp trung bình đến hàm thật, và nó thường giảm khi mô hình lớn lên. Phương sai đo mức mô hình khớp thay đổi từ tập huấn luyện này sang tập huấn luyện khác, và nó thường tăng khi mô hình lớn lên. Lấy trung bình theo các điểm $x_0$, **phân tích độ chệch và phương sai** @eq:msel-bias-variance nói rằng sai số kiểm tra kỳ vọng nhỏ nhất ở nơi tổng của hai số hạng cuối nhỏ nhất.

## Bộ làm trơn tuyến tính

Nhiều mô hình khớp tuyến tính theo các biến đáp ứng. Cho thiết kế $x_1, \dots, x_n$ cố định, và cho $y_i = f(x_i) + \varepsilon_i$ với nhiễu độc lập. Một mô hình khớp là một bộ làm trơn tuyến tính nếu $\hat f(x_0) = s(x_0)^{\mathsf T} y$ với một vectơ $s(x_0)$ phụ thuộc vào thiết kế và vào $x_0$ nhưng không phụ thuộc vào $y$. Khi đó, với $\mathbf f = (f(x_1), \dots, f(x_n))$,
$$ E \hat f(x_0) = s(x_0)^{\mathsf T} \mathbf f , \qquad \operatorname{Var} \hat f(x_0) = \sigma^2 \lVert s(x_0) \rVert^2 . $$ {#eq:msel-smoother-bv}
Bình phương tối thiểu trên một cơ sở là một bộ làm trơn tuyến tính. Nếu $X$ có các hàng $b(x_i)^{\mathsf T}$ và hạng $p$, thì $s(x_0)^{\mathsf T} = b(x_0)^{\mathsf T} (X^{\mathsf T} X)^{-1} X^{\mathsf T}$. Hồi quy ridge thay $X^{\mathsf T} X$ bằng $X^{\mathsf T} X + \lambda I$. Vậy @eq:msel-smoother-bv cho cả hai số hạng dưới dạng hiển, không cần mô phỏng.

## Dữ liệu mô phỏng với hàm thật đã biết

Lấy $f(x) = e^x \cos 4x$ và $\sigma = 0.5$. 50 điểm thiết kế là $x_i = 2u_i - 1$, trong đó $u_1, \dots, u_{50}$ là các số ngẫu nhiên đều từ SplitMix64 với hạt giống 2. Ta lấy trung bình bình phương độ chệch và phương sai trên 201 điểm cách đều của $[-1, 1]$. @fig:msel-bias-variance cho kết quả với các đa thức bậc 0 đến 12.

::: figure fig:msel-bias-variance {fig=c5-msel-bias-variance width=1}
Dữ liệu mô phỏng với $f(x) = e^x \cos 4x$ và $\sigma = 0.5$, 50 điểm từ hạt giống 2. Trái: một biến đáp ứng mô phỏng (hạt giống 3), hàm thật (nét đứt) và mô hình khớp bậc 5. Phải: bình phương độ chệch, phương sai và tổng của chúng với các bậc 0 đến 12, lấy trung bình trên 201 điểm của $[-1, 1]$, trên thang lôgarit. Tổng nhỏ nhất ở bậc 5.
:::

Ở bậc 0 bình phương độ chệch là 1.02 và phương sai là 0.005. Ở bậc 5 bình phương độ chệch là 0.0019 và phương sai 0.038, và tổng 0.040 của chúng là nhỏ nhất. Ở bậc 12 phương sai là 0.399. Trên 50 điểm thiết kế, phương sai trung bình của bậc $d$ đúng bằng $\sigma^2 (d + 1)/50$, như câu hỏi thứ hai của phần tự kiểm tra dưới đây cho thấy. Với $d \ge 1$ lưới cho giá trị lớn hơn, vì nó chạm tới hai đầu của $[-1, 1]$, nơi các điểm thưa và các đa thức dao động mạnh.

Hồi quy ridge trên các lũy thừa $1, x, \dots, x^{12}$, với hằng số không bị phạt, thực hiện cùng sự đánh đổi đó với một trọng số liên tục. Tại $\lambda = 0$ nó là mô hình khớp bậc 12. Trên $\lambda = 10^{k/4}$ với $k = -40, \dots, 12$, tổng nhỏ nhất tại $\lambda = 0.01$, với bình phương độ chệch 0.0053 và phương sai 0.051, tổng bằng 0.057. Tại $\lambda = 1$ bình phương độ chệch là 0.17 và phương sai 0.022.

## Láng giềng gần nhất

Hồi quy k láng giềng gần nhất với $k \le n$ dự đoán tại $x_0$ trung bình của các biến đáp ứng tại $k$ điểm thiết kế gần $x_0$ nhất. Gọi tập của chúng là $N_k(x_0)$, và phá thế hòa theo thứ tự các hàng. Cỡ $k$ đóng vai trò của bậc, với thứ tự đảo ngược: một $k$ nhỏ cho một mô hình khớp linh hoạt.

::: proposition prop:msel-knn-bias-variance (Độ chệch và phương sai của phương pháp láng giềng gần nhất)
Với một thiết kế cố định và nhiễu độc lập có phương sai $\sigma^2$, mô hình khớp k láng giềng gần nhất tại $x_0$ có
$$ E\hat f(x_0) - f(x_0) = \frac{1}{k} \sum_{j \in N_k(x_0)} f(x_j) - f(x_0) , \qquad \operatorname{Var} \hat f(x_0) = \frac{\sigma^2}{k} . $$
:::

::: proof
Tập $N_k(x_0)$ chỉ phụ thuộc vào thiết kế, nên mô hình khớp là một bộ làm trơn tuyến tính với $s_j(x_0) = 1/k$ khi $j \in N_k(x_0)$ và $s_j(x_0) = 0$ trong trường hợp còn lại. Khi đó @eq:msel-smoother-bv cho trung bình, và phương sai là $\sigma^2 \cdot k \cdot (1/k)^2 = \sigma^2/k$.
:::

::: lean prop:msel-knn-bias-variance
:::

Phương sai giảm theo $1/k$ bất kể hàm thật là gì. Độ chệch nhỏ chừng nào $k$ láng giềng còn ở gần $x_0$, và nó tăng khi chúng chạm tới những phần của đường cong nơi $f$ khác đi. @fig:msel-knn cho thấy hai số hạng trên dữ liệu mô phỏng.

::: figure fig:msel-knn {fig=c5-msel-knn width=0.85}
Bình phương độ chệch, phương sai $0.25/k$ và tổng của chúng với hồi quy k láng giềng gần nhất trên dữ liệu mô phỏng của @fig:msel-bias-variance, lấy trung bình trên 201 điểm của $[-1, 1]$, theo $k$ từ 1 đến 50. Tổng nhỏ nhất tại $k = 9$, bằng 0.049.
:::

Tại $k = 1$ tổng là 0.26, gần như toàn bộ là phương sai. Nó nhỏ nhất tại $k = 9$, bằng 0.049, hơi cao hơn 0.040 của bậc 5. Tại $k = 50$ mọi dự đoán là trung bình của tất cả các biến đáp ứng, tức mô hình khớp bậc 0, với bình phương độ chệch 1.02.

::: check chk:msel-bias-variance
1. Một mô hình khớp bỏ qua dữ liệu và luôn dự đoán 0. Độ chệch và phương sai của nó tại $x_0$ là bao nhiêu?
2. Bình phương tối thiểu với $p$ cột của một thiết kế cố định có $\sum_i \lVert s(x_i) \rVert^2 = p$. Phương sai trung bình trên các điểm thiết kế là bao nhiêu?
3. Vì sao mô hình khớp k láng giềng gần nhất tại $k = n$ trùng với đa thức bậc 0?
:::
