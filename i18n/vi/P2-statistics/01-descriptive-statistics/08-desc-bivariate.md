---
title: Hai biến
source: content/P2-statistics/01-descriptive-statistics/08-desc-bivariate.md
source_hash: "3171c681"
translator: agent
reviewed_by: ""
---

Thường thì mỗi đơn vị của một nghiên cứu cho hai số: chiều cao và cân nặng của một người, hay giấc ngủ của một bệnh nhân với mỗi loại trong hai loại thuốc. Dữ liệu là các cặp $(x_1, y_1), \ldots, (x_n, y_n)$, và mô hình là một mẫu độc lập cùng phân phối gồm các cặp ngẫu nhiên $(X_i, Y_i)$ từ một phân phối đồng thời. Hai số của một cặp có thể phụ thuộc vào nhau; các cặp khác nhau thì độc lập. Hình vẽ đầu tiên là biểu đồ phân tán, mỗi cặp một điểm.

## Hiệp phương sai mẫu và hệ số tương quan mẫu

Các số tóm tắt của một biến được chuyển sang cho mỗi tọa độ. Một số tóm tắt mới đo cách hai biến cùng biến thiên.

Hiệp phương sai mẫu và hệ số tương quan mẫu là
$$ s_{xy} = \frac{1}{n - 1} \sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y}) , \qquad r = \frac{s_{xy}}{s_x s_y} , $$
trong đó $s_x$ và $s_y$ là các độ lệch chuẩn mẫu của hai tọa độ. Số $r$ là hệ số tương quan của S22. Nó cũng là [[correlation|hệ số tương quan]] của P1 cho phân phối đồng thời thực nghiệm, phân phối đặt khối lượng $\frac1n$ tại mỗi điểm dữ liệu, vì các thừa số $\frac{1}{n-1}$ triệt tiêu trong tỉ số. Vậy các quy tắc của P1 đúng cho nó: $-1 \le r \le 1$, và $r = \pm 1$ đúng khi mọi điểm nằm trên một đường thẳng không nằm ngang và không thẳng đứng (@prop:correlation-bounds).

Các sự kiện về phương sai mẫu cũng được chuyển sang. Chứng minh của @prop:desc-variance-identity, với tích thay cho bình phương, cho
$$ \sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y}) = \sum_{i=1}^n x_i y_i - n \bar{x} \bar{y} , \qquad \mathbb{E}[S_{XY}] = \operatorname{Cov}(X, Y) , $$
trong đó $S_{XY}$ là phiên bản ngẫu nhiên của $s_{xy}$. Nếu $X$ và $Y$ có phương sai hữu hạn, luật mạnh áp dụng cho $X_i$, $Y_i$, $X_i^2$, $Y_i^2$ và $X_i Y_i$ cho thấy $r$ hội tụ hầu chắc chắn về hệ số tương quan $\rho$ của phân phối đồng thời. Phương pháp Welford mở rộng được cho hiệp phương sai, với phép cập nhật $C_k = C_{k-1} + (x - m^x_{k-1})(y - m^y_k)$.

::: example ex:desc-sleep-pairs (Hai cột của dữ liệu giấc ngủ)
Với mỗi bệnh nhân, bảng của Student cho số giờ ngủ thêm với thuốc thứ nhất,
$$ 0.7, \; -1.6, \; -0.2, \; -1.2, \; -0.1, \; 3.4, \; 3.7, \; 0.8, \; 0.0, \; 2.0 , $$
và với thuốc thứ hai,
$$ 1.9, \; 0.8, \; 1.1, \; 0.1, \; -0.1, \; 4.4, \; 5.5, \; 1.6, \; 4.6, \; 3.4 . $$
Các trung bình là 0.75 và 2.33, và các phương sai mẫu là 3.201 và 4.009. Hiệp phương sai mẫu là 2.848, nên $r = \frac{2.848}{1.789 \cdot 2.002} = 0.795$. Một bệnh nhân ngủ nhiều hơn với một loại thuốc có xu hướng ngủ nhiều hơn với loại kia.

