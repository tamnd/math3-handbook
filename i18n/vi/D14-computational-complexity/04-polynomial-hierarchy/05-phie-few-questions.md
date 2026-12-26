---
title: "Ít câu hỏi"
source: content/D14-computational-complexity/04-polynomial-hierarchy/05-phie-few-questions.md
source_hash: "79707716"
translator: agent
reviewed_by: ""
---

Câu hỏi “có phải $\alpha(G) = k$?” của @sec:phie-opening ghép một phát biểu thuộc $\mathrm{NP}$ với một phát biểu thuộc $\mathrm{coNP}$.

## Lớp DP

::: definition def:phie-dp (Lớp DP) {lean="none: Mathlib chưa có các lớp thời gian"}
Lớp $\mathrm{DP}$ gồm các tập $L_1 \cap L_2$ với $L_1 \in \mathrm{NP}$ và $L_2 \in \mathrm{coNP}$.
:::

Đây là [[complexity-class-dp|**lớp DP**]]. Lớp này chứa mọi tập của $\mathrm{NP}$ và của $\mathrm{coNP}$, vì $L_2$ hoặc $L_1$ có thể là tập mọi từ. Một máy đặt một câu hỏi cho $L_1$ và một câu hỏi cho phần bù của $L_2$, nên $\mathrm{DP} \subseteq \mathrm{P}^{\mathrm{NP}}$.

::: pitfall pit:phie-dp (DP không phải là giao của NP và coNP)
Một tập của $\mathrm{NP} \cap \mathrm{coNP}$ thuộc cả hai lớp. Một tập của $\mathrm{DP}$ là giao của một tập thuộc $\mathrm{NP}$ và một tập thuộc $\mathrm{coNP}$. Vì $\mathrm{NP} \subseteq \mathrm{DP}$, hai lớp $\mathrm{DP}$ và $\mathrm{NP} \cap \mathrm{coNP}$ bằng nhau khi và chỉ khi $\mathrm{NP} = \mathrm{coNP}$.
:::

::: proposition prop:phie-dp (Một tập đầy đủ cho DP) {lean="none: Mathlib chưa có các lớp thời gian"}
Cho $C$ là một tập đầy đủ cho $\mathrm{NP}$ đối với $\leq_p$. Khi đó tập $C_{\mathrm{DP}} = \{ \langle u, v \rangle : u \in C, \ v \notin C \}$ là đầy đủ cho $\mathrm{DP}$ đối với $\leq_p$.
:::

::: proof
Tập các cặp $\langle u, v \rangle$ với $u \in C$ thuộc $\mathrm{NP}$, và tập các cặp với $v \notin C$ thuộc $\mathrm{coNP}$. Giao của hai tập này là $C_{\mathrm{DP}}$, nên $C_{\mathrm{DP}} \in \mathrm{DP}$.

Cho $A = L_1 \cap L_2$ với $L_1 \in \mathrm{NP}$ và $L_2 \in \mathrm{coNP}$. Khi đó $L_1 \leq_p C$ nhờ một hàm $f$, và $\overline{L_2} \leq_p C$ nhờ một hàm $g$. Vậy $x \in A$ khi và chỉ khi $\langle f(x), g(x) \rangle \in C_{\mathrm{DP}}$.
:::

Với $C = \mathrm{SAT}$, tập $C_{\mathrm{DP}}$ thường được gọi là SAT-UNSAT.

::: proposition prop:phie-exact-independence (Bài toán số độc lập đúng bằng k là đầy đủ cho DP) {lean="none: Mathlib chưa có các lớp thời gian"}
Tập EXACT-INDEPENDENT-SET gồm các cặp $\langle G, k \rangle$ với $\alpha(G) = k$ là đầy đủ cho $\mathrm{DP}$ đối với $\leq_p$.
:::

Ý tưởng là hai đồ thị, trong đó một đồ thị được tính hai lần, cho một tổng mà từ đó ta đọc được cả hai câu trả lời.

::: proof
*Tập này thuộc lớp.* Điều kiện $\alpha(G) \geq k$ thuộc $\mathrm{NP}$ và điều kiện $\alpha(G) \leq k$ thuộc $\mathrm{coNP}$ (@sec:phie-opening).

