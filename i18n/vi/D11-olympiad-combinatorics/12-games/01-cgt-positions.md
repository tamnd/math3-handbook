---
title: Thế và chiến thắng
source: content/D11-olympiad-combinatorics/12-games/01-cgt-positions.md
source_hash: "25b1c4e0"
translator: agent
reviewed_by: ""
---

Một trò chơi trong chương này có hai người chơi, đi lần lượt. Cả hai người chơi đều thấy toàn bộ thế, và không có xúc xắc hay quân bài nào quyết định điều gì. Trước tiên ta làm rõ điều này, rồi tìm xem thế nào là thắng.

## Trò chơi và thế

::: definition def:cgt-impartial (Trò chơi tổ hợp, trò chơi vô tư)
Một **trò chơi tổ hợp** có một tập các thế và một thế xuất phát. Với mỗi thế có một tập các thế mà một nước đi có thể đạt tới, gọi là các lựa chọn của thế đó. Hai người chơi đi lần lượt từ thế xuất phát, và mỗi nước đi chuyển từ thế hiện tại sang một trong các lựa chọn của nó. Ta yêu cầu trò chơi hữu hạn: có hữu hạn thế, và không ván chơi nào đi qua một thế hai lần. Một thế không có lựa chọn nào là một thế cuối.

Trò chơi là một **trò chơi vô tư** khi cả hai người chơi có cùng các lựa chọn tại mỗi thế. Nó được chơi theo **luật chơi thông thường** khi người chơi không thể đi, tại một thế cuối, là người thua.
:::

::: lean def:cgt-impartial
:::

Một trò chơi theo nghĩa này là một [[state-graph|đồ thị trạng thái]], như trong @def:ivt-state-graph, với một mũi tên từ mỗi thế đến mỗi lựa chọn của nó. Điều kiện không ván chơi nào đi qua một thế hai lần nói rằng các mũi tên không tạo thành chu trình nào. Vậy mọi ván chơi đều kết thúc, và độ dài của nó nhiều nhất bằng số thế.

Đống sỏi của @fig:cgt-opening là một trò chơi vô tư. Các thế của nó là các đống $0, 1, \dots, n$, các lựa chọn của $k$ là $k - 1$ và $k - 2$ khi chúng ít nhất bằng 0, và thế cuối duy nhất là 0. Trong cờ vua và tic-tac-toe, hai người chơi có các quân khác nhau, nên các trò chơi này không vô tư. Chúng là các trò chơi thiên vị. Phần lớn lý thuyết trong chương này nói về các trò chơi vô tư theo luật chơi thông thường, nhưng Mục 2 và Mục 3 cũng xét một số trò chơi thiên vị.

Vì cả hai người chơi có cùng các nước đi trong một trò chơi vô tư, kết quả của một thế chỉ phụ thuộc vào việc người đến lượt đi hay người kia thắng nó.

::: definition def:cgt-p-position (Thế P và thế N)
Cho $x$ là một thế của một trò chơi vô tư theo luật chơi thông thường. Khi đó $x$ là một **thế P** nếu người chơi trước, người vừa đi, có thể ép thắng từ $x$. Nó là một **thế N** nếu người chơi kế tiếp, người phải đi bây giờ, có thể ép thắng từ $x$.
:::

::: lean def:cgt-p-position
:::

Ép thắng nghĩa là có một chiến lược: một quy tắc chọn một nước đi ở mỗi lượt, sao cho mọi ván chơi theo quy tắc đó đều kết thúc bằng chiến thắng, bất kể người kia làm gì. Định nghĩa không nói rằng mỗi thế thuộc một trong hai loại. Định lý tiếp theo chứng minh điều này.

## Gán nhãn từ cuối

::: theorem thm:cgt-zermelo (Mọi thế đều có người thắng)
Trong một trò chơi vô tư hữu hạn theo luật chơi thông thường, mỗi thế hoặc là một thế P hoặc là một thế N, và không đồng thời là cả hai. Một thế là thế P đúng khi mỗi lựa chọn của nó là một thế N. Nói riêng, mọi thế cuối đều là thế P.
:::

::: proof
Với một thế $x$, cho $r(x)$ là độ dài của ván chơi dài nhất bắt đầu tại $x$. Nó hữu hạn, vì không ván chơi nào đi qua một thế hai lần. Mỗi lựa chọn $y$ của $x$ có $r(y) < r(x)$, vì một ván chơi từ $y$ với thêm một nước đi phía trước là một ván chơi từ $x$. Ta dùng quy nạp mạnh theo $r(x)$.

Nếu $r(x) = 0$, thì $x$ là thế cuối. Người đến lượt đi thua ngay, nên $x$ là một thế P, và nó không phải thế N.

