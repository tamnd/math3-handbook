---
title: "Vật săn mồi và con mồi"
source: content/N4-ordinary-differential-equations/11-phase-plane/04-phpl-lotka-volterra.md
source_hash: "50eb4f27"
translator: agent
reviewed_by: ""
---

Trong những năm 1920, Lotka và Volterra, vì những lý do khác nhau, đã viết ra cùng một mô hình của một loài con mồi và một loài vật săn mồi. Lotka đến từ hóa học và đang tìm những phản ứng có hành vi tuần hoàn. Volterra được nhà sinh học D'Ancona hỏi vì sao tỉ lệ cá săn mồi trong sản lượng đánh bắt ở biển Adriatic đã tăng lên trong Chiến tranh thế giới thứ nhất, khi việc đánh bắt ít đi. Mô hình có một tích phân đầu, nên các phương pháp của @sec:phpl-conservative áp dụng được, và các đường đẳng khuynh không của @sec:phpl-nullclines cho thấy hướng của chuyển động.

::: definition def:phpl-lotka-volterra (Hệ Lotka-Volterra)
Cho $a, b, c, d > 0$. **Hệ Lotka-Volterra** là
$$ x' = x (a - b y) , \qquad y' = y (-c + d x) $$ {#eq:phpl-lotka-volterra}
trên góc phần tư đóng $x, y \ge 0$. Ở đây $x$ là kích thước của quần thể con mồi và $y$ là kích thước của quần thể vật săn mồi.
:::

::: lean def:phpl-lotka-volterra
:::

Con mồi tăng với tốc độ $a$ khi không có vật săn mồi, và mỗi lần một con mồi gặp một vật săn mồi, với tốc độ tỉ lệ với $xy$, làm mất con mồi và nuôi vật săn mồi. Khi không có con mồi, vật săn mồi chết dần với tốc độ $c$. Như với các loài cạnh tranh của @sec:phpl-nullclines, các trục là bất biến, nên góc phần tư mở $Q$ bất biến. Trên các trục, các nghiệm là tường minh: $x = x_0 e^{at}$ với $y = 0$, và $y = y_0 e^{-ct}$ với $x = 0$. Vậy gốc tọa độ là một điểm yên ngựa với các trục là các đường phân lưu của nó. Điểm cân bằng duy nhất trong $Q$ là $\mathbf{p} = (c/d, \, a/b)$.

Phép đổi thời gian của @ex:exu-lotka-volterra-time-change, với thừa số $1/(xy)$, tìm ra một tích phân đầu trong trường hợp $a = b = c = d = 1$, và cách đó cũng dùng được trong trường hợp tổng quát. Đặt
$$ H(x, y) = d x - c \log x + b y - a \log y . $$ {#eq:phpl-lv-integral}
Dọc theo một nghiệm trong $Q$,
$$ \frac{d}{dt} H = \Big( d - \frac{c}{x} \Big) x (a - b y) + \Big( b - \frac{a}{y} \Big) y (dx - c) = (dx - c)(a - by) + (by - a)(dx - c) = 0 . $$

::: theorem thm:phpl-lotka-volterra (Các chu trình của Lotka và Volterra)
Mọi quỹ đạo của @eq:phpl-lotka-volterra trong $Q$ khác $\mathbf{p}$ là một quỹ đạo đóng bao quanh $\mathbf{p}$, đó là đường mức của $H$ đi qua các điểm của nó. Nếu $(x, y)$ là một nghiệm tuần hoàn với chu kỳ $T$, thì
$$ \frac1T \int_0^T x(t) \, dt = \frac{c}{d} , \qquad \frac1T \int_0^T y(t) \, dt = \frac{a}{b} . $$ {#eq:phpl-lv-averages}
:::

::: proof
Hàm $\varphi(x) = dx - c \log x$ trên $(0, \infty)$ có $\varphi''(x) = c/x^2 > 0$, đạt cực tiểu tại $x = c/d$, và dần tới $\infty$ khi $x \to 0$ và khi $x \to \infty$. Điều tương tự đúng với $\psi(y) = by - a \log y$, với cực tiểu tại $a/b$. Vậy $H = \varphi + \psi$ đạt cực tiểu $h_0$ tại $\mathbf{p}$, và với mỗi $h$ tập $K_h = \{ H \le h \}$ là một tập con compact của $Q$.

Cho $\mathbf{x}$ là một nghiệm đi qua một điểm $\mathbf{q} \ne \mathbf{p}$ của $Q$, và đặt $h = H(\mathbf{q}) > h_0$. Nghiệm ở lại trong tập mức $H = h$, một tập con của $K_h$, nên theo @thm:exu-blowup nó tồn tại với mọi thời gian. Các đường đẳng khuynh không $x = c/d$ và $y = a/b$ cắt $Q$ thành bốn miền mở. Dấu của các thừa số $a - by$ và $dx - c$ cho thấy trường hướng lên trên sang phải trong $R_1 = \{ x > c/d , \, y < a/b \}$, lên trên sang trái trong $R_2 = \{ x > c/d , \, y > a/b \}$, xuống dưới sang trái trong $R_3 = \{ x < c/d , \, y > a/b \}$, và xuống dưới sang phải trong $R_4 = \{ x < c/d , \, y < a/b \}$. Vậy chuyển động quanh $\mathbf{p}$ là ngược chiều kim đồng hồ. Nghiệm không thể ở lại trong một miền với mọi thời điểm về sau. Nếu nó ở lại, @prop:phpl-monotone sẽ làm nó hội tụ tới một điểm cân bằng của $K_h$, và điểm duy nhất là $\mathbf{p}$, nơi $H = h_0 \ne h$. Khi nó ở trong $R_1$ cả hai tọa độ đều tăng, nên nó chỉ có thể rời $R_1$ qua nửa đường thẳng $\{ y = a/b , \, x > c/d \}$, để đi vào $R_2$. Tương tự, nó đi từ $R_2$ sang $R_3$, từ $R_3$ sang $R_4$ và từ $R_4$ trở lại $R_1$, và nó cắt ngang mỗi nửa đường thẳng, vì ở đó một tọa độ có đạo hàm khác không.

Vậy nghiệm trở lại nửa đường thẳng $\{ y = a/b , \, x > c/d \}$ sau khi rời khỏi nó. Trên nửa đường thẳng này $H(x, a/b) = \varphi(x) + \psi(a/b)$, và $\varphi$ tăng ngặt với $x > c/d$, nên mức $h$ gặp nửa đường thẳng tại một điểm. Do đó nghiệm trở lại cùng một điểm, và nó tuần hoàn theo @exr:exu-periodic. Trong mỗi miền, tập mức là một cung đi từ một nửa đường thẳng tới nửa đường thẳng kế tiếp, vì ở đó dọc theo cung $y$ là một hàm đơn điệu của $x$, và nghiệm chạy dọc theo toàn bộ cung. Vậy quỹ đạo là toàn bộ đường mức.

Với các giá trị trung bình, chia phương trình thứ nhất cho $x$: $(\log x)' = a - b y$. Lấy tích phân trên một chu kỳ cho $0 = \log x(T) - \log x(0) = aT - b \int_0^T y \, dt$. Tương tự, $(\log y)' = -c + d x$ cho giá trị trung bình của $x$.
:::

::: lean thm:phpl-lotka-volterra
:::

Các giá trị trung bình không phụ thuộc vào quỹ đạo. Một chu trình lớn và một chu trình nhỏ có cùng các quần thể trung bình, và đó là các tọa độ của điểm cân bằng.

::: example ex:phpl-lv-numbers (Tính một chu trình)
Lấy $x' = x(2 - y)$, $y' = y(x - 1)$, tức là $a = 2$ và $b = c = d = 1$, với $\mathbf{p} = (1, 2)$. Ma trận Jacobi tại $\mathbf{p}$ là $\begin{pmatrix} 0 & -1 \\ 2 & 0 \end{pmatrix}$, với các trị riêng $\pm i\sqrt2$, nên các chu trình nhỏ có chu kỳ gần $2\pi/\sqrt2 = 4.4429$. Các quỹ đạo đi qua $(x_0, 2)$ có các chu kỳ $4.4455$, $4.4955$, $4.6149$, $4.9560$ và $5.3754$ với $x_0 = 1.1$, $1.5$, $2$, $3$ và $4$: các chu trình lớn hơn mất nhiều thời gian hơn. Quỹ đạo đi qua $(2, 2)$ đạt $y = 3.321$ ở đỉnh và $y = 1.087$ ở đáy, và $x$ giảm xuống $0.406$. Trên một chu kỳ, các giá trị trung bình tính bằng số của $x$ và $y$ khớp với $1$ và $2$ tới năm chữ số. @fig:phpl-lotka-volterra cho thấy chân dung pha, và @fig:phpl-populations cho thấy các quần thể theo thời gian.
:::

::: figure fig:phpl-lotka-volterra {fig=n4-phpl-lotka-volterra width=0.65}
Các quỹ đạo của $x' = x(2 - y)$, $y' = y(x - 1)$ đi qua $(x_0, 2)$ với $x_0 = 1.25$, $1.5$, $2$, $3$ và $4$, với các mũi tên chỉ chuyển động ngược chiều kim đồng hồ quanh điểm cân bằng $(1, 2)$ (chấm). Các đường đẳng khuynh không $x = 1$ và $y = 2$ (nét đứt) cắt góc phần tư thành bốn miền của chứng minh @thm:phpl-lotka-volterra. Quỹ đạo đi qua $(2, 2)$ có màu nhấn.
:::

::: figure fig:phpl-populations {fig=n4-phpl-populations width=1.0}
Con mồi $x(t)$ (màu nhấn) và vật săn mồi $y(t)$ (màu đậm) với nghiệm có $x(0) = y(0) = 2$, trên hai chu kỳ dài $4.615$. Các đường nét đứt là các giá trị trung bình $1$ và $2$. Mỗi đỉnh của vật săn mồi đến sau một đỉnh của con mồi.
:::

## Đánh bắt cá

Volterra dùng các giá trị trung bình để trả lời câu hỏi của D'Ancona. Giả sử việc đánh bắt lấy đi cả hai loài với cùng tốc độ $\varepsilon$, với $0 < \varepsilon < a$. Hệ trở thành
$$ x' = x (a - \varepsilon - b y) , \qquad y' = y (-c - \varepsilon + d x) , $$
lại có dạng @eq:phpl-lotka-volterra. Theo @thm:phpl-lotka-volterra, các giá trị trung bình bây giờ là $(c + \varepsilon)/d$ với con mồi và $(a - \varepsilon)/b$ với vật săn mồi. Đánh bắt vừa phải làm tăng quần thể con mồi trung bình và làm giảm quần thể vật săn mồi trung bình. Đánh bắt ít hơn có tác động ngược lại, và đó là điều D'Ancona đã thấy trong sản lượng đánh bắt của những năm chiến tranh. Volterra gọi đây là định luật nhiễu loạn các giá trị trung bình. Cùng lập luận đó áp dụng cho một loại thuốc trừ sâu giết cả một loài sâu hại và thiên địch tự nhiên của nó: nó có thể làm tăng số sâu hại trung bình.

::: pitfall pit:phpl-lv-fragile (Các chu trình dễ vỡ)
Các quỹ đạo đóng của @thm:phpl-lotka-volterra đến từ tích phân đầu chính xác $H$, và một thay đổi nhỏ trong mô hình có thể phá hủy tất cả chúng. Nếu con mồi cũng cạnh tranh với chính nó, như trong $x' = x(a - ex - by)$ với một $e > 0$ nhỏ, thì không có quỹ đạo đóng nào cả, và các nghiệm xoáy vào một điểm cân bằng (@sec:phpl-dulac cho thấy điều này). Vậy mô hình giải thích vì sao các quần thể dao động, nhưng không nên coi họ các chu trình của nó, với một biên độ cố định bởi các giá trị ban đầu, là một sự thật của tự nhiên.
:::

::: check chk:phpl-lotka-volterra
1. Tìm điểm cân bằng trong góc phần tư mở của $x' = x(3 - y)$, $y' = y(-2 + x/2)$, và giá trị trung bình của $y$ dọc theo mỗi chu trình.
2. Tại những điểm nào của một chu trình của @eq:phpl-lotka-volterra thì quần thể con mồi đạt cực đại?
3. Dùng hàm $H$ của @eq:phpl-lv-integral để chứng tỏ rằng không có nghiệm nào trong $Q$ dần tới một điểm của trục $y = 0$.
:::
