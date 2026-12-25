---
title: "Định lý phân cấp thời gian"
source: content/D14-computational-complexity/01-time-hierarchy/05-tihi-hierarchy.md
source_hash: "e5737195"
translator: agent
reviewed_by: ""
---

Lấy một bảng có một hàng cho mỗi máy $M_i$ và một cột cho mỗi từ, như trong @fig:tihi-diagonal. Mỗi giá trị của bảng cho biết máy có chấp nhận từ hay không. Nếu đổi mỗi giá trị trên đường chéo, ta được tập $\{ w : M_w \text{ không chấp nhận } w \}$, tập này khác với mọi hàng.

::: figure fig:tihi-diagonal {fig=d14-tihi-diagonal width=0.8}
Một góc của bảng cho năm máy và các mã của chúng, làm ví dụ. Một ô vuông tô đặc nghĩa là “chấp nhận”, và một ô vuông rỗng nghĩa là “không chấp nhận”. Các khung đánh dấu đường chéo, và hàng phía dưới có các giá trị ngược lại.
:::

Tập này hoàn toàn không quyết định được. Với một định lý về thời gian, máy đường chéo chạy mỗi máy với một đồng hồ, và nó chỉ cho câu trả lời ngược lại khi câu trả lời đến đúng hạn.

::: theorem thm:tihi-time-hierarchy (Phân cấp thời gian) {lean="none: Mathlib chưa có các lớp thời gian"}
Cho $f, g \colon \mathbb{N} \to \mathbb{N}$ với $f(n) \geq n + 1$. Giả sử $g$ dựng được theo thời gian và $f(n) \log f(n) = o(g(n))$. Khi đó $\mathrm{DTIME}(f) \subsetneq \mathrm{DTIME}(g)$. Đây là [[time-hierarchy-theorem|**định lý phân cấp thời gian**]].
:::

::: proof
Quan hệ bao hàm đúng vì $f(n) = O(g(n))$. Ta dựng một máy $D$ chạy trong thời gian $O(g(n))$ và quyết định một tập $B \notin \mathrm{DTIME}(f)$.

*Máy.* Trên một đầu vào $w$ có độ dài $n$, máy $D$ viết cặp $\langle w, w \rangle$ lên một băng làm việc trong $O(n)$ bước. Với băng này thay cho băng đầu vào, nó chạy máy phổ dụng $U$ của @cor:tihi-universal trong không quá $g(n)$ bước, với đồng hồ của @lem:tihi-clock. Nếu $U$ đã dừng và đã bác bỏ, thì $D$ chấp nhận $w$. Nếu $U$ đã chấp nhận hoặc nếu đồng hồ đã hết giờ, thì $D$ bác bỏ $w$. Vậy $D$ dừng trên mọi đầu vào trong vòng $O(g(n))$ bước, và tập $B$ mà nó quyết định thuộc $\mathrm{DTIME}(g)$.

*Không máy nhanh nào quyết định $B$.* Giả sử có một máy $M$ quyết định $B$ trong không quá $c_0 \, f(n)$ bước, với $c_0 \geq 1$. Gọi $u$ là mô tả của máy này. Với mỗi $j \geq 0$, từ $w = u10^j$ là một mã của $M$, và có độ dài $n = |u| + 1 + j$. Theo @eq:tihi-universal-cost, máy $U$ dừng trên $\langle w, w \rangle$ với câu trả lời của $M$ trên $w$, sau không quá
$$ c \, n + c_u \bigl( 1 + c_0 f(n) \log (c_0 f(n)) \bigr) \leq C \, f(n) \log f(n) $$
bước với mọi $n$ đủ lớn. Hằng số $C$ phụ thuộc vào $u$ và $c_0$, nhưng không phụ thuộc vào $j$. Vì $f(n) \log f(n) = o(g(n))$, có một $j$ sao cho vế phải nhỏ hơn $g(n)$. Với $j$ này đồng hồ không hết giờ, nên $D$ chấp nhận $w$ khi và chỉ khi $M$ bác bỏ $w$. Nhưng $D$ và $M$ quyết định cùng một tập $B$, mâu thuẫn.
:::

Thứ tự của các lựa chọn là quan trọng. Trước hết là máy $M$ và các hằng số $c_u$ và $c_0$. Sau đó ta mới lấy một mã dài của cùng máy ấy. Nếu chỉ có một mã, đồng hồ có thể hết giờ quá sớm.

