---
title: Mô hình tuyến tính
source: content/P2-statistics/10-least-squares-regression/02-ols-model.md
source_hash: "2d0fe0d0"
translator: agent
reviewed_by: ""
---

Một đường thẳng với một đầu vào là quá nhỏ với phần lớn dữ liệu. Cân nặng của một con cá phụ thuộc vào chiều dài và tuổi của nó; giá của một căn hộ phụ thuộc vào diện tích, tầng và quận của nó. Ma trận xử lý tất cả các trường hợp này cùng một lúc. Mô hình của mục này chứa đường thẳng, đa thức, các nhóm và các tổ hợp của chúng, và phần còn lại của chương xử lý chúng bằng cùng một bộ công thức.

## Mô hình ở dạng ma trận

::: definition def:ols-linear-model (Mô hình hồi quy tuyến tính)
Cho $X$ là một ma trận $n \times p$ đã biết có hạng $p$, với $p < n$. **Mô hình hồi quy tuyến tính** nói rằng vectơ ngẫu nhiên $\mathbf{Y}$ của $\mathbb{R}^n$ thỏa mãn
$$ \mathbf{Y} = X\boldsymbol{\beta} + \boldsymbol{\varepsilon} , \qquad E\boldsymbol{\varepsilon} = \mathbf{0} , \qquad \operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 I_n , $$
trong đó $\boldsymbol{\beta} \in \mathbb{R}^p$ và $\sigma^2 > 0$ là các tham số chưa biết. Mô hình có sai số phân phối chuẩn khi thêm vào đó $\boldsymbol{\varepsilon} \sim \mathcal{N}_n(\mathbf{0}, \sigma^2 I_n)$.
:::

::: lean def:ols-linear-model
:::

Điều kiện $\operatorname{Cov}\boldsymbol{\varepsilon} = \sigma^2 I_n$ là dạng ma trận của “phương sai bằng nhau và không tương quan” (xem [[covariance-matrix|ma trận hiệp phương sai]]). Hàng $i$ của mô hình là $Y_i = \mathbf{x}_i^{\mathsf T}\boldsymbol{\beta} + \varepsilon_i$, trong đó $\mathbf{x}_i^{\mathsf T}$ là hàng $i$ của $X$. Vậy kỳ vọng của $Y_i$ là một tổ hợp tuyến tính của các số trong hàng $i$, với cùng các trọng số $\beta_1, \dots, \beta_p$ cho mọi hàng.

::: definition def:ols-design-matrix (Ma trận thiết kế)
Ma trận $X$ của @def:ols-linear-model là **ma trận thiết kế**. Các cột của nó là các biến hồi quy, và các hàng $\mathbf{x}_1^{\mathsf T}, \dots, \mathbf{x}_n^{\mathsf T}$ của nó mô tả $n$ quan sát. Một cột toàn số 1 là cột hệ số chặn, và hệ số của nó là hệ số chặn.
:::

::: lean def:ols-design-matrix
:::

Với mô hình đơn của @sec:ols-line, $p = 2$, và ma trận thiết kế có các hàng $(1, x_i)$. Khi đó điều kiện $\operatorname{rank} X = p$ nói rằng các $x_i$ không bằng nhau hết. Trong trường hợp tổng quát, nó nói rằng không có cột nào là tổ hợp của các cột khác. Không có điều kiện này, hai vectơ $\boldsymbol{\beta}$ khác nhau cho cùng một kỳ vọng $X\boldsymbol{\beta}$, và dữ liệu không thể phân biệt chúng.

Chữ tuyến tính nói về các tham số, không nói về các biến hồi quy. Các cột của $X$ có thể là bất kỳ hàm đã biết nào của các đầu vào: $x^2$, $\ln x$, $\sin x$, hay tích của hai đầu vào. Mô hình là tuyến tính vì kỳ vọng tuyến tính theo $\boldsymbol{\beta}$.

## Các số hạng đa thức

Một đường cong uốn một lần thường có thể được khớp bằng một parabol. Ma trận thiết kế có thêm một cột thứ ba: các hàng là $(1, x_i, x_i^2)$, và mô hình là $Y_i = \beta_0 + \beta_1 x_i + \beta_2 x_i^2 + \varepsilon_i$.

::: example ex:ols-anscombe-two (Một đường cong mà đường thẳng bỏ lỡ)
Tập thứ hai trong bốn tập dữ liệu của Anscombe [@anscombe1973] có $x = 4, 5, \dots, 14$ theo một thứ tự nào đó, và các giá trị $y$ nằm trên một vòm trơn. Đường bình phương tối thiểu là $y = 3.00 + 0.500x$. Các sai số của nó dương ở giữa và âm ở hai đầu. Parabol bình phương tối thiểu là
$$ y = -5.9957 + 2.7808x - 0.12671x^2 , $$
và mọi sai số của nó đều nhỏ hơn $0.003$ về độ lớn. Dữ liệu nằm trên một parabol, được làm tròn đến hai chữ số thập phân.
:::

