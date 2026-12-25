---
title: Hạng của một ánh xạ trơn
source: content/G4-manifolds/03-submersions-immersions/01-sie-rank.md
source_hash: "07c7ce62"
translator: agent
reviewed_by: ""
---

Vi phân $dF_p$ của một ánh xạ trơn là một ánh xạ tuyến tính giữa các không gian tiếp xúc. Hạng của nó, tức số chiều của ảnh của nó, là con số đầu tiên cần biết về $F$ gần $p$. Mục này định nghĩa hạng, tính nó trong các ví dụ, và đặt tên cho các ánh xạ có hạng lớn nhất có thể.

## Hạng, phép dìm và phép ngập

::: definition def:sie-rank (Hạng của một ánh xạ trơn)
Cho $F \colon M \to N$ là một ánh xạ trơn giữa các đa tạp, và cho $p \in M$. **Hạng của ánh xạ trơn** $F$ tại $p$ là [[rank-of-map|hạng]] của ánh xạ tuyến tính $dF_p \colon T_pM \to T_{F(p)}N$, ký hiệu là $\operatorname{rank}_p F$. Ánh xạ $F$ có **hạng không đổi** $r$ khi $\operatorname{rank}_p F = r$ tại mọi điểm $p$ của $M$.
:::

::: lean def:sie-rank
:::

Theo @prop:tgt-jacobian, ma trận của $dF_p$ trong các vectơ tiếp xúc tọa độ là ma trận Jacobi của một biểu diễn địa phương $\hat{F} = \psi \circ F \circ \varphi^{-1}$ tại $\varphi(p)$. Vậy $\operatorname{rank}_p F$ là hạng của ma trận này, và ta tính nó trong một cặp bản đồ bất kỳ. Một cặp bản đồ khác nhân ma trận này ở cả hai phía với các ma trận Jacobi khả nghịch của các ánh xạ chuyển, và điều đó không làm thay đổi hạng của nó.

Cho $M$ có số chiều $m$ và $N$ có số chiều $n$. Vì $dF_p$ đi từ một không gian có số chiều $m$ vào một không gian có số chiều $n$, hạng của nó không vượt quá $\min(m, n)$. Hai trường hợp hạng lớn nhất có tên riêng.

::: definition def:sie-immersion (Phép dìm)
Một ánh xạ trơn $F \colon M \to N$ là một **phép dìm** khi $dF_p$ là đơn ánh tại mọi điểm $p \in M$, tức là $\operatorname{rank}_p F = \dim M$ với mọi $p$.
:::

::: lean def:sie-immersion
:::

::: definition def:sie-submersion (Phép ngập)
Một ánh xạ trơn $F \colon M \to N$ là một **phép ngập** khi $dF_p$ là toàn ánh tại mọi điểm $p \in M$, tức là $\operatorname{rank}_p F = \dim N$ với mọi $p$.
:::

::: lean def:sie-submersion
:::

Ta cũng nói $F$ là một phép dìm tại $p$, hoặc một phép ngập tại $p$, khi điều kiện đúng tại riêng điểm $p$. Một phép dìm đòi hỏi $m \le n$ và một phép ngập đòi hỏi $m \ge n$. Một ánh xạ vừa là phép dìm vừa là phép ngập là một vi phôi địa phương, theo định lý hàm ngược (@thm:tgt-inverse-function).

Sau đây là các ví dụ chuẩn.

- Phép bao hàm $\mathbb{R}^m \to \mathbb{R}^n$, $\mathbf{x} \mapsto (\mathbf{x}, \mathbf{0})$, với $m \le n$, là một phép dìm. Ma trận Jacobi của nó là $I_m$ đặt trên một khối không.
- Phép chiếu $\mathbb{R}^m \to \mathbb{R}^n$, $(x^1, \dots, x^m) \mapsto (x^1, \dots, x^n)$, với $m \ge n$, là một phép ngập. Ma trận Jacobi của nó là $I_n$ đặt cạnh một khối không.
- Phép bao hàm $\iota \colon S^n \to \mathbb{R}^{n+1}$ là một phép dìm: theo @prop:tgt-level-set, $d\iota_p$ là một đẳng cấu từ $T_pS^n$ lên mặt phẳng $p^\perp$.
- Phép chiếu $M \times N \to M$ của một tích là một phép ngập. Trong các bản đồ tích, nó là phép chiếu từ $\mathbb{R}^{m+n}$ lên $\mathbb{R}^m$.
- Ánh xạ thương $S^2 \to \mathbb{R}P^2$ là một vi phôi địa phương (@prop:tgt-double-cover), nên nó vừa là phép dìm vừa là phép ngập.
- Đường cong $c(t) = (t^2, t^3)$ trong $\mathbb{R}^2$ là trơn, nhưng $c'(0) = (0, 0)$. Vậy nó không phải là phép dìm tại $0$, và ảnh của nó có một điểm lùi tại đó.

