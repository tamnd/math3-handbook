---
title: "Phạm trù Baire"
source: content/F9-forcing/04-forcing-posets/05-fpos-baire.md
source_hash: "16c7c913"
translator: agent
reviewed_by: ""
---

Định lý phạm trù Baire nói rằng trong một không gian metric đầy đủ, giao của đếm được tập mở trù mật là trù mật. Bổ đề của Rasiowa và Sikorski nói rằng với đếm được tập trù mật cho trước, có một bộ lọc gặp tất cả các tập đó. Với một poset cụ thể, hai kết quả này là cùng một định lý. Ở lần đọc đầu bạn có thể bỏ qua mục này.

## Đỉnh và nhánh

Đặt $D$ là tập mọi dãy trong $2^{<\omega}$ có một số 0 với một số 1 đứng ngay sau. Đây là tập trù mật ở bên trái của @fig:fpos-dense. Những dãy vô hạn $x \in 2^\omega$ nào đi qua một đỉnh của $D$? Mọi dãy, trừ những dãy không có số 1 nào đứng sau một số 0. Các dãy bị trừ ra là $000\dots$, $1000\dots$, $11000\dots$ và cứ thế tiếp tục, cùng với $1111\dots$. Vậy tập đỉnh trù mật này cho một tập nhánh lớn (@fig:fpos-baire), và chỉ có đếm được nhánh tránh được tập đỉnh này.

::: figure fig:fpos-baire {fig=f9-fpos-baire width=0.95}
Một tập đỉnh trù mật trong cây $2^{<\omega}$, được tô màu, và tập các nhánh đi qua các đỉnh này. Ở dưới cùng, các nhánh là các điểm của một đường thẳng, và các khoảng được tô màu là các tập $N_s$ ứng với những đỉnh đầu tiên của tập. Các khoảng của tất cả các đỉnh hợp lại thành một tập mở trù mật.
:::

Không gian $2^\omega$ là tập mọi hàm $x: \omega \to 2$. Nó mang tôpô của [[cantor-cube|khối lập phương Cantor]] (@def:tych-cantor-cube). Với $p \in \operatorname{Fn}(\omega, 2)$, đặt $N_p = \{x \in 2^\omega : p \subseteq x\}$. Các tập $N_p$ tạo thành một cơ sở của tôpô. Nếu $q \le p$ thì $N_q \subseteq N_p$. Hơn nữa, $N_p \cap N_q \ne \emptyset$ khi và chỉ khi $p$ và $q$ tương thích, và khi đó $N_p \cap N_q = N_{p \cup q}$.

## Từ điển

::: theorem thm:fpos-baire (Tập trù mật và tập mở trù mật)
Đặt $\mathbb{P} = \operatorname{Fn}(\omega, 2)$. Với $D \subseteq \mathbb{P}$, đặt $U_D = \bigcup_{p \in D} N_p$. Với $U \subseteq 2^\omega$, đặt $D_U = \{p \in \mathbb{P} : N_p \subseteq U\}$. Với $x \in 2^\omega$, đặt $G_x = \{p \in \mathbb{P} : p \subseteq x\}$.

1. Tập $U_D$ là mở. Tập này trù mật trong $2^\omega$ khi và chỉ khi $D$ tiền trù mật. Nói riêng, $U_D$ là trù mật và mở với mỗi tập trù mật $D$.
2. Cho $U$ là một tập mở. Khi đó $U = U_{D_U}$, và $D_U$ là một tập điều kiện mở. Tập $U$ trù mật trong $2^\omega$ khi và chỉ khi $D_U$ trù mật trong $\mathbb{P}$.
3. Tập $G_x$ là một bộ lọc gặp mọi tập $\{p : n \in \operatorname{dom}(p)\}$, và $G_x \cap D \ne \emptyset$ khi và chỉ khi $x \in U_D$.
:::

::: proof
*Phần 1.* Tập $U_D$ là một hợp của các tập mở. Nó trù mật khi và chỉ khi nó gặp mỗi tập cơ sở $N_q$. Điều kiện này nói rằng với mỗi $q$ có một $p \in D$ với $N_p \cap N_q \ne \emptyset$, tức là $p$ và $q$ tương thích. Vậy điều kiện này nói rằng $D$ tiền trù mật.

*Phần 2.* Nếu $q \le p$ và $N_p \subseteq U$ thì $N_q \subseteq U$. Vậy $D_U$ là mở. Một tập mở là hợp của các tập cơ sở nằm trong nó, nên $U = U_{D_U}$. Nếu $D_U$ trù mật thì $U$ trù mật theo phần 1. Bây giờ giả sử $U$ trù mật, và cho $p \in \mathbb{P}$. Tập mở $N_p \cap U$ khác rỗng. Vậy có một điểm $x$ và một tập cơ sở $N_q$ nằm trong tập này với $x \in N_q$. Các điều kiện $p$ và $q$ đều là các phần của $x$, nên $p \cup q$ là một điều kiện. Điều kiện này mở rộng $p$, và $N_{p \cup q} \subseteq N_q \subseteq U$, nên $p \cup q \in D_U$.

