---
title: Phép thử, kết cục và biến cố
source: content/P1-probability/01-probability-spaces/01-ps-outcomes-events.md
source_hash: "cdd90e73"
translator: agent
reviewed_by: ""
---

Một phép thử ngẫu nhiên là một hành động mà ta không đoán trước được kết quả: gieo xúc xắc, tung đồng xu, rút một lá bài từ cỗ bài, thời gian chờ đến khi xe buýt tới. Trước khi nói về khả năng xảy ra, ta phải nói rõ các kết quả có thể là gì. Xét con xúc xắc đỏ và con xúc xắc xanh ở đầu chương. Một kết quả là một cặp $(i, j)$, trong đó $i$ là số trên con xúc xắc đỏ và $j$ là số trên con xúc xắc xanh. Có 36 cặp như vậy, và @fig:ps-sample-space vẽ chúng thành một lưới.

::: definition def:ps-sample-space (Không gian mẫu)
**Không gian mẫu** của một phép thử ngẫu nhiên là tập $\Omega$ gồm mọi kết quả có thể của nó. Một phần tử $\omega$ của $\Omega$ là một **kết cục**.
:::

::: lean def:ps-sample-space
:::

Với hai con xúc xắc, $\Omega = \{1, \ldots, 6\} \times \{1, \ldots, 6\}$, [[cartesian-product|tích Descartes]] của hai bản sao của $\{1, \ldots, 6\}$. Mỗi lần thực hiện phép thử cho đúng một kết cục. Hai kết cục khác nhau không thể cùng xảy ra trong một lần thực hiện.

::: example ex:ps-sample-spaces (Các không gian mẫu)
1. Tung đồng xu một lần: $\Omega = \{H, T\}$, với $H$ chỉ mặt ngửa và $T$ chỉ mặt sấp.
2. Tung đồng xu ba lần: $\Omega = \{H, T\}^3$, tập 8 từ độ dài 3 trên hai chữ cái $H$ và $T$, chẳng hạn $HTT$.
3. Tung đồng xu đến khi ra mặt ngửa lần đầu: $\Omega = \{1, 2, 3, \ldots\}$, trong đó kết cục $n$ nghĩa là mặt ngửa đầu tiên xuất hiện ở lần tung thứ $n$.
4. Thời gian chờ xe buýt, tính bằng phút: $\Omega = [0, \infty)$.
:::

Việc chọn $\Omega$ là một phần của mô hình, và một phép thử có thể có nhiều mô hình. Với hai con xúc xắc, ta có thể chỉ ghi lại tổng, với $\Omega' = \{2, 3, \ldots, 12\}$. Tập này nhỏ hơn, nhưng các kết cục của nó không đồng khả năng: tổng 2 chỉ đến từ một cặp, còn tổng 7 đến từ sáu cặp. Một không gian mẫu tốt ghi lại đủ chi tiết để trả lời các câu hỏi ta đặt ra, và thường dễ làm việc hơn khi các kết cục đồng khả năng.

Một phản ví dụ: với một con xúc xắc, tập $\{1, 2, 3, 4, 5, 6, \text{chẵn}\}$ không phải là một không gian mẫu. Một lần gieo ra mặt 4 sẽ cho cùng lúc hai kết quả trong danh sách, 4 và “chẵn”. Các kết cục của một không gian mẫu phải loại trừ nhau.

## Biến cố là các tập hợp

Một câu hỏi về phép thử là một mệnh đề đúng với một số kết cục và sai với các kết cục còn lại. “Tổng bằng 7” đúng với $(1, 6)$ và sai với $(2, 2)$. Như vậy một mệnh đề chọn ra tập các kết cục mà tại đó nó đúng:
$$ A = \{(1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1)\} . $$
Ta gọi một tập như vậy là một biến cố, và nói rằng biến cố $A$ xảy ra khi kết cục của phép thử nằm trong $A$. @sec:ps-axioms làm cho từ này chính xác. Trong lưới của @fig:ps-sample-space, biến cố $A$ là đường chéo được tô, và biến cố $B$ “con xúc xắc đỏ ra mặt 6” là cột được đóng khung.

Các từ của logic trở thành các phép toán trên tập hợp, như trong môn chứng minh. Bảng dưới đây liệt kê chúng.

