---
title: Mệnh đề và giá trị chân lý
source: content/F1-proofs/01-statements/01-truth-values.md
source_hash: "6fad5513"
translator: agent
reviewed_by: ""
---

Sau đây là năm câu thuộc loại câu có mặt khắp nơi trong một cuốn sách toán.

1. 7 là một số nguyên tố.
2. $2 + 2 = 5$.
3. Bình phương của mỗi số thực đều không nhỏ hơn 0.
4. Mỗi số chẵn lớn hơn 2 là tổng của hai số nguyên tố.
5. Có một số nguyên tố nằm giữa 90 và 96.

Mỗi câu đưa ra một khẳng định, và mỗi khẳng định hoặc đúng hoặc sai. Câu thứ nhất đúng: trong các số nguyên dương, ước của 7 chỉ có 1 và 7. Câu thứ hai sai. Câu thứ ba đúng, vì $x^2 = x \cdot x$ là tích của hai số cùng dấu, hoặc bằng 0. Câu thứ năm sai: 91 bằng $7 \cdot 13$, 93 bằng $3 \cdot 31$, 95 bằng $5 \cdot 19$, còn 90, 92, 94 và 96 là số chẵn. Câu thứ tư là giả thuyết Goldbach, có từ năm 1742. Máy tính đã kiểm tra nó với mỗi số chẵn đến $4 \cdot 10^{18}$ [@oliveiraesilva2014], nhưng chưa ai có chứng minh, và không ai biết nó đúng hay sai. Nó vẫn là một khẳng định hoặc đúng hoặc sai; ta chỉ chưa biết là trường hợp nào.

::: definition def:statement (Mệnh đề)
Một **mệnh đề** là một câu hoặc đúng hoặc sai, và không thể vừa đúng vừa sai. **Giá trị chân lý** của một mệnh đề là T khi mệnh đề đúng và là F khi mệnh đề sai.
:::

::: lean def:statement
:::

Vậy mỗi câu trong năm câu trên là một mệnh đề. Giá trị chân lý của các câu 1 đến 5 lần lượt là T, F, T, chưa ai biết cho đến hôm nay, và F. Một mệnh đề sai vẫn là một mệnh đề: “$2 + 2 = 5$” đưa ra một khẳng định rõ ràng, và khẳng định đó sai.

::: example ex:stmt-not-statements (Những câu không phải là mệnh đề)
Không câu nào dưới đây là mệnh đề.

1. “7 có phải là số nguyên tố không?” Một câu hỏi không khẳng định điều gì.
2. “Hãy giải phương trình $x + 3 = 5$.” Một câu mệnh lệnh không khẳng định điều gì.
3. “$x + 1 = 3$.” Tính đúng sai phụ thuộc vào $x$: câu này đúng khi $x = 2$ và sai khi $x = 5$. Chừng nào $x$ chưa có giá trị, câu này chưa có giá trị chân lý.
4. “1000 là một số lớn.” Chữ “lớn” không có nghĩa chính xác, nên câu này chưa đúng cũng chưa sai cho đến khi ta cố định một nghĩa cho nó.
:::

Câu thứ ba của ví dụ đáng có một cái tên. Một câu có chứa một chữ như $x$, và trở thành một mệnh đề ngay khi chữ đó nhận một giá trị, là một câu chứa biến. Chương 2 nghiên cứu các câu chứa biến, mà ở đó ta gọi là vị từ, cùng các cụm “với mọi” và “tồn tại” biến chúng thành mệnh đề. “Với mọi số thực $x$, $x^2 \ge 0$” là một mệnh đề, và nó đúng. “Tồn tại một số thực $x$ sao cho $x + 1 = 3$” cũng là một mệnh đề.

Trong chương này, ta làm việc với cả mệnh đề và không nhìn vào bên trong chúng. Ta đặt tên cho mệnh đề bằng các chữ nhỏ $p$, $q$, $r$, $s$, như trong đại số ta đặt tên cho số bằng $x$ và $y$. Chẳng hạn, gọi $p$ là mệnh đề “7 là một số nguyên tố” và $q$ là mệnh đề “$2 + 2 = 5$”. Khi đó $p$ có giá trị chân lý T và $q$ có giá trị chân lý F.

::: remark rem:stmt-liar (Một câu không thể là mệnh đề)
Câu “Câu này sai” không thể là một mệnh đề. Nếu nó đúng, thì điều nó nói xảy ra, nên nó sai. Nếu nó sai, thì điều nó nói không xảy ra, nên nó đúng. Mỗi cách chọn giá trị chân lý dẫn đến cách chọn còn lại. Đó là nghịch lý kẻ nói dối. Toán học tránh nghịch lý này bằng cách không bao giờ cho một mệnh đề nói về tính đúng sai của chính nó.
:::

Nghĩa chính xác là điều quan trọng. “1 là một số nguyên tố” là một mệnh đề sai, vì số nguyên tố là một số tự nhiên lớn hơn 1 mà các ước dương chỉ có 1 và chính nó, và 1 không lớn hơn 1. Một người đọc dùng định nghĩa khác của số nguyên tố sẽ cho câu này một giá trị chân lý khác. Vì thế mọi chứng minh đều bắt đầu từ các định nghĩa mà người viết và người đọc cùng dùng, và Chương 3 bắt đầu từ đó.

::: pitfall pit:stmt-unknown-is-not-open
Một mệnh đề mà chưa ai biết giá trị chân lý, chẳng hạn giả thuyết Goldbach, không phải là một câu chứa biến. Nó không có chữ nào chờ nhận giá trị. Ngay hôm nay nó đã đúng hoặc sai, và một chứng minh hay một phản ví dụ sẽ cho ta biết là trường hợp nào. Một câu chứa biến như $x + 1 = 3$ hoàn toàn không có giá trị chân lý cho đến khi $x$ nhận một giá trị.
:::

::: check chk:stmt-statements
1. Những câu nào sau đây là mệnh đề? Hãy cho biết giá trị chân lý của mỗi mệnh đề. (a) $3 > 5$. (b) $x^2 = 4$. (c) Hãy đóng cửa lại. (d) Có một số nguyên tố lớn nhất. (e) $10$ là bội của $4$ hoặc của $5$.
2. Cho $x = 3$. Khi đó câu chứa biến $x^2 - 5x + 6 = 0$ là một mệnh đề đúng hay sai? Còn với $x = 4$ thì sao?
3. Hãy cho một mệnh đề về các số tự nhiên mà bạn không biết giá trị chân lý của nó.
:::