*Phần 3.* Ba tính chất của một bộ lọc được kiểm tra như trong Mục 4.3. Một điều kiện $p$ thuộc $G_x \cap D$ khi và chỉ khi $p \in D$ và $x \in N_p$.
:::

Bây giờ ta có thể so sánh hai định lý. Không gian $2^\omega$ có một metric đầy đủ: $d(x, y) = 2^{-n}$ nếu $n$ là vị trí đầu tiên với $x(n) \ne y(n)$. Vậy @thm:baire-category áp dụng được cho không gian này. Cho $U_0, U_1, \dots$ là các tập mở trù mật, và cho $N_p$ là một tập cơ sở. Theo phần 2, các tập $D_{U_n}$ trù mật. Ta thêm các tập trù mật $\{p : n \in \operatorname{dom}(p)\}$ vào danh sách. Theo @lem:fpos-rasiowa-sikorski, có một bộ lọc $G$ với $p \in G$ gặp tất cả các tập này. Khi đó $x = \bigcup G$ là một hàm từ $\omega$ đến $2$ với $x \in N_p$ và $x \in U_n$ với mỗi $n$. Như vậy định lý phạm trù Baire cho $2^\omega$ được chứng minh. Theo chiều ngược lại, phần 1 biến các tập trù mật $D_n$ thành các tập mở trù mật $U_{D_n}$. Một điểm $x \in N_p$ trong giao của chúng cho bộ lọc $G_x$ mà bổ đề đòi hỏi.

Với một mô hình đếm được, ta nhận được nhiều hơn sự tồn tại của một bộ lọc generic.

::: corollary cor:fpos-generic-residual (Hầu hết các số thực là generic)
Cho $M$ là một mô hình bắc cầu đếm được của ZFC. Tập mọi $x \in 2^\omega$ sao cho $G_x$ là một bộ lọc generic trên $\operatorname{Fn}(\omega, 2)$ đối với $M$ là một [[residual-set|tập phần dư]] trong $2^\omega$.
:::

::: proof
Theo phần 3, tập này là giao của các tập $U_D$ với mọi tập trù mật $D \in M$. Số các tập $U_D$ này là đếm được, và mỗi tập là trù mật và mở. Vậy giao của chúng là một tập phần dư (@prop:baire-residual-dense-open).
:::

Ở đây “hầu hết” được hiểu theo nghĩa phạm trù. Trong Mục 4.1 ta đã thấy rằng một số thực generic không giống kết quả của việc tung đồng xu. Theo nghĩa xác suất, hầu như không có số thực nào là generic. Thật vậy, cho $p_0, p_1, \dots$ là một danh sách các điều kiện trong $M$, và cho $k \in \omega$. Trong $M$, chọn $q_n \le p_n$ có ít nhất $n + k + 1$ phần tử. Tập $\{q_0, q_1, \dots\}$ trù mật và thuộc $M$, nên mỗi số thực generic nằm trong một tập $N_{q_n}$ nào đó. Một dãy kết quả tung đồng xu nằm trong một trong các tập này với xác suất không vượt quá $\sum_n 2^{-(n + k + 1)} = 2^{-k}$, với mỗi $k$.

## Định lý Cantor với một poset

Những phép dựng theo từng bước khác cũng có thể được đọc theo cách này. Một [[dense-linear-order|thứ tự tuyến tính trù mật]] có một phần tử thứ ba nằm giữa hai phần tử khác nhau bất kỳ, và thứ tự này không có đầu mút nếu không có phần tử đầu tiên và không có phần tử cuối cùng. Cantor chứng minh rằng hai thứ tự như vậy là đẳng cấu nếu chúng đếm được và khác rỗng. Trong F3, kết quả này là @exr:wo-embed-in-q.

Các thứ tự $\mathbb{Q}$ và $\mathbb{Q} \setminus \{0\}$ là một ví dụ. Giả sử ta đã gửi $1$ đến $5$ và $2$ đến $6$. Số $3/2$ có thể đi đến đâu? Số nào nằm giữa 5 và 6 cũng được. Và số nào có thể đi đến $-7$? Số nào nhỏ hơn 1 cũng được. Mỗi mẩu hữu hạn đều có thể được mở rộng.

::: theorem thm:fpos-back-and-forth (Các mẩu hữu hạn của một phép đẳng cấu)
Cho $A$ và $B$ là các thứ tự tuyến tính trù mật, đếm được, khác rỗng và không có đầu mút. Đặt $\mathbb{P}$ là tập mọi hàm hữu hạn $p$ với $\operatorname{dom}(p) \subseteq A$ và có giá trị trong $B$, sao cho từ $a < a'$ suy ra $p(a) < p(a')$. Thứ tự là $p \le q \iff p \supseteq q$.

