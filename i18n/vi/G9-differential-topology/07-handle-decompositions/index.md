---
title: "Phân tích quai"
source: content/G9-differential-topology/07-handle-decompositions/index.md
source_hash: "db510e6c"
translator: agent
reviewed_by: ""
---

Một ô có số chiều $1$ trong một mặt là một đường, và một đường không có bề rộng. Hãy cho nó một bề rộng, khi đó nó trở thành một dải mà bạn có thể dán vào mép của một đĩa. @fig:hndl-opening cho thấy các ô dày có số chiều $3$. Mỗi ô là một quả cầu, và chúng chỉ khác nhau ở phần mặt ngoài được dán. Bạn có thể xây mọi đa tạp compact từ những viên gạch như thế không, và bạn có thể thay đổi điều gì trong danh sách các viên gạch mà không làm thay đổi đa tạp?

::: figure fig:hndl-opening {fig=g9-hndl-opening width=1.0}
Bốn quai có số chiều $3$, được dán dọc theo phần tối của mặt ngoài. (a) Chỉ số $0$, một quả cầu không được dán vào đâu cả. (b) Chỉ số $1$, một thanh được dán ở hai đầu. (c) Chỉ số $2$, một tấm được dán dọc theo vành của nó. (d) Chỉ số $3$, một quả cầu lấp kín một cái hốc.
:::

Chương này đọc một hàm Morse như một danh sách như thế. Một điểm tới hạn có chỉ số $\lambda$ là một quai chỉ số $\lambda$. Ta có thể xếp thứ tự các quai, lật ngược chúng, và trượt quai này qua quai kia. Đối với một phức xích, một phép trượt là một bước để đi tới dạng chuẩn Smith. Vậy ta tính toán với các đa tạp gần giống như với các ma trận.

Khi đọc lần đầu, hãy đọc các Mục từ 7.1 đến 7.6, và trong Mục 7.8 hãy đọc phẫu thuật cùng với vết của nó (@def:hndl-surgery, @prop:hndl-trace). Chương 8 và Chương 9 dựa trên các phần này. Mục 7.7, phần còn lại của Mục 7.8 và Mục 7.9 có thể để sau. Chương 8 dùng bốn điều trong các mục đó: danh sách các mặt đóng (@thm:hndl-surfaces), mặt có biên là một nút (@lem:hndl-seifert), định lý Lickorish-Wallace (@thm:hndl-lickorish-wallace) và ví dụ $E_8$ (@ex:hndl-e8). Bạn có thể xem lại chúng khi cần.

## Mục tiêu

Sau chương này bạn có thể:

- gắn một quai vào một đa tạp, và nói được những dữ liệu nào của phép gắn là quan trọng;
- biến một hàm Morse thành một phân tích quai, và biến một phân tích quai thành một hàm Morse;
- xếp các quai theo thứ tự của chỉ số, và bỏ đi các quai chỉ số $0$ và $n$ không cần thiết;
- viết ra phức xích của một phân tích quai từ các số giao, và từ đó chứng minh đối ngẫu Poincaré cho một cobordism;
- trượt một quai qua một quai khác, và nói được phép trượt này làm gì với các ma trận;
- phân loại các mặt đóng bằng các dải trên một đĩa;
- tính dạng giao của một 4-đa tạp và đồng điều của biên của nó từ một vòng móc có khung pháp;
- tính các nhóm đồng điều bằng một chương trình làm việc với các số nguyên chính xác.

## Kiến thức cần có

Từ Chương 4 bạn cần số giao (@def:oint-intersection-number) và số móc nối (@def:oint-linking-number). Từ Chương 5 bạn cần định lý mở rộng đẳng luân (@thm:tubn-isotopy-extension), định lý đĩa (@thm:tubn-disc), vành cổ và phép dán (@thm:tubn-collar, @prop:tubn-gluing) và các góc (@prop:tubn-corners). Từ Chương 6 bạn cần các hàm Morse với trường kiểu gradient (@def:mrse-gradient-like) và hai đĩa của một điểm tới hạn (@prop:mrse-discs). Từ G5 bạn cần [[relative-homology|đồng điều tương đối]] cùng với các dãy khớp của nó (@prop:exc-pair-sequence), [[sphere-map-degree|bậc]] của một ánh xạ giữa các mặt cầu, định lý đối ngẫu (@thm:pdual-duality) và phân loại các mặt (@thm:cw-classification). Các phép tính dùng [[smith-normal-form|dạng chuẩn Smith]] của một ma trận nguyên.
