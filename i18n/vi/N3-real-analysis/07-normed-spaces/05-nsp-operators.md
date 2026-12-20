---
title: Ánh xạ tuyến tính bị chặn
source: content/N3-real-analysis/07-normed-spaces/05-nsp-operators.md
source_hash: "948b32d2"
translator: agent
reviewed_by: ""
---

Các ánh xạ tôn trọng cấu trúc của một không gian vectơ là các ánh xạ tuyến tính. Một ánh xạ $T \colon V \to W$ giữa các không gian vectơ là một [ánh xạ tuyến tính]{.idx} khi $T(x + y) = Tx + Ty$ và $T(cx) = c \, Tx$ với mọi $x, y \in V$ và $c \in \mathbb{R}$. Khi đó $T0 = 0$. Trên $\mathbb{R}^n$, các ánh xạ tuyến tính là các ma trận. Trên các không gian hàm, chúng bao gồm tích phân, đạo hàm và phép lấy giá trị tại một điểm. Với một ánh xạ tuyến tính giữa các không gian định chuẩn, tính liên tục có một dạng đơn giản.

::: definition def:nsp-bounded-operator (Ánh xạ tuyến tính bị chặn)
Cho $V$ và $W$ là các không gian định chuẩn. Một ánh xạ tuyến tính $T \colon V \to W$ là một **ánh xạ tuyến tính bị chặn** khi có một hằng số $M$ với
$$ \lVert Tx \rVert \le M \lVert x \rVert \quad \text{với mọi } x \in V . $$
:::

::: lean def:nsp-bounded-operator
:::

Từ “bị chặn” nói về hình cầu đơn vị. Một ánh xạ tuyến tính bị chặn gửi hình cầu đơn vị vào hình cầu bán kính $M$, nhưng nó không phải là một hàm bị chặn trên $V$ trừ khi $T = 0$, vì $\lVert T(cx) \rVert = |c| \, \lVert Tx \rVert$.

::: definition def:nsp-operator-norm (Chuẩn toán tử)
Cho $V$ và $W$ là các không gian định chuẩn. Các ánh xạ tuyến tính bị chặn $V \to W$ tạo thành **không gian các ánh xạ tuyến tính bị chặn** $L(V, W)$, và $L(V) = L(V, V)$. **Chuẩn toán tử** của $T \in L(V, W)$ là
$$ \lVert T \rVert = \sup \{ \lVert Tx \rVert : x \in V, \ \lVert x \rVert \le 1 \} . $$
:::

::: lean def:nsp-operator-norm
:::

Với $x \ne 0$, vectơ $x/\lVert x \rVert$ có chuẩn $1$, nên $\lVert Tx \rVert \le \lVert T \rVert \, \lVert x \rVert$. Mỗi hằng số $M$ của @def:nsp-bounded-operator đều không nhỏ hơn $\lVert T \rVert$. Vậy $\lVert T \rVert$ là hằng số nhỏ nhất như vậy.

::: theorem thm:nsp-bounded-continuous (Bị chặn là liên tục)
Cho $V$ và $W$ là các không gian định chuẩn.

1. Với một ánh xạ tuyến tính $T \colon V \to W$, các điều sau là tương đương: $T$ liên tục tại $0$; $T$ liên tục; $T$ là một ánh xạ Lipschitz; $T$ bị chặn.
2. Không gian $L(V, W)$ là một không gian vectơ, chuẩn toán tử là một chuẩn trên nó, và $\lVert ST \rVert \le \lVert S \rVert \, \lVert T \rVert$ với $T \in L(U, V)$ và $S \in L(V, W)$.
3. Nếu $W$ là một không gian Banach thì $L(V, W)$ cũng vậy.
:::

::: proof
Với phần 1, một $T$ bị chặn thỏa mãn $\lVert Tx - Ty \rVert = \lVert T(x - y) \rVert \le M \lVert x - y \rVert$, nên nó là một ánh xạ Lipschitz. Một ánh xạ Lipschitz thì liên tục, và một ánh xạ liên tục thì liên tục tại $0$. Cho $T$ liên tục tại $0$. Có một $\delta > 0$ với $\lVert Tz \rVert < 1$ khi $\lVert z \rVert < \delta$. Với $x \ne 0$, vectơ $z = \delta x/(2 \lVert x \rVert)$ có chuẩn $\delta/2$, nên
$$ \lVert Tx \rVert = \frac{2 \lVert x \rVert}{\delta} \lVert Tz \rVert \le \frac{2}{\delta} \lVert x \rVert , $$
và $T$ bị chặn với $M = 2/\delta$.

