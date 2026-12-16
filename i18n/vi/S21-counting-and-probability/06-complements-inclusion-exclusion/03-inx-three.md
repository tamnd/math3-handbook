---
title: "Ba tập và nhiều hơn"
source: content/S21-counting-and-probability/06-complements-inclusion-exclusion/03-inx-three.md
source_hash: "34081453"
translator: agent
reviewed_by: ""
---

Trong các số từ 1 đến 300, có bao nhiêu số chia hết cho 2, cho 3 hoặc cho 5? Gọi $A$, $B$ và $C$ là tập các bội của 2, của 3 và của 5. Khi đó $|A| = 150$, $|B| = 100$ và $|C| = 60$. Tổng $150 + 100 + 60 = 310$ lớn hơn 300, nên nó đếm một số số nhiều hơn một lần. Hãy trừ các số thuộc hai trong ba tập: các bội của 6, của 10 và của 15, gồm 50, 30 và 20 số. Ta được $310 - 100 = 210$. Nhưng bây giờ các bội của 30, là các số thuộc cả ba tập, bị mất. Mỗi số đó được cộng ba lần và bị trừ ba lần. Vậy ta cộng chúng lại một lần. Có 10 số như vậy, và đáp số là $210 + 10 = 220$.

## Quy tắc cho ba tập

::: theorem thm:inx-three (Bao hàm và loại trừ cho ba tập)
Cho $A$, $B$ và $C$ là các tập hữu hạn. Khi đó
$$ |A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |A \cap C| - |B \cap C| + |A \cap B \cap C|. $$
:::

::: proof
Lấy một phần tử $x$ của $A \cup B \cup C$, và đếm số lần vế phải đếm nó. Phần tử $x$ thuộc một, hai hoặc ba trong các tập.

Nếu $x$ thuộc đúng một tập, nó được đếm một lần trong $|A| + |B| + |C|$, và nó không thuộc giao nào. Vậy nó được đếm một lần.

Nếu $x$ thuộc đúng hai tập, chẳng hạn $A$ và $B$, nó được đếm hai lần trong $|A| + |B| + |C|$. Nó thuộc một trong ba giao của hai tập, là $A \cap B$, nên nó bị trừ một lần. Nó không thuộc $A \cap B \cap C$. Vậy nó được đếm $2 - 1 = 1$ lần.

Nếu $x$ thuộc cả ba tập, nó được đếm 3 lần trong $|A| + |B| + |C|$, bị trừ 3 lần cho ba giao của hai tập, và được cộng một lần cho $A \cap B \cap C$. Vậy nó được đếm $3 - 3 + 1 = 1$ lần.

Một phần tử không thuộc tập nào được đếm 0 lần. Vậy vế phải đếm mỗi phần tử của $A \cup B \cup C$ đúng một lần, và nó bằng $|A \cup B \cup C|$.
:::

@fig:inx-three ghi các số đếm này vào bảy miền của một biểu đồ Venn của ba tập.

::: figure fig:inx-three {fig=s21-inx-three width=0.75}
Một biểu đồ Venn của ba tập. Trong mỗi miền, tổng cho biết vế phải của @thm:inx-three đếm một phần tử của miền đó bao nhiêu lần. Tổng là $1$ ở các miền thuộc một tập, $2 - 1$ ở các miền thuộc hai tập, và $3 - 3 + 1$ ở giữa. Mỗi tổng đều bằng 1.
:::

::: example ex:inx-onto (Mỗi chữ cái ít nhất một lần)
Có bao nhiêu xâu gồm 5 chữ cái, tạo từ các chữ cái A, B và C, dùng mỗi chữ cái trong ba chữ cái ít nhất một lần?

Có tất cả $3^5 = 243$ xâu. Ta đếm các xâu thiếu một chữ cái. Gọi $A$ là tập các xâu không có chữ A, và tương tự $B$ và $C$ cho các chữ B và C. Một xâu thuộc $A$ chỉ dùng B và C, nên $|A| = 2^5 = 32$, và cũng có $|B| = |C| = 32$. Một xâu thuộc $A \cap B$ chỉ dùng C, nên $|A \cap B| = 1$, và điều này cũng đúng với hai giao còn lại. Không xâu nào thiếu cả ba chữ cái, nên $|A \cap B \cap C| = 0$. Theo @thm:inx-three,
$$ |A \cup B \cup C| = 3 \cdot 32 - 3 \cdot 1 + 0 = 93. $$
Vậy $243 - 93 = 150$ xâu dùng cả ba chữ cái.
:::

## Một số tập bất kỳ

