---
title: Tiêu chuẩn bằng vectơ riêng, và tính phát hiện được
source: content/C24-control-theory/03-observability/04-obsv-detectability.md
source_hash: "4bbd3295"
translator: agent
reviewed_by: ""
---

Hai vật có khối lượng bằng nhau treo trên hai lò xo giống nhau, và chúng không chạm vào nhau. Một cảm biến chỉ đo tổng $x_1 + x_3$ của hai vị trí, trong đó $x_2 = x_1'$ và $x_4 = x_3'$. Nếu hai vật dao động ngược chiều nhau, với $x_3 = -x_1$, thì cảm biến cho thấy $0$ tại mọi thời điểm. Vậy cặp này không quan sát được, và chuyển động không thấy được kéo dài mãi mãi. Mục này tìm các chuyển động như vậy bằng vectơ riêng, và nó đặt một câu hỏi yếu hơn: mỗi chuyển động mà cảm biến không thấy được có tắt dần không?

## Tiêu chuẩn Hautus

Các ma trận $A$ và $C$ là thực, nhưng các trị riêng của chúng có thể là số phức, và các vectơ riêng cũng vậy. Trong ví dụ trên, $A$ có các trị riêng $\pm i$ và hoàn toàn không có vectơ riêng thực nào. Vậy tiêu chuẩn phải cho phép các vectơ phức. Không gian con $N = N(C, A)$ là thực. Bao tuyến tính phức của nó là tập
$$ N_{\mathbb{C}} = \{ v + i w : v, w \in N \} \subseteq \mathbb{C}^n . $$
Cho $v_1, \dots, v_d$ là một cơ sở của $N$ và $V$ là ma trận thực cỡ $n \times d$ có các cột này. Vì $AN \subseteq N$, mỗi $A v_j$ là một tổ hợp thực của $v_1, \dots, v_d$, nên $AV = V A_N$ với đúng một ma trận thực $A_N$ cỡ $d \times d$. Đây là ma trận của $A$ trên $N$. Một cơ sở khác của $N$ cho một ma trận [[similar-matrices|đồng dạng]], nên các trị riêng của $A_N$ chỉ phụ thuộc vào $(C, A)$. Với $d = 0$, ma trận $A_N$ rỗng và không có trị riêng nào.

::: proposition prop:obsv-hautus (Tiêu chuẩn Hautus cho tính quan sát được) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $\lambda \in \mathbb{C}$. Các mệnh đề sau là tương đương:

(a) Ma trận phức $\begin{bmatrix} \lambda I - A \\ C \end{bmatrix}$, cỡ $(n + p) \times n$, có hạng nhỏ hơn $n$.

(b) Có một vectơ $z \in \mathbb{C}^n$, $z \ne 0$, với $Az = \lambda z$ và $Cz = 0$.

(c) Số $\lambda$ là một trị riêng của $A_N$.

Mỗi $z$ như trong (b) nằm trong $N_{\mathbb{C}}$, và $N_{\mathbb{C}}$ là hạt nhân phức của $\mathcal{O}(C, A)$. Cặp $(C, A)$ quan sát được khi và chỉ khi không có vectơ riêng nào của $A$, thực hay phức, nằm trong $\ker C$. Một cách tương đương, ma trận trong (a) có hạng $n$ với mỗi trị riêng $\lambda$ của $A$.
:::

::: proof
(a) và (b). Các cột của ma trận trong (a) phụ thuộc tuyến tính trên $\mathbb{C}$ khi và chỉ khi có một $z \ne 0$ với $(\lambda I - A) z = 0$ và $Cz = 0$.

Hạt nhân phức. Cho $z = v + iw$ với $v$ và $w$ thực. Ma trận $\mathcal{O}(C, A)$ là thực, nên $\mathcal{O}(C, A) z = \mathcal{O}(C, A) v + i \, \mathcal{O}(C, A) w$ bằng $0$ khi và chỉ khi cả hai vectơ thực $\mathcal{O}(C, A) v$ và $\mathcal{O}(C, A) w$ bằng $0$, tức là khi và chỉ khi $v, w \in N$. Vậy hạt nhân phức của $\mathcal{O}(C, A)$ là $N_{\mathbb{C}}$. Cho $z$ như trong (b). Khi đó $CA^k z = \lambda^k C z = 0$ với mỗi $k$, nên $z \in N_{\mathbb{C}}$.

