---
title: "Bài tập"
source: content/F10-topos-theory/02-topologies-sites/exercises.md
source_hash: "8c809207"
translator: agent
reviewed_by: ""
---

::: exercise exr:gtop-one-point {level=1}
Liệt kê mọi tôpô trên tập sắp thứ tự bộ phận có một phần tử, và các bó đối với mỗi tôpô ấy.
:::

::: exercise exr:gtop-all-cover {level=1}
Cho mọi sàng đều phủ trong một phạm trù nhỏ $\mathcal{C}$. Chỉ ra rằng các bó là các tiền bó có đúng một phần tử tại mỗi giai đoạn, và rằng hai bó bất kỳ đẳng cấu với nhau.
:::

::: exercise exr:gtop-graph-sieve {level=1}
Trong phạm trù $\mathbb{G}$ của các đồ thị, hãy tìm sàng trên $E$ mà họ $(s, 1_E)$ sinh ra, và sàng mà $(s, t)$ sinh ra. Mỗi sàng ấy không chứa những mũi tên nào đi vào $E$?
:::

::: exercise exr:gtop-group-atomic {level=1}
Cho $\mathcal{C}$ là một grupoit. Chỉ ra rằng $\mathcal{C}$ thỏa mãn điều kiện hình vuông, rằng mỗi sàng khác rỗng là sàng cực đại, và rằng tôpô nguyên tử trên $\mathcal{C}$ là tôpô tầm thường.
:::

::: exercise exr:gtop-chain-three {level=2}
Hãy tìm tám tôpô trên xích $[3]$ trực tiếp từ ba tiên đề, không dùng @thm:gtop-finite-poset. Sau đó cho mỗi tôpô ứng với tập con $X$ của nó.
:::

::: exercise exr:gtop-graph-topologies {level=2}
Chứng minh rằng phạm trù $\mathbb{G}$ của các đồ thị có đúng bốn tôpô của bảng trong Mục 2.6, và kiểm tra cột các bó.
:::

::: exercise exr:gtop-idempotent {level=2}
Chỉ ra rằng vị nhóm $\{1, e\}$ với $ee = e$ có đúng ba tôpô, và tìm các bó đối với mỗi tôpô.
:::

::: exercise exr:gtop-plane-bases {level=2}
Trên $\mathsf{Open}(\mathbb{R}^2)$, cho $K_1(U)$ là các họ đĩa mở nằm trong $U$ có hợp là $U$, cùng với họ $(U)$. Cho $K_2(U)$ được định nghĩa giống như vậy, với các hình vuông mở thay cho các đĩa. Chỉ ra rằng $K_1$ và $K_2$ là các cơ sở, và rằng cả hai đều sinh ra tôpô phủ mở.
:::

::: exercise exr:gtop-slice {level=2}
Cho $J$ là một tôpô trên $\mathcal{C}$, và cho $c$ là một vật. Một mũi tên đi vào $(d, f)$ trong phạm trù lát cắt $\mathcal{C}/c$ là một mũi tên $g$ đi vào $d$ trong $\mathcal{C}$, nên các sàng trên $(d, f)$ là các sàng trên $d$. Đặt $J_c(d, f) = J(d)$. Chỉ ra rằng $J_c$ là một tôpô trên $\mathcal{C}/c$. Chỉ ra rằng nó là dưới chính tắc nếu $J$ là tôpô chính tắc của $\mathcal{C}$.
:::

::: exercise exr:gtop-finite-joins {level=2}
Cho $L$ là một dàn phân phối có phần tử nhỏ nhất. Cho một sàng $S$ trên $a$ phủ nếu $S$ chứa hữu hạn phần tử có hợp là $a$. Chỉ ra rằng đây là một tôpô trên $L$. Chỉ ra rằng nó là tôpô hợp của @prop:gtop-join-topology khi $L$ hữu hạn, và rằng nó không phải là tôpô ấy khi $L = \mathsf{Open}(\mathbb{R})$.
:::

::: exercise exr:gtop-bounded {level=2}
Với $U \in \mathsf{Open}(\mathbb{R})$, cho $B(U)$ là tập các hàm liên tục bị chặn $U \to \mathbb{R}$. Chỉ ra rằng $B$ là tách đối với tôpô phủ mở và rằng nó không phải là một bó.
:::