Cho $r(x) \ge 1$. Theo giả thiết quy nạp, mỗi lựa chọn của $x$ là một thế P hoặc một thế N, và không đồng thời là cả hai. Giả sử có một lựa chọn $y$ là thế P. Khi đó người đến lượt đi chuyển đến $y$, và từ đó chơi theo chiến lược thắng $y$ cho người chơi trước. Cách này thắng, nên $x$ là một thế N. Người kia không có chiến lược nào thắng $x$, vì chiến lược đó sẽ phải thắng mọi nước đi, kể cả nước đi đến $y$.

Giả sử ngược lại rằng mọi lựa chọn của $x$ đều là thế N. Dù người đến lượt đi chọn nước nào, người kia khi đó là người chơi kế tiếp tại một thế N, và có một chiến lược thắng ở đó. Vậy $x$ là một thế P, và như trước, nó không phải thế N.
:::

::: lean thm:cgt-zermelo
:::

Chứng minh là một thuật toán. Gán nhãn P cho các thế cuối. Sau đó gán nhãn N cho một thế ngay khi một trong các lựa chọn của nó có nhãn P, và gán nhãn P cho nó ngay khi mọi lựa chọn của nó có nhãn N. Các thế có $r(x)$ nhỏ nhất được gán nhãn trước. Trong @fig:cgt-opening, các nhãn đi lên cây từ các lá.

Một chiến lược thắng cũng rút ra từ chứng minh. Từ một thế N, đi đến một thế P. Khi đó người kia đi đến một thế N, vì mọi lựa chọn của một thế P đều là thế N, và bạn lại đi đến một thế P. Ván chơi kết thúc tại một thế cuối, là một thế P, và người đạt tới nó bằng nước đi cuối cùng thắng.

E. Zermelo viết về cờ vua năm 1913, một trò chơi thiên vị có thể kết thúc hòa [@zermelo1913]. Sách thường phát biểu kết quả của ông như một định lý loại này, dù bài báo của ông đặt ra những câu hỏi khác [@schwalbe2001]. Cùng phép quy nạp đó chứng minh nó. Lấy một trò chơi hữu hạn với hai người chơi, thông tin đầy đủ và không có yếu tố ngẫu nhiên, trong đó một ván chơi có thể kết thúc bằng chiến thắng của một trong hai người chơi hoặc hòa. Khi đó đúng một trong ba điều xảy ra: người đi trước có thể ép thắng, người đi sau có thể ép thắng, hoặc mỗi người chơi có thể ép ít nhất một trận hòa. Ta dùng dạng này cho tic-tac-toe và cho Hex trong Mục 3.

## Trò chơi trừ

Cho $S$ là một tập các số nguyên dương. Trong trò chơi trừ với tập $S$, thế là một đống sỏi, và một nước đi lấy $s$ viên sỏi với một $s$ nào đó thuộc $S$. Người chơi không thể đi là người thua. Trò chơi của @fig:cgt-opening là trò chơi trừ với $S = \{1, 2\}$.

::: example ex:cgt-take-one-two (Lấy một hoặc hai)
Trong trò chơi trừ với $S = \{1, 2\}$, một đống $n$ viên sỏi là một thế P đúng khi $3$ chia hết $n$.

Ta kiểm tra điều kiện của @thm:cgt-zermelo cho tập $P = \{0, 3, 6, \dots\}$. Đống 0 thuộc $P$. Từ một đống $3m$ với $m \ge 1$, các nước đi dẫn tới $3m - 1$ và $3m - 2$, không thuộc $P$. Từ một đống $3m + 1$, nước đi lấy một viên sỏi dẫn tới $3m$, thuộc $P$. Từ một đống $3m + 2$, lấy hai viên sỏi dẫn tới $3m$. Vậy mỗi thế ngoài $P$ có một lựa chọn trong $P$, và các lựa chọn của các thế trong $P$ nằm ngoài $P$. Theo quy nạp mạnh theo $n$, các thế P đúng là các thế trong $P$.
:::

Chứng minh trong ví dụ có một dạng mà ta dùng đi dùng lại. Để chứng minh rằng một tập $P$ các thế là tập các thế P, chỉ cần kiểm tra hai điều:

1. không nước đi nào dẫn từ một thế của $P$ tới một thế của $P$;
2. từ mỗi thế ngoài $P$, có một nước đi dẫn vào $P$.

Khi đó các thế cuối nằm trong $P$ theo điều kiện thứ hai, vì chúng không có nước đi nào. Một phép quy nạp theo $r(x)$ như trong chứng minh của @thm:cgt-zermelo cho thấy $P$ đúng là tập các thế P.

::: example ex:cgt-one-three-four (Lấy một, ba hoặc bốn)
Trong trò chơi trừ với $S = \{1, 3, 4\}$, một đống $n$ viên sỏi là một thế P đúng khi $n$ chia cho 7 dư 0 hoặc 2.

