---
title: Tập hyperbolic
source: content/N10-dynamical-systems/09-horseshoe/03-hors-hyperbolic-sets.md
source_hash: "3f168aec"
translator: agent
reviewed_by: ""
---

Một điểm bất động hyperbolic có một hướng ổn định và một hướng không ổn định (@def:hgr-hyperbolic-fixed-point). Móng ngựa có các hướng như vậy tại mọi điểm của $\Lambda$, và chúng như nhau tại mọi điểm: đạo hàm co các vectơ thẳng đứng theo thừa số $3$ và giãn các vectơ nằm ngang theo thừa số $3$. Mục này làm ý tưởng đó trở nên chính xác cho một tập bất biến, cho một phép thử bằng các nón, và áp dụng nó cho móng ngựa và ánh xạ con mèo.

## Định nghĩa

Cho $f$ là một vi phôi từ một tập mở $U \subset \mathbb{R}^n$ lên một tập mở, hoặc một vi phôi của mặt xuyến $T^2$ có đạo hàm là đạo hàm của một phép nâng (@def:sst-cat-map). Viết $Df^n(p)$ cho đạo hàm của $f^n$ tại $p$, với mọi $n \in \mathbb{Z}$, để $Df^{-n}(p)$ là đạo hàm của $f^{-n}$ tại $p$.

::: definition def:hors-hyperbolic-set (Tập hyperbolic)
Một tập compact $\Lambda \subset U$ với $f(\Lambda) = \Lambda$ là một **tập hyperbolic** của $f$ nếu có các hằng số $C \ge 1$ và $0 < \lambda < 1$ và, với mỗi $p \in \Lambda$, một phép tách $\mathbb{R}^n = E^s_p \oplus E^u_p$ sao cho

1. $Df(p) E^s_p = E^s_{f(p)}$ và $Df(p) E^u_p = E^u_{f(p)}$,
2. $\lVert Df^n(p) v \rVert \le C \lambda^n \lVert v \rVert$ với $v \in E^s_p$ và $n \ge 0$,
3. $\lVert Df^{-n}(p) v \rVert \le C \lambda^n \lVert v \rVert$ với $v \in E^u_p$ và $n \ge 0$.
:::

Một điểm bất động hyperbolic $p$ cho tập hyperbolic $\{ p \}$, theo @thm:hgr-adapted-norm, và quỹ đạo của một điểm tuần hoàn hyperbolic của một ánh xạ (@def:hgr-hyperbolic-fixed-point) là một tập hyperbolic theo cùng cách. Hằng số $C$ phụ thuộc vào chuẩn; điều kiện thì không, vì mọi chuẩn trên $\mathbb{R}^n$ đều tương đương.

Với móng ngựa, đạo hàm tại mọi điểm của $\Lambda$ là ma trận đường chéo với các phần tử $\pm 3$ và $\pm \frac13$. Với chỗ uốn trơn của Mục 9.1, $f$ là một vi phôi, cho gần $\Lambda$ bằng các công thức afin của @eq:hors-map trên các lân cận của $V_0$ và $V_1$. Vậy $\Lambda$ là một tập hyperbolic, với $E^u_p$ nằm ngang, $E^s_p$ thẳng đứng, $C = 1$ và $\lambda = \frac13$.

::: theorem thm:hors-hyperbolic (Phép tách của một tập hyperbolic)
Cho $\Lambda$ là một tập hyperbolic của $f$.

1. Với mỗi $p \in \Lambda$, $E^s_p$ là tập các vectơ $v$ sao cho $Df^n(p) v$ còn bị chặn khi $n \to \infty$, và $E^u_p$ là tập các vectơ sao cho $Df^{-n}(p) v$ còn bị chặn. Nói riêng, phép tách là duy nhất.
2. Các không gian con $E^s_p$ và $E^u_p$ phụ thuộc liên tục vào $p \in \Lambda$.
3. Có một hằng số $K$ với $\lVert v_s \rVert \le K \lVert v \rVert$ và $\lVert v_u \rVert \le K \lVert v \rVert$ khi $v = v_s + v_u$ với $v_s \in E^s_p$, $v_u \in E^u_p$ và $p \in \Lambda$.
:::

::: proof
1. Viết $v = v_s + v_u$. Khi đó $Df^n(p) v_s \to 0$. Vectơ $u_n = Df^n(p) v_u$ nằm trong $E^u_{f^n(p)}$ và $Df^{-n}(f^n(p)) u_n = v_u$, nên $\lVert u_n \rVert \ge C^{-1} \lambda^{-n} \lVert v_u \rVert$. Vậy $Df^n(p) v$ còn bị chặn đúng khi $v_u = 0$. Khẳng định cho $E^u_p$ cũng vậy, với $f^{-1}$.

