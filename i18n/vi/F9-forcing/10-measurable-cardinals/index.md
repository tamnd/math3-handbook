---
title: "Bản số đo được và định lý Scott"
source: content/F9-forcing/10-measurable-cardinals/index.md
source_hash: "8f28c832"
translator: agent
reviewed_by: ""
---

Ta có thể đo mọi tập con của một tập hay không? Độ đo Lebesgue không đo được mọi tập số thực. Nhưng có lẽ một tập $S$ khác nào đó lớn đến mức mỗi tập con của nó đều có một độ đo, với quy tắc thông thường cho các hợp đếm được. Câu hỏi này của lý thuyết độ đo dẫn đến một loại bản số mới, rồi dẫn đến sự kết thúc của tiên đề $\mathbf{V} = \mathbf{L}$.

Bước đi từ câu hỏi đến kết quả đó là một cách xây dựng của lý thuyết mô hình. Ta lấy một siêu lũy thừa, nhưng không phải của một nhóm hay của một trường. Ta lấy siêu lũy thừa của toàn bộ vũ trụ các tập hợp. Kết quả là một lớp bắc cầu $M$ và một ánh xạ $j$ từ $\mathbf{V}$ vào $M$. Ánh xạ này giữ cho mỗi phát biểu đúng vẫn đúng, nhưng vẫn dời một số thứ tự.

@fig:msbl-opening cho thấy loại độ đo làm nguồn gốc cho tất cả những điều này.

::: figure fig:msbl-opening {fig=f9-msbl-opening width=0.95}
Một độ đo với các giá trị $0$ và $1$. Dù ta cắt tập $\kappa$ thành ít hơn $\kappa$ phần theo cách nào, luôn có đúng một phần có độ đo $1$. Bên trái: một cách cắt thành vài phần. Bên phải: ta lại cắt phần có độ đo $1$ đó, và lại có đúng một phần là tập lớn.
:::

Mục 10.1 phát biểu câu hỏi của Ulam và cho thấy vì sao $\omega$ quá nhỏ. Mục 10.2 định nghĩa các bản số đo được và chứng minh rằng chúng không đạt tới được. Mục 10.3 cải tiến siêu lọc: với một siêu lọc chuẩn tắc, mỗi phép tô màu các tập hữu hạn trở thành hằng trên một tập lớn. Mục 10.4 xây dựng siêu lũy thừa của vũ trụ. Mục 10.5 biến các siêu lọc thành các phép nhúng $j : \mathbf{V} \to M$, và biến các phép nhúng thành các siêu lọc. Mục 10.6 dùng một phép nhúng như vậy để chứng minh định lý Scott. Mục 10.7 cho thấy $\mathbf{L}$ nhỏ đến mức nào so với $\mathbf{V}$ nếu có một bản số đo được. Mục 10.8 hỏi các bản số đo được nói gì về CH, và xem xét các bản số nằm trên chúng. Trong Mục 10.9, một chương trình tìm các tập có cùng một màu trong những tập hữu hạn.

## Mục tiêu

Sau chương này bạn có thể:

- nói một bản số đo được là gì, và chứng minh rằng nó không đạt tới được;
- thay một siêu lọc $\kappa$-đầy đủ bằng một siêu lọc chuẩn tắc, và dùng siêu lọc này để tìm các tập thuần nhất;
- lập siêu lũy thừa của $\mathbf{V}$ như một lớp, và chứng minh định lý Łoś cho siêu lũy thừa này;
- làm việc với một phép nhúng sơ cấp $j : \mathbf{V} \to M$ và tìm các số thứ tự mà nó dời;
- chứng minh rằng $\mathbf{V} \ne \mathbf{L}$ nếu có một bản số đo được;
- chứng minh rằng khi đó chỉ có đếm được số thực thuộc $\mathbf{L}$;
- giải thích vì sao các bản số đo được không quyết định CH.

## Kiến thức cần có

Từ F3, bạn cần các siêu lọc (@def:club-ultrafilter), các giao chéo (@def:club-diagonal-intersection), các tập club và các bản số không đạt tới được (@def:cum-inaccessible). Từ F2, bạn cần định lý Łoś cho các tập (@thm:lsk-los) và tiêu chuẩn Tarski-Vaught (@thm:lsk-tarski-vaught). Từ cuốn sách này, bạn cần các mô hình trong (@def:absm-inner-model), lớp $\mathbf{L}$ (@thm:cstr-minimal) và bổ đề cô đặc (@thm:gchl-condensation). Mục 10.8 còn cần forcing, chủ yếu là Chương 5 và hai poset của Chương 6 (@thm:cnch-not-ch, @thm:cnch-force-ch). Trong cả chương, lý thuyết cơ sở là ZFC.
