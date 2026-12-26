---
title: "Ai thắng?"
source: content/F9-forcing/11-descriptive-determinacy/01-dsdt-opening.md
source_hash: "bbe3f581"
translator: agent
reviewed_by: ""
---

## Năm bit

Hai người chơi I và II lần lượt viết các bit, và I đi trước. Sau năm bit, trò chơi kết thúc. Vậy I viết bit thứ nhất, bit thứ ba và bit thứ năm, còn II viết hai bit kia. Người chơi I thắng nếu số các bit bằng $1$ chia hết cho $3$.

Người chơi I có một kế hoạch tốt. Trước hết I viết $1$. Sau đó I đáp lại mỗi bit của II bằng bit ngược lại. Khi đó mỗi cặp “bit của II, bit đáp lại của I” chứa đúng một bit $1$. Số các bit bằng $1$ là $1 + 1 + 1 = 3$, dù II làm gì đi nữa. @fig:dsdt-opening cho thấy bốn ván có thể xảy ra.

Bây giờ cho trò chơi có bốn bit. Khi đó II viết bit cuối cùng, và chính II có kế hoạch: II đáp lại mỗi bit của I bằng bit ngược lại. Số các bit bằng $1$ là $2$. Số này không chia hết cho $3$, nên II thắng.

::: example ex:dsdt-table (Không quá tám nước đi)
Ta chơi với $n$ nước đi, và I thắng nếu số các bit bằng $1$ có số dư $r$ khi chia cho $3$. Bảng sau cho biết với những $r$ nào thì I có cách chơi để chắc chắn thắng. Với mọi số dư khác, II có cách chơi để chắc chắn thắng.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| I thắng với $r$ thuộc | $\{0, 1\}$ | $\emptyset$ | $\{1, 2\}$ | $\emptyset$ | $\{0, 2\}$ | $\emptyset$ | $\{0, 1\}$ | $\emptyset$ |

Cho $n = 2k + 1$. Nếu I viết một bit $b$ trước rồi luôn đáp lại bằng bit ngược lại, thì có $k + b$ bit $1$. Vậy I thắng với số dư của $k$ và với số dư của $k + 1$. Nếu II luôn đáp lại bằng bit ngược lại, thì có $k$ bit $1$ trước bit cuối cùng, nên số các bit bằng $1$ là $k$ hoặc $k + 1$. Vậy I không thắng với bất kỳ số dư nào khác.

Cho $n = 2k$. Khi II luôn đáp lại bằng bit ngược lại, có đúng $k$ bit $1$, nên I chỉ có thể hy vọng ở số dư của $k$. Nhưng với số dư đó, II có một kế hoạch khác. Người chơi II đáp lại bằng bit ngược lại cho đến trước cặp cuối cùng, và ở cặp cuối cùng thì II chép lại bit của I. Khi đó có $k - 1$ hoặc $k + 1$ bit $1$. Vậy II thắng với mỗi $r$.
:::

## Một kế hoạch cho mỗi thế

Trong một trò chơi hữu hạn, ta cũng có thể tìm ra người thắng mà không cần ý tưởng nào. Ta đi lùi từ cuối ván. Một ván đã kết thúc là tốt cho I hoặc tốt cho II. Xét một thế mà I phải đi. Thế này tốt cho I nếu có một nước đi dẫn đến một thế tốt cho I. Nếu không, mọi nước đi đều dẫn đến những thế tốt cho II, và thế đang xét tốt cho II. Ta xử lý những thế mà II phải đi theo cùng một cách.

Vậy mỗi thế tốt cho đúng một trong hai người chơi. Điều này cũng đúng với thế rỗng lúc bắt đầu. *Vậy trong một trò chơi hữu hạn, một trong hai người chơi có một kế hoạch thắng.* Năm 1913, Ernst Zermelo đặt câu hỏi: nói rằng một thế cờ vua là thế thắng thì có nghĩa là gì [@zermelo1913].

## Không có nước đi cuối cùng

Bây giờ hai người chơi không dừng lại. Họ viết

$$ x_0, \ x_1, \ x_2, \ x_3, \ \dots $$

trong đó I viết các số hạng có chỉ số chẵn, còn II viết các số hạng có chỉ số lẻ. Kết quả là một dãy vô hạn $x$. Trước khi chơi, ta cố định một tập $A$ gồm những dãy vô hạn. Người chơi I thắng nếu $x \in A$, và II thắng nếu $x \notin A$.

::: example ex:dsdt-first-games (Ba trò chơi vô hạn với các bit)
1. Cho $A$ là tập các dãy có vô hạn bit $1$. Khi đó I thắng: I luôn viết $1$.
2. Cho $A$ là tập các dãy chỉ có hữu hạn bit $1$. Khi đó II thắng với cùng kế hoạch đó.
3. Cho $A$ là một tập đếm được $\{a_0, a_1, a_2, \dots\}$. Khi đó II thắng. Trong nước đi số $n$ của mình, II viết một bit khác với bit của $a_n$ ở vị trí này. Vậy $x \ne a_n$ với mỗi $n$.
:::

Lập luận đi lùi không dùng được ở đây, vì không có điểm cuối nào để ta bắt đầu. Vậy ta hỏi:

> Cho $A$ là một tập gồm những dãy vô hạn. Có phải một trong hai người chơi luôn có một kế hoạch thắng không?

Câu trả lời phụ thuộc vào $A$. Ta sẽ thấy: với những tập $A$ *đơn giản*, câu trả lời là “có”. Nếu xét *mọi* tập $A$ thì câu trả lời là “không”, khi ta có tiên đề chọn (Mục 11.7). Ở giữa là những tập mà ZFC không biết câu trả lời, và ở đó các bản số lớn quyết định câu trả lời. Vậy trước hết ta phải nói thế nào là một tập đơn giản.

::: check chk:dsdt-opening
1. Trong trò chơi với ba bit, I muốn số các bit bằng $1$ là một số chẵn. Ai thắng?
2. Trong trò chơi với năm bit, I muốn số các bit bằng $1$ chia hết cho $4$. Ai thắng?
3. Người chơi I thắng nếu dãy vô hạn $x$ gồm các bit có chứa khối $1, 1$ ở một chỗ nào đó. Hãy nêu một kế hoạch cho II.
4. Trong trò chơi thứ ba của @ex:dsdt-first-games, việc danh sách $a_0, a_1, a_2, \dots$ được cố định trước khi chơi có quan trọng không?
:::
