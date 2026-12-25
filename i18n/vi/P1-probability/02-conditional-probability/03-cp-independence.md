---
title: Tính độc lập
source: content/P1-probability/02-conditional-probability/03-cp-independence.md
source_hash: "6e8f47ef"
translator: agent
reviewed_by: ""
---

Lại gieo một con xúc xắc đỏ và một con xúc xắc xanh. Gọi $A$ là biến cố “con xúc xắc đỏ ra mặt chẵn” và $S_7$ là biến cố “tổng bằng 7”. Việc biết $A$ có làm thay đổi khả năng xảy ra $S_7$ không? Biến cố $S_7$ có sáu kết cục, $(1, 6), (2, 5), \dots, (6, 1)$, nên $\mathbb{P}(S_7) = 1/6$. Ba kết cục trong số đó có con xúc xắc đỏ ra mặt chẵn: $(2, 5)$, $(4, 3)$ và $(6, 1)$. Vậy $\mathbb{P}(S_7 \mid A) = (3/36)/(18/36) = 1/6$. Việc biết $A$ giữ nguyên xác suất của $S_7$.

Tổng bằng 8 thì khác. Biến cố $S_8$ có năm kết cục, $(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)$, nên $\mathbb{P}(S_8) = 5/36$. Ba kết cục trong số đó có con xúc xắc đỏ ra mặt chẵn, nên $\mathbb{P}(S_8 \mid A) = (3/36)/(18/36) = 1/6$, lớn hơn $5/36$. Con xúc xắc đỏ ra mặt chẵn làm cho tổng bằng 8 dễ xảy ra hơn.

Đẳng thức $\mathbb{P}(S_7 \mid A) = \mathbb{P}(S_7)$ tương đương với $\mathbb{P}(S_7 \cap A) = \mathbb{P}(S_7) \, \mathbb{P}(A)$. Dạng thứ hai đối xứng theo hai biến cố, và nó vẫn có nghĩa khi một trong hai biến cố có xác suất $0$. Ta lấy nó làm định nghĩa.

::: definition def:independent-events-general (Các biến cố độc lập)
Hai biến cố $A$ và $B$ của một không gian xác suất là **độc lập** khi
$$\mathbb{P}(A \cap B) = \mathbb{P}(A) \, \mathbb{P}(B).$$
:::

::: lean def:independent-events-general
:::

Khi $\mathbb{P}(B) > 0$, chia hai vế cho $\mathbb{P}(B)$: các biến cố $A$ và $B$ độc lập khi và chỉ khi $\mathbb{P}(A \mid B) = \mathbb{P}(A)$. Vậy trong ví dụ hai con xúc xắc, $A$ và $S_7$ độc lập, còn $A$ và $S_8$ không độc lập.

::: example ex:cp-independence-examples (Độc lập và không độc lập)
1. Rút một lá bài từ cỗ bài. Hai biến cố “lá bài là lá K” và “lá bài là lá cơ” độc lập: $\mathbb{P}(\text{K cơ}) = 1/52 = \frac{4}{52} \cdot \frac{13}{52}$.
2. Một biến cố $A$ với $\mathbb{P}(A) = 0$ hoặc $\mathbb{P}(A) = 1$ độc lập với mọi biến cố $B$. Nếu $\mathbb{P}(A) = 0$ thì $\mathbb{P}(A \cap B) \le \mathbb{P}(A) = 0$. Nếu $\mathbb{P}(A) = 1$ thì $\mathbb{P}(A^c \cap B) = 0$, nên $\mathbb{P}(A \cap B) = \mathbb{P}(B) = \mathbb{P}(A) \, \mathbb{P}(B)$.
3. Hai biến cố rời nhau $A$ và $B$ có xác suất dương không bao giờ độc lập. Ở đây $\mathbb{P}(A \cap B) = 0$, nhưng $\mathbb{P}(A) \, \mathbb{P}(B) > 0$. Nếu bạn biết $A$ đã xảy ra thì bạn biết $B$ đã không xảy ra.
:::

Ví dụ thứ ba đáng được xem lại, vì ngôn từ dễ gây nhầm. Các biến cố rời nhau không thể cùng xảy ra, nên mỗi biến cố cho ta biết nhiều điều về biến cố kia. Các biến cố độc lập có thể cùng xảy ra, và biến cố này không cho ta biết gì về biến cố kia.

