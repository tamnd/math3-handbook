---
title: "Rayleigh-Ritz và Temple"
source: content/N12-spectral-theory/09-min-max/05-mmax-ritz.md
source_hash: "6beac0d6"
translator: agent
reviewed_by: ""
---

Cho $A$ là một toán tử tự liên hợp bị chặn dưới, và cho $L \subset Q(A)$ có số chiều $n$ và một cơ sở trực chuẩn $\varphi_1, \ldots, \varphi_n$. Phép nén của $A$ xuống $L$ là ma trận Hermite $h = (q(\varphi_i, \varphi_j))_{i, j \le n}$, và các trị riêng $\nu_1 \le \cdots \le \nu_n$ của nó là các giá trị Ritz của $L$. Với $u = \sum_j c_j \varphi_j$, $q(u) = \langle c, h c \rangle$ và $\lVert u \rVert = |c|$.

::: proposition prop:mmax-ritz (Các cận Rayleigh-Ritz)
$\mu_k(A) \le \nu_k$ với $k = 1, \ldots, n$. Nếu $L \subset L'$ với $\dim L' = n'$ thì các giá trị Ritz $\nu'_k$ của $L'$ thỏa mãn $\nu'_k \le \nu_k$ với $k \le n$.
:::

Chứng minh là @exr:mmax-ritz, dùng @thm:man-courant-fischer cho $h$. Vậy các giá trị Ritz của một dãy tăng các không gian con $L_1 \subset L_2 \subset \cdots$ thì giảm. Nếu hợp $C$ của các $L_n$ là một lõi của dạng thì chúng hội tụ tới các $\mu_k(A)$. Thật vậy, một không gian con có số chiều $k$ của $C$ nằm trong một $L_n$ nào đó, nên giới hạn của giá trị Ritz thứ $k$ là cận dưới đúng trong @prop:mmax-core. Với $-\frac{d^2}{dx^2} + x^4$ trong không gian sinh bởi các hàm Hermite $g_0, \ldots, g_{n-1}$ của @ex:sadj-oscillator, $h$ là ma trận của @alg:krel-hermite-matrix với $c_2 = 0$, $c_4 = 1$. @fig:mmax-ritz cho thấy bốn giá trị Ritz đầu tiên.

::: figure fig:mmax-ritz {fig=n12-mmax-ritz width=0.95}
(a) Các giá trị Ritz $\nu_1, \ldots, \nu_4$ của $-\frac{d^2}{dx^2} + x^4$ trong không gian sinh bởi $g_0, \ldots, g_{n-1}$ theo $n = 1, \ldots, 24$. Mỗi giá trị xuất hiện tại $n = k$ và giảm tới trị riêng $\mu_k$ (nét đứt): $1.0604$, $3.7997$, $7.4557$, $11.6447$ (các giá trị Ritz với $n = 60$, tính bằng `Quartic`). (b) Các sai số $\nu_k - \mu_k$ trên thang lôgarit theo $n$.
:::

Một giá trị Ritz không cho biết nó gần trị riêng tới mức nào. Một cận dưới cần một số $\nu$ nằm dưới phần còn lại của phổ.

::: theorem thm:mmax-temple (Bất đẳng thức Temple)
Cho $A$ là một toán tử tự liên hợp bị chặn dưới, cho $\mu_1 = \inf \sigma(A)$, và cho $\nu \le \inf (\sigma(A) \setminus \{ \mu_1 \})$. Cho $u \in D(A)$ với $\lVert u \rVert = 1$ và $e = \langle u, A u \rangle < \nu$. Khi đó
$$ e - \frac{\lVert A u \rVert^2 - e^2}{\nu - e} \le \mu_1 \le e . $$ {#eq:mmax-temple}
:::

::: proof
Cận trên là @eq:qfrm-bottom. Với $t \in \sigma(A)$ thì $t = \mu_1$ hoặc $t \ge \nu$, và trong cả hai trường hợp $(t - \mu_1)(t - \nu) \ge 0$. Độ đo phổ $\mu_u$ tập trung trên $\sigma(A)$, nó là một độ đo xác suất, và theo @prop:spub-integral, $\int t \, d\mu_u = e$ và $\int t^2 \, d\mu_u = \lVert A u \rVert^2$. Vậy
$$ 0 \le \int (t - \mu_1)(t - \nu) \, d\mu_u(t) = \lVert A u \rVert^2 - (\mu_1 + \nu) e + \mu_1 \nu , $$
tức là $\mu_1 (\nu - e) \ge \nu e - \lVert A u \rVert^2$. Chia cho $\nu - e > 0$ và viết $\nu e - \lVert A u \rVert^2 = e(\nu - e) - (\lVert A u \rVert^2 - e^2)$.
:::

Đây là **bất đẳng thức Temple**. Tử số $\lVert A u \rVert^2 - e^2 = \lVert (A - e) u \rVert^2$ là bình phương của chuẩn phần dư, nên cận dưới gần $e$ khi $u$ gần như là một vectơ riêng và $\nu$ lớn hơn $e$ khá xa. Số $\nu$ phải là một cận dưới của $\mu_2$, có được từ một toán tử so sánh (@cor:mmax-monotone) hoặc từ một đối xứng; @sec:mmax-computing tìm một số như thế cho dao động tử bậc bốn.

::: example ex:mmax-temple-oscillator (Cận Temple cho dao động tử)
Cho $A = -\frac{d^2}{dx^2} + x^2$, với các trị riêng $1, 3, 5, \ldots$ (@ex:sadj-oscillator), và cho $u$ là hàm Gauss $e^{-x^2}$ đã chuẩn hóa, tức là trường hợp $a = 2$ của $e^{-a x^2/2}$; hàm này không phải là một vectơ riêng. Với các mômen của @ex:mmax-gaussian, $A e^{-ax^2/2} = (a + (1 - a^2) x^2) e^{-ax^2/2}$ cho
$$ e = \frac{a^2 + 1}{2a} = \frac54 , \qquad \lVert A u \rVert^2 - e^2 = \frac{(1 - a^2)^2}{2a^2} = \frac98 . $$
Với $\nu = 3$, @eq:mmax-temple cho $\mu_1 \ge \frac54 - \frac{9/8}{7/4} = \frac{17}{28} \approx 0.61$. Hàm Gauss là hàm chẵn, và hạn chế của $A$ trên các hàm chẵn là tự liên hợp với các trị riêng $1, 5, 9, \ldots$. Vậy @thm:mmax-temple cho hạn chế này, với $\nu = 5$, cho $\mu_1 \ge \frac54 - \frac{9/8}{15/4} = \frac{19}{20}$. Ta được $0.95 \le 1 \le 1.25$.
:::

::: check chk:mmax-ritz
1. Tìm các giá trị Ritz của $-\frac{d^2}{dx^2} + x^2$ trong không gian sinh bởi $e^{-x^2/2}$ và $x^2 e^{-x^2/2}$.
2. Với $A = -\frac{d^2}{dx^2} + x^2$ và $u = (g_0 + g_1)/\sqrt2$, @eq:mmax-temple cho gì với $\nu = 5$, và sai ở đâu?
:::
