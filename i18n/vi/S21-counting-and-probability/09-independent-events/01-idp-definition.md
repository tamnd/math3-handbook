---
title: "Khi tin tức không thay đổi điều gì"
source: content/S21-counting-and-probability/09-independent-events/01-idp-definition.md
source_hash: "f819e834"
translator: agent
reviewed_by: ""
---

Gieo một con xúc xắc đỏ và một con xúc xắc xanh. Tin “xúc xắc đỏ ra 6” không thay đổi khả năng của xúc xắc xanh: xác suất để xúc xắc xanh ra 6 vẫn là $\frac{1}{6}$. Theo ngôn ngữ của Chương 8, $P(\text{xanh ra } 6 \mid \text{đỏ ra } 6) = P(\text{xanh ra } 6)$. Các biến cố như vậy được gọi là độc lập. Mục này đưa ra định nghĩa và chỉ ra cách kiểm tra nó.

## Định nghĩa

Nếu $P(A \mid B) = P(A)$, công thức nhân cho $P(A \cap B) = P(B) \cdot P(A \mid B) = P(A) \cdot P(B)$. Ta lấy dạng tích này làm định nghĩa. Nó đối xứng với $A$ và $B$, và nó không cần điều kiện $P(B) > 0$.

::: definition def:idp-independent (Các biến cố độc lập) {lean="none: the school form of ProbabilityTheory.IndepSet for two events of a finite probability space"}
Hai biến cố $A$ và $B$ là **độc lập** khi
$$ P(A \cap B) = P(A) \cdot P(B). $$
Các biến cố không độc lập là phụ thuộc.
:::

::: theorem thm:idp-news (Tính độc lập và tin tức)
Cho $P(B) > 0$. Khi đó $A$ và $B$ độc lập khi và chỉ khi $P(A \mid B) = P(A)$.
:::

::: proof
Theo định nghĩa của Chương 8, $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$. Số này bằng $P(A)$ khi và chỉ khi $P(A \cap B) = P(A) \cdot P(B)$.
:::

Vì vậy tính độc lập có nghĩa là: tin $B$ đã xảy ra không thay đổi xác suất của $A$. Do tính đối xứng, nếu cũng có $P(A) > 0$, thì tin về $A$ không thay đổi xác suất của $B$.

## Kiểm tra tính độc lập

Để kiểm tra hai biến cố, hãy tính ba số $P(A)$, $P(B)$ và $P(A \cap B)$, và so sánh $P(A \cap B)$ với tích. Cảm nhận của ta về câu chuyện không phải là một phép kiểm tra. Một số biến cố có vẻ liên quan với nhau lại độc lập, và một số biến cố có vẻ tách rời lại không độc lập.

::: example ex:idp-red-blue (Hai con xúc xắc)
Cho $A$ là “xúc xắc đỏ ra 6” và $B$ là “xúc xắc xanh ra 6”. Khi đó $P(A) = P(B) = \frac{6}{36} = \frac{1}{6}$, và $A \cap B = \{(6, 6)\}$, nên $P(A \cap B) = \frac{1}{36} = \frac{1}{6} \cdot \frac{1}{6}$. Các biến cố là độc lập.
:::

::: example ex:idp-sum-seven (Tổng bằng 7 và xúc xắc đỏ ra 6)
Cho $A$ là “xúc xắc đỏ ra 6” và $S_7$ là “tổng bằng 7”. Cả hai con xúc xắc đều tham gia vào tổng, nên ta có thể nghĩ rằng có một mối liên hệ. Nhưng $P(S_7) = \frac{6}{36} = \frac{1}{6}$, và $A \cap S_7 = \{(6, 1)\}$, nên
$$ P(A \cap S_7) = \frac{1}{36} = \frac{1}{6} \cdot \frac{1}{6} = P(A) \cdot P(S_7). $$
Các biến cố là độc lập (@fig:idp-grid). Dù xúc xắc đỏ ra số nào, có đúng một số của xúc xắc xanh làm cho tổng bằng 7. Bây giờ lấy $S_8$, “tổng bằng 8”, với $P(S_8) = \frac{5}{36}$. Khi đó $A \cap S_8 = \{(6, 2)\}$, và $\frac{1}{36}$ không bằng $\frac{1}{6} \cdot \frac{5}{36} = \frac{5}{216}$. Các biến cố này là phụ thuộc: xúc xắc đỏ ra 1 thì tổng không thể bằng 8, còn xúc xắc đỏ ra 6 thì vẫn có thể.
:::

::: figure fig:idp-grid {fig=s21-idp-grid width=0.55}
Biến cố xúc xắc đỏ ra 6 là cột bên phải gồm 6 ô. Tổng bằng 7 là đường chéo gồm 6 ô, và tổng bằng 8 là đường chéo gồm 5 ô. Cột cắt mỗi đường chéo tại một ô. Một ô là $\frac{1}{6}$ của đường chéo tổng 7, bằng tỉ lệ của cột trong bảng, nhưng là $\frac{1}{5}$ của đường chéo tổng 8.
:::

Trong bảng kết quả, với $S_7$, cột chiếm cùng một tỉ lệ của biến cố như của cả bảng. Với $S_8$, nó chiếm một tỉ lệ lớn hơn.

