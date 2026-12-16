---
title: Lời giải
source: content/D11-olympiad-combinatorics/12-games/solutions.md
source_hash: "3f6e3084"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cgt-positions
1. Số 15 là bội của 3, nên đống 15 là một thế P, và không nước đi nào thắng.
2. Các thế P là các đống chia cho 7 dư 0 hoặc 2. Từ 20, có số dư 6, lấy 4 và để lại 16. Từ 26, có số dư 5, lấy 3 và để lại 23.
3. Người đến lượt đi từ một thế cuối không có nước đi nào, nên theo luật chơi thông thường, người này thua. Người đi nước cuối cùng thắng, và đây chính là ý nghĩa của thế P.
4. Ở đây $n = 5! + 4 = 124$. Một nước đi đến một đống có nhiều nhất 3 viên lấy 121, 122, 123 hoặc 124 viên sỏi, nên số lấy đi cộng một sẽ là 122, 123, 124 hoặc 125. Đó là $2 \cdot 61$, $3 \cdot 41$, $4 \cdot 31$ và $5^3$, và không số nào là số nguyên tố.
:::

::: answer chk:cgt-pairing
1. Hai đống khác nhau, nên người đi trước thắng bằng cách lấy 3 viên sỏi từ đống 8. Nước đi này để lại hai đống 5.
2. Nước đáp trả tại $C'$ chỉ thất bại khi đồng xu mới chồng lên đồng xu tại $C$. Hai đồng xu chồng lên nhau khi $|CC'| < 2r$, tức là khi $|OC| < r$, và khi đó đồng xu tại $C$ phủ lên tâm. Đồng xu đầu tiên ở tâm khiến điều này không thể xảy ra, vì một đồng xu sau đó không thể chồng lên nó.
3. Cả $n$ và $k$ đều lẻ. Các khối là các cặp $\{1, 2\}$, $\{3, 4\}$, $\{5, 6\}$ và lỗ đơn 7. Alice chuyển chốt của lỗ 3 sang lỗ 7, và khi đó các chốt ở các lỗ 1, 2 và 7.
4. Nếu mọi mặt đều có ba cạnh, phép đếm trong chứng minh cho $f = 4$, trái với điều kiện $f \ge 5$. Mối đe dọa kép cũng cần $m \ge 4$: với $m = 3$, các mặt $B_{j+1}$, $B_{j+2}$, $B_{j+3}$ sẽ bao gồm $B_j$.
:::

::: answer chk:cgt-stealing
1. Trên bàn một ô, ô góc $c$ là ô có độc, và người đi trước không được chọn nó. Người đi trước không có nước đi nào và thua.
2. Ăn ô bên cạnh ô có độc. Cả hàng trừ ô có độc bị ăn hết, và người đi sau không có nước đi nào.
3. Một ô mà $\sigma$ yêu cầu phải trống trong ván giả vờ. Mọi ô của người đi sau giả vờ đều là các ô mà người đi trước đã chiếm khi theo $\sigma$, nên $\sigma$ không bao giờ yêu cầu chúng nữa. Ô thừa là ô duy nhất trống trong ván giả vờ nhưng đã bị chiếm trong ván thật.
4. Ở đầu chứng minh, để loại trừ hòa: một bàn đầy luôn chứa một chuỗi của một trong hai người chơi, nên mọi ván chơi đều có người thắng. Khi đó định lý Zermelo cho một trong hai người chơi một chiến lược thắng. Phần đánh cắp chỉ dùng sự kiện rằng một viên đá thừa không bao giờ gây hại.
:::

::: answer chk:cgt-nim
1. $5 \oplus 6 = 101 \oplus 110 = 011 = 3$. $12 \oplus 10 = 1100 \oplus 1010 = 0110 = 6$. $1 \oplus 2 \oplus 3 = 0$.
2. $3 \oplus 4 \oplus 5 = 2 \ne 0$, nên đó là một thế N. Chỉ đống 3 có chữ số 1 ở vị trí 2, nên nước đi thắng duy nhất giảm nó xuống $3 \oplus 2 = 1$.
3. Ở trên chữ số đứng đầu của $s$, các số $a_i$ và $a_i \oplus s$ trùng nhau. Ở vị trí của chữ số đứng đầu, $a_i$ có chữ số 1 và $a_i \oplus s$ có 0. Vị trí đầu tiên mà hai số khác nhau quyết định số nào lớn hơn.
4. Tổng Nim là $a \oplus b \oplus (a \oplus b) = 0$, nên thế là một thế P theo @thm:cgt-bouton.
:::