Nếu $A$ không cho ta biết gì về $B$, thì “$A$ đã không xảy ra” cũng không nên cho ta biết gì về $B$. Mệnh đề tiếp theo chứng minh điều này, cho cả một họ biến cố cùng lúc. Trước hết ta cần định nghĩa cho các họ.

## Họ các biến cố {#sec:cp-families}

Với ba biến cố $A$, $B$, $C$, ta có thể đòi hỏi mỗi cặp độc lập. Như ta sẽ thấy ngay sau đây, điều đó không đủ cho phần lớn các ứng dụng. Ta đòi hỏi quy tắc tích đúng cho mọi họ con hữu hạn.

::: definition def:mutually-independent (Các biến cố độc lập toàn phần)
Một họ biến cố $(A_i)_{i \in I}$ là **độc lập toàn phần** khi với mọi tập chỉ số hữu hạn khác rỗng $J \subseteq I$,
$$\mathbb{P}\Big(\bigcap_{j \in J} A_j\Big) = \prod_{j \in J} \mathbb{P}(A_j).$$
Họ đó là **độc lập từng đôi** khi $A_i$ và $A_j$ độc lập với mọi $i \ne j$ thuộc $I$.
:::

::: lean def:mutually-independent
:::

Với ba biến cố, tính độc lập toàn phần đòi hỏi bốn đẳng thức: một đẳng thức cho mỗi cặp trong ba cặp, và $\mathbb{P}(A \cap B \cap C) = \mathbb{P}(A) \, \mathbb{P}(B) \, \mathbb{P}(C)$. Họ biến cố có thể vô hạn, như các lần tung đồng xu ở mục sau; định nghĩa vẫn chỉ kiểm tra các họ con hữu hạn. Khi ta nói các biến cố độc lập mà không thêm từ nào khác, ta hiểu là độc lập toàn phần.

::: proposition prop:pairwise-not-mutual (Độc lập từng đôi là chưa đủ)
Có ba biến cố độc lập từng đôi nhưng không độc lập toàn phần.
:::

::: proof
Tung hai đồng xu cân đối, sao cho mỗi kết cục trong bốn kết cục $\mathrm{HH}, \mathrm{HT}, \mathrm{TH}, \mathrm{TT}$ có xác suất $1/4$. Gọi $A$ là biến cố “đồng xu thứ nhất ra mặt ngửa”, $B$ là biến cố “đồng xu thứ hai ra mặt ngửa”, và $C$ là biến cố “hai đồng xu ra cùng một mặt”. Khi đó $A = \{\mathrm{HH}, \mathrm{HT}\}$, $B = \{\mathrm{HH}, \mathrm{TH}\}$ và $C = \{\mathrm{HH}, \mathrm{TT}\}$, mỗi biến cố có xác suất $1/2$. Hai biến cố bất kỳ trong số đó gặp nhau tại đúng một kết cục $\mathrm{HH}$, nên
$$\mathbb{P}(A \cap B) = \mathbb{P}(A \cap C) = \mathbb{P}(B \cap C) = \frac{1}{4} = \frac{1}{2} \cdot \frac{1}{2},$$
và ba cặp đều độc lập. Nhưng ta cũng có $A \cap B \cap C = \{\mathrm{HH}\}$, nên $\mathbb{P}(A \cap B \cap C) = 1/4$, trong khi $\mathbb{P}(A) \, \mathbb{P}(B) \, \mathbb{P}(C) = 1/8$.
:::

::: lean prop:pairwise-not-mutual
:::

@fig:cp-pairwise-independent vẽ bốn kết cục và ba biến cố. Một biến cố không cho biết gì về một biến cố khác, nhưng hai biến cố cùng nhau quyết định biến cố thứ ba: nếu cả hai đồng xu ra mặt ngửa thì chúng ra cùng một mặt. Vậy hai trong ba biến cố cho ta biết đầy đủ về biến cố thứ ba, và họ này không độc lập toàn phần.

