---
title: Thành phần chính
source: content/A1-linear-algebra/14-data-pca/03-principal-components.md
source_hash: "ff55deff"
translator: agent
reviewed_by: ""
---

Một đặc trưng là một hướng trong $\mathbb{R}^d$, một cột của ma trận đơn vị. Mỗi vectơ đơn vị $\mathbf{w}$ cho một đặc trưng mới, là một tổ hợp của các đặc trưng cũ: mẫu thứ $i$ nhận số $(\mathbf{x}_i - \mathbf{m}) \cdot \mathbf{w}$. Số này là độ dài có dấu của hình chiếu của điểm đã quy tâm lên đường thẳng của $\mathbf{w}$. Với dữ liệu hoa diên vĩ, $\mathbf{w} = (0, 0, 1, 1)/\sqrt2$ gộp chiều dài và chiều rộng cánh hoa thành một số, một kiểu kích thước của cánh hoa.

Ta được $N$ số mới, tạo thành vectơ $X_c\mathbf{w}$. Tổng các thành phần của vectơ này bằng 0, vì $\mathbf{1}^{\mathsf T}X_c\mathbf{w} = 0$. Vậy trung bình của chúng bằng 0, và theo @eq:pca-variance, phương sai của chúng là
$$ \frac{\lVert X_c\mathbf{w} \rVert^2}{N - 1} = \mathbf{w}^{\mathsf T}S\mathbf{w} . $$ {#eq:pca-variance-direction}
Đây là số xuất hiện trong chứng minh của @thm:covariance-psd. Dạng toàn phương của $S$ cho phương sai của dữ liệu theo mọi hướng. Với năm điểm và $\mathbf{w} = (\cos\theta, \sin\theta)$,
$$ \mathbf{w}^{\mathsf T}S\mathbf{w} = 5\cos^2\theta + 8\cos\theta\sin\theta + 5\sin^2\theta = 5 + 4\sin 2\theta . $$
Nó lớn nhất, bằng 9, tại $\theta = 45°$, và nhỏ nhất, bằng 1, tại $\theta = 135°$. @fig:variance-direction vẽ hàm này.

::: figure fig:variance-direction {fig=a1-variance-direction width=0.85}
(a) Năm điểm đã quy tâm, và với mỗi hướng $\mathbf{w} = (\cos\theta, \sin\theta)$, một điểm cách gốc tọa độ một khoảng $\mathbf{w}^{\mathsf T}S\mathbf{w}/3$ theo các hướng $\pm\mathbf{w}$. Đường cong có hình hạt lạc. Nó vươn xa nhất theo $(1, 1)$, nơi phương sai bằng 9, và ít xa nhất theo $(-1, 1)$, nơi phương sai bằng 1. (b) Phương sai $5 + 4\sin 2\theta$ theo $\theta$, khi góc này đi từ $0°$ đến $180°$.
:::

Hướng có phương sai lớn nhất là hướng mà theo đó các điểm khác nhau nhiều nhất. Để tìm nó, ta cực đại hóa $\mathbf{w}^{\mathsf T}S\mathbf{w}$ trên các vectơ đơn vị. Đây là bài toán Rayleigh của Chương 12, và @thm:rayleigh giải nó: giá trị lớn nhất là trị riêng lớn nhất của $S$, đạt tại một vectơ riêng. Các vectơ riêng còn lại giải cùng bài toán đó với các điều kiện ràng buộc.

::: theorem thm:pca-variance (Phương sai theo một hướng)
Cho $S$ là ma trận hiệp phương sai của một ma trận dữ liệu, với các trị riêng $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_d \ge 0$ và các vectơ riêng trực chuẩn $\mathbf{w}_1, \dots, \mathbf{w}_d$. Phương sai của dữ liệu theo một vectơ đơn vị $\mathbf{w}$ là $\mathbf{w}^{\mathsf T}S\mathbf{w}$, và

1. giá trị lớn nhất của nó trên mọi vectơ đơn vị là $\lambda_1$, đạt tại $\mathbf{w} = \mathbf{w}_1$;
2. với $k = 2, \dots, d$, giá trị lớn nhất của nó trên các vectơ đơn vị vuông góc với $\mathbf{w}_1, \dots, \mathbf{w}_{k-1}$ là $\lambda_k$, đạt tại $\mathbf{w} = \mathbf{w}_k$.
:::

::: proof
Câu đầu tiên là @eq:pca-variance-direction. Theo @thm:covariance-psd và định lý phổ, các trị riêng là số thực không âm, và $S = W\Lambda W^{\mathsf T}$ với ma trận trực giao $W = [\mathbf{w}_1 \cdots \mathbf{w}_d]$. Đặt $\mathbf{y} = W^{\mathsf T}\mathbf{w}$, khi đó $y_j = \mathbf{w}_j \cdot \mathbf{w}$. Theo @cor:principal-axes,
$$ \mathbf{w}^{\mathsf T}S\mathbf{w} = \lambda_1y_1^2 + \dots + \lambda_dy_d^2 , $$
và $y_1^2 + \dots + y_d^2 = \lVert \mathbf{w} \rVert^2 = 1$ vì $W^{\mathsf T}$ bảo toàn độ dài. Nếu $\mathbf{w}$ vuông góc với $\mathbf{w}_1, \dots, \mathbf{w}_{k-1}$ thì $y_1 = \dots = y_{k-1} = 0$, và
$$ \mathbf{w}^{\mathsf T}S\mathbf{w} = \lambda_ky_k^2 + \dots + \lambda_dy_d^2 \le \lambda_k(y_k^2 + \dots + y_d^2) = \lambda_k . $$
Tại $\mathbf{w} = \mathbf{w}_k$, vectơ $\mathbf{y}$ là $\mathbf{e}_k$, và giá trị bằng $\lambda_k$. Với $k = 1$ thì không có điều kiện ràng buộc, và đó là phần 1.
:::

::: lean thm:pca-variance
:::

::: definition def:principal-direction (Hướng chính)
Cho $S$ là ma trận hiệp phương sai của một ma trận dữ liệu, với các trị riêng $\lambda_1 \ge \dots \ge \lambda_d$ và các vectơ riêng trực chuẩn $\mathbf{w}_1, \dots, \mathbf{w}_d$. Vectơ $\mathbf{w}_k$ được gọi là **hướng chính** thứ $k$ của dữ liệu, và $\lambda_k$ là phương sai theo hướng đó.
:::

::: lean def:principal-direction
:::

Nhiều sách gọi $\mathbf{w}_k$ là thành phần chính thứ $k$. Một số sách khác dùng tên này cho đặc trưng mới ở định nghĩa tiếp theo; vì vậy ta tránh dùng tên này. Khi các trị riêng phân biệt, mỗi $\mathbf{w}_k$ là duy nhất, sai khác một dấu. Khi hai trị riêng bằng nhau, mọi cơ sở trực chuẩn của không gian riêng của chúng đều dùng được, và các hướng không duy nhất.

::: definition def:principal-score (Điểm thành phần chính)
Cho $\mathbf{w}_1, \dots, \mathbf{w}_d$ là các hướng chính của một ma trận dữ liệu $X$ có trung bình $\mathbf{m}$. Số $z_{ik} = (\mathbf{x}_i - \mathbf{m}) \cdot \mathbf{w}_k$ được gọi là **điểm thành phần chính** của mẫu $i$ theo hướng $k$. Vectơ các điểm thành phần chính theo hướng $k$ là $\mathbf{z}_k = X_c\mathbf{w}_k$, và ma trận gồm mọi điểm thành phần chính là $Z = X_cW$.
:::

::: lean def:principal-score
:::

Các điểm thành phần chính là tọa độ của các điểm đã quy tâm trong cơ sở trực chuẩn $\mathbf{w}_1, \dots, \mathbf{w}_d$. Vì $W$ trực giao nên $X_c = ZW^{\mathsf T}$, và mỗi điểm đã quy tâm là $\mathbf{x}_i - \mathbf{m} = z_{i1}\mathbf{w}_1 + \dots + z_{id}\mathbf{w}_d$. Các trục mới còn một tính chất nữa: điểm thành phần chính trên hai trục khác nhau có hiệp phương sai bằng 0. Thật vậy, mỗi cột điểm thành phần chính có tổng bằng 0, và ma trận hiệp phương sai của chúng là
$$ \frac{1}{N - 1}Z^{\mathsf T}Z = W^{\mathsf T}\Bigl(\frac{1}{N - 1}X_c^{\mathsf T}X_c\Bigr)W = W^{\mathsf T}SW = \Lambda . $$ {#eq:pca-scores-uncorrelated}
Trong các trục cũ, các đặc trưng chồng lấn lên nhau: chiều dài cánh hoa và chiều dài đài hoa của một bông hoa kể phần nào cùng một câu chuyện. Trong các trục mới, không điểm thành phần chính nào chứa một phần tuyến tính của điểm thành phần chính khác. @exr:pca-uncorrelated chỉ ra rằng, khi các trị riêng phân biệt, chỉ các hướng chính mới có tính chất này.

::: example ex:pca-five-directions
Với năm điểm, $S = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$ có các trị riêng 9 và 1, với $\mathbf{w}_1 = (1, 1)/\sqrt2$ và $\mathbf{w}_2 = (-1, 1)/\sqrt2$. Các hàng của $X_c$ là $(-3, -3)$, $(-1, -1)$, $(0, 0)$, $(1, 3)$, $(3, 1)$, nên
$$ \mathbf{z}_1 = \tfrac{1}{\sqrt2}(-6, -2, 0, 4, 4), \qquad \mathbf{z}_2 = \tfrac{1}{\sqrt2}(0, 0, 0, 2, -2) . $$
Kiểm tra: $\lVert \mathbf{z}_1 \rVert^2/4 = 72/8 = 9$ và $\lVert \mathbf{z}_2 \rVert^2/4 = 8/8 = 1$, đúng là hai trị riêng, và $\mathbf{z}_1 \cdot \mathbf{z}_2 = 0$.
:::

@fig:projection-scores biểu diễn các điểm thành phần chính bằng độ dài. Điểm thành phần chính $z_{i1}$ là khoảng cách có dấu từ trung bình đến chân đường vuông góc hạ từ điểm $i$ xuống đường thẳng của $\mathbf{w}_1$. Điểm thành phần chính thứ hai $z_{i2}$ là độ dài của đường vuông góc đó, kèm theo dấu. Theo định lý Pythagore, $z_{i1}^2 + z_{i2}^2 = \lVert \mathbf{x}_i - \mathbf{m} \rVert^2$. Cách tách này sẽ trở lại ở @sec:best-subspace.

::: figure fig:projection-scores {fig=a1-projection-scores width=0.7}
Năm điểm đã quy tâm và đường thẳng của $\mathbf{w}_1 = (1, 1)/\sqrt2$. Mỗi điểm được nối với hình chiếu của nó trên đường thẳng. Các hình chiếu nằm tại các điểm thành phần chính thứ nhất $-3\sqrt2$, $-\sqrt2$, $0$, $2\sqrt2$, $2\sqrt2$, và độ dài các đoạn nối là độ lớn $0$, $0$, $0$, $\sqrt2$, $\sqrt2$ của các điểm thành phần chính thứ hai.
:::

## Mỗi hướng giải thích được bao nhiêu

Vì $W$ trực giao nên $\operatorname{tr}\Lambda = \operatorname{tr}(W^{\mathsf T}SW) = \operatorname{tr} S$ (@exr:pca-trace). Vậy tổng các trị riêng bằng phương sai toàn phần: các trục mới chia nhau cùng một tổng đó, thành các phần giảm dần.

::: definition def:explained-variance (Phương sai giải thích được)
Cho $\lambda_1 \ge \dots \ge \lambda_d$ là các trị riêng của ma trận hiệp phương sai $S$, với $\operatorname{tr} S > 0$. Số $\lambda_k$ được gọi là **phương sai giải thích được** của hướng $k$, và tỉ lệ của nó trong tổng là $\lambda_k/(\lambda_1 + \dots + \lambda_d)$. Với $k$ hướng đầu tiên, tỉ lệ giải thích được là $(\lambda_1 + \dots + \lambda_k)/\operatorname{tr} S$.
:::

::: lean def:explained-variance
:::

Với năm điểm, hướng thứ nhất giải thích được $9/10 = 90\%$ phương sai toàn phần. Nếu thay mỗi điểm bằng hình chiếu của nó lên đường thẳng của $\mathbf{w}_1$, bạn giữ một số cho mỗi điểm thay vì hai số, và giữ được 90% phương sai. Dữ liệu nhiều chiều thường cũng như vậy: một vài hướng giải thích được phần lớn phương sai, và các điểm thành phần chính theo các hướng này là một bản tóm tắt ngắn của mỗi mẫu. Một quy tắc thường dùng là giữ $k$ nhỏ nhất mà tỉ lệ đạt tới một mức cho trước, chẳng hạn 90% hoặc 95%. Một quy tắc khác vẽ các tỉ lệ theo $k$ và dừng ở chỗ đường cong trở nên phẳng. @sec:iris áp dụng cả hai quy tắc.

::: pitfall pit:pca-sign
Một chương trình có thể trả về $-\mathbf{w}_k$ thay vì $\mathbf{w}_k$, và khi đó mọi điểm thành phần chính theo hướng $k$ đổi dấu. Cả hai câu trả lời đều đúng. Nếu bạn so sánh kết quả của hai chương trình, hoặc của một chương trình trên hai phiên bản của dữ liệu, hãy cố định trước một quy tắc về dấu. Gói Go của chương này chọn dấu sao cho thành phần lớn nhất của mỗi $\mathbf{w}_k$ là số dương.
:::

::: check chk:pca-principal
1. Một ma trận hiệp phương sai là $\begin{bmatrix} 3 & 0 \\ 0 & 7 \end{bmatrix}$. Hãy cho biết các hướng chính, phương sai theo các hướng đó, và tỉ lệ của hướng thứ nhất.
2. Với năm điểm, tìm phương sai theo $\mathbf{w} = (1, 0)$ và theo $\mathbf{w} = (3, 4)/5$, rồi so sánh chúng với 9.
3. Một ma trận hiệp phương sai cỡ $3 \times 3$ có các trị riêng 5, 3 và 2. Hai hướng đầu tiên giải thích được tỉ lệ bao nhiêu?
:::
