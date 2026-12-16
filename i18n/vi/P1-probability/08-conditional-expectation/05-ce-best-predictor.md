---
title: Dự đoán tốt nhất
source: content/P1-probability/08-conditional-expectation/05-ce-best-predictor.md
source_hash: "0bc8bdae"
translator: agent
reviewed_by: ""
---

Bạn phải đoán một số $Y$ trước khi thấy nó, và bạn trả giá bằng bình phương sai số của mình. Nếu bạn không biết gì khác, dự đoán tốt nhất là hằng số $c = \mathbb{E}[Y]$: @exr:exp-best-constant đã cho thấy $\mathbb{E}[(Y - c)^2] = \operatorname{Var}(Y) + (\mathbb{E}[Y] - c)^2$, nhỏ nhất tại $c = \mathbb{E}[Y]$. Giờ giả sử bạn thấy $X$ trước và được phép để dự đoán của mình phụ thuộc vào nó. Khi đó dự đoán của bạn là $h(X)$ với một hàm $h$ do bạn chọn. Hàm nào làm chi phí trung bình $\mathbb{E}[(Y - h(X))^2]$ nhỏ nhất?

Trong mỗi nhóm $\{X = x\}$, bài toán là bài toán cũ cho phân phối có điều kiện: hằng số tốt nhất là kỳ vọng có điều kiện $g(x) = \mathbb{E}[Y \mid X = x]$. Vậy hàm tốt nhất hẳn là $g$, và dự đoán tốt nhất là $\mathbb{E}[Y \mid X]$. Mục này chứng minh điều đó, rồi trình bày cùng sự kiện ấy như một hình vẽ của đại số tuyến tính.

## Định lý

::: theorem thm:best-predictor (Kỳ vọng có điều kiện là dự đoán tốt nhất)
Cho $\mathbb{E}[Y^2] < \infty$, cho $X$ rời rạc hoặc cho $(X, Y)$ có mật độ đồng thời, và đặt $g(X) = \mathbb{E}[Y \mid X]$. Khi đó $\mathbb{E}[g(X)^2] < \infty$, và với mọi hàm $h$ sao cho $h(X)$ là một biến ngẫu nhiên với $\mathbb{E}[h(X)^2] < \infty$,
$$ \mathbb{E}\big[(Y - h(X))^2\big] = \mathbb{E}\big[(Y - g(X))^2\big] + \mathbb{E}\big[(g(X) - h(X))^2\big] . $$
Vậy $g(X)$ làm sai số bình phương trung bình nhỏ nhất, và một hàm $h$ làm được như vậy chỉ khi $h(X) = g(X)$ với xác suất 1. Sai số nhỏ nhất là $\mathbb{E}[(Y - g(X))^2] = \mathbb{E}[\operatorname{Var}(Y \mid X)]$.
:::

::: proof
Chứng minh của @thm:total-variance đã cho thấy $\mathbb{E}[g(X)^2] < \infty$. Đặt $k(x) = g(x) - h(x)$. Khi đó $\mathbb{E}[k(X)^2] < \infty$, vì $(a - b)^2 \le 2a^2 + 2b^2$, và tương tự $\mathbb{E}[(Y - g(X))^2] < \infty$. Viết $Y - h(X) = (Y - g(X)) + k(X)$ và khai triển bình phương:
$$ \mathbb{E}\big[(Y - h(X))^2\big] = \mathbb{E}\big[(Y - g(X))^2\big] + 2 \, \mathbb{E}\big[(Y - g(X)) \, k(X)\big] + \mathbb{E}\big[k(X)^2\big] . $$
Còn phải chỉ ra rằng số hạng ở giữa bằng 0. Theo bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz-expectation), $\mathbb{E}[|Y - g(X)| \, |k(X)|]$ hữu hạn. Vậy trong trường hợp rời rạc, chuỗi kép dưới đây hội tụ tuyệt đối, và ta có thể cộng nó theo $y$ trước:
$$ \mathbb{E}\big[(Y - g(X)) \, k(X)\big] = \sum_x k(x) \sum_y (y - g(x)) \, p_{X,Y}(x, y) = \sum_x k(x) \, p_X(x) \big(g(x) - g(x)\big) = 0 , $$
vì $\sum_y y \, p_{X,Y}(x, y) = g(x) \, p_X(x)$ và $\sum_y p_{X,Y}(x, y) = p_X(x)$. Trường hợp có mật độ cũng vậy với các tích phân lặp. Số hạng thứ hai $\mathbb{E}[k(X)^2]$ bằng 0 chỉ khi $k(X) = 0$ với xác suất 1. Cuối cùng, $\mathbb{E}[(Y - g(X))^2] = \mathbb{E}\big[\mathbb{E}[(Y - g(X))^2 \mid X]\big] = \mathbb{E}[\operatorname{Var}(Y \mid X)]$ theo quy tắc tháp và @def:conditional-variance.
:::

