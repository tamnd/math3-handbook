---
title: "Hai câu hỏi khi có ít dữ liệu"
source: content/P8-high-dimensional-probability/11-applications/01-aps-opening.md
source_hash: "d295b3a7"
translator: agent
reviewed_by: ""
---

Cho $X$ là một vectơ ngẫu nhiên trong $\mathbb{R}^n$ với $\mathbb{E} \lvert X \rvert^2 < \infty$, và cho $\Sigma = \mathbb{E} XX^{\mathsf T}$ là ma trận các mômen cấp hai của $X$, như trong @sec:rvd-isotropic. Nếu $X$ có kỳ vọng $0$ thì đây là ma trận hiệp phương sai. Ta không biết $\Sigma$, nhưng ta có các bản sao độc lập $X_1, \ldots, X_N$ của $X$. Ước lượng tự nhiên là trung bình trên mẫu,
$$ \Sigma_N = \frac1N \sum_{i=1}^N X_i X_i^{\mathsf T} , \qquad \mathbb{E} \Sigma_N = \Sigma . $$ {#eq:aps-sample}

Ta đo sai số bằng $\lVert \Sigma_N - \Sigma \rVert$. Với mỗi vectơ đơn vị $x$, số $\langle \Sigma x, x \rangle$ là mômen cấp hai của hình chiếu $\langle X, x \rangle$, và
$$ \lVert \Sigma_N - \Sigma \rVert = \max_{\lvert x \rvert = 1} \Big\lvert \frac1N \sum_{i=1}^N \langle X_i, x \rangle^2 - \mathbb{E} \langle X, x \rangle^2 \Big\rvert . $$ {#eq:aps-error}
Vậy chuẩn này là sai số lớn nhất trên mọi hướng. Số $N$ phải lớn đến mức nào để sai số không vượt quá $10$ phần trăm của $\lVert \Sigma \rVert$? Chuẩn này cũng kiểm soát các giá trị riêng (@cor:man-weyl) và, khi có một khe, kiểm soát cả các vectơ riêng.

::: example ex:aps-frobenius (Sai số nhỏ ở từng phần tử là chưa đủ)
Cho $X$ là một vectơ Gauss chuẩn tắc trong $\mathbb{R}^n$. Bình phương của một phần tử của $\Sigma_N - I$ có kỳ vọng $\frac1N$ nếu phần tử nằm ngoài đường chéo và $\frac2N$ nếu phần tử nằm trên đường chéo. Với $N = 1000$, mỗi phần tử đều nhỏ. Nhưng tổng của $n^2$ bình phương này có kỳ vọng $n(n + 1)/N$, và bình phương của giá trị kỳ dị lớn nhất ít nhất bằng $\frac1n$ của tổng này. Vậy $\mathbb{E} \lVert \Sigma_N - I \rVert^2 \ge (n + 1)/N$, và số này không nhỏ trừ khi $N$ lớn hơn $n$ nhiều.
:::

Có một lý do thứ hai để cần ít nhất $n$ mẫu. Hạng của $\Sigma_N$ không vượt quá $N$. Nếu $N < n$ thì có một vectơ đơn vị $x$ với $\Sigma_N x = 0$, và sai số ít nhất là $\langle \Sigma x, x \rangle$, tức là không nhỏ hơn giá trị riêng nhỏ nhất của $\Sigma$.

Bây giờ ta xét câu hỏi thứ hai. Cho $A$ là một ma trận $m \times n$ với $m < n$. Ta thấy $b = Ax$ và muốn tìm $x$. Chẳng hạn, $x \in \mathbb{R}^{1000}$ có mười tọa độ khác $0$, và $m = 200$. Các nghiệm của $Az = b$ là các điểm của $x + \ker A$, và đại số tuyến tính không thể chọn giữa các điểm này. Giả sử $x$ là $s$-thưa với $s$ nhỏ hơn $n$ nhiều. Ta có thể tìm nghiệm thưa nhất, nhưng cách tìm trực tiếp phải duyệt qua mọi giá có cỡ $s$. Quy hoạch lồi
$$ \text{cực tiểu hóa } \lVert z \rVert_1 \quad \text{với điều kiện} \quad Az = b $$ {#eq:aps-program}
thì dễ tính. Ta nói rằng có **khôi phục chính xác** vectơ $x$ bằng @eq:aps-program nếu $x$ là nghiệm duy nhất của quy hoạch này với $b = Ax$. Cuốn C6 gọi quy hoạch này là theo đuổi cơ sở (basis pursuit) và nghiên cứu các điều kiện đối với một ma trận $A$ cho trước. Ở đây $A$ là ngẫu nhiên, và ta đếm số hàng mà $A$ cần có.

::: example ex:aps-two-measurements (Một phép đo trong mặt phẳng)
Cho $n = 2$, $m = 1$ và $x = (1, 0)$. Với $A = (3, 1)$, các nghiệm của $Az = 3$ là các điểm $(1 - \tau, 3\tau)$. Ở đây $\lVert z \rVert_1 = \lvert 1 - \tau \rvert + 3 \lvert \tau \rvert > 1$ với $\tau \ne 0$, nên $x$ được khôi phục. Với $A = (1, 3)$, các nghiệm là $(1 - 3\tau, \tau)$, và $z = (0, \frac13)$ có chuẩn nhỏ hơn, bằng $\frac13$. Hàng $(\alpha, \beta)$ khôi phục $x$ khi và chỉ khi $\lvert \beta \rvert < \lvert \alpha \rvert$. Với một hàng Gauss, xác suất của biến cố này là $\frac12$.
:::

Hai câu hỏi có chung một dạng. Các hàng $A_1, \ldots, A_m$ của một ma trận ngẫu nhiên là độc lập, và ta muốn có các cận cho $\frac1m \lvert Ax \rvert^2 = \frac1m \sum_i \langle A_i, x \rangle^2$ với mọi $x$ của một tập cùng một lúc. Với ma trận hiệp phương sai, tập này là mặt cầu, và ta cần cả hai cận. Với việc khôi phục, tập này chứa các hướng mà dọc theo đó $\lVert \cdot \rVert_1$ không tăng tại $x$, và ta chỉ cần $Ah \ne 0$ với các $h$ này.

::: check chk:aps-opening
1. Cho $X = 0$ hoặc $X = 2e_1$, mỗi giá trị có xác suất $\frac12$. Hãy tìm $\Sigma$ và ma trận hiệp phương sai của $X$.
2. Giả sử $X$ chỉ nhận $k$ giá trị. Hạng của $\Sigma$ có thể lớn đến mức nào?
3. Vì sao không có ma trận $A$ kích thước $1 \times 2$ nào khôi phục được cả $(1, 0)$ và $(0, 1)$ bằng @eq:aps-program?
:::
