---
title: "Định nghĩa xác suất có điều kiện"
source: content/S21-counting-and-probability/08-given-information/02-cnd-definition.md
source_hash: "d61dd20c"
translator: agent
reviewed_by: ""
---

Quy tắc $\frac{|A \cap B|}{|B|}$ cần các kết quả đồng khả năng. Chia cả tử và mẫu cho $|\Omega|$:
$$ \frac{|A \cap B|}{|B|} = \frac{|A \cap B| / |\Omega|}{|B| / |\Omega|} = \frac{P(A \cap B)}{P(B)}. $$
Vế phải chỉ dùng các xác suất. Vì vậy nó có nghĩa trong mọi mô hình, cả khi các kết quả không đồng khả năng. Ta lấy nó làm định nghĩa.

## Định nghĩa

::: definition def:cnd-conditional (Xác suất có điều kiện) {lean="none: the school form of ProbabilityTheory.cond, the measure restricted to B and scaled by the inverse of P(B)"}
Cho $A$ và $B$ là các biến cố, với $P(B) > 0$. **Xác suất có điều kiện** của $A$ khi biết $B$ là
$$ P(A \mid B) = \frac{P(A \cap B)}{P(B)}. $$
Ta đọc $P(A \mid B)$ là “xác suất của $A$ khi biết $B$”. Biến cố $B$ là điều kiện.
:::

Dấu gạch đứng không phải là phép chia. Nó tách biến cố mà ta hỏi, ở bên trái, khỏi biến cố mà ta biết, ở bên phải. Định nghĩa cần $P(B) > 0$. Ta không thể biết rằng một biến cố không thể đã xảy ra.

Khi các kết quả là đồng khả năng, định nghĩa cho lại phép đếm của @sec:cnd-restrict: $P(A \mid B) = \frac{|A \cap B|}{|B|}$. Với một bảng tần số, nó là số đếm trong ô chia cho số đếm trong hàng hoặc cột của điều kiện.

::: example ex:cnd-numbers (Từ ba xác suất)
Với hai biến cố, $P(A) = 0.5$, $P(B) = 0.4$ và $P(A \cap B) = 0.1$. Khi đó
$$ P(A \mid B) = \frac{0.1}{0.4} = 0.25, \qquad P(B \mid A) = \frac{0.1}{0.5} = 0.2. $$
Tin “$B$ đã xảy ra” làm giảm xác suất của $A$ từ 0.5 xuống 0.25.
:::

::: example ex:cnd-loaded (Một con xúc xắc lệch)
Trong @ex:eql-loaded, một con xúc xắc lệch ra mặt 6 với xác suất 0.25 và ra mỗi số khác với xác suất 0.15. Ta biết rằng số đó là số chẵn. Biến cố “chẵn” có xác suất $0.15 + 0.15 + 0.25 = 0.55$, nên
$$ P(\text{mặt 6} \mid \text{chẵn}) = \frac{P(\text{mặt 6})}{P(\text{chẵn})} = \frac{0.25}{0.55} = \frac{5}{11} \approx 0.45. $$
Ở đây ta không thể đếm các kết quả, vì chúng không đồng khả năng. Định nghĩa vẫn dùng được. Với một con xúc xắc cân đối, đáp số sẽ là $\frac{1}{3}$.
:::

## Xác suất có điều kiện tuân theo các quy tắc

Cố định một biến cố $B$ với $P(B) > 0$. Với mỗi biến cố $A$, bây giờ ta có một số $P(A \mid B)$. Các số này tuân theo các quy tắc của Chương 7, với $B$ ở vị trí của $\Omega$.

::: theorem thm:cnd-rules (Các quy tắc khi biết B)
Cho $P(B) > 0$. Khi đó:

1. $0 \le P(A \mid B) \le 1$ với mỗi biến cố $A$, và $P(B \mid B) = 1$;
2. nếu $A_1$ và $A_2$ xung khắc, thì $P(A_1 \cup A_2 \mid B) = P(A_1 \mid B) + P(A_2 \mid B)$;
3. $P(A^{c} \mid B) = 1 - P(A \mid B)$.
:::

::: proof
(1) Biến cố $A \cap B$ là một tập con của $B$, nên $0 \le P(A \cap B) \le P(B)$. Chia cho $P(B)$. Ngoài ra $P(B \mid B) = \frac{P(B)}{P(B)} = 1$.

