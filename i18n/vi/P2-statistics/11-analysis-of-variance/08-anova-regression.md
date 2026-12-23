---
title: "ANOVA như một phép hồi quy"
source: content/P2-statistics/11-analysis-of-variance/08-anova-regression.md
source_hash: "d34a5fcd"
translator: agent
reviewed_by: ""
---

Mô hình một nhân tố là một [[linear-regression-model|mô hình tuyến tính]] của Chương 10. Cách nhìn này giải thích kiểm định $F$ như một phép so sánh hai mô hình, và nó xử lý được những thiết kế mà các công thức của các mục trước không xử lý được.

## Các cột chỉ thị

Xếp $N$ đáp ứng vào $\mathbf{Y}$. Với mỗi nhóm $i$, gọi $\mathbf{x}_i$ là [[indicator-regressor|cột chỉ thị]] có giá trị 1 tại các đơn vị của nhóm $i$ và 0 ở chỗ khác. Mô hình $\mathbb{E}\mathbf{Y} = \sum_i \mu_i\mathbf{x}_i$ có [[design-matrix|ma trận thiết kế]] $X = [\mathbf{x}_1 \cdots \mathbf{x}_k]$ hạng $k$. Các cột trực giao với $\mathbf{x}_i^{\mathsf T}\mathbf{x}_i = n_i$, nên $X^{\mathsf T}X$ là ma trận đường chéo và [[least-squares-estimator|ước lượng bình phương tối thiểu]] của $\mu_i$ là $\overline{Y}_{i\cdot}$. Các [[fitted-value|giá trị khớp]] là các trung bình nhóm, tổng bình phương phần dư là $\operatorname{SSW}$, và $s^2 = \frac{\operatorname{SSW}}{N - k}$ là ước lượng của @prop:ols-rss-expectation.

Phần mềm thường dùng hệ số chặn và $k - 1$ cột chỉ thị, với một nhóm làm nhóm tham chiếu. Không gian cột vẫn như cũ, nên phép khớp như cũ, nhưng khi đó mỗi hệ số là một hiệu so với nhóm tham chiếu.

::: example ex:anova-lan-coding (Dữ liệu của Lan với một nhóm tham chiếu)
Lấy A làm nhóm tham chiếu: các cột là $\mathbf{1}$ và các cột chỉ thị của B, C và D. Các hệ số bình phương tối thiểu là $21$, $4$, $1$ và $5$: trung bình của A và các hiệu của B, C và D so với nó. Mỗi hiệu có sai số chuẩn $\sqrt{3 \cdot \frac25} = 1.10$, và các thống kê $t$ là 3.65, 0.91 và 4.56 với 16 bậc tự do. Đây là ba trong sáu cặp của @ex:anova-lan-pairs, không hiệu chỉnh.
:::

## Các mô hình lồng nhau

::: proposition prop:anova-nested-models (Kiểm định F cho các mô hình lồng nhau)
Cho $\mathbf{Y} \sim \mathcal{N}(\boldsymbol\mu, \sigma^2 I_N)$, và cho $V_0 \subset V_1$ là các không gian con của $\mathbb{R}^N$ có số chiều $p_0 < p_1 < N$. Gọi $\operatorname{RSS}_0$ và $\operatorname{RSS}_1$ là các tổng bình phương phần dư của các phép khớp bình phương tối thiểu trong $V_0$ và $V_1$. Nếu $\boldsymbol\mu \in V_0$ thì
$$ F = \frac{(\operatorname{RSS}_0 - \operatorname{RSS}_1)/(p_1 - p_0)}{\operatorname{RSS}_1/(N - p_1)} \sim F(p_1 - p_0, N - p_1) . $$
:::

