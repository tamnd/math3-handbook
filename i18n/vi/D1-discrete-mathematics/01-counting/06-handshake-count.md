---
title: Phép đếm bắt tay
source: content/D1-discrete-mathematics/01-counting/06-handshake-count.md
source_hash: "e755e7c2"
translator: agent
reviewed_by: ""
---

Trong một buổi gặp mặt, một số cặp người bắt tay nhau. Mỗi người đếm số cái bắt tay của mình, và ta cộng các số đếm lại. Tổng luôn là số chẵn. Mục này chứng minh điều đó bằng phương pháp đếm bằng hai cách, và dùng nó để chỉ ra rằng có những buổi gặp mặt không thể xảy ra.

## Các cái bắt tay

Cho $P$ là một tập hữu hạn những người và $H$ là một tập các cái bắt tay, trong đó một cái bắt tay là một tập $\{p, q\}$ gồm hai người khác nhau. Với $p \in P$, gọi $\deg(p)$ là số cái bắt tay có chứa $p$. Chương 9 gọi $P$ và $H$ là một đồ thị và gọi $\deg(p)$ là [bậc]{.idx} của $p$; ở đây ta chỉ cần các từ ngữ đó.

::: proposition prop:handshake-count (Phép đếm bắt tay)
Với $P$, $H$ và $\deg$ như trên,
$$ \sum_{p \in P} \deg(p) = 2 \lvert H \rvert . $$ {#eq:cnt-handshake}
:::

::: proof
Gọi $R$ là tập các cặp $(p, h)$ với $p \in P$, $h \in H$ và $p \in h$. Đếm $R$ theo người. Người $p$ có mặt trong $\deg(p)$ cái bắt tay, nên $\lvert R \rvert = \sum_p \deg(p)$. Đếm $R$ theo cái bắt tay. Mỗi cái bắt tay có đúng hai người, nên $\lvert R \rvert = 2 \lvert H \rvert$. Theo @thm:double-counting, hai cách đếm cho cùng một kết quả.
:::

::: lean prop:handshake-count
:::

::: corollary cor:cnt-odd-handshakes (Số đếm lẻ đi theo cặp)
Trong mọi buổi gặp mặt, số người bắt tay một số lẻ lần là một số chẵn.
:::

::: proof
Tách tổng trong @eq:cnt-handshake thành phần gồm những người có $\deg(p)$ chẵn và phần gồm những người có $\deg(p)$ lẻ. Tổng là số chẵn, và phần thứ nhất là tổng của các số chẵn, nên nó chẵn. Do đó phần thứ hai chẵn. Một tổng các số lẻ chỉ chẵn khi nó có một số chẵn số hạng.
:::

::: lean cor:cnt-odd-handshakes
:::

::: example ex:cnt-nine-three (Một buổi gặp mặt không thể có)
Có thể có 9 người mà mỗi người bắt tay đúng 3 lần không? Khi đó tổng các số đếm là $9 \cdot 3 = 27$, một số lẻ. Điều này mâu thuẫn với @prop:handshake-count, nên không có buổi gặp mặt nào như thế. Với 10 người, phép thử tính chẵn lẻ được thỏa mãn, và @exr:cnt-handshake-parity dựng một buổi gặp mặt như thế.
:::

Hệ quả trên là một khẳng định về mọi buổi gặp mặt, và không ai cần nhìn vào một buổi gặp mặt cụ thể nào để biết nó. Đây là sức mạnh của một lập luận đếm: nó cho một sự kiện đúng cho mọi trường hợp cùng lúc, và vì thế nó có thể chỉ ra rằng một trường hợp không tồn tại.

## Mặt, cạnh và đỉnh

Cùng phép đếm bằng hai cách đó dùng được cho các khối đa diện. Một quả bóng đá được khâu từ 12 hình ngũ giác và 20 hình lục giác. Mỗi đường khâu là một cạnh chung của đúng hai mặt, và tại mỗi đỉnh có đúng ba mặt gặp nhau.

::: example ex:cnt-soccer-ball (Quả bóng đá)
Gọi $R$ là tập các cặp (mặt, cạnh) mà cạnh nằm trên biên của mặt. Đếm theo mặt, $\lvert R \rvert = 12 \cdot 5 + 20 \cdot 6 = 180$. Đếm theo cạnh, $\lvert R \rvert = 2e$, trong đó $e$ là số cạnh. Vậy $e = 90$. Giờ gọi $R'$ là tập các cặp (mặt, đỉnh) mà đỉnh nằm trên mặt. Đếm theo mặt, lại có $\lvert R' \rvert = 180$. Đếm theo đỉnh, $\lvert R' \rvert = 3v$. Vậy có $v = 60$ đỉnh. Để kiểm tra, $v - e + f = 60 - 90 + 32 = 2$, khớp với công thức Euler cho các khối đa diện mà Chương 9 chứng minh cho các đồ thị phẳng.
:::

::: example ex:cnt-squares-triangles (Một khối gồm các hình vuông và tam giác)
Một khối đa diện chỉ có các mặt hình vuông và hình tam giác, với 4 mặt tại mỗi đỉnh trong 24 đỉnh của nó và 2 mặt tại mỗi cạnh. Nó có bao nhiêu cạnh? Đếm các cặp (đỉnh, cạnh) mà đỉnh là một đầu mút của cạnh. Mỗi đỉnh có 4 cạnh, vì tại một đỉnh các mặt và các cạnh xen kẽ nhau, và mỗi cạnh có 2 đầu mút. Vậy $2e = 24 \cdot 4 = 96$ và $e = 48$.
:::

Euler phát biểu phép đếm bắt tay trong bài báo của ông về các cây cầu ở Königsberg [@euler1741]. Ông cần nó để chỉ ra rằng cuộc dạo chơi mà người dân thành phố hỏi đến không tồn tại, và Chương 9 kể câu chuyện đó.

::: pitfall pit:cnt-count-each-once (Đếm mỗi cái bắt tay một lần)
Một danh sách các cái bắt tay dưới dạng các cặp có thứ tự $(p, q)$ chứa mỗi cái bắt tay hai lần: dưới dạng $(p, q)$ và dưới dạng $(q, p)$. Đây là thừa số 2 trong @eq:cnt-handshake. Quên nó đi thì số cái bắt tay sẽ ra gấp đôi số đúng.
:::

::: check chk:cnt-handshake
1. Sáu người, mỗi người bắt tay với tất cả những người còn lại. Hãy dùng @eq:cnt-handshake để tìm số cái bắt tay.
2. Liệu 7 người có thể bắt tay nhau sao cho các số đếm của họ là $1, 1, 2, 2, 2, 2, 1$ không?
3. Một khối đa diện chỉ có các mặt hình tam giác và có 12 cạnh, và mỗi cạnh nằm trên đúng 2 mặt. Khối đó có bao nhiêu mặt?
:::