::: lean thm:best-predictor
:::

Số hạng ở giữa của chứng minh nói rằng sai số $Y - \mathbb{E}[Y \mid X]$ không tương quan với mọi hàm của $X$ có mômen bậc hai hữu hạn.

## Hình ảnh của một phép chiếu

::: remark rem:ce-link-a1 (Liên hệ với A1: kỳ vọng có điều kiện như một phép chiếu trực giao)
Đại số tuyến tính cho @thm:best-predictor một hình ảnh. Lấy các biến ngẫu nhiên $U$ với $\mathbb{E}[U^2] < \infty$ trên cùng một không gian xác suất, và coi hai biến là một vectơ khi chúng bằng nhau với xác suất 1. Chúng tạo thành một không gian vectơ thực $V$, và
$$ \langle U, W \rangle = \mathbb{E}[U W] $$
là một tích trong trên $V$ (@def:inner-product-space); độ dài của nó là $\lVert U \rVert = \sqrt{\mathbb{E}[U^2]}$, và $\lVert U - W \rVert^2$ là khoảng cách bình phương trung bình. Các biến $h(X)$ với $\mathbb{E}[h(X)^2] < \infty$ tạo thành một không gian con $W_X$ của $V$. Chứng minh của @thm:best-predictor đã cho thấy $Y - g(X)$ trực giao với mọi vectơ của $W_X$, trong khi $g(X)$ nằm trong $W_X$. Theo @def:orthogonal-projection, $\mathbb{E}[Y \mid X]$ là phép chiếu trực giao của $Y$ lên $W_X$. Công thức của định lý là định lý Pythagoras (@prop:orth-pythagoras), và kết luận là định lý xấp xỉ tốt nhất của A1 (@thm:best-approximation).
:::

@fig:ce-projection vẽ điều này. Không gian $V$ có số chiều vô hạn, nhưng hình vẽ chỉ cần ba chiều: vectơ $Y$, mặt phẳng $W_X$, và đường thẳng các hằng số bên trong mặt phẳng. Hình chiếu của $Y$ lên đường thẳng các hằng số là $\mathbb{E}[Y]$, vì $\langle Y - c, 1 \rangle = \mathbb{E}[Y] - c$ bằng 0 chỉ khi $c = \mathbb{E}[Y]$. Khi đó quy tắc tháp nói rằng chiếu $Y$ lên mặt phẳng rồi lên đường thẳng cho cùng một điểm như chiếu $Y$ thẳng lên đường thẳng. Và @thm:total-variance là định lý Pythagoras trong tam giác vuông có các đỉnh $Y$, $\mathbb{E}[Y \mid X]$ và $\mathbb{E}[Y]$:
$$ \lVert Y - \mathbb{E}[Y] \rVert^2 = \lVert Y - \mathbb{E}[Y \mid X] \rVert^2 + \lVert \mathbb{E}[Y \mid X] - \mathbb{E}[Y] \rVert^2 . $$

