---
title: "Các phép thử cho một hàm độc tài"
source: content/D9-boolean-functions/05-testing-and-learning/04-tlrn-dictators.md
source_hash: "d8dc3ef7"
translator: agent
reviewed_by: ""
---

Một hàm độc tài $x_i$ là một hàm chẵn lẻ với một tọa độ. Phép thử BLR chấp nhận mọi hàm chẵn lẻ, nên nó không thể phân biệt $x_1$ với $x_1 x_2 x_3$. Phép thử bầu cử của @sec:nstb-condorcet chấp nhận mọi hàm độc tài, nhưng nó cũng chấp nhận $-x_1$, và hàm này không phải là một hàm chẵn lẻ. Mục này chạy cả hai phép thử cùng nhau. Một hàm qua cả hai phép thử với xác suất cao thì gần một hàm độc tài. Sau đó ta xét một phép thử của Håstad. Phép thử này thêm nhiễu vào phép thử BLR và phát hiện các hàm chẵn lẻ có kích thước lớn.

## Phép thử bầu cử

Phép thử bầu cử dùng ba điểm $x, y, z$. Với mỗi tọa độ $i$, bộ ba $(x_i, y_i, z_i)$ có phân phối đều trên sáu bộ ba trong $\{-1, 1\}^3$ có các phần tử không đồng thời bằng nhau. Các bộ ba của các tọa độ khác nhau là độc lập. Phép thử chấp nhận khi $f(x)$, $f(y)$ và $f(z)$ không đồng thời bằng nhau. Theo cách nói của @sec:nstb-condorcet, các tọa độ là những người bỏ phiếu, mỗi người có một thứ tự xếp hạng ngẫu nhiên của ba ứng viên, và phép thử chấp nhận khi cuộc bầu cử theo $f$ có một kết quả hợp lý. Vậy theo @thm:nstb-kalai,

