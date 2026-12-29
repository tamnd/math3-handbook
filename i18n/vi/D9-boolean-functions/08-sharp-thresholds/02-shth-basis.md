---
title: "Hình lập phương với các bit lệch và cơ sở Fourier của nó"
source: content/D9-boolean-functions/08-sharp-thresholds/02-shth-basis.md
source_hash: "b901250d"
translator: agent
reviewed_by: ""
---

Trên hình lập phương với các bit cân đối của Chương 1, các đặc trưng $\chi_S(x) = \prod_{i \in S} x_i$ tạo thành một cơ sở trực chuẩn. Với các bit lệch thì không. Lấy một bit $b \in \{0, 1\}$ với $\Pr[b = 1] = p = \frac{1}{4}$. Trung bình của nó là $\frac{1}{4}$ và phương sai của nó là $p(1 - p) = \frac{3}{16}$. Tịnh tiến và co giãn nó: hàm $\varphi(b) = (b - p)/\sqrt{p(1 - p)}$ có $\varphi(1) = \sqrt{3}$ và $\varphi(0) = -1/\sqrt{3}$. Trung bình của hàm này là $\frac{1}{4} \sqrt{3} - \frac{3}{4} \cdot \frac{1}{\sqrt{3}} = 0$, và mômen bậc hai của nó là $\frac{1}{4} \cdot 3 + \frac{3}{4} \cdot \frac{1}{3} = 1$. Cặp $1, \varphi$ là một cơ sở trực chuẩn của các hàm của một bit. Tích của các hàm như vậy cũng cho một cơ sở trực chuẩn trên $n$ bit.

## Cơ sở

Trong mục này, $0 < p < 1$ cố định, và $\sigma = \sqrt{p(1 - p)} > 0$. Mỗi điểm của $\{0, 1\}^n$ có khối lượng dương theo $\mu_p$. Vậy $\langle f, g \rangle = \mathbb{E}_{\mu_p}[f g]$ là một tích trong trên các hàm thực trên $\{0, 1\}^n$, một không gian có số chiều $2^n$.

::: definition def:shth-basis (Cơ sở Fourier lệch $p$) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Cho $0 < p < 1$ và $\sigma = \sqrt{p(1 - p)}$. Với $b \in \{0, 1\}$, đặt $\varphi(b) = (b - p)/\sigma$. Với $S \subseteq [n]$, đặt $\varphi_S(x) = \prod_{i \in S} \varphi(x_i)$, với $\varphi_\emptyset = 1$. Các hàm $\varphi_S$ tạo thành **cơ sở Fourier lệch p**. Với $f \colon \{0, 1\}^n \to \mathbb{R}$, hệ số Fourier lệch $p$ của $f$ tại $S$ là $\hat{f}(S) = \mathbb{E}_{\mu_p}[f \varphi_S]$.
:::

Các hệ số phụ thuộc vào $p$. Khi hai giá trị của $p$ cùng xuất hiện, ta nói rõ ta dùng giá trị nào. Các giá trị của $\varphi$ là $\varphi(1) = \sqrt{(1 - p)/p}$ và $\varphi(0) = -\sqrt{p/(1 - p)}$, và hiệu của chúng là $1/\sigma$.

::: proposition prop:shth-basis (Khai triển trong cơ sở lệch) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Cho $0 < p < 1$, $n \ge 0$ và $f \colon \{0, 1\}^n \to \mathbb{R}$.

1. $2^n$ hàm $\varphi_S$ là trực chuẩn theo $\mu_p$, và $f = \sum_{S \subseteq [n]} \hat{f}(S) \, \varphi_S$.
2. $\mathbb{E}[f^2] = \sum_S \hat{f}(S)^2$, $\mathbb{E}[f] = \hat{f}(\emptyset)$ và $\operatorname{Var}(f) = \sum_{S \ne \emptyset} \hat{f}(S)^2$.
3. Cho $i \in [n]$ và $g_i(x) = \sigma \big( f(x^{i \to 1}) - f(x^{i \to 0}) \big)$. Khi đó $g_i = \sum_{S \ni i} \hat{f}(S) \, \varphi_{S \setminus \{i\}}$, và
$$ \sum_{S \ni i} \hat{f}(S)^2 = \mathbb{E}[g_i^2] = \sigma^2 \, \mathbb{E}\big[ (f(x^{i \to 1}) - f(x^{i \to 0}))^2 \big] . $$
:::

::: proof
Phần 1. Theo $\mu_p$, các tọa độ $x_1, \dots, x_n$ độc lập, nên các biến $X_i = \varphi(x_i)$ độc lập. Mỗi biến có $\mathbb{E}[X_i] = (p - p)/\sigma = 0$ và $\mathbb{E}[X_i^2] = p(1 - p)/\sigma^2 = 1$. Theo @ex:infl-multilinear, các tích $\varphi_S = \prod_{i \in S} X_i$ là trực chuẩn. Các vectơ trực chuẩn thì độc lập tuyến tính, và có $2^n$ vectơ như vậy trong một không gian có số chiều $2^n$. Vậy chúng tạo thành một cơ sở, và hệ số của $f$ tại $\varphi_S$ là $\langle f, \varphi_S \rangle = \hat{f}(S)$. Với $n = 0$, hàm duy nhất là một hằng số $c = c \, \varphi_\emptyset$.

