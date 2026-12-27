---
title: "Đồng xu và sự sụp đổ"
source: content/D14-computational-complexity/06-circuits/05-ckts-karp-lipton.md
source_hash: "faf40abb"
translator: agent
reviewed_by: ""
---

Lời khuyên chỉ phụ thuộc vào độ dài của đầu vào. Mục này dùng những từ như vậy theo hai cách: một lần làm các đồng xu tốt, và một lần làm câu trả lời cho một lượng từ.

## Đồng xu tốt cho mọi đầu vào

::: theorem thm:ckts-adleman (Adleman) {lean="none: Mathlib chưa có mạch Boole và chưa có các máy tung đồng xu"}
Ta có $\mathrm{BPP} \subseteq \mathrm{P/poly}$.
:::

Đây là [[adleman-theorem|**định lý Adleman**]] [@adleman1978]. Nếu xác suất sai nhỏ hơn $2^{-n}$, thì có một từ gồm các kết quả tung tốt cho cả $2^n$ đầu vào có độ dài $n$. Từ này là lời khuyên.

::: proof
Cho $A \in \mathrm{BPP}$. Xác suất sai của máy cho $A$ không vượt quá $\frac13 \leq \frac12 - n^{-3}$ với $n \geq 2$. Theo @thm:bppr-amplification với $c = 3$ và $d = 1$, có một máy $M$ chạy trong thời gian đa thức và trả lời sai trên mỗi từ có độ dài $n \geq 2$ với xác suất nhỏ hơn $2^{-n}$. Máy $M$ dùng $p(n)$ đồng xu.

Cố định $n \geq 2$ và chọn ngẫu nhiên $r \in \{0, 1\}^{p(n)}$. Theo cận hợp, xác suất để $M(x, r)$ sai với ít nhất một $x$ có độ dài $n$ nhỏ hơn $2^n \cdot 2^{-n} = 1$. Vậy có một từ $r_n$ sao cho $M(x, r_n)$ đúng với mọi $x$ có độ dài $n$. Lấy $r_n$ làm lời khuyên. Tập tất cả các từ $\langle x, r \rangle$ sao cho $M(x, r)$ chấp nhận là một tập thuộc $\mathrm{P}$. Với ba từ có độ dài nhỏ hơn $2$, máy dùng một bảng. Vậy $A \in \mathrm{P/poly}$ theo @thm:ckts-advice.
:::

Chứng minh không cho một cách nhanh để tìm một từ tốt. Một bộ sinh như trong @prop:ckts-generator sẽ làm được nhiều hơn.

## Mạch nhỏ cho SAT

Lời khuyên có giúp được cả cho $\mathrm{SAT}$ không? R. M. Karp và R. J. Lipton chỉ ra rằng khi đó hệ phân cấp sẽ dừng lại [@karplipton1980]. Đây là [[karp-lipton-theorem|**định lý Karp-Lipton**]].

::: theorem thm:ckts-karp-lipton (Karp và Lipton) {lean="none: Mathlib chưa có mạch Boole và chưa có hệ phân cấp đa thức"}
Nếu $\mathrm{NP} \subseteq \mathrm{P/poly}$, thì $\mathrm{PH} = \Sigma_2^p$.
:::

Một tập trong $\Pi_2^p$ nói rằng: với mỗi $y$ có một $z$. Một mạch nhỏ có thể tìm $z$ từ $y$, lần lượt từng chữ cái. Vậy trước hết ta đoán mạch, rồi với mọi $y$ ta hỏi xem từ $z$ mà mạch tìm được có tốt không (@fig:ckts-karp-lipton). Một mạch sai không gây hại gì, vì ta kiểm tra chính từ $z$.

::: figure fig:ckts-karp-lipton {fig=d14-ckts-karp-lipton width=0.85}
Hàng trên: từ $z$ được đoán sau $y$. Hàng dưới: mạch $C$ được đoán trước $y$, và mạch này tính $z$ từ $x$ và $y$.
:::

::: proof
Giả sử $\mathrm{NP} \subseteq \mathrm{P/poly}$ và cho $A \in \Pi_2^p$. Có một đa thức $q$ và một tập $D \in \mathrm{P}$ sao cho, với $q = q(|x|)$,
$$ x \in A \iff \forall y \in \{0, 1\}^q \; \exists z \in \{0, 1\}^q \; \langle x, yz \rangle \in D . $$
*Các câu hỏi có cùng một độ dài.* Với một từ $u$ có $|u| = i \leq q$, ta hỏi $u$ có phải là phần đầu của một từ $z$ tốt không. Gọi $B$ là tập tất cả các từ
$$ \langle x, \; y \, u \, 1 \, 0^{q - i} \rangle \qquad \text{sao cho } \langle x, yz \rangle \in D \text{ với một từ } z \in \{0, 1\}^q \text{ nào đó bắt đầu bằng } u . $$
Khi đó $B \in \mathrm{NP}$. Với $n = |x|$ cố định, mọi từ này có độ dài $m = 2n + 2q + 3$, dù $i$ là số nào. Vậy có một đa thức $p$ sao cho một mạch với $m$ đầu vào và không quá $p(n)$ cổng quyết định $B$ cho độ dài $m$.

