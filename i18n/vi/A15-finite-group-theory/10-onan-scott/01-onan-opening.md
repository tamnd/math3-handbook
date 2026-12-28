---
title: "Hai nhóm trên 25 điểm"
source: content/A15-finite-group-theory/10-onan-scott/01-onan-opening.md
source_hash: "0abc2b81"
translator: agent
reviewed_by: ""
---

Các điểm của mục này là 25 ô $(i, j)$ của một bàn cờ vuông, với $i, j \in \{0, 1, 2, 3, 4\}$. Ta làm quen với hai nhóm của @fig:onan-opening và tìm lý do khiến chúng khác nhau đến thế.

## Nhóm của các hàng và các cột

Một cặp $(a, b) \in S_5 \times S_5$ gửi ô $(i, j)$ tới $(a(i), b(j))$. Phép phản xạ $s$ gửi $(i, j)$ tới $(j, i)$. Các hoán vị này cùng nhau tạo thành một nhóm $G_1$. Đó là [[wreath-product|tích vòng hoa]] $S_5 \wr S_2$ của @def:sdp-wreath, và nó có $2 \cdot 120^2 = 28800$ phần tử.

*$G_1$ là nguyên thủy.* Nó bắc cầu. Cho $B$ là một khối chứa $(0, 0)$ và một ô khác $(i, j)$. Phép phản xạ $s$ giữ cố định $(0, 0)$, nên $sB = B$, và ta có thể giả sử $i \ne 0$. Lấy $i' \notin \{0, i\}$ và cho $a$ là chuyển vị $(0\ i')$. Khi đó $(a, 1)$ giữ cố định $(i, j) \in B$, nên nó biến $B$ thành $B$, và $(i', 0) \in B$. Các phần tử của $S_5 \times 1$ mà giữ cố định $(0, 0)$ thì chuyển được $(i', 0)$ tới mỗi ô $(r, 0)$ với $r \ne 0$. Vậy $B$ chứa các ô $(r, 0)$ với mọi $r$, và nhờ phép phản xạ nó cũng chứa mọi ô $(0, r)$. Bây giờ cho $a \in S_5$ tùy ý. Vì $(0, 0)$ và $(a(0), 0)$ nằm trong $B$, phần tử $(a, 1)$ biến $B$ thành $B$. Nó gửi $(0, r)$ tới $(a(0), r)$. Vậy $B$ là cả bàn cờ.

## Nhóm của các ánh xạ afin

Bây giờ hãy đọc $(i, j)$ như một vectơ của $V = \mathbb{F}_5^2$. Các ánh xạ $v \mapsto Av + b$ với $A \in \mathrm{GL}_2(5)$ và $b \in V$ tạo thành nhóm $G_2 = \mathrm{AGL}_2(5)$. Có $(25 - 1)(25 - 5) = 480$ ma trận, nên $G_2$ có $25 \cdot 480 = 12000$ phần tử. Không có không gian con 1 chiều nào được cả nhóm $\mathrm{GL}_2(5)$ biến thành chính nó. Vậy $G_2$ là nguyên thủy theo @thm:prim-affine.

Không nhóm nào trong hai nhóm là một phần của nhóm kia theo một cách ẩn kín. Cấp 12000 không chia hết 28800, nên $G_2$ không đẳng cấu với một nhóm con của $G_1$. Chiều kia không thể xảy ra vì $G_1$ lớn hơn.

## Hai đế

Chương 1 bảo ta hãy xét các nhóm con chuẩn tắc tối tiểu. Trong $G_2$, các phép tịnh tiến tạo thành một nhóm con chuẩn tắc abel $V$ cấp 25. Nó chính quy, và theo @thm:prim-two-minimal, nó là nhóm con chuẩn tắc tối tiểu duy nhất.

Trong $G_1$, nhóm $N = A_5 \times A_5$ chuẩn tắc. Hai nhân tử của nó là nhóm đơn, và $s$ đổi chỗ chúng. Một nhóm con chuẩn tắc của $G_1$ nằm trong $N$ là một nhóm con chuẩn tắc của $N$, nên nó là $1$, một nhân tử hoặc $N$, và $s$ loại trừ các nhân tử. Vậy $N$ là một nhóm con chuẩn tắc tối tiểu cấp 3600. Nó không chính quy, và theo @thm:prim-two-minimal, nó là nhóm duy nhất như thế. Nhóm con ổn định của $(0, 0)$ trong $N$ là $A_4 \times A_4$, có 144 phần tử.

