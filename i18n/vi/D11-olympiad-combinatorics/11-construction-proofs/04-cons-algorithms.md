---
title: Thuật toán chứng minh sự tồn tại
source: content/D11-olympiad-combinatorics/11-construction-proofs/04-cons-algorithms.md
source_hash: "da55077e"
translator: agent
reviewed_by: ""
---

Để chứng tỏ một đối tượng tồn tại, ta có thể mô tả một thủ tục dựng nên nó và chứng minh rằng thủ tục đó hoạt động. Chứng minh có hai phần như mọi thuật toán. Mỗi bước phải được phép, và thủ tục phải kết thúc ở đối tượng ta muốn. Các số lớn không phải là trở ngại: thủ tục chỉ cần tồn tại, và không ai phải chạy nó.

## Sáu hộp đồng xu

::: proposition prop:cons-boxes (IMO 2010, Bài 5)
Ban đầu, trong mỗi hộp trong sáu hộp $B_1, B_2, B_3, B_4, B_5, B_6$ có một đồng xu. Có hai loại thao tác được phép:

- Loại 1: Chọn một hộp khác rỗng $B_j$ với $1 \le j \le 5$. Lấy một đồng xu ra khỏi $B_j$ và thêm hai đồng xu vào $B_{j+1}$.
- Loại 2: Chọn một hộp khác rỗng $B_k$ với $1 \le k \le 4$. Lấy một đồng xu ra khỏi $B_k$ và đổi chỗ nội dung của hai hộp (có thể rỗng) $B_{k+1}$ và $B_{k+2}$.

Xác định xem có tồn tại một dãy hữu hạn các thao tác như vậy dẫn đến việc các hộp $B_1, B_2, B_3, B_4, B_5$ đều rỗng và hộp $B_6$ chứa đúng $2010^{2010^{2010}}$ đồng xu hay không. (Lưu ý rằng $a^{b^c} = a^{(b^c)}$.)

Đây là Bài 5 của kỳ thi Olympic tổ chức tại Astana [@imo2010]. Câu trả lời là có.
:::

Viết $A = 2010^{2010^{2010}}$, và viết một trạng thái là danh sách số đồng xu trong các hộp. Một thao tác loại 1 nhân đôi một đồng xu và chuyển nó sang hộp bên phải. Một thao tác loại 2 tiêu một đồng xu để đổi chỗ hai hộp. Chỉ với các thao tác loại 1, sáu đồng xu cho nhiều nhất $2^5 + 2^4 + \dots + 1 = 63$ đồng xu ở hộp cuối. Chính các phép đổi chỗ làm cho các số tăng lên. Ta dựng thủ tục từ hai bổ đề, mỗi bổ đề nói về vài hộp liên tiếp, và các hộp khác không thay đổi. @fig:cons-boxes cho thấy toàn bộ lộ trình ở bên trái và bổ đề thứ nhất ở bên phải.

::: lemma lem:cons-double (Nhân đôi)
Cho $a \ge 1$ và $k \le 4$. Trạng thái $(a, 0, 0)$ của các hộp $B_k, B_{k+1}, B_{k+2}$ có thể trở thành $(0, 2^a, 0)$.
:::

::: proof
Một thao tác loại 1 trên $B_k$ cho $(a - 1, 2, 0)$. Bây giờ giả sử trạng thái là $(a - j, 2^j, 0)$ với $a - j \ge 1$. Dùng $2^j$ thao tác loại 1 trên $B_{k+1}$ để được $(a - j, 0, 2^{j+1})$. Sau đó một thao tác loại 2 trên $B_k$ đổi chỗ hai hộp cuối và cho $(a - j - 1, 2^{j+1}, 0)$. Sau $a - 1$ vòng như vậy, trạng thái là $(0, 2^a, 0)$.
:::

::: lean lem:cons-double
:::

Cho $P_1 = 2$ và $P_{j+1} = 2^{P_j}$, nên $P_2 = 4$, $P_3 = 16$ và $P_4 = 65536$. Các số $P_j$ là các tháp lũy thừa của 2.

