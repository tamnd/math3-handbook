---
title: Mệnh đề và phép nối
source: content/F1-proofs/01-statements/index.md
source_hash: "a52c4a0d"
translator: agent
reviewed_by: ""
---

Bốn tấm thẻ nằm trên bàn, như ở @fig:stmt-cards. Mỗi thẻ có một chữ cái ở một mặt và một số tự nhiên ở mặt kia. Có người cho bạn một quy tắc: nếu một thẻ có nguyên âm ở một mặt, thì mặt kia của nó là một số chẵn. Bạn được lật một số thẻ để kiểm tra xem quy tắc có đúng với bốn thẻ này không. Bạn phải lật những thẻ nào, và có thể để yên những thẻ nào? Hãy quyết định trước khi đọc tiếp, và viết câu trả lời ra giấy.

::: figure fig:stmt-cards {fig=f1-statements-opening width=0.9}
Bốn tấm thẻ của câu đố. Mỗi thẻ có một chữ cái ở một mặt và một số ở mặt kia. Quy tắc cần kiểm tra là “nếu một thẻ có nguyên âm ở một mặt, thì mặt kia của nó là một số chẵn”.
:::

Năm 1968, nhà tâm lý học Peter Wason công bố cách người ta giải những câu đố loại này [@wason1968]. Phần lớn họ chọn thẻ E, hoặc hai thẻ E và 4. Rất ít người chọn đúng cặp thẻ, cặp mà chương này tìm ra ở @sec:tautologies. Câu đố khó vì chữ “nếu” khó. Trong lời nói hằng ngày, ta dùng “nếu”, “và”, “hoặc” và “không” một cách lỏng lẻo, và người nghe tự hiểu ý ta. Một chứng minh không thể làm việc như vậy. Mỗi bước của chứng minh phải suy ra từ các bước trước nó, và người đọc phải kiểm tra được điều đó mà không cần đoán ý người viết.

Vì thế chương này cố định nghĩa của các từ nhỏ đó. Một mệnh đề là một câu đúng hoặc sai. Các từ “không”, “và”, “hoặc”, “nếu ... thì” và “khi và chỉ khi” dựng mệnh đề mới từ các mệnh đề cũ, và tính đúng sai của mệnh đề mới chỉ phụ thuộc vào tính đúng sai của các phần. Một bảng liệt kê mọi trường hợp, gọi là bảng chân trị, ghi lại nghĩa của mỗi từ. Nhờ các bảng này, ta quyết định được khi nào hai câu nói cùng một điều, và khi nào một suy luận là hợp lệ. Cuối chương, ta xem chương trình Lean viết một mệnh đề và kiểm tra chứng minh của nó như thế nào.

## Mục tiêu

Học xong chương này, bạn có thể:

- xác định một câu có phải là mệnh đề hay không, và tìm giá trị chân lý của một mệnh đề được dựng bằng các phép nối;
- viết bảng chân trị của một công thức có tối đa bốn chữ;
- dịch các câu của ngôn ngữ thường ngày thành công thức và ngược lại, và đọc đúng các cụm “chỉ khi”, “trừ khi” và “điều kiện cần”;
- chứng minh hai công thức tương đương logic, bằng bảng chân trị và bằng một chuỗi các luật;
- lập phủ định, mệnh đề đảo và mệnh đề phản đảo của một phép kéo theo, và chỉ ra mệnh đề nào trong số đó tương đương với nó;
- xác định một suy luận có hợp lệ hay không, và gọi tên các dạng modus ponens và modus tollens;
- đọc một dòng Lean có dạng `theorem name : statement := proof`.

## Kiến thức cần có

Bạn cần đại số ở trường phổ thông: phương trình và bất phương trình, và nghĩa của các từ như chẵn, lẻ và nguyên tố đối với số nguyên. Chương này không cần chương nào trước nó. Các ví dụ dùng tập số nguyên $\mathbb{Z}$, gồm các số $\dots, -2, -1, 0, 1, 2, \dots$, và tập số thực $\mathbb{R}$ của trục số ở trường phổ thông.
