---
title: Các hệ quả của tiên đề
source: content/P1-probability/01-probability-spaces/04-ps-rules.md
source_hash: "1dc5df47"
translator: agent
reviewed_by: ""
---

Một cỗ máy có 50 bộ phận. Mỗi bộ phận hỏng trong một năm với xác suất $0.001$, và ta không biết gì về việc các lần hỏng phụ thuộc vào nhau thế nào. Ta có thể nói gì về khả năng có ít nhất một bộ phận hỏng không? Câu trả lời là có: khả năng đó không vượt quá $50 \cdot 0.001 = 0.05$, dù sự phụ thuộc là thế nào. Mục này chứng minh cận đó và các quy tắc khác mà bạn đã dùng với xúc xắc, chỉ từ các tiên đề mà thôi.

## Các quy tắc cơ bản

::: theorem thm:probability-properties (Các quy tắc của xác suất)
Cho $(\Omega, \mathcal{F}, \mathbb{P})$ là một không gian xác suất và cho $A, B \in \mathcal{F}$.

1. (Quy tắc phần bù) $\mathbb{P}(A^c) = 1 - \mathbb{P}(A)$.
2. (Quy tắc hiệu) Nếu $A \subseteq B$ thì $\mathbb{P}(B \setminus A) = \mathbb{P}(B) - \mathbb{P}(A)$.
3. (Tính đơn điệu) Nếu $A \subseteq B$ thì $\mathbb{P}(A) \le \mathbb{P}(B)$.
4. (Công thức bao hàm và loại trừ) $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B) - \mathbb{P}(A \cap B)$.
:::

::: proof
1. Các tập $A$ và $A^c$ rời nhau, và $A \cup A^c = \Omega$. Theo tính cộng tính hữu hạn (@prop:ps-finite-additivity), $\mathbb{P}(A) + \mathbb{P}(A^c) = \mathbb{P}(\Omega) = 1$.
2. Vì $A \subseteq B$, tập $B$ là hợp rời nhau của $A$ và $B \setminus A$. Do đó $\mathbb{P}(B) = \mathbb{P}(A) + \mathbb{P}(B \setminus A)$, và ta trừ đi $\mathbb{P}(A)$, một số hữu hạn.
3. Theo phần 2, $\mathbb{P}(B) - \mathbb{P}(A) = \mathbb{P}(B \setminus A) \ge 0$.
4. Tập $A \cup B$ là hợp rời nhau của $A$ và $B \setminus A$, và $B \setminus A = B \setminus (A \cap B)$ với $A \cap B \subseteq B$. Theo tính cộng tính hữu hạn và phần 2,
$$ \mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B \setminus (A \cap B)) = \mathbb{P}(A) + \mathbb{P}(B) - \mathbb{P}(A \cap B) . $$
:::

::: lean thm:probability-properties
:::

Theo định nghĩa, các giá trị của $\mathbb{P}$ nằm trong $[0, 1]$. Tính đơn điệu cho ta lại $\mathbb{P}(A) \le \mathbb{P}(\Omega) = 1$, nên có thể bỏ phần này của định nghĩa: nó suy ra từ các phần khác khi ta đã biết $\mathbb{P}(A) \ge 0$.

::: example ex:ps-at-least-one-six (Ít nhất một mặt 6)
Gieo một con xúc xắc bốn lần, với 1296 từ độ dài 4 đồng khả năng. Gọi $A$ là biến cố “có ít nhất một mặt 6”. Phần bù của nó, “không có mặt 6 nào”, có $5^4 = 625$ từ. Vậy $\mathbb{P}(A) = 1 - \frac{625}{1296} = \frac{671}{1296} \approx 0.518$. Quy tắc phần bù biến một phép đếm khó, đếm các từ có một, hai, ba hoặc bốn mặt 6, thành một phép đếm dễ.
:::

Với ba biến cố, ta áp dụng phần 4 hai lần. Viết $A \cup B \cup C = (A \cup B) \cup C$ và $(A \cup B) \cap C = (A \cap C) \cup (B \cap C)$. Khi đó
$$ \mathbb{P}(A \cup B \cup C) = \mathbb{P}(A) + \mathbb{P}(B) + \mathbb{P}(C) - \mathbb{P}(A \cap B) - \mathbb{P}(A \cap C) - \mathbb{P}(B \cap C) + \mathbb{P}(A \cap B \cap C) . $$
@exr:ps-inclusion-exclusion-three yêu cầu bạn điền các bước còn thiếu. Quy luật này tiếp tục cho $n$ biến cố, với các dấu đan xen, như trong nguyên lý bao hàm và loại trừ của phép đếm.

## Cận hợp

Công thức bao hàm và loại trừ cần xác suất của mọi giao. Ta thường không biết các xác suất đó. Khi đó một cận sẽ giúp ích: bỏ hết các số hạng hiệu chỉnh, và tổng các xác suất chỉ có thể quá lớn, không bao giờ quá nhỏ. @fig:ps-union-bound cho thấy vì sao: trong tổng, các phần mà các biến cố chồng lên nhau được đếm hai hoặc ba lần.

::: figure fig:ps-union-bound {fig=p1-union-bound width=1.0}
Cận hợp. (a) Ba biến cố chồng lên nhau $A_1$, $A_2$ và $A_3$, với diện tích khoảng $0.18$, $0.15$ và $0.13$; hợp của chúng được tô và có diện tích $0.35$. (b) Ba xác suất xếp chồng lên nhau cho $0.46$, lớn hơn xác suất $0.35$ của hợp, vì các phần chồng lên nhau được đếm nhiều hơn một lần.
:::

