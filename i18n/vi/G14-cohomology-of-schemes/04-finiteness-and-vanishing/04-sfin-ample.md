---
title: "Các bó dồi dào"
source: content/G14-cohomology-of-schemes/04-finiteness-and-vanishing/04-sfin-ample.md
source_hash: "537e0568"
translator: agent
reviewed_by: ""
---

## Hai hướng trên một mặt bậc hai

Đặt $Q = \mathbb{P}^1_k \times_k \mathbb{P}^1_k$ trên một trường $k$, và đặt $\mathcal{F} = \mathcal{O}(0, -2)$. Ta xoắn $\mathcal{F}$ với các lũy thừa của $\mathcal{O}(1, 1)$ và với các lũy thừa của $\mathcal{O}(1, 0)$. Theo @ex:cech-quadric, các số $h^1$ như sau.

| $m$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- |
| $h^1(\mathcal{O}(m, m - 2))$ | $1$ | $0$ | $0$ | $0$ | $0$ |
| $h^1(\mathcal{O}(m, -2))$ | $1$ | $2$ | $3$ | $4$ | $5$ |

Các phép xoắn với $\mathcal{O}(1, 1)$ làm mất $H^1$. Các phép xoắn với $\mathcal{O}(1, 0)$ làm nó lớn lên. Bó thứ nhất là dồi dào, còn bó thứ hai thì không (@exr:lbd-ample-quadric). Nhưng $\mathcal{O}(1, 0)$ sinh bởi các lát cắt toàn cục của nó, nên tính chất này quá yếu để có sự triệt tiêu.

## Tiêu chuẩn

Mục 4.2 cần một phép nhúng vào $\mathbb{P}^n_A$. Định lý sau đây chỉ nói về $X$ và $\mathcal{L}$. Từ “dồi dào” được hiểu như trong @def:lbd-ample: với mỗi bó mạch lạc $\mathcal{F}$, bó $\mathcal{F} \otimes \mathcal{L}^m$ sinh bởi các lát cắt toàn cục với mọi $m$ đủ lớn.

::: theorem thm:sfin-ample (Các bó dồi dào và sự triệt tiêu) {lean="none: phát biểu dùng các bó dồi dào, mà Mathlib không có"}
Cho $A$ là một vành Noether, $X$ là một lược đồ riêng trên $A$, và $\mathcal{L}$ là một bó khả nghịch trên $X$. Các điều kiện sau là tương đương.

1. Bó $\mathcal{L}$ là dồi dào.
2. Với mỗi bó mạch lạc $\mathcal{F}$ trên $X$, tồn tại một $m_0$ sao cho $H^i(X, \mathcal{F} \otimes \mathcal{L}^m) = 0$ với mọi $i > 0$ và mọi $m \geq m_0$.
3. Với mỗi bó iđêan mạch lạc $\mathcal{I} \subseteq \mathcal{O}_X$, tồn tại một $m_0$ sao cho $H^1(X, \mathcal{I} \otimes \mathcal{L}^m) = 0$ với mọi $m \geq m_0$.
:::

::: proof
*Từ 1 suy ra 2.* Lược đồ $X$ là kiểu hữu hạn trên $A$. Theo @thm:lbd-ample, có một $d \geq 1$ và một phép nhúng $u : X \to \mathbb{P}^N_A$ trên $A$ với $\mathcal{L}^d \cong u^\ast\mathcal{O}(1)$. Theo định nghĩa, $u$ là một phép nhúng đóng vào một lược đồ con mở $W$. Ảnh của nó đóng trong $\mathbb{P}^N_A$, theo @prop:vlc-image. Vậy $u$ là một phép đồng phôi lên một tập đóng. Ánh xạ $\mathcal{O} \to u_\ast\mathcal{O}_X$ là toàn ánh trên các thớ tại các điểm của $W$. Tại mọi điểm còn lại, $u_\ast\mathcal{O}_X$ có thớ $0$. Do đó $u$ là một phép nhúng đóng, và $X$ là một lược đồ con đóng của $\mathbb{P}^N_A$ với $\mathcal{O}_X(1) \cong \mathcal{L}^d$.

