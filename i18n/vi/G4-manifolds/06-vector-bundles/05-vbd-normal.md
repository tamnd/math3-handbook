---
title: Phân thớ pháp và các ống
source: content/G4-manifolds/06-vector-bundles/05-vbd-normal.md
source_hash: "97a1fce8"
translator: agent
reviewed_by: ""
---

Lấy một đường cong đóng trong $\mathbb{R}^3$ và một đĩa nhỏ tại mỗi điểm của nó, vuông góc với đường cong. Các đĩa lấp đầy một ống mỏng quanh đường cong, và các đĩa khác nhau không gặp nhau. Đĩa tại một điểm nằm trong mặt phẳng của các vectơ pháp tuyến tại điểm đó. Các mặt phẳng này tạo thành một phân thớ trên đường cong, và ống là một bản sao của tập các vectơ có độ dài nhỏ hơn bán kính. Mục này làm cho hình ảnh đó trở nên chính xác.

## Phân thớ pháp

::: definition def:vbd-normal-bundle (Phân thớ pháp)
Cho $M \subseteq \mathbb{R}^n$ là một đa tạp con nhúng có số chiều $m$. Không gian pháp tại $p \in M$ là $N_pM = (T_pM)^\perp$, phần bù trực giao của $T_pM$ trong $\mathbb{R}^n$. **Phân thớ pháp** của $M$ là
$$ NM = \{ (p, v) \in M \times \mathbb{R}^n : v \perp T_pM \} , \qquad (p, v) \mapsto p . $$ {#eq:vbd-normal-bundle}
:::

::: proposition prop:vbd-normal-subbundle (Phân thớ pháp là một phân thớ)
Phân thớ pháp $NM$ là một phân thớ con của $M \times \mathbb{R}^n$ có hạng $n - m$, và $TM \oplus NM \cong M \times \mathbb{R}^n$.
:::

::: proof
Cho $p_0 \in M$. Theo @thm:sie-slice-chart, có một bản đồ lát cắt $(W, (x, y))$ của $\mathbb{R}^n$ tại $p_0$ với $M \cap W = \{ y = 0 \}$. Ánh xạ $F = y \colon W \to \mathbb{R}^{n - m}$ là một phép ngập với $M \cap W = F^{-1}(0)$. Theo @thm:sie-regular-level-set, $T_pM = \ker dF_p$ với $p \in M \cap W$. Hạt nhân của ma trận Jacobi $DF(p)$ là phần bù trực giao của các hàng của nó, tức là của các gradient $\nabla F^1(p), \dots, \nabla F^{n - m}(p)$. Vậy các gradient này sinh ra $N_pM$, và chúng độc lập tuyến tính, vì $DF(p)$ có hạng $n - m$. Chúng là các lát cắt trơn của $M \times \mathbb{R}^n$ trên $M \cap W$ và tạo thành một cơ sở của mỗi $N_pM$, nên $NM$ là một phân thớ con hạng $n - m$. Mỗi thớ $\mathbb{R}^n$ là tổng trực giao $T_pM \oplus N_pM$, và $(p, w, u) \mapsto (p, w + u)$ là một đẳng cấu từ $TM \oplus NM$ lên $M \times \mathbb{R}^n$ theo @lem:vbd-fibrewise-iso.
:::

Các gradient trong chứng minh cho một quy tắc hữu ích. Nếu $M = F^{-1}(c)$ với $c$ là một giá trị chính quy của $F \colon \mathbb{R}^n \to \mathbb{R}^{n - m}$ thì các gradient $\nabla F^1, \dots, \nabla F^{n - m}$ là một khung toàn cục của $NM$, và $NM$ tầm thường (@exr:vbd-normal-level-set). Với mặt cầu $S^2 = F^{-1}(1)$, trong đó $F = x^2 + y^2 + z^2$, khung là $\nabla F = 2p$, và $NS^2 = \{ (p, tp) \}$ tầm thường, như trong @ex:vbd-sum-tangent-normal.

Cùng định nghĩa đó dùng được bên trong một đa tạp. Nếu $S \subseteq M \subseteq \mathbb{R}^n$ là các đa tạp con nhúng thì không gian pháp của $S$ trong $M$ tại $p$ là $T_pM \cap (T_pS)^\perp$. Nó là một phân thớ con của $TM|_S$, theo cùng chứng minh đó, với các bản đồ lát cắt của $M$. Ví dụ tiếp theo là một phân thớ pháp không tầm thường.

::: example ex:vbd-mobius-core (Đường tròn lõi của một dải Möbius)
Cho $M$ là mặt Möbius trong $\mathbb{R}^3$ cho bởi
$$ \mathbf{x}(t, s) = \big( (2 + s\cos\tfrac{t}{2}) \cos t, \ (2 + s\cos\tfrac{t}{2}) \sin t, \ s\sin\tfrac{t}{2} \big) , \qquad \lvert s \rvert < 1 , $$ {#eq:vbd-mobius-surface}
và cho $C = \{ \mathbf{x}(t, 0) \}$ là đường tròn lõi bán kính $2$ của nó. Dọc theo $C$, các vectơ
$$ \mathbf{x}_t(t, 0) = (-2\sin t, \, 2\cos t, \, 0) , \qquad \mathbf{n}(t) = \mathbf{x}_s(t, 0) = \big( \cos\tfrac{t}{2}\cos t, \, \cos\tfrac{t}{2}\sin t, \, \sin\tfrac{t}{2} \big) $$
trực giao với nhau và sinh ra $T_pM$. Vậy $\mathbf{n}(t)$ sinh ra đường thẳng pháp của $C$ trong $M$. Vectơ này quay nửa vòng khi $t$ đi hết một vòng: $\mathbf{n}(t + 2\pi) = -\mathbf{n}(t)$. Ánh xạ $[t, v] \mapsto (\mathbf{x}(t, 0), v\,\mathbf{n}(t))$ từ phân thớ Möbius $E_1$ của @ex:vbd-mobius-band được xác định tốt, vì $[t + 2\pi, -v]$ đi tới $-v\,\mathbf{n}(t + 2\pi) = v\,\mathbf{n}(t)$. Nó trơn, vì trong một bản đồ @eq:vbd-mobius-chart nó có dạng $(t, v) \mapsto (\mathbf{x}(t, 0), v\,\mathbf{n}(t))$. Nó tuyến tính và song ánh trên mỗi thớ, nên theo @lem:vbd-fibrewise-iso, phân thớ pháp của $C$ trong $M$ đẳng cấu với $E_1$, và nó không tầm thường.
:::

@fig:vbd-normal cho thấy hai trường hợp: các mặt phẳng pháp dọc theo một đường cong thắt nút trong $\mathbb{R}^3$, và các đường thẳng pháp dọc theo lõi của mặt Möbius.

::: figure fig:vbd-normal {fig=g4-vbd-normal width=1.0}
(a) Một nút ba lá trong $\mathbb{R}^3$ với một khung pháp tại mười sáu điểm, và ống bán kính $0.3$ quanh nó. Khung trở về chính nó sau một vòng. (b) Đường tròn lõi của mặt Möbius @eq:vbd-mobius-surface với vectơ pháp tuyến $\mathbf{n}(t)$ của @ex:vbd-mobius-core. Sau một vòng, $\mathbf{n}$ trở lại thành $-\mathbf{n}$.
:::

## Định lý lân cận ống

Với $\varepsilon > 0$, đặt $NM_\varepsilon = \{ (p, v) \in NM : \lvert v \rvert < \varepsilon \}$, và gọi $U_\varepsilon$ là tập các điểm của $\mathbb{R}^n$ có khoảng cách tới $M$ nhỏ hơn $\varepsilon$. Ánh xạ điểm cuối là
$$ E \colon NM \to \mathbb{R}^n , \qquad E(p, v) = p + v . $$ {#eq:vbd-endpoint}

::: theorem thm:vbd-tubular (Định lý lân cận ống)
Cho $M \subseteq \mathbb{R}^n$ là một đa tạp con nhúng compact. Khi đó có một $\varepsilon > 0$ sao cho $E$ biến $NM_\varepsilon$ một cách vi phôi lên $U_\varepsilon$.
:::

Tập $U_\varepsilon$ được gọi là một **lân cận ống** của $M$. Trước khi chứng minh, hãy xét mặt cầu. Ở đây $E(p, tp) = (1 + t)p$. Với $\lvert t \rvert < 1$, đây là một vi phôi từ $NS^2_1$ lên vỏ cầu $0 < \lvert x \rvert < 2$, với ánh xạ ngược $x \mapsto (x / \lvert x \rvert, \, x - x / \lvert x \rvert)$. Vậy $\varepsilon = 1$ dùng được. Mọi $\varepsilon$ lớn hơn đều không dùng được. Lấy $0 < \delta < \min(1, \varepsilon - 1)$. Khi đó $E(p, -(1 + \delta)p) = -\delta p = E(-p, (1 - \delta)p)$, và cả hai vectơ pháp tuyến đều có độ dài nhỏ hơn $\varepsilon$. Với $\delta = 0.2$, đẳng thức này là $E(p, -1.2p) = -0.2p = E(-p, 0.8p)$. Các pháp tuyến từ hai điểm đối diện cắt nhau tại tâm. Với một đường cong, các pháp tuyến từ những điểm gần nhau cắt nhau ở khoảng cách bằng bán kính cong, và $\varepsilon$ không thể vượt quá bán kính cong nhỏ nhất. @fig:vbd-tubular minh họa điều này cho một elip.

::: figure fig:vbd-tubular {fig=g4-vbd-tubular width=1.0}
Elip $x^2/4 + y^2 = 1$ và các đoạn pháp tuyến độ dài $\varepsilon$ của nó ở cả hai phía. Bán kính cong nhỏ nhất của nó là $b^2/a = 0.5$, tại hai đầu của trục lớn. (a) Với $\varepsilon = 0.4$, các đoạn không gặp nhau, và chúng lấp đầy ống. (b) Với $\varepsilon = 0.9$, các đoạn phía trong cắt nhau gần hai đầu, và $E$ không đơn ánh.
:::

::: proof
Không gian toàn phần $NM$ là một đa tạp có số chiều $m + (n - m) = n$, và $E$ trơn. Ta chứng minh qua bốn bước.

1. Vi phân là một đẳng cấu trên lát cắt không. Tại $(p, 0)$, không gian tiếp xúc của $NM$ chứa các vectơ tiếp xúc của lát cắt không, và $dE$ biến chúng lên $T_pM$, vì $E(q, 0) = q$. Nó cũng chứa các vectơ tiếp xúc của thớ, và $dE$ biến chúng lên $N_pM$, vì $E(p, v) = p + v$. Vậy ảnh của $dE_{(p, 0)}$ là $T_pM + N_pM = \mathbb{R}^n$. Theo cách đếm số chiều, $dE_{(p, 0)}$ là một đẳng cấu.
2. Vi phân là một đẳng cấu ở gần lát cắt không. Tập các điểm mà tại đó $dE$ khả nghịch là tập mở, vì đó là nơi một định thức trong tọa độ địa phương khác không. Tập này chứa lát cắt không, một tập compact, bản sao của $M$. Vậy nó chứa $NM_\delta$ với một $\delta > 0$ nào đó. Nếu không, có các điểm $(p_k, v_k)$ với $\lvert v_k \rvert \to 0$ mà tại đó $dE$ không khả nghịch. Một dãy con của $p_k$ hội tụ tới một điểm $p$, nên một dãy con của các điểm $(p_k, v_k)$ hội tụ tới $(p, 0)$. Tập các điểm mà tại đó $dE$ không khả nghịch là tập đóng, nên nó chứa $(p, 0)$, một điểm của lát cắt không. Điều này mâu thuẫn. Theo @thm:tgt-inverse-function, $E$ là một vi phôi địa phương trên $NM_\delta$.
3. Ánh xạ $E$ đơn ánh trên $NM_\varepsilon$ với một $\varepsilon \le \delta$ đủ nhỏ. Nếu không, có các cặp $(p_k, v_k) \ne (q_k, w_k)$ với $\lvert v_k \rvert, \lvert w_k \rvert < 1/k$ và $p_k + v_k = q_k + w_k$. Chuyển sang các dãy con với $p_k \to p$ và $q_k \to q$. Khi đó $p = \lim (p_k + v_k) = \lim (q_k + w_k) = q$. Cả hai dãy cặp đều hội tụ tới $(p, 0)$, và theo @thm:tgt-inverse-function, $E$ đơn ánh trên một lân cận của $(p, 0)$. Với $k$ lớn, cả hai cặp đều nằm trong lân cận này, và điều đó mâu thuẫn.
4. Ảnh là $U_\varepsilon$. Khoảng cách từ $E(p, v)$ tới $M$ không vượt quá $\lvert v \rvert < \varepsilon$. Ngược lại, cho $x \in U_\varepsilon$. Hàm $q \mapsto \lvert x - q \rvert^2$ trên tập compact $M$ đạt cực tiểu tại một điểm $p$ nào đó, với $\lvert x - p \rvert < \varepsilon$. Với mỗi đường cong $c$ trong $M$ có $c(0) = p$, đạo hàm của $\lvert x - c(t) \rvert^2$ tại $t = 0$ là $-2 \langle x - p, c'(0) \rangle = 0$. Vậy $x - p \perp T_pM$, và $x = E(p, x - p)$.

Vậy $E$ là một vi phôi địa phương song ánh từ $NM_\varepsilon$ lên $U_\varepsilon$. Ánh xạ ngược của nó trơn, vì gần mỗi điểm nó là nghịch đảo địa phương của định lý hàm ngược.
:::

Chứng minh cho nhiều hơn những gì định lý phát biểu. Nhờ tính đơn ánh, điểm $p$ của bước 4 là điểm duy nhất của $M$ gần $x$ nhất, nên ánh xạ điểm gần nhất $U_\varepsilon \to M$, $x \mapsto p$, trơn. Nó là một phép co rút: nó giữ nguyên các điểm của $M$. Định lý cũng đúng với $M$ không compact, với một hàm dương $\varepsilon(p)$ thay cho hằng số, nhờ một phân hoạch đơn vị.

## Ống của một đường cong đóng

Cho $C \subseteq \mathbb{R}^3$ là một đường cong đóng, ảnh của một phép nhúng $S^1 \to \mathbb{R}^3$. Phân thớ pháp của nó có hạng $2$, và nó tầm thường: @exr:vbd-tube-curve dựng một khung toàn cục $V, Z$ của $NC$. Một tầm thường hóa $NC \cong C \times \mathbb{R}^2$ biến $NC_\varepsilon$ thành $C \times \{ \text{đĩa bán kính } \varepsilon \}$ khi khung là trực chuẩn. Vậy theo @thm:vbd-tubular, ống $U_\varepsilon$ vi phôi với $S^1 \times D^2$, một xuyến đặc, với mọi nút, như trong @fig:vbd-normal. Mặt Möbius cho một sự tương phản. Một dải mỏng quanh đường tròn lõi của nó, nằm trong mặt, là tập $\{ \lvert s \rvert < \varepsilon \}$, một bản sao của $(NC)_\varepsilon$ với phân thớ $E_1$, và dải đó là một dải Möbius, không phải một hình vành khăn.

::: check chk:vbd-normal
1. Hạng của phân thớ pháp của một đường cong trong $\mathbb{R}^3$, và của một mặt trong $\mathbb{R}^4$, là bao nhiêu?
2. Với đường tròn $x^2 + y^2 = 1$ trong $\mathbb{R}^2$, hãy cho một khung toàn cục của $NS^1$ và giá trị $\varepsilon$ lớn nhất mà @thm:vbd-tubular đúng.
3. Kiểm tra rằng $\mathbf{n}(t + 2\pi) = -\mathbf{n}(t)$ với vectơ $\mathbf{n}$ của @ex:vbd-mobius-core.
:::
