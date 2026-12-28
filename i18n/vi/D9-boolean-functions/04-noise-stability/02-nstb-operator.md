---
title: "Toán tử nhiễu"
source: content/D9-boolean-functions/04-noise-stability/02-nstb-operator.md
source_hash: "904bcf0b"
translator: agent
reviewed_by: ""
---

Một bản sao có nhiễu của một điểm giữ mỗi tọa độ với một xác suất nào đó, và đổi dấu tọa độ đó trong trường hợp còn lại. Ta mô tả bản sao bằng hệ số tương quan giữa một tọa độ và bản sao của nó. Hệ số tương quan $\rho = 1$ cho một bản sao hoàn hảo, $\rho = 0$ cho một điểm mới độc lập, và $\rho = -1$ cho điểm $-x$.

::: definition def:nstb-correlated (Cặp đầu vào tương quan) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Cho $n \ge 0$ và $-1 \le \rho \le 1$. Một cặp $(x, y)$ gồm hai điểm ngẫu nhiên của $\{-1, 1\}^n$ là một **cặp đầu vào tương quan** với hệ số tương quan $\rho$, nói gọn là một cặp đầu vào tương quan với hệ số $\rho$, nếu nó thỏa hai điều kiện sau: $n$ cặp $(x_1, y_1), \dots, (x_n, y_n)$ là độc lập, và mỗi cặp có phân phối
$$ \Pr[x_i = a, \ y_i = b] = \frac{1 + \rho a b}{4} \qquad (a, b \in \{-1, 1\}) . $$ {#eq:nstb-correlated}
:::

Lấy tổng @eq:nstb-correlated theo $b$: mỗi $x_i$ bằng $1$ hoặc $-1$ với xác suất $\frac{1}{2}$. Vậy $x$ có phân phối đều trên hình lập phương, và theo cùng cách đó $y$ có phân phối đều. Phân phối này đối xứng theo $x$ và $y$, và $\mathbb{E}[x_i y_i] = \frac{1 + \rho}{4} \cdot 2 - \frac{1 - \rho}{4} \cdot 2 = \rho$. Khi biết $x_i = a$, bản sao $y_i$ bằng $a$ với xác suất $\frac{1 + \rho}{2}$ và bằng $-a$ với xác suất $\frac{1 - \rho}{2}$.

Từ đây ta có một cách tạo ra cặp này. Chọn $x$ có phân phối đều. Sau đó, với mỗi $i$, đổi dấu $x_i$ với xác suất $\delta = \frac{1 - \rho}{2}$, một cách độc lập giữa các $i$ khác nhau. Kết quả là $y$. Với một điểm cố định $x$, cùng cách đó cho một điểm ngẫu nhiên $y$ mà ta gọi là một bản sao của $x$ tương quan với hệ số $\rho$. Chiếc máy của @sec:nstb-opening có $\delta = \frac{1}{10}$ và $\rho = 0.8$.

::: definition def:nstb-noise-operator (Toán tử nhiễu, độ ổn định với nhiễu và độ nhạy với nhiễu) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \mathbb{R}$ và $-1 \le \rho \le 1$.

1. **Toán tử nhiễu** $T_\rho$ biến $f$ thành hàm $T_\rho f(x) = \mathbb{E}[f(y)]$, trong đó $y$ là một bản sao của $x$ tương quan với hệ số $\rho$.
2. **Độ ổn định với nhiễu** của $f$ tại $\rho$ là $\operatorname{Stab}_\rho[f] = \mathbb{E}[f(x) f(y)]$, trong đó $(x, y)$ là một cặp đầu vào tương quan với hệ số $\rho$.
3. Cho $f$ là hàm Boole và $0 \le \delta \le 1$. **Độ nhạy với nhiễu** của $f$ tại $\delta$ là $\operatorname{NS}_\delta[f] = \Pr[f(x) \ne f(y)]$, trong đó $(x, y)$ là một cặp đầu vào tương quan với hệ số $1 - 2\delta$.
:::

Vậy $\operatorname{NS}_\delta[f]$ là xác suất để nhiễu với tỉ lệ $\delta$ làm thay đổi giá trị của $f$. Ba số của @sec:nstb-opening là $\operatorname{NS}_{1/10}$ của ba hàm. Giá trị $T_\rho f(x)$ là một trung bình của các giá trị của $f$, nên nó nằm giữa giá trị nhỏ nhất và giá trị lớn nhất của $f$. Trong chương này, một công thức có $\delta$ dùng xác suất lật, và một công thức có $\rho$ dùng hệ số tương quan. Hai số này liên hệ với nhau bởi $\rho = 1 - 2\delta$.

::: proposition prop:nstb-noise-operator (Toán tử nhiễu trên khai triển Fourier) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Cho $-1 \le \rho, \sigma \le 1$, và cho $f \colon \{-1, 1\}^n \to \mathbb{R}$. Ở đây $0^0 = 1$.

1. $T_\rho \chi_S = \rho^{|S|} \chi_S$ với mỗi $S \subseteq [n]$, và
$$ T_\rho f = \sum_{S \subseteq [n]} \rho^{|S|} \hat{f}(S) \, \chi_S . $$ {#eq:nstb-noise-operator}
2. $T_\rho T_\sigma f = T_{\rho \sigma} f$.
:::

::: proof
Cố định $x$, và cho $y$ là một bản sao của $x$ tương quan với hệ số $\rho$. Tọa độ $y_i$ bằng $x_i$ với xác suất $\frac{1 + \rho}{2}$ và bằng $-x_i$ trong trường hợp còn lại, nên $\mathbb{E}[y_i] = \rho x_i$. Các tọa độ $y_i$ là độc lập. Vậy trung bình của tích $\chi_S(y) = \prod_{i \in S} y_i$ là tích của các trung bình:
$$ T_\rho \chi_S(x) = \prod_{i \in S} \mathbb{E}[y_i] = \prod_{i \in S} \rho x_i = \rho^{|S|} \chi_S(x) . $$
Ánh xạ $f \mapsto T_\rho f$ là tuyến tính, vì trung bình là tuyến tính. Áp dụng nó cho khai triển $f = \sum_S \hat{f}(S) \chi_S$ của @thm:wcub-expansion. Ta được @eq:nstb-noise-operator.

Với phần 2, phần 1 cho $T_\sigma f = \sum_S \sigma^{|S|} \hat{f}(S) \chi_S$. Vậy hệ số của $T_\sigma f$ tại $S$ là $\sigma^{|S|} \hat{f}(S)$. Áp dụng phần 1 cho $T_\sigma f$: hệ số của $T_\rho T_\sigma f$ tại $S$ là $\rho^{|S|} \sigma^{|S|} \hat{f}(S) = (\rho \sigma)^{|S|} \hat{f}(S)$. Đây là hệ số của $T_{\rho \sigma} f$.
:::

Vậy $T_\rho$ nhân phần ở mức $k$ với $\rho^k$. Với $0 < \rho < 1$, các mức cao co lại nhiều nhất. Toán tử $T_1$ là ánh xạ đồng nhất, và $T_0 f$ là hằng số $\hat{f}(\emptyset) = \mathbb{E}[f]$, vì $0^0 = 1$ và $0^k = 0$ với $k \ge 1$. Phần 2 nói rằng hai lượt nhiễu với các hệ số tương quan $\rho$ và $\sigma$ tạo thành một lượt nhiễu với hệ số tương quan $\rho \sigma$.

::: proposition prop:nstb-stability (Độ ổn định với nhiễu từ các trọng lượng) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Cho $-1 \le \rho \le 1$, cho $f, g \colon \{-1, 1\}^n \to \mathbb{R}$, và cho $(x, y)$ là một cặp đầu vào tương quan với hệ số $\rho$.

1. $\mathbb{E}[f(x) g(y)] = \langle f, T_\rho g \rangle = \sum_S \rho^{|S|} \hat{f}(S) \hat{g}(S)$. Nói riêng,
$$ \operatorname{Stab}_\rho[f] = \sum_{S \subseteq [n]} \rho^{|S|} \hat{f}(S)^2 = \sum_{k=0}^{n} \rho^k \, W^k[f] . $$ {#eq:nstb-stability}
2. Nếu $f$ là hàm Boole và $0 \le \delta \le 1$, thì
$$ \operatorname{NS}_\delta[f] = \frac{1}{2} - \frac{1}{2} \operatorname{Stab}_{1 - 2\delta}[f] = \frac{1}{2} \sum_{k=0}^{n} \big( 1 - (1 - 2\delta)^k \big) W^k[f] . $$ {#eq:nstb-sensitivity}
3. Cho $f$ là hàm Boole với $\mathbb{E}[f] = 0$, và cho $0 < \rho \le 1$. Khi đó $\operatorname{Stab}_\rho[f] \le \rho$. Với $\rho < 1$, đẳng thức xảy ra khi và chỉ khi $f$ là một hàm độc tài $x_i$ hoặc hàm đối $-x_i$ của nó.
:::

Phần 3 dùng một bổ đề nhỏ.

::: lemma lem:nstb-degree-one (Toàn bộ trọng lượng ở mức 1) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Nếu $f$ là hàm Boole và $W^1[f] = 1$, thì $f = x_i$ hoặc $f = -x_i$ với một chỉ số $i$.
:::

::: proof
Theo đẳng thức Parseval (@thm:wcub-parseval), các trọng lượng của $f$ có tổng $\mathbb{E}[f^2] = 1$. Vậy toàn bộ trọng lượng nằm ở mức 1, và $f = \sum_i a_i x_i$ với $a_i = \hat{f}(\{i\})$. Cố định $i$ và $x$. Khi đó $f(x) - f(x^{\oplus i}) = 2 a_i x_i$. Vế trái bằng $-2$, $0$ hoặc $2$, vì $f$ nhận các giá trị $\pm 1$. Vậy $a_i \in \{-1, 0, 1\}$. Vì $\sum_i a_i^2 = W^1[f] = 1$, có đúng một $a_i$ bằng $\pm 1$, và các $a_i$ khác bằng $0$.
:::

Bây giờ ta chứng minh @prop:nstb-stability.

::: proof
*Phần 1.* Khi biết $x$, điểm $y$ là một bản sao của $x$ tương quan với hệ số $\rho$, theo nhận xét sau @def:nstb-correlated. Vậy trung bình của $g(y)$ khi biết $x$ là $T_\rho g(x)$. Khi đó $\mathbb{E}[f(x) g(y)] = \mathbb{E}[f(x) \, T_\rho g(x)] = \langle f, T_\rho g \rangle$. Theo @prop:nstb-noise-operator, hệ số của $T_\rho g$ tại $S$ là $\rho^{|S|} \hat{g}(S)$. Đẳng thức Plancherel (@thm:wcub-parseval) cho tổng này. Với $g = f$, nhóm các tập $S$ theo kích thước $k$ của chúng. Tổng của các $\hat{f}(S)^2$ với $|S| = k$ là $W^k[f]$ (@def:wcub-weight).

*Phần 2.* Với các giá trị $\pm 1$, $f(x) f(y) = 1$ khi $f(x) = f(y)$ và bằng $-1$ trong trường hợp còn lại. Vậy $f(x) f(y) = 1 - 2 \cdot \mathbf{1}[f(x) \ne f(y)]$. Lấy trung bình với $\rho = 1 - 2\delta$: $\operatorname{Stab}_{1 - 2\delta}[f] = 1 - 2 \operatorname{NS}_\delta[f]$. Để có dạng thứ hai, viết $1 = \sum_k W^k[f]$ theo đẳng thức Parseval và dùng @eq:nstb-stability.

*Phần 3.* Vì $\mathbb{E}[f] = 0$, trọng lượng $W^0[f] = \hat{f}(\emptyset)^2$ bằng $0$. Với $k \ge 1$ và $0 < \rho \le 1$, ta có $\rho^k \le \rho$. Vậy $\operatorname{Stab}_\rho[f] \le \rho \sum_{k \ge 1} W^k[f] = \rho$. Cho $\rho < 1$. Khi đó $\rho^k < \rho$ với $k \ge 2$, và đẳng thức đòi hỏi $W^k[f] = 0$ với mọi $k \ge 2$. Khi đó $W^1[f] = 1$, và @lem:nstb-degree-one cho $f = \pm x_i$. Ngược lại, $\pm x_i$ có toàn bộ trọng lượng ở mức 1, và độ ổn định với nhiễu của nó là $\rho$.
:::

Với một hàm nhận các giá trị $0$ và $1$, phần 2 là sai, như mục lỗi hay gặp dưới đây cho thấy. Phần 3 nói rằng, trong các quy tắc công bằng với hai ứng viên, hàm độc tài ít thay đổi kết quả nhất dưới nhiễu với $\rho > 0$. Nhưng hàm độc tài trao toàn bộ quyền lực cho một người bỏ phiếu. Chương 10 chứng minh rằng trong các quy tắc công bằng mà tất cả những người bỏ phiếu đều có độ ảnh hưởng nhỏ, hàm đa số là ổn định nhất, sai khác một lượng nhỏ.

::: example ex:nstb-majority-three (Hàm đa số của ba phiếu)
Theo @prop:wcub-majority, $\mathrm{Maj}_3 = \frac{1}{2}(x_1 + x_2 + x_3) - \frac{1}{2} x_1 x_2 x_3$. Vậy
$$ \begin{aligned} T_\rho \mathrm{Maj}_3 &= \frac{\rho}{2}(x_1 + x_2 + x_3) - \frac{\rho^3}{2} x_1 x_2 x_3 , \\ \operatorname{Stab}_\rho[\mathrm{Maj}_3] &= \frac{3}{4} \rho + \frac{1}{4} \rho^3 . \end{aligned} $$
Tại $x = (1, 1, 1)$ và $\rho = 0.8$, $T_\rho \mathrm{Maj}_3(x) = \frac{1}{2}(2.4 - 0.512) = 0.944$. Hãy kiểm tra trực tiếp: đa số của bản sao bằng $-1$ khi có ít nhất hai trong ba dấu bị đổi. Điều này có xác suất $3 \cdot 0.1^2 \cdot 0.9 + 0.1^3 = 0.028$, và $1 - 2 \cdot 0.028 = 0.944$. Với $\delta = 0.1$, @eq:nstb-sensitivity cho $\operatorname{NS}_{0.1}[\mathrm{Maj}_3] = \frac{1}{2}(1 - 0.728) = 0.136 = \frac{17}{125}$.
:::

::: pitfall pit:nstb-zero-one (Các giá trị 0 và 1)
Cho $g = (1 - x_1)/2$, tức là hàm độc tài với các giá trị $0$ và $1$. Khi đó $\mathbb{E}[g(x) g(y)] = \Pr[x_1 = y_1 = -1] = \frac{1 + \rho}{4}$. Tại $\rho = 1$, số này bằng $\frac{1}{2}$, và $\frac{1}{2}(1 - \frac{1}{2}) = \frac{1}{4}$ không bằng $\Pr[g(x) \ne g(y)] = 0$. Phần 2 của @prop:nstb-stability cần các giá trị $\pm 1$. Với $0$ và $1$, thay vào đó, hãy dùng $\Pr[g(x) \ne g(y)] = \mathbb{E}[(g(x) - g(y))^2]$.
:::

::: check chk:nstb-operator

1. Tìm $T_\rho (x_1 x_2)$, và giá trị của nó tại $\rho = 0$.
2. Chỉ ra rằng $\operatorname{Stab}_{-1}[f] = \mathbb{E}[f(x) f(-x)]$. Giá trị này bằng bao nhiêu với một hàm Boole $f$ thỏa $f(-x) = -f(x)$?
3. $T_{0.8} \mathrm{Maj}_3$ có phải là một hàm Boole không?
:::
