---
title: "Một bộ bài"
source: content/G25-incidence-geometry-and-buildings/01-projective-plane-axioms/01-plax-opening.md
source_hash: "4dd72816"
translator: agent
reviewed_by: ""
---

Một bộ bài gồm các lá bài với $k$ hình khác nhau trên mỗi lá, với một $k \ge 2$ nào đó. Bộ bài tuân theo hai quy tắc. Hai lá bất kỳ có chung đúng một hình, và không hình nào có trên mọi lá. Có quy tắc thứ hai là vì một bộ bài trong đó mặt trời có trên mỗi lá, còn mọi hình khác chỉ xuất hiện một lần, thì không vui. Một bộ bài như thế có thể có bao nhiêu lá cũng được.

Với quy tắc thứ hai, số lá bài bị chặn. Để thấy vì sao, hãy lấy một hình $x$ có trên một lá nào đó, và lấy một lá $c$ không có $x$. Mỗi lá có $x$ có chung một hình với $c$. Hai lá có $x$ chỉ có chung $x$, nên chúng có chung với $c$ những hình khác nhau. Lá $c$ có $k$ hình, nên có nhiều nhất $k$ lá có $x$.

::: proposition prop:plax-deck (Có bao nhiêu lá bài) {lean="none: this library has not stated it yet"}
Cho $k \ge 2$. Cho một bộ bài có ít nhất một lá, với $k$ hình khác nhau trên mỗi lá, sao cho hai lá bất kỳ có chung đúng một hình và không hình nào có trên mọi lá.

1. Mỗi hình có trên nhiều nhất $k$ lá, và bộ bài có nhiều nhất $k^2 - k + 1$ lá.
2. Giả sử bộ bài có đúng $k^2 - k + 1$ lá. Khi đó có $k^2 - k + 1$ hình khác nhau xuất hiện, mỗi hình có trên đúng $k$ lá, và hai hình bất kỳ cùng có mặt trên đúng một lá. Nếu ngoài ra $k \ge 3$, thì các hình làm điểm và các lá bài làm đường thẳng tạo thành một mặt phẳng xạ ảnh cấp $k - 1$.
:::

::: proof
*Phần 1.* Khẳng định đầu tiên đã được chỉ ra trước mệnh đề. Cố định một lá $c$. Mỗi lá khác có chung đúng một hình với $c$. Mỗi hình trong $k$ hình của $c$ có trên nhiều nhất $k - 1$ lá khác. Vậy có nhiều nhất $k(k - 1)$ lá khác.

*Phần 2.* Bây giờ phần 1 đúng với dấu bằng cho mỗi lá $c$. Vậy mỗi hình trên $c$ có trên đúng $k$ lá, và $c$ là một lá bất kỳ. Cho $v$ là số hình và $b$ là số lá bài. Số cặp gồm một hình và một lá có hình đó là $v k$ và cũng là $b k$. Vậy $v = b = k^2 - k + 1$.

Lấy một hình $x$. $k$ lá có $x$ mang $k(k - 1)$ hình khác. Các hình này đều khác nhau, vì hai lá trong số đó chỉ có chung $x$. Số các hình này là $v - 1$, nên mỗi hình $y \ne x$ cùng có mặt với $x$ trên đúng một lá.

Cho $k \ge 3$. Ta kiểm tra các tiên đề của @def:rpp-projective-plane. Đoạn vừa rồi là P1, và quy tắc của bộ bài là P2. Với P3, lấy hai lá $c$ và $d$ và hình chung $x$ của chúng. Lấy thêm hai hình $a, a'$ trên $c$ và hai hình $b, b'$ trên $d$. Ba hình trong số các hình $a, a', b, b'$ luôn chứa $a, a'$ hoặc $b, b'$. Lá duy nhất có $a$ và $a'$ là $c$, và $c$ không có $b$ cũng không có $b'$. Lá duy nhất có $b$ và $b'$ là $d$, và $d$ không có $a$ cũng không có $a'$. Vậy không lá nào có ba trong bốn hình đó. Một đường thẳng có $k$ điểm, nên cấp là $k - 1$.
:::

Điều ngược lại cũng đúng. Cho $\Pi$ là một mặt phẳng xạ ảnh cấp $n$. Theo @thm:rpp-counts, các đường thẳng của nó là $n^2 + n + 1$ lá bài với $n + 1$ hình trên mỗi lá. Hai lá bất kỳ có chung đúng một hình, và mỗi hình chỉ có trên $n + 1$ lá. Vậy với $k = n + 1$, đây là một bộ bài có $k^2 - k + 1$ lá. Với $k \ge 3$, một bộ bài đầy đủ với $k$ hình trên mỗi lá và một mặt phẳng xạ ảnh cấp $k - 1$ là cùng một thứ.

::: example ex:plax-small-decks (Các bộ bài nhỏ)
Với $k = 2$, cận là $3$, và các lá $\{0, 1\}$, $\{1, 2\}$, $\{0, 2\}$ đạt cận đó. Chúng tạo thành một tam giác: ba điểm, và ba đường thẳng nối hai trong số chúng. Đây không phải là một mặt phẳng xạ ảnh, vì nó không có bốn điểm.

