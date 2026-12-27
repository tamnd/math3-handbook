---
title: Hàm mũ ngẫu nhiên
source: content/P6-stochastic-calculus/03-ito-formula/05-itof-exponential.md
source_hash: "2ab749b9"
translator: agent
reviewed_by: ""
---

Trong phép tính vi tích phân thông thường, phương trình $z(t) = 1 + \int_0^t z(s) \, da(s)$, với một hàm liên tục $a$ có biến phân hữu hạn, có nghiệm $z = e^{a - a(0)}$. Với một semimartingale $X$, hàm mũ $e^{X - X_0}$ không còn dùng được: theo công thức Itô, $d e^{X} = e^{X} \, dX + \frac12 e^{X} \, d\langle X \rangle$, và phải khử số hạng thứ hai.

::: theorem thm:itof-exponential (Hàm mũ ngẫu nhiên)
Cho $X$ là một semimartingale liên tục, và đặt
$$ \mathcal{E}(X)_t = \exp \Big( X_t - X_0 - \frac12 \langle X \rangle_t \Big) . $$ {#eq:itof-exponential}

1. $Z = \mathcal{E}(X)$ thỏa mãn $Z_t = 1 + \int_0^t Z_s \, dX_s$, và nó là semimartingale liên tục duy nhất thỏa mãn phương trình này.
2. Nếu $X$ là một martingale địa phương liên tục thì $\mathcal{E}(X)$ là một martingale địa phương liên tục dương và là một martingale trên, với $\mathbb{E} \, \mathcal{E}(X)_t \le 1$. Nó là một martingale khi và chỉ khi $\mathbb{E} \, \mathcal{E}(X)_t = 1$ với mọi $t$.
:::

::: proof
1. Đặt $Y = X - X_0 - \frac12 \langle X \rangle$, một semimartingale với $Y_0 = 0$, có cùng phần martingale với $X$, và $\langle Y \rangle = \langle X \rangle$. Áp dụng công thức Itô với $e^y$, ta được
$$ e^{Y_t} = 1 + \int_0^t e^{Y_s} \, dY_s + \frac12 \int_0^t e^{Y_s} \, d\langle X \rangle_s = 1 + \int_0^t e^{Y_s} \, dX_s . $$
Với tính duy nhất, cho $V$ là một semimartingale liên tục khác có $V_t = 1 + \int_0^t V \, dX$. Áp dụng công thức Itô với $e^{-y}$, ta được $d(Z^{-1}) = Z^{-1} (-dX + d\langle X \rangle)$. Các phần martingale của $V$ và $Z^{-1}$ là $\int V \, dM$ và $-\int Z^{-1} \, dM$, nên $d\langle V, Z^{-1} \rangle = -V Z^{-1} \, d\langle X \rangle$ theo @prop:itoi-stopping (2). Theo quy tắc tích,
$$ d(V Z^{-1}) = V Z^{-1} (-dX + d\langle X \rangle) + Z^{-1} V \, dX - V Z^{-1} \, d\langle X \rangle = 0 . $$
Vậy $V Z^{-1} = V_0 Z_0^{-1} = 1$, và $V = Z$.
2. Nếu $X$ là một martingale địa phương thì $\int Z \, dX$ cũng vậy, nên $Z$ là một martingale địa phương liên tục dương với $Z_0 = 1$. Theo @prop:qvs-supermartingale (2) với $c = 0$, nó là một martingale trên, nên $\mathbb{E} Z_t \le \mathbb{E} Z_0 = 1$. Một martingale có trung bình không đổi. Ngược lại, nếu $\mathbb{E} Z_t = 1$ với mọi $t$ và $s < t$ thì $Z_s - \mathbb{E}[Z_t \mid \mathcal{F}_s] \ge 0$ có trung bình $0$, nên nó triệt tiêu hầu chắc chắn, và $Z$ là một martingale.
:::

$\mathcal{E}(X)$ là **hàm mũ ngẫu nhiên** của $X$, còn gọi là hàm mũ Doléans-Dade. Nó là hàm mũ của giải tích các semimartingale: vi phân của nó là $d\mathcal{E}(X) = \mathcal{E}(X) \, dX$. Với $X = \sigma B + \mu t$, nó là $\exp(\sigma B_t + (\mu - \sigma^2/2) t)$, chuyển động Brown hình học của Chương 5 và Chương 11, có trung bình tăng với tốc độ $\mu$ nhưng dọc theo hầu hết mọi quỹ đạo thì tăng với tốc độ $\mu - \sigma^2/2$. Chương 7 dùng $\mathcal{E}$ làm mật độ của một phép đổi độ đo, và ở đó câu hỏi của phần 2, trung bình có giữ nguyên bằng $1$ hay không, là câu hỏi trung tâm.

::: proposition prop:itof-exp-bm (Martingale mũ của chuyển động Brown)
Với mỗi $\theta$ thực, quá trình $\mathcal{E}(\theta B)_t = \exp(\theta (B_t - B_0) - \theta^2 t/2)$ là một martingale.
:::

::: proof
Theo @thm:itof-exponential (2), chỉ cần chứng minh trung bình bằng $1$. Biến $B_t - B_0$ có phân phối chuẩn với trung bình $0$ và phương sai $t$ (@def:brown-brownian), nên, khi đưa về bình phương đủ $\theta y - y^2/(2t) = -(y - \theta t)^2/(2t) + \theta^2 t/2$,
$$ \mathbb{E} \, e^{\theta (B_t - B_0)} = \frac{1}{\sqrt{2\pi t}} \int_{\mathbb{R}} e^{\theta y - y^2/(2t)} \, dy = e^{\theta^2 t/2} . $$
Vậy $\mathbb{E} \, \mathcal{E}(\theta B)_t = 1$ với mọi $t$.
:::

Trung bình giữ nguyên bằng $1$, nhưng hầu hết mọi quỹ đạo của $\mathcal{E}(B)$ dần tới $0$. Trung vị của $\mathcal{E}(B)_t = e^{B_t - t/2}$ với $B_0 = 0$ là $e^{-t/2}$, vì $B_t$ có trung vị $0$; tại $t = 4$ nó là $0.1353$, trong khi trung bình là $1$. Trung bình có được là nhờ các quỹ đạo hiếm hoi lên cao. @fig:itof-exponential cho thấy điều này, và @exr:itof-exp-sup tính phân phối của cực đại: $\mathbb{P}(\sup_t \mathcal{E}(B)_t \ge a) = 1/a$ với $a \ge 1$.

::: figure fig:itof-exponential {fig=p6-itof-exponential width=0.95}
(a) Tám quỹ đạo của $\mathcal{E}(B)_t = e^{B_t - t/2}$ trên $[0, 4]$; phần lớn kết thúc gần $0$, và một quỹ đạo lên cao hơn $3$ một chút. (b) Trung bình mẫu của $\mathcal{E}(B)_t$ trên $4000$ quỹ đạo (nét liền), và trung vị $e^{-t/2}$ (nét đứt), giảm xuống $0.1353$. Trung bình mẫu cách $1$ không quá hai sai số chuẩn $((e^t - 1)/4000)^{1/2}$ ($0.116$ tại $t = 4$, nơi trung bình mẫu là $0.87$).
:::

Hàm mũ ngẫu nhiên của $\theta B$ là một martingale với mọi $\theta$, và hàm mũ ngẫu nhiên của $\int H \, dB$ với $H$ đo được lũy tiến và bị chặn cũng vậy (@exr:itof-exp-bounded). Với $H$ không bị chặn, điều này có thể sai. Nghịch đảo của khoảng cách trong Mục 3.6 là một martingale địa phương dương có trung bình giảm, và do đó nó là một hàm mũ ngẫu nhiên đồng thời là martingale địa phương ngặt. Thật vậy, theo @thm:itof-exponential (1), mọi martingale địa phương liên tục dương $N$ với $N_0 = 1$ là $\mathcal{E}(L)$ với $L = \int N^{-1} \, dN$. Điều này suy ra từ tính duy nhất cho phương trình $N = 1 + \int N \, dL$.

::: check chk:itof-exponential
1. Tính $\mathcal{E}(X)$ với $X_t = 2 B_t + t$, và viết vi phân của nó.
2. Chứng minh rằng $\mathcal{E}(X) \, \mathcal{E}(Y) = \mathcal{E}(X + Y + \langle X, Y \rangle)$ với các semimartingale liên tục $X$ và $Y$.
:::
