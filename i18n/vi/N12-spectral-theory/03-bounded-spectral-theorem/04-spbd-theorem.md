---
title: "Định lý phổ"
source: content/N12-spectral-theory/03-bounded-spectral-theorem/04-spbd-theorem.md
source_hash: "2cb141cb"
translator: agent
reviewed_by: ""
---

Phép tính Borel của @sec:spbd-borel áp dụng cho các hàm chỉ thị cho độ đo giá trị phép chiếu của $A$. Ở đây $A \in B(\mathcal{H})$ tự liên hợp và $K = \sigma(A)$.

::: theorem thm:spbd-spectral (Định lý phổ cho toán tử tự liên hợp bị chặn)
Có đúng một độ đo giá trị phép chiếu $E$ trên $\mathbb{R}$ có giá bị chặn sao cho
$$ A = \int \lambda \, dE(\lambda) . $$ {#eq:spbd-spectral}
Đó là $E(\Omega) = \chi_{\Omega \cap K}(A)$, nó có $E(\mathbb{R} \setminus K) = 0$ và $\mu^E_x = \mu_x$ với mọi $x$, và $f(A) = \int f \, dE$ với mọi $f \in B_b(K)$.
:::

::: proof
*Sự tồn tại.* Cho $E(\Omega) = \chi_{\Omega \cap K}(A)$. Vì $\chi^2 = \chi = \overline{\chi}$, phần 1 của @thm:spbd-borel-calculus làm cho $E(\Omega)$ là một toán tử lũy đẳng tự liên hợp, tức là một phép chiếu trực giao. $E(\emptyset) = 0$, $E(\mathbb{R}) = 1(A) = I$ và $E(\mathbb{R} \setminus K) = 0$. Nếu các $\Omega_n$ rời nhau, các hàm chỉ thị của $\Omega_1 \cup \dots \cup \Omega_N$ dần tới hàm chỉ thị của hợp theo từng điểm và bị chặn bởi $1$, nên phần 3 cho @eq:spbd-pvm. Theo @eq:spbd-borel, $\langle x, E(\Omega) y \rangle = \mu_{x, y}(\Omega \cap K)$, nên $\mu^E_{x, y} = \mu_{x, y}$, và các công thức định nghĩa của $\int f \, dE$ trong @prop:spbd-pvm-integral và của $f(A)$ trong @eq:spbd-borel trùng nhau. Với $f(\lambda) = \lambda$, đây là @eq:spbd-spectral.

*Tính duy nhất.* Cho $F$ là một độ đo giá trị phép chiếu có giá trong một tập compact $L$ và $A = \int \lambda \, dF$, với hàm dưới dấu tích phân là hàm bị chặn $\lambda \chi_L$. Theo tính nhân tính trong @prop:spbd-pvm-integral, áp dụng cho các hàm bị chặn $\lambda^k \chi_L$, $\int p \, dF = p(A)$ với mọi đa thức $p$. Vậy $\int p \, d\mu^F_x = \langle x, p(A) x \rangle = \int p \, d\mu_x$. Cả hai độ đo sống trên $K \cup L$, và ở đó các đa thức trù mật trong $C(K \cup L)$ (@thm:sw-stone-weierstrass), nên $\mu^F_x = \mu_x$. Do đó $\langle x, F(\Omega) x \rangle = \langle x, E(\Omega) x \rangle$ với mọi $x$, và theo đồng nhất thức phân cực, $F(\Omega) = E(\Omega)$.
:::

Đây là **định lý phổ cho toán tử tự liên hợp bị chặn**, đã được hứa ở cuối N7, Mục 11.6. Nó chứa trường hợp ma trận: ở đó $E(\Omega)$ là tổng các phép chiếu riêng $P_j$ với $\lambda_j \in \Omega$, theo tính duy nhất. Tích phân @eq:spbd-spectral là một giới hạn theo chuẩn của các tổng. Phủ $K$ bằng các khoảng rời nhau $\Delta_1, \dots, \Delta_m$ có độ dài nhiều nhất $\delta$, và chọn $\lambda_j \in \Delta_j$. Hàm bậc thang $s = \sum_j \lambda_j \chi_{\Delta_j}$ có $|\lambda - s(\lambda)| \le \delta$ trên $K$, nên theo @eq:spbd-pvm-norm
$$ \Big\lVert A - \sum_{j=1}^{m} \lambda_j E(\Delta_j) \Big\rVert \le \delta . $$ {#eq:spbd-riemann}
Vậy $A$ là một giới hạn theo chuẩn của các tổ hợp thực của các phép chiếu giao hoán có tổng là $I$: nó đường chéo, sai khác $\delta$.

::: proposition prop:spbd-support (Giá và các trị riêng)
Cho $E$ là độ đo giá trị phép chiếu của $A$.

1. Giá của $E$ là $\sigma(A)$.
2. $\lambda$ là một trị riêng của $A$ khi và chỉ khi $E(\{\lambda\}) \ne 0$, và $E(\{\lambda\})$ là phép chiếu trực giao lên $\ker(A - \lambda)$.
:::

Phép chứng minh là @exr:spbd-support. Với phần 1, nếu $E$ triệt tiêu trên một khoảng quanh $\lambda$, thì $(\lambda - t)^{-1}$ bị chặn bên ngoài khoảng đó và cho một nghịch đảo của $\lambda - A$.

::: example ex:spbd-position
Với $M_x$ trên $L^2[0, 1]$, độ đo giá trị phép chiếu của @ex:spbd-pvm-multiplication có giá bị chặn và $\int \lambda \, dE = M_x$. Theo tính duy nhất, nó là độ đo phổ của $M_x$: $E(\Omega)$ là phép nhân với $\chi_\Omega$, $g(M_x) = M_g$ với $g \in B_b([0, 1])$, và độ đo phổ của $u \in L^2[0, 1]$ là $d\mu_u = |u|^2 \, dx$. Nó không có nguyên tử, phù hợp với phần 2: $M_x$ không có trị riêng.
:::

::: example ex:spbd-diagonal
Cho $A e_n = \frac1n e_n$ trên $\ell^2$ với cơ sở chuẩn tắc $(e_n)_{n \ge 1}$. Khi đó $\sigma(A) = \{0\} \cup \{\frac1n : n \ge 1\}$. Cho $P_n$ là phép chiếu lên $\mathbb{C} e_n$ và $E(\Omega) = \sum_{1/n \in \Omega} P_n$, một tổng hội tụ mạnh. Đây là một độ đo giá trị phép chiếu với $\int \lambda \, dE = \sum_n \frac1n P_n = A$, nên nó là độ đo của định lý, và $\mu_x = \sum_n |x_n|^2 \delta_{1/n}$. Đây lại là @thm:cst-spectral. Điểm $0$ nằm trong giá nhưng $E(\{0\}) = 0$: nó nằm trong phổ mà không là một trị riêng.
:::

::: example ex:spbd-projection
Cho $P$ là một phép chiếu trực giao, $P \ne 0, I$. Khi đó $\sigma(P) = \{0, 1\}$, và trên tập này $\chi_{\{1\}}(t) = t$ và $\chi_{\{0\}}(t) = 1 - t$. Vậy $E(\{1\}) = P$ và $E(\{0\}) = I - P$, và $\mu_x = \lVert (I - P) x \rVert^2 \delta_0 + \lVert P x \rVert^2 \delta_1$ có hai nguyên tử.
:::

::: pitfall
$E(\{\lambda\}) = 0$ không có nghĩa là $\lambda \notin \sigma(A)$, như $0$ trong @ex:spbd-diagonal và mọi $\lambda \in [0, 1]$ trong @ex:spbd-position cho thấy. Phổ là giá của $E$, một tập đóng, và nó có thể không mang nguyên tử nào.
:::

::: check chk:spbd-theorem
1. Với $A$ của @ex:spbd-diagonal, tìm $E((\frac13, 1])$ và $E([0, \frac1{10}))$.
2. Với $M_x$ trên $L^2[0, 1]$, tìm $E(\mathbb{Q})$.
:::
