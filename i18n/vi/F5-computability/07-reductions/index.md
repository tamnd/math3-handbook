---
title: "Phép quy dẫn và định lý Rice"
source: content/F5-computability/07-reductions/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Chương 6 đã chứng minh rằng một bài toán, tập dừng $K$, không quyết định được. Chương này mang kết quả đó sang các bài toán khác bằng một phương pháp duy nhất. Để chứng minh rằng một bài toán $B$ không quyết định được, từ mỗi câu hỏi về $K$ ta tính ra một câu hỏi về $B$ có cùng câu trả lời. Khi đó một bộ quyết định cho $B$ sẽ quyết định được $K$. Một ánh xạ như vậy là một phép quy dẫn, và @fig:rice-opening vẽ các phép quy dẫn của chương. Ô của các tập chỉ số đại diện cho mỗi tập như vậy hoặc phần bù của nó. Các phép quy dẫn đi tới các câu hỏi về chương trình, một trò chơi xếp quân domino, các phương trình giữa các từ, và logic của F2.

::: figure fig:rice-opening {fig=f5-rice-opening width=1.0}
Các phép quy dẫn của chương. Mỗi mũi tên từ một bài toán đến một bài toán khác là một ánh xạ tính được biến các câu hỏi của bài toán thứ nhất thành các câu hỏi của bài toán thứ hai có cùng câu trả lời, nên tính không quyết định được truyền theo các mũi tên. Mọi thứ bắt đầu từ tập dừng $K$ của Chương 6. Các ô nét đứt được phát biểu mà không chứng minh.
:::

Gói Go `examples/F5/reduce` dựng và kiểm tra các phép quy dẫn của Mục 4 và Mục 5.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa phép quy dẫn nhiều-một và phép quy dẫn một-một, và dùng chúng để chuyển tính quyết định được và tính không quyết định được;
- chứng minh rằng tính toàn phần và tính tương đương của các chương trình không quyết định được;
- phát biểu và chứng minh định lý Rice, và phân biệt các tập chỉ số với các tính chất của chương trình;
- giải các trường hợp nhỏ của bài toán tương ứng Post, và dựng trường hợp ứng với một máy Turing;
- chứng minh rằng bài toán từ cho nửa nhóm không quyết định được;
- viết lần chạy của một máy Turing thành một câu bậc nhất và chứng minh định lý Church.

## Kiến thức cần có

Từ Chương 6 bạn cần tập dừng $K$ (@def:halt-halting-set, @thm:halt-halting), định lý s-m-n (@thm:halt-smn) và hàm phổ dụng $\Phi$ (@thm:halt-universal). Từ Chương 2 bạn cần các máy Turing, các cấu hình $u\,q\,v$ của chúng (@def:turm-configuration) và các máy một chiều (@thm:turm-one-way). Ở đây đầu đọc đọc chữ cái đầu tiên của $v$, các ký hiệu trống ở hai đầu được bỏ đi, và $v$ có thể rỗng. Từ F2 bạn cần các câu bậc nhất và tính hằng đúng logic, và phát biểu của định lý Church (@thm:henk-church).
