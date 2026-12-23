---
title: "Các lớp hàm số"
source: content/P8-high-dimensional-probability/09-vc-dimension/07-vcu-functions.md
source_hash: "94ff0a31"
translator: agent
reviewed_by: ""
---

Một lớp gồm các hàm nhận nhiều hơn hai giá trị không có hàm tăng trưởng. Nhưng @thm:vcu-symmetrization đúng với lớp đó, và ta có thể chặn trực tiếp $R_N(\mathcal{F})$.

::: proposition prop:vcu-linear-functions (Các hàm tuyến tính) {lean="none: Mathlib không có độ phức tạp Rademacher"}
Cho $B, R > 0$, cho $P$ là một phân phối trên $\mathbb{R}^n$ sao cho $\lvert X_1 \rvert \le R$ hầu chắc chắn, và cho $\mathcal{F}$ gồm các hàm $x \mapsto \langle w, x \rangle$ với $\lvert w \rvert \le B$. Khi đó
$$ R_N(\mathcal{F}) \le \frac{BR}{\sqrt N} . $$ {#eq:vcu-linear-functions}
:::

::: proof
Đặt $v = \sum_i \varepsilon_i X_i$. Cận trên đúng của $\langle w, v \rangle$ trên các $w$ với $\lvert w \rvert \le B$ là $B \lvert v \rvert$, và cận này đạt được tại $w = Bv/\lvert v \rvert$ nếu $v \ne 0$. Với một mẫu cố định, các dấu độc lập và có kỳ vọng $0$, nên $\mathbb{E} \lvert v \rvert^2 = \sum_i \lvert X_i \rvert^2 \le NR^2$. Theo bất đẳng thức Cauchy-Schwarz, $\mathbb{E} \lvert v \rvert \le R \sqrt N$. Do đó $R_N(\mathcal{F}) = \frac BN \mathbb{E} \lvert v \rvert \le BR/\sqrt N$.
:::

Số chiều $n$ không có mặt trong cận này. Các nửa không gian $\{\langle w, x \rangle > 0\}$ có số chiều VC là $n$, và khi $n \ge N$, @thm:vcu-uniform không cho biết gì về chúng.

Một quyết định dùng một hàm của $\langle w, x \rangle$, chẳng hạn một hàm chi phí. Với một hàm Lipschitz, các tổng có dấu tăng nhiều nhất một nhân tử bằng hằng số Lipschitz của hàm đó. Mỗi vectơ $t$ dưới đây gồm các giá trị của một hàm tại các điểm của mẫu.

::: theorem thm:vcu-contraction (Nguyên lý co) {lean="none: không có trong Mathlib"}
Cho $T \subset \mathbb{R}^N$ bị chặn và khác rỗng, và cho $\varphi_1, \ldots, \varphi_N \colon \mathbb{R} \to \mathbb{R}$ thỏa mãn $\lvert \varphi_i(u) - \varphi_i(v) \rvert \le \ell \lvert u - v \rvert$ với mọi $u, v$, trong đó $\ell > 0$ là một hằng số chung.

1. Ta luôn có
$$ \mathbb{E} \sup_{t \in T} \sum_{i=1}^N \varepsilon_i \varphi_i(t_i) \le \ell \; \mathbb{E} \sup_{t \in T} \sum_{i=1}^N \varepsilon_i t_i . $$ {#eq:vcu-contraction}
2. Nếu $\varphi_i(0) = 0$ với mọi $i$ thì
$$ \mathbb{E} \sup_{t \in T} \Big\lvert \sum_{i=1}^N \varepsilon_i \varphi_i(t_i) \Big\rvert \le 2 \ell \; \mathbb{E} \sup_{t \in T} \Big\lvert \sum_{i=1}^N \varepsilon_i t_i \Big\rvert . $$ {#eq:vcu-contraction-two}
:::

Đây là **nguyên lý co cho trung bình Rademacher**. Trong chứng minh, ta thay từng tọa độ một (@fig:vcu-contraction). Kỳ vọng theo một dấu là một cận trên đúng trên hai điểm $s, t \in T$, và ở bước đó ta áp dụng điều kiện Lipschitz.

::: figure fig:vcu-contraction {fig=p8-vcu-contraction width=0.9 panels=2}
(a) Một tập $T$ gồm chín điểm của mặt phẳng. (b) Tập $\varphi(T)$ gồm các điểm $(\varphi(t_1), \varphi(t_2))$ với $\varphi(u) = \lvert u \rvert$. Các đường nét đứt cho thấy các giá trị lớn nhất của $\pm t_1 \pm t_2$ trên mỗi tập. Trung bình của các giá trị này trên bốn cách chọn dấu lần lượt là $1.725$ và $0.85$.
:::

::: proof
Chia cho $\ell$, ta có thể giả sử $\ell = 1$.

*Phần 1.* Cố định mọi dấu trừ $\varepsilon_1$, và cho $a(t)$ là tổng của các số hạng còn lại, một hàm bị chặn trên $T$. Khi đó kỳ vọng theo $\varepsilon_1$ là
$$ \mathbb{E} \sup_{t \in T} \big( a(t) + \varepsilon_1 \varphi_1(t_1) \big) = \frac12 \sup_{s, t \in T} \big( a(s) + a(t) + \varphi_1(s_1) - \varphi_1(t_1) \big) \le \frac12 \sup_{s, t \in T} \big( a(s) + a(t) + \lvert s_1 - t_1 \rvert \big) . $$
Biểu thức cuối không thay đổi khi ta đổi chỗ $s$ và $t$. Vậy ta có thể bỏ dấu giá trị tuyệt đối, và biểu thức này bằng $\mathbb{E} \sup_{t \in T} ( a(t) + \varepsilon_1 t_1 )$. Lấy kỳ vọng theo các dấu còn lại. Như vậy $\varphi_1(t_1)$ được thay bằng $t_1$. Theo cùng cách đó, ta thay lần lượt các tọa độ $2, \ldots, N$.

*Phần 2.* Đặt $T_0 = T \cup \{0\}$. Vì $\varphi_i(0) = 0$, cận trên đúng của $\sum_i \varepsilon_i \varphi_i(t_i)$ trên $T_0$ không âm, và cận trên đúng của $\sum_i (-\varepsilon_i) \varphi_i(t_i)$ cũng vậy. Do đó cận trên đúng của giá trị tuyệt đối trên $T$ không vượt quá tổng của hai cận trên đúng này. Hai cận trên đúng này có cùng kỳ vọng. Theo phần 1 cho $T_0$, vế trái của @eq:vcu-contraction-two không vượt quá $2 \, \mathbb{E} \sup_{t \in T_0} \sum_i \varepsilon_i t_i$, và số này không vượt quá vế phải.
:::

Trong phần 2, điều kiện tại $0$ là cần thiết. Với $T = \{0\}$ và $\varphi_i = 1$, vế phải bằng $0$ còn vế trái thì không. Với một lớp $\mathcal{F}$ và một hàm $\ell$-Lipschitz $\varphi$, phần 1 cho từng mẫu dẫn đến $R_N(\varphi \circ \mathcal{F}) \le \ell R_N(\mathcal{F})$.

::: example ex:vcu-margin (Một quyết định có lề)
Dữ liệu là các cặp $(X_i, Y_i)$ với $\lvert X_i \rvert \le 1$ và $Y_i = \pm 1$. Quy tắc của một vectơ $w$ với $\lvert w \rvert \le 1$ trả lời $+1$ nếu $\langle w, x \rangle > 0$ và trả lời $-1$ nếu không. Nếu quy tắc sai tại $(x, y)$ thì $y \langle w, x \rangle \le 0$. Với một lề (margin) $\gamma > 0$, cho $\varphi(u) = 1$ khi $u \le 0$, $\varphi(u) = 1 - u/\gamma$ khi $0 \le u \le \gamma$, và $\varphi(u) = 0$ khi $u \ge \gamma$. Hàm này là $\frac1\gamma$-Lipschitz, và $\mathbf{1}_{u \le 0} \le \varphi(u) \le \mathbf{1}_{u < \gamma}$ (@fig:vcu-margin).

Với dữ liệu cố định, các biến $\varepsilon_i Y_i$ là các dấu ngẫu nhiên độc lập, nên lớp các hàm $(x, y) \mapsto y \langle w, x \rangle$ có độ phức tạp Rademacher như trong @prop:vcu-linear-functions. Theo @eq:vcu-contraction và @thm:vcu-symmetrization, ta có
$$ \mathbb{E} \sup_{\lvert w \rvert \le 1} \Big( \mathbb{P}\big( Y \langle w, X \rangle \le 0 \big) - \frac1N \#\big\{ i : Y_i \langle w, X_i \rangle < \gamma \big\} \Big) \le \frac{2}{\gamma \sqrt N} , $$ {#eq:vcu-margin}
trong đó $(X, Y)$ là một cặp mới, và $\mathbb{P}$ là phân phối của cặp này với $w$ cố định. (Cận trên đúng này đo được, vì nó nửa liên tục trên theo dữ liệu.) Với $\gamma = 0.1$ và $N = 40000$, vế phải là $0.1$ với mọi số chiều. Khi đó, một quy tắc chỉ có ít điểm của mẫu với $Y_i \langle w, X_i \rangle < 0.1$ thì, tính trung bình, chỉ sai ở ít điểm mới.
:::

::: figure fig:vcu-margin {fig=p8-vcu-margin width=0.9 panels=2}
(a) Các điểm với $Y_i = 1$ (chấm đặc) và $Y_i = -1$ (chấm rỗng) trong hình tròn đơn vị, đường thẳng $\langle w, x \rangle = 0$ (nét đậm) và các đường thẳng $\langle w, x \rangle = \pm \gamma$ (nét đứt) với $\gamma = 0.2$. (b) Hàm $\varphi$ (nét đậm) nằm giữa các hàm chỉ của $u \le 0$ và của $u < \gamma$ (nét mảnh). Phần (b) không vẽ đúng tỉ lệ.
:::

::: check chk:vcu-functions
1. Với $N = 1$, $T = \{-1, 1\}$ và $\varphi(u) = \lvert u \rvert$, hãy chứng tỏ rằng hai vế của @eq:vcu-contraction có thể khác nhau.
2. Cho $\mathcal{F}$ gồm các hàm $\langle w, x \rangle + b$ với $\lvert w \rvert \le B$ và $\lvert b \rvert \le b_0$. Hãy chặn $R_N(\mathcal{F})$.
3. Trong @eq:vcu-margin, điều gì xảy ra khi $\gamma \to 0$?
:::
