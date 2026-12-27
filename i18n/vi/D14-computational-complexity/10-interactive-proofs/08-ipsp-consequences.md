---
title: "Các hệ quả"
source: content/D14-computational-complexity/10-interactive-proofs/08-ipsp-consequences.md
source_hash: "5ee4efca"
translator: agent
reviewed_by: ""
---

## Bên chứng minh dưới dạng một mạch

Bên chứng minh tốt nhất chỉ cần không gian đa thức (@prop:ipsp-in-pspace). Nếu các phép tính như vậy có các mạch nhỏ, thì toàn bộ bên chứng minh nằm gọn trong một thông điệp.

::: theorem thm:ipsp-pspace-ma (Mạch nhỏ cho PSPACE) {lean="none: Mathlib chưa có các mạch cỡ đa thức và chưa có các lớp như vậy"}
Nếu $\mathrm{PSPACE} \subseteq \mathrm{P/poly}$, thì $\mathrm{PSPACE} = \mathrm{MA}$.
:::

::: proof
*MA là tập con của PSPACE.* Thông điệp của Merlin là câu trả lời cho một câu hỏi rỗng. Vậy $\mathrm{MA} \subseteq \mathrm{IP}$, và ta áp dụng @prop:ipsp-in-pspace.

*PSPACE là tập con của MA.* Cho $A \in \mathrm{PSPACE}$. Theo @thm:ipsp-shamir, có một bộ kiểm chứng $V$ cho $A$ với một cận $p$ và với tính đầy đủ có xác suất $1$. Gọi $P$ là một bên chứng minh tốt nhất cho $V$ làm việc trong không gian đa thức. Xét tập $B$ gồm tất cả các bộ gồm một đầu vào $x$, một danh sách $h$ các câu hỏi, một số $i \leq p(|x|)$ và một dấu $\sigma \in \{0, 1\}$ với tính chất sau. Câu trả lời của $P$ cho $h$ có ít nhất $i$ chữ cái, và nếu $\sigma = 1$, thì chữ cái thứ $i$ của câu trả lời là $1$. Khi đó $B \in \mathrm{PSPACE}$. Với các đầu vào $x$ có độ dài $n$, ta viết mọi bộ này thành các từ có cùng một độ dài $\ell(n)$, một đa thức theo $n$.

Theo giả thiết, $B$ có các mạch cỡ đa thức. Merlin gửi một mạch $C$ cho độ dài $\ell(n)$. Arthur tung các đồng xu của $V$ và đóng cả hai vai: Arthur chạy $V$, và tìm các chữ cái của mỗi câu trả lời bằng $C$. Arthur chấp nhận nếu $V$ chấp nhận.

Nếu $x \in A$, mạch đúng đóng vai $P$, và Arthur chấp nhận với xác suất $1$. Nếu $x \notin A$, giả sử Merlin gửi một mạch bất kỳ. Mạch này được cố định trước khi các đồng xu được tung, nên với mạch này Arthur dùng một hàm nào đó của các câu hỏi. Hàm đó là một bên chứng minh cho $V$. Vậy Arthur chấp nhận với xác suất nhiều nhất là $\frac13$.
:::

Theo @thm:ckts-karp-lipton, giả thiết này đã cho $\mathrm{PH} = \Sigma_2^p$. Ở đó một mạch cho $\mathrm{SAT}$ có thể được kiểm tra, vì ta buộc được mạch đưa ra một phép gán. Với $\mathrm{PSPACE}$, chứng minh tương tác là phép kiểm tra, nên chứng minh của ta, ở dạng hiện tại, không tương đối hóa được.

## Một lời sấm không có chứng minh tương tác

Với một lời sấm $A$, các bộ kiểm chứng cho $\mathrm{IP}^A$ là các máy của @def:ipsp-protocol có thêm một băng câu hỏi cho $A$. Bên chứng minh là một hàm bất kỳ, nên có thể biết toàn bộ $A$.

::: theorem thm:ipsp-fortnow-sipser (Fortnow, Sipser) {lean="none: Mathlib chưa có các máy có lời sấm với đồng hồ"}
Có một tập $A$ với $\mathrm{coNP}^A \not\subseteq \mathrm{IP}^A$.
:::

Định lý này có từ năm 1988 [@fortnowsipser1988]. Ý tưởng: một bên chứng minh nói rằng $A$ không có từ nào có độ dài $n$. Bên này có thể biết mọi thứ, nhưng bộ kiểm chứng chỉ thấy một ít từ mà chính mình hỏi. Nếu ta thêm một từ gần như không bao giờ được hỏi, thì cuộc trao đổi gần như luôn vẫn như cũ.

::: proof
Với mỗi tập $A$, đặt $L_A = \{ 1^n : A \text{ không có từ nào có độ dài } n \}$. Khi đó $L_A \in \mathrm{coNP}^A$, vì một từ có độ dài $n$ thuộc $A$ là một chứng chỉ cho $1^n \notin L_A$. Ta xây dựng $A$ sao cho không có bộ kiểm chứng nào với lời sấm $A$ là một bộ kiểm chứng cho $L_A$.