::: lemma lem:cons-tower (Tháp lũy thừa)
Cho $a \ge 1$ và $k \le 3$. Trạng thái $(a, 0, 0, 0)$ của các hộp $B_k, \dots, B_{k+3}$ có thể trở thành $(0, P_a, 0, 0)$.
:::

::: proof
Một thao tác loại 1 trên $B_k$ cho $(a - 1, P_1, 0, 0)$. Giả sử trạng thái là $(a - j, P_j, 0, 0)$ với $a - j \ge 1$. @lem:cons-double trên các hộp $B_{k+1}, B_{k+2}, B_{k+3}$ cho $(a - j, 0, 2^{P_j}, 0)$, tức là $(a - j, 0, P_{j+1}, 0)$. Một thao tác loại 2 trên $B_k$ cho $(a - j - 1, P_{j+1}, 0, 0)$. Sau $a - 1$ vòng như vậy, trạng thái là $(0, P_a, 0, 0)$.
:::

::: figure fig:cons-boxes {fig=d11-cons-boxes}
Trái: lộ trình từ một đồng xu trong mỗi hộp đến $A$ đồng xu trong $B_6$; các hộp thay đổi ở mỗi bước được tô đậm. Năm thao tác đơn lẻ cho $(0, 3, 0, 0, 0, 0)$. Hai lần dùng @lem:cons-tower cho 16 đồng xu trong $B_3$ và sau đó $P_{16}$ đồng xu trong $B_4$. Các thao tác loại 2 trên $B_4$ bỏ bớt đồng xu cho đến khi còn $A/4$, và các thao tác loại 1 nhân đôi chúng hai lần. Phải: @lem:cons-double với $a = 3$, từ $(3, 0, 0)$ đến $(0, 8, 0)$.
:::

::: proof (Chứng minh @prop:cons-boxes)
Bắt đầu bằng một thao tác loại 1 trên $B_5$, rồi các thao tác loại 2 trên $B_4$, $B_3$, $B_2$ và $B_1$:

$$
(1, 1, 1, 1, 1, 1) \to (1, 1, 1, 1, 0, 3) \to (1, 1, 1, 0, 3, 0) \to (1, 1, 0, 3, 0, 0) \to (1, 0, 3, 0, 0, 0) \to (0, 3, 0, 0, 0, 0).
$$

@lem:cons-tower trên $B_2, \dots, B_5$ cho $(0, 0, P_3, 0, 0, 0) = (0, 0, 16, 0, 0, 0)$. @lem:cons-tower trên $B_3, \dots, B_6$ cho $(0, 0, 0, P_{16}, 0, 0)$.

Bây giờ ta so sánh $A$ với $P_{16}$. Vì $2010 < 2^{11}$, ta được $A < 2^{11 \cdot 2010^{2010}}$. Ngoài ra $11 \cdot 2010^{2010} < 2^4 \cdot 2^{11 \cdot 2010} = 2^{22114}$. Vậy $A < 2^{2^{22114}}$. Các số $P_j$ tăng, nên $P_{14} \ge P_4 = 65536 > 22114$, và khi đó $P_{15} = 2^{P_{14}} > 2^{22114}$ và $P_{16} = 2^{P_{15}} > 2^{2^{22114}} > A$.

Số $A$ chia hết cho 4, vì 2010 chẵn và số mũ ít nhất là 2. Một thao tác loại 2 trên $B_4$ lấy một đồng xu khỏi $B_4$ và đổi chỗ hai hộp rỗng $B_5$ và $B_6$. Dùng $P_{16} - A/4$ thao tác như vậy để đạt $(0, 0, 0, A/4, 0, 0)$. Sau đó $A/4$ thao tác loại 1 trên $B_4$ cho $(0, 0, 0, 0, A/2, 0)$, và $A/2$ thao tác loại 1 trên $B_5$ cho $(0, 0, 0, 0, 0, A)$.
:::

