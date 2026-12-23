---
title: "Những gì 16 tập biết"
source: content/F9-forcing/01-models-absoluteness/01-absm-opening.md
source_hash: "17665d61"
translator: agent
reviewed_by: ""
---

Hãy tưởng tượng rằng 16 phần tử của $V_4$ là toàn bộ thế giới. Một người sống ở đó biết quan hệ $\in$ giữa chúng và không biết gì khác. Người này tin những tiên đề nào của lý thuyết tập hợp?

## Một thế giới có 16 tập

Nhắc lại các tầng: $V_0 = \emptyset$ và $V_{n+1} = \mathcal{P}(V_n)$ (@def:cum-stage). Chúng có 0, 1, 2, 4 và 16 phần tử với $n = 0, 1, 2, 3, 4$. Các phần tử của $V_3$ là
$$ 0 = \emptyset, \quad 1 = \{0\}, \quad \{1\}, \quad 2 = \{0, 1\} , $$
và các phần tử của $V_4$ là 16 tập con của $V_3$, tức là các chấm của @fig:absm-opening.

*Tiên đề ngoại diên đúng trong $V_4$.* Giả sử hai trong số 16 tập có cùng các phần tử trong $V_4$. Mỗi phần tử của một phần tử của $V_4$ cũng thuộc $V_4$. Vậy hai tập đó có cùng các phần tử, và chúng bằng nhau.

*Tiên đề chính quy đúng trong $V_4$.* Mỗi tập khác rỗng trong số 16 tập có một phần tử rời với nó.

*Tiên đề cặp sai trong $V_4$.* Với hai tập bất kỳ $a$ và $b$, tiên đề này đòi hỏi một tập $c$ sao cho $a \in c$ và $b \in c$. Ta hãy đếm. Có $16 \cdot 15 / 2 = 120$ cặp $\{a, b\}$ với $a \ne b$, và 16 tập $\{a, a\} = \{a\}$. Tổng cộng là 136 tập. Những tập nào trong số đó là phần tử của $V_4$? Tập $\{a, b\}$ là một phần tử của $V_4$ khi và chỉ khi $a$ và $b$ thuộc $V_3$. Vì $V_3$ có 4 phần tử, có $6 + 4 = 10$ tập như vậy. Còn lại 126 cặp nằm ngoài. Một người trong $V_4$ thấy các tập $V_3$ và $\{V_2\}$ mà không tìm được tập nào chứa cả hai.

Vậy tiên đề cặp đúng trong $\mathbf{V}$ và sai trong $V_4$. Câu thì vẫn là câu đó, nhưng “có một tập $c$” bây giờ nghĩa là “có một tập $c$ trong số 16 tập”.

::: check chk:absm-opening
1. Có bao nhiêu cặp $\{a, b\}$ với $a, b \in V_3$ là phần tử của $V_3$? Đếm cả các cặp với $a = b$.
2. Câu “có một tập có đúng ba phần tử” có đúng trong $V_3$ không? Câu đó có đúng trong $V_4$ không?
3. Tìm hai phần tử khác nhau của $\{0, 1, 2, \{0, 2\}\}$ có cùng các phần tử trong tập $\{0, 1, \{0, 2\}\}$.
:::

## Câu hỏi lớn

Chỉ 16 tập thì quá ít cho toán học. Bây giờ hãy lấy một tập $M$ đếm được và bắc cầu, trong đó nhiều tiên đề của ZFC đúng. Mục 1.7 chứng minh rằng với mỗi danh sách hữu hạn các tiên đề, có một tập như vậy. Một người sống trong $M$ làm đại số và giải tích ở đó, và chứng minh định lý Cantor: đường thẳng thực không đếm được.

Nhưng $M$ đếm được. Vậy nhìn từ bên ngoài, ta có thể viết các số thực của nó thành một danh sách $r_0, r_1, r_2, \dots$ Người trong $M$ khẳng định rằng không có danh sách nào như vậy. Cả hai bên đều đúng. Người đó muốn nói rằng không danh sách nào như vậy là phần tử của $M$. Và danh sách của ta không thuộc $M$.

Còn điều gì khác mà $M$ không biết? Có ít nhất một số thực không có trong $M$, vì ta có thể áp dụng phép đường chéo của Cantor cho danh sách của ta. Tập mà $M$ gọi là “tập mọi tập con của $\omega$” không phải là tập thật, và số thứ tự mà $M$ gọi là $\omega_1$ thì đếm được. Nhưng không phải điều gì $M$ cũng sai. Tập này có số $\omega$ đúng, có tổng đúng của hai số thứ tự, và trả lời đúng câu hỏi một quan hệ đã cho có phải là thứ tự tốt không.

Chương này tìm ranh giới giữa hai loại khái niệm đó. Trong Chương 4 đến 6, ta thêm một số thực mới vào một tập $M$ như vậy và được một mô hình lớn hơn $M[G]$.
