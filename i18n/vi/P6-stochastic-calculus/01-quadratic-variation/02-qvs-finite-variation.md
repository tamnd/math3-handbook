---
title: Các quá trình có biến phân hữu hạn
source: content/P6-stochastic-calculus/01-quadratic-variation/02-qvs-finite-variation.md
source_hash: "646c1c4c"
translator: agent
reviewed_by: ""
---

Trong chương này, cũng như trong cả cuốn sách, $(\Omega, \mathcal{F}, \mathbb{P})$ là một không gian xác suất với một bộ lọc $(\mathcal{F}_t)_{t \ge 0}$ thỏa mãn [[usual-conditions|các điều kiện thông thường]] (@def:ctm-usual-conditions). Thích nghi nghĩa là thích nghi với bộ lọc này. Một quá trình là liên tục khi mọi quỹ đạo của nó liên tục. Hai quá trình được coi là bằng nhau khi chúng không phân biệt được với nhau, và các đẳng thức giữa các biến ngẫu nhiên đúng hầu chắc chắn.

::: definition def:qvs-finite-variation (Quá trình có biến phân hữu hạn)
Một **quá trình có biến phân hữu hạn** là một quá trình thích nghi liên tục $A$ sao cho mọi quỹ đạo $s \mapsto A_s(\omega)$ có biến phân bị chặn trên $[0, t]$ với mọi $t$ (@def:bv-bounded-variation). Quá trình biến phân của nó là $V_t = V_0^t(A)$, biến phân toàn phần của quỹ đạo trên $[0, t]$ (@def:bv-variation).
:::

