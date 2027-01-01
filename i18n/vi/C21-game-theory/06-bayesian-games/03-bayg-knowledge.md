---
title: "Tri thức và đồng thuận"
source: content/C21-game-theory/06-bayesian-games/03-bayg-knowledge.md
source_hash: "2008757e"
translator: agent
reviewed_by: ""
---

Một trò chơi Bayes có các niềm tin ở mọi bậc. Kiểu $t_1$ có một niềm tin về $t_2$; nó cũng có một niềm tin về điều mà $t_2$ tin về $t_1$, và cứ thế tiếp tục. Mục này cho một ngôn ngữ cho các phát biểu như vậy trong một mô hình hữu hạn, với tri thức thay cho niềm tin, và chứng minh định lý Aumann: các người chơi có một tiên nghiệm chung không thể đồng ý là bất đồng.

## Phân hoạch và tri thức

Cho $\Omega$ là một tập hữu hạn các *trạng thái*, với một xác suất $p$ trên $\Omega$, gọi là tiên nghiệm chung. Mỗi người chơi $i$ có một phân hoạch $\Pi_i$ của $\Omega$, và $\Pi_i(\omega)$ là ô chứa $\omega$. Tại trạng thái $\omega$, người chơi $i$ biết $\Pi_i(\omega)$ và không biết gì hơn. Vậy cô không phân biệt được hai trạng thái trong cùng một ô. Một biến cố là một tập con của $\Omega$.

Một trò chơi Bayes hữu hạn là một mô hình loại này. Lấy $\Omega = T$, tiên nghiệm $p$, và cho $\Pi_i$ là phân hoạch của $T$ theo kiểu của người chơi $i$, có các ô là các tập $\{t_i\} \times T_{-i}$. Ngược lại, trong một mô hình $(\Omega, p, \Pi_1, \dots, \Pi_n)$, ô $\Pi_i(\omega)$ có thể đóng vai kiểu của người chơi $i$ tại $\omega$.

::: definition def:bayg-knowledge (Toán tử tri thức) {lean="none: không dự định nối với Lean"}
**Toán tử tri thức** của người chơi $i$ ánh xạ một biến cố $E$ thành biến cố
$$ K_i(E) = \{ \omega \in \Omega : \Pi_i(\omega) \subseteq E \} . $$
Tại trạng thái $\omega$, người chơi $i$ *biết* $E$ nếu $\omega \in K_i(E)$.
:::

Vậy $K_i(E)$ là hợp của các ô của $\Pi_i$ nằm trong $E$. Người chơi $i$ biết $E$ tại $\omega$ khi mọi trạng thái mà cô không phân biệt được với $\omega$ đều nằm trong $E$.

::: proposition prop:bayg-knowledge (Các tính chất của tri thức) {lean="none: không dự định nối với Lean"}
Với mọi biến cố $E$ và $F$ và mọi người chơi $i$:

1. $K_i(\Omega) = \Omega$, và $K_i(E) \subseteq E$;
2. $K_i(E \cap F) = K_i(E) \cap K_i(F)$, nên $E \subseteq F$ kéo theo $K_i(E) \subseteq K_i(F)$;
3. $K_i(K_i(E)) = K_i(E)$;
4. $\Omega \setminus K_i(E) = K_i(\Omega \setminus K_i(E))$.
:::

::: proof
1. Mọi ô đều nằm trong $\Omega$. Vì $\omega \in \Pi_i(\omega)$, bao hàm $\Pi_i(\omega) \subseteq E$ cho $\omega \in E$.
2. Một tập nằm trong $E \cap F$ khi và chỉ khi nó nằm trong $E$ và trong $F$.
3. $K_i(E)$ và $\Omega \setminus K_i(E)$ là các hợp của các ô của $\Pi_i$. Nếu $\omega \in K_i(E)$, ô $\Pi_i(\omega)$ nằm trong $K_i(E)$, nên $\omega \in K_i(K_i(E))$; phần 1 cho bao hàm kia.
4. Nếu $\omega \notin K_i(E)$, thì cả ô $\Pi_i(\omega)$ nằm ngoài $K_i(E)$, vì $K_i(E)$ là một hợp của các ô. Vậy $\omega \in K_i(\Omega \setminus K_i(E))$. Phần 1 cho bao hàm kia.
:::