Các hiệu số của Mục 1 có phương sai mẫu $3.201 + 4.009 - 2 \cdot 2.848 = 1.513$, theo quy tắc cho phương sai của một hiệu. Nếu không có hiệp phương sai dương, nó sẽ là 7.21. Đây là lý do nghiên cứu cho mỗi bệnh nhân dùng cả hai loại thuốc: phép so sánh trong cùng một bệnh nhân loại bỏ những khác biệt lớn giữa các bệnh nhân.
:::

## Ma trận hiệp phương sai mẫu

Với $d$ biến, dữ liệu tạo thành [[data-matrix|ma trận dữ liệu]] $X$ của A1, với $n$ hàng và $d$ cột. Gọi $X_c$ là [[centred-data|dữ liệu đã quy tâm]], với trung bình của mỗi cột được trừ đi. [[sample-covariance|Ma trận hiệp phương sai mẫu]]
$$ S = \frac{1}{n - 1} X_c^\top X_c $$
có $s_{jj}$, phương sai mẫu của cột $j$, trên đường chéo và các hiệp phương sai mẫu ở ngoài đường chéo. Nó đối xứng và nửa xác định dương, vì $v^\top S v = \frac{1}{n-1} \lVert X_c v \rVert^2 \ge 0$. Số $v^\top S v$ là phương sai mẫu của biến tổ hợp $\sum_j v_j x_{ij}$. A1 tìm các hướng có phương sai lớn nhất dưới dạng các vectơ riêng của $S$, các thành phần chính. Chương 12 dùng $S$ cho mô hình tuyến tính chuẩn.

## Hệ số tương quan không phải là tất cả

Một hệ số tương quan là một con số, và những đám điểm có hình dạng khác nhau có thể cho cùng một con số. Frank Anscombe dựng bốn tập gồm 11 cặp có cùng các trung bình, cùng các phương sai và cùng hệ số tương quan 0.816 [@anscombe1973]. Một tập là một đám điểm tuyến tính. Một tập là một đường cong trơn không có nhiễu. Một tập là một đường thẳng hoàn hảo trừ một điểm. Trong một tập, mười điểm có cùng $x$ và một điểm duy nhất nằm xa tạo ra hệ số tương quan. Các số tóm tắt không phân biệt được các tập này, còn các biểu đồ phân tán thì phân biệt được.

::: pitfall pit:desc-zero-correlation (Hệ số tương quan bằng không, phụ thuộc mạnh)
Cho $x$ nhận các giá trị $-2, -1, 0, 1, 2$ và cho $y = x^2$. Khi đó $\bar{x} = 0$ và $\sum x_i y_i = \sum x_i^3 = 0$, nên $r = 0$. Nhưng $y$ là một hàm của $x$. Hệ số tương quan đo mức độ các điểm gần một đường thẳng, và một parabol không phải là một đường thẳng. Hãy xem biểu đồ phân tán trước khi bạn tin vào $r$.
:::

Các nhóm bên trong dữ liệu có thể đảo ngược một hệ số tương quan. S22 đã gặp điều này dưới tên nghịch lý Simpson cho các tỉ lệ. Điều tương tự xảy ra với $r$: trong mỗi nhóm của hai nhóm, $y$ có thể giảm khi $x$ tăng, trong khi dữ liệu gộp, với một nhóm cao hơn ở cả hai tọa độ, cho thấy $y$ tăng theo $x$. Một số tóm tắt của dữ liệu gộp mô tả dữ liệu gộp. Nó không nói điều gì xảy ra bên trong mỗi nhóm.

::: check chk:desc-bivariate
1. Tìm $s_{xy}$ và $r$ cho các cặp $(1, 2)$, $(2, 1)$, $(3, 4)$, $(4, 3)$.
2. Nếu mỗi $y_i$ được thay bằng $a + b y_i$ với $b < 0$, điều gì xảy ra với $s_{xy}$ và với $r$?
3. Chứng minh rằng $\frac{1}{n-1} \sum_i \bigl( (x_i - \bar{x}) - (y_i - \bar{y}) \bigr)^2 = s_x^2 + s_y^2 - 2 s_{xy}$.
:::