::: theorem thm:union-bound (Cận hợp)
Cho $(\Omega, \mathcal{F}, \mathbb{P})$ là một không gian xác suất và cho $A_1, A_2, A_3, \ldots \in \mathcal{F}$. Khi đó
$$ \mathbb{P}\left(\bigcup_{n=1}^{\infty} A_n\right) \le \sum_{n=1}^{\infty} \mathbb{P}(A_n) . $$
Điều tương tự đúng với hữu hạn biến cố: $\mathbb{P}(A_1 \cup \cdots \cup A_n) \le \mathbb{P}(A_1) + \cdots + \mathbb{P}(A_n)$.
:::

::: proof
Ta làm cho các biến cố rời nhau mà không thay đổi hợp của chúng. Đặt $B_1 = A_1$ và
$$ B_n = A_n \setminus (A_1 \cup \cdots \cup A_{n-1}) \quad \text{với } n \ge 2 . $$
Như vậy $B_n$ là phần của $A_n$ không nằm trong một biến cố nào đứng trước. Theo @prop:ps-sigma-closed, mỗi $B_n$ thuộc $\mathcal{F}$.

Các tập $B_n$ đôi một rời nhau. Thật vậy, cho $m < n$. Khi đó $B_m \subseteq A_m$, và $B_n$ không chứa điểm nào của $A_m$, nên $B_m \cap B_n = \varnothing$.

Các tập $B_n$ có cùng hợp với các tập $A_n$. Mỗi $B_n \subseteq A_n$, nên $\bigcup_n B_n \subseteq \bigcup_n A_n$. Ngược lại, cho $\omega \in \bigcup_n A_n$, và gọi $n$ là chỉ số nhỏ nhất với $\omega \in A_n$. Khi đó $\omega$ không thuộc $A_m$ nào đứng trước, nên $\omega \in B_n$.

Bây giờ tính cộng tính đếm được và tính đơn điệu (@thm:probability-properties, phần 3, với $B_n \subseteq A_n$) cho
$$ \mathbb{P}\left(\bigcup_{n} A_n\right) = \mathbb{P}\left(\bigcup_{n} B_n\right) = \sum_{n} \mathbb{P}(B_n) \le \sum_{n} \mathbb{P}(A_n) . $$
Với hữu hạn biến cố, ta đặt $A_k = \varnothing$ với mọi chỉ số sau chỉ số cuối cùng.
:::

::: lean thm:union-bound
:::

Phương pháp của chứng minh này, thay các biến cố bằng các mảnh rời nhau có cùng hợp, là công cụ chính của chương này. Ta dùng lại nó cho tính liên tục ở @sec:ps-continuity.

::: example ex:ps-machine (Cỗ máy có 50 bộ phận)
Gọi $A_k$ là biến cố “bộ phận $k$ hỏng”, trong đó $\mathbb{P}(A_k) = 0.001$ với $k = 1, \ldots, 50$. Biến cố “có ít nhất một bộ phận hỏng” là $A_1 \cup \cdots \cup A_{50}$. Theo cận hợp, xác suất của nó không vượt quá $50 \cdot 0.001 = 0.05$, nên cỗ máy hoạt động với xác suất ít nhất $0.95$. Nếu các bộ phận hỏng độc lập với nhau thì giá trị đúng là $1 - 0.999^{50} \approx 0.0488$, gần với cận. Nếu bộ phận 1 hỏng khi và chỉ khi mọi bộ phận khác cùng hỏng thì giá trị đó là $0.001$. Cận đúng trong mọi trường hợp.
:::

::: example ex:ps-birthday-bound (Trùng ngày sinh)
Có $n$ người trong một phòng, và giả sử ngày sinh của mỗi người là một trong 365 ngày, các ngày đồng khả năng và các ngày sinh độc lập với nhau. Với một cặp người, khả năng họ trùng ngày sinh là $\frac{1}{365}$. Có $\binom{n}{2}$ cặp, nên theo cận hợp
$$ \mathbb{P}(\text{có một cặp trùng ngày sinh}) \le \binom{n}{2} \frac{1}{365} . $$
Với $n = 10$, ta được xác suất không vượt quá $\frac{45}{365} \approx 0.123$; giá trị đúng xấp xỉ $0.117$. Cận này tốt khi nó nhỏ. Với $n = 30$, cận cho $\frac{435}{365} > 1$, một điều đúng nhưng vô ích.
:::

::: pitfall pit:ps-union-bound-equality (Cận hợp không phải là đẳng thức)
Cận hợp chỉ trở thành đẳng thức khi các phần chồng lên nhau có xác suất 0. Một lỗi thường gặp là cộng xác suất của các biến cố không rời nhau, chẳng hạn “khả năng có ít nhất một mặt 6 trong 6 lần gieo là $6 \cdot \frac16 = 1$”. Giá trị đúng là $1 - (5/6)^6 \approx 0.665$. Một tổng các xác suất lớn hơn 1 là dấu hiệu chắc chắn rằng các biến cố chồng lên nhau.
:::

::: check chk:ps-rules
1. Nếu $\mathbb{P}(A) = 0.6$, $\mathbb{P}(B) = 0.5$ và $\mathbb{P}(A \cup B) = 0.8$, hãy tìm $\mathbb{P}(A \cap B)$ và $\mathbb{P}(A \setminus B)$.
2. Có thể có các biến cố với $\mathbb{P}(A) = 0.7$, $\mathbb{P}(B) = 0.6$ và $\mathbb{P}(A \cap B) = 0.2$ không? Hãy giải thích.
3. Chứng minh rằng $\mathbb{P}(A \cap B) \ge \mathbb{P}(A) + \mathbb{P}(B) - 1$ với mọi biến cố $A$ và $B$.
:::
