---
title: Tính chặt và định lý Prokhorov
source: content/P3-probability-theory/05-weak-convergence/05-wconv-prokhorov.md
source_hash: "75ec0bc9"
translator: agent
reviewed_by: ""
---

Trong @ex:wconv-escape, khối lượng của $\delta_n$ đi ra khỏi mọi khoảng bị chặn. Một họ các phân phối giữ phần lớn khối lượng của nó trong một tập compact, đều theo cả họ, thì không thể mất khối lượng theo cách này. Mục này chỉ ra rằng điều kiện đó, tính chặt, cho các dãy con hội tụ: trên đường thẳng nhờ định lý Helly, và trên một không gian Ba Lan nhờ **định lý Prokhorov**.

## Họ chặt

::: definition def:wconv-tight (Họ chặt)
Một họ $\Pi$ các phân phối trên một không gian mêtric $S$ là **chặt** nếu với mỗi $\varepsilon > 0$ có một tập compact $K \subseteq S$ với $\mu(K) > 1 - \varepsilon$ với mọi $\mu \in \Pi$.
:::

::: lean def:wconv-tight
:::

Trên $\mathbb{R}$, các tập compact nằm trong các khoảng $[-a, a]$, nên một họ là chặt khi và chỉ khi $\sup_{\mu \in \Pi} \mu(\mathbb{R} \setminus [-a, a]) \to 0$ khi $a \to \infty$.

::: example ex:wconv-tight-normals (Các phân phối chuẩn có tham số bị chặn)
Cho $\Pi$ là họ các phân phối chuẩn $N(m, s^2)$ với $|m| \le 1$ và $0 < s \le 1.5$. Lấy $\varepsilon = 0.05$ và $a = 1 + 1.5 \cdot 1.96 = 3.94$. Nếu $X$ có phân phối $N(m, s^2)$ thì $|X| > a$ kéo theo $|X - m| > 1.5 \cdot 1.96$, và biến cố này có xác suất nhỏ hơn $0.05$. Vậy $K = [-a, a]$ chứa nhiều hơn $1 - \varepsilon$ khối lượng của mỗi phân phối trong $\Pi$. Với chín phân phối có $m \in \{-1, 0, 1\}$ và $s \in \{0.5, 1, 1.5\}$, khối lượng lớn nhất nằm ngoài $K$ là $0.0255$, ứng với $m = \pm 1$ và $s = 1.5$.

Các phân phối $N(n, 1)$, $n \ge 0$, lập thành một họ không chặt. Với mỗi $a$, phân phối $N(n, 1)$ với $n > a + 2$ gán cho $[-a, a]$ khối lượng nhỏ hơn $\Phi(-2) = 0.0228$.
:::

@fig:wconv-tight cho thấy một số phân phối của họ chặt và một số phân phối của họ không chặt.

::: figure fig:wconv-tight {fig=p3-wconv-tight width=1.0 panels=2}
(a) Hàm mật độ của chín phân phối chuẩn $N(m, s^2)$ với $\lvert m \rvert \le 1$ và $s \le 1.5$, và khoảng $K = [-3.94, 3.94]$ (tô bóng), chứa ít nhất $0.95$ khối lượng của mỗi phân phối. (b) Hàm mật độ của $N(n, 1)$ với $n = 0, \ldots, 4$: không có khoảng cố định nào chứa phần lớn khối lượng của tất cả các phân phối này.
:::

Các mômen bị chặn cho tính chặt. Nếu $\sup_{\mu \in \Pi} \int |x| \, d\mu(x) = C < \infty$ thì theo bất đẳng thức Markov, $\mu(\mathbb{R} \setminus [-a, a]) \le C / a$ với mọi $\mu \in \Pi$, và đại lượng này dần tới $0$ khi $a \to \infty$. Một họ hữu hạn là chặt, vì một phân phối $\mu$ trên $\mathbb{R}$ có $\mu([-a, a]) \to 1$.

## Dãy chặt trên đường thẳng

