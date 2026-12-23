---
title: "Các hàm có chứng chỉ"
source: content/P8-high-dimensional-probability/04-convex-distance/05-tcd-certificate.md
source_hash: "f299c00e"
translator: agent
reviewed_by: ""
---

Nhiều hàm của tổ hợp không có tính lồi nào. Nhưng một giá trị $f(x)$ thường có một chứng chỉ: một danh sách các tọa độ quan trọng đối với giá trị này, kèm các trọng số cho biết mỗi tọa độ quan trọng đến mức nào. Nếu $y$ trùng với $x$ trên các tọa độ quan trọng thì $f(y)$ không thể nhỏ hơn $f(x)$ nhiều. Khoảng cách lồi được tạo ra cho những hàm như vậy, vì nó cho phép dùng các trọng số khác nhau với mỗi $x$.

::: theorem thm:tcd-weights (Các hàm có trọng số) {lean="none: dựa trên thm:tcd-talagrand"}
Cho $f : S \to \mathbb{R}$ là một hàm Borel và cho $\sigma > 0$. Giả sử với mỗi $x \in S$ có một vectơ $\alpha(x) \in \mathbb{R}^n$ thỏa mãn $\alpha_i(x) \ge 0$ và $\lvert \alpha(x) \rvert \le \sigma$, sao cho
$$ f(x) \le f(y) + \sum_{i=1}^n \alpha_i(x) \, \mathbf{1}_{x_i \ne y_i} \qquad \text{với mọi } y \in S . $$ {#eq:tcd-weights}
Cho $Mf$ là một trung vị của $f(X)$. Khi đó với mỗi $t \ge 0$,
$$ \mathbb{P}\big( f(X) \ge Mf + t \big) \le 2e^{-t^2/(4\sigma^2)} , \qquad \mathbb{P}\big( f(X) \le Mf - t \big) \le 2e^{-t^2/(4\sigma^2)} . $$ {#eq:tcd-weights-tails}
:::

Các trọng số phụ thuộc vào $x$ nhưng không phụ thuộc vào $y$. Ta không đòi hỏi $\alpha$ là một hàm đo được của $x$. Hiệu bị chặn là trường hợp riêng $\alpha_i(x) = c_i$, với $\sigma^2 = \sum c_i^2$.

::: proof
Cho $a \in \mathbb{R}$ và $t > 0$, rồi đặt $A = \{ f \le a \}$ và $D = \{ f \ge a + t \}$. Giả sử cả hai tập đều khác rỗng, và lấy $x \in D$. Với mọi $y \in A$, từ @eq:tcd-weights ta được $\sum_i \alpha_i(x) \mathbf{1}_{x_i \ne y_i} \ge f(x) - f(y) \ge t$. Vậy $\alpha(x) \ne 0$. Dùng các giá $\alpha(x)/\lvert \alpha(x) \rvert$ trong @def:tcd-convex-distance, ta được $d_T(x, A) \ge t/\lvert \alpha(x) \rvert \ge t/\sigma$. Theo @cor:tcd-borel, $\mathbb{P}(f \le a) \, \mathbb{P}(f \ge a + t) \le e^{-t^2/(4\sigma^2)}$. Nếu một trong hai tập rỗng thì điều này hiển nhiên. Mức $a = Mf$ cho đuôi trên, và mức $a = Mf - t$ cho đuôi dưới. Với $t = 0$, cả hai cận bằng $2$.
:::

## Các trọng số phụ thuộc vào giá trị

Với một hàm đếm một thứ gì đó, độ dài của $\alpha(x)$ thường tăng theo $f(x)$.

::: proposition prop:tcd-self (Các trọng số bị chặn bởi chính hàm đó) {lean="none: dựa trên thm:tcd-talagrand"}
Cho $f : S \to [0, \infty)$ là một hàm Borel thỏa mãn @eq:tcd-weights với $\alpha_i(x) \ge 0$ và $\lvert \alpha(x) \rvert^2 \le f(x)$. Khi đó với $a \ge 0$ và $t > 0$,
$$ \mathbb{P}\big( f(X) \le a \big) \, \mathbb{P}\big( f(X) \ge a + t \big) \le \exp\Big( -\frac{t^2}{4(a + t)} \Big) . $$ {#eq:tcd-self}
Nói riêng, $\mathbb{P}(f(X) \ge Mf + t) \le 2 e^{-t^2/(4(Mf + t))}$, và $\mathbb{P}(f(X) \le Mf - t) \le 2e^{-t^2/(4Mf)}$ nếu $Mf > 0$.
:::

::: proof
Giả sử $A = \{ f \le a \}$ khác rỗng, và cho $f(x) \ge a + t$. Với mọi $y \in A$, tổng trong @eq:tcd-weights ít nhất là $f(x) - a > 0$. Chia cho $\lvert \alpha(x) \rvert \le \sqrt{f(x)}$:
$$ d_T(x, A) \ge \frac{f(x) - a}{\sqrt{f(x)}} = \sqrt{f(x)} - \frac a{\sqrt{f(x)}} \ge \sqrt{a + t} - \frac a{\sqrt{a + t}} = \frac t{\sqrt{a + t}} , $$
vì hiệu này tăng theo $f(x)$. Bây giờ @cor:tcd-borel cho ta @eq:tcd-self. Các mức $a = Mf$ và $a = Mf - t$ cho hai đuôi. Khi $t > Mf$, đuôi dưới bằng $0$, vì $f \ge 0$.
:::

Số tọa độ có $x_i = 1$ trong $\{0, 1\}^n$ là một ví dụ, với $\alpha_i(x) = x_i$.

## Các dãy con tăng

Cho $X_i = (U_i, V_i)$ là $n$ điểm độc lập có phân phối đều trên hình vuông $[0, 1]^2$. Một xích tăng là một tập gồm các điểm trong số này, trong đó $U_i < U_j$ kéo theo $V_i < V_j$ và không có hai điểm nào có chung một tọa độ. Gọi $L_n$ là số điểm lớn nhất của một xích tăng. @fig:tcd-increasing cho thấy một mẫu. Nếu ta sắp xếp các điểm theo tọa độ thứ nhất thì các tọa độ thứ hai của chúng có thứ tự ngẫu nhiên đều. Vậy $L_n$ có cùng phân phối với độ dài của một [[longest-increasing-subsequence|dãy con tăng dài nhất]] của một hoán vị ngẫu nhiên của $n$ số.

::: figure fig:tcd-increasing {fig=p8-tcd-increasing width=1.0 panels=2}
Bên trái: $200$ điểm ngẫu nhiên của hình vuông và một xích tăng có số điểm lớn nhất, là $25$ điểm. Bên phải: các giá trị của $L_n$ trong $2000$ mẫu với $n = 10^4$. Trung vị là $192$ (chấm). Thanh ở dưới trục là khoảng suy ra từ @cor:tcd-increasing, có xác suất ít nhất là $0.95$.
:::

::: corollary cor:tcd-increasing (Các dao động của xích dài nhất) {lean="none: dựa trên thm:tcd-talagrand"}
Cho $M$ là một trung vị của $L_n$. Khi đó $1 \le M \le 3 \sqrt n$, và với $t > 0$,
$$ \mathbb{P}(L_n \ge M + t) \le 2e^{-t^2/(4(M + t))} , \qquad \mathbb{P}(L_n \le M - t) \le 2e^{-t^2/(4M)} . $$ {#eq:tcd-increasing}
Nói riêng, $\mathbb{P}\big( \lvert L_n - M \rvert \ge s n^{1/4} \big) \le 4e^{-s^2/16}$ với $0 \le s \le n^{1/4}$.
:::

::: proof
*Các trọng số.* Với $x \in ([0, 1]^2)^n$, gọi $L(x)$ là số điểm lớn nhất của một xích. Đây là một hàm Borel, vì chỉ có hữu hạn tập chỉ số, và với mỗi tập chỉ số, các $x$ mà tại đó tập này là một xích tạo thành một tập Borel. Chọn một xích lớn nhất $I(x)$, và đặt $\alpha_i(x) = 1$ với $i \in I(x)$ và $0$ với các $i$ khác. Với $y$ bất kỳ, các chỉ số $i \in I(x)$ có $x_i = y_i$ tạo thành một xích của $y$, nên $L(y) \ge L(x) - \sum_i \alpha_i(x) \mathbf{1}_{x_i \ne y_i}$. Đây là @eq:tcd-weights, và $\lvert \alpha(x) \rvert^2 = L(x)$. Vậy @prop:tcd-self cho ta @eq:tcd-increasing.

*Trung vị.* Vì $L_n \ge 1$, ta cũng có $M \ge 1$. Với $n = 1$, trung vị là $1$. Cho $n \ge 2$ và $k = \lceil 3\sqrt n \rceil$, nên $k \ge 5$. Một tập cố định gồm $k$ chỉ số là một xích với xác suất $1/k!$. Theo cận hợp và bất đẳng thức $k! \ge (k/e)^k$,
$$ \mathbb{P}(L_n \ge k) \le \binom nk \frac1{k!} \le \frac{n^k}{(k!)^2} \le \Big( \frac{e^2n}{k^2} \Big)^k \le \Big( \frac{e^2}9 \Big)^5 < 0.38 . $$
Nếu một trung vị lớn hơn $3 \sqrt n$ thì biến cố $L_n \ge k$ có xác suất ít nhất là $\frac12$.

*Cửa sổ.* Với $t = sn^{1/4} \le \sqrt n$ ta có $M + t \le 4 \sqrt n$, nên cả hai số mũ đều không vượt quá $-\frac{s^2 \sqrt n}{16 \sqrt n}$. Với $s = 0$, cận là hiển nhiên.
:::

Vậy $L_n$ có cỡ không quá $\sqrt n$, và các dao động của nó có cỡ không quá $n^{1/4}$.

::: example ex:tcd-lis (Mười nghìn điểm)
Trong $2000$ mẫu với $n = 10^4$, trung vị của $L_n$ là $192$ và độ lệch chuẩn là $4.0$. Với $M = 192$, @eq:tcd-increasing cho một khoảng có độ dài $125.6$ chứa $L_n$ với xác suất ít nhất là $0.95$.
:::

::: check chk:tcd-certificate
1. Cho $f(x) = \max_i x_i$ trên $[0, 1]^n$. Hãy tìm các trọng số với $\sigma = 1$.
2. Vì sao $\alpha_i(x) = 1$ với mọi $i$ cũng là một cách chọn hợp lệ cho xích dài nhất, và cách chọn này cho kết quả gì?
:::
