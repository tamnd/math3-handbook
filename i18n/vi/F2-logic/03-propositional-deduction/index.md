---
title: Suy diễn tự nhiên cho logic mệnh đề
source: content/F2-logic/03-propositional-deduction/index.md
source_hash: "b580b6cc"
translator: agent
reviewed_by: ""
---

Chương 1 và Chương 2 quyết định một công thức có là hằng đúng hay không bằng tính toán: một bảng chân trị, hoặc một phép tìm kiếm như thuật toán DPLL. Chương này đưa ra phương pháp thứ hai, một chứng minh. Trong F1, một chứng minh là một văn bản bằng lời, và mỗi bước dùng một quy tắc logic mà người đọc chấp nhận. Ở đây ta cố định một danh sách ngắn các quy tắc một lần cho mãi mãi, và một chứng minh trở thành một cây hữu hạn các công thức được dựng bằng các quy tắc này, một phép suy dẫn. @fig:pnd-opening cho thấy một phép suy dẫn bên cạnh cùng chứng minh đó viết thành một đoạn văn theo kiểu của F1. Mỗi câu của đoạn văn ứng với một bước của cây.

::: figure fig:pnd-opening {fig=f2-pnd-opening width=0.95}
Một phép suy dẫn của $(p \to q) \to (\neg q \to \neg p)$ (bên trái) và cùng chứng minh đó viết thành một đoạn văn (bên phải). Cây được đọc từ trên xuống. Hai bước ${\to}\mathrm{E}$ cho $q$ rồi $\bot$, và ba bước ${\to}\mathrm{I}$ rút bỏ các giả thiết có nhãn 1, 2 và 3. Một giả thiết đã được rút bỏ được viết trong ngoặc vuông. Mỗi câu ở bên phải nêu tên quy tắc của bước tương ứng.
:::

Các quy tắc là các quy tắc của suy diễn tự nhiên, do G. Gentzen đặt ra để đi theo cách các nhà toán học lập luận [@gentzen1935]. Mỗi phép nối có một quy tắc đưa nó vào và một quy tắc dùng nó, và một giả thiết có thể được đặt ra cho một phần của chứng minh rồi được bỏ đi. Một phép suy dẫn là một đối tượng hữu hạn, và một chương trình có thể kiểm tra nó trong thời gian tuyến tính. Chương 4 chứng minh rằng các công thức suy dẫn được đúng là các hằng đúng, nên hai phương pháp khớp nhau. F4 dùng cùng các quy tắc này trong Lean, ở đó mỗi quy tắc là một hạng thức.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu các quy tắc đưa vào và loại bỏ cho $\wedge$, $\to$, $\vee$ và $\bot$, và quy tắc cổ điển RAA;
- dựng một phép suy dẫn của một công thức cho trước từ các giả thiết cho trước, và tìm các giả thiết mở của nó;
- tìm lỗi trong một cây không phải là phép suy dẫn;
- chứng minh các sự kiện về mọi phép suy dẫn bằng quy nạp, như phép làm yếu và phép cắt;
- nhận ra phép suy dẫn nào dùng RAA, và dùng nó để suy dẫn luật bài trung, luật phủ định kép và luật Peirce;
- suy dẫn các công thức trong một hệ Hilbert, và chứng minh định lý suy diễn cùng sự tương đương của hai hệ;
- kiểm tra một phép suy dẫn bằng một chương trình, và viết cùng phép suy dẫn đó trong Lean.

## Kiến thức cần có

Bạn cần Chương 1 của cuốn sách này: công thức (@def:plf-formula), quy nạp trên công thức (@thm:plf-induction-formulas), cây cấu tạo (@def:plf-formation-tree), phép gán chân trị (@def:plf-truth-assignment) và hệ quả ngữ nghĩa (@def:plf-consequence). Từ F1, bạn cần các quy tắc logic của Chương 1, đặc biệt là [[modus-ponens|modus ponens]], và các phương pháp chứng minh của Chương 3: [[proof-by-cases|chứng minh chia trường hợp]] và [[proof-by-contradiction|chứng minh bằng phản chứng]]. Khái niệm chứng minh (@def:proof) là điểm xuất phát của @sec:pnd-why. Chương 2 của cuốn sách này không cần đến.
