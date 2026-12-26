---
title: "Các lớp có lời sấm"
source: content/D14-computational-complexity/04-polynomial-hierarchy/04-phie-oracles.md
source_hash: "2a0a969b"
translator: agent
reviewed_by: ""
---

F5 cho máy một lời sấm: một tập $A$ mà máy có thể đặt câu hỏi về tập ấy, và mỗi câu hỏi được trả lời trong một bước (@def:ahier-oracle, @sec:pnp-relativize). Ở đây ta cố định các chi tiết quan trọng đối với thời gian.

## Máy có lời sấm

::: definition def:phie-relativized (Các lớp có lời sấm) {lean="none: Mathlib chưa có các lớp thời gian"}
Một *máy có lời sấm* là một máy của @def:tihi-machine có thêm một băng, gọi là *băng câu hỏi*, và thêm ba trạng thái $q_?$, $q_{\mathrm{yes}}$ và $q_{\mathrm{no}}$. Băng câu hỏi có các ô $0, 1, 2, \dots$, lúc đầu trống, và đầu đọc của băng này viết và dịch chuyển như trên một băng làm việc. Một bước dịch sang bên trái ô $0$ không có tác dụng gì. Cho $A \subseteq \{0, 1\}^*$ là lời sấm. *Câu hỏi* là từ nằm trong các ô từ ô $0$ cho tới trước ô trống đầu tiên. Từ $q_?$, trong một bước máy chuyển sang $q_{\mathrm{yes}}$ nếu câu hỏi thuộc $A$, và sang $q_{\mathrm{no}}$ nếu câu hỏi không thuộc $A$. Cũng trong bước đó, băng câu hỏi trở nên trống và đầu đọc của băng này về ô $0$.

1. Lớp $\mathrm{P}^A$ là lớp các tập mà một máy tất định có lời sấm $A$ quyết định trong thời gian $p(n)$, với một đa thức $p$. Lớp $\mathrm{NP}^A$ được định nghĩa như vậy cho các máy không tất định có lời sấm $A$ (@def:tihi-ntime), trong đó mọi nhánh đều dừng trong thời gian $p(n)$.
2. Với một lớp $\mathcal{C}$ các tập, $\mathrm{P}^{\mathcal{C}}$ là hợp của các lớp $\mathrm{P}^A$ với $A \in \mathcal{C}$. Lớp $\mathrm{NP}^{\mathcal{C}}$ được định nghĩa theo cùng cách, và $\mathrm{coNP}^{\mathcal{C}}$ là lớp các phần bù của những tập trong $\mathrm{NP}^{\mathcal{C}}$.
3. Một tập $B$ *quy dẫn được về $A$ trong thời gian đa thức*, viết là $B \leq_T^p A$, nếu $B \in \mathrm{P}^A$.
:::

Đó là [[oracle-complexity-class|**các lớp có lời sấm**]] và [[polynomial-time-turing-reduction|**phép quy dẫn Turing trong thời gian đa thức**]]. Phép quy dẫn này là $\leq_T$ của F5 (@def:ahier-turing-reducible) với một cận thời gian đa thức.

Một máy có cận thời gian $p(n)$ chỉ hỏi những câu hỏi có độ dài không vượt quá $p(n)$, và số câu hỏi nhiều nhất là $p(n)$.

::: proposition prop:phie-oracle-rules (Các quy tắc cho lời sấm) {lean="none: Mathlib chưa có các lớp thời gian"}
Cho $A$ và $B$ là các tập.

1. Ta có $\mathrm{P}^A = \mathrm{P}^{\overline{A}}$, và $\mathrm{P}^A$ đóng với phép lấy phần bù.
2. Nếu $A \leq_p B$, thì $\mathrm{P}^A \subseteq \mathrm{P}^B$ và $\mathrm{NP}^A \subseteq \mathrm{NP}^B$.
3. Nếu $A$ là đầy đủ cho $\mathrm{NP}$ đối với $\leq_p$, thì $\mathrm{P}^A = \mathrm{P}^{\mathrm{NP}}$ và $\mathrm{NP}^A = \mathrm{NP}^{\mathrm{NP}}$.
:::