::: answer chk:cgt-sprague-grundy
1. $\operatorname{mex} \{0, 2, 3\} = 1$, $\operatorname{mex} \{0, 1, 2\} = 3$ và $\operatorname{mex} \{4\} = 0$.
2. Các giá trị của các đống từ 0 đến 9 là $0, 1, 0, 1, 2, 3, 2, 0, 1, 0$. Giá trị 0 xuất hiện tại 0, 2, 7 và 9, các thế P của @ex:cgt-one-three-four.
3. Một nước đi thắng đi đến một đỉnh có giá trị 0. Đỉnh trên cùng có một mũi tên như vậy, đến đỉnh có giá trị 0 ở tầng giữa.
4. Giá trị là $(4 \bmod 3) \oplus (6 \bmod 4) = 1 \oplus 2 = 3$. Trong $G$, $1 \oplus 3 = 2 > 1$, nên không nước đi thắng nào đi ở đó. Trong $H$, $2 \oplus 3 = 1 < 2$, nên đi từ 6 xuống 5, có giá trị 1. Thế mới $(4, 5)$ có giá trị $1 \oplus 1 = 0$.
:::

::: answer chk:cgt-computing
1. Các giá trị là $0, 1, 2, 3, 0, 1, 2, 3, 0$. Các cửa sổ $w_0$ và $w_4$ đều là $(0, 1, 2)$, nên chu kỳ là 4 ngay từ đầu.
2. Ở đây $K(4) \oplus K(7) = 1 \oplus 2 = 3$. Trong hàng 7, làm đổ con ki thứ ba và thứ tư. Nước đi này để lại các hàng 2 và 3, với $K(2) \oplus K(3) = 1$, và toàn bộ thế có giá trị $1 \oplus 1 = 0$.
3. $a_6 = \lfloor 9.70\dots \rfloor = 9$ và $b_6 = 15$; $a_7 = \lfloor 11.32\dots \rfloor = 11$ và $b_7 = 18$. Các hiệu là 6 và 7.
4. Ở đây $4 = a_3$ và $6 < b_3 = 7$. Vậy $d = 2$, và nước đi lấy 1 viên sỏi từ mỗi đống và đạt tới $(3, 5) = (a_2, b_2)$.
:::

## Bài tập

::: solution exr:cgt-take-three
Cho $P$ là tập các bội của 4. Một nước đi từ $4q$ lấy 1, 2 hoặc 3 viên sỏi và để lại một số không phải bội của 4. Từ $4q + r$ với $r \in \{1, 2, 3\}$, nước đi lấy $r$ viên sỏi đạt tới $4q$. Đống cuối 0 nằm trong $P$. Theo lập luận của Mục 1, $P$ là tập các thế P. Đống 21 là một thế N, và người đi trước lấy 1 viên sỏi. Đống 40 là một thế P, và người đi sau thắng.
:::

::: solution exr:cgt-powers-two
Một lũy thừa của 2 chia cho 3 dư 1 hoặc 2, không bao giờ dư 0. Vậy một nước đi từ một bội của 3 không bao giờ đạt tới một bội của 3. Từ $3q + 1$ lấy 1 viên sỏi, và từ $3q + 2$ lấy 2 viên sỏi. Đống cuối 0 là bội của 3, nên các bội của 3 là các thế P.
:::

::: solution exr:cgt-sub-25
Các đống 0 và 1 không có nước đi nào. Sau đó mỗi giá trị là mex của các giá trị ở 2 và 5 vị trí trước, khi chúng tồn tại. Các giá trị của các đống từ 0 đến 13 là
$$ 0, 0, 1, 1, 0, 2, 1, 0, 0, 1, 1, 0, 2, 1 . $$
Các cửa sổ độ dài 5 tại 0 và tại 7 đều là $(0, 0, 1, 1, 0)$, nên theo phép thử, các giá trị có chu kỳ 7 ngay từ đầu. Các thế P là các đống chia cho 7 dư 0, 1 hoặc 4. Đống 100 có số dư 2. Lấy 2 viên sỏi để lại 98, có số dư 0, và lấy 5 viên sỏi để lại 95, có số dư 4. Cả hai nước đi đều thắng.
:::

