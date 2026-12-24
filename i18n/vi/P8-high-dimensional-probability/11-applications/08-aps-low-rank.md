---
title: "Ma trận hạng thấp"
source: content/P8-high-dimensional-probability/11-applications/08-aps-low-rank.md
source_hash: "e1ba92bb"
translator: agent
reviewed_by: ""
---

Cùng phương pháp đó khôi phục được một ma trận từ một số ít số. Cho $X$ là một ma trận $n_1 \times n_2$ có hạng $r$. Với các ma trận, ta dùng $\langle X, Y \rangle = \operatorname{tr}(X^{\mathsf T} Y)$ và độ dài $\lVert X \rVert_F$, nên các ma trận này là các vectơ của $\mathbb{R}^{n_1 n_2}$. Các phép đo là $b_i = \langle A_i, X \rangle$ với $m$ ma trận độc lập $A_i$ có các phần tử $N(0, 1)$ độc lập. Một ma trận hạng $r$ có ít giá trị kỳ dị khác $0$, nên thay cho $\lVert \cdot \rVert_1$, ta lấy tổng của các giá trị kỳ dị. Tổng này là chuẩn hạt nhân
$$ \lVert X \rVert_* = \sum_k \sigma_k(X) = \max_{\lVert Y \rVert \le 1} \langle X, Y \rangle . $$ {#eq:aps-nuclear}

Công thức với giá trị lớn nhất suy ra từ phân tích giá trị kỳ dị $X = U \operatorname{diag}(\sigma_k) V^{\mathsf T}$. Ở đây $U$ và $V$ có $r$ cột trực chuẩn, và $\langle X, Y \rangle = \sum_k \sigma_k \langle u_k, Y v_k \rangle \le \lVert Y \rVert \sum_k \sigma_k$, với dấu bằng khi $Y = UV^{\mathsf T}$. Vậy chuẩn hạt nhân là một chuẩn. Các ma trận hạng $r$ phụ thuộc vào khoảng $r(n_1 + n_2 - r)$ tham số. Ba lần số này là đủ để chặn bình phương của độ rộng.

::: proposition prop:aps-low-rank (Độ rộng với các ma trận hạng thấp) {lean="none: không có trong Mathlib"}
Cho $X$ là một ma trận $n_1 \times n_2$ có hạng $r \ge 1$, và cho $T$ là tập các ma trận $H$ với $\lVert H \rVert_F = 1$ trong bao đóng của nón giảm của $\lVert \cdot \rVert_*$ tại $X$. Khi đó
$$ w(T)^2 \le 3 r ( n_1 + n_2 - r ) . $$ {#eq:aps-low-rank}
Vậy với $t \ge 0$ và $m \ge \big( \sqrt{3r(n_1 + n_2 - r)} + t \big)^2 + 1$, ma trận $X$ là nghiệm duy nhất có chuẩn hạt nhân nhỏ nhất với xác suất ít nhất là $1 - e^{-t^2/2}$.
:::

Nón giảm ở đây không đóng, chẳng hạn tại $X = \operatorname{diag}(1, 0)$, nhưng bao đóng của nón này chính là tập mà @thm:aps-escape-recovery cần. Định lý này cho phần thứ hai. Với $r = 0$, nón giảm là $\{0\}$, và $X = 0$ được khôi phục bởi mọi $A$. Chứng minh của @eq:aps-low-rank là @exr:aps-low-rank. Cũng như với các vectơ thưa, ta tìm một ma trận $Z$ gần $G$ sao cho $\langle Z, H \rangle \le 0$ với mọi $H \in T$. Các bội $\tau (UV^{\mathsf T} + W)$ với $\tau \ge 0$, $\lVert W \rVert \le 1$, $U^{\mathsf T} W = 0$ và $WV = 0$ có tính chất này.

::: example ex:aps-rank-one (Một bảng có hạng $1$)
Cho $n_1 = n_2 = 100$ và $r = 1$. Bảng này có $10000$ phần tử. Cận là $3 \cdot 199 = 597$, và với $t = 3$, số $m = 754$ là đủ với xác suất lớn hơn $0.988$. Trong @sec:mci-uses, dữ liệu là các phần tử riêng lẻ của một bảng. Bài toán đó cần một điều kiện đối với $X$, vì hầu hết các phần tử không cho biết gì về một bảng chỉ có một phần tử lớn. Các phép đo Gauss đối xử như nhau với mọi ma trận có cùng một hạng.
:::

Định lý thoát cho biết bao nhiêu phép đo là đủ. Với các ma trận Gauss, số phép đo cần thiết cũng gần bằng số đó. Con số đúng có một bình phương bên trong kỳ vọng.

::: definition def:aps-statistical-dimension (Số chiều thống kê) {lean="none: không có trong Mathlib"}
Cho $D \subseteq \mathbb{R}^n$ là một nón lồi đóng, và cho $\Pi_D y$ là điểm của $D$ gần $y$ nhất. **Số chiều thống kê** của $D$ là $\operatorname{sd}(D) = \mathbb{E} \lvert \Pi_D g \rvert^2$.
:::

Với một không gian con tuyến tính, đây là số chiều của không gian đó. Nếu $T$ là tập các vectơ đơn vị trong $D$ và $T \ne \emptyset$ thì $w(T)^2 \le \operatorname{sd}(D) \le w(T)^2 + 1$ [@amelunxen2014]. Chứng minh của @eq:aps-width-tau cũng chặn được số chiều thống kê, vì $\lvert \Pi_D g \rvert \le \lvert g - z \rvert$ với mỗi $z$ có $\langle z, h \rangle \le 0$ trên $D$. Với các vectơ thưa, cận nhỏ nhất theo $\tau$ lớn hơn giá trị thật nhiều nhất là $2\sqrt{n/s}$, theo cùng bài báo.

::: theorem thm:aps-sharp (Sự chuyển đột ngột) {lean="none: không có trong Mathlib"}
Cho $f$ là một chuẩn trên $\mathbb{R}^n$, $x \in \mathbb{R}^n$, và cho $A$ là một ma trận $m \times n$ có các phần tử $N(0, 1)$ độc lập. Cho $\operatorname{sd}$ là số chiều thống kê của bao đóng của $D_x$. Với $0 < q < 1$, đặt $u = \sqrt{8 \log(4/q)} \, \sqrt n$.

1. Nếu $m \le \operatorname{sd} - u$ thì $x$ được khôi phục với xác suất không vượt quá $q$.
2. Nếu $m \ge \operatorname{sd} + u$ thì $x$ được khôi phục với xác suất ít nhất là $1 - q$.
:::

Ta phát biểu mà không chứng minh định lý này của Amelunxen, Lotz, McCoy và Tropp [@amelunxen2014]. Chứng minh dùng hình học của các nón chứ không chỉ dùng độ rộng. Sự chuyển từ thất bại sang thành công diễn ra trong một khoảng có độ dài nhiều nhất là cỡ $\sqrt n$. @fig:aps-low-rank cho thấy sự chuyển này với hai hạng.

::: figure fig:aps-low-rank {fig=p8-aps-low-rank width=0.8}
Tỉ lệ được khôi phục từ $m$ phép đo Gauss bằng chuẩn hạt nhân nhỏ nhất trong số $40$ ma trận $12 \times 12$ ngẫu nhiên, với hạng $1$ (nét liền) và hạng $2$ (nét đứt). Các đoạn thẳng đứng nằm tại $r(24 - r)$, tức là tại số tham số, bằng $23$ và $44$. Các cận @eq:aps-low-rank là $69$ và $132$. Trục hoành bắt đầu từ $10$, và một lần chạy có nhiều nhất $1000$ bước. Một ma trận được tính là được khôi phục nếu khoảng cách từ điểm cuối cùng đến $X$ không vượt quá $0.001 \lVert X \rVert_F$. Sau ba tỉ lệ $1$ liên tiếp, tỉ lệ $1$ được vẽ mà không chạy chương trình.
:::

::: check chk:aps-low-rank
1. Hãy tính $\lVert X \rVert_*$, $\lVert X \rVert_F$ và $\lVert X \rVert$ với $X = I_n$.
2. Số chiều thống kê của một nửa đường thẳng trong $\mathbb{R}^n$ là bao nhiêu?
3. Cận @eq:aps-low-rank có ích khi $n_1 = n_2 = r$ không?
:::
