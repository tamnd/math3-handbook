---
title: "Container của siêu đồ thị"
source: content/D7-extremal-combinatorics/12-hypergraph-containers/index.md
source_hash: "0bc774c3"
translator: agent
reviewed_by: ""
---

Tại một cuộc gặp gỡ có bảy người, một số cặp bắt tay nhau, nhưng không có ba người nào đôi một bắt tay nhau. Có thể có bao nhiêu cách bắt tay như vậy? Câu trả lời là $133\,501$. Với mười người, lập danh sách các cách bắt tay là việc không còn làm nổi.

Có một cách khác để nắm được tất cả các cách bắt tay này. Ta có thể tìm một vài đồ thị lớn hơn sao cho mỗi đồ thị không chứa tam giác là một phần của một trong các đồ thị đó. @fig:hcon-opening làm điều này với năm đỉnh, và khi đó ba đồ thị là đủ.

::: figure fig:hcon-opening {fig=d7-hcon-opening width=1}
Nếu không kể tên các đỉnh, có 14 đồ thị năm đỉnh không chứa tam giác. Ba đồ thị có nét đậm chứa tất cả các đồ thị này. Mỗi đồ thị trong 11 đồ thị còn lại nằm trong hàng của đồ thị nét đậm đầu tiên chứa nó. Các đường màu xám là những cạnh của đồ thị nét đậm mà đồ thị đó không dùng.
:::

Khi $n$ lớn, ta không thể tìm được một số ít đồ thị không chứa tam giác như vậy mà chứa mọi đồ thị còn lại. Nhưng ta làm được nếu cho phép các đồ thị lớn hơn có một số tam giác, chỉ ít thôi so với $n^3$. Các đồ thị lớn hơn này được gọi là các container (hộp chứa). Số container rất nhỏ so với số đồ thị nằm trong chúng.

Chương này chứng minh định lý container cho siêu đồ thị, cột mốc của tập sách này. J. Balogh, R. Morris và W. Samotij tìm ra định lý, và D. Saxton cùng A. Thomason cũng vậy. Định lý biến một câu hỏi về mọi đồ thị không chứa một đồ thị con cho trước thành một câu hỏi về một danh sách ngắn các đồ thị. Ta dùng định lý để đếm các đồ thị như vậy, để mô tả một đồ thị điển hình trong số đó, và để tìm những đồ thị lớn nhất loại này nằm trong một đồ thị ngẫu nhiên. Cũng định lý ấy đếm các tập số nguyên không chứa nghiệm nào của $x + y = z$.

## Mục tiêu

Học xong chương này, bạn có thể:

- chạy thuật toán của D. Kleitman và K. Winston trên một đồ thị, và viết ra dấu vân tay và container của một tập độc lập;
- chứng minh rằng có không quá $2^{Cn^{3/2}}$ đồ thị trên $n$ đỉnh có đánh nhãn không chứa chu trình độ dài 4;
- phát biểu bổ đề container với mọi điều kiện của nó, và chứng minh đầy đủ bổ đề đó;
- tính 2-mật độ của một đồ thị, và dùng 2-mật độ để chọn các số trong bổ đề container;
- chứng minh rằng có $2^{\operatorname{ex}(n, H) + o(n^2)}$ đồ thị không chứa $H$, và hầu hết các đồ thị không chứa tam giác gần như là đồ thị hai phía;
- chứng minh định lý của Conlon và Gowers, và của Schacht, về đồ thị con không chứa $H$ lớn nhất của một đồ thị ngẫu nhiên;
- đếm các tập con không chứa tổng của $[n]$, sai khác một thừa số $2^{o(n)}$.

## Kiến thức cần có

Từ tập này, bạn cần [[turan-density|mật độ Turán]] và [[supersaturation|siêu bão hòa]] (@thm:esst-supersaturation), cùng với một bổ đề về các đồ thị khác xa đồ thị hai phía (@lem:tstb-far). Từ D3, bạn cần [[extremal-number|số cực trị]] (@def:tur-extremal-number). Từ D4, bạn cần đồ thị ngẫu nhiên $G(n, p)$ (@def:gnp-model), và từ P1, bạn cần cận Chernoff (@thm:chernoff-bound). Các định lý chính không cần gì từ Chương 3 đến Chương 11.

Mọi đồ thị đều là đơn đồ thị hữu hạn có đánh nhãn: hai đồ thị trên $[n] = \{1, \dots, n\}$ chỉ bằng nhau nếu chúng có cùng các cạnh. Một đồ thị là đồ thị không chứa $H$ nếu nó không có đồ thị con nào đẳng cấu với $H$, dù cảm sinh hay không. Một *bản sao* của $H$ trong $G$ là một đồ thị con của $G$ đẳng cấu với $H$. Ta viết $v(G)$ và $e(G)$ cho số đỉnh và số cạnh, và $G[U]$ cho đồ thị con cảm sinh bởi tập đỉnh $U$. Hàm $\log$ là lôgarit tự nhiên.
