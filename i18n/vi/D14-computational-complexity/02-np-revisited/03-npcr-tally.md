---
title: "Tập đơn ký hiệu và thời gian hàm mũ"
source: content/D14-computational-complexity/02-np-revisited/03-npcr-tally.md
source_hash: "aea753af"
translator: agent
reviewed_by: ""
---

Những tập nào trong $\mathrm{NP}$ có ít từ? Trường hợp cực đoan là một tập có không quá một từ với mỗi độ dài.

::: definition def:npcr-tally (Tập đơn ký hiệu và tập thưa) {lean="none: chưa có trong Mathlib"}
Một tập $U \subseteq \{0, 1\}^*$ là một [[tally-set|**tập đơn ký hiệu**]] (tally set) nếu mỗi từ của nó có dạng $1^m$. Một tập $S$ là một [[sparse-set|**tập thưa**]] nếu có một đa thức $p$ sao cho với mỗi $n$, tập $S$ có không quá $p(n)$ từ có độ dài không vượt quá $n$.
:::

Một tập đơn ký hiệu là một tập các số tự nhiên $m$, mỗi số được viết bằng $m$ nét gạch. Cách viết nhị phân của các số này ngắn hơn nhiều, chỉ có khoảng $\log m$ chữ số. Vậy thời gian đa thức với $1^m$ là thời gian hàm mũ với $\operatorname{bin}(m)$. Nhận xét này là của R. V. Book [@book1974].

::: theorem thm:npcr-tally (Các tập đơn ký hiệu trong NP) {lean="none: chưa có trong Mathlib"}
Ta có $\mathrm{E} = \mathrm{NE}$ khi và chỉ khi mỗi tập đơn ký hiệu trong $\mathrm{NP}$ đều thuộc $\mathrm{P}$.
:::

::: proof
*Chiều thứ nhất.* Giả sử $\mathrm{E} = \mathrm{NE}$, và cho $U$ là một tập đơn ký hiệu trong $\mathrm{NP}$. Có một máy không tất định $N$ quyết định $U$ trong thời gian $q(m)$ với một đa thức $q$ (@sec:tihi-ntime). Đặt $A = \{ \operatorname{bin}(m) : m \geq 1, \ 1^m \in U \}$. Một máy không tất định cho $A$ bác bỏ các từ không phải là cách viết nhị phân như vậy. Nếu $w = \operatorname{bin}(m)$ có độ dài $n$, máy viết $1^m$ rồi chạy $N$. Vì $m < 2^n$, việc này mất $2^{O(n)}$ bước. Vậy $A \in \mathrm{NE} = \mathrm{E}$, và có một máy tất định $M$ quyết định $A$ trong không quá $c \, 2^{cn}$ bước. Để quyết định $U$, ta bác bỏ mỗi từ có chứa chữ số $0$, và một bảng cho câu trả lời với từ rỗng. Với $1^m$ mà $m \geq 1$, ta đếm để tìm $\operatorname{bin}(m)$, từ này có $n \leq 1 + \log m$ chữ số, rồi chạy $M$. Việc này mất không quá $c \, 2^{cn} \leq c \, (2m)^c$ bước, do đó $U \in \mathrm{P}$.

*Chiều thứ hai.* Giả sử mỗi tập đơn ký hiệu trong $\mathrm{NP}$ đều thuộc $\mathrm{P}$, và cho $A \in \mathrm{NE}$. Ta không được làm mất các chữ số không ở đầu một từ, nên ta viết một chữ số $1$ vào trước từ đó. Với một từ $x$, gọi $m(x)$ là số có cách viết nhị phân là $1x$. Các từ khác nhau có các số khác nhau, và $2^{|x|} \leq m(x) < 2^{|x| + 1}$. Đặt
$$ U_A = \{ 1^{m(x)} : x \in A \} . $$ {#eq:npcr-tally-set}
Một máy không tất định quyết định $A$ trong $2^{O(|x|)}$ bước. Với $1^m$ mà $m \geq 1$, ta tìm $x$ có $m(x) = m$ rồi chạy máy này. Thời gian là đa thức theo $m$. Vậy $U_A$ thuộc $\mathrm{NP}$, và theo giả thiết tập này thuộc $\mathrm{P}$. Bây giờ ta quyết định $A$: với $x$, viết $1^{m(x)}$ trong $2^{O(|x|)}$ bước, rồi chạy máy cho $U_A$, máy này mất thời gian đa thức theo $2^{|x| + 1}$. Vậy $A \in \mathrm{E}$.
:::

Giả sử $\mathrm{E} \neq \mathrm{NE}$. Khi đó có một tập đơn ký hiệu trong $\mathrm{NP}$ mà không thuộc $\mathrm{P}$. Nếu $\mathrm{P} = \mathrm{NP}$, thì $\mathrm{E} = \mathrm{NE}$. Vậy đây là một dạng mạnh hơn của bước chuyển từ @prop:tihi-padding, và với các tập đơn ký hiệu thì chiều ngược lại cũng đúng. Cả hai chiều đều tương đối hóa được: chứng minh chỉ chạy các máy trên những từ dài hơn hoặc ngắn hơn.

::: example ex:npcr-tally (Các hợp số viết bằng nét gạch)
Cho $U$ là tập các từ $1^m$ mà $m$ là hợp số. Trong thời gian đa thức theo $m$, ta thử được mọi $d < m$, nên $U \in \mathrm{P}$. Khi đó chứng minh trên nói rằng tập các cách viết nhị phân của các hợp số thuộc $\mathrm{E}$: với một cách viết có độ dài $n$, ta thử tới $2^n$ ước. Tập này thậm chí thuộc $\mathrm{P}$, theo một định lý của M. Agrawal, N. Kayal và N. Saxena [@agrawal2004], nhưng tập đơn ký hiệu không cho thấy được điều đó.
:::

Một tập đơn ký hiệu trong $\mathrm{NP}$ mà không thuộc $\mathrm{P}$ thì nằm giữa $\mathrm{P}$ và các tập NP-đầy đủ, vì không tập thưa nào là NP-khó, trừ khi $\mathrm{P} = \mathrm{NP}$ (@sec:npcr-sparse). Vậy giả thiết $\mathrm{E} \neq \mathrm{NE}$ cho ta những tập cụ thể nằm ở giữa.

::: check chk:npcr-tally
1. Với từ $x$ nào thì $m(x) = 13$? Từ $x$ nào có $m(x) = 1$?
2. Chiều thứ nhất dùng việc $M$ là máy tất định ở chỗ nào?
3. Mỗi tập con của một tập thưa có là tập thưa không? Phần bù của một tập thưa có là tập thưa không?
:::