| | $G_1$ | $G_2$ |
| --- | --- | --- |
| cấp | 28800 | 12000 |
| đế | $A_5 \times A_5$, không abel | $(\mathbb{Z}/5)^2$, abel |
| cấp của đế | 3600 | 25 |
| nhóm con ổn định của một điểm trong đế | $A_4 \times A_4$ | $1$ |
| hạng | 3 | 2 |

Hạng là số quỹ đạo của nhóm con ổn định của một điểm. Nhóm con ổn định của $(0, 0)$ trong $G_1$ có các quỹ đạo là $\{(0, 0)\}$, 8 ô khác ở hàng 0 hoặc cột 0, và 16 ô còn lại. Nhóm con ổn định trong $G_2$ chuyển được mỗi vectơ khác $0$ tới mọi vectơ khác $0$ còn lại.

## Mọi nhóm nguyên thủy bậc 25

Có 28 nhóm nguyên thủy bậc 25 [@coutts2011; @oeisa000019]. Ở đây và trong cả chương, ta chỉ đếm một lần hai nhóm hoán vị nếu chúng chỉ khác nhau ở tên của các điểm. Để nói điều này một cách chính xác, cho $G \le \operatorname{Sym}(X)$ và $H \le \operatorname{Sym}(Y)$. Hai nhóm là *đẳng cấu hoán vị* nếu có một song ánh $f \colon X \to Y$ với $fGf^{-1} = H$. Với $X = Y$, điều này có nghĩa là $G$ và $H$ liên hợp trong $\operatorname{Sym}(X)$.

Phép kiểm thử `TestPlane` trong các chương trình của chương này liệt kê các nhóm con của $\mathrm{GL}_2(5)$, sai khác phép liên hợp. Nó tìm thấy 22 nhóm con bất khả quy, nên 22 nhóm nguyên thủy có đế $(\mathbb{Z}/5)^2$. Bốn nhóm nguyên thủy có đế $A_5 \times A_5$ với tác động của $G_1$, xem @exr:onan-socle-five. Hai nhóm còn lại là $A_{25}$ và $S_{25}$. Điều này cho $22 + 4 + 2 = 28$, phù hợp với con số đã công bố.

Vậy bậc 25 cho thấy ba loại nhóm nguyên thủy:

1. Đế là abel và chính quy, như trong $G_2$.
2. Đế là một nhóm đơn không abel, như trong $A_{25}$ và $S_{25}$.
3. Đế là một tích của nhiều nhóm đơn không abel, như trong $G_1$. Các điểm tạo thành một hình vuông hoặc một hình lập phương có số chiều cao hơn, và đế tác động lên từng tọa độ.

Đã hết chưa? Chưa. Theo @ex:prim-two-minimal, nhóm $A_5 \times A_5$ tác động nguyên thủy lên 60 phần tử của $A_5$ bởi $(a, b)x = axb^{-1}$. Các điểm không tạo thành hình vuông nào, vì 60 không phải là số chính phương. Vậy một đế có nhiều nhân tử không abel có thể tác động theo những cách khác nhau. Sự khác nhau phải nằm ở nhóm con ổn định $N_x$ của một điểm trong đế. Nó là $A_4 \times A_4$ trong ví dụ thứ nhất, và trong ví dụ thứ hai nó là một bản sao của $A_5$ nằm chéo qua hai nhân tử. Trong các mục tiếp theo, ta tìm mọi khả năng cho $N_x$.

::: check chk:onan-opening
1. Nhóm $S_5 \times S_5$, không có phép phản xạ, có nguyên thủy trên 25 ô không? Hãy nêu một khối nếu nó không nguyên thủy.
2. Một nhóm nguyên thủy bậc 25 có cấp 1200. Đế của nó có thể là $A_5 \times A_5$ không?
3. Những số $n \le 30$ nào là bậc của một nhóm nguyên thủy có đế abel?
:::
