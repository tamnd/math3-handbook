---
title: "Trở lại một bảng chữ cái nhỏ"
source: content/D14-computational-complexity/11-pcp-theorem/08-pcpg-composition.md
source_hash: "1c6e3fee"
translator: agent
reviewed_by: ""
---

Sau phép lấy lũy thừa, các chữ cái là những từ dài, nhưng độ dài của chúng là một hằng số. Một ràng buộc trên hai chữ cái như vậy là một mạch có kích thước hằng số. Ta thay mỗi cạnh bằng bộ kiểm tra của mạch tương ứng. Các chữ cái cũ không còn, và chỉ còn lại các bit và mười câu trả lời của một phép kiểm tra.

## Chữ cái dưới dạng từ

Một bộ kiểm tra cần những từ ở xa nhau. Vì vậy ta không viết một chữ cái thành một từ ngắn. Cho $h \geq 1$ và cho $\Sigma$ là một bảng chữ cái có nhiều nhất $2^h$ chữ cái. Gán cho các chữ cái khác nhau những từ khác nhau của $\mathbb{F}_2^h$, và đồng nhất mỗi chữ cái với từ tương ứng. *Từ dài* $H(a)$ của một chữ cái $a$ là bảng của hàm tuyến tính $x \mapsto a \cdot x$. Từ này có $2^h$ bit. Theo @sec:pcpg-linearity, các từ dài của hai chữ cái khác nhau có khoảng cách tương đối $\frac12$.

Cho $e$ là một cạnh giữa $u$ và $v$ với ràng buộc $C_e \subseteq \Sigma \times \Sigma$. Gọi $D_e$ là một mạch có $2 \cdot 2^h$ đầu vào, chấp nhận đúng các từ $(H(a), H(b))$ với $(a, b) \in C_e$. Mạch này kiểm tra hai điều cùng một lúc: cả hai nửa đều là từ dài, và các chữ cái của hai nửa thỏa mãn ràng buộc. Mỗi hàm của $k$ bit có một mạch, trong đó các bit được hỏi lần lượt. Chỉ có hữu hạn hàm của $2 \cdot 2^h$ bit. Vì vậy ta có thể lấy mạch cho tất cả các hàm này, và ta thêm các cổng không dùng đến cho tới khi mọi mạch có cùng số cổng. Khi đó, theo @lem:pcpg-tester, các số $N$ và $R$ chỉ phụ thuộc vào $h$.

::: theorem thm:pcpg-composition (Phép hợp thành với một bộ kiểm tra) {lean="none: dùng các mạch và đồ thị ràng buộc, chưa có trong Mathlib"}
Với mỗi $h \geq 1$, có một hằng số $K_h$ và một thuật toán chạy trong thời gian đa thức với các tính chất sau. Thuật toán biến mỗi đồ thị ràng buộc $G$ có ít nhất một cạnh và nhiều nhất $2^h$ chữ cái thành một đồ thị ràng buộc $G'$ trên $\Sigma_0 = \{0, 1\}^{10}$.