::: example ex:tihi-own-code (Máy đường chéo trên mã của chính nó)
Bản thân $D$ cũng là một máy, nên nó có các mã $w = u10^j$ của riêng nó. Máy $D$ làm gì trên một từ như vậy? Máy $U$ bắt đầu mô phỏng $D$ trên $w$. Nếu $U$ kết thúc trước khi đồng hồ hết giờ với một câu trả lời nào đó, thì $D$ sẽ cho câu trả lời ngược lại trên $w$. Nhưng $U$ cho đúng câu trả lời mà $D$ cho trên $w$. Vậy đồng hồ hết giờ với mọi $j$, và $D$ bác bỏ mọi mã của chính nó. Lý do rất đơn giản: $D$ dành khoảng $g(n)$ bước để chạy $U$, nên $U$ cần nhiều hơn $g(n)$ bước để mô phỏng $D$.
:::

Chẳng hạn, ta có $\mathrm{DTIME}(n^2) \neq \mathrm{DTIME}(n^{2.01})$, nếu ta làm tròn cận sau thành một cận dựng được. Vậy bên trong $\mathrm{P}$ không có số mũ lớn nhất (@exr:tihi-p-not-fixed).

## P và EXP

::: definition def:tihi-exp (Thời gian hàm mũ) {lean="none: Mathlib chưa có các lớp thời gian"}
$$ \mathrm{E} = \bigcup_{c \geq 1} \mathrm{DTIME}(2^{cn}) , \qquad \mathrm{EXP} = \bigcup_{k \geq 1} \mathrm{DTIME}(2^{n^k}) . $$
[[complexity-class-exp|**Lớp EXP**]] là lớp các tập mà một máy quyết định trong thời gian $2^{p(n)}$ với một đa thức $p$.
:::

Lớp $\mathrm{E}$ nhỏ hơn $\mathrm{EXP}$ (@exr:tihi-e-exp). Lớp $\mathrm{EXP}$ đóng với các phép quy dẫn trong thời gian đa thức, vì $2^{q(p(n))}$ lại là một cận có dạng này với các đa thức $p$ và $q$. Nhưng lớp $\mathrm{E}$ thì không (@exr:tihi-e-not-closed).

::: corollary cor:tihi-p-exp (P khác EXP) {lean="none: Mathlib chưa có các lớp thời gian"}
Ta có $\mathrm{P} \subsetneq \mathrm{EXP}$.
:::

::: proof
Ta có $\mathrm{P} \subseteq \mathrm{DTIME}(2^n)$. Hàm $4^n = 2^n \cdot 2^n$ dựng được theo thời gian theo @prop:tihi-constructible, và $2^n \log 2^n = n \, 2^n = o(4^n)$. Theo @thm:tihi-time-hierarchy, có một tập thuộc $\mathrm{DTIME}(4^n)$ mà không thuộc $\mathrm{DTIME}(2^n)$. Tập này thuộc $\mathrm{EXP}$ và không thuộc $\mathrm{P}$.
:::

Tập $B$ của chứng minh trông có vẻ nhân tạo. Nhưng một câu hỏi tự nhiên cũng khó như vậy: một máy có chấp nhận trong một thời gian cho trước, viết ở dạng nhị phân, hay không? Một tập $K$ là *đầy đủ cho* $\mathrm{EXP}$, hay EXP-đầy đủ, nếu $K \in \mathrm{EXP}$ và $A \le_p K$ với mỗi $A \in \mathrm{EXP}$.

::: proposition prop:tihi-exp-complete (Một tập EXP-đầy đủ) {lean="none: Mathlib chưa có các lớp thời gian"}
Tập
$$ K_{\mathrm{EXP}} = \{ \langle \langle \alpha, x \rangle, \operatorname{bin}(t) \rangle : M_\alpha \text{ chấp nhận } x \text{ trong vòng } t \text{ bước} \} $$
là EXP-đầy đủ, và không thuộc $\mathrm{P}$.
:::

