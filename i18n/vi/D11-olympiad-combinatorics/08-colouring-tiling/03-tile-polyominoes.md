---
title: Polyomino
source: content/D11-olympiad-combinatorics/08-colouring-tiling/03-tile-polyominoes.md
source_hash: "b9a12a68"
translator: agent
reviewed_by: ""
---

Domino và thanh là các thành viên đầu tiên của một họ lớn. S. W. Golomb đặt tên cho họ này năm 1954 và nghiên cứu nó bằng các cách tô màu [@golomb1954], và cuốn sách của ông về nó vẫn là nguồn tham khảo chuẩn [@golomb1994].

::: definition def:tile-polyomino (Polyomino)
Một **polyomino** là một tập hữu hạn khác rỗng các ô và liên thông: hai ô bất kỳ của nó được nối bởi một dãy các ô của nó trong đó các ô liên tiếp có chung một cạnh. Một polyomino gồm $k$ ô là một $k$-omino.
:::

::: lean def:tile-polyomino
:::

Hai polyomino được xem là cùng hình khi một phép dời, một phép xoay hoặc một phép đối xứng biến hình này thành hình kia. Có một monomino, là ô đơn, và một domino. Có hai tromino, thanh thẳng ba ô và tromino chữ L. Có năm tetromino: thanh bốn ô, hình vuông $2 \times 2$, chữ T, chữ L và chữ S. Có mười hai pentomino. Số các $k$-omino tăng nhanh theo $k$, và chưa biết công thức nào cho nó.

## Tromino chữ L trên bảng có cạnh là lũy thừa của 2

Một bảng $2^n \times 2^n$ ô có $4^n$ ô, và $4^n - 1$ chia hết cho 3. Vậy sau khi bỏ một ô, các ô còn lại chia được thành từng nhóm ba. Định lý sau nói rằng khi đó các tromino chữ L luôn lát vừa, bất kể ô bị bỏ ở đâu.

::: theorem thm:tile-tromino (Golomb)
Với mỗi $n \ge 0$, bảng $2^n \times 2^n$ bớt một ô bất kỳ lát được bằng các tromino chữ L.
:::

::: proof
Bằng [[proof-by-induction|quy nạp]] theo $n$. Với $n = 0$, bảng bớt ô duy nhất của nó là rỗng, và tập rỗng các mảnh lát lát được nó. Cho $n \ge 1$, và giả sử khẳng định đúng với $n - 1$. Cắt bảng thành bốn phần tư, mỗi phần $2^{n-1} \times 2^{n-1}$ ô, như ở bên trái của @fig:tile-tromino. Ô bị bỏ nằm trong một phần tư. Bốn ô ở tâm bảng, mỗi ô thuộc một phần tư, tạo thành một hình vuông $2 \times 2$. Ba trong số đó nằm trong ba phần tư còn lại, và ba ô này tạo thành một tromino chữ L. Đặt tromino này. Bây giờ mỗi phần tư thiếu đúng một ô: ô bị bỏ ở một phần tư, và một ô của tromino ở tâm ở mỗi phần tư khác. Theo giả thiết quy nạp, mỗi phần tư bớt ô của nó lát được bằng các tromino chữ L. Các cách lát này cùng với tromino ở tâm lát được bảng bớt ô bị bỏ.
:::

::: figure fig:tile-tromino {fig=d11-tile-tromino}
Phép quy nạp cho tromino chữ L, trên bảng $8 \times 8$ bớt ô $(1, 6)$. Trái: bốn phần tư, và tromino ở tâm nằm trong ba phần tư không chứa ô bị bỏ. Phải: cách lát 63 ô bằng 21 tromino chữ L mà phép quy nạp dựng nên, với tromino ở tâm được tô đậm.
:::

Chứng minh này cũng là một thuật toán. Nó đặt một tromino và gọi lại chính nó trên bốn bảng có cạnh bằng một nửa. Chương trình vẽ @fig:tile-tromino làm theo nó, và kiểm tra kết quả với mỗi ô trong 64 ô của bảng $8 \times 8$ khi lấy làm ô bị bỏ. Với các bảng khác, câu trả lời phụ thuộc vào vị trí của ô bị bỏ, và các cách tô màu cho thấy vị trí nào thất bại (@exr:tile-tromino-five).

## Tetromino chữ T

Một tetromino chữ T trên cách tô màu bàn cờ vua phủ ba ô của một màu và một ô của màu kia, như ở bên trái của @fig:tile-t-tetromino. Vậy nó không cân bằng các màu, và sự cân bằng của bảng bây giờ cho một điều kiện về số mảnh lát.

::: proposition prop:tile-t-tetromino (Tetromino chữ T đi theo cặp)
Nếu bảng $m \times n$ lát được bằng các tetromino chữ T, thì số mảnh lát là chẵn và $8$ chia hết $mn$.
:::

::: proof
Mỗi mảnh lát phủ 4 ô, nên $4 \mid mn$, và khi đó $mn$ chẵn. Một bảng với $mn$ chẵn có số ô tối bằng số ô sáng: nếu $n$ chẵn, mỗi hàng có $n/2$ ô mỗi màu, và nếu $m$ chẵn, điều tương tự đúng với mỗi cột. Giả sử $p$ mảnh lát phủ ba ô tối và $q$ mảnh lát phủ ba ô sáng. Số ô tối là $3p + q$ và số ô sáng là $p + 3q$. Hai số này bằng nhau, nên $p = q$, và số mảnh lát $p + q = 2p$ là chẵn. Bảng có $4 \cdot 2p = 8p$ ô.
:::

::: figure fig:tile-t-tetromino {fig=d11-tile-t-tetromino}
Tetromino chữ T trên cách tô màu bàn cờ vua. Trái: bốn vị trí của chữ T, mỗi vị trí phủ ba ô của một màu và một ô của màu kia. Phải: một cách lát bảng $4 \times 4$ bằng bốn tetromino chữ T. Số ở ô giữa của mỗi mảnh lát là số ô tối của nó: hai mảnh có 3 và hai mảnh có 1.
:::

Vậy bảng $10 \times 10$ không lát được bằng các tetromino chữ T, dù 4 chia hết 100, và bảng $4 \times 6$ cũng vậy. Sự thật còn mạnh hơn: D. W. Walkup chứng minh năm 1965 rằng các tetromino chữ T lát được bảng $m \times n$ khi và chỉ khi 4 chia hết cả $m$ và $n$ [@walkup1965]. Điều kiện này là đủ, vì cách lát $4 \times 4$ của @fig:tile-t-tetromino có thể lặp lại. Chứng minh rằng nó cần là một lập luận dài hơn dọc theo các cạnh của các mảnh lát, và @prop:tile-t-tetromino chỉ là bước đầu tiên của nó.

::: check chk:tile-polyominoes
1. Vẽ năm tetromino, và cho biết mỗi tetromino phủ bao nhiêu ô tối khi được đặt trên cách tô màu bàn cờ vua.
2. Trong chứng minh của @thm:tile-tromino cho bảng $4 \times 4$ bớt ô $(3, 0)$, tromino ở tâm phủ ba ô nào?
3. Bảng nào trong các bảng $4 \times 6$, $4 \times 8$ và $6 \times 8$ thỏa điều kiện của @prop:tile-t-tetromino? Bảng nào trong số đó lát được bằng các tetromino chữ T?
:::