| Bằng lời | Bằng tập hợp |
| --- | --- |
| $A$ hoặc $B$ xảy ra | [[union|hợp]] $A \cup B$ |
| $A$ và $B$ cùng xảy ra | [[intersection|giao]] $A \cap B$ |
| $A$ không xảy ra | [[complement|phần bù]] $A^c = \Omega \setminus A$ |
| $A$ và $B$ không thể cùng xảy ra | $A \cap B = \varnothing$, các biến cố [[disjoint|rời nhau]] |
| khi $A$ xảy ra thì $B$ xảy ra | $A \subseteq B$ |
| có một kết cục nào đó xảy ra | $\Omega$, biến cố chắc chắn |
| không kết cục nào xảy ra | $\varnothing$, biến cố không thể |

Với hai con xúc xắc, $A \cap B = \{(6, 1)\}$: tổng bằng 7 và con xúc xắc đỏ ra mặt 6 chỉ với cặp $(6, 1)$. Biến cố $A^c$ “tổng khác 7” có $36 - 6 = 30$ kết cục. Biến cố $A \cup B$ có $6 + 6 - 1 = 11$ kết cục, vì cặp $(6, 1)$ nằm trong cả hai tập.

## Mô hình hữu hạn

Trong môn toán rời rạc, một không gian xác suất hữu hạn là một tập hữu hạn $\Omega$ cùng với một trọng số $p(\omega) \ge 0$ cho mỗi kết cục, sao cho tổng các trọng số bằng 1. Xác suất của một tập $A \subseteq \Omega$ là
$$ \mathbb{P}(A) = \sum_{\omega \in A} p(\omega) . $$
Khi cả $n$ kết cục có cùng trọng số $\frac1n$, công thức này thành $\mathbb{P}(A) = |A| / n$, số kết cục thuận lợi chia cho số mọi kết cục. Với hai con xúc xắc, $\mathbb{P}(A) = \frac{6}{36} = \frac16$, $\mathbb{P}(B) = \frac16$ và $\mathbb{P}(A \cap B) = \frac{1}{36}$.

Trong mô hình hữu hạn, mọi tập con của $\Omega$ đều là biến cố và đều có xác suất. Có hai quy tắc. Thứ nhất, $\mathbb{P}(\Omega) = 1$. Thứ hai, nếu $A$ và $B$ rời nhau thì $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B)$, vì tổng trên $A \cup B$ tách thành tổng trên $A$ và tổng trên $B$. Mục sau chỉ ra rằng hai quy tắc này không đủ khi $\Omega$ vô hạn.

::: example ex:ps-dice-worked (Các biến cố của hai con xúc xắc)
Gọi $C$ là biến cố “số lớn hơn trong hai số không vượt quá 3”. Khi đó $C = \{1, 2, 3\} \times \{1, 2, 3\}$ có 9 kết cục, và $\mathbb{P}(C) = \frac{9}{36} = \frac14$. Biến cố “số lớn hơn bằng đúng 3” là $C \setminus D$ với $D = \{1, 2\} \times \{1, 2\}$. Vì $D \subseteq C$, biến cố này có $9 - 4 = 5$ kết cục và xác suất $\frac{5}{36}$.
:::

::: pitfall pit:ps-outcome-vs-event (Kết cục không phải là biến cố)
Kết cục $(6, 1)$ là một phần tử của $\Omega$. Biến cố “kết quả là $(6, 1)$” là tập $\{(6, 1)\}$ có một phần tử. Ta gán xác suất cho biến cố, nên ta viết $\mathbb{P}(\{(6, 1)\})$, không viết $\mathbb{P}((6, 1))$. Sự khác biệt trông có vẻ nhỏ, nhưng với $\Omega$ vô hạn thì nó quan trọng: ở đó, các tập một phần tử không phải lúc nào cũng là những viên gạch đúng để xây dựng.
:::

::: check chk:ps-outcomes-events
1. Cho một không gian mẫu của phép thử “rút lần lượt hai lá bài từ cỗ 52 lá, không trả lá thứ nhất lại”. Nó có bao nhiêu kết cục?
2. Với hai con xúc xắc, viết biến cố “hai số chênh nhau ít nhất 4” dưới dạng một tập, và tìm xác suất của nó.
3. Cho $A$, $B$ và $C$ là các biến cố. Viết “đúng một trong hai biến cố $A$ và $B$ xảy ra” và “ít nhất hai trong ba biến cố $A$, $B$, $C$ xảy ra” bằng hợp, giao và phần bù.
:::
