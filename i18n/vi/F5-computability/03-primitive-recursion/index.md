---
title: "Hàm đệ quy nguyên thủy và hàm Ackermann"
source: content/F5-computability/03-primitive-recursion/index.md
source_hash: "11f36974"
translator: agent
reviewed_by: ""
---

Chương 1 và Chương 2 mô tả một thuật toán như một cái máy chạy. Chương này mô tả một lớp lớn các thuật toán mà không cần máy nào cả. Hãy bắt đầu từ ba loại hàm không cần tính toán: hằng $0$, hàm kế tiếp $x + 1$, và các phép chiếu lấy ra một đối số. Rồi đóng lớp này dưới hai quy tắc: đặt hàm vào bên trong hàm, và định nghĩa một hàm bằng đệ quy theo đối số cuối của nó. Các hàm thu được như vậy là các hàm đệ quy nguyên thủy. Phép cộng, phép nhân, lũy thừa, các số nguyên tố và mã của các dãy ở Chương 1 đều thuộc lớp này, và hầu như mọi hàm của lý thuyết số mà ta gặp trong thực hành cũng vậy. Chúng đều toàn phần và đều tính được, và mỗi hàm đi kèm một cận cho thời gian chạy của nó mà ta đọc được từ định nghĩa.

Chúng có phải là mọi hàm toàn phần tính được không? Không. @fig:prec-opening cho thấy hàm mà Ackermann và Péter đã dùng để chứng minh điều đó. Các hàng đầu của nó là $n + 1$, $n + 2$ và $2n + 3$, chậm và vô hại. Hàng $m = 3$ là $2^{n + 3} - 3$, và hàng $m = 4$ là một tháp lũy thừa của $2$. Một chương trình có ngăn xếp tính được mọi giá trị, nhưng không hàm đệ quy nguyên thủy nào tăng nhanh bằng $n \mapsto A(n, n)$.

::: figure fig:prec-opening {fig=f5-prec-opening width=1.0}
Các giá trị $A(m, n)$ của hàm Ackermann-Péter của @def:prec-ackermann với $m, n \le 4$. Mỗi hàng là hàng trước được lặp: $A(m + 1, n + 1) = A(m, A(m + 1, n))$. Các hàng $m = 0, 1, 2, 3$ là $n + 1$, $n + 2$, $2n + 3$ và $2^{n + 3} - 3$. Trong hàng $m = 4$, giá trị $A(4, n)$ là một tháp gồm $n + 3$ số hai, trừ đi $3$: $A(4, 0) = 2^{2^{2}} - 3 = 13$, $A(4, 1) = 2^{2^{2^{2}}} - 3 = 65\,533$, và $A(4, 2) = 2^{65\,536} - 3$ có $19\,729$ chữ số thập phân.
:::

Mục thứ nhất đặt ra các hàm ban đầu và phép hợp, và mục thứ hai thêm phép đệ quy nguyên thủy và chứng minh rằng mọi hàm được định nghĩa như vậy đều tính được. Mục thứ ba xây dựng các vị từ và phép tìm kiếm bị chặn, và chứng tỏ rằng các mã của Chương 1 là đệ quy nguyên thủy. Mục thứ tư đưa ra một ngôn ngữ lập trình, LOOP, trong đó số lượt của mỗi vòng lặp được cố định khi vào vòng, và chứng minh rằng nó tính đúng các hàm đệ quy nguyên thủy. Mục thứ năm cho phép một phép đệ quy nhìn vào mọi giá trị trước đó. Mục thứ sáu nghiên cứu hàm Ackermann-Péter: nó tính được, và nó tăng nhanh hơn mọi hàm đệ quy nguyên thủy. Mục thứ bảy chứng minh cùng loại kết quả đó bằng một lập luận đường chéo, và rút ra bài học dẫn tới các hàm bộ phận của Chương 4. Gói Go `examples/F5/prec` tính giá trị các hạng thức đệ quy nguyên thủy và đếm các lời gọi, chạy các chương trình LOOP, và tính hàm Ackermann-Péter bằng một ngăn xếp. Với nó, bạn có thể tự kiểm tra mỗi con số trong bài.

## Mục tiêu

Sau chương này bạn có thể:

- xây dựng các hàm từ các hàm ban đầu bằng phép hợp và phép đệ quy nguyên thủy, và vẽ cây dẫn xuất của một hàm;
- chứng minh rằng một hàm hay một vị từ là đệ quy nguyên thủy bằng các quy tắc đóng: tổng và tích bị chặn, lượng từ bị chặn, định nghĩa theo trường hợp và cực tiểu hóa bị chặn;
- chứng tỏ rằng các số nguyên tố, số nguyên tố thứ $n$ và các mã của dãy ở Chương 1 là đệ quy nguyên thủy;
- viết các chương trình LOOP, và chuyển đổi giữa chương trình LOOP và định nghĩa đệ quy nguyên thủy theo cả hai chiều;
- định nghĩa một hàm bằng đệ quy theo toàn bộ giá trị trước, và quy nó về đệ quy nguyên thủy bằng các mã của dãy;
- tính các giá trị của hàm Ackermann-Péter bằng tay và bằng một ngăn xếp, chứng minh tính đơn điệu của nó, và chứng minh rằng nó tăng nhanh hơn mọi hàm đệ quy nguyên thủy;
- giải thích vì sao không danh sách tính được nào các hàm toàn phần chứa mọi hàm toàn phần tính được.

## Kiến thức cần có

Từ Chương 1 bạn cần các chương trình thanh ghi và các hàm tính được (@def:rgm-program, @def:rgm-computable), các macro của @prop:rgm-macro, các tập quyết định được (@def:rgm-decidable), hàm ghép cặp $\pi$ và các mã của dãy (@eq:rgm-pairing, @thm:rgm-sequence-coding). Từ F1 bạn cần phép quy nạp và các định nghĩa bằng đệ quy (@prop:recursion-unique). Hàm Ackermann của D12 (@def:dsu-ackermann) và phép mã hóa các công thức trong F2 (@def:inc-godel-number) xuất hiện bên cạnh các hàm của chương này, và chương này nhắc lại những gì nó dùng từ chúng.
