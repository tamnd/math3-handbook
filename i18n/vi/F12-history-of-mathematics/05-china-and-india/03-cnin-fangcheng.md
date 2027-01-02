---
title: Quy tắc fangcheng
source: content/F12-history-of-mathematics/05-china-and-india/03-cnin-fangcheng.md
source_hash: "928e1838"
translator: agent
reviewed_by: ""
---

Chương thứ tám của Cửu chương toán thuật có tên là *fangcheng*, và quy tắc của nó là **quy tắc fangcheng**: phép khử trên các cột của một bảng que tính. Bạn đã gặp các bước đầu tiên trong @sec:cnin-opening. Từ “phương trình” là cách đọc Hán Việt của cùng hai chữ Hán ấy, nhưng trong tiếng Việt nó chỉ một phương trình, nên chương này không dùng nó để gọi tên quy tắc.

## Quy tắc trong văn bản

Mikami dịch quy tắc thành các mệnh lệnh ngắn, mỗi mệnh lệnh kèm lời giải thích của ông [@mikami1913, pp. 18-19]. Mệnh lệnh cho bước thứ nhất kết thúc bằng các chữ “bỏ đi trực tiếp”. Ông giải thích: “Điều này có nghĩa là trừ các số hạng trong cột bên phải, nhiều lần nhất có thể, khỏi các số hạng tương ứng của cột giữa đã được nhân như thế” (p. 19). Mệnh lệnh được lặp lại cho cột bên trái, rồi cho loại thứ hai của cột bên trái với cột giữa. Bây giờ bảng có dạng $(3, 2, 1, 39)$, $(0, 5, 1, 24)$, $(0, 0, 36, 99)$, với các cột được viết thành hàng.

Rồi văn bản tìm đáp số mà không dùng phân số. Trong cột cuối, số 36 còn lại ở trên cùng là *fa*, số chia. Số 99 là *shih*, số bị chia cho loại thứ ba (p. 19). Với loại thứ hai, nhân số đấu 24 của cột giữa với số chia rồi trừ đi số bị chia của loại thứ ba: $36 \cdot 24 - 99 = 765$. Chia cho 5 bó của loại thứ hai, và số bị chia là 153. Với loại thứ nhất, $36 \cdot 39 - 2 \cdot 153 - 99 = 999$, và $999/3 = 333$. Cuối cùng, chia ba số bị chia cho số chia:
$$ \frac{333}{36} = 9\tfrac14, \qquad \frac{153}{36} = 4\tfrac14, \qquad \frac{99}{36} = 2\tfrac34. $$
Ở đây các phép chia trước bước cuối là chia hết, nhờ cách chọn các con số.

## Phát biểu hiện đại

Viết hệ dưới dạng $\sum_{i} a_{ki} x_i = b_k$ với $k = 1, \dots, n$, với $a_{ki}$ và $b_k$ nguyên. Cột $k$ của bảng chứa phương trình $k$: các số $a_{k1}, \dots, a_{kn}$ từ trên xuống, và $b_k$ ở chân cột. Một *bước với cột trụ* $j$ *ở hàng* $i$ lấy một cột $k \ne j$ và thay nó bằng
$$ a_{ji} \cdot (\text{cột } k) - a_{ki} \cdot (\text{cột } j). $$
Theo các phương trình, bước này thay phương trình $k$ bằng $a_{ji}$ nhân chính nó trừ $a_{ki}$ nhân phương trình $j$. Quy tắc fangcheng làm các bước với cột trụ $j$ ở hàng $j$, với $j = 1, \dots, n - 1$ và mỗi $k > j$.

::: proposition prop:cnin-fangcheng (Quy tắc fangcheng là phép khử) {lean="none: the proof is the row operation lemma of A1 applied to the transposed board, and the statement fixes the order of the moves in prose"}
Giả sử rằng ở mỗi bước, phần tử trụ $a_{jj}$ của bảng hiện tại khác 0. Khi đó:

1. mỗi bước giữ nguyên tập nghiệm của hệ;
2. sau các bước của quy tắc, cột $k$ có các số 0 ở các hàng $1, \dots, k - 1$;
3. nếu số cuối $d_n$ của hàng $n$ trong cột $n$ khác 0, thì hệ có đúng một nghiệm, và phép thế ngược cho nghiệm đó;
4. mọi số trên bảng đều là số nguyên cho tới phép thế ngược.
:::

