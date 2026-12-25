---
title: Định lý tương đương của Dahlquist
source: content/C1-numerical-analysis/11-multistep-methods/05-lmm-equivalence.md
source_hash: "80f56f54"
translator: agent
reviewed_by: ""
---

Bây giờ ta có hai điều kiện trên một phương pháp: tính nhất quán, làm cho sai số địa phương nhỏ, và tính ổn định không, ngăn hệ thức truy hồi khuếch đại sai số. Mục này chứng minh rằng cùng nhau, chúng chính là điều mà sự hội tụ cần.

## Sự hội tụ của một phương pháp đa bước

Một phương pháp đa bước cần các giá trị khởi đầu $y_0, \dots, y_{k - 1}$, và chúng đến từ một phương pháp khác. Vậy định nghĩa hội tụ phải cho phép các sai số trong chúng, miễn là các sai số này tiến về không khi $h \to 0$. Ta dùng chuẩn max $\lvert \cdot \rvert$ trên $\mathbb{R}^{d}$, và ta lấy $h$ đủ nhỏ để phương trình của một phương pháp ẩn có một nghiệm, $h \lvert \beta_k \rvert L < 1$.

::: definition def:lmm-convergent (Phương pháp đa bước hội tụ)
Phương pháp @eq:lmm-method là [[convergent-method|hội tụ]] nếu với mọi bài toán giá trị ban đầu @eq:osm-ivp trên $[t_0, T]$ mà $f$ liên tục và thỏa mãn một điều kiện Lipschitz theo $y$, và với mọi giá trị khởi đầu thỏa mãn
$$ \max_{0 \le j < k} \lvert y(t_j) - y_j \rvert \to 0 \qquad (h \to 0) , $$
các giá trị tính được thỏa mãn $\max_{t_n \le T} \lvert y(t_n) - y_n \rvert \to 0$ khi $h \to 0$.
:::

::: lean def:lmm-convergent
:::

Định lý tiếp theo là **định lý tương đương của Dahlquist** [@dahlquist1956]. @fig:lmm-equivalence cho thấy sơ đồ chứng minh của nó.

::: theorem thm:lmm-equivalence (Định lý tương đương của Dahlquist) {lean="none: chứng minh dài: nó cần các lũy thừa bị chặn của ma trận đồng hành và một cận Gronwall rời rạc"}
Một phương pháp đa bước tuyến tính là hội tụ khi và chỉ khi nó nhất quán và có tính ổn định không.
:::

::: figure fig:lmm-equivalence {fig=c1-lmm-equivalence width=0.85}
Cấu trúc chứng minh của @thm:lmm-equivalence. Các mũi tên nét liền là phần điều kiện đủ. Phương pháp trở thành một ánh xạ một bước trên $k$ giá trị, ma trận đồng hành có chuẩn không quá 1 trong một chuẩn thích hợp, và bổ đề Gronwall rời rạc cộng dồn các sai số địa phương. Các mũi tên nét đứt là các phần điều kiện cần, mỗi phần được chứng minh trên một phương trình đơn giản.
:::

## Chứng minh điều kiện cần

Cho phương pháp là hội tụ. Ta có thể lấy $t_0 = 0$ và $T = 1$.

*Tính ổn định không.* Giả sử $\rho$ có một nghiệm $\zeta$ với $\lvert \zeta \rvert > 1$, hoặc một nghiệm bội với $\lvert \zeta \rvert = 1$. Đặt $x_n = \zeta^{n}$ trong trường hợp thứ nhất và $x_n = n \zeta^{n}$ trong trường hợp thứ hai. Theo @thm:lmm-difference-equation, $\sum_j \alpha_j x_{n + j} = 0$. Xét bài toán $y' = 0$, $y(0) = 0$ trong $\mathbb{R}^{2}$, với nghiệm $y = 0$. Đồng nhất $\mathbb{R}^{2}$ với $\mathbb{C}$. Phương pháp có hệ số thực và $f = 0$, nên nó tác động lên các số phức như lên các vectơ của $\mathbb{R}^{2}$, và $y_n = \sqrt{h} \, x_n$ là dãy nó tính được từ các giá trị khởi đầu $y_j = \sqrt{h} \, x_j$, $j < k$. Các giá trị này tiến về 0 khi $h \to 0$. Đặt $h = 1/N$. Tại $t_N = 1$, $\lvert y_N \rvert = \lvert \zeta \rvert^{N} / \sqrt{N}$ trong trường hợp thứ nhất và $\lvert y_N \rvert = \sqrt{N}$ trong trường hợp thứ hai, và cả hai đều tiến ra vô cùng. Điều này mâu thuẫn với sự hội tụ. Vậy phương pháp có tính ổn định không.