2. Đo khoảng cách giữa hai không gian con bằng chuẩn của hiệu các phép chiếu trực giao lên chúng; khi đó các không gian con của mỗi số chiều tạo thành một không gian compact. Cho $p_k \to p$ trong $\Lambda$. Sau khi chuyển sang một dãy con, số chiều của $E^s_{p_k}$ là một hằng số $d$ và $E^s_{p_k}$ hội tụ tới một không gian con $E$ có số chiều $d$. Mỗi $v \in E$ là giới hạn của các vectơ $v_k \in E^s_{p_k}$, và với $m \ge 0$ cố định
$$ \lVert Df^m(p) v \rVert = \lim_k \lVert Df^m(p_k) v_k \rVert \le C \lambda^m \lVert v \rVert , $$
vì $Df^m$ liên tục. Theo phần 1, $E \subset E^s_p$. Theo cùng cách $E^u_{p_k}$ có một giới hạn $E'$ có số chiều $n - d$ nằm trong $E^u_p$. Vì $\dim E^s_p + \dim E^u_p = n$, cả hai bao hàm thức là đẳng thức. Mọi dãy con có một dãy con nữa với các giới hạn này, nên $E^s_{p_k} \to E^s_p$ và $E^u_{p_k} \to E^u_p$.

3. Cho $P_p$ là phép chiếu lên $E^s_p$ dọc theo $E^u_p$. Lấy các cơ sở của $E^s_{p_k}$ và $E^u_{p_k}$ hội tụ tới các cơ sở của $E^s_p$ và $E^u_p$. Ma trận với các cột này hội tụ tới một ma trận khả nghịch, nên ma trận nghịch đảo của nó hội tụ, và $P_{p_k} \to P_p$. Vậy $p \mapsto \lVert P_p \rVert$ liên tục trên tập compact $\Lambda$, và nó có một cận $K_0$. Lấy $K = K_0 + 1$, vì $v_u = v - P_p v$.
:::

Phần 3 nói rằng góc giữa $E^s_p$ và $E^u_p$ không tiến tới $0$. Nếu không có nó, hai hướng gần như trùng nhau có thể mang các vectơ mà đạo hàm xử lý theo hai cách ngược nhau.

## Phép thử bằng nón

Khó tìm trực tiếp các phép tách, nhưng các nón bất biến (@def:stm-cone) thường dễ kiểm tra. Trong mặt phẳng, với chuẩn $\lVert v \rVert = \max(\lvert v_1 \rvert, \lvert v_2 \rvert)$, lấy các nón $C^u = \{ \lvert v_2 \rvert \le \lvert v_1 \rvert \}$ và $C^s = \{ \lvert v_1 \rvert \le \lvert v_2 \rvert \}$.

::: proposition prop:hors-cones (Phép thử bằng nón)
Cho $\Lambda \subset U \subset \mathbb{R}^2$ compact với $f(\Lambda) = \Lambda$, và cho $\mu > 1$. Giả sử với mọi $p \in \Lambda$:

- (U) nếu $v \in C^u$ và $w = Df(p) v$, thì $w \in C^u$ và $\lvert w_1 \rvert \ge \mu \lvert v_1 \rvert$;
- (S) nếu $v \in C^s$ và $w = Df^{-1}(p) v$, thì $w \in C^s$ và $\lvert w_2 \rvert \ge \mu \lvert v_2 \rvert$.

Khi đó $\Lambda$ là một tập hyperbolic, với $C = 1$ và $\lambda = 1/\mu$ theo chuẩn max, và $E^u_p \subset C^u$, $E^s_p \subset C^s$.
:::

::: proof
Với $p \in \Lambda$ và $n \ge 0$ đặt $K_n(p) = Df^n(f^{-n}(p))\, C^u$. Điều kiện (U) tại $f^{-n-1}(p)$ cho $K_{n+1}(p) \subset K_n(p)$, và $K_0(p) = C^u$. Mỗi $K_n(p)$ là một hợp đóng của các đường thẳng qua $0$, và mỗi đường thẳng như vậy trong $C^u$ cắt đường thẳng $\{ v_1 = 1 \}$ tại một điểm. Vậy các tập $K_n(p) \cap \{ v_1 = 1 \}$ compact, khác rỗng và lồng nhau, và $E^u_p = \bigcap_n K_n(p)$ chứa một đường thẳng.