*Việc tìm kiếm.* Cho $C$ là một mạch bất kỳ với $m$ đầu vào và không quá $p(n)$ cổng. Bắt đầu với $u$ là từ rỗng. Với $i = 1, \dots, q$, thêm một chữ cái vào $u$: chữ cái $1$ nếu $C(\langle x, y \, u 1 \, 1 \, 0^{q - i} \rangle) = 1$, và chữ cái $0$ trong trường hợp còn lại. Gọi $z_C(x, y)$ là từ có độ dài $q$ thu được ở cuối. Từ này được tính từ $C$, $x$ và $y$ trong thời gian đa thức.

*Khẳng định.* Ta có
$$ x \in A \iff \exists C \; \forall y \; \; \langle x, \, y \, z_C(x, y) \rangle \in D , $$ {#eq:ckts-karp-lipton}
trong đó $C$ chạy qua các mạch với $m$ đầu vào và không quá $p(n)$ cổng. Nếu vế phải đúng, thì với mỗi $y$, từ $z_C(x, y)$ là một từ $z$ tốt, nên $x \in A$. Ngược lại, cho $x \in A$, và cho $C$ là một mạch quyết định $B$ cho độ dài $m$. Cố định $y$. Có một từ $z$ tốt, và từ rỗng là phần đầu của từ đó. Nếu $u$ là phần đầu của một từ $z$ tốt, thì từ có thêm một chữ cái cũng vậy. Thật vậy, nếu $C$ trả lời “có”, thì từ mới là $u1$. Nếu $C$ trả lời “không”, thì mọi từ tốt bắt đầu bằng $u$ đều bắt đầu bằng $u0$. Vậy $z_C(x, y)$ là tốt.

*Mức.* Các mã của những mạch này có cùng một độ dài, và độ dài đó tính được từ $n$ trong thời gian đa thức. Vậy theo Phần 1 của @prop:phie-rules, @eq:ckts-karp-lipton có dạng $\exists \forall$ của @def:phie-hierarchy. Điều này cho thấy $\Pi_2^p \subseteq \Sigma_2^p$, và @thm:phie-collapse cho $\mathrm{PH} = \Sigma_2^p$.
:::

Ta cũng có thể hỏi một mạch cho $\mathrm{SAT}$ và cố định lần lượt từng biến. Khi đó các công thức ngắn dần, và ta cần một mạch cho mỗi độ dài. Tập $B$ tránh được điều này.

::: example ex:ckts-karp-lipton (Một đầu vào với bốn cặp chữ cái)
Cho $x$ là mã của một công thức, và cho $\langle x, yz \rangle \in D$ nếu $y_1 y_2 z_1 z_2$ thỏa mãn công thức đó. Với công thức
$$ (y_1 \vee z_1) \wedge (\neg y_1 \vee \neg z_1 \vee z_2) \wedge (y_2 \vee \neg z_2) $$
một mạch đúng $C$ tìm được lần lượt $z = 10, 11, 00, 11$ cho $y = 00, 01, 10, 11$. Với $y = 10$, mạch trả lời “không” cho $u = 1$, vì $z_1 = 1$ buộc $z_2 = 1$, và mệnh đề tuyển cuối cùng cấm điều đó. Vậy mọi $y$ đều qua được phép kiểm tra, và $x \in A$.

Với mạch luôn trả lời “có”, ta được $z = 11$ với mọi $y$. Với $y = 00$, mệnh đề tuyển cuối cùng là sai. Vậy mạch này không chứng minh được $x \in A$.
:::

Vậy nếu hệ phân cấp không dừng ở mức $2$, thì $\mathrm{SAT}$ không có các mạch cỡ đa thức. Cùng với @thm:ckts-adleman, quan hệ $\mathrm{NP} \subseteq \mathrm{BPP}$ cũng cho $\mathrm{PH} = \Sigma_2^p$.

::: check chk:ckts-karp-lipton
1. Vì sao xác suất sai $\frac13$ cho mỗi $x$ là không đủ cho cận hợp trong chứng minh của @thm:ckts-adleman?
2. Trong @ex:ckts-karp-lipton, việc tìm kiếm đặt những câu hỏi nào với $y = 01$, và một mạch đúng trả lời ra sao?
3. Trong chứng minh của @thm:ckts-karp-lipton, điều gì hỏng nếu ta đoán $C$ rồi tin câu trả lời của mạch này cho câu hỏi “$z$ có tồn tại không”, mà không kiểm tra trong $D$?
:::