::: proof
1. Một máy cho $\mathrm{P}^{\overline{A}}$ đổi vai trò của $q_{\mathrm{yes}}$ và $q_{\mathrm{no}}$ sau mỗi câu hỏi. Một máy cho phần bù đổi vai trò của $q_{\mathrm{acc}}$ và $q_{\mathrm{rej}}$.
2. Cho $f$ là phép quy dẫn, tính được trong thời gian $r(n)$. Trước mỗi câu hỏi $u$, máy mới chép $u$ sang một băng làm việc, tính $f(u)$ trên băng câu hỏi rồi hỏi từ này. Với cận thời gian $p$, có không quá $p(n)$ câu hỏi, và mỗi câu hỏi tốn thêm $O(r(p(n)) + p(n))$ bước.
3. Mỗi tập $C \in \mathrm{NP}$ thỏa mãn $C \leq_p A$, nên $\mathrm{P}^C \subseteq \mathrm{P}^A$ và $\mathrm{NP}^C \subseteq \mathrm{NP}^A$ theo Phần 2. Các quan hệ bao hàm còn lại đúng vì $A \in \mathrm{NP}$.
:::

## Một ví dụ với một lời sấm trong NP

::: example ex:phie-binary-search (Tìm kiếm nhị phân cho số độc lập)
Với lời sấm INDEPENDENT-SET, một máy đặt các câu hỏi “có phải $\alpha(G) \geq s$?” về một đồ thị có $n$ đỉnh. Máy giữ các giá trị còn có thể xảy ra trong một khoảng $[\mathit{lo}, \mathit{hi}]$, bắt đầu với $[0, n]$. Chừng nào $\mathit{lo} < \mathit{hi}$, máy hỏi với $s = \mathit{lo} + \lfloor (\mathit{hi} - \mathit{lo})/2 \rfloor + 1$. Sau câu trả lời “có”, máy đặt $\mathit{lo} = s$, và sau câu trả lời “không”, máy đặt $\mathit{hi} = s - 1$. Một khoảng có $v$ giá trị trở thành một khoảng có không quá $\lceil v/2 \rceil$ giá trị. Vậy sau không quá $\lceil \log (n + 1) \rceil$ câu hỏi, chỉ còn lại một giá trị, và đó là $\alpha(G)$.

Với chu trình 5 đỉnh, câu hỏi thứ nhất là “$\alpha \geq 3$?”, với câu trả lời “không”, và câu hỏi thứ hai là “$\alpha \geq 2$?”, với câu trả lời “có” (@fig:phie-oracle-tree). Lúc này $\mathit{lo} = \mathit{hi} = 2$.
:::

::: figure fig:phie-oracle-tree {fig=d14-phie-oracle-tree width=0.85}
Phép tìm kiếm nhị phân cho một đồ thị có $5$ đỉnh. Cạnh bên phải ở mỗi câu hỏi là câu trả lời “có”, và các lá là $6$ giá trị có thể có. Đường đi vẽ đậm là đường đi ứng với chu trình 5 đỉnh.
:::

Vậy tập các cặp $\langle G, k \rangle$ với $\alpha(G) = k$ thuộc $\mathrm{P}^{\mathrm{NP}}$.

## Các mức với một lời sấm

::: theorem thm:phie-oracle (Các mức với một lời sấm) {lean="none: Mathlib chưa có các lớp thời gian"}
Với mọi $k \geq 0$,
$$ \Sigma_{k+1}^p = \mathrm{NP}^{\Sigma_k^p} \qquad \text{và} \qquad \Pi_{k+1}^p = \mathrm{coNP}^{\Sigma_k^p} . $$
:::