(b) và (c). Các cột của $V$ cũng độc lập tuyến tính trên $\mathbb{C}$: nếu $V(a + ib) = 0$ với $a$ và $b$ thực, thì $Va = 0$ và $Vb = 0$, nên $a = b = 0$. Chúng sinh ra $N_{\mathbb{C}}$, nên mỗi $z \in N_{\mathbb{C}}$ có dạng $z = V \xi$ với đúng một $\xi \in \mathbb{C}^d$. Cho $z$ như trong (b). Khi đó $z = V \xi$ với $\xi \ne 0$, và $V A_N \xi = A V \xi = \lambda V \xi$. Vì $V$ là đơn ánh, $A_N \xi = \lambda \xi$, nên (c) đúng. Ngược lại, cho $A_N \xi = \lambda \xi$ với $\xi \ne 0$, và đặt $z = V \xi \ne 0$. Khi đó $Az = V A_N \xi = \lambda z$, và $z \in N_{\mathbb{C}} \subseteq \ker C$ vì $C$ là khối đầu tiên của $\mathcal{O}(C, A)$.

Mệnh đề cuối. Theo @thm:obsv-kalman, $(C, A)$ quan sát được khi và chỉ khi $d = 0$. Nếu $d \ge 1$, đa thức đặc trưng của $A_N$ có một nghiệm phức $\lambda$, và (c) cho một vectơ riêng của $A$ trong $\ker C$. Nếu $d = 0$, thì $A_N$ không có trị riêng nào, và theo (c) không có vectơ riêng nào của $A$ nằm trong $\ker C$. Một vectơ riêng ứng với $\lambda$ nằm trong $\ker C$ là một vectơ như trong (b), nên nó tồn tại khi và chỉ khi hạng trong (a) nhỏ hơn $n$.
:::

Theo @thm:obsv-duality, mệnh đề này cũng là tiêu chuẩn Hautus (@thm:ctrb-hautus) cho cặp đối ngẫu $(A^{\mathsf T}, C^{\mathsf T})$. Chứng minh ở trên cho nhiều hơn: các trị riêng tại đó hạng bị giảm là các trị riêng của $A_N$, tức là của các chuyển động mà đầu ra không thấy được.

## Tính phát hiện được

::: definition def:obsv-detectable (Cặp phát hiện được) {lean="none: chưa có kế hoạch gắn với Lean"}
Cặp $(C, A)$ phát hiện được nếu mỗi nghiệm của $x' = Ax$ với $Cx(t) = 0$ với mọi $t \ge 0$ thỏa $x(t) \to 0$ khi $t \to \infty$. Tính chất này là **tính phát hiện được** của cặp.
:::

Với hệ @eq:obsv-system, điều kiện này có nghĩa là: $u = 0$ và $y = 0$ trên $[0, \infty)$ kéo theo $x(t) \to 0$. Mỗi cặp quan sát được đều phát hiện được, vì khi đó $y = 0$ buộc $x^0 = 0$. Một cặp phát hiện được vẫn có thể che giấu các chuyển động, nhưng chỉ những chuyển động tự tắt dần.

::: theorem thm:obsv-detectable (Tính phát hiện được qua các trị riêng) {lean="none: chưa có kế hoạch gắn với Lean"}
Các mệnh đề sau là tương đương:

(a) Cặp $(C, A)$ phát hiện được.

(b) Ma trận phức $\begin{bmatrix} \lambda I - A \\ C \end{bmatrix}$ có hạng $n$ với mỗi $\lambda \in \mathbb{C}$ có $\operatorname{Re} \lambda \ge 0$.

(c) Mỗi trị riêng của $A_N$ có phần thực âm.

Với $N = 0$, cả ba mệnh đề đều đúng.
:::

::: proof
(b) và (c) tương đương theo @prop:obsv-hautus: hạng nhỏ hơn $n$ khi và chỉ khi $\lambda$ là một trị riêng của $A_N$.

Cho $x$ là một nghiệm của $x' = Ax$ với $x(0) = x^0$, nên $x(t) = e^{At} x^0$. Theo @thm:obsv-kalman, áp dụng cho mỗi $T > 0$, đầu ra $C e^{At} x^0$ bằng $0$ trên $[0, \infty)$ khi và chỉ khi $x^0 \in N$. Vậy (a) nói rằng: $e^{At} x^0 \to 0$ với mỗi $x^0 \in N$.