::: figure fig:ce-projection {fig=p1-projection width=0.8}
Kỳ vọng có điều kiện như một phép chiếu. Mặt phẳng chứa các hàm của $X$, và đường thẳng trong đó chứa các hằng số. Chân đường vuông góc hạ từ $Y$ xuống mặt phẳng là $\mathbb{E}[Y \mid X]$; mọi hàm $h(X)$ khác trong mặt phẳng đều xa $Y$ hơn. Chân đường vuông góc hạ từ $\mathbb{E}[Y \mid X]$ xuống đường thẳng là $\mathbb{E}[Y]$, cũng là chân đường vuông góc hạ từ $Y$.
:::

Các không gian con nhỏ hơn cho những dự đoán kém hơn nhưng đơn giản hơn. Các hàm $a + bX$ tạo thành một mặt phẳng nằm giữa các hằng số và $W_X$, và hình chiếu của $Y$ lên nó là dự đoán tuyến tính tốt nhất. Hệ số góc của nó là $b = \operatorname{Cov}(X, Y)/\operatorname{Var}(X)$ (@exr:ce-prediction), hệ số góc của đường bình phương tối thiểu trong A1, Chương 11. Khi hàm hồi quy $g$ tuyến tính, hai dự đoán trùng nhau. Phân phối chuẩn hai chiều là trường hợp quan trọng nhất.

## Phân phối chuẩn hai chiều

Cho $(X, Y)$ có phân phối chuẩn hai chiều chuẩn tắc với hệ số tương quan $\rho$, $|\rho| < 1$ (@def:bivariate-normal), với mật độ
$$ f_{X,Y}(x, y) = \frac{1}{2\pi \sqrt{1 - \rho^2}} \exp\Big( - \frac{x^2 - 2\rho x y + y^2}{2(1 - \rho^2)} \Big) . $$
Đưa về bình phương đủ theo $y$: $x^2 - 2\rho x y + y^2 = (y - \rho x)^2 + (1 - \rho^2) x^2$. Vậy mật độ tách thành
$$ f_{X,Y}(x, y) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2} \cdot \frac{1}{\sqrt{2\pi (1 - \rho^2)}} \exp\Big( - \frac{(y - \rho x)^2}{2(1 - \rho^2)} \Big) . $$
Thừa số thứ hai là một mật độ chuẩn theo $y$ với kỳ vọng $\rho x$ và phương sai $1 - \rho^2$ (@def:normal-law), nên tích phân của nó theo $y$ bằng 1. Do đó thừa số thứ nhất là $f_X(x)$, và thừa số thứ hai là $f_{Y \mid X}(y \mid x)$. Khi biết $X = x$, biến $Y$ có phân phối chuẩn với kỳ vọng $\rho x$ và phương sai $1 - \rho^2$, và
$$ \mathbb{E}[Y \mid X] = \rho X , \qquad \operatorname{Var}(Y \mid X) = 1 - \rho^2 . $$
Với một cặp chuẩn hai chiều tổng quát có các kỳ vọng $\mu_X, \mu_Y$ và các độ lệch chuẩn $\sigma_X, \sigma_Y$, hãy áp dụng điều này cho các biến đã chuẩn hóa:
$$ \mathbb{E}[Y \mid X = x] = \mu_Y + \rho \, \frac{\sigma_Y}{\sigma_X} (x - \mu_X) , \qquad \operatorname{Var}(Y \mid X = x) = \sigma_Y^2 (1 - \rho^2) . $$
Hàm hồi quy là một đường thẳng, và phương sai có điều kiện không phụ thuộc vào $x$. @fig:ce-bvn-regression cho thấy cả hai sự kiện.

