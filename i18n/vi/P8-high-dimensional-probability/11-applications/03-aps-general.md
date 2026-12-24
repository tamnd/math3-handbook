---
title: "Ma trận hiệp phương sai của một vectơ bị chặn"
source: content/P8-high-dimensional-probability/11-applications/03-aps-general.md
source_hash: "82b8dc5d"
translator: agent
reviewed_by: ""
---

Nhiều vectơ không có chuẩn dưới Gauss tốt. Vectơ $\sqrt n \, e_J$ của cơ sở trong @ex:rvd-basis là đẳng hướng, nhưng số $K$ của vectơ này tăng theo $n$. Với các vectơ như vậy, ta thay các đuôi của các hình chiếu bằng một cận cho độ dài. Vết của $\Sigma$ là $\mathbb{E} \lvert X \rvert^2$, và $r(\Sigma) = \operatorname{tr} \Sigma / \lVert \Sigma \rVert$ là hạng hữu hiệu trong @eq:mci-effective-rank.

::: theorem thm:aps-covariance-general (Ma trận hiệp phương sai của một vectơ bị chặn) {lean="none: không có trong Mathlib"}
Cho $\Sigma \ne 0$, và giả sử $\lvert X \rvert^2 \le K^2 \, \mathbb{E} \lvert X \rvert^2$ hầu chắc chắn với một số $K > 0$. Khi đó với $r = r(\Sigma) \le n$, ta có
$$ \mathbb{E} \lVert \Sigma_N - \Sigma \rVert \le \Big( \sqrt{\frac{2 K^2 r \log(2n)}{N}} + \frac{K^2 r \log(2n)}{3N} \Big) \lVert \Sigma \rVert . $$ {#eq:aps-covariance-general}
:::

::: proof
Lấy kỳ vọng của giả thiết, ta được $K \ge 1$. Đặt $Y = XX^{\mathsf T} - \Sigma$. Ma trận $XX^{\mathsf T}$ nửa xác định dương và có chuẩn $\lvert X \rvert^2 \le K^2 \operatorname{tr} \Sigma$. Vậy $-\Sigma \preceq Y \preceq XX^{\mathsf T}$, và
$$ \lVert Y \rVert \le \max\big( \lvert X \rvert^2 , \lVert \Sigma \rVert \big) \le K^2 \operatorname{tr} \Sigma = K^2 r \lVert \Sigma \rVert . $$
Về phương sai, ta có $(XX^{\mathsf T})^2 = \lvert X \rvert^2 XX^{\mathsf T} \preceq K^2 (\operatorname{tr} \Sigma) \, XX^{\mathsf T}$. Do đó
$$ 0 \preceq \mathbb{E} Y^2 = \mathbb{E} (XX^{\mathsf T})^2 - \Sigma^2 \preceq K^2 (\operatorname{tr} \Sigma) \, \Sigma , $$
và $\lVert \mathbb{E} Y^2 \rVert \le K^2 r \lVert \Sigma \rVert^2$.

Sai số $\Sigma_N - \Sigma$ là tổng của $N$ bản sao độc lập của $\frac1N Y$. Chuẩn của các bản sao này không vượt quá $\frac1N K^2 r \lVert \Sigma \rVert$, và tổng các kỳ vọng của bình phương các bản sao này có chuẩn không vượt quá $\frac1N K^2 r \lVert \Sigma \rVert^2$. Vậy @cor:mci-expectation cho @eq:aps-covariance-general.
:::

Ở đây $r$ thay cho số chiều, và số chiều chỉ còn lại trong một lôgarit. Trong trường hợp xấu nhất $r = n$, và một mẫu có cỡ $K^2 n \log n$ là đủ. Ví dụ tiếp theo cho thấy lôgarit này là cần thiết.

::: example ex:aps-basis (Cơ sở nhân với $\sqrt n$)
Cho $X = \sqrt n \, e_J$ với $J$ có phân phối đều trên $\{1, \ldots, n\}$. Khi đó $\lvert X \rvert^2 = n = \mathbb{E} \lvert X \rvert^2$, nên $K = 1$, và $\Sigma = I$ có $r = n$. Nếu giá trị $j$ xuất hiện $N_j$ lần trong mẫu thì $\Sigma_N$ là ma trận đường chéo với các phần tử $\frac nN N_j$, và
$$ \lVert \Sigma_N - I \rVert = \max_j \Big\lvert \frac nN N_j - 1 \Big\rvert . $$ {#eq:aps-basis}
Chỉ một giá trị không xuất hiện cũng làm cho sai số ít nhất là $1$. Thấy được mọi giá trị chính là bài toán sưu tầm phiếu, và bài toán này cần khoảng $n \log n$ mẫu (@ex:rmn-coupon). Với $n = 100$, số này là $461$. Với $N = 300$ mẫu, có ít nhất một giá trị bị thiếu trong $99.5$ phần trăm của $10000$ lần chạy chương trình, với $N = 461$ là trong $63.9$ phần trăm, và với $N = 1000$ là trong $0.4$ phần trăm.
:::

Để so sánh, @fig:aps-basis vẽ cơ sở nhân với $\sqrt n$ cùng với một vectơ Gauss có cùng ma trận $\Sigma$. Với $N = 5n$ mẫu, sai số của cơ sở tăng theo $n$, còn sai số của vectơ Gauss luôn nhỏ hơn $1.09$. Trong @thm:aps-covariance, vectơ của cơ sở có $K^2 = n/\log(n + 1)$, và cận đòi hỏi nhiều hơn $n^2$ mẫu.

::: figure fig:aps-basis {fig=p8-aps-basis width=0.75}
Sai số $\lVert \Sigma_N - I \rVert$ với $N = 5n$ mẫu theo $n$, trên một thang lôgarit. Nét liền: vectơ $\sqrt n \, e_J$ của cơ sở. Nét đứt: vectơ Gauss chuẩn tắc, với $n$ đến $1000$. Mỗi đường nối các trung bình của $20$ mẫu. Đường nằm ngang nét chấm có độ cao $2/\sqrt5 + \frac15 = 1.09$, là giá trị của $2\sqrt{n/N} + n/N$.
:::

Cũng có khi không có cận cho độ dài. Khi đó ta có thể cắt vectơ tại một độ dài lớn và ước lượng phần còn lại bằng cách khác, hoặc giả thiết thêm về các mômen (@exr:aps-four-moments).

::: check chk:aps-general
1. Định lý nào cho cận tốt hơn với một điểm $X$ có phân phối đều trên mặt cầu bán kính $\sqrt n$?
2. Vectơ $X$ nhận các giá trị $\pm v$ với một $v \ne 0$. Cận @eq:aps-covariance-general cho biết gì, và sai số thật là bao nhiêu?
3. Chứng minh dùng việc $\Sigma_N - \Sigma$ có kỳ vọng $0$ ở chỗ nào?
:::
