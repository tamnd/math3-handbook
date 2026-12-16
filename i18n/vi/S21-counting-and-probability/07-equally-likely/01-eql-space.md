---
title: "Không gian mẫu và biến cố"
source: content/S21-counting-and-probability/07-equally-likely/01-eql-space.md
source_hash: "108f9e58"
translator: agent
reviewed_by: ""
---

Gieo hai con xúc xắc, một con đỏ và một con xanh. Trong S13, bạn đã vẽ một bảng 36 ô cho phép thử này, mỗi ô cho một cặp số. Bảng đó là một tập: tập tất cả những gì có thể xảy ra. Trong mục này, ta đặt tên cho tập đó, và ta viết mỗi câu hỏi về các con xúc xắc thành một câu hỏi về một phần của tập đó.

## Không gian mẫu

::: definition def:eql-space (Không gian mẫu và kết quả) {lean="none: the school name for a finite set of outcomes of an experiment, the carrier of a probability measure on a finite type"}
**Không gian mẫu** của một phép thử là tập tất cả các kết quả có thể của nó. Ta viết nó là $\Omega$, chữ cái Hy Lạp omega viết hoa. Mỗi phần tử của $\Omega$ là một kết quả. Trong cuốn sách này, một không gian mẫu luôn là một tập hữu hạn, và mỗi lần ta thực hiện phép thử, đúng một kết quả xảy ra.
:::

Với một con xúc xắc, $\Omega = \{1, 2, 3, 4, 5, 6\}$. Với một đồng xu, $\Omega = \{\mathrm{H}, \mathrm{T}\}$. Với con xúc xắc đỏ và con xúc xắc xanh, một kết quả là một cặp $(r, b)$: số $r$ trên con xúc xắc đỏ và số $b$ trên con xúc xắc xanh. Vậy
$$ \Omega = \{(r, b) : r, b \in \{1, 2, 3, 4, 5, 6\}\}, $$
và theo quy tắc nhân (@thm:mpr-product), $|\Omega| = 6 \cdot 6 = 36$.

Không gian mẫu phải liệt kê mỗi kết quả có thể đúng một lần. Hai danh sách sau không dùng được. Danh sách $\{1, 2, 3, 4, 5\}$ cho một con xúc xắc bỏ sót 6. Danh sách $\{\text{chẵn}, \text{lẻ}, 6\}$ có kết quả 6 hai lần, vì 6 là số chẵn.

## Biến cố

Một câu hỏi về phép thử, chẳng hạn “tổng có bằng 8 không?”, có câu trả lời là có với một số kết quả và không với các kết quả khác. Các kết quả có câu trả lời là có tạo thành một tập con của $\Omega$.

::: definition def:eql-event (Biến cố) {lean="none: the school name for a subset of a finite sample space"}
Một **biến cố** là một tập con của không gian mẫu. Một biến cố $A$ xảy ra khi kết quả của phép thử là một phần tử của $A$.
:::

Với hai con xúc xắc, biến cố “tổng bằng 8” là
$$ A = \{(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)\}, $$
với $|A| = 5$. Biến cố “hai số giống nhau” là $B = \{(1, 1), (2, 2), \dots, (6, 6)\}$, với $|B| = 6$. @fig:eql-dice vẽ cả hai biến cố trong bảng 36 kết quả.

::: figure fig:eql-dice {fig=s21-eql-dice width=0.6}
36 kết quả của một con xúc xắc đỏ và một con xúc xắc xanh. Biến cố $A$, “tổng bằng 8”, là đường chéo gồm 5 ô từ trên bên phải xuống dưới bên trái. Biến cố $B$, “hai số giống nhau”, là đường chéo còn lại gồm 6 ô. Hai biến cố có chung ô $(4, 4)$.
:::

Có hai biến cố đặc biệt. Tập rỗng $\varnothing$ là một biến cố không bao giờ xảy ra, tức là [[impossible-event]] của S13. Cả tập $\Omega$ là một biến cố luôn xảy ra, tức là [[certain-event]].

## Hoặc, và, không

Các từ nối các biến cố trở thành các phép toán trên tập hợp. Cho $A$ và $B$ là các biến cố.

- Biến cố “$A$ hoặc $B$” xảy ra khi $A$ xảy ra, hoặc $B$ xảy ra, hoặc cả hai cùng xảy ra. Nó là hợp $A \cup B$.
- Biến cố “$A$ và $B$” xảy ra khi cả hai cùng xảy ra. Nó là giao $A \cap B$.
- Biến cố “không $A$” xảy ra khi $A$ không xảy ra. Nó là phần bù $A^c$, tập các kết quả của $\Omega$ không thuộc $A$. Đây là [[complementary-event]] của S13.