::: figure fig:ce-bvn-regression {fig=p1-bivariate-normal-regression width=1}
Đường các kỳ vọng có điều kiện của một cặp chuẩn hai chiều với $\rho = 0.6$. 800 điểm, đường thẳng $y = 0.6x$ của các kỳ vọng có điều kiện (tô màu) và đường chéo $y = x$ (nét đứt). Tại $x = 1.5$, mật độ có điều kiện của $Y$ được vẽ nằm ngang: chuẩn với kỳ vọng $0.9$ và độ lệch chuẩn $0.8$.
:::

Hệ số góc $\rho$ có giá trị tuyệt đối nhỏ hơn 1. Một người cha cao hơn trung bình 2 độ lệch chuẩn thì tính trung bình có một người con trai chỉ cao hơn trung bình $2\rho$ độ lệch chuẩn. Galton thấy điều này năm 1886 ở chiều cao của cha mẹ và con cái, và ông gọi nó là sự hồi quy về trung bình [@galton1886]. Nó không cần một nguyên nhân sinh học nào: nó đúng với mọi cặp có $|\rho| < 1$ và độ phân tán bằng nhau, cả theo chiều ngược lại. Những người con trai cao nhất có những người cha mà tính trung bình thấp hơn họ.

## Ví dụ mẫu: một phép đo có nhiễu

Một cảm biến đo một giá trị thật $S$ với một sai số độc lập $E$, và hiển thị $X = S + E$. Cho $S$ có kỳ vọng 20 và độ lệch chuẩn 2, cho $E$ có kỳ vọng 0 và độ lệch chuẩn 1, và cho cả hai có phân phối chuẩn, nên $(X, S)$ là một cặp chuẩn hai chiều. Khi đó $\mu_X = 20$, $\sigma_X^2 = 4 + 1 = 5$, và $\operatorname{Cov}(X, S) = \operatorname{Var}(S) = 4$, nên $\rho \, \sigma_S / \sigma_X = \operatorname{Cov}(X, S)/\sigma_X^2 = \frac45$. Ước lượng tốt nhất của giá trị thật là
$$ \mathbb{E}[S \mid X = x] = 20 + \frac45 (x - 20) , $$
với sai số bình phương trung bình $\sigma_S^2 (1 - \rho^2) = 4 \big(1 - \frac{16}{20}\big) = \frac45$. Nếu cảm biến hiển thị 25 thì ước lượng tốt nhất là 24, không phải 25. Ước lượng tin vào số đọc theo tỉ lệ $\frac{4}{4 + 1}$ giữa độ phân tán của các giá trị thật và độ phân tán của các số đọc, và nó kéo phần còn lại về trung bình 20. Sai số $\frac45$ của nó nhỏ hơn sai số 1 của số đọc thô.

::: pitfall pit:ce-two-lines (Hai đường hồi quy)
Đường của $\mathbb{E}[Y \mid X = x]$ theo $x$ không phải là đường của $\mathbb{E}[X \mid Y = y]$ theo $y$, khi vẽ trong cùng một mặt phẳng. Với phân phối chuẩn hai chiều chuẩn tắc, đường thứ nhất là $y = \rho x$, và đường thứ hai là $x = \rho y$, tức là $y = x/\rho$. Chúng trùng nhau chỉ khi $|\rho| = 1$. Để dự đoán $X$ từ $Y$, đừng đảo ngược công thức dự đoán $Y$ từ $X$.
:::

::: check chk:ce-best-predictor
1. Trong bốn lần tung của Mục 1, hãy tìm dự đoán tốt nhất của $Y$ từ $X$ và sai số bình phương trung bình của nó.
2. Cho $(X, Y)$ có phân phối chuẩn hai chiều chuẩn tắc với $\rho = 0.5$. Hãy tìm dự đoán tốt nhất của $Y$ khi $X = 2$ và sai số bình phương trung bình của nó, và dự đoán tốt nhất của $X$ khi $Y = 2$.
3. Vì sao dự đoán tuyến tính tốt nhất có thể kém hơn dự đoán tốt nhất? Hãy dùng hình tròn của @ex:ce-disc-regression làm ví dụ.
:::
