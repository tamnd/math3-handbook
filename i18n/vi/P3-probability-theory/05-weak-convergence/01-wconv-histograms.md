---
title: Sự hội tụ của các biểu đồ tần suất
source: content/P3-probability-theory/05-weak-convergence/01-wconv-histograms.md
source_hash: "b66db965"
translator: agent
reviewed_by: ""
---

Cho $S_n$ đếm số mặt ngửa trong $n$ lần tung một đồng xu có xác suất ra mặt ngửa là $p$, với $0 < p < 1$. Số đếm đã chuẩn hóa
$$ X_n = \frac{S_n - np}{\sqrt{np(1 - p)}} $$
nhận $n + 1$ giá trị $(k - np)/\sqrt{np(1-p)}$, nằm cách nhau $h_n = 1/\sqrt{np(1-p)}$. Theo định lý de Moivre và Laplace (@thm:de-moivre-laplace), $X_n$ hội tụ theo phân phối đến một biến ngẫu nhiên chuẩn tắc $Z$. Mục này hỏi các phân phối của $X_n$ hội tụ theo nghĩa nào, và cố định câu trả lời thành một định nghĩa.

## Kỳ vọng của các hàm bị chặn

::: example ex:wconv-binomial-means (Kỳ vọng dưới các phân phối nhị thức)
Lấy $p = 0.3$. Chương trình Go lấy tổng trên $n + 1$ nguyên tử của $X_n$ để có các kỳ vọng chính xác. Với $f(x) = \cos x$, nó cho:

| $n$ | $5$ | $20$ | $100$ | $1000$ | giới hạn |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{E}[\cos X_n]$ | $0.5989$ | $0.6046$ | $0.6062$ | $0.6065$ | $0.6065$ |
| $\mathbb{P}(X_n \le 1)$ | $0.8369$ | $0.8867$ | $0.8371$ | $0.8415$ | $0.8413$ |

Giới hạn của hàng thứ nhất là $\mathbb{E}[\cos Z] = e^{-1/2}$, và giới hạn của hàng thứ hai là $\Phi(1)$. Hàng thứ hai không tiến đều đặn về giới hạn của nó. Hàm chỉ thị của $(-\infty, 1]$ không liên tục, và giá trị $\mathbb{P}(X_n \le 1)$ phụ thuộc vào vị trí các điểm lưới rơi gần $1$. Với $n = 20$, một nguyên tử có khối lượng $0.1144$ nằm tại $0.976$, hơi lệch về bên trái $1$, và nó được tính trọn vẹn.
:::

Hàng thứ nhất hội tụ một cách trơn tru, vì $\cos$ liên tục và ít thay đổi giữa các nguyên tử gần nhau. Xác suất của các tập có thể hành xử tệ hơn nhiều.

::: proposition prop:wconv-lattice (Hội tụ theo từng tập không xảy ra)
Cho $A$ là tập mọi giá trị $(k - np)/\sqrt{np(1-p)}$ với $n \ge 1$ và $0 \le k \le n$. Khi đó $\mathbb{P}(X_n \in A) = 1$ với mỗi $n$, nhưng $\mathbb{P}(Z \in A) = 0$.
:::

::: proof
Mỗi $X_n$ nhận giá trị trong $A$. Tập $A$ đếm được, và phân phối chuẩn có mật độ, nên nó gán cho mỗi điểm, và do đó cho mỗi tập đếm được, xác suất $0$.
:::

::: lean prop:wconv-lattice
:::

Vậy các phân phối $\mu_n$ của $X_n$ không hội tụ đến phân phối chuẩn $\mu$ theo nghĩa $\mu_n(B) \to \mu(B)$ với mọi tập Borel $B$. Kỳ vọng của các hàm liên tục bị chặn mới là phép thử đúng.

## Định nghĩa

Cho $(S, d)$ là một không gian mêtric với σ-đại số Borel $\mathcal{B}(S)$ của nó. Một phân phối trên $S$ là một độ đo xác suất trên $\mathcal{B}(S)$. Ta viết $C_b(S)$ cho tập các hàm liên tục bị chặn $f : S \to \mathbb{R}$.