::: proof
1. Một bước nhân phương trình $k$ với số khác không $a_{ji}$, rồi cộng thêm $-a_{ki}$ nhân phương trình $j$. Mỗi phép trong hai phép biến đổi hàng này giữ nguyên tập nghiệm (@thm:row-operations-preserve). Vậy bước đó cũng thế, và có thể lấy lại phương trình $k$ dưới dạng (phương trình $k$ mới $+$ $a_{ki}$ nhân phương trình $j$)$/a_{ji}$.
2. Ta dùng quy nạp theo $j$. Bước với cột trụ $j$ ở hàng $j$ đặt $a_{jj}a_{kj} - a_{kj}a_{jj} = 0$ vào hàng $j$ của cột $k$. Theo giả thiết quy nạp, cả cột $j$ và cột $k$ đều có các số 0 ở các hàng $1, \dots, j - 1$. Một tổ hợp của hai cột giữ nguyên các số 0 này.
3. Theo (2), bây giờ hệ có dạng tam giác, và các phần tử trên đường chéo của nó là các phần tử trụ, các số này khác 0. Phương trình cuối là $d_n x_n = b^{\prime}_n$, nên $x_n$ được xác định. Khi đó mỗi phương trình phía trên xác định thêm một ẩn, từ dưới lên. Theo (1), hệ tam giác và hệ ban đầu có cùng các nghiệm.
4. Một bước lập các tích và các hiệu của các số nguyên.
:::

Đọc bảng với các cột như các hàng, và quy tắc là [[gaussian-elimination|phép khử]] của A1 trên hệ chuyển vị. Chỗ khác nhau duy nhất là chính bước khử. A1 chia cho phần tử trụ, còn bảng nhân với nó, nên không có phân số nào xuất hiện cho tới phép thế ngược.

## Những số nhỏ hơn không có gì

Tiếp theo Mikami cho một bài toán mà ở đó cách này gặp trục trặc (p. 20). Hai bó thóc loại thứ nhất được ít hơn một đấu, nhưng thêm một bó loại thứ hai thì được một đấu. Cũng thế, ba bó loại thứ hai và một bó loại thứ ba được một đấu. Bốn bó loại thứ ba và một bó loại thứ nhất cũng vậy:
$$ 2x + y = 1, \qquad 3y + z = 1, \qquad x + 4z = 1. $$
Bảng có các cột $(2, 1, 0, 1)$, $(0, 3, 1, 1)$ và $(1, 0, 4, 1)$. Cột giữa có số 0 ở trên cùng và không cần bước thứ nhất. Bước thứ nhất trên cột bên trái cho $2 \cdot (1, 0, 4, 1) - (2, 1, 0, 1)$. Số thứ hai của nó là $0 - 1$, và như Mikami nói, quy tắc bây giờ dẫn tới việc “trừ một số khỏi không có gì” (p. 20).

Văn bản trả lời bằng quy tắc *zheng* và *fu* (theo Mikami là *chêng* và *fu*), số dương và số âm. Mikami thêm rằng văn bản không nói các số này được biểu diễn như thế nào. Liu Hui nói trong lời chú giải của ông rằng “các quân tính dương có màu đỏ và các quân tính âm màu đen” (p. 20). Quy tắc cho phép trừ bắt đầu ở p. 21. Hai số cùng dấu thì trừ nhau, và hai số khác dấu thì cộng lại. Rồi “nếu một lượng dương không có đối thủ, hãy làm nó thành âm”. Vậy $0 - 1 = -1$, và cột bên trái trở thành $(0, -1, 8, 1)$. Phần thứ hai của quy tắc làm điều tương tự cho phép cộng.

Với các số có dấu, quy tắc chạy tiếp. Lấy cột giữa, với phần tử trụ 3, và khử hàng thứ hai của cột bên trái:
$$ 3 \cdot (0, -1, 8, 1) + (0, 3, 1, 1) = (0, 0, 25, 4). $$
Vậy $25z = 4$, và phép thế ngược cho
$$ x = \frac{9}{25}, \qquad y = \frac{7}{25}, \qquad z = \frac{4}{25}, $$
đáp số mà bản dịch của Mikami cho (p. 20). Kiểm tra: $18/25 + 7/25 = 1$, $21/25 + 4/25 = 1$ và $9/25 + 16/25 = 1$.

@prop:cnin-fangcheng không cần thay đổi gì cho trường hợp này, vì chứng minh của nó chỉ dùng việc các số nguyên đóng với phép trừ.

*Phát biểu lại mất đi những gì.* Mệnh đề có một giả thiết mà văn bản không bao giờ nêu: mỗi phần tử trụ khác 0. Mikami thuật lại rằng Liu Hui cho phép khử bất kỳ số nào, theo bất kỳ thứ tự nào (p. 21), trong khi mệnh đề cố định một thứ tự. Văn bản không có định thức. Số chia 36 của bài toán thóc bằng 3 lần định thức 12 của hệ, nhưng không có gì trên bảng nói điều đó. Cuối cùng, quy tắc là một dãy thao tác với các que tính, và “hãy làm nó thành âm” là một thao tác trên một que tính.

::: check chk:cnin-fangcheng

1. Làm phép thế ngược của bài toán thứ hai theo cách của văn bản: tìm số chia và ba số bị chia.
2. Vì sao phần (1) của @prop:cnin-fangcheng cần phần tử trụ $a_{ji}$ khác không?
3. Tính định thức của hệ @eq:cnin-grain và so sánh nó với số chia 36.

:::