(2) Các biến cố $A_1 \cap B$ và $A_2 \cap B$ là xung khắc, và hợp của chúng là $(A_1 \cup A_2) \cap B$. Theo công thức cộng,
$$ P((A_1 \cup A_2) \cap B) = P(A_1 \cap B) + P(A_2 \cap B). $$
Chia cho $P(B)$.

(3) Các biến cố $A$ và $A^{c}$ là xung khắc, và hợp của chúng là $\Omega$. Theo (2), $P(A \mid B) + P(A^{c} \mid B) = P(\Omega \mid B) = \frac{P(B)}{P(B)} = 1$.
:::

Vì vậy, mọi quy tắc của xác suất vẫn đúng sau khi có tin, miễn là mỗi xác suất có cùng một điều kiện. Ví dụ, trong @ex:cnd-revision, xác suất để một học sinh của khóa ôn tập không đạt là $1 - 0.9 = 0.1$, và đúng là $\frac{8}{80} = 0.1$.

::: example ex:cnd-two-sixes (Ít nhất một mặt 6, khi biết hai số khác nhau)
Gieo hai con xúc xắc, và ta biết rằng chúng ra hai số khác nhau. Tìm xác suất có ít nhất một mặt 6.

Điều kiện $B$ có $36 - 6 = 30$ kết quả. Biến cố “không có mặt 6” có $5 \cdot 5 = 25$ kết quả, và 5 kết quả trong số đó có hai số giống nhau, nên $|\text{không có mặt 6} \cap B| = 20$. Theo quy tắc của phần bù khi biết $B$,
$$ P(\text{ít nhất một mặt 6} \mid B) = 1 - \frac{20}{30} = \frac{1}{3}. $$
Khi không có tin, xác suất là $\frac{11}{36} \approx 0.31$, nhỏ hơn $\frac{1}{3}$ một chút.
:::

## Nói bằng lời

Hầu hết các lỗi với xác suất có điều kiện là lỗi ngôn ngữ. Mỗi cụm từ sau gọi tên một điều kiện, biến cố sau dấu gạch:

- “xác suất của $A$ khi biết $B$”, “xác suất của $A$ nếu $B$”;
- “tỉ lệ những $B$ cũng là $A$”;
- “trong số những người đã làm $B$, bao nhiêu người đã làm $A$?”.

Trong @ex:cnd-revision, “tỉ lệ học sinh của khóa ôn tập đã đạt” là $P(\text{đạt} \mid \text{học ôn}) = 0.9$. “Tỉ lệ học sinh đã học khóa ôn tập và đã đạt” là $P(\text{đạt} \cap \text{học ôn}) = \frac{72}{200} = 0.36$. Tỉ lệ thứ nhất lấy 80 học sinh của khóa ôn tập làm toàn thể. Tỉ lệ thứ hai lấy cả 200 học sinh làm toàn thể.

::: pitfall pit:cnd-and-given (“Khi biết” không phải là “và”)
$P(A \mid B)$ và $P(A \cap B)$ là hai số khác nhau. Số thứ nhất chia cho $P(B)$, nên nó lớn ít nhất bằng số thứ hai: $P(A \cap B) = P(B) \cdot P(A \mid B) \le P(A \mid B)$. Trước khi tính, hãy hỏi: toàn thể là gì? Nếu toàn thể là nhóm $B$, xác suất là xác suất có điều kiện. Nếu toàn thể là tất cả mọi người, đó là xác suất của giao.
:::

::: check chk:cnd-definition
1. Với hai biến cố, $P(A) = 0.6$, $P(B) = 0.5$ và $P(A \cap B) = 0.2$. Tìm $P(A \mid B)$ và $P(B \mid A)$.
2. Dùng @ex:cnd-revision để tìm $P(\text{không đạt} \mid \text{không học ôn})$ và $P(\text{không học ôn} \mid \text{không đạt})$.
3. Một vòng quay ra 1 với xác suất 0.5, ra 2 với 0.2, ra 3 với 0.2 và ra 4 với 0.1. Tìm $P(1 \mid \text{lẻ})$.
4. Tại sao $P(A \mid B)$ không có nghĩa khi $P(B) = 0$?
:::
