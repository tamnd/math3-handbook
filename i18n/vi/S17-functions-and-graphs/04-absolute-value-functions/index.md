---
title: "Giá trị tuyệt đối và hàm số cho bởi nhiều công thức"
source: content/S17-functions-and-graphs/04-absolute-value-functions/index.md
source_hash: "6d966454"
translator: agent
reviewed_by: ""
---

Các đồ thị của Chương 1 đến 3 là những đường cong trơn, không có đỉnh nhọn và không bị đứt. Nhiều quy tắc trong đời sống hằng ngày cho những đồ thị thuộc loại khác. Khoảng cách từ một điểm $x$ đến điểm 3 trên trục số là $|x - 3|$. Đồ thị của nó có một đỉnh nhọn tại $x = 3$. Giá cước taxi của @ex:dom-fare tăng theo từng bước nhảy: mỗi kilômét đã bắt đầu cộng thêm 2. @fig:abs-opening cho thấy cả hai đồ thị.

::: figure fig:abs-opening {fig=s17-abs-opening width=1}
(a) Khoảng cách $y = |x - 3|$ từ $x$ đến 3, với một đỉnh tại $(3, 0)$. (b) Giá cước taxi cho một chuyến đi $d$ km, với một bước nhảy tại mỗi số kilômét nguyên.
:::

Cả hai hàm số đều được cho bởi nhiều công thức: một công thức trên một phần của tập xác định và một công thức khác trên một phần khác. Trong chương này ta học cách đọc, viết và vẽ những hàm số như vậy. Giá trị tuyệt đối là ví dụ đầu tiên, vì $|x|$ bằng $x$ ở một phía của 0 và bằng $-x$ ở phía kia.

Ta bắt đầu với giá trị tuyệt đối như một khoảng cách và chứng minh các quy tắc của nó, trong đó có bất đẳng thức tam giác. Sau đó ta vẽ đồ thị của $|x|$ và của các bản sao đã dịch chuyển của nó, và ta giải các phương trình và bất phương trình chứa giá trị tuyệt đối. Cuối cùng ta nghiên cứu các hàm số cho bởi nhiều công thức nói chung, và hàm phần nguyên, hàm số viết giá cước taxi bằng một công thức duy nhất.

::: note {for=teachers}
Mục 1 nhắc lại giá trị tuyệt đối của S10 như một khoảng cách, chứng minh $|ab| = |a||b|$ bằng căn bậc hai của một bình phương từ S15, và chứng minh bất đẳng thức tam giác bằng các bình phương. Mục 2 vẽ $a|x - h| + k$ bằng các phép biến đổi của Chương 2 và các phép gấp $|f(x)|$ và $f(|x|)$. Mục 3 đưa các phương trình và bất phương trình về các trường hợp và nhấn mạnh việc kiểm tra từng trường hợp. Mục 4 định nghĩa hàm số cho bởi nhiều công thức, viết các tổng giá trị tuyệt đối theo từng khúc, và đưa ra các công thức cho giá trị lớn nhất và giá trị nhỏ nhất. Mục 5 định nghĩa hàm phần nguyên và chứng minh hai quy tắc dùng để tính toán của nó. Các chứng minh đều ngắn; rủi ro nằm ở các trường hợp, nên lần nào cũng hãy yêu cầu học sinh nêu phạm vi của từng trường hợp.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. đọc $|a - b|$ là khoảng cách giữa $a$ và $b$, và dùng các quy tắc $|ab| = |a||b|$ và $|a + b| \le |a| + |b|$;
2. vẽ đồ thị của $y = a|x - h| + k$, của $y = |f(x)|$ và của $y = f(|x|)$;
3. giải các phương trình và bất phương trình chứa giá trị tuyệt đối bằng cách xét các trường hợp và bằng khoảng cách, và kiểm tra từng trường hợp;
4. đọc, tính giá trị và vẽ một hàm số cho bởi nhiều công thức, và viết một tổng các giá trị tuyệt đối theo từng khúc;
5. tính toán với hàm phần nguyên và vẽ các hàm bậc thang.

## Kiến thức cần có

Từ S10, bạn cần giá trị tuyệt đối như một khoảng cách (@def:opp-absolute-value) và các quy tắc của nó (@prop:opp-abs-rules). Từ S15, bạn cần $\sqrt{a^2} = |a|$ (@prop:surd-sqrt-square). Từ S11, bạn cần các phép biến đổi một bất phương trình (@prop:ine-moves). Từ Chương 2, bạn cần phép biến đổi kết hợp (@thm:tr-combined), và từ Chương 3, các hàm số chẵn (@def:eo-even).