Cho $P$ là tập các đống này. Với điều kiện thứ nhất, lấy $n$ thuộc $P$ và $s$ thuộc $S$. Các số dư của $n - s$ với $n \equiv 0$ là $6, 4, 3$, và với $n \equiv 2$ là $1, 6, 5$, đều theo modulo 7. Không số nào trong chúng là 0 hay 2. Với điều kiện thứ hai, một đống có số dư 1, 3, 4, 5 hoặc 6 có một nước đi vào $P$. Lấy 1 từ các số dư 1 và 3, lấy 4 từ 4 và từ 6, và lấy 3 từ 5. Các nước đi này hợp lệ, vì đống ít nhất lớn bằng số dư của nó.
:::

@fig:cgt-subtraction cho thấy các thế P của trò chơi này ở bên trái. Viết thành các hàng 7, chúng lấp đầy hai cột. Một tập $S$ nhỏ thường cho một chu kỳ như vậy. Mục 6 chứng minh rằng mọi $S$ hữu hạn đều như vậy. Một $S$ vô hạn có thể cho các thế P không có quy luật nào. Phía bên phải của hình cho thấy trò chơi của bài toán tiếp theo.

::: figure fig:cgt-subtraction {fig=d11-cgt-subtraction}
Trái: các đống từ 0 đến 34 của trò chơi trừ với $S = \{1, 3, 4\}$, theo các hàng 7. Các thế P được tô đậm; chúng là các đống có số dư 0 hoặc 2. Phải: các đống từ 0 đến 71 của trò chơi của @prop:cgt-prime-heap, trong đó một nước đi lấy số viên sỏi bằng một số nguyên tố trừ một, theo các hàng 12. Các thế P đến 71 là 0, 3, 8, 11, 32, 35, 56, 59, 64 và 67.
:::

::: proposition prop:cgt-prime-heap (Putnam 2006, Bài A2)
Alice và Bob chơi một trò chơi trong đó họ lần lượt lấy sỏi từ một đống ban đầu có $n$ viên sỏi. Số viên sỏi lấy đi ở mỗi lượt phải bằng một số nguyên tố trừ một. Người thắng là người lấy viên sỏi cuối cùng. Alice đi trước. Chứng minh rằng có vô hạn $n$ sao cho Bob có một chiến lược thắng. (Ví dụ, nếu $n = 17$, thì Alice có thể lấy 6 và để lại 11; sau đó Bob có thể lấy 1 và để lại 10; sau đó Alice có thể lấy hết số sỏi còn lại để thắng.)

Đây là Bài A2 của kỳ thi Putnam năm 2006 [@putnam2006].
:::

Bob thắng từ $n$ đúng khi $n$ là một thế P của trò chơi trừ với $S = \{p - 1 : p \text{ nguyên tố}\} = \{1, 2, 4, 6, 10, 12, \dots\}$. Ta cần vô hạn thế P. Danh sách của ta đến 71 có mười thế, nhưng nó không cho thấy quy luật nào, nên ta lập luận bằng phản chứng.

::: proof
Giả sử tập các thế P là hữu hạn. Nó chứa 0, nên nó có một phần tử lớn nhất $M \ge 0$. Cho
$$ n = (M + 2)! + M + 1 . $$
Khi đó $n > M$, nên $n$ là một thế N. Theo @thm:cgt-zermelo, nó có một thế P $b$ làm lựa chọn, với $0 \le b \le M$. Nước đi lấy $n - b$ viên sỏi, nên $n - b + 1$ là số nguyên tố. Nhưng
$$ n - b + 1 = (M + 2)! + (M + 2 - b) , $$
và $2 \le M + 2 - b \le M + 2$. Vậy $M + 2 - b$ chia hết $(M + 2)!$, và nó cũng chia hết $n - b + 1$. Vì $n - b + 1 > M + 2 - b \ge 2$, số $n - b + 1$ không phải số nguyên tố. Mâu thuẫn này cho thấy có vô hạn thế P, và Bob thắng từ mỗi thế đó.
:::

Chứng minh không tìm ra thế P nào. Nó chỉ cho thấy rằng sau mỗi $M$ có một đống không có nước đi nào đến một đống có nhiều nhất $M$ viên sỏi. Các số $(M + 2)! + 2, \dots, (M + 2)! + M + 2$ là một dãy $M + 1$ hợp số liên tiếp, và chứng minh dùng dãy này để chặn mọi nước đi từ $n$ vào tập $\{0, \dots, M\}$.

::: check chk:cgt-positions
1. Một đống 15 viên sỏi là thế P hay thế N của trò chơi trừ với $S = \{1, 2\}$? Đưa ra một nước đi thắng nếu có.
2. Trong trò chơi trừ với $S = \{1, 3, 4\}$, tìm một nước đi thắng từ 20 và từ 26.
3. Vì sao mọi thế cuối đều là thế P theo luật chơi thông thường?
4. Trong chứng minh của @prop:cgt-prime-heap với $M = 3$, $n$ bằng bao nhiêu, và một nước đi từ $n$ có thể lấy những số viên sỏi nào nếu nó phải đạt tới một đống có nhiều nhất 3 viên?
:::
