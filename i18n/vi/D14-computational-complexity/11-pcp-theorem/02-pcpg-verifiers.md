---
title: "Những chứng minh mà ta chỉ đọc ba bit"
source: content/D14-computational-complexity/11-pcp-theorem/02-pcpg-verifiers.md
source_hash: "0eb5cc69"
translator: agent
reviewed_by: ""
---

## Đồng xu và vị trí

::: definition def:pcpg-verifier (Bộ kiểm chứng PCP) {lean="none: Mathlib chưa có máy xác suất"}
Cho $r, q \colon \mathbb{N} \to \mathbb{N}$ là các hàm có giá trị không vượt quá một đa thức theo $n$, và giả sử một máy tính được các hàm này từ $1^n$ trong thời gian đa thức theo $n$. Một [[pcp-verifier|**bộ kiểm chứng PCP**]] $V$ với $r$ đồng xu và $q$ câu hỏi là một máy tất định chạy trong thời gian đa thức theo $n = |x|$. Bộ kiểm chứng nhận đầu vào $x$ và một từ $\rho \in \{0, 1\}^{r(n)}$ gồm kết quả tung các đồng xu cân đối. Không nhìn thấy chứng minh, bộ kiểm chứng viết ra một danh sách gồm $q(n)$ *vị trí*, là các số nguyên dương trong hệ nhị phân. Sau đó bộ kiểm chứng nhận các bit của *chứng minh* $\pi \colon \{1, 2, 3, \dots\} \to \{0, 1\}$ tại các vị trí này, rồi chấp nhận hoặc bác bỏ.

Lớp $\mathrm{PCP}(r, q)$ gồm tất cả các tập $A$ mà có một bộ kiểm chứng như vậy với hai tính chất sau.

1. *Tính đầy đủ.* Nếu $x \in A$, thì có một chứng minh $\pi$ mà $V$ chấp nhận với mọi kết quả tung đồng xu.
2. *Tính đúng đắn.* Nếu $x \notin A$, thì $V$ bác bỏ mỗi chứng minh với xác suất ít nhất là $\frac12$.
:::

@fig:pcpg-verifier cho thấy một lần chạy. Chứng minh là một từ vô hạn chỉ để cho tiện. Với một $x$, bộ kiểm chứng có thể xem nhiều nhất $q(n) \, 2^{r(n)}$ vị trí, và không ai phải viết các bit khác. Bộ kiểm chứng được phép hỏi cùng một vị trí hai lần, nên luôn có thể bổ sung danh sách cho đủ đúng $q(n)$ vị trí.

::: figure fig:pcpg-verifier {fig=d14-pcpg-verifier width=0.95}
Một lần chạy của một bộ kiểm chứng với ba câu hỏi. Đầu vào và các đồng xu xác định ba vị trí. Câu trả lời phụ thuộc vào đầu vào, các đồng xu và ba bit.
:::

Ta viết $\mathrm{PCP}(O(\log n), O(1))$ cho hợp của các lớp $\mathrm{PCP}(c \lceil \log_2 (n + 2) \rceil, c)$ theo mọi hằng số $c \geq 1$, và $\mathrm{PCP}(\mathrm{poly}(n), O(1))$ cho hợp của các lớp $\mathrm{PCP}(n^c + c, c)$.

*Các vị trí phụ thuộc vào câu trả lời.* Bộ kiểm chứng của ta cố định mọi vị trí trước khi đọc. Bây giờ giả sử một bộ kiểm chứng có $q$ câu hỏi chọn mỗi vị trí sau khi đã thấy các bit trước đó. Khi cố định $x$ và $\rho$, các câu hỏi của bộ kiểm chứng này tạo thành một cây nhị phân có nhiều nhất $2^q - 1$ vị trí. Một bộ kiểm chứng thuộc loại của ta có thể hỏi tất cả các vị trí đó. Vậy khi $q$ là hằng số, cả hai loại cho cùng một lớp $\mathrm{PCP}(O(\log n), O(1))$, và cái giá phải trả là số câu hỏi được nhân với thừa số $\frac{2^q - 1}{q}$.

*Một sai số nhỏ hơn.* Chạy $V$ tất cả $k$ lần với các đồng xu mới, và chấp nhận nếu mọi lần chạy đều chấp nhận. Cách này tốn $k \, r(n)$ đồng xu và $k \, q(n)$ câu hỏi. Một khẳng định sai lọt qua với xác suất nhiều nhất là $2^{-k}$, vì chứng minh là cùng một từ trong mọi lần chạy và các lần chạy là độc lập. Tương tự, nếu $V$ chỉ bác bỏ các khẳng định sai với xác suất ít nhất là $\eta > 0$, thì $\lceil 1/\eta \rceil$ lần chạy đưa sai số xuống dưới $\frac12$, vì $(1 - \eta)^{1/\eta} \leq e^{-1} < \frac12$.

::: proposition prop:pcpg-in-np (Các chứng minh như vậy là chứng chỉ) {lean="none: Mathlib chưa có máy xác suất"}
Ta có $\mathrm{PCP}(O(\log n), O(1)) \subseteq \mathrm{NP}$.
:::

