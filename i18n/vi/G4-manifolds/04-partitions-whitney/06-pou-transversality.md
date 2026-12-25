---
title: Đồng luân và tính hoành
source: content/G4-manifolds/04-partitions-whitney/06-pou-transversality.md
source_hash: "64cd5767"
translator: agent
reviewed_by: ""
---

Hai đường cong trong mặt phẳng có thể cắt nhau tại một điểm, hoặc tiếp xúc nhau tại đó. Một chỗ cắt nhau vẫn còn sau khi ta đẩy nhẹ một đường cong, còn một chỗ tiếp xúc thì không: một cú đẩy nhẹ hoặc làm mất điểm gặp nhau, hoặc tách nó thành hai chỗ cắt nhau. Tính hoành là dạng tổng quát của sự cắt nhau. Mục này định nghĩa tính hoành, chỉ ra rằng nó cho ta các đa tạp con, và dùng định lý Sard để chỉ ra rằng hầu hết mọi thành viên của một họ ánh xạ đều hoành.

## Đồng luân trơn

G1 đã định nghĩa một đồng luân là một ánh xạ liên tục $H \colon X \times [0, 1] \to Y$ (@def:fsp-homotopy). Với ánh xạ trơn, ta muốn có một đồng luân trơn. Để vẫn ở trong các đa tạp không có biên, ta cho thời gian chạy trên toàn bộ $\mathbb{R}$.

::: definition def:pou-smooth-homotopy (Đồng luân trơn)
Cho $F, G \colon M \to N$ là các ánh xạ trơn. Một **đồng luân trơn** từ $F$ đến $G$ là một ánh xạ trơn $H \colon M \times \mathbb{R} \to N$ với $H(p, 0) = F(p)$ và $H(p, 1) = G(p)$ với mọi $p \in M$. Các ánh xạ $F$ và $G$ là **đồng luân trơn** với nhau khi có một đồng luân trơn từ $F$ đến $G$. Ta viết $H_t = H(\cdot, t)$.
:::

::: lean def:pou-smooth-homotopy
:::

Các giá trị của $H$ với $t$ nằm ngoài $[0, 1]$ không đóng vai trò gì, và ta có thể làm cho chúng là hằng. Với hàm bậc thang trơn $h$ của @eq:pou-step, ánh xạ $\tilde{H}(p, t) = H\big( p, h(3t - 1) \big)$ lại là một đồng luân trơn từ $F$ đến $G$. Nó bằng $F$ khi $t \le 1/3$ và bằng $G$ khi $t \ge 2/3$, nên nó dừng gần hai đầu mút của $[0, 1]$. Với các đồng luân như vậy, quan hệ đồng luân trơn là một quan hệ tương đương (@exr:pou-homotopy-relation): hai đồng luân dừng ở các đầu mút có thể nối lại thành một ánh xạ trơn.

Hai ánh xạ $F, G \colon M \to \mathbb{R}^k$ đồng luân trơn với nhau qua $H(p, t) = (1 - t) F(p) + t G(p)$. Với ánh xạ vào một mặt cầu, công thức này có thể đi ra ngoài mặt cầu, và có những ánh xạ từ $S^n$ vào chính nó không đồng luân trơn với nhau. @sec:pou-degree-mod-2 tìm ra một bất biến phân biệt được chúng.

## Ánh xạ hoành

Cho $Z$ là một đa tạp con nhúng của $N$ (@def:sie-embedded-submanifold). Với $q \in Z$, không gian tiếp xúc $T_qZ$ là một không gian con của $T_qN$.