::: solution exr:cgt-nim-small
$3 \oplus 5 \oplus 6 = 011 \oplus 101 \oplus 110 = 000$, nên các đống 3, 5 và 6 tạo thành một thế P. Với các đống 2, 5 và 6, tổng Nim là $010 \oplus 101 \oplus 110 = 001 = 1$. Chỉ đống 5 có chữ số 1 ở vị trí 1, nên nước đi thắng duy nhất lấy 1 viên sỏi từ nó và để lại 2, 4 và 6.
:::

::: solution exr:cgt-mex-small
Đống $n$ có các lựa chọn $n - 1, \dots, n - \lfloor n/2 \rfloor$. Các giá trị của các đống từ 0 đến 15 là
$$ 0, 0, 1, 0, 2, 1, 3, 0, 4, 2, 5, 1, 6, 3, 7, 0 . $$
Các thế P trong số đó là 0, 1, 3, 7 và 15. Dự đoán là các thế P là các số $2^j - 1$. Danh sách gợi ý nhiều hơn: $\mathcal{G}(2k) = k$ và $\mathcal{G}(2k + 1) = \mathcal{G}(k)$, và một chứng minh bằng quy nạp theo $n$ xác nhận cả hai quy tắc.
:::

::: solution exr:cgt-tetrahedron
Mỗi đỉnh của một tứ diện nằm trên ba mặt, các mặt khác mặt đối diện với nó. Có bốn mặt, và hai người chơi lần lượt ký lên chúng, nên mỗi người chơi ký đúng hai mặt. Ba mặt tại một đỉnh cần ba chữ ký của một người chơi, nên không ai thắng. Trò chơi kết thúc khi cả bốn mặt đều đã được ký.
:::

::: solution exr:cgt-wythoff-small
Các cặp với $b_k \le 20$ là $(0, 0)$, $(1, 2)$, $(3, 5)$, $(4, 7)$, $(6, 10)$, $(8, 13)$, $(9, 15)$, $(11, 18)$ và $(12, 20)$, với $k = 0$ đến $8$. Từ $(5, 9)$: vì $5 = b_2$, nước đi lấy 6 viên sỏi từ đống thứ hai đạt tới $(5, 3)$, một thế P. Không nước đi nào khác thắng. Cặp duy nhất của $W$ chứa 9 là $(9, 15)$, không kể thứ tự, và 15 không nhỏ hơn 5. Một nước đi lấy từ cả hai đống giữ nguyên hiệu 4, và cặp duy nhất của $W$ có hiệu 4 là $(6, 10)$, không nằm dưới $(5, 9)$.
:::

::: solution exr:cgt-chomp-square
Người đi trước ăn $(1, 1)$. Nước đi này bỏ đi mọi ô trừ hàng dưới cùng và cột bên trái, một hình chữ L với hai cánh, mỗi cánh $n - 1$ ô cạnh ô có độc. Bây giờ mọi nước đi đều tại một ô $(j, 0)$ hoặc $(0, j)$ với $j \ge 1$, và nó cắt một cánh xuống còn $j - 1$ ô. Người đi trước đáp lại một nước đi tại $(j, 0)$ bằng nước đi tại $(0, j)$, và một nước đi tại $(0, j)$ bằng nước đi tại $(j, 0)$. Nước đáp trả hợp lệ, vì cánh kia vẫn còn ít nhất $j$ ô. Sau mỗi nước đáp trả, hai cánh lại dài bằng nhau. Trò chơi hữu hạn, nên người đi sau là người gặp hai cánh trống, chỉ còn ô có độc, và thua.
:::

::: solution exr:cgt-chomp-two-rows
Một nước đi tại $(a, 1)$ với $a < t$ cho $(a, b)$. Một nước đi tại $(a, 0)$ với $1 \le a < b$ cho $(\min(t, a), a)$. Thế cuối là $(0, 1)$, với $b = t + 1$.

Từ $(t, t + 1)$, một nước đi cho $(a, t + 1)$ với $a < t$, trong đó $b - t \ge 2$, hoặc $(a, a)$ với $a \le t$, trong đó $b - t = 0$. Không thế nào có $b = t + 1$.