*Đồ thị cho một công thức.* Cho $\varphi$ là một công thức của 3-SAT có $m \geq 1$ mệnh đề tuyển (@def:ckl-three-sat), và cho $G_\varphi$ là đồ thị của @prop:ckl-independent-set, có $3m$ đỉnh. Một tam giác chứa không quá một đỉnh của một tập độc lập, nên $\alpha(G_\varphi) \leq m$, và đẳng thức xảy ra khi và chỉ khi $\varphi$ thỏa được. Gọi $G'_\varphi$ là đồ thị $G_\varphi$ cùng với $m - 1$ đỉnh mới. Giữa hai đỉnh mới không có cạnh nào, và mỗi đỉnh mới được nối với mỗi đỉnh cũ bằng một cạnh. Một tập độc lập nằm trọn trong phần cũ hoặc trong phần mới, nên $\alpha(G'_\varphi) = \max(\alpha(G_\varphi), m - 1)$. Giá trị này là $m$ nếu $\varphi$ thỏa được, và là $m - 1$ nếu $\varphi$ không thỏa được.

*Phép quy dẫn.* Theo @thm:ckl-three-sat và @prop:phie-dp, tập $C_{\mathrm{DP}}$ với $C$ là 3-SAT là đầy đủ cho $\mathrm{DP}$. Ta quy dẫn tập này về EXACT-INDEPENDENT-SET. Nếu đầu vào không phải là một cặp $\langle \varphi, \psi \rangle$, hoặc nếu $\varphi$ không phải là một công thức của 3-SAT, thì đầu ra là một cặp cố định không thuộc tập đích. Nếu $\psi$ không phải là một công thức như vậy, ta thay $\psi$ bằng công thức gồm cả $8$ mệnh đề tuyển trên $x_1, x_2, x_3$, và công thức này không thỏa được. Một công thức không có mệnh đề tuyển nào được thay bằng $x_1 \vee x_2 \vee x_3$. Bây giờ cho $\varphi$ có $m_1 \geq 1$ mệnh đề tuyển và $\psi$ có $m_2 \geq 1$ mệnh đề tuyển. Gọi $H$ là đồ thị gồm hai bản sao của $G'_\varphi$ và một bản sao của $G'_\psi$, không có cạnh nào giữa các bản sao, và đặt $k = 2 m_1 + m_2 - 1$.

Số độc lập của $H$ là tổng các số độc lập của các phần. Vậy $\alpha(H) = 2a + b$ với $a \in \{m_1, m_1 - 1\}$ và $b \in \{m_2, m_2 - 1\}$. Bốn trường hợp cho các giá trị $2m_1 + m_2 - d$ với $d = 0, 1, 2, 3$, mỗi trường hợp một giá trị, và $d = 1$ khi và chỉ khi $a = m_1$ và $b = m_2 - 1$. Vậy $\alpha(H) = k$ khi và chỉ khi $\varphi$ thỏa được và $\psi$ không thỏa được. Đồ thị $H$ được dựng trong thời gian đa thức.
:::

## Số câu hỏi cỡ lôgarit

::: definition def:phie-few (Ít câu hỏi và các câu hỏi song song) {lean="none: Mathlib chưa có các lớp thời gian"}
1. Lớp $\mathrm{P}^{\mathrm{NP}[\log]}$ là lớp các tập mà một máy tất định có lời sấm thuộc $\mathrm{NP}$ quyết định trong thời gian đa thức với ít câu hỏi. Cụ thể, có một hằng số $c$ sao cho máy đặt không quá $c \log (n + 2)$ câu hỏi trên mỗi đầu vào có độ dài $n$.
2. Lớp $\mathrm{P}_{\parallel}^{\mathrm{NP}}$ là lớp các tập $A$ sao cho có một tập $B \in \mathrm{NP}$, một hàm $g$ tính được trong thời gian đa thức, và một tập $E \in \mathrm{P}$ thỏa mãn điều kiện sau. Với mỗi $x$, giá trị $g(x)$ là một danh sách các từ $u_1, \dots, u_m$, và $x \in A$ khi và chỉ khi $\langle x, a_1 \cdots a_m \rangle \in E$, trong đó $a_j = 1$ nếu $u_j \in B$ và $a_j = 0$ nếu $u_j \notin B$.
:::

Trong lớp thứ hai, máy đặt các câu hỏi *song song*, với số câu hỏi bị chặn bởi một đa thức: máy tính tất cả các câu hỏi trước khi thấy bất kỳ câu trả lời nào.

::: proposition prop:phie-parallel (Ít câu hỏi cũng mạnh như các câu hỏi song song) {lean="none: Mathlib chưa có các lớp thời gian"}
Ta có $\mathrm{P}^{\mathrm{NP}[\log]} = \mathrm{P}_{\parallel}^{\mathrm{NP}}$.
:::

