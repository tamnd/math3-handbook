---
title: "Hàm hợp: các cỗ máy nối tiếp nhau"
source: content/S17-functions-and-graphs/05-composite-functions/index.md
source_hash: "a8988152"
translator: agent
reviewed_by: ""
---

Trong Chương 1, một hàm số là một cỗ máy: một số đi vào, và đúng một số đi ra. Hai cỗ máy có thể đứng nối tiếp nhau. Cỗ máy thứ nhất cộng thêm 3, và cỗ máy thứ hai bình phương. Số 2 đi vào cỗ máy thứ nhất và đi ra thành 5. Rồi 5 đi vào cỗ máy thứ hai và đi ra thành 25. @fig:fcomp-opening cho thấy dãy cỗ máy này.

::: figure fig:fcomp-opening {fig=s17-fcomp-opening width=1}
Hai cỗ máy nối tiếp nhau. Cỗ máy $f$ cộng thêm 3, và cỗ máy $g$ bình phương. Đầu vào 2 trở thành $f(2) = 5$, rồi thành $g(5) = 25$. Cả dãy là một cỗ máy với quy tắc $x \mapsto (x + 3)^2$.
:::

Cả dãy lại là một cỗ máy: nó đưa 2 tới 25, và đưa $x$ tới $(x + 3)^2$. Hàm số mới này là hàm hợp của hai hàm số. Lấy hàm hợp là cách thường gặp nhất để xây dựng hàm số mới từ các hàm số cũ. Các phép biến đổi của Chương 2 là các hàm hợp, công thức $\sqrt{x^2 - 4}$ là một hàm hợp, và phép đặt ẩn phụ $u = x^2$ trong một phương trình trùng phương của S15 cũng vậy.

Trong chương này ta định nghĩa hàm hợp và học cách tính toán với nó. Thứ tự của các cỗ máy là quan trọng, và tập xác định của dãy cỗ máy cần được xét cẩn thận. Ta tách các hàm số thành những cỗ máy đơn giản hơn, và ta dùng cách này để giải phương trình. Cuối chương, ta chạy một cỗ máy lặp đi lặp lại, và ta quan sát các đầu ra của nó đi tới đâu.

::: note {for=teachers}
Mục 1 định nghĩa $g \circ f$ cùng tập xác định của nó, tính nó từ công thức, bảng và đồ thị, và giải thích các phép biến đổi của Chương 2 như các hàm hợp. Mục 2 cho thấy thứ tự là quan trọng, chứng minh tính chất kết hợp, và tìm chính xác khi nào hai hàm số bậc nhất giao hoán với nhau. Mục 3 tính tập xác định và tập giá trị của hàm hợp; lỗi cần tránh $(\sqrt x)^2 \ne x$ với $x$ âm đáng được dành thời gian. Mục 4 tách các hàm số thành những hàm số đơn giản hơn và giải phương trình bằng cách đặt ẩn phụ. Mục 5 nghiên cứu phép lặp và điểm bất động, chứng minh công thức cho các phép lặp của $ax + b$, và vẽ sơ đồ mạng nhện. Hãy đòi hỏi học sinh đọc $g \circ f$ từ phải sang trái.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. tính hàm hợp $g \circ f$ từ công thức, bảng và đồ thị, và tìm tập xác định của nó;
2. giải thích vì sao nói chung $g \circ f$ và $f \circ g$ khác nhau, và dùng tính chất kết hợp;
3. tìm tập giá trị của một hàm hợp từ tập giá trị của hàm số bên trong;
4. viết một hàm số thành hàm hợp của những hàm số đơn giản hơn, và giải phương trình bằng cách đặt ẩn phụ;
5. tính các phép lặp và các điểm bất động, và vẽ sơ đồ mạng nhện cho một hàm số bậc nhất.

## Kiến thức cần có

Từ Chương 1, bạn cần hàm số, tập xác định và tập giá trị (@def:dom-function, @def:dom-natural, @prop:dom-quadratic-range). Từ Chương 2, bạn cần phép biến đổi kết hợp (@thm:tr-combined). Từ Chương 4, bạn cần giá trị tuyệt đối (@prop:abs-cases). Từ S15, bạn cần căn bậc hai của một bình phương (@prop:surd-sqrt-square) và phương trình trùng phương (@def:qf-biquadratic).