1. Đồ thị $G'$ không có khuyên, và $|E'| = K_h |E|$.
2. Nếu $\mathrm{UNSAT}(G) = 0$, thì $\mathrm{UNSAT}(G') = 0$.
3. Ta có $\mathrm{UNSAT}(G') \geq \frac{1}{1600} \mathrm{UNSAT}(G)$.
:::

Thừa số mất mát $1600$ không phụ thuộc vào $h$. Đây là lý do của toàn bộ cách dựng: một bảng chữ cái lớn làm tăng kích thước, nhưng không làm giảm giá trị không thỏa mãn. @fig:pcpg-composition cho thấy điều xảy ra với một cạnh. Việc thay các chữ cái lớn bằng các chữ cái có kích thước cố định là phép [[alphabet-reduction|**thu nhỏ bảng chữ cái**]].

::: figure fig:pcpg-composition {fig=d14-pcpg-composition width=0.95}
Một cạnh được thay bằng một bộ kiểm tra. Các khối của $u$ và $v$ chứa các từ dài, và các cạnh khác tại $u$ và $v$ dùng chính các khối này.
:::

::: proof
*Cách dựng* (@fig:pcpg-composition). Mỗi đỉnh $v$ có ít nhất một cạnh trong $G$ trở thành một *khối* gồm $2^h$ đỉnh bit. Với mỗi cạnh $e$ giữa $u$ và $v$, ta lấy đồ thị $T_e$ của @lem:pcpg-tester-graph cho mạch $D_e$, trong đó chứng minh bổ sung và các phép kiểm tra có các đỉnh mới. Còn $2 \cdot 2^h$ đỉnh bit đầu tiên của $T_e$ không phải là đỉnh mới. Chúng là khối của $u$, tiếp theo là khối của $v$. Với một khuyên, cả hai nửa đều là khối của đỉnh $v$ duy nhất đó. Tất cả các cạnh tại $v$ dùng chung khối của $v$.

Mỗi cạnh của $G$ cho đúng $10 R$ cạnh, nên $K_h = 10 R$. Mỗi cạnh mới nối một đỉnh kiểm tra với một đỉnh bit, nên không có khuyên. Với một $h$ cố định, bộ kiểm tra của mỗi mạch trong số hữu hạn mạch là một bảng hữu hạn, nên thuật toán chạy trong thời gian đa thức.

*Phần 2.* Nếu $\sigma$ không vi phạm cạnh nào của $G$, hãy viết $H(\sigma(v))$ vào khối của $v$. Với mỗi cạnh $e$, mạch $D_e$ chấp nhận hai khối. Theo @lem:pcpg-tester-graph, các đỉnh khác của $T_e$ nhận được những chữ cái không vi phạm cạnh nào.

*Phần 3.* Cho $\sigma'$ là một phép gán bất kỳ của $G'$. Gọi $w_v$ là từ có $2^h$ bit trong khối của $v$. Gọi $\sigma(v)$ là một chữ cái $a \in \Sigma$ mà $H(a)$ có khoảng cách nhỏ nhất tới $w_v$. Gọi $F$ là tập các cạnh của $G$ mà $\sigma$ vi phạm; khi đó $|F| \geq \mathrm{UNSAT}(G) |E|$.

Cho $e \in F$ là một cạnh giữa $u$ và $v$. Ta khẳng định rằng $(w_u, w_v)$ là $\frac18$-xa đối với $D_e$. Lấy một từ $(H(a), H(b))$ mà $D_e$ chấp nhận. Khi đó $(a, b) \in C_e$, còn $(\sigma(u), \sigma(v)) \notin C_e$. Vậy $a \neq \sigma(u)$ hoặc $b \neq \sigma(v)$. Giả sử $a \neq \sigma(u)$; trường hợp kia hoàn toàn tương tự. Các từ $H(a)$ và $H(\sigma(u))$ có khoảng cách $\frac12$. Theo bất đẳng thức tam giác, một trong hai từ này có khoảng cách ít nhất là $\frac14$ tới $w_u$. Vì $H(\sigma(u))$ là một từ gần nhất, từ $H(a)$ có khoảng cách ít nhất bằng số này. Khối $w_u$ là một nửa của từ $(w_u, w_v)$, nên khoảng cách tương đối của hai từ đầy đủ ít nhất là $\frac18$.

Theo @lem:pcpg-tester-graph, phép gán $\sigma'$ vi phạm ít nhất tỉ lệ $\frac{1}{8 \cdot 200} = \frac{1}{1600}$ trong $10 R$ cạnh của $T_e$. Các đồ thị $T_e$ ứng với các $e$ khác nhau không có cạnh chung. Vậy $\sigma'$ vi phạm ít nhất $\frac{1}{1600} |F| \cdot 10 R \geq \frac{1}{1600} \mathrm{UNSAT}(G) \, |E'|$ cạnh.
:::

Chứng minh này không hề hỏi một khối có phải là một từ dài đúng hay không. Một khối ở xa mọi từ dài thì cũng ở xa mỗi từ được chấp nhận, nên khối đó đã được xét trong cùng lập luận này.

::: pitfall pit:pcpg-shared-blocks (Các khối phải được dùng chung)
Giả sử ta cho mỗi cạnh một bản sao riêng của hai khối. Khi đó một đỉnh có thể dùng những chữ cái khác nhau cho các cạnh khác nhau, và mỗi bộ kiểm tra có thể được thỏa mãn nếu mỗi ràng buộc chấp nhận ít nhất một cặp. Giá trị không thỏa mãn giảm xuống $0$. Khối chung buộc mọi cạnh tại một đỉnh phải dùng cùng một chữ cái.
:::

::: check chk:pcpg-composition
1. Một bảng chữ cái có $1000$ chữ cái. Một từ dài có độ dài bao nhiêu?
2. Vì sao mạch $D_e$ kiểm tra rằng cả hai nửa đều là từ dài?
3. Với một khuyên tại $v$, từ $w_v$ được dùng hai lần. Chứng minh của Phần 3 xử lý trường hợp này ở đâu?
:::