Với $k = 3$, cận là $7$. Lấy các hình $0, 1, \dots, 6$ là các lớp dư modulo $7$, và các lá bài
$$ L_i = \{ i, \ i + 1, \ i + 3 \} \pmod 7, \qquad i = 0, 1, \dots, 6 . $$ {#eq:plax-fano-lines}
Các hiệu của hai phần tử khác nhau của $\{0, 1, 3\}$ là $1 - 0 = 1$, $3 - 1 = 2$, $3 - 0 = 3$ và các số đối $6, 5, 4$ của chúng. Vậy mỗi lớp dư $d \ne 0$ là một hiệu như vậy theo đúng một cách. Lá $L_i$ chứa $x$ và $y$ khi $x - i$ và $y - i$ đều thuộc $\{0, 1, 3\}$. Hiệu của chúng là $x - y$, nên có đúng một $i$ như vậy với $x \ne y$. Tương tự, $L_i$ và $L_j$ có chung đúng một hình với $i \ne j$. Hình $x$ có trên ba lá $L_x$, $L_{x-1}$, $L_{x-3}$, và không có trên mọi lá. Đây là bộ bài của @fig:plax-deck, và nó là [[fano-plane|mặt phẳng Fano]] theo @prop:rpp-fano.

Với $k = 8$, cận là $57$. Mặt phẳng $\mathbf{P}^2(\mathbb{F}_7)$ có cấp $7$, và $57$ đường thẳng của nó là một bộ bài đầy đủ với tám hình trên mỗi lá. Với $k = 7$, cận là $43$, và với $k = 11$, cận là $111$. Không bộ bài nào đạt hai cận này, vì không có mặt phẳng cấp $6$ và không có mặt phẳng cấp $10$. Chương 5 nói vì sao ta biết điều này.
:::

Vậy đi tìm các bộ bài đầy đủ là đi tìm các mặt phẳng xạ ảnh hữu hạn. Với những $n$ nào thì có một mặt phẳng cấp $n$? Có bao nhiêu mặt phẳng khác nhau như vậy? Một mặt phẳng có nhất thiết đến từ một trường không? Đó là ba trong số các câu hỏi của cuốn sách này. Chương này không trả lời chúng. Chương gom lại những gì suy ra được từ các tiên đề, và chỉ ra qua hai ví dụ những gì không suy ra được.

## Quy ước của cuốn sách

Trong cuốn sách này, mặt phẳng có nghĩa là mặt phẳng xạ ảnh, trừ khi văn bản nói "afin". Ta nhắc lại các tiên đề của nó.

- P1. Hai điểm khác nhau nằm trên đúng một đường thẳng chung.
- P2. Hai đường thẳng khác nhau có đúng một điểm chung.
- P3. Có bốn điểm, trong đó không có ba điểm nào cùng nằm trên một đường thẳng.

Đường thẳng qua hai điểm $P \ne Q$ là $PQ$, và điểm chung của hai đường thẳng $L \ne M$ là $L \cap M$. Bốn điểm như trong P3 được gọi là một tứ đỉnh. Đối ngẫu của một mệnh đề đổi vai trò của điểm và đường thẳng, của phép nối và phép cắt. Theo @thm:rpp-duality, đối ngẫu của một định lý về mặt phẳng là một định lý.

Mọi đường thẳng của một mặt phẳng có cùng số điểm. Nếu số này hữu hạn, thì nó là $n + 1$, trong đó $n$ là cấp, và $n \ge 2$. Khi đó mỗi điểm nằm trên $n + 1$ đường thẳng, và có $n^2 + n + 1$ điểm và cũng bấy nhiêu đường thẳng. Một đường thẳng của một mặt phẳng vô hạn có vô hạn điểm. Tất cả những điều này là @thm:rpp-counts.

Một phép cộng tuyến tác động lên các điểm và lên các đường thẳng, và ta viết $\alpha(P)$ và $\alpha(L)$. Tích $\alpha \beta$ có nghĩa là trước hết $\beta$, rồi $\alpha$. Phép đồng nhất là $1$. Nghịch đảo của một phép cộng tuyến là một phép cộng tuyến, và các phép cộng tuyến của một mặt phẳng tạo thành một nhóm. Các điểm của $\mathbf{P}^2(F)$ là $[x : y : z]$, và một đường thẳng được cho bởi một phương trình $ax + by + cz = 0$.

::: check chk:plax-opening
1. Một bộ bài với sáu hình trên mỗi lá có thể có nhiều nhất bao nhiêu lá? Có bộ bài nào có đúng số lá đó không?
2. Cả bảy lá của một bộ bài đều có mặt trời, và hai lá bất kỳ chỉ có chung mặt trời. Mỗi lá có ba hình. Bộ bài có bao nhiêu hình, và quy tắc nào không được thỏa?
3. Một lá của một bộ bài đầy đủ gồm 57 lá bị mất. Bây giờ khẳng định nào của @prop:plax-deck về các cặp hình không còn đúng, và với bao nhiêu cặp?
:::