@fig:ols-residual-plot cho thấy cách tìm một đường cong như vậy. Vẽ các sai số của phép khớp theo $x$, ta được một biểu đồ phần dư. Nếu mô hình đúng, các sai số phân tán quanh 0 mà không có quy luật nào. Một hình vòm trong biểu đồ nói rằng kỳ vọng không phải là một đường thẳng, và một số hạng bình phương xóa bỏ hình vòm đó.

::: figure fig:ols-residual-plot {fig=p2-ols-residual-plot width=0.8}
Tập dữ liệu thứ hai của Anscombe. (a) Dữ liệu cùng đường bình phương tối thiểu và parabol bình phương tối thiểu. (b) Các sai số của đường thẳng tạo thành một hình vòm. (c) Các sai số của parabol đều gần 0.
:::

## Các cột chỉ thị và các tương tác

Một biến hồi quy có thể đánh dấu một nhóm. Một **biến hồi quy chỉ thị** là một cột có phần tử 1 với các quan sát trong một nhóm và 0 với các quan sát còn lại. Hệ số của nó là hiệu giữa trung bình của nhóm và trung bình của các quan sát còn lại, khi các biến hồi quy khác được giữ cố định.

::: example ex:ols-indicator (Hai nhóm như một hồi quy)
Ana trồng sáu cây con: ba cây không bón phân, với chiều cao 4, 5 và 6 cm, và ba cây có bón phân, với chiều cao 7, 8 và 9 cm. Đặt $d_i = 1$ với cây con được bón phân và $d_i = 0$ với cây còn lại, rồi khớp $Y_i = \beta_0 + \beta_1 d_i + \varepsilon_i$. Với $n_1 = 3$ cây được bón phân trong $n = 6$ cây,
$$ X^{\mathsf T}X = \begin{bmatrix} 6 & 3 \\ 3 & 3 \end{bmatrix} , \qquad X^{\mathsf T}\mathbf{y} = \begin{bmatrix} 39 \\ 24 \end{bmatrix} , $$
và hệ phương trình chuẩn cho $\hat\beta_0 = 5$ và $\hat\beta_1 = 3$. Hệ số chặn là trung bình của các cây không bón phân, và hệ số góc là hiệu của hai trung bình. Một hồi quy với một biến chỉ thị so sánh hai nhóm.
:::

Khi có nhiều nhóm hơn, dùng một biến chỉ thị cho mỗi nhóm trừ một nhóm, gọi là nhóm tham chiếu. Khi đó mỗi hệ số là hiệu giữa một nhóm và nhóm tham chiếu. Chương 11 phát triển cách nhìn này về phân tích phương sai.

Một tương tác cho phép tác động của một biến hồi quy phụ thuộc vào một biến khác. Với các đầu vào $x$ và $d$, mô hình
$$ Y_i = \beta_0 + \beta_1 x_i + \beta_2 d_i + \beta_3 x_i d_i + \varepsilon_i $$
có cột $x_i d_i$. Trong nhóm $d = 0$, đường thẳng là $\beta_0 + \beta_1 x$, và trong nhóm $d = 1$, nó là $(\beta_0 + \beta_2) + (\beta_1 + \beta_3)x$. Vậy $\beta_3$ là hiệu của hai hệ số góc. Khớp mô hình này cho cùng các đường thẳng như khi khớp riêng từng nhóm, nhưng với một ước lượng của $\sigma^2$ từ cả hai nhóm.

::: example ex:ols-interaction (Hai đường thẳng với hệ số góc khác nhau)
Kenji đo sự tăng trưởng của một loại cây ở các nhiệt độ $x = 15, 20, 25$ °C trên hai loại đất, mỗi nhiệt độ trên mỗi loại đất một cây. Ma trận thiết kế có sáu hàng. Ba hàng với loại đất có $d = 0$ là $(1, x, 0, 0)$, và ba hàng với $d = 1$ là $(1, x, 1, x)$. Nó có hạng 4, vì hai cột đầu và hai cột cuối, mỗi cặp cho một đường thẳng qua ba điểm phân biệt.
:::

::: pitfall pit:ols-dummy-trap (Thừa một biến chỉ thị)
Với một hệ số chặn và $k$ nhóm, đừng dùng $k$ biến chỉ thị. Mỗi hàng có đúng một biến chỉ thị bằng 1, nên $k$ cột chỉ thị cộng lại bằng cột hệ số chặn. Khi đó $X$ có hạng nhỏ hơn $p$, và các hệ số không được xác định. Hãy dùng $k - 1$ biến chỉ thị, hoặc bỏ hệ số chặn.
:::

::: check chk:ols-model
1. Viết ma trận thiết kế cho mô hình $Y_i = \beta_0 + \beta_1 x_i + \beta_2 x_i^2 + \varepsilon_i$ với $x = -1, 0, 1, 2$. Hạng của nó là bao nhiêu?
2. Trong @ex:ols-indicator, các giá trị khớp của sáu cây là bao nhiêu?
3. Mô hình $Y_i = \beta_0 e^{\beta_1 x_i} + \varepsilon_i$ có phải là một mô hình hồi quy tuyến tính không? Còn $Y_i = \beta_0 + \beta_1 e^{x_i} + \varepsilon_i$ thì sao?
:::
