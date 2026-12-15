---
title: Một nghiệm, vô nghiệm, hay vô số nghiệm
source: content/S14-linear-functions/06-two-conditions/03-tcs-how-many.md
source_hash: "92ed5bab"
translator: agent
reviewed_by: ""
---

Tuan có 20 và mỗi tuần để dành thêm 5. Lan có 12 và mỗi tuần cũng để dành thêm 5. Sau $x$ tuần, Tuan có $y = 5x + 20$ và Lan có $y = 5x + 12$. Khi nào hai bạn có số tiền bằng nhau? Không bao giờ: Tuan luôn hơn 8. Hệ $y = 5x + 20$, $y = 5x + 12$ vô nghiệm, và hai đường thẳng của nó song song. Trong mục này, ta chứng minh rằng một hệ hai phương trình bậc nhất có đúng một nghiệm, vô nghiệm, hoặc có vô số nghiệm, và ta phân biệt ba trường hợp đó từ các phương trình.

## Ba trường hợp

@fig:tcs-three-cases cho thấy ba cách hai đường thẳng trong một mặt phẳng có thể nằm. Chúng có thể cắt nhau tại một điểm. Chúng có thể song song, không có điểm chung nào. Hoặc hai phương trình có thể cho cùng một đường thẳng, và khi đó mọi điểm của đường thẳng đều là điểm chung.

::: figure fig:tcs-three-cases {fig=s14-tcs-three-cases width=0.95}
Ba hệ. Bên trái: $y = x + 1$ và $y = -x + 3$ cắt nhau tại $(1, 2)$, một nghiệm. Ở giữa: $y = \tfrac{1}{2}x + 2$ và $y = \tfrac{1}{2}x - 1$ song song, vô nghiệm. Bên phải: $x + 2y = 2$ và $2x + 4y = 4$ cho cùng một đường thẳng, vô số nghiệm.
:::

::: theorem thm:tcs-how-many (Số nghiệm)
Xét hệ $y = m_1 x + b_1$, $y = m_2 x + b_2$.

1. Nếu $m_1 \neq m_2$, hệ có đúng một nghiệm. Tọa độ thứ nhất của nó là $x = \frac{b_2 - b_1}{m_1 - m_2}$.
2. Nếu $m_1 = m_2$ và $b_1 \neq b_2$, hệ vô nghiệm.
3. Nếu $m_1 = m_2$ và $b_1 = b_2$, mọi điểm của đường thẳng $y = m_1 x + b_1$ đều là nghiệm, nên hệ có vô số nghiệm.
:::

::: proof
Một cặp $(x, y)$ là nghiệm khi và chỉ khi $y = m_1 x + b_1$ và $m_1 x + b_1 = m_2 x + b_2$. Điều kiện thứ hai là
$$(m_1 - m_2)x = b_2 - b_1.$$

Trường hợp 1. Nếu $m_1 \neq m_2$, phương trình này có đúng một nghiệm, $x = \frac{b_2 - b_1}{m_1 - m_2}$. Khi đó điều kiện thứ nhất cho đúng một giá trị $y$. Vậy hệ có đúng một nghiệm.

Trường hợp 2. Nếu $m_1 = m_2$ và $b_1 \neq b_2$, phương trình trở thành $0 \times x = b_2 - b_1$. Vế trái bằng 0 với mọi $x$, còn vế phải khác 0. Vậy không có $x$ nào thỏa mãn, và hệ vô nghiệm.

Trường hợp 3. Nếu $m_1 = m_2$ và $b_1 = b_2$, hai phương trình như nhau, và phương trình trở thành $0 \times x = 0$, đúng với mọi $x$. Mỗi số $x$ cho nghiệm $(x, m_1 x + b_1)$, và các số $x$ khác nhau cho các cặp khác nhau. Vậy có vô số nghiệm.
:::

Các đường thẳng đứng cũng phù hợp với bức tranh này. Một đường thẳng đứng $x = k$ và một đường thẳng $y = mx + b$ gặp nhau tại đúng một điểm, $(k, mk + b)$. Hai đường thẳng đứng $x = k_1$ và $x = k_2$ không có điểm chung khi $k_1 \neq k_2$, và chúng là cùng một đường thẳng khi $k_1 = k_2$.

## Không bao giờ có đúng hai nghiệm

Định lý không để chỗ cho một hệ hai phương trình bậc nhất có đúng hai nghiệm, hay đúng ba nghiệm. Ta cũng có thể thấy trực tiếp điều này từ Chương 4.