::: exercise exr:gtop-units {level=2}
Cho $U(R)$ là tập các phần tử khả nghịch của một vành $R$ trong $\mathsf{CRing}_{\mathrm{fp}}$. Chỉ ra rằng $U$ là một tiền bó biểu diễn được trên site Zariski, với vật $\mathbb{Z}[x_1, x_2]/(x_1 x_2 - 1)$, và suy ra rằng $U$ là một bó. So sánh với @prop:yon-ring-units.
:::

::: exercise exr:gtop-idempotent-ring {level=2}
Cho $e$ là một phần tử lũy đẳng của một vành $R$. Chỉ ra rằng $R[1/e]$ và $R[1/(1-e)]$ phủ $R$, và rằng vành $R[1/(e(1-e))]$ là vành không. Từ @lem:gtop-zariski-glue, hãy suy ra rằng $R \cong R[1/e] \times R[1/(1-e)]$.
:::

::: exercise exr:gtop-lean-intersection {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng giao của hai sàng phủ là một sàng phủ. Hãy dùng các tiên đề `GrothendieckTopology.transitive` và `GrothendieckTopology.pullback_stable` và các bổ đề của Mathlib về sàng, nhưng không dùng `GrothendieckTopology.intersection_covering`.
:::

::: exercise exr:gtop-omega {level=3}
Cho $P$ là tập các số tự nhiên với thứ tự ngược lại, sao cho ${\downarrow} n = \{m : m \ge n\}$. Chỉ ra rằng các sàng khác rỗng tạo thành một tôpô trên $P$, và rằng tôpô này không phải là $J_X$ với bất kỳ $X \subseteq P$ nào. Hãy tìm một tôpô thứ hai không phải là một $J_X$.
:::

::: exercise exr:gtop-frame-iff {level=3}
Cho $L$ là một dàn đầy đủ. Chỉ ra rằng các sàng $S$ trên $a$ với $\bigvee S = a$ tạo thành một tôpô trên $L$ khi và chỉ khi $L$ là một khung. Hãy tìm bước của @prop:gtop-join-topology không còn đúng trong dàn $M_3$ của @ex:gtop-frames.
:::

::: exercise exr:gtop-finset {level=3}
Cho $\mathsf{FinSet}$ là phạm trù các tập con hữu hạn của một tập vô hạn đếm được, với mọi ánh xạ. Chỉ ra rằng một sàng phủ $c$ trong tôpô chính tắc khi và chỉ khi các thành viên của nó là toàn ánh đồng thời lên $c$, tức là hợp các ảnh của chúng là $c$.
:::

::: exercise exr:gtop-frame-of-topologies {level=4 source=johnstone2002}
Chỉ ra rằng các tôpô trên một phạm trù nhỏ $\mathcal{C}$ tạo thành một khung. Theo @prop:gtop-lattice, chúng tạo thành một dàn đầy đủ. Hãy làm theo các bước sau.

1. Cho $J$ và $J_k$, với $k \in K$, là các tôpô, và cho $L = \bigvee_k (J \wedge J_k)$. Chỉ ra rằng $L \le J \wedge \bigvee_k J_k$ đúng trong mỗi dàn đầy đủ, nên chỉ còn phải chỉ ra $J \wedge \bigvee_k J_k \le L$.
2. Cho $Q(c)$ là tập các sàng $S$ trên $c$ sao cho $f^* S \cup T \in L(d)$ với mỗi mũi tên $f \colon d \to c$ và mỗi $T \in J(d)$. Chỉ ra rằng $Q$ là một tôpô và rằng $J_k \le Q$ với mỗi $k$.
3. Kết luận rằng mỗi $S \in J(c)$ với $S \in \bigl(\bigvee_k J_k\bigr)(c)$ nằm trong $L(c)$.
:::

## Cùng trao đổi

1. *Giảng lại.* Hãy giải thích cho một người bạn đã biết các phủ mở vì sao một sàng, chứ không phải một họ, là khái niệm phủ đúng. Hãy dùng ví dụ về hai họ có cùng một sàng.
2. Trong Mục 2.6, một tôpô lớn hơn có ít bó hơn. Đó là một mất mát hay một lợi ích? Hãy thảo luận với các ví dụ về đồ thị và về $\mathsf{FinInj}$.
3. Dự án: Hãy mở rộng gói `examples/F10/sites` để đếm các tôpô trên mọi vị nhóm có ba phần tử, và tìm xem tôpô nào trong số đó là tôpô nguyên tử.