::: proof
*Quan hệ $\mathrm{P}^{\mathrm{NP}[\log]} \subseteq \mathrm{P}_{\parallel}^{\mathrm{NP}}$.* Giả sử $M$ quyết định $A$ với lời sấm $B \in \mathrm{NP}$, với không quá $L = \lfloor c \log (n + 2) \rfloor$ câu hỏi, trong thời gian $p(n)$. Hàm $g$ chạy $M$ trên $x$ một lần cho mỗi từ $a \in \{0, 1\}^L$, trong đó câu hỏi thứ $j$ nhận câu trả lời $a_j$ thay cho câu trả lời của lời sấm, và liệt kê mọi câu hỏi của các lần chạy này. Hàm $g$ ngắt mỗi lần chạy sau $p(n)$ bước, và ngắt trước câu hỏi thứ $L + 1$. Có $2^L \leq (n + 2)^c$ từ $a$, nên $g$ được tính trong thời gian đa thức. Một trong các từ $a$ chứa các câu trả lời đúng, nên mọi câu hỏi của $M$ với lời sấm $B$ đều nằm trong danh sách. Khi biết $x$ và các câu trả lời cho danh sách, một máy chạy $M$ theo cùng cách và lấy mỗi câu trả lời từ danh sách. Vậy tập $E$, “lần chạy này dừng và chấp nhận”, thuộc $\mathrm{P}$.

*Quan hệ $\mathrm{P}_{\parallel}^{\mathrm{NP}} \subseteq \mathrm{P}^{\mathrm{NP}[\log]}$.* Cho $A$ được xác định bởi $B$, $g$ và $E$, với $m \leq p(n)$ câu hỏi. Gọi $t$ là số các $j$ với $u_j \in B$, tức là *số câu trả lời “có”*. Gọi $B_1$ là tập các cặp $\langle x, s \rangle$ sao cho ít nhất $s$ từ trong các từ $u_j$ của $g(x)$ thuộc $B$. Gọi $B_2$ là tập các cặp $\langle x, s \rangle$ mà có $s$ chỉ số $j$ như sau: với mỗi chỉ số đó ta có $u_j \in B$, và $\langle x, a \rangle \in E$ với từ $a$ có $a_j = 1$ ở đúng các chỉ số này.

Cả hai tập thuộc $\mathrm{NP}$: một chứng chỉ liệt kê $s$ chỉ số $j$ khác nhau, kèm một chứng chỉ cho mỗi $u_j \in B$. Vậy $B' = \{0w : w \in B_1\} \cup \{1w : w \in B_2\}$ thuộc $\mathrm{NP}$. Máy tính $g(x)$ và tìm $t$ bằng phép tìm kiếm nhị phân của @ex:phie-binary-search, với không quá $\lceil \log (m + 1) \rceil$ câu hỏi $0 \langle x, s \rangle$ gửi tới $B'$. Sau đó máy hỏi $1 \langle x, t \rangle$ và lấy câu trả lời này làm câu trả lời của mình.

Vì có đúng $t$ từ trong các từ $u_j$ thuộc $B$, nên khi $s = t$, từ $a$ trong định nghĩa của $B_2$ là từ gồm các câu trả lời đúng. Vậy $\langle x, t \rangle \in B_2$ khi và chỉ khi $x \in A$. Số câu hỏi của máy không vượt quá $\lceil \log (p(n) + 1) \rceil + 1 \leq c \log (n + 2)$, với một hằng số $c$.
:::

Vậy $\mathrm{NP} \subseteq \mathrm{DP} \subseteq \mathrm{P}^{\mathrm{NP}[\log]} \subseteq \mathrm{P}^{\mathrm{NP}} = \Delta_2^p$. Vào ngày 25 tháng 12 năm 2026, chưa ai biết trong các quan hệ bao hàm này có quan hệ nào là thực sự hay không.

::: check chk:phie-few-questions
1. Chỉ ra rằng tập các cặp $\langle G, k \rangle$ với $\alpha(G) \neq k$ thuộc $\mathrm{P}_{\parallel}^{\mathrm{NP}}$. Tập này có thuộc $\mathrm{DP}$ không?
2. Trong chứng minh của @prop:phie-exact-independence, cho $m_1 = 3$ và $m_2 = 2$. Số $\alpha(H)$ có thể nhận những giá trị nào, và giá trị nào là $k$?
3. Trong phần thứ hai của chứng minh @prop:phie-parallel, vì sao máy phải biết chính xác $t$ trước câu hỏi cuối cùng?
:::