::: example ex:idp-one-die (Hai biến cố của một con xúc xắc)
Gieo một con xúc xắc. Cho $E$ là “chẵn” $= \{2, 4, 6\}$ và $L$ là “nhiều nhất là 4” $= \{1, 2, 3, 4\}$. Khi đó $E \cap L = \{2, 4\}$ và
$$ P(E \cap L) = \frac{2}{6} = \frac{1}{3} = \frac{1}{2} \cdot \frac{2}{3} = P(E) \cdot P(L). $$
Vì vậy $E$ và $L$ là độc lập, mặc dù chúng đến từ cùng một lần gieo. Với “nhiều nhất là 3” $= \{1, 2, 3\}$, phép kiểm tra không thỏa: $P(E \cap \{1, 2, 3\}) = \frac{1}{6}$, nhưng $\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$.
:::

::: example ex:idp-cards (Lá át và lá cơ)
Rút một lá bài từ một cỗ bài 52 lá. Các biến cố “lá át” và “lá cơ” là độc lập: $P(\text{át cơ}) = \frac{1}{52} = \frac{1}{13} \cdot \frac{1}{4}$. Nói bằng lời, tỉ lệ lá át trong các lá cơ, $\frac{1}{13}$, bằng tỉ lệ lá át trong cỗ bài.
:::

## Tính độc lập trong một bảng

Với một bảng tần số, phép kiểm tra so sánh tỉ lệ của một ô với tích các tỉ lệ của hàng và cột của nó.

::: example ex:idp-table (Đeo kính và thuận tay trái)
Trong một trường có 200 học sinh, 60 em đeo kính, 20 em thuận tay trái, và 6 em có cả hai đặc điểm. Chọn ngẫu nhiên một học sinh. Khi đó
$$ P(\text{đeo kính}) \cdot P(\text{tay trái}) = \frac{60}{200} \cdot \frac{20}{200} = 0.3 \cdot 0.1 = 0.03 = \frac{6}{200} = P(\text{đeo kính} \cap \text{tay trái}). $$
Hai biến cố là độc lập. Nói bằng lời: 30% học sinh thuận tay trái đeo kính, bằng tỉ lệ trong cả trường.
:::

Dữ liệu thực tế hầu như không bao giờ cho một tích chính xác. Nếu một cuộc khảo sát tìm thấy 7 học sinh có cả hai đặc điểm, chứ không phải 6, ta sẽ không khẳng định có một mối liên hệ chỉ từ một học sinh. Việc quyết định khi nào một sự chênh lệch là quá lớn để do ngẫu nhiên là một câu hỏi của thống kê.

## Phần bù

Nếu $A$ và $B$ độc lập, thì tin “$B$ đã không xảy ra” cũng không nên thay đổi khả năng của $A$. Định lý tiếp theo nói điều này.

::: theorem thm:idp-complement (Tính độc lập và phần bù)
Nếu $A$ và $B$ độc lập, thì $A$ và $B^{c}$ độc lập, $A^{c}$ và $B$ độc lập, và $A^{c}$ và $B^{c}$ độc lập.
:::

::: proof
Các biến cố $A \cap B$ và $A \cap B^{c}$ là xung khắc, và hợp của chúng là $A$. Vì vậy
$$ P(A \cap B^{c}) = P(A) - P(A \cap B) = P(A) - P(A) \cdot P(B) = P(A) \cdot (1 - P(B)) = P(A) \cdot P(B^{c}). $$
Vì vậy $A$ và $B^{c}$ độc lập. Cùng lập luận đó với vai trò của $A$ và $B$ đổi chỗ cho nhau chỉ ra rằng $A^{c}$ và $B$ độc lập. Áp dụng bước thứ nhất cho cặp độc lập $A^{c}$ và $B$ để được $A^{c}$ và $B^{c}$.
:::

::: pitfall pit:idp-story (Tính độc lập là một sự kiện về các con số)
“Các biến cố đến từ các con xúc xắc khác nhau, nên chúng độc lập” là một lý do tốt để chọn một mô hình. Nhưng trong một mô hình cho trước, tính độc lập là một sự kiện về ba con số, và chỉ phép kiểm tra quyết định nó. @ex:idp-sum-seven và @ex:idp-one-die cho thấy các biến cố độc lập có vẻ liên quan với nhau. Khi một bài toán cho bạn các xác suất, hãy kiểm tra chúng. Khi một bài toán nói với bạn rằng các biến cố là độc lập, bạn có thể nhân.
:::

::: check chk:idp-definition
1. Gieo một con xúc xắc. “Chẵn” và “ít nhất là 5” có độc lập không?
2. Rút một lá bài. “Lá già” và “màu đen” có độc lập không? “Lá già” và “lá hình” có độc lập không?
3. $A$ và $B$ độc lập, với $P(A) = 0.3$ và $P(B) = 0.6$. Tìm $P(A \cap B)$, $P(A \cup B)$ và $P(A \cap B^{c})$.
4. Trong một lớp 25 học sinh, 10 em chơi một nhạc cụ, 10 em chơi một môn thể thao, và 2 em làm cả hai. Hai biến cố này có độc lập với một học sinh được chọn ngẫu nhiên không?
:::