Một đường cong trơn $\gamma \colon J \to M$ trên một khoảng mở là một phép dìm khi và chỉ khi vận tốc $\gamma'(t)$ của nó không bao giờ triệt tiêu, vì $d\gamma_t$ biến $d/dt$ thành $\gamma'(t)$ (@def:tgt-velocity). Một hàm trơn $f \colon M \to \mathbb{R}$ là một phép ngập tại $p$ khi và chỉ khi $df_p \ne 0$.

## Độ cao trên một mặt xuyến

::: example ex:sie-torus-height (Hàm độ cao của một mặt xuyến dựng đứng)
Dựng mặt xuyến @eq:smf-torus với các bán kính $a = 2$ và $b = 1$ đứng trên vành của nó. Ta đổi chỗ hai tọa độ $y$ và $z$, một đẳng cấu tuyến tính của $\mathbb{R}^3$, nên mặt xuyến $T$ là ảnh của
$$ X(u, v) = \big( (2 + \cos v)\cos u, \ \sin v, \ (2 + \cos v)\sin u \big) , $$ {#eq:sie-upright-torus}
và trục của nó là trục $y$. Theo @ex:smf-torus, các thu hẹp của $X$ trên các hình vuông mở cạnh $2\pi$ là nghịch đảo của các bản đồ, tức là các bản đồ góc. Độ cao $h(x, y, z) = z$ thu hẹp lên $T$ có biểu diễn địa phương trong một bản đồ góc là
$$ \hat{h}(u, v) = (2 + \cos v) \sin u , \qquad \nabla \hat{h} = \big( (2 + \cos v)\cos u, \ -\sin v \sin u \big) . $$
Vì $2 + \cos v \ge 1$, thành phần thứ nhất chỉ triệt tiêu khi $\cos u = 0$, nên $\sin u = \pm 1$. Khi đó thành phần thứ hai chỉ triệt tiêu khi $\sin v = 0$. Vậy $dh_p = 0$ tại bốn điểm $(u, v) = (\pi/2, 0)$, $(\pi/2, \pi)$, $(-\pi/2, \pi)$ và $(-\pi/2, 0)$, với các độ cao $3$, $1$, $-1$ và $-3$. Tại mọi điểm khác $\operatorname{rank}_p h = 1$, và $h$ là một phép ngập tại đó.
:::

Bốn điểm này là đỉnh và đáy của mặt xuyến, cùng đỉnh và đáy của lỗ của nó, như trong @fig:sie-torus-height. Một đường mức $h = c$ nằm giữa hai trong các độ cao này là một hoặc hai đường tròn, và nó đổi hình dạng khi $c$ đi qua $\pm 1$ hoặc $\pm 3$. Tại các độ cao $\pm 1$, nó là một hình số tám, tự cắt tại điểm mà hạng giảm. Theo @thm:sie-regular-level-set, một đường mức chỉ có thể tự cắt tại một điểm mà hạng giảm.

::: figure fig:sie-torus-height {fig=g4-sie-torus-height width=1.0}
Độ cao trên mặt xuyến dựng đứng @eq:sie-upright-torus. (a) Mặt xuyến với các đường mức của độ cao và bốn điểm tới hạn của nó, ở các độ cao $3$, $1$, $-1$ và $-3$ tính từ trên xuống. (b) Cũng các đường mức đó trong hình vuông của các góc $(u, v)$, với các giá trị tại các điểm tới hạn. Các đường mức ở các độ cao $\pm 1$ tự cắt tại các điểm tới hạn; cạnh trên và cạnh dưới của hình vuông được dán với nhau.
:::

## Hình số tám

::: example ex:sie-figure-eight (Hình số tám là một phép dìm)
Cho $\beta(t) = (\sin 2t, \sin t)$ với $-\pi < t < \pi$, đường cong ở @fig:sie-opening (a). Vận tốc của nó là $\beta'(t) = (2\cos 2t, \cos t)$. Nếu $\cos t = 0$ thì $\cos 2t = 2\cos^2 t - 1 = -1$, nên vận tốc không bao giờ triệt tiêu, và $\beta$ là một phép dìm. Với $s = \cos^2 t$, bình phương tốc độ là $4(2s - 1)^2 + s$, đạt nhỏ nhất tại $s = 15/32$, với giá trị $31/64$. Vậy tốc độ ít nhất là $\sqrt{31}/8 \approx 0.696$.

Ánh xạ này cũng là đơn ánh. Nếu $\sin t_1 = \sin t_2$ và $\sin 2t_1 = \sin 2t_2$ thì $\sin t_1 \cos t_1 = \sin t_2 \cos t_2$. Khi $\sin t_1 \ne 0$, điều này cho $\cos t_1 = \cos t_2$, nên $t_1 = t_2$. Khi $\sin t_1 = 0$, cả hai $t_i$ nằm trong $\{ 0 \}$, không điểm duy nhất của $\sin$ trong $(-\pi, \pi)$.
:::

Hai đầu của khoảng chạy vào điểm $\beta(0) = (0, 0)$, vì $\beta(t) \to (0, 0)$ khi $t \to \pm\pi$. Vậy ảnh là một đường cong đóng tự cắt, dù $\beta$ là đơn ánh. @sec:sie-embeddings cho thấy điều này làm $\beta$ thành một mô hình kém cho ảnh của nó.

## Hạng gần một điểm

Hạng có thể giảm tại một điểm, như tại bốn điểm của mặt xuyến, nhưng nó không thể giảm ở gần một điểm.

::: proposition prop:sie-rank-semicontinuous (Ở gần, hạng chỉ có thể tăng) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $F \colon M \to N$ trơn và $\operatorname{rank}_p F = r$. Khi đó $p$ có một lân cận $U$ sao cho $\operatorname{rank}_q F \ge r$ với mọi $q \in U$. Nói riêng, nếu $F$ là một phép dìm hoặc một phép ngập tại $p$ thì nó cũng vậy trên một lân cận của $p$.
:::

::: proof
Trong các bản đồ tại $p$ và $F(p)$, hạng của $dF_q$ là hạng của ma trận Jacobi $D\hat{F}$ tại $\varphi(q)$. Hạng của một ma trận ít nhất là $r$ khi và chỉ khi có một định thức con cấp $r \times r$ khác không. Tại $p$ có một định thức con như vậy khác không. Nó là một đa thức theo các phần tử của $D\hat{F}$, nên nó là một hàm liên tục của $q$, và nó vẫn khác không trên một lân cận của $p$. Nếu $r = \dim M$ hoặc $r = \dim N$ thì hạng không thể vượt quá $r$, nên nó bằng $r$ trên lân cận này.
:::

Vậy các điểm mà tại đó $F$ là một phép ngập tạo thành một tập mở, và các điểm mà tại đó $F$ là một phép dìm cũng vậy. Tập các điểm mà hạng nhỏ hơn giá trị lớn nhất của nó là tập đóng. Định lý hạng ở mục sau cần hạng không đổi, và mệnh đề này cung cấp điều đó cho phép dìm và phép ngập.

::: check chk:sie-rank
1. Tìm hạng của $F(x, y) = (x^2, y)$ tại mỗi điểm của $\mathbb{R}^2$. $F$ là phép ngập ở đâu?
2. Đường cong $t \mapsto (\cos t, \sin t, t)$ trong $\mathbb{R}^3$ có phải là một phép dìm không? Ánh xạ $(x, y, z) \mapsto x^2 + y^2$ từ $\mathbb{R}^3$ vào $\mathbb{R}$ có phải là một phép ngập không?
3. Tại sao không có phép dìm nào từ $S^3$ vào $\mathbb{R}^2$?
:::
