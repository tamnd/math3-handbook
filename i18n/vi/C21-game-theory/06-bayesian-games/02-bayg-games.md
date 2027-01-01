---
title: "Các trò chơi Bayes"
source: content/C21-game-theory/06-bayesian-games/02-bayg-games.md
source_hash: "a59c9d28"
translator: agent
reviewed_by: ""
---

Mục này cho mô hình của chương. Một trò chơi có thông tin riêng trở thành một trò chơi trong đó tự nhiên đi trước: nó rút một bộ các kiểu theo một phân phối đã biết, và nó cho mỗi người chơi biết kiểu của chính cô. Đây là cách dựng của Harsanyi [@harsanyi1967; @harsanyi1968a; @harsanyi1968b].

## Các kiểu và tiên nghiệm chung

::: definition def:bayg-bayesian-game (Trò chơi Bayes) {lean="none: Mathlib không có trò chơi có thông tin riêng"}
Một **trò chơi Bayes** hữu hạn gồm một tập hữu hạn $N = \{1, \dots, n\}$ các người chơi và, với mỗi người chơi $i$,

1. một tập hữu hạn khác rỗng $T_i$, mà các phần tử là các kiểu của người chơi $i$ (mỗi phần tử là một **kiểu của người chơi**, ở đây là của người chơi $i$);
2. một tập hữu hạn khác rỗng $A_i$ các hành động;
3. một hàm lợi ích $u_i : A \times T \to \mathbb{R}$, trong đó $A = A_1 \times \dots \times A_n$ và $T = T_1 \times \dots \times T_n$;

cùng với một vectơ xác suất $p$ trên $T$, gọi là **tiên nghiệm chung**. Phân phối biên của người chơi $i$ là $p_i(t_i) = \sum_{t_{-i}} p(t_i, t_{-i})$, trong đó tổng chạy trên các bộ $t_{-i}$ gồm các kiểu của những người chơi khác.
:::

