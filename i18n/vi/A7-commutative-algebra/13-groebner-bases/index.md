---
title: "Cơ sở Gröbner và thuật toán Buchberger"
source: content/A7-commutative-algebra/13-groebner-bases/index.md
source_hash: "7e3f2904"
translator: agent
reviewed_by: ""
---

Cho $I$ là một iđêan của $k[x_1, \dots, x_n]$, cho bởi các phần tử sinh. Một đa thức $f$ có nằm trong $I$ hay không? Với một biến, phép chia có dư trả lời câu hỏi này: với $g \ne 0$, đa thức $f$ nằm trong $(g)$ đúng khi phép chia $f$ cho $g$ có phần dư $0$. Với nhiều biến, ta có thể chia cho nhiều đa thức, lần lượt từng đa thức một. Nhưng khi đó phần dư phụ thuộc vào thứ tự mà ta dùng chúng. @fig:grob-opening chia $x^2y + xy^2 + y^2$ cho $xy - 1$ và $y^2 - 1$ theo cả hai thứ tự, và hai phần dư $x + y + 1$ và $2x + 1$ khác nhau.

::: figure fig:grob-opening {fig=a7-grob-opening width=0.95}
Hai phép chia của $x^2y + xy^2 + y^2$. Bên trái, mỗi bước dùng $xy - 1$ nếu có thể, nếu không thì dùng $y^2 - 1$. Bên phải, mỗi bước thử $y^2 - 1$ trước. Mỗi mũi tên ghi bội được trừ đi. Dòng cuối là phần dư.
:::

Một cơ sở Gröbner của $I$ là một tập hữu hạn các phần tử sinh mà với nó phần dư chỉ phụ thuộc vào $f$ và $I$. Khi đó $f$ nằm trong $I$ đúng khi phần dư bằng $0$. Mọi iđêan đều có một tập như vậy, và thuật toán Buchberger tìm ra nó từ một danh sách hữu hạn bất kỳ các phần tử sinh. Khi đã có nó, ta có thể kiểm tra tính thuộc iđêan, khử biến, lấy giao các iđêan và tính hàm Hilbert, tất cả bằng tính toán chính xác.

## Mục tiêu

Sau chương này, bạn có thể:

- so sánh các đơn thức theo thứ tự từ điển, thứ tự từ điển phân bậc và thứ tự từ điển ngược phân bậc, và tìm các hạng tử cao nhất;
- chia một đa thức cho một danh sách đa thức nhiều biến;
- chứng minh rằng mọi iđêan có một cơ sở Gröbner, và dùng nó để quyết định tính thuộc iđêan;
- phát biểu và chứng minh tiêu chuẩn Buchberger, và chạy thuật toán của ông bằng tay và bằng một chương trình;
- tính cơ sở Gröbner rút gọn, vốn là duy nhất, và nhờ đó quyết định hai iđêan có bằng nhau hay không;
- khử biến, và tìm phương trình cho một đường cong cho bởi các đa thức theo một tham số;
- tính hàm Hilbert, kiểm tra tính thuộc căn và tính giao của các iđêan.

## Kiến thức cần có

Từ A4, Chương 11, bạn cần [[monomial-ideal|iđêan đơn thức]], bổ đề Dickson và việc $k[x_1, \dots, x_n]$ là vành Noether. Từ cuốn này, bạn cần thủ thuật Rabinowitsch và các chứng chỉ (Chương 6) cùng với [[hilbert-function|hàm Hilbert]] (Chương 9).