Với $k = 1$, một máy quyết định phần bù của câu hỏi 4 trong @sec:phie-opening như sau. Máy đoán một mạch $D$ có ít cổng hơn, hỏi lời sấm “có một đầu vào $a$ với $D(a) \neq C(a)$ không?”, và chấp nhận nếu câu trả lời là “không”.

::: proof
Đẳng thức thứ hai suy ra từ đẳng thức thứ nhất bằng cách lấy phần bù. Với $k = 0$, lời sấm thuộc $\mathrm{P}$, và một máy tự trả lời mỗi câu hỏi trong thời gian đa thức, vì mỗi câu hỏi có độ dài đa thức. Vậy $\mathrm{NP}^{\mathrm{P}} = \mathrm{NP} = \Sigma_1^p$. Cho $k \geq 1$.

*Quan hệ $\Sigma_{k+1}^p \subseteq \mathrm{NP}^{\Sigma_k^p}$.* Cho $A \in \Sigma_{k+1}^p$. Như trong chứng minh của @thm:phie-collapse, có một đa thức $q$ và một tập $B \in \Pi_k^p$ sao cho $x \in A$ khi và chỉ khi $\langle x, y \rangle \in B$ với một từ $y$ nào đó có độ dài $q(|x|)$. Phần bù $\overline{B}$ thuộc $\Sigma_k^p$. Một máy không tất định có lời sấm $\overline{B}$ đoán $y$, viết $\langle x, y \rangle$ lên băng câu hỏi, hỏi, và chấp nhận khi và chỉ khi câu trả lời là “không”.

*Quan hệ $\mathrm{NP}^{\Sigma_k^p} \subseteq \Sigma_{k+1}^p$.* Cho $N$ là một máy không tất định có lời sấm $L \in \Sigma_k^p$, quyết định $A$ trong thời gian $p = p(n)$. Cho $L$ có đa thức không giảm $q$ và phần lõi $E$. Cho $c \in \{0, 1\}^p$ là một từ lựa chọn của $N$, và cho $a \in \{0, 1\}^p$ là một từ gồm *các câu trả lời được đoán*. Khi $c$ và $a$ cố định, một máy tất định chạy $N$ trên $x$ và trả lời câu hỏi thứ $j$ bằng $a_j$. Máy ngừng lại sau $p$ bước, và một lần chạy chưa dừng tới lúc đó thì không chấp nhận. Gọi $u_1, \dots, u_m$ là các câu hỏi của lần chạy này, với $m \leq p$ và $|u_j| \leq p$. Giả sử mọi câu trả lời được đoán đều đúng, tức là với mỗi $j \leq m$ ta có $a_j = 1$ khi và chỉ khi $u_j \in L$. Khi đó lần chạy là một nhánh của $N$ với lời sấm $L$. Vậy $x \in A$ khi và chỉ khi có $c$ và $a$ sao cho lần chạy chấp nhận và mọi câu trả lời được đoán đều đúng.

