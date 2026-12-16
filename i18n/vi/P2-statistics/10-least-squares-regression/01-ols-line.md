---
title: Khớp một đường thẳng
source: content/P2-statistics/10-least-squares-regression/01-ols-line.md
source_hash: "665cc843"
translator: agent
reviewed_by: ""
---

Nhiều câu hỏi trong khoa học hỏi một đại lượng thay đổi thế nào theo một đại lượng khác. Một lò xo dài thêm bao nhiêu khi treo vật nặng hơn? Sản lượng của một thửa ruộng thay đổi bao nhiêu theo lượng phân bón? Câu trả lời đơn giản nhất là một đường thẳng. Mục này khớp đường thẳng đó, giải thích vì sao nó thoải hơn đám mây điểm, và viết ra mô hình mà phần còn lại của chương nghiên cứu.

## Đường bình phương tối thiểu

Ta quan sát $n$ cặp $(x_1, y_1), \dots, (x_n, y_n)$, và ta muốn một đường thẳng $y = a + bx$ đi gần tất cả các cặp đó. Với mỗi điểm, khoảng cách theo phương thẳng đứng $y_i - a - bx_i$ là sai số của đường thẳng tại điểm đó. Phương pháp bình phương tối thiểu chọn $a$ và $b$ sao cho tổng bình phương các sai số nhỏ nhất có thể:
$$ S(a, b) = \sum_{i=1}^n (y_i - a - bx_i)^2 . $$
A1 đã giải bài toán này (@def:regression-line). Ký hiệu $\bar x$ và $\bar y$ là các trung bình, và
$$ S_{xx} = \sum_{i=1}^n (x_i - \bar x)^2 , \qquad S_{xy} = \sum_{i=1}^n (x_i - \bar x)(y_i - \bar y) . $$
Khi các $x_i$ không bằng nhau hết, $S$ có đúng một điểm cực tiểu, tại
$$ \hat b = \frac{S_{xy}}{S_{xx}} , \qquad \hat a = \bar y - \hat b \bar x , $$ {#eq:ols-line}
theo @prop:regression-line. Đường thẳng đi qua điểm trung bình $(\bar x, \bar y)$, và tại điểm cực tiểu, tổng các sai số bằng 0.

::: example ex:ols-spring (Lò xo)
Lan treo các vật nặng từ 1 đến 5 kg vào một lò xo và đo độ giãn của nó, tính bằng centimét:

| khối lượng $x$ | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| độ giãn $y$ | 2 | 3 | 5 | 4 | 6 |

Ở đây $\bar x = 3$, $\bar y = 4$, $S_{xx} = 4 + 1 + 0 + 1 + 4 = 10$ và $S_{xy} = (-2)(-2) + (-1)(-1) + 0 + 0 + 2 \cdot 2 = 9$. Vậy $\hat b = 0.9$ và $\hat a = 4 - 0.9 \cdot 3 = 1.3$. Đường thẳng là $y = 1.3 + 0.9x$: mỗi kilôgam làm lò xo giãn thêm khoảng 0.9 cm. Các sai số của đường thẳng tại năm điểm là $-0.2, -0.1, 1.0, -0.9, 0.2$, và tổng bình phương của chúng là $1.9$.
:::

@fig:ols-residuals vẽ mỗi bình phương sai số thành diện tích của một hình vuông. Đường thẳng $y = 1 + x$ đi qua ba trong năm điểm, nhưng các hình vuông của nó có tổng diện tích 2, lớn hơn $1.9$. Một đường thẳng đi đúng qua nhiều điểm vẫn có thể tệ hơn theo nghĩa bình phương tối thiểu.

::: figure fig:ols-residuals {fig=p2-ols-residuals width=0.8}
Năm điểm của lò xo với hai đường thẳng. Mỗi đoạn thẳng đứng là sai số của đường thẳng tại một điểm, và hình vuông dựng trên nó có diện tích bằng bình phương sai số. (a) Đường bình phương tối thiểu, với tổng diện tích $1.9$. (b) Đường thẳng $y = 1 + x$, với tổng diện tích 2.
:::

## Hệ số tương quan và hiệu ứng hồi quy

Gọi $s_x$ và $s_y$ là độ lệch chuẩn của các giá trị $x$ và $y$, và $r$ là hệ số tương quan của chúng. Khi đó $S_{xy} = r\sqrt{S_{xx}S_{yy}}$, nên hệ số góc của @eq:ols-line là
$$ \hat b = r \, \frac{s_y}{s_x} . $$
Viết đường thẳng theo đơn vị chuẩn, $u = \frac{x - \bar x}{s_x}$ và $v = \frac{y - \bar y}{s_y}$. Nó trở thành $v = ru$. Một điểm nằm trên trung bình một độ lệch chuẩn theo $x$ có giá trị $y$ dự đoán chỉ nằm trên trung bình $r$ độ lệch chuẩn theo $y$. Vì $|r| \le 1$, theo đơn vị chuẩn, giá trị dự đoán luôn gần trung bình hơn giá trị xuất phát. Đây là hiệu ứng hồi quy, và nó đã đặt tên cho phương pháp.

Đường SD $v = u$, với hệ số góc $\frac{s_y}{s_x}$, đi theo trục dài của đám mây điểm khi hai độ lệch chuẩn bằng nhau. Đó là đường nét đứt của @fig:ols-opening. Với những người cha cao ở bên phải hình, phần lớn con trai nằm dưới đường SD, vì chiều cao trung bình của họ thấp hơn. Đường bình phương tối thiểu đi qua các trung bình này. Trong dữ liệu của Galton, độ lệch của con cái so với trung bình bằng trung bình hai phần ba độ lệch của cha mẹ chúng [@galton1886].

::: pitfall pit:ols-regression-fallacy (Hiệu ứng hồi quy không phải là một nguyên nhân)
Tom cho 200 học sinh làm một bài kiểm tra và phụ đạo 20 em có điểm thấp nhất. Ở bài kiểm tra thứ hai, điểm trung bình của các em tăng lên. Điều này không chứng minh rằng việc phụ đạo có ích. Điểm số một phần là năng lực và một phần là may rủi, và những điểm thấp nhất của bài đầu tiên gồm nhiều học sinh gặp không may, những em sẽ làm tốt hơn ở bài thứ hai mà không cần giúp đỡ. Một nghiên cứu công bằng cần một nhóm học sinh điểm thấp không được phụ đạo, chọn một cách ngẫu nhiên.
:::

## Mô hình

Cho đến giờ, đường thẳng chỉ là một bản tóm tắt dữ liệu. Để hỏi hệ số góc khớp được có thể cách giá trị thật bao xa, ta cần một mô hình cho dữ liệu. Mô hình hồi quy tuyến tính đơn nói rằng
$$ Y_i = \beta_0 + \beta_1 x_i + \varepsilon_i , \qquad i = 1, \dots, n , $$
trong đó $\beta_0$ và $\beta_1$ là các số chưa biết, các $x_i$ là các số đã biết, và các sai số $\varepsilon_i$ là ngẫu nhiên với kỳ vọng 0, cùng phương sai $\sigma^2$ và không tương quan với nhau. Đường thẳng $y = \beta_0 + \beta_1 x$ là đường thẳng thật, cho kỳ vọng của $Y$ tại mỗi $x$. Đường khớp $\hat\beta_0 + \hat\beta_1 x$ của @eq:ols-line là một ước lượng của nó.

Mô hình coi các $x_i$ là cố định. Trong thí nghiệm của Lan, cô chọn các vật nặng, nên điều này là tự nhiên. Khi các $x_i$ là ngẫu nhiên, như chiều cao của những người cha, ta dùng mô hình cho phân phối của $Y$ với điều kiện các $x_i$ quan sát được. Khi đó mọi kết quả của chương này đúng với điều kiện $x_1, \dots, x_n$.

Ba điều kiện về sai số có vai trò khác nhau. Kỳ vọng 0 nói rằng quan hệ thật là một đường thẳng. Phương sai bằng nhau và không tương quan làm cho ước lượng bình phương tối thiểu là một lựa chọn tốt, và cho các công thức đơn giản của @sec:ols-moments. @sec:ols-inference thêm một điều kiện thứ tư, sai số có phân phối chuẩn, và thu được các khoảng chính xác.

::: example ex:ols-spring-model (Mô hình nói gì về lò xo)
Với lò xo, mô hình nói rằng độ giãn trung bình dưới vật nặng $x$ kg là $\beta_0 + \beta_1 x$, và các số đo phân tán quanh giá trị trung bình này với cùng một độ phân tán dưới mỗi vật nặng. Định luật Hooke dự đoán $\beta_0 = 0$. Hệ số khớp được $\hat\beta_0 = 1.3$ khác 0. Với năm số đo, đó là một khác biệt thật hay chỉ là ngẫu nhiên? @ex:ols-spring-interval trả lời bằng một khoảng.
:::

::: check chk:ols-line
1. Cho các điểm $(0, 1)$, $(1, 3)$ và $(2, 2)$. Tìm đường bình phương tối thiểu.
2. Chiều cao của cha và con trai có $r = 0.5$ và các độ lệch chuẩn bằng nhau. Một người cha cao hơn trung bình của những người cha 14 cm. Chiều cao dự đoán của con trai ông, so với trung bình của những người con trai, là bao nhiêu?
3. Vì sao đường bình phương tối thiểu của $y$ theo $x$ đi qua $(\bar x, \bar y)$?
:::
