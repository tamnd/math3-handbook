---
title: "Các kiểu phổ"
source: content/N12-spectral-theory/03-bounded-spectral-theorem/06-spbd-types.md
source_hash: "8ead6bee"
translator: agent
reviewed_by: ""
---

Một độ đo Borel hữu hạn $\mu$ trên $\mathbb{R}$ tách thành ba phần. Theo @thm:radn-lebesgue-decomposition, $\mu = \mu_{ac} + \mu_s$ với $\mu_{ac}$ liên tục tuyệt đối và $\mu_s$ kỳ dị đối với độ đo Lebesgue. Tập $C$ các nguyên tử của $\mu$ là đếm được, vì nhiều nhất $n \mu(\mathbb{R})$ điểm có khối lượng lớn hơn $\frac1n$. Đặt $\mu_{pp}(\Omega) = \mu(\Omega \cap C)$ và $\mu_{sc} = \mu_s - \mu_{pp}$. Khi đó $\mu_{sc}$ kỳ dị và không có nguyên tử, và
$$ \mu = \mu_{pp} + \mu_{ac} + \mu_{sc} . $$ {#eq:spbd-three-parts}
Độ đo phổ của các vectơ của $\mathcal{H}$ tách $\mathcal{H}$ theo cùng cách. Cho $E$ là độ đo giá trị phép chiếu của một toán tử tự liên hợp $A \in B(\mathcal{H})$, sao cho $\mu_x(\Omega) = \lVert E(\Omega) x \rVert^2$, và cho
$$ \begin{aligned} \mathcal{H}_{pp} &= \{ x : E(C) x = x \text{ với một tập đếm được } C \text{ nào đó} \} , \\ \mathcal{H}_{ac} &= \{ x : E(N) x = 0 \text{ với mọi tập } N \text{ có độ đo Lebesgue không} \} , \\ \mathcal{H}_{sc} &= \{ x : E(N) x = x \text{ với một tập } N \text{ có độ đo không, và } E(\{t\}) x = 0 \text{ với mọi } t \} . \end{aligned} $$
Vậy $x \in \mathcal{H}_{pp}$ khi $\mu_x$ là một tổng các nguyên tử, $x \in \mathcal{H}_{ac}$ khi $\mu_x$ liên tục tuyệt đối, và $x \in \mathcal{H}_{sc}$ khi $\mu_x$ kỳ dị và không có nguyên tử.

::: theorem thm:spbd-spectral-subspaces (Các không gian con phổ)
$\mathcal{H}_{pp}$, $\mathcal{H}_{ac}$ và $\mathcal{H}_{sc}$ là các không gian con đóng rút gọn $A$, và
$$ \mathcal{H} = \mathcal{H}_{pp} \oplus \mathcal{H}_{ac} \oplus \mathcal{H}_{sc} . $$
Ba thành phần của $x$ có các độ đo phổ $(\mu_x)_{pp}$, $(\mu_x)_{ac}$ và $(\mu_x)_{sc}$.
:::

::: proof
*Các không gian con.* $\mathcal{H}_{ac}$ là một giao của các hạt nhân. Nếu $E(C) x = x$ và $E(C') y = y$, thì $E(C \cup C')$ giữ nguyên $x$ và $y$, vì $E(C \cup C') E(C) = E(C)$. Nếu $x_n \to x$ với $E(C_n) x_n = x_n$, thì $C = \bigcup_n C_n$ đếm được và $E(C) x = x$. Vậy $\mathcal{H}_{pp}$ là một không gian con đóng, và $\mathcal{H}_{sc}$ cũng vậy theo cùng lập luận, vì hợp đếm được của các tập có độ đo không là một tập có độ đo không.

*Tính trực giao.* Cho $E(C) x = x$ với $C$ đếm được. Nếu $y \in \mathcal{H}_{ac}$, thì $\langle x, y \rangle = \langle x, E(C) y \rangle = 0$, vì $C$ có độ đo không. Nếu $y \in \mathcal{H}_{sc}$, thì $E(C) y = \sum_{t \in C} E(\{t\}) y = 0$ theo @eq:spbd-pvm, và một lần nữa $\langle x, y \rangle = 0$. Nếu $x \in \mathcal{H}_{ac}$ và $E(N) y = y$ với $N$ có độ đo không, thì $\langle x, y \rangle = \langle E(N) x, y \rangle = 0$.

*Sự phân tích.* Cho $x \in \mathcal{H}$, cho $C$ là tập các nguyên tử của $\mu_x$, và cho $N$ là một tập có độ đo không với $(\mu_x)_s(\mathbb{R} \setminus N) = 0$. Thay $N$ bằng $N \setminus C$ và cho $R = \mathbb{R} \setminus (C \cup N)$. Khi đó $x = E(C) x + E(N) x + E(R) x$, và độ đo phổ của $E(\Omega') x$ là $\Omega \mapsto \mu_x(\Omega \cap \Omega')$. Vậy $E(C) x$ có độ đo $(\mu_x)_{pp}$ và nằm trong $\mathcal{H}_{pp}$. $E(N) x$ có độ đo $(\mu_x)_{sc}$, được mang bởi tập $N$ có độ đo không và không có nguyên tử, nên nó nằm trong $\mathcal{H}_{sc}$. $E(R) x$ có độ đo $(\mu_x)_{ac}$, nên nó nằm trong $\mathcal{H}_{ac}$.

*Sự rút gọn.* $E(\Omega)$ giao hoán với $A$, nên $A$ biến mỗi không gian con trong ba không gian con vào chính nó. Một không gian con đóng bất biến của một toán tử tự liên hợp rút gọn toán tử đó, như với $\mathcal{H}_x$ trong @sec:spbd-multiplication.
:::

::: definition def:spbd-spectral-types (Các kiểu phổ)
**Phổ điểm thuần túy** $\sigma_{pp}(A)$, **phổ liên tục tuyệt đối** $\sigma_{ac}(A)$ và **phổ kỳ dị liên tục** $\sigma_{sc}(A)$ là phổ của các thu hẹp của $A$ lên $\mathcal{H}_{pp}$, $\mathcal{H}_{ac}$ và $\mathcal{H}_{sc}$, với $\sigma(A|_{\{0\}}) = \emptyset$.
:::

Khi đó $\sigma(A) = \sigma_{pp}(A) \cup \sigma_{ac}(A) \cup \sigma_{sc}(A)$, vì $z - A$ khả nghịch đúng khi ba thu hẹp của nó khả nghịch. Nếu $E(C) x = x$, thì $x = \sum_{t \in C} E(\{t\}) x$, một tổng các vectơ riêng theo @prop:spbd-support. Vậy $\mathcal{H}_{pp}$ là bao tuyến tính đóng của các vectơ riêng, và $\sigma_{pp}(A)$ là bao đóng của tập các trị riêng. Toán tử $A$ có phổ thuần túy liên tục tuyệt đối khi $\mathcal{H} = \mathcal{H}_{ac}$, và tương tự với hai kiểu kia. Ba hàm phân phối của @fig:spbd-types cho thấy ba kiểu độ đo.

::: figure fig:spbd-types {fig=n12-spbd-types width=0.95}
Các hàm phân phối $\lambda \mapsto \mu((-\infty, \lambda])$ của ba kiểu độ đo trên $[0, 1]$. (a) Điểm thuần túy: $\frac14 (\delta_{0.2} + 2 \delta_{0.5} + \delta_{0.8})$, một hàm bậc thang. (b) Liên tục tuyệt đối: mật độ $6 \lambda (1 - \lambda)$, một đường cong trơn. (c) Kỳ dị liên tục: hàm Cantor, liên tục và là hằng bên ngoài tập Cantor.
:::

::: example ex:spbd-types-examples
$M_x$ trên $L^2[0, 1]$ và $-\Delta$ trên $\ell^2(\mathbb{Z})$ có phổ thuần túy liên tục tuyệt đối. Với $M_x$, đây là $d\mu_u = |u|^2 \, dx$. Với $-\Delta$, $\mu_u$ là ảnh của $|U u|^2 \, d\theta / 2\pi$ qua $g = 2 - 2 \cos \theta$, và $g^{-1}(N)$ có độ đo không khi $N$ có độ đo không, vì $g' \ne 0$ bên ngoài $\{0, \pi\}$. Toán tử đường chéo của @ex:spbd-diagonal có phổ điểm thuần túy $\{0\} \cup \{\frac1n\}$, chứa điểm $0$ không phải là một trị riêng.
:::

::: example ex:spbd-cantor
Cho $\mu_c$ là độ đo Cantor trên $[0, 1]$, có hàm phân phối là hàm Cantor, và cho $A$ là phép nhân với $x$ trên $L^2(\mu_c)$. Như trong @ex:spbd-position, $d\mu_u = |u|^2 \, d\mu_c$. Độ đo $\mu_c$ không có nguyên tử và được mang bởi tập Cantor, vốn có độ đo không (@exr:spbd-cantor-singular). Vậy $A$ có phổ thuần túy kỳ dị liên tục, là tập Cantor. Các hệ số Fourier của $\mu_c$, cụ thể là $\hat\mu_c(n) = \int e^{-2\pi i n t} \, d\mu_c(t)$, cũng cho thấy tính kỳ dị. Vì $t = \sum_k 2 \varepsilon_k 3^{-k}$ với các chữ số ngẫu nhiên độc lập $\varepsilon_k \in \{0, 1\}$, mỗi giá trị có xác suất bằng nhau,
$$ |\hat\mu_c(n)| = \prod_{k \ge 1} \Big| \cos \frac{2 \pi n}{3^k} \Big| . $$ {#eq:spbd-cantor-product}
Với $n = 3^m$, $m$ thừa số đầu tiên bằng $1$, nên $|\hat\mu_c(3^m)| = |\hat\mu_c(1)| \approx 0.3714$ với mọi $m$ (@fig:spbd-cantor). Một độ đo liên tục tuyệt đối có các hệ số dần tới $0$ theo @thm:ftr-riemann-lebesgue, nên $\mu_c$ không liên tục tuyệt đối.
:::

::: figure fig:spbd-cantor {fig=n12-spbd-cantor width=0.9}
Các môđun $|\hat\mu_c(n)|$ của các hệ số Fourier của độ đo Cantor với $1 \le n \le 250$, từ @eq:spbd-cantor-product. Các điểm $n = 1, 3, 9, 27, 81, 243$ (các chấm lớn hơn) đều có giá trị $0.3714$, và các hệ số không dần tới $0$.
:::

::: example ex:spbd-rank-one
Kiểu phổ có thể thay đổi dưới một nhiễu loạn hạng một. Cho $c > 0$ và $B_c u = x u + c \langle 1, u \rangle 1$ trên $L^2[0, 1]$. Với $\lambda > 1$ cho $u(x) = 1/(\lambda - x)$. Khi đó $(B_c - \lambda) u = -1 + c \langle 1, u \rangle$, và $\langle 1, u \rangle = \log \frac{\lambda}{\lambda - 1}$. Vậy $\lambda$ là một trị riêng khi $c \log \frac{\lambda}{\lambda - 1} = 1$, tức là
$$ \lambda = \frac{1}{1 - e^{-1/c}} > 1 . $$
Vậy $B_c$ có một phần điểm thuần túy khác không, trong khi $M_x = B_0$ thì không có. @exr:spbd-rank-one chỉ ra rằng đây là trị riêng duy nhất và xét trường hợp $c < 0$.
:::

::: pitfall
Ba phổ không nhất thiết rời nhau, và $\sigma_{pp}(A)$ không phải là tập các trị riêng. Với $M_x \oplus A$ trong đó $A$ là toán tử của @ex:spbd-diagonal, $\sigma_{pp} = \{0\} \cup \{\frac1n\}$ nằm bên trong $\sigma_{ac} = [0, 1]$.
:::

::: check chk:spbd-types
1. Vì sao mọi vectơ riêng nằm trong $\mathcal{H}_{pp}$?
2. Tìm $\mathcal{H}_{pp}$, $\mathcal{H}_{ac}$ và $\mathcal{H}_{sc}$ cho $\operatorname{diag}(1, 2) \oplus M_x$ trên $\mathbb{C}^2 \oplus L^2[0, 1]$.
:::