Từ $(t, b)$ với $b \ne t + 1$, hoặc $b \ge t + 2$ hoặc $b = t \ge 1$. Trong trường hợp thứ nhất, nước đi tại $(t + 1, 0)$ cho $(t, t + 1)$. Trong trường hợp thứ hai, nước đi tại $(t - 1, 1)$ cho $(t - 1, t)$. Vậy các thế với $b = t + 1$ là các thế P. Bàn đầy đủ là $(n, n)$, và nước đi đầu tiên thắng ăn ô ở góc trên bên phải $(n - 1, 1)$.
:::

::: solution exr:cgt-kayles-first
Nếu $n$ lẻ, người đi trước làm đổ con ki ở giữa. Nếu $n$ chẵn, người đi trước làm đổ hai con ki ở giữa. Trong cả hai trường hợp, còn lại hai hàng bằng nhau, mỗi bên một hàng. Ghép cặp mỗi con ki của hàng trái với con ki ở cùng vị trí của hàng phải. Khi người đi sau làm đổ một hoặc hai con ki trong một hàng, người đi trước làm đổ các con ki cặp với chúng trong hàng kia. Các con ki cặp vẫn đang đứng, vì hai hàng bằng nhau trước nước đi, và các con ki cặp với hai con ki kề nhau cũng kề nhau. Vậy nước đáp trả hợp lệ, và sau nó các hàng lại bằng nhau. Người đi trước không bao giờ hết nước đi, nên người đi sau thua.
:::

::: solution exr:cgt-nim-sum-props
1. Cho $a_i$ và $b_i$ là các chữ số của $a$ và $b$ ở vị trí $2^i$. Khi đó $a_i + b_i = (a_i \oplus b_i) + 2 a_i b_i$, điều ta kiểm tra với bốn cặp chữ số. Nhân với $2^i$ và cộng trên mọi vị trí.
2. Vì $d \ge 0$, $a \oplus b \le a + b$. Hiệu $2d$ là số chẵn.
3. Nếu $a \oplus b \oplus c = 0$, thì $c = a \oplus b \le a + b$. Tương tự $a \le b + c$ và $b \le a + c$.
:::

::: solution exr:cgt-dominoes
Cho $O$ là tâm của bàn, và cho ảnh của một ô là ảnh của nó qua phép quay nửa vòng quanh $O$. Khi đó một quân domino $D$ có ảnh là một quân domino $D'$.

Cả hai đều chẵn: người đi sau đáp lại mỗi quân domino $D$ bằng $D'$. Khi đó các ô bị phủ tạo thành một tập mà phép quay nửa vòng biến thành chính nó sau mỗi nước đáp trả. Trước nước đi $D$ điều này đúng, nên các ô của $D'$ trống, vì $D$ trống. Ta phải kiểm tra rằng $D$ và $D'$ không có ô chung. Một ô không bao giờ là ảnh của chính nó, vì $O$ là một góc của các ô chứ không phải tâm của một ô. Nếu $D$ chứa một ô $c$ và ảnh của nó, thì $D$ sẽ là hai ô này, và $O$ sẽ là trung điểm của cạnh giữa chúng. Nhưng $O$ là một góc của các ô. Vậy nước đáp trả hợp lệ, và người đi sau không bao giờ hết nước đi.

$m$ chẵn và $n$ lẻ: bây giờ $O$ là trung điểm của cạnh giữa hai ô ở giữa của cột giữa. Người đi trước phủ hai ô này bằng một quân domino, là ảnh của chính nó, rồi đáp lại mỗi quân domino $D$ bằng $D'$. Như trước, $D'$ trống. Nếu $D$ và $D'$ có chung một ô, thì $D$ sẽ là quân domino ở giữa, quân đã nằm trên bàn. Vậy người đi trước thắng.
:::

::: solution exr:cgt-pegs-small
Với $n = 4$ và $k = 2$, các khối là các cặp $\{1, 2\}$ và $\{3, 4\}$. Các nước đi $1 \to 3$, $1 \to 4$, $2 \to 3$, $2 \to 4$ của Alice có các nước đáp trả $2 \to 4$, $2 \to 3$, $1 \to 4$, $1 \to 3$. Mỗi nước đáp trả đặt các chốt vào các lỗ 3 và 4, và Alice không thể đi.

