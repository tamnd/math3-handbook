---
title: Các nghịch lý và các tiên đề của ZFC
source: content/F3-set-theory/01-paradoxes-axioms/index.md
source_hash: "b039bbaf"
translator: agent
reviewed_by: ""
---

Trong F1 bạn đã lập tập hợp một cách tự do. Bạn viết $\{x \in \mathbb{R} : x^2 < 2\}$, bạn lấy tập lũy thừa của một tập và tập mọi hàm từ một tập vào một tập khác, và mỗi thứ như vậy là một tập. F1 cũng chỉ ra, trong @thm:russell, rằng sự tự do đó có giới hạn: tập hợp tất cả các tập không là phần tử của chính nó không thể là một tập. Vậy những tập hợp nào là tập? Chương này trả lời bằng một danh sách ngắn các tiên đề, các tiên đề của lý thuyết tập hợp Zermelo-Fraenkel với tiên đề chọn. Mỗi tiên đề nói rằng một tập thuộc một loại nào đó tồn tại, và mỗi tiên đề an toàn theo một cách mà quy tắc “mỗi tính chất xác định một tập” không có được. @fig:zfc-opening cho thấy các tiên đề như một bộ dụng cụ: từ tập rỗng và tập $\omega$ các số tự nhiên, mỗi dụng cụ tạo ra các tập mới từ các tập cũ.

::: figure fig:zfc-opening {fig=f3-zfc-opening width=0.95}
Các tiên đề của ZFC như một bộ dụng cụ. Mỗi hộp là một tiên đề, và mũi tên dưới nó cho thấy nó tạo ra gì từ các tập mà bạn đưa cho nó. Tách cắt ra một phần của một tập; cặp và hợp nối các tập; tập lũy thừa gom các tập con; thay thế lấy ảnh của một tập; vô hạn cho tập vô hạn đầu tiên $\omega$. Ngoại diên, chính quy và chọn không tạo ra tập mới từ các tập cũ, nhưng chúng cố định các tính chất mà các tập có.
:::

Các tiên đề là luật chơi cho mọi chương về sau. Mỗi tập trong cuốn sách này, từ các số tự nhiên của Chương 2 đến các số thứ tự và bản số của Chương 3 đến 8, được dựng bằng các dụng cụ này, và mỗi chứng minh chỉ dùng chúng và logic. Chương này phát biểu từng tiên đề một, cùng với các tập mà mỗi tiên đề tạo ra và các sự kiện suy ra từ nó. Chương kết thúc bằng một thế giới nhỏ các tập, các tập hữu hạn di truyền, trong đó mọi tiên đề trừ tiên đề vô hạn đều đúng, và trong đó máy tính có thể làm việc với các tập như với các số tự nhiên.

## Mục tiêu

Sau chương này bạn có thể:

- giải thích các nghịch lý của Russell và của Cantor, và nói các tiên đề tránh chúng như thế nào;
- viết một tính chất của tập dưới dạng một công thức trong ngôn ngữ của $\in$ và $=$, và phân biệt tập với lớp thực sự;
- phát biểu từng tiên đề của ZFC, và nói nó cho những tập nào;
- chứng minh rằng tập rỗng là duy nhất, rằng không có tập của mọi tập, và rằng không tập nào là phần tử của chính nó;
- suy ra tiên đề tách và tiên đề cặp từ tiên đề thay thế;
- mã hóa các tập hữu hạn di truyền bằng số tự nhiên, và tính hợp, cặp và tập lũy thừa trên các mã;
- đọc các tiên đề như các phát biểu về kiểu `ZFSet` của Mathlib.

## Kiến thức cần có

Bạn cần Chương 4 của F1: tập hợp, tập con, các phép toán trên tập và tập lũy thừa, và nghịch lý Russell (@thm:russell). Bạn cần định lý Cantor (@thm:cantor-power-set) từ Chương 10 của F1, và quy nạp và quy nạp mạnh (@thm:strong-induction) từ Chương 7. Mục 1.2 dùng các lượng từ của F1, Chương 2. Mục 1.8 dùng Lean của F1, Chương 12. Các câu hỏi của @sec:f3-are-you-ready kiểm tra phần kiến thức này.
