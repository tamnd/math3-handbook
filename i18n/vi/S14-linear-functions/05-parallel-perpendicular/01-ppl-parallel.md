---
title: Các đường thẳng song song có hệ số góc bằng nhau
source: content/S14-linear-functions/05-parallel-perpendicular/01-ppl-parallel.md
source_hash: "4f5baba2"
translator: agent
reviewed_by: ""
---

Hai thanh ray của một đường sắt phải luôn cách nhau một khoảng như nhau, nên chúng không bao giờ gặp nhau. Trên một lưới ô vuông, hai thanh ray có thể là các đường thẳng $y = \tfrac{1}{2}x + 3$ và $y = \tfrac{1}{2}x - 1$. Trong Chương 3, ta đã chứng minh rằng hai đường thẳng có cùng hệ số góc và khác tung độ gốc thì không bao giờ gặp nhau. Ở đây ta chứng minh cả điều ngược lại: hai đường thẳng không bao giờ gặp nhau thì có cùng hệ số góc. Vậy với các đường thẳng không thẳng đứng, “song song” và “có hệ số góc bằng nhau” nói cùng một điều.

## Các đường thẳng song song

Nhắc lại từ S12 rằng hai đường thẳng trong một mặt phẳng song song khi chúng không bao giờ gặp nhau. Trong cuốn sách này, một đường thẳng không song song với chính nó: ta chỉ nói về các đường thẳng song song khi có hai đường thẳng khác nhau. @fig:ppl-parallel cho thấy bốn đường thẳng song song có hệ số góc $\tfrac{1}{2}$.

::: figure fig:ppl-parallel {fig=s14-ppl-parallel width=0.6}
Các đường thẳng $y = \tfrac{1}{2}x + b$ với $b = -3$, $-1$, 1 và 3. Chúng có cùng hệ số góc $\tfrac{1}{2}$, và chúng không bao giờ gặp nhau. Mỗi đường thẳng là đường thẳng $y = \tfrac{1}{2}x - 3$ được dời lên.
:::

::: theorem thm:ppl-parallel (Đường thẳng song song và hệ số góc)
Cho $L_1$ là đường thẳng $y = m_1 x + b_1$ và $L_2$ là đường thẳng $y = m_2 x + b_2$, và giả sử chúng là hai đường thẳng khác nhau. Khi đó $L_1$ và $L_2$ song song khi và chỉ khi $m_1 = m_2$.
:::

::: proof
Một điểm $(x, y)$ nằm trên cả hai đường thẳng khi và chỉ khi $y = m_1 x + b_1$ và $y = m_2 x + b_2$. Vậy hai đường thẳng gặp nhau tại một điểm có tọa độ thứ nhất $x$ khi và chỉ khi
$$m_1 x + b_1 = m_2 x + b_2, \quad \text{tức là} \quad (m_1 - m_2)x = b_2 - b_1.$$

Giả sử $m_1 \neq m_2$. Khi đó $x = \frac{b_2 - b_1}{m_1 - m_2}$ là nghiệm của phương trình này. Đặt $y = m_1 x + b_1$. Điểm $(x, y)$ nằm trên $L_1$, và nó nằm trên $L_2$ vì $m_2 x + b_2 = m_1 x + b_1 = y$. Vậy hai đường thẳng gặp nhau, và chúng không song song.

Giả sử $m_1 = m_2$. Hai đường thẳng khác nhau, nên theo định lý về phương trình của đường thẳng ở Chương 3, $b_1 \neq b_2$. Phương trình trở thành $0 \times x = b_2 - b_1$. Vế trái của nó bằng 0 với mọi $x$, còn vế phải khác 0. Vậy nó vô nghiệm, và hai đường thẳng không bao giờ gặp nhau. Chúng song song.

Vậy hai đường thẳng song song khi $m_1 = m_2$, và gặp nhau khi $m_1 \neq m_2$.
:::

Phép chứng minh cho ta nhiều hơn định lý. Khi các hệ số góc khác nhau, nó tìm ra điểm mà hai đường thẳng gặp nhau. Với $y = 2x + 1$ và $y = -x + 7$, ta được $2x + 1 = -x + 7$, nên $3x = 6$, $x = 2$ và $y = 5$. Hai đường thẳng gặp nhau tại $(2, 5)$. Các Chương 6 đến 8 nghiên cứu sâu hơn về những điểm gặp nhau như vậy.

## Các đường thẳng đứng

Định lý không nói gì về các đường thẳng đứng, vì chúng không có hệ số góc. Hai đường thẳng đứng khác nhau $x = k_1$ và $x = k_2$, với $k_1 \neq k_2$, không bao giờ gặp nhau: một điểm nằm trên cả hai sẽ có tọa độ thứ nhất vừa là $k_1$ vừa là $k_2$. Vậy hai đường thẳng đứng khác nhau bất kỳ thì song song. Một đường thẳng đứng $x = k$ và một đường thẳng $y = mx + b$ luôn gặp nhau, tại điểm $(k, mk + b)$. Vậy một đường thẳng đứng không bao giờ song song với một đường thẳng có hệ số góc.

Ta có thể gộp mọi trường hợp vào một câu. Hai đường thẳng khác nhau song song khi và chỉ khi cả hai đều thẳng đứng, hoặc cả hai đều có hệ số góc và các hệ số góc bằng nhau.

## Kiểm tra hai đường thẳng song song