Với $n = 5$ và $k = 2$, phép tìm kiếm tìm ra một nước đi thắng, $1 \to 3$, như trong chứng minh. Mỗi nước đi trong năm nước đi còn lại có một nước đáp trả thắng cho Bob. Chống lại $1 \to 4$ anh đi $2 \to 5$, chống lại $1 \to 5$ anh đi $2 \to 4$, chống lại $2 \to 4$ anh đi $1 \to 5$, và chống lại $2 \to 5$ anh đi $1 \to 4$. Mỗi nước đáp trả trong bốn nước này kết thúc trò chơi. Chống lại $2 \to 3$ anh đi $1 \to 2$, để Alice ở thế cân bằng của chứng minh với các chốt ở các lỗ 2 và 3.
:::

::: solution exr:cgt-sum-values
Đống 11 có giá trị $11 \bmod 3 = 2$. Đống 12 chia cho 7 dư 5, nên giá trị của nó là 3, từ các giá trị $0, 1, 0, 1, 2, 3, 2$. Tổng có giá trị $2 \oplus 3 = 1$, nên nó là một thế N. Trong phần thứ nhất, $2 \oplus 1 = 3 > 2$, nên không nước đi thắng nào đi ở đó. Trong phần thứ hai, $3 \oplus 1 = 2 < 3$, và ta cần một lựa chọn có giá trị 2. Các lựa chọn của 12 là 11, 9 và 8, với các giá trị 2, 0 và 1. Vậy nước đi thắng duy nhất lấy 1 viên sỏi từ đống 12.
:::

::: solution exr:cgt-hex-small
1. Người đi trước đặt một viên đá vào $(0, 1)$. Nó nằm ở hàng trên cùng và chạm vào $(1, 0)$ và $(1, 1)$, tạo thành hàng dưới cùng. Người đi sau chỉ có thể lấy một trong hai ô đó, và người đi trước lấy ô còn lại và có một chuỗi. Viên đá đầu tiên ở $(1, 0)$ cũng thắng theo cùng cách.
2. Tâm $(1, 1)$ chạm vào $(0, 1)$ và $(0, 2)$ ở hàng trên cùng, và $(2, 0)$ và $(2, 1)$ ở hàng dưới cùng. Ghép cặp $(0, 1)$ với $(0, 2)$, và $(2, 0)$ với $(2, 1)$. Khi người đi sau lấy một ô của một cặp, người đi trước lấy ô còn lại của cặp đó, và nếu không thì lấy một ô trống bất kỳ. Cuối cùng người đi trước sở hữu một ô trên và một ô dưới cạnh tâm, và ba viên đá này tạo thành một chuỗi. Một phép tìm kiếm trên bàn cho thấy các nước đi đầu tiên thắng là $(0, 2)$, $(1, 0)$, $(1, 1)$, $(1, 2)$ và $(2, 0)$.
:::

::: solution exr:cgt-rook-queen
1. Một nước đi giảm một trong hai số $a$ và $b$ một lượng dương, như trong trò chơi Nim với các đống $a$ và $b$. Các thế P là các ô với $a = b$, đường chéo đi qua $(0, 0)$.
2. Một nước đi chéo giảm cả hai số cùng một lượng. Đây là các nước đi của trò chơi Wythoff. Từ $(9, 14)$: ở đây $9 = a_6$ và $14 < b_6 = 15$. Vậy $d = 5$, và quân hậu đi một ô theo đường chéo đến $(8, 13) = (a_5, b_5)$.
:::

::: solution exr:cgt-grundy-code
Lời gọi Values(41, Subtraction([]int{2, 5, 6})) cho các giá trị
$$ 0, 0, 1, 1, 0, 2, 1, 3, 0, 2, 1 $$
với các đống từ 0 đến 10, rồi cùng khối đó lặp đi lặp lại. Nước đi lớn nhất là 6, và các cửa sổ độ dài 6 tại 0 và tại 11 đều là $(0, 0, 1, 1, 0, 2)$. Theo phép thử, chu kỳ là 11 ngay từ đầu. Các thế P là các đống chia cho 11 dư 0, 1, 4 hoặc 8.
:::