::: proposition prop:wconv-tight-real (Tính chặt trên đường thẳng)
Cho $\mu_n$ là một dãy chặt các phân phối trên $\mathbb{R}$. Khi đó có một dãy con hội tụ yếu tới một phân phối. Hơn nữa, nếu mọi dãy con hội tụ yếu đều có cùng giới hạn $\mu$ thì $\mu_n \Rightarrow \mu$.
:::

::: proof
Theo định lý Helly (@thm:wconv-helly), một dãy con của các hàm phân phối $F_{n_k}$ hội tụ tới một hàm phân phối khuyết $G$ tại mỗi điểm liên tục của $G$. Cho $\varepsilon > 0$, và chọn $a$ với $\mu_n([-a, a]) > 1 - \varepsilon$ với mọi $n$. Chọn các điểm liên tục $x < -a$ và $y > a$ của $G$. Khi đó
$$ G(x) = \lim_k F_{n_k}(x) \le \varepsilon , \qquad G(y) = \lim_k F_{n_k}(y) \ge 1 - \varepsilon . $$
Vậy $G(-\infty) \le \varepsilon$ và $G(\infty) \ge 1 - \varepsilon$ với mọi $\varepsilon$, và $G$ là một hàm phân phối. Theo @prop:wconv-cdf, $\mu_{n_k}$ hội tụ yếu tới phân phối có hàm phân phối $G$.

Với khẳng định thứ hai, giả sử $\mu_n \not\Rightarrow \mu$. Khi đó có $f \in C_b(\mathbb{R})$, $\delta > 0$ và một dãy con với $|\int f \, d\mu_{n_k} - \int f \, d\mu| \ge \delta$ với mọi $k$. Dãy con này chặt, nên theo khẳng định thứ nhất nó có một dãy con nữa hội tụ yếu, và theo giả thiết giới hạn là $\mu$. Điều này mâu thuẫn với cận $\delta$.
:::

::: lean prop:wconv-tight-real
:::

Khẳng định thứ hai là cách thông thường để chứng minh hội tụ yếu: chứng minh tính chặt, rồi nhận diện giới hạn của mỗi dãy con hội tụ. Chương 6 nhận diện giới hạn qua hàm đặc trưng, và định lý Lindeberg-Feller của Chương 7 được chứng minh theo cách này.

## Định lý Prokhorov

Một họ $\Pi$ các phân phối trên $S$ là *compact tương đối* nếu mỗi dãy trong $\Pi$ có một dãy con hội tụ yếu tới một phân phối trên $S$. Giới hạn không nhất thiết nằm trong $\Pi$. Nhắc lại từ G1 rằng một không gian Ba Lan là một không gian khả li có một mêtric đầy đủ (@def:cplt-polish). Các ví dụ là $\mathbb{R}^d$, không gian $C[0, 1]$ với mêtric sup, và $\mathbb{R}^{\mathbb{N}}$.

::: theorem thm:wconv-prokhorov (Định lý Prokhorov)
Cho $\Pi$ là một họ các phân phối trên một không gian mêtric $S$.

1. Nếu $\Pi$ chặt thì $\Pi$ compact tương đối.
2. Nếu $S$ là một không gian Ba Lan và $\Pi$ compact tương đối thì $\Pi$ chặt.
:::

::: lean thm:wconv-prokhorov
:::

Ta chứng minh phần thứ nhất qua ba bước: một không gian compact, phép nhúng vào một không gian compact, và phép chuyển ngược lại. Công cụ cho không gian compact là định lý biểu diễn Riesz của N6 (@thm:rmk-riesz). Định lý này nói rằng một phiếm hàm tuyến tính dương $\Lambda$ trên $C(K)$, với $K$ là một không gian mêtric compact, có dạng $\Lambda f = \int f \, d\mu$ với một độ đo Borel hữu hạn duy nhất $\mu$.