Mọi từ đứng sau lượng từ dưới đây có độ dài $r = q(p)$, và một phát biểu về $u_j$ chỉ đọc $q(|u_j|)$ chữ cái đầu tiên của mỗi từ. Việc này không thay đổi giá trị của phát biểu, như trong Phần 1 của @prop:phie-rules. Một *câu trả lời “có”*, $a_j = 1$, là đúng khi và chỉ khi
$$ \exists z_1^j \, \forall z_2^j \cdots \mathsf{Q} z_k^j \; \langle u_j, z_1^j \cdots z_k^j \rangle \in E , $$
với $k$ lượng từ bắt đầu bằng $\exists$. Một *câu trả lời “không”*, $a_j = 0$, là đúng khi và chỉ khi
$$ \forall w_1^j \, \exists w_2^j \cdots \overline{\mathsf{Q}} w_k^j \; \langle u_j, w_1^j \cdots w_k^j \rangle \notin E , $$
với $k$ lượng từ bắt đầu bằng $\forall$, trong đó $\overline{\mathsf{Q}}$ là lượng từ khác với $\mathsf{Q}$. Đặt các lượng từ của một câu trả lời “có” vào các vị trí $1, \dots, k$, và các lượng từ của một câu trả lời “không” vào các vị trí $2, \dots, k + 1$. Khi đó mọi lượng từ ở cùng một vị trí đều giống nhau: $\exists$ ở các vị trí lẻ và $\forall$ ở các vị trí chẵn. Các phát biểu có các biến rời nhau, nên ta có thể đưa các lượng từ ra phía trước, lần lượt từng vị trí. Ta được
$$ x \in A \iff \exists (c, a, Z_1) \, \forall Z_2 \, \exists Z_3 \cdots \mathsf{Q}' Z_{k+1} \; \Psi , $$
trong đó $Z_i$ gồm các từ $z_i^j$ với $i \leq k$ và các từ $w_{i-1}^j$ với $i \geq 2$, cho $j = 1, \dots, p$. Phần lõi $\Psi$ nói rằng lần chạy của $N$ với $c$ và $a$ chấp nhận, và rằng với mỗi $j \leq m$, điều kiện về $E$ của câu trả lời “có” hoặc của câu trả lời “không” được thỏa mãn, tùy theo $a_j$. Một máy kiểm tra việc này trong thời gian đa thức. Có $k + 1$ khối, bắt đầu bằng $\exists$, nên $A \in \Sigma_{k+1}^p$ theo Phần 1 của @prop:phie-rules.
:::

Vậy $\Sigma_2^p = \mathrm{NP}^{\mathrm{NP}}$, và theo Phần 3 của @prop:phie-oracle-rules ta cũng có $\Sigma_2^p = \mathrm{NP}^{\mathrm{SAT}}$.

::: definition def:phie-delta (Các lớp Delta) {lean="none: Mathlib chưa có các lớp thời gian"}
Với $k \geq 0$, đặt $\Delta_{k+1}^p = \mathrm{P}^{\Sigma_k^p}$.
:::

Vậy $\Delta_1^p = \mathrm{P}$ và $\Delta_2^p = \mathrm{P}^{\mathrm{NP}}$. Một máy có thể hỏi chính đầu vào của nó, và một máy tất định cũng là một máy không tất định, nên $\Sigma_k^p \subseteq \Delta_{k+1}^p \subseteq \Sigma_{k+1}^p$. Theo Phần 1 của @prop:phie-oracle-rules, $\Delta_{k+1}^p$ đóng với phép lấy phần bù, và do đó ta cũng có $\Pi_k^p \subseteq \Delta_{k+1}^p \subseteq \Pi_{k+1}^p$.

Với một tập $A$, *các mức đối với lời sấm $A$*, viết là $\Sigma_k^{p, A}$ và $\Pi_k^{p, A}$, được định nghĩa như trong @def:phie-hierarchy, với phần lõi thuộc $\mathrm{P}^A$ thay cho $\mathrm{P}$. Các chứng minh của mục này và của @sec:phie-levels tương đối hóa được. Vậy $\Sigma_{k+1}^{p, A} = \mathrm{NP}^{\Sigma_k^{p, A}}$, và @thm:phie-collapse đúng đối với $A$.

::: check chk:phie-oracles
1. Một máy hỏi các câu hỏi $u_1 = 01$ và $u_2 = 110$ theo thứ tự này. Máy cần ít nhất bao nhiêu bước, tính cả các bước đặt câu hỏi?
2. Trong chứng minh của @thm:phie-oracle với $k = 2$, khối nào chứa các từ $w_1^j$ của một câu trả lời “không”, và khối đó có loại lượng từ nào?
3. Vì sao $\mathrm{P}^{\mathrm{NP}} = \mathrm{P}^{\mathrm{coNP}}$?
:::