::: solution exr:cgt-nim-player
Chương trình giữ các đống trong một slice. Đến lượt mình, nó gọi NimMove. Nếu kết quả là ok, nó đặt đống $i$ thành kích thước mới. Nếu không, nó tìm đống lớn nhất và lấy một viên sỏi từ đó. Sau đó nó in ra các đống và đọc nước đi của người chơi, và kiểm tra rằng nước đi lấy ít nhất một viên sỏi từ một đống. Từ các đống 3, 4 và 5, tổng Nim là 2. Khi là người đi trước, chương trình giảm đống 3 xuống 1 và thắng. Khi là người đi sau, nó thắng trừ khi người chơi tìm ra nước đi này.
:::

::: hint exr:cgt-misere
Gọi một thế là tốt nếu nó có sỏi và thuộc một trong hai loại trong đề bài. Kiểm tra hai điều kiện của Mục 1 với một thay đổi: một nước đi lấy viên sỏi cuối cùng thì thua, nên nó không bao giờ được tính là một nước đi vào một thế tốt. Nếu có một đống có ít nhất 2 viên sỏi và tổng Nim bằng 0, thì có ít nhất hai đống có ít nhất 2 viên sỏi. Vậy sau một nước đi bất kỳ, vẫn có một đống có ít nhất 2 viên sỏi, và tổng Nim khác 0. Từ một thế xấu mà đúng một đống có ít nhất 2 viên sỏi, giảm đống đó xuống 0 hoặc 1 sao cho còn lại một số lẻ đống có 1 viên sỏi. Từ các thế xấu khác, đi nước đi của trò chơi Nim.
:::

::: hint exr:cgt-staircase
Cho $s = g_1 \oplus g_3 \oplus g_5 \oplus \dots$, và gọi một thế là tốt nếu $s = 0$. Một nước đi chuyển đồng xu $i$ đi $t$ ô làm $g_i$ giảm $t$ và, với $i \ge 2$, làm $g_{i-1}$ tăng $t$. Đúng một trong hai số $i$ và $i - 1$ là lẻ, nên nước đi thay đổi đúng một khoảng trống lẻ, và $s$ thay đổi. Từ một thế với $s \ne 0$, chọn một $j$ lẻ như trong chứng minh của @thm:cgt-bouton với $g_j \oplus s < g_j$, và chuyển đồng xu $j$ sang trái $g_j - (g_j \oplus s)$ ô. Nước đi này hợp lệ, vì đồng xu $j$ có $g_j$ ô trống bên trái nó. Thế cuối có mọi khoảng trống bằng 0.
:::

::: solution exr:cgt-two-moves
Gọi $n$ là tốt nếu $r < b$ và $r \bmod 2a < a$. Đống 0 là tốt. Viết $r = 2aq + u$ với $0 \le u < 2a$.

*Từ một $n$ tốt, mọi nước đi đều dẫn tới một đống không tốt.* Ở đây $u < a$. Lấy $a$ viên sỏi. Nếu $r \ge a$, số dư mới là $r - a$, và $q \ge 1$, nên $r - a = 2a(q - 1) + (a + u)$ có $(r - a) \bmod 2a = a + u \ge a$. Nếu $r < a$, số dư mới là $r - a + (a + b) = r + b \ge b$. Lấy $b$ viên sỏi. Vì $r < b$, số dư mới là $r + a$. Nếu $r + a \ge b$ thì nó không tốt; nếu không thì $r + a = 2aq + (a + u)$ có $(r + a) \bmod 2a = a + u \ge a$.

*Từ một đống không tốt, có một nước đi dẫn tới một đống tốt.* Nếu $r \ge b$, lấy $b$ viên sỏi. Nước đi hợp lệ này để lại số dư $r - b < a$, nhỏ hơn $b$ và chia cho $2a$ dư nhỏ hơn $a$. Nếu $r < b$ và $u \ge a$, thì $r \ge a$, và ta lấy $a$ viên sỏi. Số dư $r - a$ nhỏ hơn $b$, và $(r - a) \bmod 2a = u - a < a$.

Theo lập luận của Mục 1, các đống tốt là các thế P. Với $S = \{2, 5\}$, quy tắc yêu cầu $r < 5$ và $r \bmod 4 < 2$ với $r = n \bmod 7$, điều này cho $r \in \{0, 1, 4\}$, như trong @exr:cgt-sub-25.
:::

::: solution exr:cgt-wythoff-mex
Các hàng $a = 0$ đến $5$ với $b = 0$ đến $5$ là

