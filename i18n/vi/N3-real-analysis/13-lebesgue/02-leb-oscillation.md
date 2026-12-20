---
title: Dao độ
source: content/N3-real-analysis/13-lebesgue/02-leb-oscillation.md
source_hash: "36d2d71f"
translator: agent
reviewed_by: ""
---

Tính liên tục tại một điểm nói rằng các giá trị của $f$ gần điểm đó ở gần nhau. Dao độ đo xem chúng cách xa nhau bao nhiêu. Nó biến câu hỏi có hay không về tính liên tục thành một con số, và các tập mà tại đó con số này lớn là các tập đóng.

## Dao độ tại một điểm

N1 đã dùng khoảng cách $M - m = \sup \{ |f(y) - f(z)| : y, z \in J \}$ giữa cận trên đúng và cận dưới đúng của một hàm bị chặn trên một khoảng $J$ (@lem:ri-oscillation). Ta gọi nó là dao độ của $f$ trên $J$, và viết $\operatorname{osc}(f, J)$. Một khoảng ngắn hơn cho giá trị nhỏ hơn hoặc bằng.

::: definition def:leb-oscillation (Dao độ)
Cho $f$ bị chặn trên $[a, b]$, và cho $x \in [a, b]$. Với $\delta > 0$, đặt $J_\delta = [a, b] \cap (x - \delta, x + \delta)$. **Dao độ** của $f$ tại $x$ là
$$ \omega_f(x) = \lim_{\delta \to 0^+} \operatorname{osc}(f, J_\delta) = \inf_{\delta > 0} \operatorname{osc}(f, J_\delta) . $$ {#eq:leb-oscillation}
:::

::: lean def:leb-oscillation
:::

Giới hạn tồn tại vì $\operatorname{osc}(f, J_\delta)$ giảm khi $\delta$ giảm và không nhỏ hơn $0$.

::: proposition prop:leb-oscillation-continuity (Dao độ và tính liên tục)
Một hàm bị chặn $f$ trên $[a, b]$ liên tục tại $x$ khi và chỉ khi $\omega_f(x) = 0$.
:::

::: proof
Cho $f$ liên tục tại $x$, và cho $\varepsilon > 0$. Có $\delta > 0$ sao cho $|f(y) - f(x)| < \varepsilon$ với $y \in J_\delta$. Khi đó $|f(y) - f(z)| < 2 \varepsilon$ với $y, z \in J_\delta$, nên $\omega_f(x) \le 2 \varepsilon$. Ngược lại, nếu $\omega_f(x) = 0$ và $\varepsilon > 0$, có $\delta$ sao cho $\operatorname{osc}(f, J_\delta) < \varepsilon$. Vì $x \in J_\delta$, điều này cho $|f(y) - f(x)| < \varepsilon$ với mọi $y \in J_\delta$.
:::

::: lean prop:leb-oscillation-continuity
:::

::: example ex:leb-oscillations (Các dao độ)
1. Cho $f$ có một bước nhảy tại $x$: các giới hạn một phía $f(x^-)$ và $f(x^+)$ tồn tại và khác nhau, và $f(x)$ nằm giữa chúng. Khi đó $\omega_f(x) = |f(x^+) - f(x^-)|$, độ lớn của bước nhảy.
2. Cho $f(x) = \sin(1/x)$ với $x \ne 0$ và $f(0) = 0$. Mỗi khoảng quanh $0$ chứa những điểm mà $f = 1$ và những điểm mà $f = -1$. Vậy $\omega_f(0) = 2$.
3. Hàm Thomae $T$ có $\omega_T(x) = T(x)$ tại mọi điểm: giới hạn của $T$ tại mỗi điểm bằng $0$ (@prop:cont-thomae), nên các giá trị gần $x$ khác $T(x)$ đều nằm gần $0$.
4. Hàm Dirichlet có dao độ $1$ tại mọi điểm.
:::

@fig:leb-oscillation minh họa hai trường hợp đầu.

::: figure fig:leb-oscillation {fig=n3-leb-oscillation width=0.9}
(a) Một hàm số có bước nhảy độ lớn $1$ tại $x = 1$. Trên mỗi khoảng $J_\delta$ quanh $1$, các giá trị lấp đầy một dải có chiều cao gần $1$, nên dao độ tại $1$ bằng $1$. (b) Hàm $\sin(1/x)$ với giá trị $0$ tại $0$. Mỗi khoảng quanh $0$ chứa các giá trị $1$ và $-1$, nên dao độ tại $0$ bằng $2$.
:::

## Các tập có dao độ lớn

::: proposition prop:leb-oscillation-closed (Dao độ lớn là một điều kiện đóng)
Cho $f$ bị chặn trên $[a, b]$ và cho $\varepsilon > 0$. Tập $D_\varepsilon = \{ x \in [a, b] : \omega_f(x) \ge \varepsilon \}$ là tập đóng. Tập $D$ các điểm mà $f$ không liên tục là hợp của các tập $D_{1/n}$ với $n \ge 1$.
:::

::: proof
Ta chứng minh rằng phần bù của $D_\varepsilon$ trong $[a, b]$ là mở trong $[a, b]$. Cho $\omega_f(x) < \varepsilon$, và chọn $\delta > 0$ với $\operatorname{osc}(f, J_\delta) < \varepsilon$. Cho $x' \in [a, b]$ với $|x' - x| < \delta / 2$. Khoảng bán kính $\delta/2$ quanh $x'$ nằm trong khoảng bán kính $\delta$ quanh $x$. Vậy $\omega_{f}(x') \le \operatorname{osc}(f, J_\delta) < \varepsilon$, và $x' \notin D_\varepsilon$. Do đó $D_\varepsilon$ đóng trong $[a, b]$, và vì vậy đóng trong $\mathbb{R}$. Theo @prop:leb-oscillation-continuity, $x \in D$ đúng khi $\omega_f(x) > 0$, tức là khi $\omega_f(x) \ge 1/n$ với một $n$ nào đó.
:::

Vậy tập các điểm gián đoạn của một hàm bị chặn là một tập $F_\sigma$ (@def:baire-f-sigma). Điều này khớp với @thm:baire-continuity-points, định lý chỉ ra rằng các điểm liên tục tạo thành một tập $G_\delta$. Các tập $D_\varepsilon$ đóng và bị chặn, nên compact. Tiêu chuẩn Lebesgue dùng tính compact này.

::: check chk:leb-oscillation
1. Tìm $\omega_f(0)$ với $f(x) = \lfloor x \rfloor$ trên $[-1, 1]$, và với $f(x) = x \sin(1/x)$ có $f(0) = 0$.
2. Cho $f$ là hàm chỉ tiêu của $[0, \frac12]$ trên $[0, 1]$. Tìm các tập $D_\varepsilon$ với $0 < \varepsilon \le 1$.
3. Với hàm Thomae trên $[0, 1]$, mô tả $D_{1/3}$.
:::