Cho $0 \leq r < d$. Theo @thm:sfin-serre, áp dụng cho bó mạch lạc $\mathcal{F} \otimes \mathcal{L}^r$, tồn tại một $q_r$ sao cho
$$ H^i(X, \mathcal{F} \otimes \mathcal{L}^{r + dq}) = 0 \quad \text{với mọi } i > 0 \text{ và } q \geq q_r . $$
Mỗi $m \geq 0$ có dạng $r + dq$ với một $r$ như vậy. Vậy $m_0 = d \cdot \max(q_0, \dots, q_{d-1}, 0)$ thỏa mãn yêu cầu.

*Từ 2 suy ra 3.* Đây là một trường hợp đặc biệt.

*Từ 3 suy ra 1.* Cho $P$ là một điểm đóng của $X$. Ta tìm một $m \geq 1$ và một lát cắt $s$ của $\mathcal{L}^m$ sao cho $X_s$ là afin và chứa $P$. Cho $U$ là một lân cận mở afin của $P$ mà trên đó $\mathcal{L}$ là tự do, và đặt $Y = X \setminus U$. Gọi $\mathcal{I}_Y$ và $\mathcal{I}_P$ là các bó iđêan của $Y$ và $P$ với cấu trúc rút gọn của chúng, và đặt $\mathcal{I}' = \mathcal{I}_Y \cap \mathcal{I}_P$. Như trong @eq:cech-point-sequence, sau khi xoắn ta được dãy khớp
$$ 0 \to \mathcal{I}' \otimes \mathcal{L}^m \to \mathcal{I}_Y \otimes \mathcal{L}^m \to \kappa(P) \otimes \mathcal{L}^m \to 0 . $$ {#eq:sfin-point-sequence}
Theo giả thiết, $H^1(X, \mathcal{I}' \otimes \mathcal{L}^m) = 0$ với một $m \geq 1$ nào đó. Vậy có một lát cắt $s$ của $\mathcal{I}_Y \otimes \mathcal{L}^m \subseteq \mathcal{L}^m$ với $s(P) \neq 0$. Lát cắt này triệt tiêu tại mỗi điểm của $Y$, nên $P \in X_s \subseteq U$. Trên $U$, lát cắt $s$ là tích của một hàm $g$ và một phần tử sinh của $\mathcal{L}^m$. Vậy $X_s = D(g)$ là afin.

Hợp của các tập $X_s$ này là mở và chứa mọi điểm đóng. Mỗi tập con đóng khác rỗng của $X$ chứa một điểm đóng, theo @exr:schm-no-closed-point. Vậy các tập $X_s$ phủ $X$, và chỉ cần hữu hạn tập trong số đó là đủ. Ta thay các lát cắt bằng các lũy thừa của chúng. Việc này không làm thay đổi các tập $X_s$, và khi đó mọi lát cắt $s_1, \dots, s_r$ đều thuộc cùng một lũy thừa $\mathcal{L}^d$ với $d \geq 1$.

Cho $\mathcal{F}$ là một bó mạch lạc. Trên tập afin $X_{s_i}$, hữu hạn lát cắt $t_{ij}$ sinh ra $\mathcal{F}$. Theo @lem:qcoh-extend, có một $n$ sao cho $t_{ij} \otimes s_i^n$ thác triển thành một lát cắt của $\mathcal{F} \otimes \mathcal{L}^{dn}$ trên $X$. Nếu $n$ dùng được thì $n + 1$ cũng dùng được. Vậy có một $n_0$ chung sao cho các thác triển tồn tại với mọi $i, j$ và mọi $n \geq n_0$. Trên $X_{s_i}$, lát cắt $s_i^n$ sinh ra $\mathcal{L}^{dn}$. Do đó $\mathcal{F} \otimes \mathcal{L}^{dn}$ sinh bởi các lát cắt toàn cục với mọi $n \geq n_0$. Vậy $\mathcal{L}^d$ là dồi dào, và $\mathcal{L}$ là dồi dào theo phần 1 của @lem:lbd-ample-rules.
:::

Vậy với $X$ riêng trên một vành Noether, “dồi dào” là một phát biểu về $H^1$. Bước từ 1 đến 2 cần giả thiết $X$ là riêng: trên lược đồ afin $\mathbb{A}^2_k$, bó $\mathcal{O}$ là dồi dào, và trên tập con mở $U = \mathbb{A}^2_k \setminus \{0\}$, nó vẫn dồi dào. Nhưng $H^1(U, \mathcal{O}_U) \neq 0$, và mọi lũy thừa của $\mathcal{O}_U$ đều là $\mathcal{O}_U$.

## Các hàm lũy linh và các thành phần

Tiêu chuẩn này chuyển được dễ dàng giữa các lược đồ, vì đối đồng điều cũng vậy. Ứng dụng đầu tiên là: khi xét tính dồi dào, ta có thể bỏ qua các hàm lũy linh và xét từng thành phần một.

::: corollary cor:sfin-ample-reduced (Tính dồi dào trên các thành phần) {lean="none: phát biểu dùng các bó dồi dào, mà Mathlib không có"}
Cho $A$ là một vành Noether, $X$ là một lược đồ riêng trên $A$, và $\mathcal{L}$ là một bó khả nghịch trên $X$. Gọi $X_1, \dots, X_s$ là các thành phần bất khả quy của $X$ với cấu trúc rút gọn của chúng. Khi đó $\mathcal{L}$ là dồi dào khi và chỉ khi $\mathcal{L}|_{X_j}$ là dồi dào với mỗi $j$. Nói riêng, $\mathcal{L}$ là dồi dào khi và chỉ khi $\mathcal{L}|_{X_{\mathrm{red}}}$ là dồi dào.
:::

::: proof
Các thành phần là các lược đồ con đóng, nên một chiều chính là phần 2 của @lem:lbd-ample-rules. Giả sử mọi $\mathcal{L}|_{X_j}$ đều dồi dào. Gọi $\mathcal{I}_j$ là bó iđêan của $X_j$, và đặt $\mathcal{J} = \mathcal{I}_1\mathcal{I}_2 \cdots \mathcal{I}_s$. Một lát cắt địa phương của $\mathcal{J}$ thuộc mọi iđêan nguyên tố, vì mỗi điểm nằm trên một $X_j$ nào đó. Vậy lát cắt này là lũy linh. Vì $X$ là Noether, $\mathcal{J}^N = 0$ với một $N$ nào đó.

Cho $\mathcal{F}$ là một bó mạch lạc trên $X$. Ta nhân với $\mathcal{I}_1$, rồi với $\mathcal{I}_2$, và cứ thế, và đi qua danh sách này $N$ lần:
$$ \mathcal{F} \supseteq \mathcal{I}_1\mathcal{F} \supseteq \mathcal{I}_1\mathcal{I}_2\mathcal{F} \supseteq \cdots \supseteq \mathcal{J}\mathcal{F} \supseteq \mathcal{I}_1\mathcal{J}\mathcal{F} \supseteq \cdots \supseteq \mathcal{J}^N\mathcal{F} = 0 . $$
Mỗi thương của hai bó cạnh nhau bị một $\mathcal{I}_j$ triệt tiêu. Vậy thương này là $v_\ast\mathcal{G}$, trong đó $v : X_j \to X$ là phép bao hàm và $\mathcal{G}$ là một bó mạch lạc trên $X_j$. Công thức chiếu (@prop:cech-projection) và @eq:shfc-closed cho ta
$$ H^i(X, v_\ast\mathcal{G} \otimes \mathcal{L}^m) \cong H^i(X_j, \mathcal{G} \otimes (\mathcal{L}|_{X_j})^m) . $$
Lược đồ $X_j$ là riêng trên $A$. Theo @thm:sfin-ample, nhóm này bằng $0$ với mọi $i > 0$ và mọi $m$ đủ lớn. Chỉ có hữu hạn tầng, nên có một cận chung của $m$ cho tất cả các tầng. Theo @lem:shfc-filtration, $H^i(X, \mathcal{F} \otimes \mathcal{L}^m) = 0$ với mọi $i > 0$ và $m$ đủ lớn. Vậy $\mathcal{L}$ là dồi dào theo @thm:sfin-ample.

Lược đồ $X_{\mathrm{red}}$ có cùng các thành phần $X_j$. Vậy câu cuối suy ra từ phát biểu thứ nhất cho $X$ và cho $X_{\mathrm{red}}$.
:::

Chẳng hạn, cho $X \subset \mathbb{P}^2_k$ là hợp của hai đường thẳng $x = 0$ và $y = 0$. Một bó khả nghịch trên $X$ có thu hẹp là $\mathcal{O}(a)$ trên một đường thẳng và là $\mathcal{O}(b)$ trên đường thẳng kia. Theo @ex:lbd-ample-pn, bó này là dồi dào khi và chỉ khi $a > 0$ và $b > 0$. Trên đường thẳng kép $x^2 = 0$, bó $\mathcal{L}$ là dồi dào khi và chỉ khi thu hẹp $\mathcal{O}(a)$ của nó lên đường thẳng $x = 0$ có $a > 0$.

## Các cấu xạ hữu hạn

::: proposition prop:sfin-ample-finite (Kéo lùi qua một cấu xạ hữu hạn) {lean="none: phát biểu dùng các bó dồi dào, mà Mathlib không có"}
Cho $A$ là một vành Noether, $X$ là một lược đồ riêng trên $A$, $f : X' \to X$ là một cấu xạ hữu hạn, và $\mathcal{L}$ là một bó khả nghịch dồi dào trên $X$. Khi đó $f^\ast\mathcal{L}$ là dồi dào.
:::

::: proof
Một cấu xạ hữu hạn là riêng (@prop:vlc-finite-proper), nên $X'$ là riêng trên $A$. Cho $\mathcal{F}$ là một bó mạch lạc trên $X'$. Khi đó $f_\ast\mathcal{F}$ là mạch lạc, vì $f$ là hữu hạn. Theo @prop:cech-projection, ta có $f_\ast(\mathcal{F} \otimes f^\ast\mathcal{L}^m) \cong f_\ast\mathcal{F} \otimes \mathcal{L}^m$. Vậy @cor:cech-affine-morphism cho ta
$$ H^i(X', \mathcal{F} \otimes f^\ast\mathcal{L}^m) \cong H^i(X, f_\ast\mathcal{F} \otimes \mathcal{L}^m) . $$ {#eq:sfin-finite-pullback}
Với $i > 0$ và $m$ đủ lớn, vế phải bằng $0$ theo @thm:sfin-ample. Vậy vế trái bằng $0$, và $f^\ast\mathcal{L}$ là dồi dào theo cùng định lý đó.
:::

Nếu $X$ là riêng trên $k$ và $f : X \to \mathbb{P}^n_k$ là hữu hạn thì $f^\ast\mathcal{O}(1)$ là dồi dào, và do đó $X$ là xạ ảnh. Đối với một cấu xạ không hữu hạn, kết luận có thể sai. Phép chiếu $Q \to \mathbb{P}^1_k$ lên nhân tử thứ nhất kéo lùi $\mathcal{O}(1)$ thành $\mathcal{O}(1, 0)$, và bó này không dồi dào. Nếu $f$ là hữu hạn và toàn ánh thì có một mệnh đề đảo: @exr:sfin-ample-descends.

::: check chk:sfin-ample

1. Trong chứng minh từ 3 suy ra 1, giả thiết được dùng cho bó iđêan nào, và cho bao nhiêu số mũ $m$?
2. Cho $k$ là một trường và $X$ là một lược đồ riêng trên $k$ có hữu hạn điểm. Những bó khả nghịch nào trên $X$ là dồi dào?
3. Cho $\mathcal{L} = \mathcal{O}(a, b)$ trên $Q$. Giả sử $\mathcal{O}(0, -2) \otimes \mathcal{L}^m$ và $\mathcal{O}(-2, 0) \otimes \mathcal{L}^m$ có $h^1 = h^2 = 0$ với mọi $m$ đủ lớn. Dùng @ex:cech-quadric, hãy chỉ ra rằng $a > 0$ và $b > 0$.
:::