Trong @fig:eql-dice, $A \cap B = \{(4, 4)\}$, tức là hai số 4. Theo nguyên lý bao hàm và loại trừ của Chương 6, hợp $A \cup B$ có $5 + 6 - 1 = 10$ kết quả. Phần bù $B^c$ là biến cố “hai số khác nhau”, với $36 - 6 = 30$ kết quả.

Trong toán học, “hoặc” luôn bao gồm “cả hai”. “Một mặt ngửa hoặc một mặt 6” bao gồm cả trường hợp có mặt ngửa và mặt 6 cùng lúc. Khi ta muốn nói “một trong hai nhưng không phải cả hai”, ta nói rõ như vậy.

## Xác suất là tỉ số của các số đếm

S13 đã định nghĩa xác suất của một biến cố khi tất cả các kết quả là [[equally-likely-outcomes|đồng khả năng]]: số kết quả trong biến cố, chia cho số tất cả các kết quả. Với các từ của mục này, đây là tỉ số của số phần tử của hai tập.

::: definition def:eql-probability (Xác suất với các kết quả đồng khả năng) {lean="none: the uniform probability on a finite sample space, the counting measure divided by the size of the space"}
Cho $\Omega$ là một không gian mẫu có các kết quả đồng khả năng. Xác suất của một biến cố $A$ là
$$ P(A) = \frac{|A|}{|\Omega|}. $$
:::

Với các con xúc xắc, $P(A) = \frac{5}{36}$, $P(B) = \frac{6}{36} = \frac{1}{6}$ và $P(A \cap B) = \frac{1}{36}$.

::: theorem thm:eql-range (Miền giá trị của một xác suất)
Cho $\Omega$ là một không gian mẫu có các kết quả đồng khả năng, và cho $A$ là một biến cố. Khi đó $0 \le P(A) \le 1$. Ngoài ra $P(\varnothing) = 0$ và $P(\Omega) = 1$.
:::

::: proof
Biến cố $A$ là một tập con của $\Omega$, nên $0 \le |A| \le |\Omega|$. Chia cho $|\Omega|$, là một số dương: $0 \le P(A) \le 1$. Ngoài ra $|\varnothing| = 0$ cho $P(\varnothing) = 0$, và $P(\Omega) = \frac{|\Omega|}{|\Omega|} = 1$.
:::

::: example ex:eql-letters (Một tấm thẻ từ chữ PROBABILITY)
11 chữ cái của PROBABILITY được viết trên 11 tấm thẻ, và người ta rút ngẫu nhiên một tấm thẻ. Gọi $V$ là biến cố “một nguyên âm” và $B$ là biến cố “chữ B”.

Không gian mẫu là tập 11 tấm thẻ, không phải tập 9 chữ cái khác nhau, vì các tấm thẻ là đồng khả năng còn các chữ cái thì không. Các nguyên âm là O, A, I, I, nên $|V| = 4$ và $P(V) = \frac{4}{11}$. Chữ B nằm trên 2 tấm thẻ, nên $P(B) = \frac{2}{11}$. Hai biến cố không có tấm thẻ chung, nên $V \cap B = \varnothing$, và $P(V \cap B) = 0$.
:::

::: pitfall pit:eql-letters (Các chữ cái khác nhau không phải là các kết quả)
Leo viết: “PROBABILITY có 9 chữ cái khác nhau, P, R, O, B, A, I, L, T và Y, và một trong số đó là B. Vậy $P(B) = \frac{1}{9}$.” 9 chữ cái này không đồng khả năng, vì B và I mỗi chữ nằm trên hai tấm thẻ. Trước hết hãy làm cho các kết quả đồng khả năng: đặt tên cho hai tấm thẻ có chữ B là $\mathrm{B}_1$ và $\mathrm{B}_2$, như với các viên bi của S13.
:::

::: check chk:eql-space
1. Một đồng xu được tung ba lần. Hãy viết không gian mẫu thành một tập các xâu như HTH. Nó có bao nhiêu kết quả?
2. Trong phép thử của câu 1, hãy viết biến cố “đúng hai mặt ngửa” dưới dạng một tập, và tìm xác suất của nó.
3. Gieo hai con xúc xắc. Gọi $A$ là “tổng bằng 7” và $B$ là “con xúc xắc đỏ ra mặt 1”. Hãy liệt kê $A \cap B$, và tìm $|A \cup B|$.
4. Hãy viết biến cố “hai số không giống nhau” cho hai con xúc xắc bằng lời với chữ “và”, và tìm xác suất của nó.
:::