::: proof
Giả sử $V$ có $r(n) = c \lceil \log_2(n + 2) \rceil$ đồng xu và $c$ câu hỏi. Có $2^{r(n)} \leq (2n + 4)^c$ từ gồm các kết quả tung. Một chứng chỉ cho $x$ là một danh sách các cặp gồm một vị trí và một bit, trong đó mỗi vị trí mà $V$ có thể hỏi xuất hiện đúng một lần. Danh sách này có nhiều nhất $c \, (2n + 4)^c$ cặp, mỗi cặp có độ dài đa thức. Trong thời gian đa thức, một máy chạy $V$ với mọi từ gồm các kết quả tung, lấy các bit từ danh sách, và kiểm tra rằng lần nào $V$ cũng chấp nhận. Nếu $x \in A$, thì có một danh sách như vậy theo tính đầy đủ. Nếu $x \notin A$, thì mỗi danh sách làm cho $V$ bác bỏ với ít nhất một nửa số từ gồm các kết quả tung.
:::

[[pcp-theorem|**Định lý PCP**]] là bao hàm ngược lại: $\mathrm{NP} \subseteq \mathrm{PCP}(O(\log n), O(1))$. Ta chứng minh định lý này trong @sec:pcpg-proof dưới dạng @thm:pcpg-main.

## Một khoảng cách

Bộ kiểm chứng trở thành một mệnh đề về các công thức nếu ta viết ra việc bộ kiểm chứng làm với từng từ gồm các kết quả tung.

::: definition def:pcpg-csp (Thỏa mãn ràng buộc, bài toán khoảng cách) {lean="none: chỉ dùng cho một bài toán về các từ"}
Cho $q \geq 1$. Một thể hiện $I$ của một [[constraint-satisfaction-problem|**bài toán thỏa mãn ràng buộc**]] với $q$ bit trong mỗi ràng buộc có $v \geq 1$ biến nhận giá trị trong $\{0, 1\}$ và một danh sách gồm $m \geq 1$ *ràng buộc*. Một ràng buộc gồm một danh sách $q$ biến, trong đó các biến có thể lặp lại, và một tập các từ được chấp nhận trong $\{0, 1\}^q$, viết dưới dạng một bảng có $2^q$ bit. Số $\mathrm{val}(I)$ là tỉ lệ lớn nhất các ràng buộc mà một phép gán thỏa mãn được.