*Tính nhất quán.* Xét $y' = 0$, $y(0) = 1$ và các giá trị khởi đầu đúng $y_j = 1$. Khi đó phương pháp cho $y_k = -\sum_{j < k} \alpha_j = 1 - \rho(1)$ với mọi $h$. Vì $y_k \to 1$ khi $h \to 0$ nên $\rho(1) = 0$. Bây giờ xét $y' = 1$, $y(0) = 0$, với nghiệm $y = t$. Theo phần thứ nhất, 1 là một nghiệm đơn của $\rho$, nên $\rho'(1) \ne 0$. Đặt $K = \sigma(1)/\rho'(1)$ và $y_n = n h K$. Khi đó
$$ \sum_j \alpha_j (n + j) h K = h K \big( n \rho(1) + \rho'(1) \big) = h \sigma(1) = h \sum_j \beta_j \cdot 1 , $$
nên các $y_n$ này là các giá trị mà phương pháp tính được từ các giá trị khởi đầu $y_j = jhK$, vốn tiến về 0. Tại $t_N = 1$, phương pháp cho $y_N = K$, và sự hội tụ cho $K = 1$, tức là $\rho'(1) = \sigma(1)$. $\square$

## Chứng minh điều kiện đủ

Cho phương pháp là nhất quán và có tính ổn định không, và cho $f$ thỏa mãn điều kiện Lipschitz với hằng số $L$. Đặt $e_n = y(t_n) - y_n$. Nghiệm thỏa mãn phương pháp sai khác $\tau_{n + k}$, còn các giá trị tính được thỏa mãn nó một cách chính xác. Hiệu là
$$ \sum_{j = 0}^{k} \alpha_j e_{n + j} = h \sum_{j = 0}^{k} \beta_j \delta_{n + j} + \tau_{n + k} , \qquad \delta_m = f(t_m, y(t_m)) - f(t_m, y_m) , $$ {#eq:lmm-error-equation}
với $\lvert \delta_m \rvert \le L \lvert e_m \rvert$. Đây là một phương trình sai phân tuyến tính cho các sai số với vế phải nhỏ. Xếp $k$ sai số thành $E_n = (e_n, \dots, e_{n + k - 1})$, một vectơ gồm $k$ khối trong $\mathbb{C}^{d}$. Vì $\alpha_k = 1$, @eq:lmm-error-equation nói rằng
$$ E_{n + 1} = \mathcal{A} E_n + (0, \dots, 0, \psi_n) , \qquad \psi_n = h \sum_{j = 0}^{k} \beta_j \delta_{n + j} + \tau_{n + k} , $$
trong đó $\mathcal{A}$ áp dụng ma trận @eq:lmm-companion lên các khối: khối $i$ của $\mathcal{A} E$ là $\sum_l A_{il} E_l$. Ở dạng này, phương pháp đa bước là một phương pháp một bước trên $k$ giá trị, như trong Chương 10.

Theo @lem:lmm-companion-norm, có một $S$ với $B = S^{-1} A S$ và $\lVert B \rVert_\infty \le 1$. Với $E$ có các khối $E_1, \dots, E_k$, đặt $W_i = \sum_l (S^{-1})_{il} E_l$ và $\lVert E \rVert = \max_i \lvert W_i \rvert$. Đây là một chuẩn, và các khối của $\mathcal{A} E$ cho $W$ các khối mới $\sum_l B_{il} W_l$. Vậy
$$ \lVert \mathcal{A} E \rVert = \max_i \Big\lvert \sum_l B_{il} W_l \Big\rvert \le \max_i \sum_l \lvert B_{il} \rvert \, \lVert E \rVert \le \lVert E \rVert . $$
Chuẩn này tương đương với $\max_i \lvert E_i \rvert$: có $c_1, c_2 > 0$, chỉ phụ thuộc vào $S$, với $c_1 \max_i \lvert E_i \rvert \le \lVert E \rVert \le c_2 \max_i \lvert E_i \rvert$.

Đặt $a_n = \lVert E_n \rVert$ và $b = \max_j \lvert \beta_j \rvert$. Khi đó $a_{n + 1} \le a_n + c_2 \lvert \psi_n \rvert$. Các sai số $e_n, \dots, e_{n + k - 1}$ là các khối của $E_n$, và $e_{n + k}$ là một khối của $E_{n + 1}$, nên
$$ \lvert \psi_n \rvert \le h b L \big( k a_n + a_{n + 1} \big)/c_1 + \lvert \tau_{n + k} \rvert . $$
Với $\Lambda_0 = c_2 b L k / c_1$, điều này cho $(1 - h \Lambda_0) a_{n + 1} \le (1 + h \Lambda_0) a_n + c_2 \lvert \tau_{n + k} \rvert$. Với $h \Lambda_0 \le \frac{1}{2}$, ta có $(1 + h \Lambda_0)/(1 - h \Lambda_0) \le 1 + 4 h \Lambda_0$ và $1/(1 - h \Lambda_0) \le 2$, nên
$$ a_{n + 1} \le (1 + h \Lambda) a_n + 2 c_2 \max_m \lvert \tau_m \rvert , \qquad \Lambda = 4 \Lambda_0 . $$
Bổ đề Gronwall rời rạc @eq:osm-gronwall cho, với $t_n \le T$,
$$ \lvert e_n \rvert \le \frac{a_n}{c_1} \le \frac{c_2}{c_1} e^{\Lambda (T - t_0)} \max_{j < k} \lvert e_j \rvert + \frac{2 c_2}{c_1 \Lambda} \big( e^{\Lambda (T - t_0)} - 1 \big) \max_m \frac{\lvert \tau_m \rvert}{h} . $$ {#eq:lmm-global-bound}
Số hạng thứ nhất tiến về 0 theo giả thiết về các giá trị khởi đầu. Theo @prop:lmm-consistency, $\lvert \tau_m \rvert / h \le c \, \omega(kh) \to 0$. Vậy phương pháp hội tụ. $\square$

## Bậc hội tụ

Cận @eq:lmm-global-bound cho nhiều hơn sự hội tụ. Nếu các sai số địa phương là $O(h^{p + 1})$, tổng của chúng trên $(T - t_0)/h$ bước là $O(h^{p})$.

::: theorem thm:lmm-order-convergence (Bậc hội tụ) {lean="none: chứng minh dài: nó cần các lũy thừa bị chặn của ma trận đồng hành và một cận Gronwall rời rạc"}
Cho phương pháp @eq:lmm-method có tính ổn định không và có bậc $p \ge 1$, cho nghiệm $y$ thuộc $C^{p + 1}[t_0, T]$, và cho các giá trị khởi đầu thỏa mãn $\max_{j < k} \lvert y(t_j) - y_j \rvert \le C_0 h^{p}$. Khi đó có $C$ và $h_0 > 0$ với
$$ \max_{t_n \le T} \lvert y(t_n) - y_n \rvert \le C h^{p} \qquad (0 < h \le h_0) . $$
:::

::: proof
Khai triển $y(t_n + jh)$ đến bậc $p$ và $y'(t_n + jh)$ đến bậc $p - 1$ với phần dư của định lý Taylor. Do $C_0 = \dots = C_p = 0$, mọi số hạng đứng trước các phần dư triệt tiêu nhau, và $\lvert \tau_m \rvert \le C' h^{p + 1}$ với $C'$ là một bội của $\max \lvert y^{(p + 1)} \rvert$. Đặt điều này và $\max_j \lvert e_j \rvert \le C_0 h^{p}$ vào @eq:lmm-global-bound.
:::

Vậy sai số toàn cục của một phương pháp bậc $p$ có tính ổn định không là $O(h^{p})$, như với các phương pháp một bước (@thm:osm-convergence), và các hệ số góc đo được trong @fig:lmm-adams-errors được giải thích. Thừa số $c_2/c_1$ là số điều kiện của $S$. Nó lớn khi các lũy thừa của $A$ lớn, như với BDF6 trong @fig:lmm-companion-powers, và khi đó các sai số khởi đầu và các sai số địa phương có thể bị khuếch đại trước khi chúng ổn định lại.

::: pitfall pit:lmm-start-errors
Định lý đòi hỏi các sai số khởi đầu là $O(h^{p})$. Một phương pháp bậc $p$ khởi đầu với các giá trị có độ chính xác thấp hơn vẫn hội tụ, nhưng chỉ với bậc của các giá trị khởi đầu. Trong @fig:lmm-adams-errors, các giá trị khởi đầu đến từ phương pháp Runge-Kutta cổ điển với cùng bước, đủ chính xác khi $p \le 4$.
:::

::: check chk:lmm-equivalence
1. Vì sao chứng minh điều kiện cần của tính ổn định không dùng $\sqrt{h} \, x_n$ chứ không dùng $x_n$ làm giá trị khởi đầu?
2. Trong chứng minh điều kiện đủ, tính ổn định không được dùng ở đâu, và tính nhất quán được dùng ở đâu?
3. Một phương pháp bậc 3 có tính ổn định không có sai số toàn cục $8 \cdot 10^{-6}$ với $h = 0.02$. Hãy ước lượng sai số với $h = 0.01$.
:::