::: example ex:ppl-test (Hai đường thẳng có song song không?)
Hãy quyết định xem các đường thẳng $2x + 3y = 6$ và $4x + 6y = 5$ có song song không.

Bước 1. Giải mỗi phương trình theo $y$. Phương trình thứ nhất cho $3y = -2x + 6$, nên $y = -\tfrac{2}{3}x + 2$. Phương trình thứ hai cho $6y = -4x + 5$, nên $y = -\tfrac{2}{3}x + \tfrac{5}{6}$.

Bước 2. So sánh các hệ số góc. Cả hai đều là $-\tfrac{2}{3}$.

Bước 3. So sánh các tung độ gốc. Chúng là 2 và $\tfrac{5}{6}$, nên hai đường thẳng khác nhau.

Bước 4. Theo @thm:ppl-parallel, hai đường thẳng song song.
:::

Bước 3 rất quan trọng. Các phương trình $2x + 3y = 6$ và $4x + 6y = 12$ cũng cho cùng một hệ số góc, nhưng phương trình thứ hai là phương trình thứ nhất với hai vế được nhân đôi. Chúng có cùng tung độ gốc 2, và chúng mô tả một đường thẳng, không phải hai đường thẳng song song.

::: example ex:ppl-not-parallel (Một phản ví dụ)
Các đường thẳng $y = 3x + 1$ và $y = -3x + 1$ trông giống nhau: cùng độ dốc, và cùng tung độ gốc. Nhưng các hệ số góc của chúng là 3 và $-3$, khác nhau. Vậy chúng không song song. Chúng gặp nhau tại $(0, 1)$, nơi một đường thẳng đi lên về bên phải và đường thẳng kia đi xuống. Cùng độ dốc là chưa đủ: các hệ số góc phải bằng nhau, kể cả dấu.
:::

## Đường thẳng song song qua một điểm

Qua một điểm nằm ngoài một đường thẳng có đúng một đường thẳng song song với đường thẳng đó, như S12 đã nói. Với hệ số góc, ta có thể chứng minh lại điều này và viết phương trình của đường thẳng song song.

::: proposition prop:ppl-parallel-through (Đường thẳng song song qua một điểm)
Cho $L$ là đường thẳng $y = mx + b$, và cho $P = (x_1, y_1)$ là một điểm không nằm trên $L$. Đường thẳng qua $P$ song song với $L$ là
$$y - y_1 = m(x - x_1).$$
:::

::: proof
Đường thẳng $K$ có phương trình này đi qua $P$ và có hệ số góc $m$, theo dạng điểm và hệ số góc của Chương 4. Nó không phải là $L$, vì $P$ nằm trên $K$ nhưng không nằm trên $L$. Vậy $K$ và $L$ là hai đường thẳng khác nhau có cùng hệ số góc, và chúng song song theo @thm:ppl-parallel. Một đường thẳng khác bất kỳ qua $P$ song song với $L$ thì hoặc thẳng đứng, và khi đó nó gặp $L$, hoặc có hệ số góc. Hệ số góc của nó phải là $m$, theo @thm:ppl-parallel. Vậy nó là đường thẳng qua $P$ với hệ số góc $m$, tức là $K$.
:::

::: example ex:ppl-through (Viết phương trình đường thẳng song song)
Viết phương trình của đường thẳng qua $(4, -1)$ song song với $y = -\tfrac{3}{4}x + 5$.

Bước 1. Đường thẳng đã cho có hệ số góc $-\tfrac{3}{4}$, nên đường thẳng mới cũng có hệ số góc $-\tfrac{3}{4}$.

Bước 2. Dạng điểm và hệ số góc: $y - (-1) = -\tfrac{3}{4}(x - 4)$, tức là $y + 1 = -\tfrac{3}{4}x + 3$.

Bước 3. Giải theo $y$: $y = -\tfrac{3}{4}x + 2$.

Bước 4. Kiểm tra điểm: $(-\tfrac{3}{4}) \times 4 + 2 = -3 + 2 = -1$. Và tung độ gốc 2 khác 5, nên hai đường thẳng khác nhau.
:::

::: pitfall pit:ppl-same-b (Cùng tung độ gốc, không song song)
Tuan nghĩ rằng $y = 2x + 4$ và $y = 5x + 4$ song song vì “cả hai đều có số 4”. Nhưng số 4 là tung độ gốc: cả hai đường thẳng đều đi qua $(0, 4)$, nên chúng gặp nhau ở đó. Các đường thẳng có cùng tung độ gốc và khác hệ số góc luôn gặp nhau trên trục thẳng đứng. Để biết hai đường thẳng có song song không, hãy nhìn các số đứng trước $x$, không phải các số được cộng vào ở cuối.
:::

::: check chk:ppl-parallel
1. Những đường thẳng nào sau đây song song với $y = 4x - 3$: $y = 4x + 7$, $y = -4x - 3$, $y = 3 + 4x$, $8x - 2y = 1$?
2. Các đường thẳng $x - 2y = 4$ và $3x - 6y = 12$ có song song không? Giải thích.
3. Viết phương trình của đường thẳng qua $(-2, 5)$ song song với $y = 3x - 1$.
4. Viết phương trình của đường thẳng qua $(6, 2)$ song song với trục thẳng đứng, và của đường thẳng qua $(6, 2)$ song song với trục nằm ngang.
:::
