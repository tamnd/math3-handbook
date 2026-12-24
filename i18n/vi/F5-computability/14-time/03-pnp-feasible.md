---
title: "Quyết định được nhưng không khả thi"
source: content/F5-computability/14-time/03-pnp-feasible.md
source_hash: "7adb8ead"
translator: agent
reviewed_by: ""
---

Không có hàm tính được nào chặn được thời gian của các lần chạy có dừng (@prop:halt-time-bound). Khi có một cận nằm trong đầu vào, tính dừng trở thành quyết định được, và chỉ khả thi nếu cận được viết trong hệ đơn phân.

Ta mã hóa một máy Turing $M$ bằng một từ $\langle M \rangle$ trên $\{ 0, 1 \}$ liệt kê các hàng của nó. Các hàng cho những trạng thái không bao giờ đạt tới không thay đổi gì, nên mọi máy đều có những mã dài tùy ý. Các từ trên $\{ 0, 1, \# \}$ được mã hóa bằng hai bit cho mỗi ký hiệu, điều này chỉ làm thời gian thay đổi một hệ số hằng. $\mathrm{bin}(t)$ là $t$ trong hệ nhị phân.

::: definition def:pnp-bounded-halting (Dừng bị chặn) {lean="none: định nghĩa dùng một cách mã hóa các máy thành từ, mà thư viện này chưa phát biểu"}
Ta gọi **bài toán dừng bị chặn** là tập
$$ \mathrm{BH} = \{ \langle M \rangle \# w \# 1^t : M \text{ halts on } w \text{ within } t \text{ steps} \} . $$
$\mathrm{BH}_2$ là cùng tập đó với $\mathrm{bin}(t)$ thay cho $1^t$.
:::

::: proposition prop:pnp-bounded-halting-decidable (Dừng bị chặn) {lean="none: chứng minh cần bài toán dừng bị chặn, mà thư viện này chưa phát biểu"}
Cho $m$ là độ dài của đầu vào.

1. Một máy có ba băng quyết định $\mathrm{BH}$ trong $O(m^2)$ bước, nên $\mathrm{BH} \in \mathrm{P}$.
2. $\mathrm{BH}_2$ là quyết định được, nhưng $\mathrm{BH}_2 \notin \mathrm{P}$.
:::

::: proof
1. Máy chép $w$ sang băng $2$, băng này đóng vai băng của $M$, giữ trạng thái của $M$ trên băng $3$, và dịch một con trỏ qua $1^t$ trên băng $1$. Với mỗi bước của $M$, nó tìm hàng trong $\langle M \rangle$ trong $O(m)$ bước, thực hiện hàng đó trên các băng $2$ và $3$, và đẩy con trỏ lên. Nó trả lời $1$ nếu $M$ dừng trước khi con trỏ rời khỏi khối, và $0$ trong trường hợp ngược lại. Có nhiều nhất $t \le m$ bước cần mô phỏng.
2. Một bộ đếm nhị phân thay cho con trỏ quyết định $\mathrm{BH}_2$. Giả sử một máy $D$ quyết định $\mathrm{BH}_2$ trong thời gian $q(m)$ với một đa thức $q$. Đặt $z(u) = u \# u \# 1 0^{|u|}$, từ này hỏi liệu máy được mã hóa bởi $u$ có dừng trên $u$ trong vòng $2^{|u|}$ bước hay không. Cho $N$ trên $u$ viết $z(u)$, có độ dài $3|u| + 3$, rồi chạy $D$ trên đó. $N$ chạy mãi mãi nếu $D$ trả lời $1$ và dừng nếu nó trả lời $0$, nên khi dừng nó tốn nhiều nhất $p(|u|)$ bước với một đa thức $p$. Lấy một mã $u$ của $N$ với $p(|u|) < 2^{|u|}$. Nếu $D$ trả lời $1$ trên $z(u)$, thì $z(u) \in \mathrm{BH}_2$ và $N$ dừng trên $u$, nhưng $N$ chạy mãi mãi. Nếu $D$ trả lời $0$, thì $N$ dừng trên $u$ trong vòng $p(|u|) < 2^{|u|}$ bước, nên $z(u) \in \mathrm{BH}_2$. Cả hai trường hợp đều không thể xảy ra.
:::

Chứng minh này là lập luận chéo của @thm:halt-halting có thêm một đồng hồ (@fig:pnp-hierarchy). Với các máy tự đếm số bước của chính mình, Hartmanis và Stearns biến nó thành định lý phân cấp thời gian của D14 [@hartmanis1965].

::: figure fig:pnp-hierarchy {fig=f5-pnp-hierarchy width=1.0}
Máy $N$ trong chứng minh rằng $\mathrm{BH}_2 \notin \mathrm{P}$, vẽ giống @fig:halt-diagonal. Cả hai câu trả lời của $D$ trên $z(u)$ đều sai tại mã $u$ của $N$.
:::

Một tập nằm ngoài P không nhất thiết trông giả tạo. Số học Presburger là quyết định được (@thm:pa-presburger-complete), nhưng mọi thủ tục quyết định cho nó đều chậm.

::: theorem thm:pnp-fischer-rabin (Fischer và Rabin, chỉ phát biểu) {lean="none: sách phát biểu kết quả này mà không chứng minh"}
Có một $c > 0$ sao cho mọi máy Turing quyết định $\mathfrak{N}_+ \models \sigma$ với các câu $\sigma$ của $\mathcal{L}_+$ (@def:pa-presburger) đều tốn hơn $2^{2^{c n}}$ bước trên một câu nào đó độ dài $n$, với mọi $n$ đủ lớn [@fischer1974].
:::

## Phép đoán

Một tập c.e. đòi hỏi một $y$ nào đó trong một quan hệ quyết định được (@thm:cenum-equivalent-forms, dạng 4). NP đòi hỏi một $y$ ngắn và một phép kiểm tra nhanh.

::: definition def:pnp-np (NP)
Một *bộ kiểm chứng* cho $A \subseteq \{ 0, 1 \}^*$ là một máy $V$ cùng với một đa thức $p$. Nó quyết định một tập các từ $x \# y$ trong thời gian đa thức, và $x \in A$ đúng khi $V$ trả lời $1$ trên $x \# y$ với một $y \in \{ 0, 1 \}^*$ nào đó có $|y| \le p(|x|)$. NP là lớp các tập có một bộ kiểm chứng, và coNP là lớp các phần bù của chúng. $A \le_p B$ nếu một hàm $f$ tính được trong thời gian đa thức có $f(x) \in B$ đúng khi $x \in A$. Một tập $B \in \mathrm{NP}$ là *NP-đầy đủ* nếu $A \le_p B$ với mọi $A \in \mathrm{NP}$, và các tập coNP-đầy đủ được định nghĩa theo cùng cách.
:::

::: lean def:pnp-np
:::

::: proposition prop:pnp-np-sigma-one (NP là $\Sigma_1$ bị chặn) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Với $A \subseteq \{ 0, 1 \}^*$, các điều sau là tương đương.

1. $A \in \mathrm{NP}$.
2. Tồn tại một máy một băng $M$ và một đa thức $p$ sao cho $x \in A$ đúng khi $M$ dừng trên $x \# y$ trong vòng $p(|x|)$ bước với một $y$ nào đó có $|y| = p(|x|)$.
:::

::: proof
(1 ⇒ 2) Cho $V$ và $p_0$ là một bộ kiểm chứng cho $A$. Mã hóa một chứng chỉ $y = b_1 \cdots b_k$ bằng từ $y'$ bắt đầu bằng $1 b_1 \cdots 1 b_k\,0 0$ và có các số $0$ sau đó, cho tới một độ dài cố định $p(|x|) \ge 2 p_0(|x|) + 2$. $M$ trên $x \# y'$ đọc nhiều nhất $p_0(|x|) + 1$ cặp của $y'$. Nếu chúng chứa mã của một $y$ nào đó, nó chạy $V$ trên $x \# y$ và dừng nếu $V$ trả lời $1$. Trong trường hợp ngược lại, hoặc nếu $V$ trả lời $0$, nó chạy mãi mãi. $M$ không bao giờ đọc quá ô $2 p_0(|x|) + 2$ của $y'$, nên theo @thm:pnp-multitape một đa thức $p$ đủ lớn chặn được số bước của nó trên một băng.

(2 ⇒ 1) $V(x, y)$ trả lời $0$ nếu $|y| \ne p(|x|)$. Trong trường hợp ngược lại, nó chạy $M$ trên $x \# y$ với một bộ đếm cho $p(|x|)$ bước, và trả lời $1$ nếu $M$ đã dừng.
:::

::: check chk:pnp-feasible
1. Vì sao $1^t \mapsto \mathrm{bin}(t)$ tính được trong thời gian đa thức, còn ánh xạ ngược lại thì không?
2. Trong chứng minh rằng $\mathrm{BH}_2 \notin \mathrm{P}$, các mã dài tùy ý được dùng ở đâu?
3. Chứng minh của phần 2 có chỉ ra rằng bài toán dừng là không quyết định được không?
:::
