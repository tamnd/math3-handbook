---
title: "Giữa $H^1$ và $L^2$"
source: content/N13-harmonic-analysis/08-hardy-spaces/08-hhs-interpolation.md
source_hash: "ad43e298"
translator: agent
reviewed_by: ""
---

Cho một toán tử tuyến tính bị chặn trên $L^2$ và bị chặn từ $H^1$ vào $L^1$. Nó có bị chặn trên $L^p$ với $1 < p < 2$ không? Các định lý của Chương 2 không nói điều này, vì chúng cần một cận đúng cho mọi hàm của $L^1$.

::: theorem thm:hhs-interpolation (Nội suy giữa $H^1$ và $L^2$) {lean="none: new; Mathlib has no Hardy spaces of functions on the space"}
Cho $T$ là một toán tử tuyến tính trên $L^2(\mathbb{R}^n)$ với $\lVert Tf \rVert_2 \le A_2 \lVert f \rVert_2$ cho $f \in L^2$ và $\lVert Tf \rVert_1 \le A_1 \lVert f \rVert_{H^1}$ cho $f \in L^2 \cap H^1$, trong đó $A_1, A_2 > 0$. Khi đó với $1 < p < 2$
$$ \lVert Tf \rVert_p \le C \, A_1^{2/p - 1} \, A_2^{2 - 2/p} \, \lVert f \rVert_p \qquad (f \in L^2 \cap L^p) $$ {#eq:hhs-interpolation}
với $C$ chỉ phụ thuộc vào $n$ và $p$. Vậy $T$ có đúng một mở rộng liên tục lên $L^p(\mathbb{R}^n)$.
:::

Như trong Chương 4, ở mỗi độ cao $\alpha$ ta cắt $f$ thành một phần $g$ và một phần $b$ có các trung bình $0$, nhưng bây giờ ta chặn chuẩn của $b$ trong $H^1$. Các mảnh của $b$ là bội của các nguyên tử $L^q$ với $q > 1$ nếu ta chọn các hình lập phương dựa vào các trung bình của $|f|^q$.

::: proof
Cho $q = \frac{1 + p}{2}$, nên $1 < q < p$, và cho $Nf = (M_d (|f|^q))^{1/q}$ với hàm cực đại nhị phân $M_d$. Vì $|f|^q \in L^{p/q}$, @eq:hmx-dyadic-lp cho $\lVert Nf \rVert_p \le C \lVert f \rVert_p$. Cho $\beta > 0$; ta sẽ chọn nó ở cuối.

*Các phần ở độ cao $\alpha$.* Cho $Q_1, Q_2, \dots$ là các hình lập phương nhị phân tối đại mà trên đó trung bình của $|f|^q$ lớn hơn $(\beta \alpha)^q$. Trung bình trên $Q$ không quá $|Q|^{-q/p} \lVert f \rVert_p^q$ theo bất đẳng thức Hölder, nên cạnh của các hình lập phương như vậy bị chặn và các hình lập phương tối đại tồn tại. Chúng rời nhau và có hợp là $\{Nf > \beta \alpha\}$. Trung bình trên cha của $Q_k$ không quá $(\beta \alpha)^q$, nên trung bình trên $Q_k$ không quá $2^n (\beta \alpha)^q$. Cho $b_k = (f - f_{Q_k}) \, 1_{Q_k}$, $b = \sum_k b_k$ và $g = f - b$. Khi đó $\int b_k = 0$ và $\big( \frac{1}{|Q_k|} \int |b_k|^q \big)^{1/q} \le 2 \cdot 2^{n/q} \beta \alpha$. Vậy $b_k$ là $2^{n+1} \beta \alpha |Q_k|$ nhân với một nguyên tử $L^q$ trên $Q_k$, và theo @prop:hhs-l2-atoms
$$ \lVert b \rVert_{H^1} \le C \beta \alpha \sum_k |Q_k| = C \beta \alpha \, |\{Nf > \beta \alpha\}| . $$ {#eq:hhs-bad-norm}
Ta cũng có $\lVert b \rVert_2 \le 2 \lVert f \rVert_2$, nên $b$ và $g$ thuộc $L^2$. Trên $\{Nf > \beta \alpha\}$ ta có $|g| \le 2^n \beta \alpha$, và ở những nơi khác $g = f$ và $|f| \le Nf \le \beta \alpha$ hầu khắp nơi.

*Tổng trên mọi độ cao.* Vì $\{|Tf| > \alpha\}$ được chứa trong $\{|Tg| > \frac\alpha2\} \cup \{|Tb| > \frac\alpha2\}$, bất đẳng thức Markov và hai giả thiết cho
$$ |\{|Tf| > \alpha\}| \le \frac{4 A_2^2}{\alpha^2} \int_{\{Nf \le \beta \alpha\}} |f|^2 \, dx + C \big( A_2^2 \beta^2 + A_1 \beta \big) \, |\{Nf > \beta \alpha\}| . $$
Ta nhân với $p \alpha^{p-1}$ và lấy tích phân theo $\alpha$ (@eq:hmx-layer-cake). Trong số hạng thứ nhất, định lý Tonelli cho tích phân trên $\alpha \ge Nf / \beta$, và tích phân này hội tụ vì $p < 2$:
$$ \int |f|^2 \int_{Nf / \beta}^\infty p \alpha^{p-3} \, d\alpha \, dx = \frac{p}{2 - p} \, \beta^{2-p} \int |f|^2 (Nf)^{p-2} \, dx \le \frac{p}{2 - p} \, \beta^{2-p} \, \lVert Nf \rVert_p^p . $$
Tích phân của $p \alpha^{p-1} |\{Nf > \beta \alpha\}|$ là $\beta^{-p} \lVert Nf \rVert_p^p$. Gộp lại, $\lVert Tf \rVert_p^p \le C (A_2^2 \, \beta^{2-p} + A_1 \, \beta^{1-p}) \lVert f \rVert_p^p$. Với $\beta = A_1 / A_2^2$, cả hai số hạng là $A_1^{2-p} A_2^{2p-2}$. Lấy căn bậc $p$.
:::

Trong @fig:hhs-chart, $H^1$ thay cho $L^1$, cũng như BMO thay cho $L^\infty$ trong @thm:hbm-interpolation.

::: figure fig:hhs-chart {fig=n13-hhs-chart width=0.95}
Các không gian trên một trục ghi $\frac1p$: BMO tại $0$, $L^p$ với $0 < \frac1p < 1$, $H^1$ tại $1$, và $H^p$ với $p < 1$ ở bên phải. Các số ở đó đếm các mômen phải bằng $0$ đối với các nguyên tử của chúng nếu $n = 1$.
:::

## Các số mũ nhỏ hơn 1

Với $0 < p < 1$ người ta định nghĩa $H^p(\mathbb{R}^n)$ bằng các phân bố. Nó gồm các $f \in \mathcal{S}'(\mathbb{R}^n)$ có $M_\Phi f \in L^p$, với một hàm Schwartz $\Phi$ có $\int \Phi = 1$. Mọi $\Phi$ cho cùng một không gian [@feffermanstein1972]. Một nguyên tử $H^p$ trên $Q$ bằng $0$ ở ngoài $Q$ và thỏa mãn
$$ |a| \le |Q|^{-1/p} , \qquad \int x^\gamma \, a(x) \, dx = 0 \quad \text{với } |\gamma| \le n \Big( \frac1p - 1 \Big) . $$ {#eq:hhs-p-atoms}
Mỗi $f \in H^p$ là một tổng $\sum_j c_j a_j$ của các nguyên tử theo nghĩa phân bố, và cận dưới đúng của $\big( \sum_j |c_j|^p \big)^{1/p}$ tương đương với $\lVert M_\Phi f \rVert_p$ [@coifman1974; @latter1978].

Nếu các mômen của $a$ tới cấp $m$ bằng $0$, công thức Taylor cho $M_\Phi a(x) \le C |x|^{-n-m-1}$ với $|x|$ lớn, và cận này thuộc $L^p$ ở vô cực nếu $m + 1 > n(\frac1p - 1)$.

::: check chk:hhs-interpolation
1. Vì sao chứng minh dùng $|f|^q$ với $q > 1$ mà không dùng $|f|$?
2. Bao nhiêu mômen của một nguyên tử $H^{1/2}$ trên đường thẳng bằng $0$? Còn với một nguyên tử $H^{1/2}$ trên mặt phẳng thì sao?
3. Với $T = I$, @eq:hhs-interpolation cho cận nào?
:::
