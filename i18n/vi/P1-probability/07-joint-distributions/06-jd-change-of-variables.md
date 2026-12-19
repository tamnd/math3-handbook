---
title: Hàm của hai biến và nghịch lý Bertrand
source: content/P1-probability/07-joint-distributions/06-jd-change-of-variables.md
source_hash: "272063b9"
translator: agent
reviewed_by: ""
---

Một mũi phi tiêu rơi tại điểm $(X, Y)$, trong đó $X$ và $Y$ độc lập và có phân phối chuẩn tắc, như trong @fig:jd-joint-density-surface. Nó rơi cách tâm bao xa? Khoảng cách $R = \sqrt{X^2 + Y^2}$ và góc $\Theta$ của điểm là hai biến ngẫu nhiên mới, là các hàm của cặp $(X, Y)$. Trong mục này ta tìm phân phối đồng thời của chúng. Với một biến, @thm:density-transform cho mật độ của $g(X)$ với $g$ đơn điệu, với thừa số $|h'|$ của hàm ngược $h$. Trong mặt phẳng, thừa số này là một định thức. Sau đó ta quay lại các dây cung của Bertrand.

## Đổi biến trong mặt phẳng {#sec:jd-plane-link link=N2}

Phần này dùng phép đổi biến trong tích phân bội hai từ N2, Chương 11. Ta phát biểu công thức, giải thích nó cho các ánh xạ tuyến tính và tọa độ cực, và chỉ đến N2 cho chứng minh. Không có phần nào sau đó trong P1 phụ thuộc vào phần này.

Cho $D$ và $E$ là các tập mở của mặt phẳng, và cho $T : D \to E$ là một song ánh với ánh xạ ngược $S : E \to D$. Viết $S(u, v) = (x(u, v), y(u, v))$, và giả sử $T$ và $S$ có các đạo hàm riêng liên tục. Định thức Jacobi của $S$ là
$$ J_S(u, v) = \frac{\partial x}{\partial u} \frac{\partial y}{\partial v} - \frac{\partial x}{\partial v} \frac{\partial y}{\partial u} . $$
Gần một điểm, $S$ gần với một ánh xạ tuyến tính, và nó biến một hình chữ nhật nhỏ có các cạnh $du$ và $dv$ thành gần đúng một hình bình hành có diện tích $|J_S(u, v)| \, du \, dv$.

::: theorem thm:jd-change-of-variables (Đổi biến trong mặt phẳng)
Cho $(X, Y)$ có một mật độ đồng thời $f$ bằng 0 ngoài $D$, và cho $T$, $S$ như trên. Khi đó $(U, V) = T(X, Y)$ có mật độ đồng thời
$$ g(u, v) = f\big(S(u, v)\big) \, |J_S(u, v)| \quad \text{với } (u, v) \in E , \qquad g = 0 \text{ ngoài } E . $$
:::

::: proof
N2, Chương 11 chứng minh công thức đổi biến $\iint_{S(B)} f(x, y) \, dx \, dy = \iint_B f(S(u, v)) \, |J_S(u, v)| \, du \, dv$ cho các miền $B \subseteq E$. Với $B$ là một hình chữ nhật, $\{(U, V) \in B\} = \{(X, Y) \in S(B)\}$, nên
$$ \mathbb{P}\big((U, V) \in B\big) = \iint_{S(B)} f = \iint_B g , $$
đây chính là @def:joint-density cho $g$.
:::

::: lean thm:jd-change-of-variables
:::

Các ánh xạ tuyến tính chỉ cần giải tích một biến. Lấy phép trượt $U = X + cY$, $V = Y$, với ánh xạ ngược $S(u, v) = (u - cv, v)$ và $J_S = 1$. Thế $x = s - cy$ vào tích phân bên trong, với $y$ cố định:
$$ \mathbb{P}(U \le u, V \le v) = \int_{-\infty}^{v} \int_{-\infty}^{u - cy} f(x, y) \, dx \, dy = \int_{-\infty}^{v} \int_{-\infty}^{u} f(s - cy, y) \, ds \, dy . $$
Vậy $(U, V)$ có mật độ đồng thời $f(u - cv, v)$, đúng như định lý nói. Các phép đổi tỉ lệ và phép đổi chỗ $X$ và $Y$ cũng làm tương tự. Mỗi ma trận $2 \times 2$ khả nghịch là tích của các ánh xạ sơ cấp như vậy (A1), và các thừa số $|J|$ nhân với nhau giống như các định thức.