Quá trình biến phân là liên tục, vì quỹ đạo liên tục (@prop:bv-variation-continuous). Nó thích nghi, vì theo @prop:bv-mesh-limit, $V_t$ là giới hạn của các tổng $V(A, \pi_n)$ dọc theo các phân hoạch của $[0, t]$ thành $n$ đoạn bằng nhau, và mỗi tổng là $\mathcal{F}_t$-đo được. Theo phân tích Jordan (@thm:bv-jordan),
$$ A_t - A_0 = A^+_t - A^-_t , \qquad A^\pm_t = \tfrac12 \big( V_t \pm (A_t - A_0) \big) , $$ {#eq:qvs-jordan}
trong đó $A^+$ và $A^-$ là các quá trình tăng, thích nghi, liên tục, bằng $0$ tại thời điểm $0$, với $A^+ + A^- = V$. Một quá trình tăng, thích nghi, liên tục có biến phân hữu hạn, với $V_t = A_t - A_0$.

Chẳng hạn, $A_t = \int_0^t B_s \, ds$ có biến phân hữu hạn. Quỹ đạo của nó có đạo hàm liên tục $B_t$, nên biến phân của nó trên $[0, t]$ là $V_t = \int_0^t \lvert B_s \rvert \, ds$ theo @prop:bv-lipschitz. @fig:qvs-fv-path cho thấy cả hai.

::: figure fig:qvs-fv-path {fig=p6-qvs-fv-path width=0.95 panels=2}
(a) Một quỹ đạo Brown $B$ trên $[0, 1]$. (b) Quá trình $A_t = \int_0^t B_s \, ds$ (nét liền) và quá trình biến phân của nó $V_t = \int_0^t \lvert B_s \rvert \, ds$ (nét đứt). $A$ tăng ở chỗ $B > 0$ và giảm ở chỗ $B < 0$, còn $V$ luôn tăng với tốc độ $\lvert B_t \rvert$.
:::

Mỗi quỹ đạo của một quá trình tăng liên tục xác định một [[lebesgue-stieltjes-measure|độ đo Lebesgue-Stieltjes]] trên $[0, \infty)$ (N6, Chương 3), có khối lượng $A_t - A_s$ trên $(s, t]$ và không có nguyên tử. Theo @eq:qvs-jordan, một quỹ đạo có biến phân hữu hạn xác định một độ đo có dấu $dA = dA^+ - dA^-$ trên mỗi đoạn $[0, t]$.

::: proposition prop:qvs-stieltjes-pathwise (Tích phân theo từng quỹ đạo)
Cho $A$ là một quá trình có biến phân hữu hạn với quá trình biến phân $V$, và cho $H$ là một quá trình có các quỹ đạo là hàm Borel với $\int_0^t \lvert H_s \rvert \, dV_s < \infty$ với mọi $t$. Đặt
$$ (H \cdot A)_t = \int_0^t H_s \, dA_s = \int_0^t H_s \, dA^+_s - \int_0^t H_s \, dA^-_s , $$ {#eq:qvs-stieltjes}
theo từng quỹ đạo. Khi đó:

1. $\lvert (H \cdot A)_t \rvert \le \int_0^t \lvert H_s \rvert \, dV_s$;
2. mọi quỹ đạo của $H \cdot A$ liên tục và có biến phân bị chặn trên mỗi đoạn $[0, t]$, với $V_0^t(H \cdot A) \le \int_0^t \lvert H_s \rvert \, dV_s$;
3. nếu mọi quỹ đạo của $H$ liên tục, thì $(H \cdot A)_t$ là giới hạn của các tổng $\sum_k H_{\xi_k} (A_{t_k} - A_{t_{k-1}})$, với $\xi_k \in [t_{k-1}, t_k]$ tùy ý, dọc theo các phân hoạch của $[0, t]$ có đường kính dần tới $0$. Vậy nó là tích phân Riemann-Stieltjes của @def:bv-rs-integral.
:::

::: proof
Cố định $\omega$. Phần 1 đúng vì $\lvert \int H \, dA^+ - \int H \, dA^- \rvert \le \int \lvert H \rvert \, d(A^+ + A^-)$ và $A^+ + A^- = V$. Với phần 2, các độ đo $dA^\pm$ không có nguyên tử, nên $\int_0^s H \, dA^\pm \to \int_0^t H \, dA^\pm$ khi $s \to t$ theo định lý hội tụ bị trội. Dọc theo một phân hoạch của $[0, t]$, phần 1 trên mỗi đoạn cho $\sum_k \lvert (H \cdot A)_{t_k} - (H \cdot A)_{t_{k-1}} \rvert \le \sum_k \int_{t_{k-1}}^{t_k} \lvert H_s \rvert \, dV_s = \int_0^t \lvert H_s \rvert \, dV_s$. Với phần 3, tổng dọc theo $\pi$ với các điểm $\xi_k$ là $\int_0^t H^\pi \, dA$ với hàm bậc thang $H^\pi_s = H_{\xi_k}$ trên $(t_{k-1}, t_k]$. Quỹ đạo của $H$ liên tục đều trên $[0, t]$, nên $\sup_s \lvert H^\pi_s - H_s \rvert \to 0$ khi $\lvert \pi \rvert \to 0$, với mọi cách chọn các điểm $\xi_k$, và phần 1 cho $\lvert \int_0^t (H^\pi - H) \, dA \rvert \le V_t \sup_s \lvert H^\pi_s - H_s \rvert \to 0$.
:::

$H \cdot A$ có thích nghi không? Để trả lời, chỉ biết $H$ thích nghi là chưa đủ, vì $(H \cdot A)_t$ phụ thuộc cùng một lúc vào mọi giá trị $H_s$ với $s \le t$.

::: definition def:qvs-progressive (Quá trình đo được lũy tiến)
Một quá trình $H$ là một **quá trình đo được lũy tiến** nếu với mỗi $t$, ánh xạ $(s, \omega) \mapsto H_s(\omega)$ trên $[0, t] \times \Omega$ đo được đối với $\mathcal{B}([0, t]) \otimes \mathcal{F}_t$.
:::

Một quá trình đo được lũy tiến thì thích nghi, và các quỹ đạo của nó là hàm Borel, vì các lát cắt của một hàm đo được đối với một σ-đại số tích đều đo được.

::: proposition prop:qvs-continuous-progressive (Các quá trình liên tục đo được lũy tiến)
1. Một quá trình thích nghi liên tục đo được lũy tiến.
2. Cho $A$ là một quá trình có biến phân hữu hạn với quá trình biến phân $V$, và cho $H$ đo được lũy tiến với $\int_0^t \lvert H_s \rvert \, dV_s < \infty$ với mọi $t$. Khi đó $H \cdot A$ là một quá trình có biến phân hữu hạn.
:::

::: proof
Phần 1 là @exr:qvs-progressive. Với phần 2, @prop:qvs-stieltjes-pathwise cho tính liên tục và biến phân hữu hạn, nên chỉ còn phải chứng minh $(H \cdot A)_t$ là $\mathcal{F}_t$-đo được. Cố định $t$, và gọi $\mathcal{D}$ là họ các tập $D \in \mathcal{B}([0, t]) \otimes \mathcal{F}_t$ sao cho $\int_0^t \mathbf{1}_D(s, \cdot) \, dA^+_s$ là $\mathcal{F}_t$-đo được. Với $D = (a, b] \times F$ trong đó $F \in \mathcal{F}_t$, tích phân là $\mathbf{1}_F \, (A^+_b - A^+_a)$, và với $D = \{0\} \times F$ nó bằng $0$. Các tập này tạo thành một π-hệ sinh ra $\mathcal{B}([0, t]) \otimes \mathcal{F}_t$. Theo định lý hội tụ đơn điệu, $\mathcal{D}$ đóng với hợp tăng, và nó đóng với hiệu của hai tập lồng nhau, nên nó là một λ-hệ. Theo @thm:salg-pi-lambda, $\mathcal{D}$ là toàn bộ σ-đại số tích. Theo tính tuyến tính và định lý hội tụ đơn điệu, $\int_0^t H_s \, dA^+_s$ là $\mathcal{F}_t$-đo được với mọi $H \ge 0$ đo được, và điều này cũng đúng với $A^-$. Tách $H = H^+ - H^-$ ta được khẳng định.
:::

::: check chk:qvs-finite-variation
1. Trong các quá trình $t^2 + B_t$, $\max_{s \le t} B_s$ và $\int_0^t B_s^2 \, ds$, những quá trình nào có biến phân hữu hạn?
2. Với $A_t = \int_0^t B_s \, ds$, hãy tìm $\mathbb{E}[V_1]$.
:::