Phần 2. Khai triển $\mathbb{E}[f^2] = \langle f, f \rangle$ trong cơ sở trực chuẩn. Ngoài ra $\mathbb{E}[f] = \langle f, \varphi_\emptyset \rangle = \hat{f}(\emptyset)$, và $\operatorname{Var}(f) = \mathbb{E}[f^2] - \hat{f}(\emptyset)^2$.

Phần 3. Tách khai triển theo việc $S$ có chứa $i$ hay không:

$$ f = a + \varphi(x_i) \, b , \qquad a = \sum_{S \not\ni i} \hat{f}(S) \, \varphi_S , \qquad b = \sum_{S \ni i} \hat{f}(S) \, \varphi_{S \setminus \{i\}} . $$

Cả $a$ và $b$ đều không phụ thuộc vào $x_i$. Vậy $f(x^{i \to 1}) - f(x^{i \to 0}) = (\varphi(1) - \varphi(0)) \, b(x) = b(x)/\sigma$, và $g_i = b$. Các hàm $\varphi_{S \setminus \{i\}}$ với $S \ni i$ là các phần tử phân biệt của cơ sở, nên $\mathbb{E}[b^2] = \sum_{S \ni i} \hat{f}(S)^2$.
:::

Với $p = \frac{1}{2}$, $\varphi(b) = 2b - 1$ là số đối của dấu mà Chương 1 gán cho bit $b$. Vậy $\varphi_S = (-1)^{\lvert S \rvert} \chi_S$, và cơ sở này là tập các đặc trưng của Chương 1, sai khác về dấu.

## Độ ảnh hưởng trên hình lập phương với các bit lệch

::: definition def:shth-influence (Độ ảnh hưởng của một tọa độ với các bit lệch) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Cho $A \subseteq \{0, 1\}^n$, $i \in [n]$ và $0 \le p \le 1$. Tọa độ $i$ là một tọa độ then chốt đối với $A$ tại $x$ nếu có đúng một trong hai điểm $x^{i \to 0}$ và $x^{i \to 1}$ thuộc $A$. *Độ ảnh hưởng lệch $p$* của $i$ và *tổng độ ảnh hưởng lệch $p$* của $A$ là

$$ \begin{aligned} \operatorname{Inf}_i^{(p)}[A] &= \Pr_{x \sim \mu_p}[i \text{ là tọa độ then chốt đối với } A \text{ tại } x] , \\ \mathbf{I}^{(p)}[A] &= \sum_{i = 1}^n \operatorname{Inf}_i^{(p)}[A] . \end{aligned} $$
:::

Việc $i$ có là tọa độ then chốt tại $x$ hay không không phụ thuộc vào $x_i$. Vậy xác suất này không đổi nếu tọa độ $i$ có một độ lệch khác, và @sec:shth-russo dùng điều này. Cho $p = \frac{1}{2}$, và cho $F$ bằng $-1$ trên $A$ và bằng $1$ ngoài $A$. Khi đó định nghĩa này phù hợp với @def:infl-influence: việc đổi bit $i$ làm đổi giá trị của $F$ khi và chỉ khi $i$ là tọa độ then chốt. Khi đó $\operatorname{Inf}_i^{(1/2)}[A] = \operatorname{Inf}_i[F]$ và $\mathbf{I}^{(1/2)}[A] = \mathbf{I}[F]$.

::: corollary cor:shth-influence-fourier (Độ ảnh hưởng và các hệ số) {lean="none: planned for Math3/D9/Ch08Threshold.lean, which is not written yet"}
Cho $0 < p < 1$, $\sigma^2 = p(1 - p)$, $A \subseteq \{0, 1\}^n$ và $f = 1_A$. Khi đó

$$ \sum_{S \ni i} \hat{f}(S)^2 = \sigma^2 \operatorname{Inf}_i^{(p)}[A] , \qquad \sum_{S} \lvert S \rvert \, \hat{f}(S)^2 = \sigma^2 \, \mathbf{I}^{(p)}[A] , $$

và $\mu_p(A) (1 - \mu_p(A)) \le \sigma^2 \, \mathbf{I}^{(p)}[A]$.
:::

::: proof
Hiệu $f(x^{i \to 1}) - f(x^{i \to 0})$ bằng $\pm 1$ khi $i$ là tọa độ then chốt tại $x$ và bằng $0$ trong trường hợp ngược lại. Vậy bình phương của nó là hàm chỉ thị của biến cố này, và phần 3 của @prop:shth-basis cho công thức thứ nhất. Lấy tổng theo $i$: mỗi $S$ xuất hiện $\lvert S \rvert$ lần, mỗi lần ứng với một phần tử của nó. Cuối cùng, $\operatorname{Var}(f) = \mu_p(A) - \mu_p(A)^2$, và $\sum_{S \ne \emptyset} \hat{f}(S)^2 \le \sum_S \lvert S \rvert \, \hat{f}(S)^2$.
:::