Chứng minh là một thuật toán gồm hai phần. Các bổ đề tạo ra nhiều đồng xu hơn ta cần, và phần cuối hạ xuống đúng con số đó. Các đồng xu của hộp đầu tiên điều khiển các vòng của một bổ đề, giống như bộ đếm của một vòng lặp. @exr:cons-boxes-finite chứng tỏ rằng mọi dãy thao tác đều phải dừng, nên các số lớn đến từ thứ tự của các thao tác chứ không phải từ một quá trình chạy mãi.

## Những lá bài của nhà ảo thuật

Bài toán tiếp theo yêu cầu đếm. Để đếm các đối tượng tốt, ta phải tìm ra tất cả chúng, và việc tìm kiếm là một thủ tục: một lựa chọn buộc lựa chọn tiếp theo, cho đến khi toàn bộ đối tượng được xác định.

::: proposition prop:cons-magician (IMO 2000, Bài 4)
Các lá bài đánh số từ 1 đến 100 được đặt vào ba hộp, mỗi hộp nhận ít nhất một lá. Sau đó hai trong ba hộp được chọn, từ mỗi hộp lấy ra một lá bài, và tổng của chúng được công bố. Có bao nhiêu cách đặt các lá bài sao cho tổng này luôn cho biết hộp nào không được chọn?

Đây là Bài 4 của kỳ thi Olympic tổ chức tại Taejon [@imo2000], theo cách diễn đạt của chúng ta. Câu trả lời là 12.
:::

Viết $X + Y$ cho tập các tổng $x + y$ với $x$ thuộc $X$ và $y$ thuộc $Y$. Một cách đặt vào các hộp $X$, $Y$, $Z$ là tốt đúng khi ba tập $X + Y$, $Y + Z$ và $X + Z$ đôi một không có phần tử chung. Khi đó mỗi tổng chỉ ra cặp hộp của nó, và do đó chỉ ra hộp thứ ba. Ta gọi hai lá bài liên tiếp $t$ và $t + 1$ là một chỗ chuyển khi chúng nằm ở hai hộp khác nhau. @fig:cons-magician cho thấy hai loại cách đặt tốt mà chứng minh tìm ra.

::: figure fig:cons-magician {fig=d11-cons-magician}
Trái: các lá bài từ 1 đến 15 được đặt theo số dư modulo 3, với ba loại chấm cho ba hộp. Phải: cách đặt $\{1\}$, $B = \{2, \dots, 99\}$, $\{100\}$. Các tổng từ ba cặp hộp lấp đầy ba đoạn không giao nhau của trục số: từ 3 đến 100, rồi 101, rồi từ 102 đến 199.
:::

::: lemma lem:cons-change (Một chỗ chuyển ép các lá bài lân cận)
Cho một cách đặt tốt, cho $n$ thuộc $X$ và $n + 1$ thuộc $Y$, và cho $Z$ là hộp thứ ba. Khi đó với mỗi $z$ thuộc $Z$ với $2 \le z \le 99$, lá bài $z - 1$ thuộc $Y$ và lá bài $z + 1$ thuộc $X$.
:::

::: proof
Tổng $n + z$ nằm trong $X + Z$, và $n + z = (n + 1) + (z - 1)$. Nếu $z - 1$ thuộc $X$, tổng này cũng nằm trong $Y + X$. Nếu $z - 1$ thuộc $Z$, nó cũng nằm trong $Y + Z$. Cả hai đều không thể xảy ra, nên $z - 1$ thuộc $Y$. Tương tự, $(n + 1) + z$ nằm trong $Y + Z$, và nó bằng $n + (z + 1)$. Nếu $z + 1$ thuộc $Y$, tổng này nằm trong $X + Y$, và nếu $z + 1$ thuộc $Z$, nó nằm trong $X + Z$. Vậy $z + 1$ thuộc $X$.
:::

::: proof (Chứng minh @prop:cons-magician)
*Hai họ cách đặt tốt.* Đặt mỗi lá bài vào hộp ứng với số dư modulo 3 của nó. Hai lá bài từ các hộp của số dư 1 và 2 có tổng là bội của 3. Các cặp số dư 0 và 1, và 0 và 2, cho các tổng có số dư 1 và 2. Vậy số dư của tổng chỉ ra cặp hộp. Ba số dư có thể được gán cho ba hộp theo $3! = 6$ cách. Tiếp theo, đặt lá bài 1 vào một hộp, các lá bài từ 2 đến 99 vào hộp thứ hai, và lá bài 100 vào hộp thứ ba. Các tổng là từ 3 đến 100, rồi 101, rồi từ 102 đến 199, như trong @fig:cons-magician, nên cách đặt là tốt. Điều này cho thêm 6 cách đặt, khác với 6 cách đầu.