Với tọa độ cực, cho $D$ là mặt phẳng bỏ đi nửa đường thẳng $\{(x, 0) : x \ge 0\}$, và $E = (0, \infty) \times (0, 2\pi)$, với $S(r, \theta) = (r \cos\theta, r \sin\theta)$. Khi đó
$$ J_S(r, \theta) = \cos\theta \cdot r \cos\theta - (-r \sin\theta) \cdot \sin\theta = r . $$
Ở đây thừa số có thể kiểm tra bằng hình học sơ cấp. Tập $\{r_1 < r \le r_2, \ \theta_1 < \theta \le \theta_2\}$ là một mảnh của một hình vành khăn với diện tích $\frac12 (\theta_2 - \theta_1)(r_2^2 - r_1^2) = \int_{\theta_1}^{\theta_2} \int_{r_1}^{r_2} r \, dr \, d\theta$. Nửa đường thẳng mà ta bỏ đi nằm trên một đường thẳng, nên nó có xác suất 0.

::: example ex:jd-polar-normal (Ví dụ mẫu: mũi phi tiêu trong tọa độ cực)
Cho $X$ và $Y$ độc lập và có phân phối chuẩn tắc, với mật độ đồng thời $f(x, y) = \frac{1}{2\pi} e^{-(x^2 + y^2)/2}$. Cho $(R, \Theta)$ là tọa độ cực của $(X, Y)$. Theo @thm:jd-change-of-variables,
$$ g(r, \theta) = \frac{1}{2\pi} e^{-r^2/2} \cdot r = \frac{1}{2\pi} \cdot r e^{-r^2/2} , \qquad r > 0 , \ 0 < \theta < 2\pi . $$
Mật độ phân tích được thành tích, nên theo @thm:independence-product-density, $R$ và $\Theta$ độc lập, $\Theta$ có phân phối đều trên $(0, 2\pi)$, và $R$ có mật độ $r e^{-r^2/2}$. Mũi phi tiêu rơi trong khoảng cách $r$ với xác suất
$$ \mathbb{P}(R \le r) = \int_0^r s e^{-s^2/2} \, ds = 1 - e^{-r^2/2} . $$
Với $r = 1$ giá trị này là $0.39$, và với $r = 2$ nó là $0.86$. Ngoài ra $\mathbb{P}(R^2 > t) = e^{-t/2}$, nên $R^2 = X^2 + Y^2$ có phân phối mũ với cường độ $\frac12$.
:::

Ví dụ này cũng dùng được theo chiều ngược lại. Năm 1958, George Box và Mervin Muller đã dùng nó để tạo các số ngẫu nhiên có phân phối chuẩn từ các số có phân phối đều [@boxmuller1958]. Cho $U_1$ và $U_2$ độc lập và có phân phối đều trên $(0, 1)$, và đặt $R = \sqrt{-2 \log U_1}$ và $\Theta = 2\pi U_2$. Khi đó $\mathbb{P}(R > r) = \mathbb{P}(U_1 < e^{-r^2/2}) = e^{-r^2/2}$, nên $R$ có mật độ $r e^{-r^2/2}$, và $\Theta$ có phân phối đều trên $(0, 2\pi)$. Theo ví dụ trên, $X = R \cos\Theta$ và $Y = R \sin\Theta$ là hai biến chuẩn tắc độc lập. @fig:jd-polar-normal cho thấy các cặp như vậy. Chương 13 dùng phương pháp này cho mô phỏng.

::: figure fig:jd-polar-normal {fig=p1-polar-normal width=1}
Hai biến chuẩn độc lập ở dạng cực. (a) 400 cặp tạo bằng phương pháp của Box và Muller, với các đường tròn $r = 1$ và $r = 2$ và tọa độ cực của một điểm. Góc có phân phối đều, nên đám điểm trông như nhau theo mọi hướng. (b) Tổ chức đồ của 400 khoảng cách $R$, với mật độ $r e^{-r^2/2}$.
:::

## Nghịch lý Bertrand

Bây giờ ta quay lại các dây cung của @fig:jd-bertrand-chords. Lấy đường tròn là đường tròn đơn vị. Một dây cung cách tâm một khoảng $d \in [0, 1)$ có độ dài $2\sqrt{1 - d^2}$, vì nửa dây cung, khoảng cách $d$ và một bán kính tạo thành một tam giác vuông. Cạnh của tam giác đều nội tiếp là $\sqrt3$, và $2\sqrt{1 - d^2} > \sqrt3$ khi và chỉ khi $d < \frac12$. Vậy trong mỗi mô hình, ta cần xác suất để khoảng cách từ dây cung đến tâm nhỏ hơn $\frac12$.