$$ \Pr[\text{phép thử bầu cử chấp nhận } f] = \frac{3}{4} - \frac{3}{4} \operatorname{Stab}_{-1/3}[f] . $$ {#eq:tlrn-election}

Một hàm độc tài $x_i$ chép lại bộ ba $(x_i, y_i, z_i)$, và bộ ba này không bao giờ có ba phần tử bằng nhau, nên hàm đó qua phép thử với xác suất $1$. Hàm $-x_i$ cũng vậy.

::: definition def:tlrn-dictator-test (Phép thử hàm độc tài) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $n \ge 1$. **Phép thử hàm độc tài** cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ chạy phép thử BLR (@def:tlrn-blr) và phép thử bầu cử với các lựa chọn ngẫu nhiên độc lập. Nó chấp nhận khi cả hai phép thử đều chấp nhận.
:::

Phép thử đặt $6$ câu hỏi. Nó dùng $2n$ bit ngẫu nhiên cân đối cho phép thử BLR, và $n$ lựa chọn độc lập có phân phối đều trong sáu bộ ba cho phép thử bầu cử. Thời gian chạy của nó là $O(n)$, trong một mô hình mà ở đó mỗi câu hỏi và mỗi lựa chọn ngẫu nhiên tốn một bước. Vì hai lần chạy là độc lập, phép thử chấp nhận với xác suất bằng tích của hai xác suất.

::: example ex:tlrn-dictator-table (Ba hàm)
Chương trình tính chính xác cả hai xác suất cho ba hàm trên $3$ bit.

| Hàm | BLR | Bầu cử | $\operatorname{Stab}_{-1/3}$ | Cả hai |
| --- | --- | --- | --- | --- |
| $x_1$ | $1$ | $1$ | $-\frac{1}{3}$ | $1$ |
| $x_1 x_2 x_3$ | $1$ | $\frac{7}{9}$ | $-\frac{1}{27}$ | $\frac{7}{9}$ |
| $\mathrm{Maj}_3$ | $\frac{5}{8}$ | $\frac{17}{18}$ | $-\frac{7}{27}$ | $\frac{85}{144}$ |

Mỗi phép thử trong hai phép thử đều thất bại với một hàm nào đó xa mọi hàm độc tài. Hàm $-x_1$ qua phép thử bầu cử với xác suất $1$, và phép thử BLR luôn bác bỏ nó, vì $-x_1 y_1 (x_1 y_1) = -1$. Hàm hằng $1$ luôn qua phép thử BLR, và phép thử bầu cử luôn bác bỏ nó.
:::

::: theorem thm:tlrn-dictator (Phép thử hàm độc tài hoạt động đúng) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $n \ge 1$ và $f \colon \{-1, 1\}^n \to \{-1, 1\}$. Mọi hàm độc tài qua phép thử hàm độc tài với xác suất $1$. Nếu $0 \le \delta < \frac{1}{8}$ và $f$ qua phép thử với xác suất ít nhất là $1 - \delta$, thì $f$ là $\delta$-gần một hàm độc tài $x_i$.
:::

::: proof
Kế hoạch: riêng mỗi phép thử cho một thông tin về các hệ số. Phép thử bầu cử đặt phần lớn trọng lượng ở mức $1$. Phép thử BLR cho một hệ số lớn. Hai thông tin này cùng nhau buộc hệ số lớn phải nằm ở mức $1$.

Một hàm độc tài là một hàm chẵn lẻ và luôn qua cả hai phép thử, như ta đã thấy. Bây giờ cho $f$ qua phép thử với xác suất $AB \ge 1 - \delta$, trong đó $A$ và $B$ là xác suất chấp nhận của phép thử bầu cử và của phép thử BLR. Cả hai số đều nhiều nhất là $1$, nên $A \ge 1 - \delta$ và $B \ge 1 - \delta$.

*Phép thử bầu cử.* Viết $W^k = W^k[f]$ (@def:wcub-weight). Theo @eq:nstb-stability, $\operatorname{Stab}_{-1/3}[f] = \sum_k (-\frac{1}{3})^k W^k$. Các số hạng với $k$ chẵn đều ít nhất là $0$. Số hạng với $k = 1$ là $-\frac{1}{3} W^1$, và một số hạng với $k \ge 3$ lẻ thì ít nhất là $-\frac{1}{27} W^k$. Cùng với $\sum_{k \ne 1} W^k = 1 - W^1$ từ đẳng thức Parseval,

$$ \operatorname{Stab}_{-1/3}[f] \ge -\frac{1}{3} W^1 - \frac{1}{27} (1 - W^1) . $$

Từ @eq:tlrn-election và $A \ge 1 - \delta$, ta được $\operatorname{Stab}_{-1/3}[f] \le -\frac{1}{3} + \frac{4}{3}\delta$. Ghép hai cận và nhân với $-27$: $8 W^1 + 1 \ge 9 - 36\delta$. Vậy

$$ W^1 \ge 1 - \frac{9}{2} \delta . $$ {#eq:tlrn-level-one}

*Phép thử BLR.* Chứng minh của @thm:tlrn-blr cho một tập $S^*$ có $\hat{f}(S^*) \ge 1 - 2\delta > 0$.

*Cả hai.* Giả sử $\lvert S^* \rvert \ne 1$. Khi đó $\hat{f}(S^*)^2$ không thuộc $W^1$, và đẳng thức Parseval cho

$$ 1 \ge W^1 + \hat{f}(S^*)^2 \ge 1 - \frac{9}{2}\delta + (1 - 2\delta)^2 = 2 - \frac{17}{2}\delta + 4\delta^2 . $$

Vậy $4\delta^2 - \frac{17}{2}\delta + 1 \le 0$. Các nghiệm của tam thức bậc hai này là $\frac{1}{8}$ và $2$, nên nó dương với $\delta < \frac{1}{8}$, và ta có mâu thuẫn. Vậy $S^* = \{i\}$ với một $i$ nào đó, và $\operatorname{dist}(f, x_i) = \frac{1}{2}(1 - \hat{f}(\{i\})) \le \delta$ theo @prop:tlrn-distance.
:::

Cận $\frac{1}{8}$ đến từ chứng minh, không đến từ một ví dụ. Chương trình kiểm tra định lý với mọi hàm trên $3$ và $4$ bit. Trong các hàm không $\delta$-gần một hàm độc tài, với $\delta$ là xác suất bác bỏ của chính hàm đó, xác suất bác bỏ nhỏ nhất là $\frac{2}{9}$ với $n = 3$ và với $n = 4$. Hàm chẵn lẻ $x_1 x_2 x_3$ đạt giá trị này: xác suất bác bỏ của nó là $\frac{2}{9}$ và khoảng cách của nó là $\frac{1}{2}$. Vậy với $n \ge 3$, không cận nào lớn hơn $\frac{2}{9}$ có thể thay cho $\frac{1}{8}$. @fig:tlrn-dictator vẽ $256$ hàm trên $3$ bit. O'Donnell chứng minh cùng định lý này với hằng số $0.1$, yếu hơn hằng số ở đây [@odonnell2014, Theorem 7.6]. Ông cũng nêu một phép thử với $3$ câu hỏi, chạy một trong hai phép thử, mỗi phép thử với xác suất $\frac{1}{2}$ [@odonnell2014, Theorem 7.7].

::: figure fig:tlrn-dictator {fig=d9-tlrn-dictator width=0.6}
Mỗi chấm là một trong $256$ hàm trên $3$ bit. Vị trí theo chiều ngang là xác suất $\delta$ để phép thử hàm độc tài bác bỏ hàm đó. Vị trí theo chiều dọc là khoảng cách của nó tới hàm độc tài gần nhất. Đường nét đứt đánh dấu $\delta = \frac{1}{8}$. Ở bên trái đường này, mọi chấm đều thuộc đường chéo hoặc nằm phía dưới đường chéo, đúng như @thm:tlrn-dictator nói.
:::

## Một phép thử có nhiễu

Chọn $x$ và $y$ theo phân phối đều, và chọn $w$ với các tọa độ độc lập, $w_i = 1$ với xác suất $\frac{1 + \rho}{2}$ và $w_i = -1$ trong trường hợp còn lại. Ở đây $0 \le \rho \le 1$, nên $\mathbb{E}[w_i] = \rho$. Đặt $z = x y w$, và chấp nhận khi $f(x) f(y) f(z) = 1$. Với $\rho = 1$, đây là phép thử BLR. Với $\rho < 1$, mỗi bit của $xy$ bị đổi với xác suất $\frac{1 - \rho}{2}$. Ta gọi đây là *phép thử có nhiễu*. Nó đặt $3$ câu hỏi.

::: proposition prop:tlrn-noise-test (Phép thử có nhiễu) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ và $0 \le \rho \le 1$.

1. Phép thử có nhiễu chấp nhận $f$ với xác suất $\frac{1}{2} + \frac{1}{2} \sum_S \rho^{\lvert S \rvert} \hat{f}(S)^3$.
2. Cho $0 < \rho < 1$ và $0 < \varepsilon \le \frac{1}{2}$, và cho $f$ là hàm lẻ: $f(-x) = -f(x)$ với mọi $x$. Nếu phép thử chấp nhận $f$ với xác suất ít nhất là $\frac{1}{2} + \varepsilon$, thì có một tập $S$ có kích thước lẻ sao cho $\hat{f}(S) \ge 2\varepsilon$ và
$$ \lvert S \rvert \le \frac{\ln (1/(2\varepsilon))}{\ln (1/\rho)} . $$
:::

::: proof
Phần 1. Như trong @lem:tlrn-blr-acceptance, ta cần $\mathbb{E}[f(x) f(y) f(xyw)]$. Cố định $w$. Theo @prop:wcub-convolution, $(f * f)(t) = \mathbb{E}_y[f(y) f(ty)] = \sum_S \hat{f}(S)^2 \chi_S(t)$. Với $t = xw$, ta có $ty = xyw$, nên

$$ \mathbb{E}_{x, y}[f(x) f(y) f(xyw)] = \mathbb{E}_x \Big[ f(x) \sum_S \hat{f}(S)^2 \chi_S(x) \chi_S(w) \Big] = \sum_S \hat{f}(S)^3 \chi_S(w) . $$

Các tọa độ của $w$ là độc lập, nên $\mathbb{E}[\chi_S(w)] = \prod_{i \in S} \mathbb{E}[w_i] = \rho^{\lvert S \rvert}$. Lấy trung bình theo $w$.

Phần 2. Vì $\chi_S(-x) = (-1)^{\lvert S \rvert} \chi_S(x)$, một hàm lẻ $f$ có $\hat{f}(S) = 0$ với mọi $S$ có kích thước chẵn. Đặt $M = \max_S \rho^{\lvert S \rvert} \hat{f}(S)$. Theo phần 1 và đẳng thức Parseval,

$$ 2\varepsilon \le \sum_S \rho^{\lvert S \rvert} \hat{f}(S) \cdot \hat{f}(S)^2 \le M \sum_S \hat{f}(S)^2 = M . $$

Lấy $S$ có $\rho^{\lvert S \rvert} \hat{f}(S) = M \ge 2\varepsilon > 0$. Khi đó $\hat{f}(S) \ne 0$, nên $\lvert S \rvert$ là số lẻ. Vì $\rho^{\lvert S \rvert} \le 1$, ta có $\hat{f}(S) \ge 2\varepsilon$. Vì $\hat{f}(S) \le 1$, ta có $\rho^{\lvert S \rvert} \ge 2\varepsilon$. Lấy logarit: $\lvert S \rvert \ln \rho \ge \ln(2\varepsilon)$, rồi chia cho $\ln \rho < 0$.
:::

Với $\rho = 0.9$, một hàm độc tài qua phép thử với xác suất $\frac{1}{2} + \frac{0.9}{2} = \frac{19}{20}$, và chương trình xác nhận giá trị này. Một hàm chẵn lẻ của $21$ bit qua phép thử với xác suất $\frac{1}{2} + \frac{1}{2} \cdot 0.9^{21} = 0.5547$, gần như một lần tung đồng xu cân đối. Với $\varepsilon = 0.05$ và $\rho = 0.9$, cận cho $\lvert S \rvert$ là $21.854$, nên $\lvert S \rvert \le 21$.

Phép thử có nhiễu cần $f$ là hàm lẻ, vì hàm hằng $1$ luôn qua phép thử. Ta có thể buộc hàm là hàm lẻ khi thiết kế các câu hỏi. Với $x_1 = 1$, ta đọc $f(x)$, và với $x_1 = -1$, ta dùng $-f(-x)$. Cách này gọi là phép gấp. O'Donnell nêu một dạng dùng một dấu ngẫu nhiên $b$ thay cho phép gấp [@odonnell2014, Section 7.4]. Trong công trình của Håstad [@hastad2001], các phép thử loại này được dùng để chứng minh rằng một số bài toán xấp xỉ là khó. Ta không chứng minh các kết quả đó.

::: check chk:tlrn-dictators

1. Vì sao riêng phép thử BLR không thể là một phép thử hàm độc tài?
2. Một hàm qua phép thử hàm độc tài với xác suất $0.95$. @thm:tlrn-dictator cho ta điều gì?
3. Tính xác suất để phép thử có nhiễu với $\rho = \frac{1}{2}$ chấp nhận $x_1 x_2 x_3$.
:::
