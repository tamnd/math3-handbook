---
title: "Các hiệu ứng bậc thấp và việc dừng"
source: content/C4-optimization/06-gradient-descent/07-gdes-practice.md
source_hash: "73e64f3a"
translator: agent
reviewed_by: ""
---

Các tốc độ của @sec:gdes-convex và @sec:gdes-strong đếm số bước trong số học chính xác. Một chương trình còn phải quyết định khi nào dừng, nó có thể đổi biến để làm $\kappa$ nhỏ hơn, và nó tính bằng dấu phẩy động. Mục này xét các điểm đó, rồi xét một biến thể chỉ thay đổi một tọa độ mỗi lần.

## Các quy tắc dừng

Sai số $f(x_k) - f^*$ không biết được trong lúc chạy, nhưng gradient thì biết được, và nó bằng không tại đúng các điểm cực tiểu của một hàm lồi và chỉ tại đó $f$. Vì thế phép thử thông thường dừng ở $k$ đầu tiên có
$$ \lVert \nabla f(x_k) \rVert \le \varepsilon . $$ {#eq:gdes-stop}
Với $f$ là $\mu$-lồi mạnh, gradient chặn cả hai sai số:
$$ f(x) - f^* \le \frac{1}{2\mu} \lVert \nabla f(x) \rVert^2 , \qquad \lVert x - x^* \rVert \le \frac{1}{\mu} \lVert \nabla f(x) \rVert . $$ {#eq:gdes-stop-bounds}
Bất đẳng thức thứ nhất là @eq:cvxf-pl. Với bất đẳng thức thứ hai, viết @eq:cvxf-strong-lower hai lần, một lần từ $x$ đến $x^*$ và một lần từ $x^*$ đến $x$, với $\nabla f(x^*) = 0$:
$$ f^* \ge f(x) + \langle \nabla f(x), x^* - x \rangle + \frac{\mu}{2} \lVert x - x^* \rVert^2 , \qquad f(x) \ge f^* + \frac{\mu}{2} \lVert x - x^* \rVert^2 . $$
Cộng hai bất đẳng thức rồi dùng bất đẳng thức Cauchy-Schwarz, ta được $\mu \lVert x - x^* \rVert^2 \le \langle \nabla f(x), x - x^* \rangle \le \lVert \nabla f(x) \rVert \, \lVert x - x^* \rVert$. Chia cho $\lVert x - x^* \rVert$.

Vậy phép thử @eq:gdes-stop đặt giá trị cách $f^*$ không quá $\varepsilon^2 / (2\mu)$ và đặt điểm cách $x^*$ không quá $\varepsilon / \mu$. Cả hai cận đều có thể chặt. Trên @eq:gdes-valley với cỡ bước $1/L$ từ $(10, 1)$, các điểm lặp sau bước đầu tiên là $(10 \cdot 0.9^k, 0)$, và với $\mu = 1$ cả hai cận đều xảy ra dấu bằng.

Khi không có tính lồi mạnh, một gradient nhỏ cho biết ít hơn. Theo @prop:gdes-monotone-distance, các điểm lặp nằm trong quả cầu tâm $x^*$ bán kính $R = \lVert x_0 - x^* \rVert$, và tính lồi cho $f(x) - f^* \le \langle \nabla f(x), x - x^* \rangle \le R \, \lVert \nabla f(x) \rVert$. Cận này chứa $R$ chưa biết.

- Phép thử tương đối $\lVert \nabla f(x_k) \rVert \le \varepsilon \lVert \nabla f(x_0) \rVert$ không đổi khi nhân $f$ với một hằng số. Các chương trình thường dùng cả hai phép thử và một giới hạn cho số bước.
- Với phương pháp gradient chiếu, phép thử dùng ánh xạ gradient $G_t(x_k)$ của @def:gdes-gradient-mapping. Khe Frank-Wolfe @eq:gdes-fw-gap là một cận trên có sẵn của $f(x_k) - f^*$.

## Co giãn biến

Hằng số $\kappa$ phụ thuộc vào các biến. Đặt $x = Dz$ với một ma trận khả nghịch $D$, và $h(z) = f(Dz)$. Khi đó $\nabla h(z) = D^{\mathsf T} \nabla f(Dz)$ và $\nabla^2 h(z) = D^{\mathsf T} \nabla^2 f(Dz) D$. Một bước của phương pháp hạ gradient trên $h$, viết theo biến $x = Dz$, là
$$ x_{k+1} = x_k - t \, D D^{\mathsf T} \nabla f(x_k) . $$ {#eq:gdes-scaled}
Khi $\nabla f(x_k) \ne 0$, đây là một hướng giảm theo nghĩa của @def:gdes-descent-direction, và cỡ bước $t$ phải dùng các hằng số của $h$. Trên @eq:gdes-valley, $D = \mathrm{diag}(1, \kappa^{-1/2})$ cho $h(z) = \frac12 (z_1^2 + z_2^2)$, và một bước với $t = 1$ đến ngay điểm cực tiểu. Với một hàm bậc hai và $DD^{\mathsf T} = A^{-1}$, @eq:gdes-scaled là phương pháp Newton của Chương 8, phương pháp này cần giải một hệ với $A$.

Một ma trận chéo $D$ hầu như không tốn gì để áp dụng. Lựa chọn thông thường $D = \mathrm{diag}(A)^{-1/2}$ làm đường chéo của $DAD$ bằng $1$. Ta gọi nó là [phép co giãn Jacobi]{.idx}. Nó sửa một cách chọn đơn vị không tốt, nhưng không xóa được sự liên kết giữa các biến. Với $A = \mathrm{diag}(1, \kappa)$ nó cho [[condition-number|số điều kiện]] $1$. Với ma trận $A$ của @fig:gdes-coordinate ở dưới, có các trị riêng $1$ và $10$ và các trục quay $30$ độ, nó chỉ hạ $\kappa$ từ $10$ xuống $7.95$. Với bình phương tối thiểu, phép co giãn Jacobi của $A^{\mathsf T} A$ chia mỗi cột của $A$ cho chuẩn của nó.

## Sai số làm tròn

Trong dấu phẩy động, một bước tính $T(x) = x - t \nabla f(x)$ với một sai số: $\hat x_{k+1} = T(\hat x_k) + e_k$ với $\lVert e_k \rVert \le \delta$. Giả sử $T$ là một ánh xạ co với hệ số $q < 1$ và điểm bất động $x^*$, như trong @prop:gdes-contraction. Khi đó $\lVert \hat x_{k+1} - x^* \rVert \le q \lVert \hat x_k - x^* \rVert + \delta$, và bằng quy nạp
$$ \lVert \hat x_k - x^* \rVert \le q^k \lVert x_0 - x^* \rVert + \delta (1 + q + \dots + q^{k-1}) \le q^k \lVert x_0 - x^* \rVert + \frac{\delta}{1 - q} . $$ {#eq:gdes-rounding}
Các sai số không tích lũy: mỗi sai số cũ bị nhân với $q$ ở mọi bước về sau. Nếu $T$ chỉ không giãn quanh $x^*$, như với một hàm lồi $f$ theo @prop:gdes-monotone-distance, thì cùng lập luận đó cho $\lVert x_0 - x^* \rVert + k\delta$, một đại lượng tăng theo $k$.

$\delta$ lớn cỡ nào? Gọi $u = \varepsilon_{\mathrm{mach}} / 2$ là đơn vị làm tròn, bằng một nửa [[machine-epsilon|epsilon máy]]. Với một hàm bậc hai và cỡ bước $t = 1 / \lVert A \rVert_2$, gradient tính được gần $x^*$ có sai số cỡ $u \lVert A \rVert_2 \lVert x^* \rVert$, nên $\delta$ có cỡ $u \lVert x^* \rVert$. Với $q = 1 - 1/\kappa$, @eq:gdes-rounding cho
$$ \frac{\lVert \hat x_k - x^* \rVert}{\lVert x^* \rVert} \lesssim q^k \frac{\lVert x_0 - x^* \rVert}{\lVert x^* \rVert} + c \, \kappa u , $$
với một hằng số $c$ vừa phải. Một thuật toán giải $Ax = b$ ổn định ngược cho cùng sai số tương đối $\kappa u$, nên phép lặp không mất gì nhiều hơn những gì bài toán tự nó làm mất.

## Phương pháp hạ theo tọa độ

Phương pháp **hạ theo tọa độ** thay đổi một tọa độ ở mỗi bước: nó chọn một chỉ số $i$ và dời $x$ theo $e_i$ [@wright2015]. Với một hàm bậc hai $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ có $A$ đối xứng xác định dương, điểm cực tiểu theo $e_i$ có công thức tường minh. Đặt $g_i = \partial f / \partial x_i = (Ax - b)_i$. Khi đó $f(x - s e_i) = f(x) - s g_i + \frac12 s^2 A_{ii}$, nhỏ nhất khi $s = g_i / A_{ii}$, và
$$ f\Bigl( x - \frac{g_i}{A_{ii}} e_i \Bigr) = f(x) - \frac{g_i^2}{2 A_{ii}} . $$ {#eq:gdes-coordinate-decrease}
Bước này cần một hàng của $A$, nên $n$ bước theo tọa độ, tức một lượt quét, tốn khoảng bằng một bước gradient.

::: algorithm alg:gdes-coordinate (Hạ theo tọa độ trên một hàm bậc hai) {lean="none: thủ tục có thể rút các tọa độ ngẫu nhiên và làm việc với các số dấu phẩy động, nên kết quả của nó không có giá trị chính xác để chứng minh"}
Đầu vào: một ma trận đối xứng xác định dương $A$ cỡ $n \times n$, một vectơ $b$, một điểm xuất phát $x_0$, số bước $N$, và một thứ tự (tuần hoàn hoặc ngẫu nhiên).
1. đặt $x \leftarrow x_0$ và $k \leftarrow 0$
2. nếu $k = N$: dừng
3. thứ tự tuần hoàn: $i \leftarrow (k \bmod n) + 1$; thứ tự ngẫu nhiên: rút $i$ đều và độc lập từ $\{1, \dots, n\}$
4. $g_i \leftarrow (Ax)_i - b_i$
5. $x_i \leftarrow x_i - g_i / A_{ii}$, đặt $k \leftarrow k + 1$, và quay lại bước 2
:::

Các bước 4 và 5 của hàm `Coordinate`:

```go file=examples/C4/gradient/gradient.go region=coordinate
gi := convex.Dot(q.A[i], x) - q.B[i] // the partial derivative of f in x_i
x[i] -= gi / q.A[i][i]               // the minimum of f along the coordinate i
```

Nesterov đã chứng minh các tốc độ loại này cho thứ tự ngẫu nhiên [@nesterov2012].

::: proposition prop:gdes-coordinate (Tốc độ của phương pháp hạ theo tọa độ ngẫu nhiên) {lean="none: khẳng định nói về các kỳ vọng với tọa độ ngẫu nhiên, điều cần xác suất mà Mathlib không liên hệ với phương pháp này"}
Cho $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$ với $A$ đối xứng xác định dương, $\mu = \lambda_{\min}(A)$ và $L_{\max} = \max_i A_{ii}$. Phương pháp hạ theo tọa độ với thứ tự ngẫu nhiên thỏa
$$ \mathbb{E} \bigl[ f(x_{k+1}) - f^* \bigm| x_k \bigr] \le \Bigl( 1 - \frac{\mu}{n L_{\max}} \Bigr) \bigl( f(x_k) - f^* \bigr) , $$ {#eq:gdes-coordinate-rate}
và do đó $\mathbb{E} \bigl[ f(x_k) - f^* \bigr] \le \bigl( 1 - \mu / (n L_{\max}) \bigr)^k \bigl( f(x_0) - f^* \bigr)$.
:::

::: proof
Cố định $x_k = x$ và $g = \nabla f(x)$. Mỗi chỉ số có xác suất $1/n$, nên theo @eq:gdes-coordinate-decrease
$$ \mathbb{E} \bigl[ f(x_{k+1}) \bigm| x_k = x \bigr] = f(x) - \frac1n \sum_{i=1}^n \frac{g_i^2}{2 A_{ii}} \le f(x) - \frac{1}{2 n L_{\max}} \lVert g \rVert^2 . $$
Ma trận Hesse của $f$ là $A \succeq \mu I$, nên $f$ là $\mu$-lồi mạnh theo @prop:cvxf-hessian-bounds, và @eq:cvxf-pl cho $\lVert g \rVert^2 \ge 2\mu \bigl( f(x) - f^* \bigr)$. Thay vào và trừ đi $f^*$. Đó là @eq:gdes-coordinate-rate. Lấy kỳ vọng hai vế, điều này bỏ đi điều kiện, rồi quy nạp theo $k$.
:::

Vì $A_{ii} \le \lambda_{\max} = L \le \operatorname{tr} A \le n L_{\max}$, ta có $L_{\max} \le L \le n L_{\max}$. Một lượt quét gồm $n$ bước ngẫu nhiên nhân khoảng cách giá trị kỳ vọng với nhiều nhất $e^{-\mu / L_{\max}} \le e^{-\mu / L}$, còn một bước gradient có chi phí xấp xỉ như vậy nhân nó với $1 - \mu / L$ (@thm:gdes-strong-rate). Với $\kappa$ lớn, hai cận gần nhau khi $L_{\max} = L$, và lượt quét được lợi một thừa số cỡ $n$ khi $L$ gần $n L_{\max}$, như với $A = I + \mathbf{1} \mathbf{1}^{\mathsf T}$.

Với thứ tự tuần hoàn, một lượt quét là một bước của phép lặp Gauss-Seidel, như @sec:gdes-link-c1 giải thích; nó hội tụ với mọi $A$ đối xứng xác định dương (@prop:itm-gauss-seidel-spd). Các cận đã biết cho thứ tự tuần hoàn yếu hơn, dù trong thực tế nó thường nhanh hơn [@wright2015].

Trên @eq:gdes-valley, phương pháp hạ theo tọa độ kết thúc sau một lượt quét với mọi $\kappa$, vì điểm cực tiểu theo $x$ không phụ thuộc $y$. Phương pháp hạ theo tọa độ chỉ thấy số điều kiện qua sự liên kết giữa các biến. Vì thế @fig:gdes-coordinate quay thung lũng với $\kappa = 10$ đi $30$ độ, với $b = 0$. Thứ tự tuần hoàn tạo một đường bậc thang về $x^* = 0$, và mỗi bước sau bước đầu nhân $f$ với $A_{12}^2 / (A_{11} A_{22}) \approx 0.603$. Trung bình của thứ tự ngẫu nhiên giảm theo hệ số $0.801$ mỗi bước. Phương pháp hạ gradient với cỡ bước $1/L$ giảm theo hệ số $0.81$ mỗi bước, và một bước của nó tốn bằng hai bước theo tọa độ.

::: figure fig:gdes-coordinate {fig=c4-gdes-coordinate width=0.95}
Phương pháp hạ theo tọa độ trên $f(x) = \frac12 x^{\mathsf T} A x$, trong đó $A$ có các trị riêng $1$ và $10$ và các trục quay $30$ độ. (a) $10$ bước tuần hoàn đầu tiên từ $x_0 = (-2.5, -1)$, trên các tập mức qua $x_0$ và $x_2$. (b) $f(x_k)$ với thứ tự tuần hoàn, trung bình của thứ tự ngẫu nhiên, và cận của @prop:gdes-coordinate.
:::

::: check chk:gdes-practice
Một lần chạy phương pháp hạ gradient trên $f(x, y) = \frac12 (x^2 + 100 y^2)$ dừng khi $\lVert \nabla f(x_k) \rVert \le 10^{-3}$. @eq:gdes-stop-bounds bảo đảm điều gì cho $f(x_k) - f^*$ và cho $\lVert x_k - x^* \rVert$? Tìm phép co giãn Jacobi của ma trận Hesse, và cho biết phương pháp hạ gradient với $t = 1$ làm gì trên hàm đã co giãn.
:::
