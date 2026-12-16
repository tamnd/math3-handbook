---
title: "Xung khắc không phải là độc lập"
source: content/S21-counting-and-probability/09-independent-events/02-idp-disjoint.md
source_hash: "a30f5b52"
translator: agent
reviewed_by: ""
---

Các từ “xung khắc” và “độc lập” đều có vẻ nói rằng hai biến cố “không liên quan gì đến nhau”. Nhưng chúng có nghĩa khác nhau. Các biến cố xung khắc không thể cùng xảy ra. Các biến cố độc lập không thay đổi khả năng của nhau. Mục này chỉ ra rằng với các biến cố có xác suất dương, hai tính chất này không bao giờ cùng đúng.

## Định lý

::: theorem thm:idp-disjoint (Các biến cố xung khắc là phụ thuộc)
Cho $A$ và $B$ là các biến cố xung khắc với $P(A) > 0$ và $P(B) > 0$. Khi đó $A$ và $B$ không độc lập.
:::

::: proof
Vì $A$ và $B$ xung khắc, $A \cap B = \emptyset$, nên $P(A \cap B) = 0$. Vì $P(A) > 0$ và $P(B) > 0$, tích $P(A) \cdot P(B)$ là số dương. Vì vậy $P(A \cap B) \neq P(A) \cdot P(B)$, và các biến cố không độc lập.
:::

Chứng minh thì ngắn, nhưng ý nghĩa thì mạnh. Nếu $A$ và $B$ xung khắc, thì tin “$B$ đã xảy ra” cho ta biết rằng $A$ đã không xảy ra. Vì vậy $P(A \mid B) = 0$, mặc dù $P(A) > 0$. Tin này thay đổi khả năng của $A$ nhiều nhất mà một tin có thể làm.

@fig:idp-square cho thấy hai tình huống. Các biến cố độc lập phải chồng lên nhau, và phần chung phải có đúng kích thước.

::: figure fig:idp-square {fig=s21-idp-square width=0.85}
Hai hình vẽ của hình vuông đơn vị, ở đó diện tích là xác suất. Bên trái: $A$ và $B$ là hai dải không gặp nhau, nên $P(A \cap B) = 0$. Bên phải: $A$ là một dải đứng có chiều rộng $P(A)$ và $B$ là một dải ngang có chiều cao $P(B)$. Chúng cắt nhau theo một hình chữ nhật có diện tích $P(A) \cdot P(B)$, nên chúng độc lập.
:::

## Ví dụ của cả hai loại

::: example ex:idp-even-odd (Xung khắc và phụ thuộc)
Gieo một con xúc xắc. Các biến cố “chẵn” và “lẻ” là xung khắc, và mỗi biến cố có xác suất $\frac{1}{2}$. Vì vậy chúng phụ thuộc: $P(\text{chẵn} \cap \text{lẻ}) = 0$, nhưng $\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$. Thực ra tin “lẻ” xác định hoàn toàn câu trả lời cho “chẵn”.
:::

::: example ex:idp-two-sixes (Độc lập và không xung khắc)
Gieo hai con xúc xắc. Các biến cố “xúc xắc đỏ ra 6” và “xúc xắc xanh ra 6” là độc lập (@ex:idp-red-blue). Chúng không xung khắc, vì cả hai cùng xảy ra ở kết quả $(6, 6)$.
:::

::: example ex:idp-neither (Không loại nào)
Gieo một con xúc xắc. Các biến cố “chẵn” và “nhiều nhất là 3” không xung khắc, vì cả hai cùng xảy ra ở 2. Chúng cũng không độc lập (@ex:idp-one-die). Nhiều cặp biến cố thuộc loại này.
:::

Vì vậy có ba loại cặp có xác suất dương: xung khắc (và do đó phụ thuộc), độc lập (và do đó không xung khắc), và không thuộc loại nào. Không có loại thứ tư.

## Các biến cố có xác suất 0 hoặc 1

Định lý cần các xác suất dương. Không có chúng, định lý có thể sai.

::: proposition prop:idp-trivial (Biến cố chắc chắn và biến cố không thể)
Một biến cố $Z$ với $P(Z) = 0$ độc lập với mọi biến cố $A$. Một biến cố $S$ với $P(S) = 1$ độc lập với mọi biến cố $A$.
:::

::: proof
Vì $A \cap Z \subseteq Z$, ta có $0 \le P(A \cap Z) \le P(Z) = 0$. Vì vậy $P(A \cap Z) = 0 = P(A) \cdot P(Z)$. Với $S$, phần bù $S^{c}$ có xác suất 0, nên $A$ và $S^{c}$ độc lập. Theo @thm:idp-complement, $A$ và $S$ độc lập.
:::

Vì vậy biến cố không thể $\emptyset$ xung khắc với mọi biến cố và cũng độc lập với mọi biến cố. Hai biến cố có thể vừa xung khắc vừa độc lập chỉ khi một trong hai có xác suất 0.

## “Hoặc” và “và”

Hai tính chất đi cùng hai quy tắc tính toán.

- Với các biến cố xung khắc, công thức cộng cho “hoặc”: $P(A \cup B) = P(A) + P(B)$.
- Với các biến cố độc lập, quy tắc tích cho “và”: $P(A \cap B) = P(A) \cdot P(B)$.

Với các biến cố độc lập, “hoặc” cần quy tắc tổng quát của hợp:
$$ P(A \cup B) = P(A) + P(B) - P(A) \cdot P(B). $$
Một cách khác là dùng phần bù: $A \cup B$ không xảy ra khi và chỉ khi cả $A$ và $B$ đều không xảy ra, nên $P(A \cup B) = 1 - P(A^{c}) \cdot P(B^{c})$, theo @thm:idp-complement.

::: example ex:idp-or (Hai cú sút)
Hai cầu thủ, mỗi người sút một lần vào khung thành, một cách độc lập. Người thứ nhất ghi bàn với xác suất 0.6 và người thứ hai với xác suất 0.5. Xác suất để ít nhất một người ghi bàn là
$$ 1 - 0.4 \cdot 0.5 = 0.8 = 0.6 + 0.5 - 0.3. $$
Tổng $0.6 + 0.5 = 1.1$ lớn hơn 1, điều này cho thấy công thức cộng không áp dụng được ở đây.
:::

::: pitfall pit:idp-exclusive (Cộng khi lẽ ra phải nhân)
Có hai lỗi thường gặp. Lỗi thứ nhất là cộng xác suất của các biến cố độc lập để được “hoặc”. Lỗi thứ hai là nhân xác suất của các biến cố xung khắc để được “và”. Lỗi thứ nhất cho các đáp số quá lớn, đôi khi lớn hơn 1. Lỗi thứ hai cho một đáp số dương trong khi đáp số đúng là 0. Trước khi dùng một quy tắc, hãy hỏi: cả hai biến cố có thể cùng xảy ra không? Một biến cố có thay đổi khả năng của biến cố kia không?
:::

::: check chk:idp-disjoint
1. $P(A) = 0.3$ và $P(B) = 0.4$. Tìm $P(A \cup B)$ nếu $A$ và $B$ xung khắc, và nếu chúng độc lập.
2. Rút một lá bài. “Lá cơ” và “lá bích” có độc lập không?
3. Hai biến cố độc lập với $P(A) = 0.6$ và $P(B) = 0.7$ có thể xung khắc không? Hãy đưa ra một lý do không dùng định lý.
:::