*Không có cách nào khác.* Lấy một cách đặt tốt. Các hộp không rỗng, nên có một chỗ chuyển. Có hai trường hợp.

Trường hợp 1: có một chỗ chuyển $n, n + 1$ mà hộp thứ ba của nó có một lá bài $z$ với $2 \le z \le 99$. Đặt tên các hộp sao cho $n$ thuộc $X$, $n + 1$ thuộc $Y$ và $z$ thuộc $Z$. Theo @lem:cons-change, $z - 1$ thuộc $Y$ và $z + 1$ thuộc $X$. Vậy các lá bài $z - 1, z$ là một chỗ chuyển từ $Y$ sang $Z$, và lá bài $z + 1$ của $X$ nằm trong khoảng từ 2 đến 99. Ngoài ra các lá bài $z, z + 1$ là một chỗ chuyển từ $Z$ sang $X$, và lá bài $z - 1$ của $Y$ nằm trong khoảng đó. Ta áp dụng bổ đề cho cả ba chỗ chuyển, $X$ sang $Y$, $Y$ sang $Z$ và $Z$ sang $X$. Điều này cho một quy tắc với mỗi lá bài $t$ với $2 \le t \le 99$: hộp của $t + 1$ đứng sau hộp của $t$ trong chu trình $X \to Y \to Z \to X$, và hộp của $t - 1$ đứng trước nó. Phần đầu của quy tắc với $t = 2, \dots, 99$ xác định các hộp của $3, \dots, 100$ từ hộp của 2. Phần thứ hai với $t = 2$ xác định hộp của 1. Vậy các hộp của $1, 2, \dots, 100$ đi theo chu trình, và cách đặt là một trong sáu cách theo số dư.

Trường hợp 2: với mọi chỗ chuyển, hộp thứ ba không chứa lá bài nào từ 2 đến 99. Giả sử có hai lá bài từ 2 đến 99 nằm ở hai hộp khác nhau. Khi đó có một chỗ chuyển $t, t + 1$ với $2 \le t < t + 1 \le 99$, chẳng hạn từ $X$ sang $Y$, và hộp thứ ba $Z$ là tập con của $\{1, 100\}$. Nếu 1 thuộc $Z$, các lá bài 1 và 2 tạo thành một chỗ chuyển, và hộp thứ ba của nó chứa $t$ hoặc $t + 1$, một lá bài từ 2 đến 99. Nếu 100 thuộc $Z$, các lá bài 99 và 100 tạo thành một chỗ chuyển với cùng vấn đề. Cả hai đều mâu thuẫn với Trường hợp 2. Vậy các lá bài từ 2 đến 99 nằm trong cùng một hộp. Hai hộp còn lại không rỗng và chỉ dùng các lá bài 1 và 100, nên một hộp chứa 1 và hộp kia chứa 100. Đây là một trong sáu cách đặt của họ thứ hai.
:::

Script vẽ hình cũng đếm các cách đặt tốt của các lá bài từ 1 đến $n$ bằng cách thử tất cả, và tìm được 12 với mỗi $n$ từ 4 đến 10. Với $n = 3$ hai họ trùng nhau và có 6 cách.

::: check chk:cons-algorithms
1. Chỉ với các thao tác loại 1, vì sao $B_6$ không bao giờ chứa quá 63 đồng xu?
2. Theo dõi @lem:cons-double với $a = 2$, và liệt kê các trạng thái.
3. Trong cách đặt theo số dư, tổng 100 chỉ ra cặp hộp nào?
4. Trong Trường hợp 1 của chứng minh @prop:cons-magician, vì sao các hộp của $z - 1$, $z$ và $z + 1$ đều khác nhau?
:::