::: proof
*Tập này thuộc $\mathrm{EXP}$.* Gọi $m$ là độ dài của đầu vào. Khi đó $t < 2^m$ và $|\alpha| \leq m$. Một máy mô phỏng trực tiếp $M_\alpha$ trên $x$ trong $t$ bước. Nó giữ mọi băng của $M_\alpha$ nối tiếp nhau trên một băng làm việc, mỗi băng với $2t + 1$ ô mà $M_\alpha$ có thể tới. Với một bước, nó đi qua các ô này một lần cho mỗi băng và tra trong bảng $\alpha$. Việc này tốn không quá $p(m) \, t$ bước với một đa thức $p$. Vậy toàn bộ phép mô phỏng tốn không quá $p(m) \, t^2 \leq p(m) \, 4^m$ bước, và tập này thậm chí thuộc $\mathrm{E}$.

*Mọi tập trong $\mathrm{EXP}$ quy dẫn được về nó.* Giả sử $M_\alpha$ quyết định $A$ trong thời gian $c \, 2^{n^k}$. Chọn một số nguyên $a$ với $2^a \geq c$, và đặt $q(n) = n^k + a$. Ánh xạ $x \mapsto \langle \langle \alpha, x \rangle, 1 \, 0^{q(|x|)} \rangle$ có phần thứ hai là cách viết nhị phân của $2^{q(n)} \geq c \, 2^{n^k}$. Vậy $x \in A$ khi và chỉ khi ảnh thuộc $K_{\mathrm{EXP}}$. Cách viết nhị phân đó chỉ có $q(n) + 1$ chữ số, nên một máy viết được ảnh trong thời gian đa thức.

*Tập này không thuộc $\mathrm{P}$.* Nếu nó thuộc $\mathrm{P}$, thì mỗi tập của $\mathrm{EXP}$ cũng thuộc $\mathrm{P}$ theo @prop:npc-p-closed. Điều này sai theo @cor:tihi-p-exp.
:::

Trong bài toán dừng bị chặn của F5 (@prop:pnp-bounded-halting-decidable), thời gian được viết ở dạng đơn phân, là từ $1^t$, và tập này thuộc $\mathrm{P}$. Ở dạng nhị phân, đầu vào ngắn hơn theo cấp hàm mũ. Ta không biết các bài toán NP-đầy đủ của D12 có khó hay không, nhưng với $K_{\mathrm{EXP}}$ ta biết là khó.

## Đường chéo cần những gì

Chứng minh của @thm:tihi-time-hierarchy dùng bốn sự kiện về các máy.

1. Có một danh sách mọi máy, và mỗi máy có trong danh sách này với các mã có mọi độ dài đủ lớn.
2. Một máy $U$ mô phỏng mọi máy đó trong phạm vi cận @eq:tihi-universal-cost, và hằng số $c_u$ của nó như nhau với mọi mã của một máy.
3. Cận $g$ tính được trong chính thời gian của nó, nên có một đồng hồ.
4. Câu trả lời của một máy có thể đổi thành câu trả lời ngược lại: đổi chỗ $q_{\mathrm{acc}}$ và $q_{\mathrm{rej}}$.

Khoảng cách giữa $f$ và $g$ đến từ sự kiện thứ hai. Với bộ nhớ, một phép mô phỏng chỉ tốn thêm một hệ số hằng số, và trong Chương 3 điều kiện $f = o(g)$ là đủ. Không thể bỏ sự kiện thứ ba, theo @sec:tihi-gap, còn sự kiện thứ tư sai với các máy biết đoán.

Chứng minh chạy máy $M$ mà không nhìn vào bên trong máy này. Vì vậy chứng minh vẫn đúng nếu mọi máy đều được dùng cùng một lời sấm, và Chương 9 cho thấy rằng không chứng minh nào thuộc loại này quyết định được $\mathrm{P} = \mathrm{NP}$ đúng hay sai.

::: check chk:tihi-hierarchy
1. Với những cặp cận nào trong các cặp $(n^2, n^2 \log n)$, $(n^2, n^2 \log^2 n)$, $(2^n, 2^{n+5})$ thì @thm:tihi-time-hierarchy cho thấy hai lớp khác nhau? Hãy coi các giá trị làm tròn là dựng được.
2. Vì sao máy $D$ bác bỏ khi đồng hồ hết giờ? Chứng minh có còn đúng không nếu khi đó nó chấp nhận?
3. Chỉ ra rằng $K_{\mathrm{EXP}} \in \mathrm{E}$ và rằng $\mathrm{E}$ có một tập EXP-đầy đủ. Điều này có mâu thuẫn với $\mathrm{E} \neq \mathrm{EXP}$ không?
:::