::: definition def:pou-transverse (Ánh xạ hoành)
Một ánh xạ trơn $F \colon M \to N$ là **hoành** với một đa tạp con nhúng $Z \subseteq N$ khi
$$ dF_p(T_pM) + T_{F(p)}Z = T_{F(p)}N \qquad \text{với mỗi } p \in F^{-1}(Z) . $$ {#eq:pou-transverse}
Ta viết $F \pitchfork Z$. Hai đa tạp con nhúng $M, Z$ của $N$ là hoành với nhau khi phép bao hàm của $M$ hoành với $Z$, tức là $T_qM + T_qZ = T_qN$ tại mỗi $q \in M \cap Z$.
:::

::: lean def:pou-transverse
:::

Điều kiện chỉ liên quan đến các điểm của $F^{-1}(Z)$. Nếu $F(M)$ không gặp $Z$ thì $F \pitchfork Z$. Ba ví dụ sau cho thấy phạm vi của định nghĩa.

1. Nếu $Z = \{ q \}$ là một điểm thì $T_qZ = 0$, và $F \pitchfork \{ q \}$ nghĩa là $dF_p$ là toàn ánh tại mỗi $p \in F^{-1}(q)$. Vậy $F$ hoành với $\{ q \}$ khi và chỉ khi $q$ là một giá trị chính quy của $F$.
2. Nếu $\dim M + \dim Z < \dim N$ thì tổng trong @eq:pou-transverse có số chiều nhiều nhất là $\dim M + \dim Z$, và số này quá nhỏ. Vậy $F \pitchfork Z$ chỉ khi $F(M)$ không gặp $Z$. Hai đường cong trong $\mathbb{R}^3$ hoành với nhau chỉ khi chúng rời nhau.
3. Trong $\mathbb{R}^2$, cho $Z$ là trục $x$ và $M_c$ là parabol $y = x^2 - c$. Với $c > 0$, chúng gặp nhau tại $(\pm \sqrt{c}, 0)$, nơi tiếp tuyến của $M_c$ có hệ số góc $\pm 2\sqrt{c} \ne 0$. Vậy hai đường thẳng sinh ra $\mathbb{R}^2$, và giao điểm là hoành. Với $c = 0$, chúng tiếp xúc nhau tại $\mathbf{0}$ với cùng một tiếp tuyến, và chúng không hoành với nhau. Với $c < 0$, chúng rời nhau, nên chúng hoành với nhau. @fig:pou-transverse vẽ ba trường hợp này.

::: figure fig:pou-transverse {fig=g4-pou-transverse width=1.0}
Trục $x$, tức là $Z$, và parabol $M_c$: $y = x^2 - c$. (a) Với $c = 0.6$, hai đường cong cắt nhau tại hai điểm, một cách hoành, với các tiếp tuyến được vẽ. (b) Với $c = 0$, chúng tiếp xúc nhau tại $\mathbf{0}$, với một tiếp tuyến chung: không hoành. (c) Với $c = -0.4$, chúng rời nhau, và do đó hoành. Một thay đổi nhỏ của $c$ biến trường hợp (b) thành trường hợp (a) hoặc trường hợp (c), nhưng giữ nguyên các trường hợp (a) và (c).
:::

## Nghịch ảnh của một đa tạp con

Chương 3 đã chứng minh rằng nghịch ảnh của một giá trị chính quy là một đa tạp con (@thm:sie-regular-level-set). Theo ví dụ 1, một giá trị chính quy là một điểm mà ánh xạ hoành với nó. Định lý mở rộng từ điểm sang đa tạp con.

::: proposition prop:pou-transversality (Nghịch ảnh qua ánh xạ hoành) {lean="none: chứng minh cần định lý tập mức chính quy, mà thư viện này chưa phát biểu"}
Cho $F \colon M \to N$ là ánh xạ trơn và hoành với một đa tạp con nhúng $Z \subseteq N$ có đối chiều $k$. Khi đó $F^{-1}(Z)$ là một đa tạp con nhúng của $M$ có đối chiều $k$, hoặc là tập rỗng. Không gian tiếp xúc của nó tại $p$ là $dF_p^{-1}\big( T_{F(p)}Z \big)$.
:::

::: proof
Cho $p \in F^{-1}(Z)$ và $q = F(p)$. Theo các bản đồ lát cắt của Chương 3, gần $q$ thì $Z$ là tập không điểm của một phép ngập: có một tập mở $W \ni q$ và một phép ngập $\Phi \colon W \to \mathbb{R}^k$ với $Z \cap W = \Phi^{-1}(\mathbf{0})$ và $\ker d\Phi_q = T_qZ$. Trên tập mở $F^{-1}(W)$,
$$ F^{-1}(Z) \cap F^{-1}(W) = (\Phi \circ F)^{-1}(\mathbf{0}) . $$
Ta chứng minh $\mathbf{0}$ là một giá trị chính quy của $\Phi \circ F$. Tại một điểm $p'$ của tập này, với $q' = F(p')$, quy tắc dây chuyền cho $d(\Phi \circ F)_{p'} = d\Phi_{q'} \circ dF_{p'}$. Ánh xạ $d\Phi_{q'}$ là toàn ánh và triệt tiêu trên $T_{q'}Z$. Theo @eq:pou-transverse,
$$ d\Phi_{q'}\big( dF_{p'}(T_{p'}M) \big) = d\Phi_{q'}\big( dF_{p'}(T_{p'}M) + T_{q'}Z \big) = d\Phi_{q'}(T_{q'}N) = \mathbb{R}^k . $$
Vậy theo @thm:sie-regular-level-set, $F^{-1}(Z) \cap F^{-1}(W)$ là một đa tạp con nhúng có đối chiều $k$, với không gian tiếp xúc $\ker d(\Phi \circ F)_p = dF_p^{-1}(\ker d\Phi_q) = dF_p^{-1}(T_qZ)$. Là một đa tạp con nhúng là một tính chất địa phương, nên $F^{-1}(Z)$ là một đa tạp con nhúng.
:::

Hai đa tạp con hoành với nhau $M, Z \subseteq N$ gặp nhau theo một đa tạp con có số chiều $\dim M + \dim Z - \dim N$. Hai mặt hoành với nhau trong $\mathbb{R}^3$ gặp nhau theo các đường cong, và hai đường cong hoành với nhau trong mặt phẳng gặp nhau tại các điểm cô lập.

## Tính hoành là tổng quát

Tính hoành chỉ bị vi phạm do tình cờ, và một thay đổi nhỏ của ánh xạ sẽ loại bỏ sự tình cờ đó. Công cụ là định lý Sard, áp dụng cho một họ ánh xạ.

::: proposition prop:pou-parametric (Tính hoành trong một họ ánh xạ) {lean="none: chứng minh cần định lý Sard cho đa tạp, mà Mathlib không có"}
Cho $S$ là một đa tạp trơn, gọi là không gian tham số, và cho $F \colon M \times S \to N$ là ánh xạ trơn và hoành với một đa tạp con nhúng $Z \subseteq N$. Khi đó với mọi $s \in S$ nằm ngoài một tập có độ đo không, ánh xạ $F_s = F(\cdot, s) \colon M \to N$ hoành với $Z$.
:::

::: proof
Theo @prop:pou-transversality, $W = F^{-1}(Z)$ là một đa tạp con nhúng của $M \times S$. Cho $\pi \colon W \to S$ là phép chiếu. Theo @thm:pou-sard, các giá trị chính quy của $\pi$ là toàn bộ $S$ trừ đi một tập có độ đo không. Ta chứng minh $F_s \pitchfork Z$ với mỗi giá trị chính quy $s$ của $\pi$.

Cho $p \in F_s^{-1}(Z)$, nên $(p, s) \in W$, và cho $q = F(p, s)$ và $w \in T_qN$. Vì $F \pitchfork Z$, có $(v, e) \in T_pM \times T_sS$ và $z \in T_qZ$ với $w = dF(v, e) + z$. Vì $s$ là giá trị chính quy của $\pi$, có một vectơ $(u, e)$ tiếp xúc với $W$ tại $(p, s)$, và khi đó $dF(u, e) \in T_qZ$ theo @prop:pou-transversality. Vậy
$$ w = dF(v - u, 0) + \big( dF(u, e) + z \big) = d(F_s)_p(v - u) + z' , \qquad z' \in T_qZ . $$
Điều này đúng với mọi $w$, nên $F_s$ hoành với $Z$ tại $p$.
:::

Mệnh đề áp dụng được khi $F$ là một phép ngập, vì một phép ngập hoành với mọi đa tạp con. Với mọi ánh xạ trơn $f \colon M \to \mathbb{R}^k$, họ $F(p, \mathbf{s}) = f(p) + \mathbf{s}$, $\mathbf{s} \in \mathbb{R}^k$, là một phép ngập. Vậy với mỗi đa tạp con nhúng $Z \subseteq \mathbb{R}^k$, ánh xạ tịnh tiến $f + \mathbf{s}$ hoành với $Z$ với hầu hết mọi $\mathbf{s}$, và nói riêng với $\mathbf{s}$ nhỏ tùy ý. Với parabol của @fig:pou-transverse, $F(x, c) = (x, x^2 - c)$ là một phép ngập, và tham số xấu duy nhất là $c = 0$.

## Xấp xỉ, chỉ phát biểu

Các ánh xạ liên tục và các đồng luân liên tục có thể được thay bằng các ánh xạ và đồng luân trơn. Ta phát biểu kết quả và dẫn sang sách của Lee cho phần chứng minh, trong đó các xấp xỉ địa phương được dán lại với nhau bằng một phân hoạch đơn vị.

::: proposition prop:pou-approximation (Xấp xỉ Whitney) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $M$ và $N$ là các đa tạp trơn.

1. Mỗi ánh xạ liên tục $F \colon M \to N$ đồng luân với một ánh xạ trơn.
2. Nếu hai ánh xạ trơn $M \to N$ đồng luân với nhau thì chúng đồng luân trơn với nhau.
3. Mỗi ánh xạ trơn $F \colon M \to N$ đồng luân trơn với một ánh xạ trơn hoành với một đa tạp con nhúng $Z \subseteq N$ cho trước.
:::

Các chứng minh nằm trong [@lee2013, Theorems 6.26, 6.29 and 6.36]. Với ánh xạ vào $\mathbb{R}^k$, phần 3 chính là lập luận tịnh tiến ở trên, còn trong trường hợp tổng quát nó dùng một lân cận của $N$ trong một $\mathbb{R}^K$ nào đó co rút trơn được về $N$. Vậy các lớp đồng luân của ánh xạ liên tục trùng với các lớp đồng luân trơn của ánh xạ trơn, và một bất biến của đồng luân trơn là một bất biến của đồng luân.

::: check chk:pou-transversality
1. Ánh xạ $\mathbb{R} \to \mathbb{R}^2$, $t \mapsto (t, t^3 - t)$, có hoành với trục $x$ không? Còn $t \mapsto (t, t^2)$ thì sao?
2. Cho $Z$ là trục $z$ trong $\mathbb{R}^3$. Chứng tỏ rằng mặt cầu đơn vị $S^2$ hoành với $Z$, và tìm $S^2 \cap Z$.
3. Hai mặt phẳng qua $\mathbf{0}$ trong $\mathbb{R}^3$: khi nào chúng hoành với nhau?
:::