Cho $v \in E^u_p$. Với mỗi $n$, vectơ $Df^{-n}(p) v$ nằm trong $C^u$, và áp dụng (U) $n$ lần cho $\lvert v_1 \rvert \ge \mu^n \lvert (Df^{-n}(p) v)_1 \rvert$. Trong $C^u$ chuẩn là tọa độ thứ nhất, nên
$$ \lVert Df^{-n}(p) v \rVert \le \mu^{-n} \lVert v \rVert \qquad (v \in E^u_p , \ n \ge 0) . $$ {#eq:hors-cone-bound}
Nếu $E^u_p$ chứa hai vectơ độc lập, thì @eq:hors-cone-bound và tính tuyến tính sẽ cho $Df^{-n}(p) w \to 0$ với mọi $w \in \mathbb{R}^2$, nói riêng với $e_2 = (0, 1)$. Nhưng $e_2 \in C^s$, và (S) cho $\lVert Df^{-n}(p) e_2 \rVert \ge \mu^n$. Vậy $E^u_p$ là một đường thẳng. Vì $Df(p) K_n(p) = K_{n+1}(f(p))$ và $Df(p)$ là một song ánh, $Df(p) E^u_p = E^u_{f(p)}$.

Cùng lập luận đó với $f^{-1}$, (S) và $C^s$ cho một đường thẳng $E^s_p \subset C^s$ với $Df(p) E^s_p = E^s_{f(p)}$ và $\lVert Df^n(p) v \rVert \le \mu^{-n} \lVert v \rVert$ với $v \in E^s_p$ (@exr:hors-cones). Hai đường thẳng khác nhau, vì một vectơ nằm trong cả hai sẽ vừa co vừa giãn dưới $Df^{-n}(p)$. Vậy $\mathbb{R}^2 = E^s_p \oplus E^u_p$.
:::

Móng ngựa qua được phép thử với $\mu = 3$. Mục 9.5 áp dụng nó cho ánh xạ Hénon, nơi đạo hàm thay đổi từ điểm này sang điểm khác và không thể viết ra một phép tách.

## Vi phôi Anosov

::: definition def:hors-anosov (Vi phôi Anosov)
Một vi phôi $f$ của mặt xuyến $T^2$, hoặc của một đa tạp compact bất kỳ, là một **vi phôi Anosov** nếu cả không gian là một tập hyperbolic của $f$.
:::

::: proposition prop:hors-cat-anosov (Ánh xạ con mèo là Anosov)
Ánh xạ con mèo là một vi phôi Anosov của $T^2$. Theo chuẩn Euclid có thể lấy $C = 1$ và $\lambda = (3 - \sqrt5)/2 = 0.382$, với $E^u_p$ và $E^s_p$ là các đường thẳng riêng của $A$ tại mọi điểm $p$.
:::

::: proof
Đạo hàm của ánh xạ con mèo là $A$ tại mọi điểm. Đặt $S = (\sqrt5 - 1)/2 = 0.618$, để $S^2 + S = 1$. Khi đó $e_u = (1, S)$ thỏa $A e_u = (2 + S, 1 + S) = \lambda^{-1} e_u$, vì $\lambda^{-1} = 2 + S$ và $(2 + S) S = 1 + S$. Vectơ $e_s = (1, -1/S)$ thỏa $A e_s = \lambda e_s$ theo cùng cách. Lấy $E^u_p = \mathbb{R} e_u$ và $E^s_p = \mathbb{R} e_s$ với mọi $p$. Chúng bất biến, $A$ nhân các vectơ của $E^s_p$ với $\lambda$ và $A^{-1}$ nhân các vectơ của $E^u_p$ với $\lambda$, nên các điều kiện đúng với $C = 1$.
:::

Ma trận $A$ đối xứng, nên $e_u$ và $e_s$ trực giao, như hình (a) của @fig:hors-cat cho thấy. Hình (b) cho thấy cơ chế nón của @prop:hors-cones đang hoạt động: $A$ biến góc phần tư $\{ v_1, v_2 \ge 0 \}$ vào chính nó, lên nón giữa $(2, 1)$ và $(1, 1)$, và $A^2$ biến nó lên nón giữa $(5, 3)$ và $(3, 2)$. Các nón lồng nhau thu hẹp dần về đường thẳng của $e_u$, có độ dốc $S$ nằm giữa các độ dốc $\frac35$ và $\frac23$.

::: figure fig:hors-cat {fig=n10-hors-cat panels=2 width=1.0}
Ánh xạ con mèo là Anosov. (a) Hướng không ổn định $e_u$ và hướng ổn định $e_s$ tại các điểm của mặt xuyến; chúng như nhau tại mọi điểm. (b) Góc phần tư $C$ và các ảnh $AC$ và $A^2 C$ của nó, thu hẹp dần về đường thẳng không ổn định, nét đứt.
:::

Anosov chứng minh rằng mọi vi phôi Anosov đều ổn định cấu trúc [@anosov1967]. Với ánh xạ con mèo đây là @thm:sst-cat-map, mà chứng minh chỉ dùng tính hyperbolic của $A$. Chứng minh tổng quát có trong [@katok1995, Chapter 18]. Mục 9.4 cho thấy điều gì còn lại của kết quả này với một tập hyperbolic không phải là cả không gian.

::: check chk:hors-hyperbolic-sets
1. Kiểm tra rằng $\{ (0, 0) \}$ là một tập hyperbolic của móng ngựa, và cho $E^s$, $E^u$, $C$ và $\lambda$.
2. Ánh xạ tuyến tính $(x, y) \mapsto (2x, y)$ cố định mọi điểm của đoạn $\{ 0 \} \times [0, 1]$. Đoạn này có là một tập hyperbolic không? Điều kiện nào không thỏa?
3. Chứng minh rằng $A$ biến nón giữa $(2, 1)$ và $(1, 1)$ lên nón giữa $(5, 3)$ và $(3, 2)$.
:::