::: definition def:wconv-weak (Hội tụ yếu)
Các phân phối $\mu_n$ trên $S$ *hội tụ yếu* đến một phân phối $\mu$, viết là $\mu_n \Rightarrow \mu$, nếu
$$ \int_S f \, d\mu_n \to \int_S f \, d\mu \qquad \text{với mỗi } f \in C_b(S) . $$ {#eq:wconv-weak}
Các phần tử ngẫu nhiên $X_n$ và $X$ của $S$ *hội tụ theo phân phối*, viết là $X_n \Rightarrow X$, nếu các phân phối của chúng hội tụ yếu: $\mathbb{E}[f(X_n)] \to \mathbb{E}[f(X)]$ với mỗi $f \in C_b(S)$.
:::

::: lean def:wconv-weak
:::

Các biến $X_n$ có thể nằm trên các không gian xác suất khác nhau, vì chỉ các phân phối của chúng tham gia vào định nghĩa. N6 định nghĩa sự hội tụ yếu của các độ đo hữu hạn theo cùng cách (@def:rmk-weak-convergence). Tên gọi “yếu” xuất phát từ giải tích hàm: đó là sự hội tụ của $\mu_n$ khi được thử với từng hàm $f$ một.

Giới hạn là duy nhất. Nếu $\mu_n \Rightarrow \mu$ và $\mu_n \Rightarrow \nu$ thì $\int f \, d\mu = \int f \, d\nu$ với mỗi $f \in C_b(S)$. Với một tập đóng $F$, các hàm $f_k(x) = \max(0, 1 - k \, d(x, F))$ bị chặn và liên tục, và chúng giảm về $\mathbf{1}_F$ khi $k \to \infty$. Theo định lý hội tụ bị trội (@thm:mct-dominated), $\mu(F) = \nu(F)$. Các tập đóng tạo thành một π-hệ sinh ra $\mathcal{B}(S)$, nên $\mu = \nu$ theo @thm:pspace-law-unique.

## Trên đường thẳng, đó là hội tụ theo phân phối

P1 định nghĩa $X_n \xrightarrow{d} X$ bằng các hàm phân phối (@def:convergence-in-distribution): $F_n(x) \to F(x)$ tại mỗi điểm $x$ mà tại đó $F$ liên tục. Hai định nghĩa trùng nhau.

::: proposition prop:wconv-cdf (Hội tụ yếu trên đường thẳng)
Cho $\mu_n$ và $\mu$ là các phân phối trên $\mathbb{R}$ với các hàm phân phối $F_n$ và $F$. Khi đó $\mu_n \Rightarrow \mu$ khi và chỉ khi $F_n(x) \to F(x)$ tại mỗi điểm $x$ mà tại đó $F$ liên tục.
:::

::: proof
Giả sử $\mu_n \Rightarrow \mu$, và cho $F$ liên tục tại $x$. Với $\delta > 0$, cho $f$ bằng $1$ trên $(-\infty, x]$, bằng $0$ trên $[x + \delta, \infty)$ và tuyến tính ở giữa. Khi đó $\mathbf{1}_{(-\infty, x]} \le f \le \mathbf{1}_{(-\infty, x + \delta]}$, nên
$$ \limsup_n F_n(x) \le \lim_n \int f \, d\mu_n = \int f \, d\mu \le F(x + \delta) . $$
Cho $\delta \downarrow 0$: $\limsup_n F_n(x) \le F(x)$ nhờ tính liên tục bên phải. Cho $g$ bằng $1$ trên $(-\infty, x - \delta]$, bằng $0$ trên $[x, \infty)$ và tuyến tính ở giữa. Tương tự, $\liminf_n F_n(x) \ge F(x - \delta)$, và $F(x - \delta) \to F(x)$ khi $\delta \downarrow 0$, vì $F$ liên tục tại $x$.

Ngược lại, giả sử $F_n(x) \to F(x)$ tại mỗi điểm của tập $D$ gồm các điểm mà tại đó $F$ liên tục. Hàm $F$ có không quá đếm được bước nhảy, nên $D$ trù mật. Cho $f \in C_b(\mathbb{R})$ với $|f| \le M$, và cho $\varepsilon > 0$. Chọn $a < b$ trong $D$ với $F(a) < \varepsilon$ và $1 - F(b) < \varepsilon$. Hàm $f$ liên tục đều trên $[a, b]$, nên có các điểm $a = x_0 < x_1 < \cdots < x_k = b$ trong $D$ với $|f(x) - f(x_i)| \le \varepsilon$ khi $x_{i-1} < x \le x_i$. Đặt
$$ g = \sum_{i=1}^k f(x_i) \, \mathbf{1}_{(x_{i-1}, x_i]} , \qquad \int g \, d\mu_n = \sum_{i=1}^k f(x_i) \big( F_n(x_i) - F_n(x_{i-1}) \big) . $$
Vế phải hội tụ đến $\int g \, d\mu$, vì mỗi $x_i$ nằm trong $D$. Trên $(a, b]$ ta có $|f - g| \le \varepsilon$, và bên ngoài khoảng đó $|f - g| = |f| \le M$. Vậy
$$ \Big| \int f \, d\mu_n - \int g \, d\mu_n \Big| \le \varepsilon + M \big( F_n(a) + 1 - F_n(b) \big) , $$
và điều tương tự đúng với $\mu$. Khi $n \to \infty$, vế phải hội tụ đến $\varepsilon + M(F(a) + 1 - F(b)) < \varepsilon + 2M\varepsilon$. Do đó $\limsup_n |\int f \, d\mu_n - \int f \, d\mu| \le 2\varepsilon(1 + 2M)$. Vì $\varepsilon$ tùy ý, $\int f \, d\mu_n \to \int f \, d\mu$.
:::

::: lean prop:wconv-cdf
:::

Vậy mọi kết quả của P1 về hội tụ theo phân phối đều đúng cho hội tụ yếu trên đường thẳng, và ngược lại. Định lý giới hạn trung tâm (@thm:clt) là một phát biểu về hội tụ yếu. Trong P1, @prop:clt-polya đã chỉ ra rằng sự hội tụ của $F_n$ là đều khi $F$ liên tục. Độ lớn của khoảng cách đều này, tức khoảng cách Kolmogorov, sẽ trở lại ở @sec:wconv-slutsky.

::: pitfall pit:wconv-densities (Hội tụ yếu không nói gì về các tập có độ đo không)
Hội tụ yếu cho phép các phân phối $\mu_n$ gán khối lượng cho những tập mà $\mu$ bỏ qua, như @prop:wconv-lattice cho thấy. Mỗi $\mu_n$ có thể rời rạc trong khi $\mu$ có mật độ: các phân phối đều trên $\{1/n, 2/n, \ldots, 1\}$ hội tụ yếu đến phân phối đều trên $[0, 1]$. Điều ngược lại cũng xảy ra: các phân phối đều trên $[0, 1/n]$ hội tụ yếu đến $\delta_0$. Các mật độ cũng không nhất thiết hội tụ, như P1 đã lưu ý ở @pit:clt-no-density.
:::

::: check chk:wconv-histograms
1. Với $p = \frac12$ và $n$ chẵn, $X_n$ có một nguyên tử tại $0$. Từ @prop:wconv-cdf có suy ra được $\mathbb{P}(X_n \le 0) \to \frac12$ không? Còn $\mathbb{P}(X_n < 0)$ thì sao?
2. Cho $\mu_n$ là phân phối đều trên $[0, 1/n]$. $\mu_n$ hội tụ yếu đến phân phối nào? Tính $\mu_n(\{0\})$ và giá trị của giới hạn tại $\{0\}$.
3. Vì sao chứng minh của @prop:wconv-cdf cần các điểm $x_i$ nằm trong $D$?
:::