Phần 1 nói rằng điều được biết là đúng, phần 3 nói rằng một người chơi biết những gì cô biết, và phần 4 nói rằng cô biết những gì cô không biết.

## Tri thức chung

Một biến cố là tri thức chung khi mọi người chơi biết nó, mọi người biết rằng mọi người biết nó, và cứ thế không bao giờ dừng. Đặt $K(E) = K_1(E) \cap \dots \cap K_n(E)$, biến cố mọi người đều biết $E$, và cho $K^m$ là hợp thành $m$ lần của $K$. Có một mô tả thứ hai qua một phân hoạch.

Gọi hai trạng thái $\omega$ và $\omega'$ là *liên thông* nếu có một chuỗi $\omega = \omega_0, \omega_1, \dots, \omega_k = \omega'$ trong đó mỗi cặp $\omega_{j - 1}, \omega_j$ nằm trong một ô của một $\Pi_i$ nào đó. Sự liên thông là một quan hệ tương đương: một chuỗi có thể đảo ngược, và hai chuỗi có thể nối lại. Các lớp của nó tạo thành một phân hoạch $\mathcal{M}$ của $\Omega$, gọi là *phân hoạch thô chung* của $\Pi_1, \dots, \Pi_n$, và $\mathcal{M}(\omega)$ là lớp của $\omega$.

Mỗi ô của $\Pi_i$ nằm trong một lớp, vì các trạng thái của nó liên thông qua các chuỗi có độ dài $1$. Vậy mỗi lớp của $\mathcal{M}$ là một hợp của các ô của mỗi $\Pi_i$. Ngược lại, cho $\mathcal{Q}$ là một phân hoạch có các ô là các hợp của các ô của mỗi $\Pi_i$. Khi đó hai trạng thái của mỗi mắt xích của một chuỗi nằm trong một ô của $\mathcal{Q}$, nên cả chuỗi cũng vậy, và $\mathcal{M}(\omega) \subseteq \mathcal{Q}(\omega)$. Vậy phân hoạch thô chung là phân hoạch mịn nhất trong các phân hoạch thô hơn mỗi $\Pi_i$: phân hoạch thô chung mịn nhất.

::: definition def:bayg-common-knowledge (Tri thức chung) {lean="none: không dự định nối với Lean"}
Một biến cố $E$ là **tri thức chung** tại trạng thái $\omega$ nếu $\mathcal{M}(\omega) \subseteq E$.
:::

::: proposition prop:bayg-common-knowledge (Tri thức chung là tri thức ở mọi bậc) {lean="none: không dự định nối với Lean"}
Một biến cố $E$ là tri thức chung tại $\omega$ khi và chỉ khi $\omega \in K^m(E)$ với mọi $m \ge 1$.
:::