::: proof
Phần 1, Bước 1: một không gian compact. Cho $K$ là một không gian mêtric compact và $\nu_n$ là các phân phối trên $K$. Theo định lý Stone-Weierstrass của N3, $C(K)$ khả li (@cor:sw-separable). Cho $f_1, f_2, \ldots$ trù mật trong $C(K)$. Các số $\int f_j \, d\nu_n$ bị chặn bởi $\lVert f_j \rVert_\infty$. Như trong chứng minh của @thm:wconv-helly, có một dãy con đường chéo $\nu_{n_k}$ để $\int f_j \, d\nu_{n_k}$ hội tụ với mọi $j$. Với $f \in C(K)$ và $\varepsilon > 0$, chọn $j$ với $\lVert f - f_j \rVert_\infty < \varepsilon$. Khi đó các số $\int f \, d\nu_{n_k}$ sai khác một dãy hội tụ không quá $\varepsilon$. Vậy chúng lập thành một dãy Cauchy, và
$$ \Lambda f = \lim_k \int f \, d\nu_{n_k} $$
tồn tại với mỗi $f \in C(K)$. Phiếm hàm $\Lambda$ tuyến tính, $\Lambda f \ge 0$ khi $f \ge 0$, và $\Lambda 1 = 1$. Theo @thm:rmk-riesz, có một độ đo $\nu$ trên $K$ với $\Lambda f = \int f \, d\nu$, và $\nu(K) = \Lambda 1 = 1$. Vậy $\nu_{n_k} \Rightarrow \nu$.

Bước 2: phép nhúng. Cho $\mu_n$ là một dãy trong $\Pi$. Nhờ tính chặt, chọn các tập compact $K_1 \subseteq K_2 \subseteq \cdots$ với $\mu_n(K_m) > 1 - 1/m$ với mọi $n$; nếu cần, thay $K_m$ bằng $K_1 \cup \cdots \cup K_m$. Mỗi không gian mêtric compact đều khả li, nên $S_0 = \bigcup_m K_m$ là một không gian mêtric khả li. Một không gian mêtric khả li là chính quy và đếm được thứ hai, nên theo định lý mêtric hóa Urysohn (@thm:metz-urysohn) có một phép đồng phôi $\iota$ từ $S_0$ lên một tập con của khối lập phương $Q = [0, 1]^{\mathbb{N}}$. Khối lập phương này là một không gian mêtric compact. Mỗi $\mu_n$ gán cho $S_0$ khối lượng $1$, nên $\hat\mu_n(B) = \mu_n(\iota^{-1}(B) \cap S_0)$ định nghĩa các phân phối $\hat\mu_n$ trên $Q$. Theo Bước 1, một dãy con $\hat\mu_{n_k}$ hội tụ yếu tới một phân phối $\hat\mu$ trên $Q$.

Bước 3: trở về $S$. Tập $\iota(K_m)$ compact, do đó đóng trong $Q$. Theo dạng tập đóng của @thm:wconv-portmanteau,
$$ \hat\mu\big(\iota(K_m)\big) \ge \limsup_k \hat\mu_{n_k}\big(\iota(K_m)\big) = \limsup_k \mu_{n_k}(K_m) \ge 1 - 1/m . $$
Vậy $\hat\mu$ gán cho tập $\bigcup_m \iota(K_m) = \iota(S_0)$ khối lượng $1$. Với một tập Borel $A \subseteq S$, tập $\iota(A \cap K_m)$ là một tập Borel của tập compact $\iota(K_m)$, vì $\iota$ là một phép đồng phôi từ $K_m$ lên tập đó. Đặt
$$ \mu(A) = \lim_m \hat\mu\big(\iota(A \cap K_m)\big) = \hat\mu\big(\iota(A \cap S_0)\big) . $$
Đây là một phân phối trên $S$. Cho $F \subseteq S$ là tập đóng. Khi đó $F \cap K_m$ compact, nên $\iota(F \cap K_m)$ đóng trong $Q$, và
$$ \limsup_k \mu_{n_k}(F) \le \frac1m + \limsup_k \mu_{n_k}(F \cap K_m) \le \frac1m + \hat\mu\big(\iota(F \cap K_m)\big) \le \frac1m + \mu(F) . $$
Cho $m \to \infty$. Theo định lý portmanteau, $\mu_{n_k} \Rightarrow \mu$.