Với phần 2, tổng và bội của các ánh xạ tuyến tính là tuyến tính, và $\lVert (S + T)x \rVert \le \lVert Sx \rVert + \lVert Tx \rVert$ và $\lVert (cT)x \rVert = |c| \, \lVert Tx \rVert$. Lấy sup trên $\lVert x \rVert \le 1$. Ta được $\lVert S + T \rVert \le \lVert S \rVert + \lVert T \rVert$ và $\lVert cT \rVert = |c| \, \lVert T \rVert$. Nếu $\lVert T \rVert = 0$ thì $Tx = 0$ với mọi $x$. Cuối cùng, $\lVert STx \rVert \le \lVert S \rVert \, \lVert Tx \rVert \le \lVert S \rVert \, \lVert T \rVert \, \lVert x \rVert$.

Với phần 3, cho $(T_n)$ là một dãy Cauchy trong $L(V, W)$. Với mỗi $x$, $\lVert T_n x - T_m x \rVert \le \lVert T_n - T_m \rVert \, \lVert x \rVert$, nên $(T_n x)$ là một dãy Cauchy của $W$ có giới hạn $Tx$. Ánh xạ $T$ là tuyến tính, vì $T_n(x + y) = T_n x + T_n y$ và $T_n(cx) = c T_n x$, và các phép toán liên tục theo @prop:nsp-operations. Cho $\varepsilon > 0$, và lấy $N$ với $\lVert T_n - T_m \rVert < \varepsilon$ khi $m, n \ge N$. Với $\lVert x \rVert \le 1$ và $m, n \ge N$, điều này cho $\lVert T_n x - T_m x \rVert < \varepsilon$. Cho $m \to \infty$: khi đó $\lVert T_n x - Tx \rVert \le \varepsilon$. Vậy $T_n - T$ bị chặn, $T = T_n - (T_n - T)$ bị chặn, và $\lVert T_n - T \rVert \le \varepsilon$ với $n \ge N$.
:::

::: lean thm:nsp-bounded-continuous
:::

Chứng minh phần 3 chính là chứng minh của @prop:nsp-uniformly-cauchy: hội tụ trong $L(V, W)$ là hội tụ đều trên hình cầu đơn vị của $V$.

::: example ex:nsp-operators (Các ánh xạ tuyến tính bị chặn)
1. Một ma trận $A = (a_{ij})$ có $m$ hàng và $n$ cột cho một ánh xạ tuyến tính $\mathbb{R}^n \to \mathbb{R}^m$. Với chuẩn $\lVert \cdot \rVert_\infty$ ở cả hai phía, $|(Ax)_i| \le \sum_j |a_{ij}| \, \lVert x \rVert_\infty$. Vậy $\lVert A \rVert$ không vượt quá tổng hàng lớn nhất $\max_i \sum_j |a_{ij}|$. Với một hàng $i$ có tổng lớn nhất, vectơ với $x_j = \pm 1$ cùng dấu với $a_{ij}$ cho dấu bằng, nên $\lVert A \rVert$ là tổng hàng lớn nhất.
2. Cho $K$ là một không gian mêtric compact và $a \in K$. Phép lấy giá trị $f \mapsto f(a)$ là một ánh xạ tuyến tính $C(K) \to \mathbb{R}$ với $|f(a)| \le \lVert f \rVert_\infty$, và hằng số $1$ cho dấu bằng. Vậy chuẩn của nó bằng $1$.
3. Tích phân $f \mapsto \int_a^b f$ là một ánh xạ tuyến tính $C[a, b] \to \mathbb{R}$ có chuẩn $b - a$, theo @prop:nsp-integral-limit và hàm hằng $1$.
4. Phép dịch trái $(x_1, x_2, x_3, \dots) \mapsto (x_2, x_3, \dots)$ là một ánh xạ tuyến tính có chuẩn $1$ trên $\ell^1$, $\ell^2$ và $\ell^\infty$. Phép dịch phải $(x_1, x_2, \dots) \mapsto (0, x_1, x_2, \dots)$ giữ nguyên chuẩn của mỗi dãy.
:::

## Toán tử tích phân