Cùng ý tưởng này đúng với một số tập bất kỳ. Với các tập $A_1, A_2, \dots, A_n$, gọi $S_k$ là tổng số phần tử của tất cả các giao của $k$ tập trong số đó. Vậy $S_1 = |A_1| + |A_2| + \dots + |A_n|$, và $S_2$ là tổng của $|A_i \cap A_j|$ theo tất cả các cặp $i < j$. Tổng $S_k$ có $\binom{n}{k}$ số hạng, mỗi số hạng cho một cách chọn $k$ tập. Các dấu đứng trước $S_1, S_2, S_3, \dots$ là $+, -, +, \dots$.

::: theorem thm:inx-principle (Bao hàm và loại trừ cho $n$ tập)
Cho $A_1, A_2, \dots, A_n$ là các tập hữu hạn. Khi đó
$$ |A_1 \cup A_2 \cup \dots \cup A_n| = S_1 - S_2 + S_3 - \dots + (-1)^{n-1} S_n. $$
:::

Quy tắc này là **nguyên lý bao hàm và loại trừ**. Với $n = 2$ và $n = 3$, nó là @thm:inx-two và @thm:inx-three.

::: proof
Lấy một phần tử $x$ thuộc đúng $m$ tập, với $m \ge 1$. Trong $S_k$, phần tử $x$ được đếm một lần cho mỗi giao của $k$ tập chứa nó. Một giao như vậy chứa $x$ khi và chỉ khi $k$ tập của nó nằm trong số $m$ tập chứa $x$. Vậy $x$ được đếm $\binom{m}{k}$ lần trong $S_k$, và 0 lần khi $k > m$. Ở vế phải, $x$ được đếm
$$ \binom{m}{1} - \binom{m}{2} + \binom{m}{3} - \dots + (-1)^{m-1}\binom{m}{m} $$
lần. Bây giờ dùng định lý nhị thức, @thm:bnt-binomial, với $a = 1$ và $b = -1$:
$$ 0 = (1 - 1)^m = \binom{m}{0} - \binom{m}{1} + \binom{m}{2} - \dots + (-1)^m \binom{m}{m}. $$
Vì $\binom{m}{0} = 1$, tổng ở trên bằng 1. Vậy mỗi phần tử của hợp được đếm đúng một lần, và vế phải bằng số phần tử của hợp.
:::

Thường thì tất cả các giao của $k$ tập có cùng số phần tử $N_k$. Khi đó $S_k = \binom{n}{k} N_k$, và quy tắc trở thành
$$ |A_1 \cup \dots \cup A_n| = \binom{n}{1} N_1 - \binom{n}{2} N_2 + \binom{n}{3} N_3 - \dots + (-1)^{n-1}\binom{n}{n} N_n. $$

::: example ex:inx-four-letters (Bốn chữ cái ở sáu vị trí)
Có bao nhiêu xâu gồm 6 chữ cái, tạo từ A, B, C và D, dùng cả bốn chữ cái?

Gọi $A_i$ là tập các xâu thiếu chữ cái thứ $i$. Các xâu thiếu $k$ chữ cái cho trước dùng $4 - k$ chữ cái còn lại, nên $N_k = (4 - k)^6$. Số xâu thiếu ít nhất một chữ cái là
$$ 4 \cdot 3^6 - 6 \cdot 2^6 + 4 \cdot 1^6 - 1 \cdot 0^6 = 2916 - 384 + 4 - 0 = 2536. $$
Có tất cả $4^6 = 4096$ xâu, nên $4096 - 2536 = 1560$ xâu dùng cả bốn chữ cái.
:::

::: pitfall pit:inx-stop (Dừng quá sớm)
Kim đếm các số từ 1 đến 300 chia hết cho 2, 3 hoặc 5 là $150 + 100 + 60 - 50 - 30 - 20 = 210$. Bạn ấy quên số hạng cuối cùng. Các bội của 30 được cộng ba lần và bị trừ ba lần, nên số đếm của bạn ấy bỏ sót chúng. Quy tắc có một số hạng cho mỗi cỡ của giao, từ 1 tập đến tất cả các tập, và các dấu đan xen đến cuối.
:::

::: check chk:inx-three
1. Trong các số từ 1 đến 120, có bao nhiêu số không chia hết cho số nào trong 2, 3 và 5?
2. Trong một nhóm 60 người, 30 người nói tiếng Anh, 25 người nói tiếng Pháp và 20 người nói tiếng Đức. Trong số đó, 10 người nói tiếng Anh và tiếng Pháp, 8 người nói tiếng Anh và tiếng Đức, 6 người nói tiếng Pháp và tiếng Đức, và 3 người nói cả ba thứ tiếng. Có bao nhiêu người không nói thứ tiếng nào trong ba thứ tiếng đó?
3. Có bao nhiêu xâu gồm 4 chữ cái, tạo từ A, B và C, dùng mỗi chữ cái trong ba chữ cái ít nhất một lần?
4. Viết đầy đủ nguyên lý bao hàm và loại trừ cho bốn tập. Nó có bao nhiêu số hạng?
:::