1. Với mỗi $a \in A$, tập $D_a = \{p : a \in \operatorname{dom}(p)\}$ trù mật. Với mỗi $b \in B$, tập $E_b = \{p : b \in \operatorname{ran}(p)\}$ trù mật.
2. Nếu một bộ lọc $G$ trên $\mathbb{P}$ gặp mỗi $D_a$ và mỗi $E_b$, thì $\bigcup G$ là một phép đẳng cấu từ $A$ đến $B$.
3. Với mỗi $p \in \mathbb{P}$ có một phép đẳng cấu $f: A \to B$ với $p \subseteq f$.
:::

::: proof
*Phần 1.* Cho $p = \{(a_1, b_1), \dots, (a_n, b_n)\}$ với $a_1 < \dots < a_n$, nên $b_1 < \dots < b_n$. Cho $a \notin \operatorname{dom}(p)$. Nếu $a_i < a < a_{i + 1}$, ta chọn $b$ với $b_i < b < b_{i + 1}$. Nếu $a < a_1$ hoặc $a_n < a$, ta chọn tương ứng $b < b_1$ hoặc $b > b_n$. Nếu $n = 0$, ta lấy một $b \in B$ bất kỳ. Các phần tử này tồn tại, vì $B$ trù mật, không có đầu mút và khác rỗng. Khi đó $p \cup \{(a, b)\} \in D_a$. Cùng lập luận này, với $A$ và $B$ đổi vai trò cho nhau, chỉ ra rằng $E_b$ trù mật.

*Phần 2.* Đặt $f = \bigcup G$. Hai cặp $(a, b), (a', b') \in f$ nằm trong hai phần tử của $G$, nên chúng cùng nằm trong một mở rộng chung $r \in G$. Vì $r$ là một hàm tăng nghiêm ngặt, từ $a = a'$ suy ra $b = b'$, và từ $a < a'$ suy ra $b < b'$. Vậy $f$ là một hàm tăng nghiêm ngặt. Miền xác định của $f$ là $A$, vì $G$ gặp mỗi $D_a$, và tập giá trị của $f$ là $B$, vì $G$ gặp mỗi $E_b$.

*Phần 3.* Có đếm được tập $D_a$ và $E_b$. Theo @lem:fpos-rasiowa-sikorski, có một bộ lọc $G$ với $p \in G$ gặp tất cả các tập này.
:::

Trong chứng minh của F3, các phần tử của $A$ và của $B$ thay phiên nhau. Bây giờ ta thấy rằng thứ tự của các bước không quan trọng. Và ta có thể thêm nhiều yêu cầu nữa mà không cần chứng minh mới, miễn là các yêu cầu này trù mật và có số lượng đếm được. @exr:fpos-two-colors làm việc này.

Không thể bỏ từ “đếm được”. Đặt $A = \mathbb{R}$ và $B = \mathbb{R} \setminus \{0\}$. Phần 1 và chứng minh của nó vẫn đúng, nên mọi tập $D_a$ và $E_b$ đều trù mật. Nhưng không có bộ lọc nào gặp tất cả các tập này. Một bộ lọc như vậy sẽ cho một phép đẳng cấu, mà trong $\mathbb{R}$ mỗi tập khác rỗng bị chặn có cận trên nhỏ nhất, còn trong $\mathbb{R} \setminus \{0\}$ tập các số âm không có cận trên nhỏ nhất. Với những poset nào, ta có thể lấy một họ không đếm được các tập trù mật mà vẫn có một bộ lọc gặp tất cả các tập đó? Đây là câu hỏi của Mục 9.2.

::: pitfall
Một bộ lọc generic trên poset $\mathbb{P}$ này đối với $M$ cho một phép đẳng cấu không thuộc $M$, vì $\mathbb{P}$ không có nguyên tử. Nhưng $M$ đã biết rằng $A$ và $B$ đẳng cấu, nếu chúng đếm được trong $M$.
:::

::: check chk:fpos-baire
1. Đặt $D = \{p \in \operatorname{Fn}(\omega, 2) : p(k) = 1 \text{ với một } k\}$. Tập $U_D$ là gì? Tập này có trù mật không?
2. Cho $a \in 2^\omega$. Tập điều kiện $D$ nào cho $U_D = 2^\omega \setminus \{a\}$?
3. Có phép đẳng cấu nào từ thứ tự $\mathbb{Q}$ đến chính nó gửi 0 đến 1, 1 đến 5 và 2 đến 6 không? Có phép đẳng cấu nào gửi 0 đến 1 và 1 đến 0 không?
:::