Cho $k$ là một hàm liên tục trên hình vuông $[a, b]^2$. Với $f \in C[a, b]$, đặt
$$ (Tf)(x) = \int_a^b k(x, y) f(y) \, dy . $$
Hình vuông là compact theo @thm:cpt-heine-borel, nên $k$ liên tục đều theo @thm:mcont-heine-cantor. Cho $\varepsilon > 0$, và lấy $\delta$ với $|k(x, y) - k(x', y)| < \varepsilon$ khi $|x - x'| < \delta$. Khi đó $|Tf(x) - Tf(x')| \le (b - a) \varepsilon \lVert f \rVert_\infty$, nên $Tf$ liên tục. Ánh xạ $T \colon C[a, b] \to C[a, b]$ là tuyến tính, và
$$ |Tf(x)| \le \int_a^b |k(x, y)| \, |f(y)| \, dy \le \Big( \int_a^b |k(x, y)| \, dy \Big) \lVert f \rVert_\infty . $$
Vậy $T$ là một ánh xạ tuyến tính bị chặn với $\lVert T \rVert \le \max_x \int_a^b |k(x, y)| \, dy$. @exr:nsp-integral-operator-norm chỉ ra rằng cận này chính là chuẩn. Với $k(x, y) = xy$ trên $[0, 1]^2$, cận bằng $\max_x x/2 = \tfrac12$, và $f = 1$ cho $Tf(x) = x/2$ có chuẩn $\tfrac12$.

## Đạo hàm không bị chặn

Đạo hàm $D f = f'$ là một ánh xạ tuyến tính từ $C^1[0, \pi]$ vào $C[0, \pi]$. Tính bị chặn của nó phụ thuộc vào chuẩn của $C^1[0, \pi]$. Với chuẩn sup, các hàm $f_n(x) = \sin(nx)$ có $\lVert f_n \rVert_\infty = 1$ và $\lVert D f_n \rVert_\infty = n$, như trong @fig:nsp-unbounded-derivative. Không có hằng số $M$ nào cho $\lVert f' \rVert_\infty \le M \lVert f \rVert_\infty$ với mọi $f$, nên $D$ không bị chặn, và theo @thm:nsp-bounded-continuous nó không liên tục. Thật vậy, $\sin(nx)/n \to 0$, trong khi các đạo hàm $\cos(nx)$ không dần tới $0$.

::: figure fig:nsp-unbounded-derivative {fig=n3-nsp-unbounded-derivative width=0.75}
Các hàm $\sin 2x$ và $\sin 6x$ trên $[0, \pi]$ có chuẩn sup bằng $1$. Đạo hàm của chúng có chuẩn sup bằng $2$ và $6$, là hệ số góc của các tiếp tuyến ngắn tại $0$. Một sóng nhanh có chiều cao nhỏ thì gần $0$ theo chuẩn sup, còn đạo hàm của nó thì không.
:::

Với chuẩn $\lVert f \rVert_{C^1} = \lVert f \rVert_\infty + \lVert f' \rVert_\infty$, cùng ánh xạ đó thỏa mãn $\lVert Df \rVert_\infty \le \lVert f \rVert_{C^1}$, nên nó bị chặn, với chuẩn $1$. Việc chọn chuẩn trên miền xác định quyết định câu trả lời. @sec:nsp-finite-dim chỉ ra rằng câu hỏi này không xuất hiện trong không gian hữu hạn chiều: ở đó mỗi ánh xạ tuyến tính đều bị chặn.

## Chuỗi toán tử

Cho $V$ là một không gian Banach. Không gian $L(V) = L(V, V)$ là một không gian Banach theo @thm:nsp-bounded-continuous, và nó có một phép nhân, phép hợp $ST$. Theo phần 2 của định lý, $\lVert T^k \rVert \le \lVert T \rVert^k$. Vậy @thm:nsp-absolute-series cho tổng của các chuỗi toán tử. Với mỗi $T \in L(V)$,
$$ \sum_{k = 0}^\infty \Big\lVert \frac{T^k}{k!} \Big\rVert \le \sum_{k = 0}^\infty \frac{\lVert T \rVert^k}{k!} = e^{\lVert T \rVert} , $$
nên chuỗi $\sum_k T^k/k!$ hội tụ trong $L(V)$. Tổng của nó là hàm mũ $e^T$ của $T$. Với một ma trận vuông $A$, ánh xạ $t \mapsto e^{tA} x_0$ là nghiệm của phương trình vi phân tuyến tính $x' = Ax$ với $x(0) = x_0$, và N4 phát triển điều này.

Tương tự, chuỗi hình học $\sum_k T^k$ hội tụ trong $L(V)$ khi $\lVert T \rVert < 1$. Chương 8 chỉ ra rằng tổng của nó là nghịch đảo của $I - T$, trong đó $I$ là ánh xạ đồng nhất, và dùng nó để giải các phương trình tích phân dạng
$$ f(x) - \lambda \int_a^b k(x, y) f(y) \, dy = g(x) . $$

::: check chk:nsp-operators
1. Tìm chuẩn của ma trận có các hàng $(1, -2)$ và $(3, 1)$, xem như một ánh xạ của $\mathbb{R}^2$ với $\lVert \cdot \rVert_\infty$.
2. Ánh xạ $f \mapsto f'(0)$ có bị chặn trên $C^1[0, 1]$ với chuẩn sup không? Với $\lVert \cdot \rVert_{C^1}$ thì sao?
3. Cho $T$ là toán tử tích phân với $k(x, y) = xy$ trên $[0, 1]^2$. Tìm $T^k 1$ với $k \ge 1$. Chỉ ra rằng $\sum_k T^k$ hội tụ trong $L(C[0, 1])$.
:::