::: figure fig:cp-pairwise-independent {fig=p1-pairwise-independent width=1}
Ba biến cố của @prop:pairwise-not-mutual trên bốn kết cục của hai đồng xu. (a) $A$: đồng xu thứ nhất ngửa. (b) $B$: đồng xu thứ hai ngửa. (c) $C$: hai đồng xu như nhau. Hai biến cố bất kỳ có chung đúng một kết cục, $\mathrm{HH}$, nên mỗi cặp độc lập. Cả ba biến cố cũng chỉ có chung $\mathrm{HH}$, và $1/4 \ne 1/8$.
:::

Tính độc lập toàn phần vẫn còn khi ta thay một số biến cố bằng phần bù của chúng. Ta dùng điều này ở @sec:cp-borel-cantelli.

::: proposition prop:cp-independent-complements (Phần bù của các biến cố độc lập)
Cho $(A_i)_{i \in I}$ là một họ độc lập toàn phần. Với mỗi $i$, gọi $E_i$ là $A_i$ hoặc $A_i^c$. Khi đó $(E_i)_{i \in I}$ độc lập toàn phần.
:::

::: proof
Chỉ cần thay từng biến cố một. Nếu họ vẫn độc lập khi ta thay một biến cố bằng phần bù của nó, thì họ vẫn độc lập sau một số hữu hạn bước như vậy. Định nghĩa chỉ xét các họ con hữu hạn.

Vậy cho $k \in I$, và cho $J \subseteq I$ là một tập hữu hạn. Nếu $k \notin J$ thì đẳng thức ứng với $J$ không thay đổi gì. Nếu $k \in J$, đặt $C = \bigcap_{j \in J, j \ne k} A_j$, giao của các biến cố còn lại của $J$ (với $C = \Omega$ khi $J = \{k\}$). Tập $C$ là hợp rời của $C \cap A_k$ và $C \cap A_k^c$, nên
$$\mathbb{P}(C \cap A_k^c) = \mathbb{P}(C) - \mathbb{P}(C \cap A_k) = \prod_{j \ne k} \mathbb{P}(A_j) - \mathbb{P}(A_k) \prod_{j \ne k} \mathbb{P}(A_j) = \mathbb{P}(A_k^c) \prod_{j \ne k} \mathbb{P}(A_j),$$
trong đó các tích lấy theo $j \in J$, và ta đã dùng tính độc lập của họ cũ hai lần. Đây chính là quy tắc tích cho $J$ với $A_k^c$ thay cho $A_k$.
:::

::: lean prop:cp-independent-complements
:::

::: example ex:cp-reliability (Mắc nối tiếp và mắc song song)
Một cỗ máy có ba bộ phận, mỗi bộ phận hoạt động với xác suất $0.9$, độc lập với các bộ phận khác. Nếu máy cần cả ba bộ phận (các bộ phận mắc nối tiếp), máy hoạt động với xác suất $0.9^3 = 0.729$. Nếu máy chỉ cần một trong ba bộ phận (các bộ phận mắc song song), máy chỉ hỏng khi cả ba bộ phận đều hỏng. Theo @prop:cp-independent-complements, các sự cố hỏng là độc lập, nên máy hỏng với xác suất $0.1^3 = 0.001$ và hoạt động với xác suất $0.999$.
:::

::: pitfall
Tính độc lập là một tính chất của độ đo xác suất, không chỉ của các tập hợp, và bạn không thể nhìn thấy nó trên hình vẽ các tập. Các biến cố rời nhau là cái đối lập với các biến cố độc lập, không phải một ví dụ của chúng. Hãy kiểm tra quy tắc tích bằng các con số. Với ba biến cố trở lên, hãy kiểm tra nó cho mọi họ con: ba đẳng thức đúng cho các cặp không suy ra được đẳng thức thứ tư.
:::

::: check chk:cp-independence
1. Các biến cố $A$ và $B$ có $\mathbb{P}(A) = 0.4$, $\mathbb{P}(B) = 0.5$ và $\mathbb{P}(A \cup B) = 0.7$. Chúng có độc lập không?
2. Chứng minh rằng một biến cố $A$ độc lập với chính nó khi và chỉ khi $\mathbb{P}(A)$ bằng $0$ hoặc $1$.
3. Trong @prop:pairwise-not-mutual, cặp $A$, $B \cap C$ có độc lập không?
:::