| $a$ | $b = 0$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 0 | 0 | 1 | 2 | 3 | 4 | 5 |
| 1 | 1 | 2 | 0 | 4 | 5 | 3 |
| 2 | 2 | 0 | 1 | 5 | 3 | 4 |
| 3 | 3 | 4 | 5 | 6 | 2 | 0 |
| 4 | 4 | 5 | 3 | 2 | 7 | 6 |
| 5 | 5 | 3 | 4 | 0 | 6 | 8 |

Các số 0 là các thế P $(0, 0)$, $(1, 2)$, $(2, 1)$, $(3, 5)$ và $(5, 3)$.

*Nhiều nhất một lần.* Trong hai thế $(a, b)$ và $(a, b')$ với $b' < b$, thế thứ hai là một lựa chọn của thế thứ nhất, nên giá trị của chúng khác nhau. Điều tương tự đúng với hai thế có cùng phần tử thứ hai, và với hai thế trên cùng một đường chéo $b - a = \text{hằng số}$.

*Ít nhất một lần.* Giả sử giá trị $v$ không xuất hiện trong hàng $a$. Các giá trị trong hàng đều khác nhau, nên nhiều nhất $v$ giá trị trong số đó nhỏ hơn $v$. Với mỗi $b$ còn lại, $\mathcal{G}(a, b) > v$, và theo sự kiện 1 của Mục 5, có một lựa chọn của $(a, b)$ có giá trị $v$. Lựa chọn này không nằm trong hàng $a$, nên nó có dạng $(i, b)$ với $i < a$ hoặc $(a - e, b - e)$ với $e \ge 1$. Trong cả hai trường hợp, phần tử thứ nhất của nó nhỏ hơn $a$. Theo phần đầu, mỗi hàng $0, \dots, a - 1$ chứa giá trị $v$ nhiều nhất một lần, nên nhiều nhất $a$ thế có phần tử thứ nhất nhỏ hơn $a$ có giá trị $v$. Một thế $(i, j)$ là một lựa chọn của $(a, b)$ theo các dạng này chỉ khi $b = j$ hoặc $b = j + a - i$. Vậy $a$ thế này phục vụ nhiều nhất $2a$ giá trị của $b$. Nhưng mọi giá trị của $b$, trừ nhiều nhất $v$ giá trị, đều cần một thế như vậy, mâu thuẫn.
:::

::: hint exr:cgt-kayles-period
Dùng quy nạp mạnh theo $n$, với $n \ge 2 n_0 + p + 2$. Viết mỗi lựa chọn của một hàng dưới dạng một cặp hàng $(x, y)$ với $x \le y$. Với một lựa chọn $(x, y)$ của hàng $n + p$, chứng tỏ rằng $y \ge n_0 + p$, nên $(x, y - p)$ là một lựa chọn của hàng $n$ có cùng giá trị. Với một lựa chọn $(x, y)$ của hàng $n$, chứng tỏ rằng $y \ge n_0$, nên $(x, y + p)$ là một lựa chọn của hàng $n + p$ có cùng giá trị. Hai tập giá trị của các lựa chọn trùng nhau, nên mex của chúng trùng nhau. Với $n_0 = 71$ và $p = 12$, điều kiện cần các giá trị đến $K(167)$.
:::

::: hint exr:cgt-hex-theorem
Thêm một hàng ô tối ở trên và dưới bàn, và một cột ô sáng ở mỗi bên. Vẽ các cạnh của các lục giác có một ô tối ở một bên và một ô sáng ở bên kia. Tại mỗi góc của lưới có ba ô gặp nhau, nên nếu hai cạnh trong số này gặp nhau tại một góc, thì không có cạnh thứ ba. Bắt đầu một đường đi tại một góc của bàn nơi các đường biên gặp nhau, và đi theo các cạnh này. Chứng tỏ rằng đường đi không thể dừng bên trong bàn và phải rời đi tại một góc khác của bàn. Các ô tối dọc theo một bên của đường đi, hoặc các ô sáng dọc theo bên kia, khi đó tạo thành một chuỗi giữa hai cạnh tương ứng. Với phần “nhiều nhất một”, chứng tỏ rằng một chuỗi tối từ trên xuống dưới cắt bàn thành một phần bên trái và một phần bên phải.
:::