::: proof
Cho $\mathcal{M}(\omega) \subseteq E$, và cho $\omega' \in \mathcal{M}(\omega)$. Với mỗi $i$, $\Pi_i(\omega') \subseteq \mathcal{M}(\omega') = \mathcal{M}(\omega) \subseteq E$, nên $\omega' \in K_i(E)$. Vậy $\mathcal{M}(\omega) \subseteq K(E)$. Cùng lập luận với $K(E)$ thay cho $E$ cho $\mathcal{M}(\omega) \subseteq K^2(E)$, và bằng quy nạp $\mathcal{M}(\omega) \subseteq K^m(E)$ với mọi $m$.

Ngược lại, cho $\omega \in K^m(E)$ với mọi $m \ge 1$. Ta chứng minh bằng quy nạp theo $k$ rằng mọi trạng thái $\omega'$ ở cuối một chuỗi có độ dài $k$ từ $\omega$ nằm trong $K^m(E)$ với mọi $m$. Với $k = 0$, đây là giả thiết. Cho $\omega'$ là một trạng thái như vậy, và cho $\omega''$ nằm trong ô $\Pi_i(\omega')$. Với mọi $m$, $\omega' \in K^{m + 1}(E) \subseteq K_i(K^m(E))$, nên $\Pi_i(\omega') \subseteq K^m(E)$ và $\omega'' \in K^m(E)$. Đây là bước quy nạp. Vậy $\mathcal{M}(\omega) \subseteq K(E) \subseteq E$, theo phần 1 của @prop:bayg-knowledge.
:::

::: example ex:bayg-nine-states (Chín trạng thái)
Cho $\Omega = \{1, \dots, 9\}$ với hai người chơi và các phân hoạch
$$ \Pi_1 : \{1, 2, 3\}, \{4, 5, 6\}, \{7, 8, 9\}, \qquad \Pi_2 : \{1, 2, 3, 4\}, \{5, 6\}, \{7, 8\}, \{9\} . $$
Chuỗi $1, 4, 5$ dùng các ô $\{1, 2, 3, 4\}$ và $\{4, 5, 6\}$, nên phân hoạch thô chung có hai lớp $\{1, \dots, 6\}$ và $\{7, 8, 9\}$. @fig:bayg-partitions vẽ ba phân hoạch.

Cho $E = \{1, 2, 3, 4\}$. Khi đó $K_1(E) = \{1, 2, 3\}$ và $K_2(E) = E$. Tiếp theo, $K_1(K_2(E)) = \{1, 2, 3\}$, nhưng $K_2(K_1(E)) = \varnothing$, vì không ô nào của $\Pi_2$ nằm trong $\{1, 2, 3\}$. Vậy tại trạng thái $1$, cả hai người chơi đều biết $E$, và người chơi $1$ biết rằng người chơi $2$ biết $E$, nhưng người chơi $2$ không biết rằng người chơi $1$ biết $E$. Thật vậy, $K(E) = \{1, 2, 3\}$ và $K^2(E) = \varnothing$. Phù hợp với @prop:bayg-common-knowledge, $E$ không là tri thức chung tại $1$, vì $\mathcal{M}(1) = \{1, \dots, 6\} \not\subseteq E$. Biến cố $\{1, \dots, 6\}$ là tri thức chung tại mỗi trạng thái của nó.
:::

::: figure fig:bayg-partitions {fig=c21-bayg-partitions width=0.9}
Chín trạng thái của @ex:bayg-nine-states trong một lưới $3 \times 3$. Trái: phân hoạch $\Pi_1$, có các ô là các hàng. Giữa: phân hoạch $\Pi_2$. Phải: phân hoạch thô chung, với hai lớp $\{1, \dots, 6\}$ và $\{7, 8, 9\}$. Các trạng thái được tô màu tạo thành biến cố $\{3, 4\}$ của @ex:bayg-dialogue.
:::

## Đồng ý là bất đồng

Từ đây trở đi có hai người chơi. Với một biến cố $E$ và một trạng thái $\omega$ có $p(\Pi_i(\omega)) > 0$, *hậu nghiệm* của người chơi $i$ tại $\omega$ là $q_i(\omega) = \mathbb{P}(E \mid \Pi_i(\omega))$. Hậu nghiệm không đổi trên mỗi ô của $\Pi_i$. Ta nói rằng tại $\omega$ là **tri thức chung rằng hậu nghiệm của người chơi $i$ là $q_i$** nếu $q_i(\omega') = q_i$ với mọi $\omega' \in \mathcal{M}(\omega)$ có $p(\Pi_i(\omega')) > 0$. Nếu $p$ cho mọi trạng thái một xác suất dương, điều này nói rằng biến cố $\{\omega' : q_i(\omega') = q_i\}$ là tri thức chung tại $\omega$ theo nghĩa của @def:bayg-common-knowledge.

::: lemma lem:bayg-averaging (Lấy trung bình trên một phân hoạch) {lean="none: chứng minh Lean là bài tập exr:bayg-lean-averaging"}
Cho $C_1, \dots, C_r$ là các biến cố rời nhau có hợp là $M$, cho $p(M) > 0$, và cho $E$ là một biến cố có $\mathbb{P}(E \mid C_j) = q$ với mọi $j$ có $p(C_j) > 0$. Khi đó $\mathbb{P}(E \mid M) = q$.
:::

::: proof
Nếu $p(C_j) > 0$, thì $p(E \cap C_j) = q \, p(C_j)$. Nếu $p(C_j) = 0$, thì $p(E \cap C_j) = 0 = q \, p(C_j)$. Cộng theo $j$: $p(E \cap M) = q \, p(M)$, rồi chia cho $p(M)$.
:::

::: theorem thm:bayg-aumann-agreement (Định lý đồng thuận của Aumann) {lean="none: không dự định nối với Lean"}
Cho $(\Omega, p, \Pi_1, \Pi_2)$ là một mô hình hữu hạn có một tiên nghiệm chung, cho $E$ là một biến cố, và cho $\omega$ là một trạng thái có $p(\mathcal{M}(\omega)) > 0$. Nếu tại $\omega$ là tri thức chung rằng hậu nghiệm của người chơi $1$ là $q_1$ và rằng hậu nghiệm của người chơi $2$ là $q_2$, thì
$$ q_1 = q_2 = \mathbb{P}(E \mid \mathcal{M}(\omega)) . $$
:::

::: proof
Đặt $M = \mathcal{M}(\omega)$. Theo cách dựng phân hoạch thô chung, $M$ là hợp của các ô $C_1, \dots, C_r$ của $\Pi_1$ nằm trong $M$, và các ô này rời nhau. Với mỗi $C_j$ có $p(C_j) > 0$, chọn $\omega' \in C_j$; khi đó $\mathbb{P}(E \mid C_j) = q_1(\omega') = q_1$ theo giả thiết. Theo @lem:bayg-averaging, $\mathbb{P}(E \mid M) = q_1$. Cùng lập luận với các ô của $\Pi_2$ cho $\mathbb{P}(E \mid M) = q_2$.
:::

Định lý thường được gọi là **định lý đồng thuận**.

Vậy hai người chơi xuất phát từ một tiên nghiệm chung và có các hậu nghiệm là tri thức chung thì có cùng các hậu nghiệm, kể cả khi thông tin của họ khác nhau. Aumann chứng minh định lý năm 1976 [@aumann1976]. Giả thiết tri thức chung không thể làm yếu thành "mỗi người biết hậu nghiệm của người kia". Lấy $\Omega = \{1, 2, 3, 4\}$ với tiên nghiệm đều, $\Pi_1 : \{1, 2\}, \{3, 4\}$, $\Pi_2 : \{1, 2, 3\}, \{4\}$ và $E = \{1, 4\}$. Hậu nghiệm của người chơi $1$ là $\frac12$ tại mọi trạng thái, và hậu nghiệm của người chơi $2$ là $\frac13$ trên $\{1, 2, 3\}$ và $1$ tại $4$. Tại trạng thái $1$, mỗi người chơi biết hậu nghiệm của người kia, và các hậu nghiệm là $\frac12$ và $\frac13$. Nhưng người chơi $2$ không biết rằng người chơi $1$ biết hậu nghiệm của cô: tại trạng thái $3$, mà người chơi $2$ không phân biệt được với $1$, người chơi $1$ không phân biệt được $3$ với $4$. @exr:bayg-no-common-prior cho thấy rằng tiên nghiệm chung cũng cần thiết.

::: example ex:bayg-dialogue (Một cuộc đối thoại)
Lấy mô hình của @ex:bayg-nine-states với tiên nghiệm đều và biến cố $E = \{3, 4\}$. Các hậu nghiệm của người chơi $1$ là $\frac13$ trên $\{1, 2, 3\}$, $\frac13$ trên $\{4, 5, 6\}$ và $0$ trên $\{7, 8, 9\}$. Các hậu nghiệm của người chơi $2$ là $\frac12$ trên $\{1, 2, 3, 4\}$ và $0$ trên các ô còn lại. Tại trạng thái $1$, chúng là $\frac13$ và $\frac12$. Điều này không mâu thuẫn với định lý: người chơi $2$ có hậu nghiệm $\frac12$ tại $1$ và $0$ tại $5$, và cả hai trạng thái đều nằm trong $\mathcal{M}(1)$, nên hậu nghiệm của cô không là tri thức chung tại $1$.

Bây giờ cho các người chơi lần lượt công bố các hậu nghiệm của mình, và cho mỗi lần công bố làm mịn phân hoạch của người nghe. Người chơi $1$ nói $\frac13$; điều này cho người chơi $2$ biết rằng trạng thái nằm trong $\{1, \dots, 6\}$, và hậu nghiệm của cô vẫn là $\frac12$. Người chơi $2$ nói $\frac12$; điều này cho người chơi $1$ biết rằng trạng thái nằm trong $\{1, 2, 3, 4\}$. Ô $\{1, 2, 3\}$ của cô giữ nguyên, và $\{4, 5, 6\}$ tách thành $\{4\}$ và $\{5, 6\}$, nên tại trạng thái $1$ cô lại nói $\frac13$. Điều này cho người chơi $2$ biết rằng trạng thái nằm trong $\{1, 2, 3\}$, và hậu nghiệm của cô trở thành $\frac13$. Bây giờ các hậu nghiệm trùng nhau. Chương trình của chương này chạy các cuộc đối thoại như vậy trên các phân hoạch ngẫu nhiên, và @exr:bayg-dialogue chứng minh rằng mọi cuộc đối thoại đều kết thúc với các hậu nghiệm bằng nhau. Đây là kết quả được nêu trong tên bài báo của Geanakoplos và Polemarchakis, "We can't disagree forever" (Chúng ta không thể bất đồng mãi mãi) [@geanakoplospolemarchakis1982].
:::

## Giao dịch và các niềm tin bậc cao

Một hệ quả liên quan đến giao dịch. Cho $g : \Omega \to \mathbb{R}$ là khoản lợi của người chơi $1$ từ một giao dịch, để người chơi $2$ được lợi $-g$. Một người chơi chấp nhận giao dịch tại một trạng thái kỳ vọng một khoản lợi ít nhất bằng $0$ tại đó. Cả hai có thể cùng chấp nhận, và biết điều đó, không? Milgrom và Stokey xét câu hỏi này trong bài "Information, trade and common knowledge" (Thông tin, giao dịch và tri thức chung), nếu xét theo tên bài; chúng tôi chỉ biết dữ liệu thư mục của bài này [@milgromstokey1982]. Sau đây là một dạng đơn giản, có chứng minh.

::: proposition prop:bayg-no-trade (Thông tin riêng không tạo ra giao dịch) {lean="none: không dự định nối với Lean"}
Cho $p(\omega) > 0$ với mọi trạng thái, và cho $A$ là biến cố cả hai người chơi đều chấp nhận:
$$ A = \{ \omega : \mathbb{E}[g \mid \Pi_1(\omega)] \ge 0 \text{ và } \mathbb{E}[-g \mid \Pi_2(\omega)] \ge 0 \} . $$
Nếu $A$ là tri thức chung tại $\omega$, thì $\mathbb{E}[g \mid C] = 0$ với mọi ô $C$ của $\Pi_1$ hoặc của $\Pi_2$ nằm trong $\mathcal{M}(\omega)$. Vậy không người chơi nào kỳ vọng một khoản lợi dương.
:::

::: proof
Đặt $M = \mathcal{M}(\omega) \subseteq A$. Mỗi ô $C$ của $\Pi_1$ nằm trong $M$ có $\mathbb{E}[g \, \mathbf{1}_C] = p(C) \, \mathbb{E}[g \mid C] \ge 0$. Các ô của $\Pi_1$ nằm trong $M$ có hợp là $M$, nên $\mathbb{E}[g \, \mathbf{1}_M] \ge 0$. Tương tự, các ô của $\Pi_2$ cho $\mathbb{E}[-g \, \mathbf{1}_M] \ge 0$. Vậy $\mathbb{E}[g \, \mathbf{1}_M] = 0$. Đây là một tổng của các số $\mathbb{E}[g \, \mathbf{1}_C] \ge 0$ trên các ô của $\Pi_1$, nên mỗi số đó bằng $0$; điều tương tự đúng với $\Pi_2$.
:::

Vậy nếu các người chơi xuất phát từ một tiên nghiệm chung và giao dịch có tổng bằng không, thì chỉ riêng thông tin riêng không thể tạo ra một giao dịch mà cả hai đều biết là có lợi cho mình. Giao dịch cần một lý do nằm ngoài mô hình, chẳng hạn một nhu cầu tiền mặt hay các sở thích khác nhau.

Các mô hình hữu hạn của mục này còn một ứng dụng nữa. Trong một trò chơi Bayes, một kiểu có các niềm tin về các kiểu của những người khác, và qua đó có các niềm tin về các niềm tin của họ, ở mọi bậc. Ta có thể hỏi điều ngược lại: các hệ phân cấp niềm tin như vậy có thể đóng vai các kiểu của một trò chơi Bayes không? Mertens và Zamir đưa ra một mô hình hình thức của các hệ phân cấp này và chứng minh rằng nó khép kín thành một trò chơi Bayes, và rằng một trò chơi như vậy có thể được xấp xỉ bằng một trò chơi có hữu hạn trạng thái [@mertenszamir1985].

::: theorem thm:bayg-mertens-zamir (Mertens và Zamir, chỉ phát biểu) {lean="none: chỉ phát biểu"}
Các hệ phân cấp niềm tin vô hạn của Harsanyi có một mô hình hình thức, và mô hình này khép kín thành một trò chơi Bayes với thông tin không đầy đủ: chính các hệ phân cấp đóng vai các kiểu. Mọi trò chơi như vậy đều có thể được xấp xỉ bằng một trò chơi có một số hữu hạn trạng thái của thế giới.
:::

Chúng tôi phát biểu định lý như bản tóm tắt của bài báo năm 1985 phát biểu nó [@mertenszamir1985]. Chúng tôi không mở bài báo, nên chúng tôi không đưa ra tôpô trên các hệ phân cấp hay nghĩa chính xác của phép xấp xỉ. Định lý biện minh cho điểm xuất phát của chương này. Dù các người chơi tin gì về nhau, luôn có một không gian kiểu mang được điều đó, và một không gian kiểu hữu hạn đến gần được nó.

::: check chk:bayg-knowledge
1. Trong @ex:bayg-nine-states, tính $K_1(\{1, \dots, 6\})$, $K_2(\{7, 8\})$ và $K_1(\{7, 8\})$.
2. Biến cố $\{7, 8, 9\}$ có là tri thức chung tại trạng thái $8$ không? Còn $\{7, 8\}$ thì sao?
3. Trong @ex:bayg-dialogue, các hậu nghiệm tại trạng thái $7$ là gì, và chúng có là tri thức chung tại đó không?
:::
