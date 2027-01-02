---
title: "Một trò chơi với các lá bài"
source: content/D6-algebraic-combinatorics/06-rsk-correspondence/01-rskc-opening.md
source_hash: "85950465"
translator: agent
reviewed_by: ""
---

Lấy tám lá bài mang các số $3, 1, 4, 1, 5, 9, 2, 6$ và chia lần lượt từng lá. Mỗi lá được đặt vào hàng $1$ của một bảng đang lớn dần theo một quy tắc. Nếu không có lá nào trong hàng $1$ lớn hơn lá mới, lá mới được đặt vào cuối hàng. Nếu có, lá mới chiếm chỗ của lá ngoài cùng bên trái trong các lá lớn hơn nó, và lá bị thay chỗ chuyển xuống hàng $2$ theo cùng quy tắc đó. Ở hàng $2$, nó có thể đẩy một lá xuống hàng $3$, và cứ thế tiếp tục. @fig:rskc-game cho các hàng sau mỗi lá bài.

::: figure fig:rskc-game {fig=d6-rskc-game width=0.97}
Các hàng sau mỗi lá trong tám lá bài $3, 1, 4, 1, 5, 9, 2, 6$. Các ô được tô là các ô có lá bài thay đổi trong bước đó, và ô được tô thấp nhất là ô mới. Sau lá cuối cùng, các hàng là $1\,1\,2\,6$ và $3\,4\,5\,9$.
:::

Ba bước cần xem kỹ hơn. Lá thứ tư là $1$, và hàng $1$ đang chứa $1\,4$. Trong các lá lớn hơn $1$, lá ngoài cùng bên trái là $4$, nên lá mới chiếm chỗ của nó và $4$ xuống hàng $2$. Ở đó không có lá nào lớn hơn $4$, nên $4$ được đặt vào cuối hàng $2$. Lá thứ bảy, lá $2$, chiếm chỗ của $5$ trong hàng $1\,1\,5\,9$, và $5$ được đặt vào cuối hàng $2$. Lá cuối cùng, lá $6$, đẩy $9$ ra, và $9$ được đặt vào cuối hàng $2$.

Khi kết thúc, ta thấy ngay hai điều, và chúng đúng sau mọi bước trong hình.

1. Mỗi hàng không giảm từ trái sang phải, và mỗi cột tăng ngặt từ trên xuống dưới. Vậy bảng này là một bảng Young nửa chuẩn.
2. Hàng $1$ có bốn lá. Các dãy con dài nhất của $3\,1\,4\,1\,5\,9\,2\,6$ không bao giờ đi xuống cũng có bốn lá, chẳng hạn $1, 1, 5, 9$.

Bản thân hàng $1$ là $1\,1\,2\,6$, và ở đây nó cũng là một dãy con không bao giờ đi xuống. Đó là do may mắn. Với các lá $2, 3, 1$, trò chơi kết thúc với các hàng $1\,3$ và $2$. Nhưng $1, 3$ không là dãy con của $2\,3\,1$, vì lá $1$ đến sau cùng. Vậy hàng $1$ cho đúng độ dài, nhưng nói chung không cho một dãy con có độ dài đó. Vì sao độ dài lại đúng? @thm:rskc-schensted trả lời câu hỏi này, và @thm:rskc-greene giải thích cả các hàng khác.

Bây giờ ta ghi chép lại trò chơi. Khi lá thứ $k$ tạo ra một ô mới, ta viết $k$ vào ô đó của một bảng thứ hai. Gọi $(i, j)$ là ô ở hàng $i$ và cột $j$. Các ô xuất hiện theo thứ tự $(1, 1)$, $(2, 1)$, $(1, 2)$, $(2, 2)$, $(1, 3)$, $(1, 4)$, $(2, 3)$, $(2, 4)$. Vậy bản ghi có các hàng $1\,3\,5\,6 \mid 2\,4\,7\,8$. Đó là một bảng Young chuẩn có cùng hình dạng với bảng các lá bài.

Hai bảng này cùng nhau cho lại các lá bài. Số $8$ của bản ghi nằm ở ô $(2, 4)$, nên lá cuối cùng đã tạo ra ô này. Lá $9$ trong ô đó đến từ hàng $1$. Ở hàng $1$, nó đã bị lá cuối cùng đẩy ra, và lá cuối cùng đã chiếm chỗ của nó. Trong các lá của hàng $1$ nhỏ hơn $9$, lá đó là lá ngoài cùng bên phải, tức là lá $6$. Vậy lá cuối cùng là $6$, và trước nó các hàng là $1\,1\,2\,9 \mid 3\,4\,5$. Lặp lại bước này, ta lấy lại mọi lá bài theo thứ tự ngược lại.

Vậy trò chơi cho ứng mỗi dãy lá bài với một cặp bảng Young cùng hình dạng, và phép cho ứng này đảo ngược được. Chương này nghiên cứu phép cho ứng đó. @sec:rskc-insertion phát biểu chính xác quy tắc và chứng minh điều thứ nhất. @sec:rskc-robinson-schensted chứng minh điều thứ hai và mở rộng trò chơi cho các từ, và @sec:rskc-rsk mở rộng nó cho các ma trận có các phần tử trong $\mathbb{N}$. Khi đó phép đếm các cặp cho lại đẳng thức Cauchy (@thm:schf-cauchy). @sec:rskc-symmetry cho thấy điều gì xảy ra khi ta đổi vai trò của các chỗ và các số. Ba mục cuối đếm các dãy con nhờ các bảng Young.

::: check chk:rskc-opening
1. Chơi trò chơi với các lá bài $2, 7, 1, 8, 2, 8$. Bạn được các hàng nào?
2. Tìm một dãy con dài nhất của $2\,7\,1\,8\,2\,8$ không bao giờ đi xuống, và so sánh độ dài của nó với độ dài của hàng $1$.
3. Viết ra bản ghi của trò chơi ở câu 1.
:::