Cận cuối là bất đẳng thức Poincaré cho các bit lệch. Chương 2 đã chứng minh nó ở cùng dạng này, trong @ex:infl-biased sau @prop:infl-product. Theo ký hiệu của chương đó, độ ảnh hưởng trên không gian tích của @def:infl-product-influence là $\operatorname{Inf}_i[1_A] = \sigma^2 \operatorname{Inf}_i^{(p)}[A]$.

::: example ex:shth-two-of-three (Hai trong ba bit)
Cho $A$ là tập các điểm của $\{0, 1\}^3$ có ít nhất hai số một, và $f = 1_A = x_1 x_2 + x_1 x_3 + x_2 x_3 - 2 x_1 x_2 x_3$. Khi đó $\mu_p(A) = 3p^2 (1 - p) + p^3 = 3p^2 - 2p^3$. Với $i = 1$, $g_1 = \sigma (x_2 + x_3 - 2 x_2 x_3)$, hàm này bằng $\sigma$ khi $x_2 \ne x_3$ và bằng $0$ trong trường hợp ngược lại. Một bit có $\mathbb{E}[x_j] = p$ và $\mathbb{E}[x_j \varphi(x_j)] = \mathbb{E}[(x_j - p) \varphi(x_j)] = \sigma$. Theo phần 3 của @prop:shth-basis,

$$ \begin{aligned} \hat{f}(\{1\}) &= \mathbb{E}[g_1] = 2\sigma^3 , \qquad \hat{f}(\{1, 2, 3\}) = -2\sigma^3 , \\ \hat{f}(\{1, 2\}) &= \mathbb{E}[g_1 \varphi(x_2)] = \sigma^2 (1 - 2p) . \end{aligned} $$

Do tính đối xứng, các tập khác có cùng kích thước có cùng các giá trị này, và $\hat{f}(\emptyset) = \mu_p(A)$. Tọa độ $1$ là tọa độ then chốt khi và chỉ khi $x_2 \ne x_3$, nên $\operatorname{Inf}_1^{(p)}[A] = 2p(1 - p) = 2\sigma^2$. Và quả thật $\sum_{S \ni 1} \hat{f}(S)^2 = 8\sigma^6 + 2\sigma^4 (1 - 2p)^2 = 2\sigma^4 (4p - 4p^2 + 1 - 4p + 4p^2) = 2\sigma^4$.
:::

Tại $p = \frac{1}{2}$, hệ số tại $\{1, 2\}$ bằng $0$, như với hàm đa số của ba dấu trong Chương 1. Với các $p$ khác thì không, nên trọng lượng ở mỗi mức thay đổi theo $p$.

::: pitfall pit:shth-normalization (Bốn cách chuẩn hóa độ ảnh hưởng)
Các tài liệu đo độ ảnh hưởng của một tập trên các bit lệch theo những đơn vị khác nhau. Cho $\sigma^2 = p(1 - p)$ và $\delta_i = \operatorname{Inf}_i^{(p)}[A]$, xác suất của chương này.

1. Độ ảnh hưởng của $1_A$ trong @def:infl-product-influence là $\sigma^2 \delta_i$, vì các giá trị là $0$ và $1$.
2. Độ ảnh hưởng của hàm nhận giá trị $\pm 1$ là $4\sigma^2 \delta_i$, vì các giá trị của nó chênh nhau $2$. Sách của O'Donnell dùng các giá trị này. Ở đó ký hiệu $\sigma^2$ chỉ $4p(1 - p)$, và tổng độ ảnh hưởng $\mathbf{I}[f^{(p)}]$ của ông là $4p(1 - p) \, \mathbf{I}^{(p)}[A]$ [@odonnell2014, (8.8) and (8.9)].
3. Bài báo [@keevashlifshitzlongminzer2023] đặt $I_i(f) = \lVert f_{i \to 1} - f_{i \to 0} \rVert_2^2$, số này chính là $\delta_i$ với $f = 1_A$.
4. Bản thảo [@liumeng2026] dùng độ ảnh hưởng theo phép lấy mẫu lại (resampling influence), bằng $2\sigma^2 \delta_i$.

Vậy cùng một cận như “$\mathbf{I}[f] \le K$” trong một tài liệu xác định những tập hàm khác nhau, tùy theo cách chuẩn hóa. Với $p$ nhỏ, tỉ số giữa các thừa số vào khoảng $p$, và đó không phải là một hằng số.
:::

::: check chk:shth-basis

1. Cho $p = \frac{1}{4}$. Viết $x_1$ dưới dạng $a + b \, \varphi(x_1)$, và tìm $a$ và $b$.
2. Với hàm OR của hai bit, $A = \{ x \in \{0, 1\}^2 : x \ne 0 \}$, tính $\operatorname{Inf}_1^{(p)}[A]$ và $\mathbf{I}^{(p)}[A]$.
3. Vì sao tích trong $\mathbb{E}_{\mu_p}[f g]$ không xác định dương khi $p = 0$, và chứng minh của @prop:shth-basis dùng $0 < p < 1$ ở đâu?
:::