1. Hai đầu mút. Cho các đầu mút có các góc $A$ và $B$, độc lập và có phân phối đều trên $[0, 2\pi)$. Góc $\Delta$ từ $A$ đến $B$, đo ngược chiều kim đồng hồ trong $[0, 2\pi)$, có phân phối đều: với mỗi giá trị cố định của $A$ nó có phân phối đều, và $A$ độc lập với $B$. Dây cung có độ dài $2 \sin(\Delta / 2)$. Độ dài này lớn hơn $\sqrt3$ khi và chỉ khi $\Delta / 2 \in (\frac{\pi}{3}, \frac{2\pi}{3})$, một khoảng có độ dài $\frac{2\pi}{3}$ đối với $\Delta$. Xác suất là $\frac13$.
2. Một khoảng cách trên một bán kính. Chọn một hướng có phân phối đều, và trên bán kính theo hướng này chọn một khoảng cách $d$ có phân phối đều trên $[0, 1]$; lấy dây cung vuông góc với bán kính tại điểm đó. Khi đó $\mathbb{P}(d < \frac12) = \frac12$.
3. Một trung điểm. Chọn một điểm $M$ có phân phối đều trong hình tròn, và lấy dây cung có trung điểm $M$. Khoảng cách từ nó đến tâm là $|M|$, và $|M| < \frac12$ có nghĩa là $M$ nằm trong hình tròn bán kính $\frac12$. Xác suất là tỉ số các diện tích, $\frac{\pi/4}{\pi} = \frac14$.

Ba câu trả lời đều đúng, cho ba phép thử khác nhau. Gói `examples/P1/bertrand` vẽ các dây cung theo ba phương pháp. Đây là phương pháp thứ hai:

```go file=examples/P1/bertrand/bertrand.go region=radius
d := r.Float64() // the distance of the chord from the centre
return 2 * math.Sqrt(1-d*d)
```

Với $10^6$ dây cung cho mỗi mô hình, tỉ lệ dây cung dài và độ dài trung bình là:

| mô hình | dây cung dài | chính xác | độ dài trung bình | chính xác |
|---|---|---|---|---|
| hai đầu mút | 0.3336 | $\frac13$ | 1.2730 | $4/\pi \approx 1.2732$ |
| khoảng cách trên một bán kính | 0.4991 | $\frac12$ | 1.5699 | $\pi/2 \approx 1.5708$ |
| trung điểm trong hình tròn | 0.2500 | $\frac14$ | 1.3333 | $\frac43$ |

Mỗi tỉ lệ nằm trong phạm vi hai độ lệch chuẩn $\sqrt{p(1 - p)/10^6} \le 0.0005$ quanh giá trị chính xác của nó, như @ex:jd-sample-mean dự đoán cho trung bình của các biến chỉ thị độc lập. Các độ dài trung bình chính xác có được từ @thm:lotus.

Mô hình nào là đúng? Với Bertrand, không mô hình nào cả. Năm 1973, Edwin Jaynes xét những cọng rơm dài ném lên một đường tròn vẽ trên sàn [@jaynes1973]. Câu trả lời không nên thay đổi khi đường tròn được dịch chuyển hoặc co giãn một chút. Chỉ mô hình thứ hai có tính chất này, và các lần ném của ông cho kết quả khoảng $\frac12$.

::: pitfall pit:jd-uniform-depends-on-coordinates (Đều theo tọa độ nào?)
“Đều” chỉ có nghĩa đối với một hệ tọa độ cho trước. Một điểm có tọa độ cực $R$ phân phối đều trên $(0, 1)$ và $\Theta$ phân phối đều trên $(0, 2\pi)$ không có phân phối đều trong hình tròn. Một nửa số điểm như vậy nằm trong hình tròn bán kính $\frac12$, hình tròn chỉ chiếm một phần tư diện tích. Mô hình thứ hai và mô hình thứ ba của Bertrand khác nhau theo cách này: khoảng cách của dây cung có phân phối đều trong mô hình thứ hai, còn diện tích có phân phối đều trong mô hình thứ ba.
:::

::: check chk:jd-change-of-variables
1. Một điểm $(X, Y)$ có phân phối đều trong hình tròn đơn vị. Hãy tìm $\mathbb{P}(R \le r)$ với $R = \sqrt{X^2 + Y^2}$ và mật độ của $R$.
2. Với mũi phi tiêu có tọa độ chuẩn, trong đó $X$ và $Y$ độc lập và có phân phối chuẩn tắc, hãy tìm $\mathbb{P}(X^2 + Y^2 > 4)$ và $\mathbb{P}(Y > 0, \ X^2 + Y^2 \le 1)$.
3. Trong mô hình hai đầu mút, hãy tìm xác suất để dây cung dài hơn bán kính.
:::