Câu chuyện như sau. Một bộ $t = (t_1, \dots, t_n)$ được rút theo phân phối $p$. Người chơi $i$ biết $t_i$ và không biết gì khác. Sau đó các người chơi chọn các hành động của mình cùng một lúc, và người chơi $i$ nhận $u_i(a, t)$. Mọi người chơi đều biết toàn bộ mô tả, kể cả $p$. Vậy điều duy nhất mà người chơi $i$ không biết là các kiểu của những người khác, và về chúng cô có một niềm tin: nếu $p_i(t_i) > 0$, kiểu $t_i$ gán cho $t_{-i}$ [[conditional-probability]] (@def:conditional-probability)
$$ p(t_{-i} \mid t_i) = \frac{p(t_i, t_{-i})}{p_i(t_i)} . $$ {#eq:bayg-belief}
Chữ "chung" mang giả thiết chính: các niềm tin của mọi kiểu của mọi người chơi đến từ một phân phối $p$ bằng cách lấy điều kiện. @exr:bayg-no-common-prior cho thấy điều gì sai khi không có giả thiết này. Một kiểu $t_i$ có $p_i(t_i) = 0$ không có niềm tin theo @eq:bayg-belief; ta sẽ thấy rằng nó không đóng vai trò gì. Nếu $|T_i| = 1$ với mọi $i$, trò chơi Bayes là một trò chơi dạng chiến lược.

Một *chiến lược thuần* của người chơi $i$ là một ánh xạ $s_i : T_i \to A_i$. Một *chiến lược* (hành vi) là một ánh xạ $\sigma_i$ cho mỗi kiểu $t_i$ một [[matrix-game|chiến lược hỗn hợp]] $\sigma_i(t_i) \in \Delta(A_i)$. Với một bộ $\sigma = (\sigma_1, \dots, \sigma_n)$, ta viết $\sigma(t) = (\sigma_1(t_1), \dots, \sigma_n(t_n))$, một bộ hỗn hợp của trò chơi có các lợi ích $u_i(\cdot, t)$, và $u_i(\sigma(t), t)$ là lợi ích hỗn hợp @eq:sgam-mixed-payoff của nó. *Lợi ích ex ante* của người chơi $i$, tức là lợi ích tính trước khi biết các kiểu, là trung bình theo các kiểu:
$$ U_i(\sigma) = \sum_{t \in T} p(t) \, u_i(\sigma(t), t) . $$ {#eq:bayg-ex-ante}
Với một kiểu $t_i$ có $p_i(t_i) > 0$ và một chiến lược hỗn hợp $\alpha \in \Delta(A_i)$, *lợi ích trung gian* của việc chơi $\alpha$ chống lại $\sigma_{-i}$ là
$$ V_i(\alpha, \sigma_{-i} \mid t_i) = \sum_{t_{-i}} p(t_{-i} \mid t_i) \, u_i\bigl(\alpha, \sigma_{-i}(t_{-i}), t\bigr) . $$ {#eq:bayg-interim}
Nhóm các số hạng của @eq:bayg-ex-ante theo kiểu của người chơi $i$. Các số hạng có $p_i(t_i) = 0$ bằng không, và các số hạng còn lại cho
$$ U_i(\sigma) = \sum_{t_i : \, p_i(t_i) > 0} p_i(t_i) \, V_i\bigl(\sigma_i(t_i), \sigma_{-i} \mid t_i\bigr) . $$ {#eq:bayg-ex-ante-interim}
Đây là công thức xác suất toàn phần (@thm:total-probability) ở dạng kỳ vọng.

::: definition def:bayg-bayes-nash-equilibrium (Cân bằng Bayes-Nash) {lean="none: Mathlib không có trò chơi có thông tin riêng"}
Một bộ $\sigma$ các chiến lược của một trò chơi Bayes hữu hạn là một **cân bằng Bayes-Nash** nếu với mọi người chơi $i$ và mọi chiến lược $\sigma_i'$ của người chơi $i$,
$$ U_i(\sigma) \ge U_i(\sigma_i', \sigma_{-i}) . $$
:::

Vậy một cân bằng Bayes-Nash là một cân bằng Nash của trò chơi có các chiến lược là các ánh xạ $\sigma_i$ và có các lợi ích là các lợi ích ex ante. Mệnh đề sau nói rằng điều này giống như đòi mỗi kiểu phản ứng tốt nhất với niềm tin của chính nó.

::: proposition prop:bayg-interim (Cân bằng theo từng kiểu) {lean="none: Mathlib không có trò chơi có thông tin riêng"}
Một bộ $\sigma$ là một cân bằng Bayes-Nash khi và chỉ khi, với mọi người chơi $i$ và mọi kiểu $t_i$ có $p_i(t_i) > 0$, chiến lược hỗn hợp $\sigma_i(t_i)$ cực đại hóa $V_i(\cdot, \sigma_{-i} \mid t_i)$ trên $\Delta(A_i)$. Các chiến lược của các kiểu có $p_i(t_i) = 0$ có thể tùy ý.
:::

::: proof
Cố định $i$ và $\sigma_{-i}$. Một chiến lược $\sigma_i'$ là một lựa chọn tự do một chiến lược hỗn hợp $\sigma_i'(t_i)$ cho mỗi kiểu, và theo @eq:bayg-ex-ante-interim, $U_i(\sigma_i', \sigma_{-i})$ là một tổng các số hạng với các trọng số dương $p_i(t_i)$. Số hạng của $t_i$ chỉ phụ thuộc vào $\sigma_i'(t_i)$. Các kiểu có $p_i(t_i) = 0$ hoàn toàn không xuất hiện.

Giả sử mỗi $\sigma_i(t_i)$ với $p_i(t_i) > 0$ cực đại hóa số hạng của nó. Khi đó với mọi $\sigma_i'$, mỗi số hạng của $U_i(\sigma_i', \sigma_{-i})$ không vượt quá số hạng tương ứng của $U_i(\sigma)$, nên $U_i(\sigma_i', \sigma_{-i}) \le U_i(\sigma)$. Ngược lại, giả sử một kiểu $t_i$ nào đó có $p_i(t_i) > 0$ và một $\alpha \in \Delta(A_i)$ nào đó cho $V_i(\alpha, \sigma_{-i} \mid t_i) > V_i(\sigma_i(t_i), \sigma_{-i} \mid t_i)$. Cho $\sigma_i'$ trùng với $\sigma_i$, trừ $\sigma_i'(t_i) = \alpha$. Khi đó chỉ số hạng của $t_i$ thay đổi, và nó tăng thêm $p_i(t_i)$ nhân với một số dương, nên $U_i(\sigma_i', \sigma_{-i}) > U_i(\sigma)$ và $\sigma$ không là một cân bằng. Không chiều nào dùng các kiểu có xác suất $0$, nên các chiến lược của chúng có thể tùy ý.
:::

Theo @prop:sgam-multilinear, phần 4, áp dụng cho trò chơi có các lợi ích $V_i(\cdot, \sigma_{-i} \mid t_i)$, điều kiện của mệnh đề đúng khi và chỉ khi mọi hành động trong giá của $\sigma_i(t_i)$ là một hành động tốt nhất cho kiểu $t_i$. Chứng minh chỉ dùng tính hữu hạn của $T$. Vậy định nghĩa và mệnh đề đúng với cùng những lời đó cho các chiến lược thuần khi các tập $A_i$ vô hạn, như trong ví dụ Cournot dưới đây.

## Sự tồn tại

Chứng minh sự tồn tại biến mỗi kiểu thành một người chơi riêng. *Dạng tác nhân* của một trò chơi Bayes hữu hạn là trò chơi dạng chiến lược có các người chơi $(i, t_i)$ với $i \in N$ và $t_i \in T_i$. Người chơi $(i, t_i)$ có các chiến lược thuần $A_i$, và nếu bộ các hành động là $a = (a_{j, t_j})$, nó nhận
$$ w_{i, t_i}(a) = \sum_{t_{-i}} p(t_i, t_{-i}) \, u_i\bigl(a_{1, t_1}, \dots, a_{n, t_n}, t\bigr) , $$
trong đó bộ bên trong $u_i$ dùng hành động của tác nhân $(j, t_j)$ với mỗi $j$, với $t_i$ cố định và $t_{-i}$ chạy theo tổng. Một bộ hỗn hợp của dạng tác nhân cũng chính là một bộ chiến lược $\sigma$ của trò chơi Bayes: tác nhân $(j, t_j)$ chơi $\sigma_j(t_j)$.

::: proposition prop:bayg-existence (Sự tồn tại của các cân bằng Bayes-Nash) {lean="none: Mathlib không có định lý điểm bất động Brouwer"}
Mọi trò chơi Bayes hữu hạn đều có một cân bằng Bayes-Nash.
:::

::: proof
Dạng tác nhân là một trò chơi hữu hạn, nên theo @thm:nfix-nash nó có một cân bằng Nash, một bộ hỗn hợp $\sigma$. Cố định một tác nhân $(i, t_i)$ và cho nó chơi $\alpha \in \Delta(A_i)$ trong khi các tác nhân khác theo $\sigma$. Các tác nhân ngẫu nhiên hóa độc lập với nhau, và số hạng của $t_{-i}$ trong $w_{i, t_i}$ chỉ phụ thuộc vào các tác nhân $(j, t_j)$ với $j \ne i$ và vào chính $(i, t_i)$. Vậy lợi ích hỗn hợp của tác nhân là
$$ w_{i, t_i}(\alpha, \sigma_{-(i, t_i)}) = \sum_{t_{-i}} p(t_i, t_{-i}) \, u_i\bigl(\alpha, \sigma_{-i}(t_{-i}), t\bigr) . $$
Nếu $p_i(t_i) > 0$, lợi ích này bằng $p_i(t_i) V_i(\alpha, \sigma_{-i} \mid t_i)$ theo @eq:bayg-belief. Tác nhân cực đại hóa nó tại $\alpha = \sigma_i(t_i)$, nên $\sigma_i(t_i)$ cực đại hóa $V_i(\cdot, \sigma_{-i} \mid t_i)$. Theo @prop:bayg-interim, $\sigma$ là một cân bằng Bayes-Nash.
:::

Một trò chơi Bayes cũng có một *dạng ex ante*: trò chơi dạng chiến lược có các chiến lược thuần là các ánh xạ $s_i : T_i \to A_i$ và có các lợi ích là @eq:bayg-ex-ante. Nó có $|A_i|^{|T_i|}$ chiến lược thuần cho người chơi $i$, thường nhiều hơn rất nhiều so với số người chơi của dạng tác nhân. Một chiến lược hỗn hợp $x_i$ của dạng ex ante cho một chiến lược hành vi: kiểu $t_i$ chơi $a$ với xác suất $\sigma_i(t_i)(a) = \sum x_i(s_i)$, lấy tổng trên các ánh xạ có $s_i(t_i) = a$. Với một $t$ cố định, các hành động $s_1(t_1), \dots, s_n(t_n)$ của các ánh xạ được rút độc lập có các phân phối $\sigma_1(t_1), \dots, \sigma_n(t_n)$ và độc lập với nhau, nên hai chiến lược cho mọi người chơi cùng một lợi ích ex ante. Vậy một cân bằng của dạng ex ante cho một cân bằng Bayes-Nash.

::: example ex:bayg-two-types (Một trò chơi có hai kiểu)
Người chơi $1$ chọn $T$ hoặc $B$, và người chơi $2$ chọn $L$ hoặc $R$. Người chơi $1$ có một kiểu. Người chơi $2$ có kiểu $x$ hoặc kiểu $y$, mỗi kiểu với xác suất $\frac12$, và chỉ cô biết là kiểu nào. Các lợi ích là
$$ u_1 = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}, \qquad u_2(\cdot, x) = \begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}, \qquad u_2(\cdot, y) = \begin{pmatrix} 0 & 2 \\ 1 & 0 \end{pmatrix} , $$
với các hàng $T$, $B$ và các cột $L$, $R$. Kiểu $x$ muốn gặp người chơi $1$, và kiểu $y$ muốn tránh cô.

Cho người chơi $1$ chơi $T$ với xác suất $q$. Kiểu $x$ nhận $q$ từ $L$ và $2(1 - q)$ từ $R$, nên nó chơi $L$ nếu $q > \frac23$ và $R$ nếu $q < \frac23$. Kiểu $y$ nhận $1 - q$ từ $L$ và $2q$ từ $R$, nên nó chơi $L$ nếu $q < \frac13$ và $R$ nếu $q > \frac13$. Gọi $r$ là xác suất để người chơi $2$ chơi $L$, tính trên cả hai kiểu. Khi đó người chơi $1$ nhận $2r$ từ $T$ và $1 - r$ từ $B$, nên cô chơi $T$ nếu $r > \frac13$ và $B$ nếu $r < \frac13$.

Nếu $q > \frac23$, thì $x$ chơi $L$ và $y$ chơi $R$, nên $r = \frac12$ và người chơi $1$ chơi $T$: điều này cho cân bằng thuần ($T$; $x \mapsto L$, $y \mapsto R$). Nếu $\frac13 < q < \frac23$, cả hai kiểu chơi $R$, nên $r = 0$ và người chơi $1$ chơi $B$, mâu thuẫn. Nếu $0 < q < \frac13$, thì $r = \frac12$ và người chơi $1$ chơi $T$, mâu thuẫn; và $q = 0$ cũng dẫn tới mâu thuẫn theo cùng cách đó. Tại $q = \frac23$, kiểu $x$ có thể hỗn hợp, và người chơi $1$ chỉ hỗn hợp nếu $r = \frac13$; với $y$ chơi $R$, điều này đòi $x$ chơi $L$ với xác suất $\frac23$. Tại $q = \frac13$, kiểu $y$ có thể hỗn hợp, $x$ chơi $R$, và $r = \frac13$ đòi $y$ chơi $L$ với xác suất $\frac23$. Vậy trò chơi có đúng ba cân bằng Bayes-Nash:
$$ \bigl(T; \, L, R\bigr), \qquad \bigl(\tfrac23 T; \, \tfrac23 L, R\bigr), \qquad \bigl(\tfrac13 T; \, R, \tfrac23 L\bigr) , $$
trong đó các mục sau dấu chấm phẩy là cách chơi của $x$ và của $y$.

Dạng ex ante là một trò chơi hai ma trận $2 \times 4$. Với các cột $LL$, $LR$, $RL$, $RR$, trong đó chữ cái thứ nhất là hành động của $x$, các ma trận lợi ích của nó là
$$ A = \begin{pmatrix} 2 & 1 & 1 & 0 \\ 0 & \frac12 & \frac12 & 1 \end{pmatrix}, \qquad B = \begin{pmatrix} \frac12 & \frac32 & 0 & 1 \\ \frac12 & 0 & \frac32 & 1 \end{pmatrix} . $$
Chương trình của chương này dựng $(A, B)$ từ các kiểu và chạy phép liệt kê giá của Chương 4 trên nó bằng số học chính xác (@alg:lmkh-support-enumeration). Nó tìm được ba cân bằng, và chúng cho ba cân bằng ở trên: chẳng hạn chiến lược hỗn hợp $\frac23 LR + \frac13 RR$ của cân bằng thứ hai làm cho $x$ chơi $L$ với xác suất $\frac23$ và $y$ chắc chắn chơi $R$.
:::

## Cournot với chi phí riêng

::: example ex:bayg-cournot (Cournot với chi phí riêng)
Hai hãng bán một loại hàng với giá $P = \max(6 - q_1 - q_2, 0)$, như trong @prop:sgam-cournot với $a = 6$ và $b = 1$. Hãng $1$ có chi phí đơn vị $2$, và mọi người đều biết điều đó. Chi phí đơn vị $c$ của hãng $2$ là $1$ hoặc $3$, mỗi giá trị với xác suất $\frac12$, và chỉ hãng $2$ biết nó. Vậy hãng $2$ có hai kiểu, và một chiến lược thuần của hãng $2$ là một cặp $(q_2(1), q_2(3))$.

Kiểu $c$ của hãng $2$ đối mặt với sản lượng đã biết $q_1$, nên theo phần 1 của @prop:sgam-cournot, phản ứng tốt nhất của nó là $q_2(c) = (6 - c - q_1)/2$ khi số này dương. Hãng $1$ không biết $q_2$. Nếu $q_1 \le 6 - q_2(1)$ và $q_1 \le 6 - q_2(3)$, giá dương với cả hai kiểu, và lợi nhuận kỳ vọng của hãng $1$ là
$$ \tfrac12 q_1 (6 - q_1 - q_2(1) - 2) + \tfrac12 q_1 (6 - q_1 - q_2(3) - 2) = q_1 \bigl(4 - q_1 - \bar q_2\bigr) , $$
trong đó $\bar q_2 = \frac12 (q_2(1) + q_2(3))$ là sản lượng trung bình của hãng $2$. Cực đại của nó đạt tại $q_1 = (4 - \bar q_2)/2$. Các điều kiện của @prop:bayg-interim cho ba phương trình:
$$ q_2(1) = \frac{5 - q_1}{2}, \qquad q_2(3) = \frac{3 - q_1}{2}, \qquad q_1 = \frac{4 - \bar q_2}{2} . $$
Hai phương trình đầu cho $\bar q_2 = (4 - q_1)/2$, và khi đó $q_1 = \frac43$, $q_2(1) = \frac{11}{6}$ và $q_2(3) = \frac56$. Các giá là $\frac{17}{6}$ và $\frac{23}{6}$. Còn phải kiểm tra các sản lượng của hãng $1$ mà tại đó một giá có thể bằng $0$. Một sản lượng $q_1 > 6 - \frac{11}{6} = \frac{25}{6}$ làm cho giá không vượt quá $6 - q_1 < 2$ với cả hai kiểu, nên lợi nhuận của nó âm. Vậy $q_1 = \frac43$ là một phản ứng tốt nhất, và ba sản lượng là một cân bằng Bayes-Nash.

So sánh với các trò chơi có thông tin đầy đủ. Nếu cả hai chi phí đều được biết, cân bằng của trò chơi có các chi phí $2$ và $1$ là $(1, 2)$, và với các chi phí $2$ và $3$ nó là $(\frac53, \frac23)$ (@exr:bayg-cournot-linear xét các chi phí tổng quát). Với thông tin riêng, hãng $1$ sản xuất $\frac43$, trung bình của $1$ và $\frac53$, dù chi phí của hãng $2$ là bao nhiêu. Kiểu rẻ của hãng $2$ sản xuất $\frac{11}{6} < 2$, và kiểu đắt sản xuất $\frac56 > \frac23$. Mỗi kiểu trả lời sản lượng $\frac43$ của hãng $1$, không phải sản lượng mà hãng $1$ sẽ chọn nếu nó biết kiểu.
:::

::: check chk:bayg-games
1. Trong @ex:bayg-two-types, đổi tiên nghiệm thành $\frac34$ cho $x$ và $\frac14$ cho $y$. ($T$; $x \mapsto L$, $y \mapsto R$) có còn là một cân bằng không?
2. Dạng tác nhân của @ex:bayg-two-types có bao nhiêu người chơi, và mỗi người chơi có bao nhiêu chiến lược thuần trong dạng ex ante?
3. Trong @ex:bayg-cournot, lợi nhuận kỳ vọng của hãng $1$ là bao nhiêu?
:::
