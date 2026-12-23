---
title: Các tập không tách được
source: content/F5-computability/08-computably-enumerable/07-cenum-inseparable.md
source_hash: "6702bb33"
translator: agent
reviewed_by: ""
---

Hai tập c.e. rời nhau $A$ và $B$ cho hai chương trình, một chương trình xác nhận việc thuộc $A$ và một chương trình xác nhận việc thuộc $B$. Nếu $A \cup B = \mathbb{N}$, @thm:cenum-complement làm $A$ quyết định được. Nếu không, một tập quyết định được vẫn có thể tách chúng, đặt toàn bộ $A$ về một phía và toàn bộ $B$ về phía kia. Mục này chứng tỏ rằng điều đó không nhất thiết xảy ra.

::: definition def:cenum-inseparable (Không tách được bằng tập quyết định được)
Một tập quyết định được $C$ *tách* các tập rời nhau $A, B \subseteq \mathbb{N}$ nếu $A \subseteq C$ và $B \cap C = \emptyset$. Các tập $A$ và $B$ là **không tách được bằng tập quyết định được** nếu không tập quyết định được nào tách chúng.
:::

::: lean def:cenum-inseparable
:::

Nếu $A$ không quyết định được, thì $A$ và $\overline{A}$ không tách được bằng tập quyết định được, vì tập duy nhất tách chúng là $A$. Trường hợp đáng chú ý là hai tập c.e. có hợp bỏ sót vô hạn số.

::: theorem thm:cenum-inseparable (Các tập c.e. không tách được bằng tập quyết định được)
Các tập
$$ A = \{ e : \varphi_e(e) = 0 \}, \qquad B = \{ e : \varphi_e(e) = 1 \} $$
là c.e., rời nhau và không tách được bằng tập quyết định được.
:::

::: proof
$A$ là miền xác định của hàm chạy $P_e$ trên $e$ và dừng nếu đầu ra là $0$, và lặp mãi trong trường hợp ngược lại. Vậy $A$ là c.e., và $B$ là c.e. theo cùng cách. Chúng rời nhau, vì $\varphi_e(e)$ có nhiều nhất một giá trị. Giả sử một tập quyết định được $C$ tách chúng. Hàm $\chi_C$ toàn phần và tính được; cho $c$ là một chỉ số của nó. Nếu $c \in C$, thì $\varphi_c(c) = 1$, nên $c \in B$, tập này rời với $C$. Nếu $c \notin C$, thì $\varphi_c(c) = 0$, nên $c \in A \subseteq C$. Cả hai trường hợp đều không thể xảy ra.
:::

::: lean thm:cenum-inseparable
:::

Chứng minh là lập luận đường chéo của @thm:halt-halting với một điểm xoay. Chương trình $c$ được hỏi về chính nó, và tập tách dự đoán điều ngược lại với điều $c$ làm. @fig:cenum-inseparable vẽ lập luận này. Cả $A$ lẫn $B$ đều không quyết định được: một tập $A$ quyết định được sẽ tách chúng, và phần bù của một tập $B$ quyết định được cũng vậy.

::: figure fig:cenum-inseparable {fig=f5-cenum-inseparable width=0.85}
Các tập $A = \{ e : \varphi_e(e) = 0 \}$ và $B = \{ e : \varphi_e(e) = 1 \}$ trong $\mathbb{N}$, và một tập quyết định được $C$ chứa $A$ và tránh $B$. Chỉ số $c$ của $\chi_C$ không thể đặt vào đâu: ở trong $C$ nó xuất ra $1$ trên chính nó nên thuộc $B$, và ở ngoài $C$ nó xuất ra $0$ nên thuộc $A$.
:::

Chương 9 dùng các cặp như vậy cho các lý thuyết. Nếu một lý thuyết phi mâu thuẫn chứng minh được các câu nói $e \in A$ với $e \in A$ và bác bỏ chúng với $e \in B$, thì các định lý của nó sẽ tách $A$ khỏi $B$ nếu chúng quyết định được. Vậy lý thuyết đó không quyết định được, và nếu tập tiên đề của nó là c.e. thì nó không đầy đủ. Chương 9 cũng dùng một cặp như vậy để chứng minh định lý Tennenbaum.

::: check chk:cenum-inseparable
1. Tập $\{ e : \varphi_e(e) = 2 \}$ có rời với $A$ và $B$ không? Nó có là c.e. không?
2. Cho một tập quyết định được tách các số chẵn khỏi $\{ 1 \}$.
3. Vì sao $A \cup B$ không quyết định được?
:::
