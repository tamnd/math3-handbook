---
title: "Hai cách để không là một bó"
source: content/F10-topos-theory/03-sheaves-sites/01-shfs-opening.md
source_hash: "dbbc878d"
translator: agent
reviewed_by: ""
---

Một tiền bó có thể không là một bó theo hai cách: một họ tương thích trên một sàng phủ không có phần tử dán, hoặc có hai phần tử dán. Mục này chỉ ra mỗi lỗi trên đường thẳng, và cách một phép dựng sửa cả hai lỗi.

## Thiếu một lát cắt

Với một tập mở $U \subseteq \mathbb{R}$, cho $B(U)$ là tập các hàm liên tục bị chặn $U \to \mathbb{R}$. Một hạn chế của một hàm bị chặn giữ cận của nó, nên $B$ là một tiền bó con của bó $C$ gồm mọi hàm liên tục trên $\mathsf{Open}(\mathbb{R})$. Hai phần tử của $B(U)$ trùng nhau trên mỗi tập của một phủ mở thì trùng nhau tại mỗi điểm. Vậy $B$ là tách.

Nó không là một bó. Các khoảng $U_n = (-n, n)$ với $n \ge 1$ phủ $\mathbb{R}$, và các hạn chế của hàm $x$ lên các khoảng này tạo thành một họ tương thích trong $B$. Phần tử dán duy nhất của họ này trong $C(\mathbb{R})$ là $x$, và hàm này không có cận, nên $B$ thiếu lát cắt này.

Một hàm liên tục trên $U$ là *bị chặn địa phương*: mỗi điểm có một lân cận mở mà trên đó hàm bị chặn. Vậy mỗi hàm liên tục được dán từ các mảnh bị chặn, và nếu ta thêm mọi họ dán được thì $B$ trở thành $C$.

## Thừa một lát cắt

Bây giờ cho $Q(U)$ là tập các lớp các hàm liên tục trên $U$, trong đó $f$ và $g$ nằm trong cùng một lớp nếu $f - g$ có một cận trên $U$. Một cận trên $U$ là một cận trên mỗi tập mở $V \subseteq U$, nên $Q$ là một tiền bó. Ta viết $[f]$ cho lớp của $f$, và $[f] = 0$ nếu $f$ có một cận.

Trên mỗi $U_n$, hàm $x$ có cận $n$, nên $[x] \cdot U_n = 0$. Vậy $[x]$ và $0$ có cùng hạn chế lên mỗi tập của một phủ của $\mathbb{R}$, nhưng chúng khác nhau, vì $x$ không có cận trên $\mathbb{R}$. Do đó $Q$ không tách: họ $(0)_n$ có hai phần tử dán.

Mỗi hàm liên tục bị chặn địa phương, nên mỗi phần tử của $Q(U)$ bằng $0$ gần mỗi điểm của $U$. Một phép dựng đồng nhất các phần tử trùng nhau địa phương phải biến $Q$ thành tiền bó có một phần tử tại mỗi giai đoạn.

## Một cách sửa cho cả hai lỗi

Cách sửa làm việc với các họ trên các phủ. Với một tiền bó $P$ và một tập mở $U$, lấy mọi cặp gồm một sàng phủ $S$ của $U$ và một họ tương thích trên $S$. Gọi hai cặp như thế là bằng nhau nếu chúng trùng nhau trên một sàng phủ nào đó nằm trong cả hai sàng. Tập mới này là $P^+(U)$, phép dựng cộng của Mục 3.2.

Với $Q$, mỗi cặp trùng với họ $0$ trên một sàng phủ nào đó, nên $Q^+$ có một phần tử tại mỗi giai đoạn. Với $B$, các cặp là các họ tương thích các hàm bị chặn, và hai cặp bằng nhau khi và chỉ khi chúng dán thành cùng một hàm liên tục. Vậy $B^+ = C$. Bước thứ nhất sửa lỗi của $Q$ và lỗi của $B$ cùng một lúc.

Một tiền bó có thể có cả hai lỗi, và khi đó một bước là không đủ: bước thứ nhất làm cho nó tách, và bước thứ hai thêm các lát cắt còn thiếu. Mục 3.2 đưa ra một tiền bó trên một không gian có hai điểm mà với nó điều này xảy ra. Mục 3.3 chỉ ra rằng hai bước luôn là đủ. Các site trong chương này là nhỏ, như trong Chương 2, và Mục 3.2 cho biết điều này quan trọng ở đâu.

::: check chk:shfs-opening
1. Hàm $1/x$ có nằm trong $B((0, 1))$ không? Tìm một phủ mở của $(0, 1)$ mà trên mỗi tập của phủ ấy các hạn chế của hàm này bị chặn.
2. Trong $Q(\mathbb{R})$, có $[\sin x] = 0$ không? Có $[x^2] = [x]$ trong $Q((0, 1))$ không, và trong $Q(\mathbb{R})$ thì sao?
3. Cho $P(U) = \{0, 1\}$ với mỗi tập mở $U \subseteq \mathbb{R}$, kể cả với $U = \varnothing$, với các ánh xạ đồng nhất làm phép hạn chế. Họ rỗng phủ $\varnothing$. Nó có bao nhiêu phần tử dán, và đây là lỗi nào?
:::
