---
title: Khi nào $\mathcal{E}(L)$ là một martingale?
source: content/P6-stochastic-calculus/07-girsanov/04-girs-novikov.md
source_hash: "ace7b927"
translator: agent
reviewed_by: ""
---

Định lý Girsanov cần $\mathbb{E} \, \mathcal{E}(L)_T = 1$. Một martingale địa phương dương là một martingale trên (@thm:itof-exponential), nên $\mathcal{E}(L)^T$ là một martingale khi và chỉ khi trung bình của nó tại $T$ bằng $1$, và trung bình này có thể nhỏ hơn. Với các hàm dưới dấu tích phân bị chặn, điều kiện này đúng theo @exr:itof-exp-bounded, và cũng đúng theo tiêu chuẩn dưới đây (@exr:girs-novikov-bounded). Tiêu chuẩn dưới đây chỉ đòi hỏi một mômen mũ của móc.

::: theorem thm:girs-novikov (Tiêu chuẩn Novikov)
Cho $L$ là một martingale địa phương liên tục với $L_0 = 0$ và $T \in (0, \infty)$. Nếu
$$ \mathbb{E} \exp\big( \tfrac12 \langle L \rangle_T \big) < \infty , $$ {#eq:girs-novikov}
thì $\mathcal{E}(L)^T$ là một martingale khả tích đều, và $\mathbb{E} \, \mathcal{E}(L)_T = 1$.
:::

::: proof
Cho $S$ chạy qua các thời điểm dừng với $S \le T$, và viết $\mathcal{E}(L)_S = \exp(L_S - \frac12 \langle L \rangle_S)$.

*Bước 1: $\mathbb{E} \, e^{L_S/2} \le C$ với $C = (\mathbb{E} \, e^{\langle L \rangle_T/2})^{1/2}$.* Cho $T_n$ là một dãy địa phương hóa của $\mathcal{E}(L)$. Khi đó $\mathbb{E} \, \mathcal{E}(L)_{S \wedge T_n} = 1$ theo định lý dừng tùy chọn, và $\mathbb{E} \, \mathcal{E}(L)_S \le 1$ theo bổ đề Fatou. Vì $e^{L_S/2} = \mathcal{E}(L)_S^{1/2} \, e^{\langle L \rangle_S/4}$, bất đẳng thức Cauchy-Schwarz cho
$$ \mathbb{E} \, e^{L_S/2} \le \big( \mathbb{E} \, \mathcal{E}(L)_S \big)^{1/2} \big( \mathbb{E} \, e^{\langle L \rangle_S/2} \big)^{1/2} \le C . $$

*Bước 2: với $0 < a < 1$, $\mathcal{E}(aL)^T$ là một martingale khả tích đều.* So sánh các số mũ, ta có
$$ \mathcal{E}(aL)_S = \exp\big( a L_S - \tfrac{a^2}{2} \langle L \rangle_S \big) = \mathcal{E}(L)_S^{a^2} \, \big( e^{a L_S/(1 + a)} \big)^{1 - a^2} . $$ {#eq:girs-novikov-split}
Cho $A$ là một biến cố. Bất đẳng thức Hölder (@thm:lsp-holder) với các số mũ $1/a^2$ và $1/(1 - a^2)$, cùng với $\mathbb{E} \, \mathcal{E}(L)_S \le 1$, cho
$$ \mathbb{E}\big[ \mathcal{E}(aL)_S \mathbf{1}_A \big] \le \big( \mathbb{E}\big[ e^{a L_S/(1 + a)} \mathbf{1}_A \big] \big)^{1 - a^2} . $$
Các biến $Y_S = e^{a L_S/(1 + a)}$ thỏa mãn $\mathbb{E} \, Y_S^p = \mathbb{E} \, e^{L_S/2} \le C$ với $p = (1 + a)/(2a) > 1$, nên chúng khả tích đều: theo bất đẳng thức Hölder, $\mathbb{E}[Y_S \mathbf{1}_A] \le C^{1/p} \, \mathbb{P}(A)^{1 - 1/p}$. Do đó họ $\{\mathcal{E}(aL)_S : S \le T\}$ khả tích đều. Nếu $T_n$ là một dãy địa phương hóa của $\mathcal{E}(aL)$, thì $\mathbb{E}[\mathcal{E}(aL)_{T_n \wedge t} \mid \mathcal{F}_s] = \mathcal{E}(aL)_{T_n \wedge s}$ với $s \le t \le T$, và nhờ tính khả tích đều, ta cho được $n \to \infty$ trong $L^1$ (@thm:mct-vitali). Vậy $\mathcal{E}(aL)^T$ là một martingale, và $\mathbb{E} \, \mathcal{E}(aL)_T = 1$.

*Bước 3: $a \to 1$.* Áp dụng bất đẳng thức Hölder cho @eq:girs-novikov-split với $S = T$ và $A = \Omega$, và dùng cận $\mathbb{E} \, Y_T \le (\mathbb{E} \, Y_T^p)^{1/p} \le C^{1/p}$:
$$ 1 = \mathbb{E} \, \mathcal{E}(aL)_T \le \big( \mathbb{E} \, \mathcal{E}(L)_T \big)^{a^2} \, C^{2a(1 - a)} . $$
Khi $a \to 1$, vế phải dần tới $\mathbb{E} \, \mathcal{E}(L)_T$. Vậy $\mathbb{E} \, \mathcal{E}(L)_T \ge 1$, và đẳng thức xảy ra theo tính chất martingale trên. Một martingale trên khoảng đóng $[0, T]$ được đóng bởi giá trị của nó tại $T$, nên khả tích đều.
:::

Đây là **tiêu chuẩn Novikov**. Các bước 2 và 3 chỉ dùng cận $\sup_{S \le T} \mathbb{E} \, e^{L_S/2} < \infty$, mà bước 1 suy ra từ @eq:girs-novikov. **Tiêu chuẩn Kazamaki** đòi hỏi cận này dưới một dạng khác: nếu $e^{L/2}$ là một martingale dưới khả tích đều trên $[0, T]$, thì $\mathcal{E}(L)^T$ là một martingale khả tích đều. Chứng minh của nó là các bước 2 và 3, sau khi định lý dừng tùy chọn cho martingale dưới này đã cho $\mathbb{E} \, e^{L_S/2} \le \mathbb{E} \, e^{L_T/2}$. Điều kiện Novikov kéo theo điều kiện Kazamaki (@exr:girs-kazamaki), và điều kiện Kazamaki áp dụng được cho nhiều trường hợp hơn.

Nếu không có điều kiện nào thì kết luận không đúng, như nghịch đảo của khoảng cách trong Chương 3 cho thấy.

::: example ex:girs-strict (Một hàm mũ ngẫu nhiên có trung bình giảm)
Cho $B$ là một chuyển động Brown trong $\mathbb{R}^3$ xuất phát từ một điểm cách $0$ một khoảng bằng $1$, và $N = 1/\lvert B \rvert$. Công thức Itô cho $dN = -\lvert B \rvert^{-3} B \cdot dB = N \, dL$ với
$$ L_t = -\int_0^t \frac{B_s}{\lvert B_s \rvert^2} \cdot dB_s , \qquad \langle L \rangle_t = \int_0^t \frac{ds}{\lvert B_s \rvert^2} , $$
nên $N = \mathcal{E}(L)$ theo @thm:itof-exponential. Theo @prop:itof-inverse-strict, trung bình của nó là $2 \Phi(1/\sqrt t) - 1$, bằng $0.6827$ tại $t = 1$ và giảm về $0$. Vậy $\mathcal{E}(L)$ là một martingale địa phương ngặt (@def:qvs-strict), và theo @thm:girs-novikov, $\mathbb{E} \exp(\frac12 \int_0^t \lvert B_s \rvert^{-2} \, ds) = \infty$ với mọi $t > 0$. Khi dừng tại thời điểm đầu tiên $\tau$ có $\lvert B_\tau \rvert = \frac14$, quá trình $N^\tau$ bị chặn bởi $4$, nên là một martingale có trung bình $1$. @fig:girs-strict so sánh hai quá trình.
:::

::: figure fig:girs-strict {fig=p6-girs-strict width=0.95}
(a) Mười quỹ đạo của $N_t = 1/\lvert B_t \rvert$ trên $[0, 4]$ với một chuyển động Brown trong $\mathbb{R}^3$ xuất phát từ $(1, 0, 0)$. Một quỹ đạo đến gần $0$ tạo ra một đỉnh cao, và phần lớn các quỹ đạo hạ dần về $0$. (b) Trung bình $2 \Phi(1/\sqrt t) - 1$ của $N_t$ (nét liền), giảm từ $1$, và trung bình $1$ của quá trình được dừng $N_{t \wedge \tau}$ (nét đứt), cùng với các trung bình mẫu của $N_{t \wedge \tau}$ trên $2000$ quỹ đạo (các chấm).
:::

::: check chk:girs-novikov
1. Hãy kiểm tra điều kiện Novikov cho $L = \int_0^\cdot \cos(B_s) \, dB_s$ trên $[0, T]$.
2. Trung bình của $\mathcal{E}(L)_t$ trong @ex:girs-strict tại $t = 4$ lớn hơn hay nhỏ hơn tại $t = 1$, và vì sao?
:::