::: proposition prop:tcs-two-solutions (Hai nghiệm kéo theo vô số nghiệm)
Giả sử một hệ hai phương trình bậc nhất với $x$ và $y$ có hai nghiệm khác nhau. Khi đó cả hai phương trình có cùng một đường thẳng làm đồ thị, và hệ có vô số nghiệm.
:::

::: proof
Cho $A$ và $B$ là hai nghiệm khác nhau, coi như các điểm. Theo @prop:tcs-meet, cả hai điểm đều nằm trên đường thẳng thứ nhất và trên đường thẳng thứ hai. Theo Chương 4, qua hai điểm khác nhau có đúng một đường thẳng. Vậy hai đường thẳng là cùng một đường thẳng. Lại theo @prop:tcs-meet, mọi điểm của đường thẳng này đều là nghiệm, và một đường thẳng có vô số điểm.
:::

Trong S15, một đường thẳng gặp một parabol, và hệ đó có thể có đúng hai nghiệm. Mệnh đề nói rằng điều này không bao giờ xảy ra với hai đường thẳng.

## Đếm số nghiệm

Để đếm số nghiệm của một hệ, hãy viết cả hai phương trình ở dạng hệ số góc và tung độ gốc, rồi so sánh các hệ số góc và các tung độ gốc.

::: example ex:tcs-count (Có bao nhiêu nghiệm?)
Đếm số nghiệm của hệ gồm $2x + y = 3$ với mỗi phương trình $4x + 2y = 6$, $4x + 2y = 10$ và $x - y = 3$.

Bước 1. Viết $2x + y = 3$ thành $y = -2x + 3$.

Bước 2. Phương trình $4x + 2y = 6$ cho $2y = -4x + 6$, nên $y = -2x + 3$. Hệ số góc và tung độ gốc như nhau, nên hệ có vô số nghiệm, mỗi nghiệm ứng với một điểm của đường thẳng.

Bước 3. Phương trình $4x + 2y = 10$ cho $y = -2x + 5$. Hệ số góc như nhau, $-2$, nhưng các tung độ gốc 3 và 5 khác nhau. Hai đường thẳng song song, và hệ vô nghiệm.

Bước 4. Phương trình $x - y = 3$ cho $y = x - 3$. Các hệ số góc $-2$ và 1 khác nhau, nên hệ có đúng một nghiệm. Từ $-2x + 3 = x - 3$, ta được $3x = 6$, nên $x = 2$ và $y = -1$. Kiểm tra: $2 \times 2 + (-1) = 3$ và $2 - (-1) = 3$.
:::

Ở Bước 2, phương trình $4x + 2y = 6$ là $2x + y = 3$ với hai vế được nhân đôi. Một phương trình thứ hai như vậy cho cùng một đường thẳng, và nó không nói điều gì mới. Ở Bước 3, các vế trái được nhân đôi nhưng các vế phải thì không, nên hai dữ kiện mâu thuẫn nhau.

::: example ex:tcs-not-none (Một phản ví dụ: không phải cặp quy tắc nào cũng mâu thuẫn)
Các phương trình $y = 2x + 1$ và $y = 2x + 1$ có cùng hệ số góc, nhưng hệ này không thuộc trường hợp vô nghiệm. Các tung độ gốc của nó cũng bằng nhau, nên hai phương trình cho một đường thẳng, và mọi điểm của nó đều là nghiệm. Các hệ số góc bằng nhau chỉ cho ta biết rằng hai đường thẳng không cắt nhau tại một điểm.
:::

::: pitfall pit:tcs-same-slope (Cùng hệ số góc, nên vô nghiệm?)
Mai thấy hệ số góc $-\tfrac{1}{2}$ trong cả hai phương trình của hệ $x + 2y = 2$, $2x + 4y = 4$, và bạn ấy viết “vô nghiệm”. Nhưng cả hai phương trình đều cho $y = -\tfrac{1}{2}x + 1$, với cùng tung độ gốc. Hệ có vô số nghiệm. Sau khi thấy các hệ số góc bằng nhau, hãy luôn so sánh các tung độ gốc.
:::

::: check chk:tcs-how-many
1. Hệ $y = 3x + 1$, $y = 3x - 2$ có bao nhiêu nghiệm?
2. Hệ $x - 2y = 4$, $-2x + 4y = -8$ có bao nhiêu nghiệm?
3. Hệ $y = 4x$, $y = -x + 5$ có bao nhiêu nghiệm? Hãy tìm chúng.
4. Với số $b$ nào thì hệ $y = 2x + b$, $6x - 3y = 9$ có vô số nghiệm? Với các giá trị khác của $b$, hệ có bao nhiêu nghiệm?
:::