*Danh sách.* Như trong @sec:phie-two-oracles, có một danh sách $V_1, V_2, \dots$ gồm mọi bộ kiểm chứng có lời sấm, mỗi bộ kiểm chứng có một đồng hồ $p_i(n) = n^i + i$. Đồng hồ này chặn số đồng xu, số bước, và do đó chặn cả số lượng và độ dài của các câu hỏi đặt cho lời sấm, tất cả tính trong toàn bộ cuộc trao đổi. Mỗi bộ kiểm chứng xuất hiện trong danh sách với một đồng hồ nào đó đủ lớn cho bộ kiểm chứng đó.

*Các giai đoạn.* Bắt đầu với $A_0 = \emptyset$. Trong giai đoạn $i \geq 1$, chọn một số $n_i$ sao cho
$$ n_i > n_{i-1} , \qquad n_i > p_j(n_j) \text{ với mọi } j < i , \qquad 3 \, p_i(n_i) < 2^{n_i} , $$ {#eq:ipsp-stage}
trong đó $n_0 = 0$. Tập $A_{i-1}$ có được cho đến lúc này là hữu hạn và không có từ nào có độ dài từ $n_i$ trở lên. Cho $V_i$ chạy trên $x = 1^{n_i}$ với lời sấm $A_{i-1}$.

*Trường hợp 1.* Không có bên chứng minh nào làm cho $V_i$ chấp nhận $x$ với xác suất ít nhất là $\frac23$. Đặt $A_i = A_{i-1}$.

*Trường hợp 2.* Có một bên chứng minh $P$ như vậy. Ta cố định hàm này. Với một từ $w$ có độ dài $n_i$, gọi $\pi(w)$ là xác suất để $V_i$ hỏi lời sấm về $w$ trong cuộc trao đổi với $P$. Trong mỗi cuộc trao đổi, $V_i$ hỏi nhiều nhất $p_i(n_i)$ từ. Vậy tổng của tất cả các $\pi(w)$ nhiều nhất là $p_i(n_i)$, và có một từ $w$ với $\pi(w) \leq p_i(n_i) / 2^{n_i} < \frac13$. Đặt $A_i = A_{i-1} \cup \{w\}$.

*Kết quả.* Đặt $A = \bigcup_i A_i$. Trong các giai đoạn sau chỉ có các từ có độ dài ít nhất là $n_{i+1} > p_i(n_i)$ được thêm vào, và $V_i$ trên $1^{n_i}$ không thể hỏi về các từ đó. Vậy các cuộc trao đổi của $V_i$ với lời sấm $A$ chính là các cuộc trao đổi với lời sấm $A_i$.

Trong trường hợp 1, $A$ không có từ nào có độ dài $n_i$. Vậy $1^{n_i} \in L_A$, nhưng không có bên chứng minh nào thuyết phục được $V_i$ với xác suất $\frac23$. Điều kiện về tính đầy đủ không được thỏa mãn.

Trong trường hợp 2, $A$ có từ $w$, nên $1^{n_i} \notin L_A$. Lấy cùng bên chứng minh $P$, và một từ bất kỳ gồm các kết quả tung mà với từ này $w$ không được hỏi khi lời sấm là $A_{i-1}$. Với $A_i$, mỗi câu trả lời của lời sấm vẫn như cũ, nên mỗi câu hỏi đặt cho $P$ vẫn như cũ, và kết quả cũng vậy. Vậy $V_i$ chấp nhận $1^{n_i}$ với xác suất lớn hơn $\frac23 - \frac13 = \frac13$. Điều kiện về tính đúng đắn không được thỏa mãn.

Vậy $L_A \notin \mathrm{IP}^A$.
:::

Một chứng minh của $\mathrm{coNP} \subseteq \mathrm{IP}$ mà tương đối hóa được thì cũng sẽ đúng với $A$ này. Vậy các chứng minh trong @sec:ipsp-sum-check và @sec:ipsp-shamir không tương đối hóa được. Điều này không mâu thuẫn với @prop:ipsp-algebrizes. Với $A$ này và một mở rộng $\tilde{A}$, một bộ kiểm chứng có $\tilde{A}$ có một giao thức cho $L_A$. Giá trị của $\tilde{A}$ tại một điểm ngoài $\{0, 1\}^n$ có thể phụ thuộc vào cả $2^n$ từ có độ dài $n$.

::: check chk:ipsp-consequences
1. Trong chứng minh của @thm:ipsp-pspace-ma, vì sao Merlin phải gửi mạch trước khi các đồng xu được tung?
2. Ở chỗ nào chứng minh của @thm:ipsp-fortnow-sipser dùng việc bên chứng minh $P$ không thay đổi khi $w$ được thêm vào?
3. Có phải $\overline{L_A} \in \mathrm{IP}^A$ với mỗi $A$ không?
:::