Phần 2. Chọn một mêtric đầy đủ cho $S$; hội tụ yếu và tính compact chỉ phụ thuộc vào tôpô, nên ta được phép dùng mêtric này. Cho $x_1, x_2, \ldots$ trù mật trong $S$, và với $m, k \ge 1$ đặt $G_{m,k} = \bigcup_{i \le k} B(x_i, 1/m)$, một tập mở. Với $m$ cố định, $G_{m,k}$ tăng tới $S$ khi $k \to \infty$. Ta khẳng định: với mỗi $m$ và $\delta > 0$ có $k$ với $\mu(G_{m,k}) > 1 - \delta$ với mọi $\mu \in \Pi$. Nếu không, có các $\mu_k \in \Pi$ với $\mu_k(G_{m,k}) \le 1 - \delta$ với mỗi $k$. Một dãy con $\mu_{k_j}$ hội tụ yếu tới một phân phối $\mu$. Với $k$ cố định và $k_j \ge k$, ta có $G_{m,k} \subseteq G_{m,k_j}$, nên theo dạng tập mở của định lý portmanteau
$$ \mu(G_{m,k}) \le \liminf_j \mu_{k_j}(G_{m,k}) \le \liminf_j \mu_{k_j}(G_{m,k_j}) \le 1 - \delta . $$
Điều này mâu thuẫn với $\mu(G_{m,k}) \to 1$ khi $k \to \infty$.

Bây giờ cho $\varepsilon > 0$. Với mỗi $m$, chọn $k_m$ với $\mu(G_{m,k_m}) > 1 - \varepsilon 2^{-m}$ với mọi $\mu \in \Pi$, và cho $K$ là bao đóng của $\bigcap_m G_{m,k_m}$. Với mỗi $m$, tập $K$ được phủ bởi $k_m$ hình cầu đóng bán kính $1/m$, nên $K$ hoàn toàn bị chặn. Nó đóng trong không gian đầy đủ $S$, nên nó đầy đủ, và do đó compact. Với mỗi $\mu \in \Pi$,
$$ \mu(S \setminus K) \le \sum_m \mu(S \setminus G_{m,k_m}) < \sum_m \varepsilon 2^{-m} = \varepsilon . $$
:::

Một họ chỉ có một phần tử là compact tương đối, nên Phần 2 cho một sự kiện đáng chú ý riêng: mỗi phân phối trên một không gian Ba Lan đều chặt. Với một phân phối trên $\mathbb{R}$ điều này là rõ ràng, nhưng với một phân phối trên $C[0, 1]$ nó nói rằng một hàm liên tục ngẫu nhiên nằm, sai khác xác suất $\varepsilon$, trong một tập compact các hàm. Theo định lý Arzelà và Ascoli (@thm:asc-arzela-ascoli), một tập như vậy là một tập các hàm đồng liên tục. P4 dùng điều này để chứng minh rằng các bước ngẫu nhiên, được co giãn theo thời gian và không gian, hội tụ theo phân phối tới chuyển động Brown.

::: pitfall pit:wconv-relatively-compact (Giới hạn có thể rời khỏi họ)
Các phân phối chuẩn $N(0, 1/n)$ lập thành một họ chặt, và chúng hội tụ yếu tới $\delta_0$, không phải một phân phối chuẩn. Tính compact tương đối cho phép các giới hạn nằm ngoài $\Pi$. Một họ là compact chỉ khi nó cũng chứa các giới hạn, như họ tất cả các phân phối trên một không gian mêtric compact, theo Bước 1.
:::

::: check chk:wconv-prokhorov
1. Họ tất cả các phân phối Poisson với kỳ vọng $\lambda \in (0, 5]$ có chặt không? Họ tất cả các phân phối Poisson có chặt không?
2. Cho $X_n$ là các biến ngẫu nhiên với $\sup_n \mathbb{E}[X_n^2] < \infty$. Hãy chứng minh rằng các phân phối của $X_n$ lập thành một họ chặt.
3. Trong Bước 3 của chứng minh, vì sao $F \cap K_m$ phải compact, chứ không chỉ đóng?
:::