Một [[promise-problem|bài toán có hứa hẹn]] là một cặp $(Y, N)$ gồm hai tập từ rời nhau. Bài toán này là $\mathrm{NP}$-khó nếu với mỗi $A \in \mathrm{NP}$ có một hàm $f$ tính được trong thời gian đa thức, với $f(x) \in Y$ khi $x \in A$ và $f(x) \in N$ khi $x \notin A$. Với $0 < \varepsilon < 1$, [[gap-problem|**bài toán khoảng cách**]] với $q$ bit và khoảng cách $\varepsilon$ là bài toán có hứa hẹn với
$$ Y = \{ I : \mathrm{val}(I) = 1 \} , \qquad N = \{ I : \mathrm{val}(I) \leq 1 - \varepsilon \} . $$ {#eq:pcpg-gap}
:::

Không có đòi hỏi nào đối với các thể hiện nằm giữa $Y$ và $N$. Một máy quyết định đúng trên $Y$ và $N$ trong thời gian đa thức được phép trả lời tùy ý với các thể hiện này. Nếu bài toán khoảng cách là $\mathrm{NP}$-khó và có một máy như vậy, thì $\mathrm{P} = \mathrm{NP}$. Trong @fig:pcpg-gap, phép quy dẫn đưa các từ thuộc $A$ tới một đầu của đoạn thẳng và để lại một phần trống giữa chúng và các từ khác.

::: figure fig:pcpg-gap {fig=d14-pcpg-gap width=0.95}
Một phép quy dẫn về một bài toán khoảng cách. Các từ ngoài $A$ rơi vào các giá trị không vượt quá $1 - \varepsilon$, và không từ nào rơi vào phần trống.
:::

::: theorem thm:pcpg-equivalence (Hai dạng của định lý PCP) {lean="none: Mathlib chưa có máy xác suất"}
Các mệnh đề sau là tương đương.

1. Ta có $\mathrm{NP} \subseteq \mathrm{PCP}(O(\log n), O(1))$.
2. Có $q \geq 1$ và $0 < \varepsilon < 1$ sao cho bài toán khoảng cách với $q$ bit và khoảng cách $\varepsilon$ là $\mathrm{NP}$-khó.
:::

::: proof
*Từ một bộ kiểm chứng đến một khoảng cách.* Lấy một tập $\mathrm{NP}$-đầy đủ $L$, chẳng hạn $3$-SAT. Theo Mệnh đề 1, tập này có một bộ kiểm chứng với $c \lceil \log_2(n + 2) \rceil$ đồng xu và $c$ câu hỏi. Đặt $q = c$. Với đầu vào $x$, một máy viết ra một thể hiện $I_x$. Máy duyệt qua các từ $\rho$ gồm các kết quả tung, và số từ này bị chặn bởi một đa thức theo độ dài của $x$. Với mỗi từ, máy tính danh sách $q$ vị trí, rồi chạy bộ kiểm chứng với từng câu trả lời trong $2^q$ câu trả lời có thể có. Như vậy máy tìm được một ràng buộc. Các biến là các vị trí xuất hiện, được đánh số lại.

Một phép gán là một chứng minh, xét trong phạm vi có thể đọc được. Tỉ lệ các ràng buộc được thỏa mãn là xác suất để bộ kiểm chứng chấp nhận chứng minh đó. Vậy $\mathrm{val}(I_x) = 1$ với $x \in L$, và $\mathrm{val}(I_x) \leq \frac12$ với $x \notin L$. Với một tập $A \in \mathrm{NP}$ khác, trước hết quy dẫn $A$ về $L$. Do đó bài toán khoảng cách với $q$ bit và khoảng cách $\frac12$ là $\mathrm{NP}$-khó. Số $q$ là một số chung cho cả $\mathrm{NP}$, vì ta chỉ dùng một bộ kiểm chứng.

*Từ một khoảng cách đến một bộ kiểm chứng.* Cho $A \in \mathrm{NP}$, và gọi $f$ là phép quy dẫn từ $A$ về bài toán khoảng cách. Thể hiện $f(x)$ có $m$ ràng buộc, và $m \leq p(n)$ với một đa thức $p$ có $p(n) \geq 1$ và chỉ phụ thuộc vào thời gian chạy của $f$. Gọi $\ell(n)$ là số nhỏ nhất với $2^{\ell(n)} \geq p(n)$. Chứng minh là một phép gán cho $f(x)$. Trong một lần chạy, bộ kiểm chứng lấy $\ell(n)$ đồng xu, đọc chúng như một số $\rho$ từ $0$ đến $2^{\ell(n)} - 1$, và kiểm tra ràng buộc mang số $\rho \bmod m$, đếm từ $0$.

Nếu $x \in A$, thì phép gán tốt nhất được chấp nhận với mọi kết quả tung đồng xu. Bây giờ cho $x \notin A$. Mỗi ràng buộc ứng với ít nhất $\lfloor 2^{\ell} / m \rfloor$ từ gồm các kết quả tung, và số này ít nhất là $\frac{2^\ell}{2m}$ vì $2^\ell / m \geq 1$. Có ít nhất $\varepsilon m$ ràng buộc bị vi phạm, nên một lần chạy bác bỏ với xác suất ít nhất là $\frac{\varepsilon}{2}$. Theo nhận xét về các lần chạy lặp lại, $\lceil 2 / \varepsilon \rceil$ lần chạy có sai số nhỏ hơn $\frac12$. Số lần chạy này là một hằng số. Vậy bộ kiểm chứng có $O(\log n)$ đồng xu, chính xác là $\lceil 2 / \varepsilon \rceil \, \ell(n)$, và $\lceil 2 / \varepsilon \rceil \, q$ câu hỏi.
:::

Để khớp với dạng chính xác trong định nghĩa của ta, bộ kiểm chứng lấy $c \lceil \log_2(n + 2) \rceil$ đồng xu với một $c$ lớn và bỏ qua các đồng xu không cần đến.

Dạng thứ nhất nói về việc đọc, còn dạng thứ hai nói về tính khó xấp xỉ. Phép khuếch đại khoảng cách làm việc với dạng thứ hai, và @sec:pcpg-proof chuyển kết quả trở lại thành một bộ kiểm chứng. Chỉ có @sec:pcpg-exponential nói trực tiếp về một bộ kiểm chứng.

::: pitfall pit:pcpg-first-proof (Chứng minh được viết trước khi tung đồng xu)
Người viết $\pi$ biết bộ kiểm chứng và đầu vào, nhưng không biết kết quả tung các đồng xu. Trong Chương 10, bên chứng minh trả lời sau khi đã thấy câu hỏi, và có thể trả lời cùng một câu hỏi theo hai cách. Một chứng minh đã viết ra không làm được như vậy. Vì thế, một vị trí có thể được đọc trong nhiều lần chạy khác nhau mà luôn chứa cùng một bit.
:::

::: check chk:pcpg-verifiers
1. Một bộ kiểm chứng có $10$ đồng xu và $3$ câu hỏi. Với một đầu vào, có bao nhiêu vị trí của chứng minh có thể có ảnh hưởng?
2. Một bộ kiểm chứng với $3$ câu hỏi chọn mỗi vị trí sau khi đã thấy các bit trước đó. Bộ kiểm chứng này cần bao nhiêu vị trí nếu phải cố định chúng cùng một lúc?
3. Cho $x \in A$. Trong chứng minh của @thm:pcpg-equivalence, $\mathrm{val}(I_x)$ có giá trị nào, và tính đầy đủ $1$ được dùng ở đâu?
:::