Nếu $d = 0$, thì $N = 0$, chỉ nghiệm $0$ có đầu ra $0$, và (a) đúng. Ma trận $A_N$ không có trị riêng nào, nên (c) cũng đúng. Cho $d \ge 1$. Từ $AV = V A_N$, bằng quy nạp ta được $A^k V = V A_N^k$, và chuỗi của hàm mũ cho $e^{At} V = V e^{A_N t}$. Mỗi $x^0 \in N$ có dạng $V \xi$ với đúng một $\xi \in \mathbb{R}^d$, và khi đó
$$ e^{At} x^0 = V e^{A_N t} \xi . $$
Ánh xạ $\xi \mapsto V \xi$ tuyến tính và là đơn ánh, nên có một $c > 0$ với $|\xi| \le c |V \xi|$ với mọi $\xi$. Do đó $e^{At} x^0 \to 0$ khi và chỉ khi $e^{A_N t} \xi \to 0$. Vậy (a) đúng khi và chỉ khi $e^{A_N t} \xi \to 0$ với mỗi $\xi \in \mathbb{R}^d$. Áp dụng điều này cho các vectơ đơn vị: (a) đúng khi và chỉ khi $e^{A_N t} \to 0$, tức là khi và chỉ khi hệ $\xi' = A_N \xi$ ổn định. Theo @cor:jor-stability, điều này đúng khi và chỉ khi mỗi trị riêng của $A_N$ có phần thực âm.
:::

::: example ex:obsv-springs (Hai lò xo giống nhau và tổng của chúng)
Lấy trạng thái $x = (x_1, x_2, x_3, x_4)$ với $x_1'' = -x_1$, $x_3'' = -x_3$, $x_2 = x_1'$ và $x_4 = x_3'$, và đầu ra $y = x_1 + x_3$. Với $J = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$, ma trận $A$ có các khối $J$ và $J$ trên đường chéo của nó, và $C = \begin{bmatrix} 1 & 0 & 1 & 0 \end{bmatrix}$. Khi đó
$$ \mathcal{O}(C, A) = \begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ -1 & 0 & -1 & 0 \\ 0 & -1 & 0 & -1 \end{bmatrix} , $$
với hạng $2$. Hạt nhân $N$ của nó có cơ sở $v_1 = (1, 0, -1, 0)$ và $v_2 = (0, 1, 0, -1)$, các chuyển động ngược chiều nhau. Vì $A v_1 = -v_2$ và $A v_2 = v_1$,
$$ A_N = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix} , $$
với các trị riêng $\pm i$. Vectơ $z = v_1 + i v_2 = (1, i, -1, -i)$ thỏa $Az = iz$ và $Cz = 0$. Ma trận của @prop:obsv-hautus có hạng $3$ tại $\lambda = \pm i$, và cặp này không quan sát được. Phần thực của $\pm i$ bằng $0$, nên theo @thm:obsv-detectable cặp này cũng không phát hiện được.
:::

::: example ex:obsv-friction (Một cặp phát hiện được nhưng không quan sát được)
Bây giờ cho vật thứ hai có ma sát, $x_3'' = -x_3 - x_3'$, và cho cảm biến chỉ đo $y = x_1$. Khi đó $A$ có các khối $J$ và $\begin{bmatrix} 0 & 1 \\ -1 & -1 \end{bmatrix}$ trên đường chéo của nó, và $C = e_1^{\mathsf T}$. Các hàng $C$, $CA$, $CA^2$, $CA^3$ là $e_1^{\mathsf T}$, $e_2^{\mathsf T}$, $-e_1^{\mathsf T}$, $-e_2^{\mathsf T}$, nên hạng là $2$ và $N$ là bao tuyến tính của $e_3$ và $e_4$. Trên $N$, ma trận là $A_N = \begin{bmatrix} 0 & 1 \\ -1 & -1 \end{bmatrix}$, với đa thức đặc trưng $\lambda^2 + \lambda + 1$ và các trị riêng $(-1 \pm i\sqrt{3})/2$. Phần thực của chúng là $-1/2$, nên cặp này phát hiện được và không quan sát được. Cảm biến không bao giờ thấy vật thứ hai, nhưng vật đó tự dừng lại.
:::

::: check chk:obsv-detectability
1. Cho $A = \operatorname{diag}(-1, 2)$. Cặp $(C, A)$ có quan sát được không, và có phát hiện được không, với $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$ và với $C = \begin{bmatrix} 0 & 1 \end{bmatrix}$?
2. Với chiếc xe có $C = \begin{bmatrix} 0 & 1 \end{bmatrix}$ của @ex:obsv-speed-only, tính hạng của ma trận của @prop:obsv-hautus tại $\lambda = 0$. Cặp này có phát hiện được không?
3. Tìm một ma trận thực $A$ cỡ $2 \times 2$ và một hàng $C$ sao cho $A$ không có trị riêng thực nào và $(C, A)$ không quan sát được.
:::