::: proof
Gọi $P_0$ và $P_1$ là các phép chiếu trực giao lên $V_0$ và $V_1$, tức các [[hat-matrix|ma trận mũ]] của hai phép khớp. Vì $V_0 \subset V_1$, $P_1 - P_0$ là phép chiếu trực giao lên $L = V_1 \cap V_0^{\perp}$, có số chiều $p_1 - p_0$. Theo định lý Pythagore,
$$ \operatorname{RSS}_0 = \lVert(I - P_0)\mathbf{Y}\rVert^2 = \lVert(P_1 - P_0)\mathbf{Y}\rVert^2 + \lVert(I - P_1)\mathbf{Y}\rVert^2 = \lVert(P_1 - P_0)\mathbf{Y}\rVert^2 + \operatorname{RSS}_1 . $$
Đặt $\mathbf{Z} = \frac{\mathbf{Y} - \boldsymbol\mu}{\sigma}$. Vì $\boldsymbol\mu \in V_0 \subset V_1$, cả hai phép chiếu đều biến $\boldsymbol\mu$ thành 0, nên $\operatorname{RSS}_0 - \operatorname{RSS}_1 = \sigma^2\lVert(P_1 - P_0)\mathbf{Z}\rVert^2$ và $\operatorname{RSS}_1 = \sigma^2\lVert(I - P_1)\mathbf{Z}\rVert^2$. Các không gian $L$ và $V_1^{\perp}$ trực giao với nhau. Theo @thm:sdist-projection-chi-squared, hai bình phương độ dài độc lập, có phân phối $\chi^2(p_1 - p_0)$ và $\chi^2(N - p_1)$, và $F$ có phân phối của @def:sdist-f.
:::

::: lean prop:anova-nested-models
:::

Với mô hình một nhân tố, $V_1$ là không gian sinh bởi các cột chỉ thị và $V_0$ là đường thẳng của $\mathbf{1}$, tức mô hình của $H_0$. Khi đó $\operatorname{RSS}_1 = \operatorname{SSW}$, $\operatorname{RSS}_0 = \operatorname{SST}$, và thống kê là $F$ của @thm:anova-f-null. Tỉ phần $\frac{\operatorname{SSB}}{\operatorname{SST}}$ là $R^2$ của @prop:ols-r2-decomposition: với dữ liệu của Lan, $\frac{85}{133} = 0.64$.

::: example ex:anova-minh-nested (Tương tác như một phép so sánh mô hình)
Với thiết kế $2 \times 3$ của Minh, mô hình trung bình ô có sáu cột chỉ thị và $\operatorname{RSS}_1 = 12$ với $12 - 6 = 6$ bậc tự do. Mô hình cộng tính $\mu + \alpha_i + \beta_j$ có ma trận thiết kế hạng $1 + 1 + 2 = 4$ và $\operatorname{RSS}_0 = 26$. Khi đó
$$ F = \frac{(26 - 12)/2}{12/6} = 3.5 , $$
chính là $F$ của tương tác trong @ex:anova-minh. Các bài kiểm thử Go đối chiếu cả hai tổng bình phương phần dư với một phép khớp hồi quy.
:::

Phép so sánh này không cần thiết kế cân bằng. Với các ô có cỡ khác nhau, kiểm định cho một nhân tố so sánh mô hình có nhân tố đó với mô hình không có nó. Câu trả lời có thể phụ thuộc vào việc những số hạng nào khác có mặt trong cả hai mô hình, như @pit:anova-unbalanced cảnh báo.

## Cầu nối sang Chương 12

Mọi kiểm định của chương này đều so sánh hai mô hình tuyến tính lồng nhau với sai số có phân phối chuẩn. Chương 12 phát biểu điều này cho mọi giả thuyết tuyến tính $C\boldsymbol\beta = 0$. Nó tìm phân phối của $F$ khi giả thuyết sai, một phân phối $F$ không trung tâm, và nó chứng minh định lý Cochran, định lý tách một tổng bình phương thành các phần độc lập. Khi đó các đường cong lực của @fig:anova-power có một công thức.

::: check chk:anova-regression
1. Một thiết kế một nhân tố có $k = 5$ nhóm và $N = 30$ đơn vị. Cho biết $p_0$, $p_1$ và số bậc tự do của $F$.
2. Với hệ số chặn và $k - 1$ cột chỉ thị, hệ số của nhóm 2 ước lượng đại lượng gì?
3. Hai mô hình lồng nhau cho $\operatorname{RSS}_0 = 50$ và $\operatorname{RSS}_1 = 40$ với $p_1 - p_0 = 2$ và $N - p_1 = 20$. Tìm $F$.
:::
