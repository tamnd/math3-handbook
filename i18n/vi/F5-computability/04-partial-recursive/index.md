---
title: "Hàm đệ quy bộ phận và luận đề Church-Turing"
source: content/F5-computability/04-partial-recursive/index.md
source_hash: "5ebdb9f5"
translator: agent
reviewed_by: ""
---

Chương 3 kết thúc bằng một bài học: một lớp các hàm toàn phần mà một thuật toán liệt kê được thì bỏ sót một hàm toàn phần tính được nào đó. Chương này đi theo lối thoát. Nó thêm một quy tắc nữa vào các quy tắc của Chương 3, một phép tìm kiếm không bị chặn: số $y$ nhỏ nhất với $f(x, y) = 0$. Phép tìm kiếm có thể không bao giờ dừng, nên các hàm mà nó cho là hàm bộ phận, giống như các hàm mà các chương trình thanh ghi tính. Chúng là các hàm đệ quy bộ phận, còn được gọi là các hàm μ-đệ quy.

Định lý chính nói rằng các hàm đệ quy bộ phận đúng là các hàm tính được của Chương 1. Một chiều dịch mỗi hạng thức đệ quy thành một chương trình thanh ghi. Chiều kia mã hóa mỗi lần chạy của một chương trình bằng một số, và tìm lần chạy bằng một phép tìm kiếm. Cùng với Chương 2, điều này khép kín một vòng các phép mô phỏng, được vẽ trong @fig:murec-opening: các máy thanh ghi, các máy Turing và các hàm đệ quy bộ phận tính cùng các hàm bộ phận. Chương 5 thêm phép tính λ vào vòng này.

::: figure fig:murec-opening {fig=f5-murec-opening width=1.0}
Vòng các phép mô phỏng. Một mũi tên từ một mô hình tới một mô hình khác nghĩa là mọi hàm bộ phận được tính trong mô hình thứ nhất đều được tính trong mô hình thứ hai. Mũi tên nêu tên kết quả chứng minh điều đó: @thm:turm-simulates-regm và @thm:turm-regm-simulates của Chương 2, @thm:murec-recursive-computable và @thm:murec-normal-form của chương này. Các mũi tên nét đứt tới và từ phép tính λ được chứng minh ở Chương 5.
:::

Sự trùng khớp của nhiều mô hình như vậy, được định nghĩa theo những cách khác nhau như vậy, là bằng chứng chính cho luận đề Church-Turing: các hàm tính được của Chương 1 đúng là các hàm mà một thuật toán nào đó tính. Luận đề này không phải là một định lý, và chương này nói nó khẳng định gì, điều gì ủng hộ nó, và phần còn lại của tập sách dùng nó ra sao.

Mục thứ nhất định nghĩa phép tìm kiếm, và mục thứ hai định nghĩa các hàm đệ quy bộ phận, cùng với các quy tắc hợp các hàm bộ phận. Mục thứ ba dịch các hạng thức đệ quy thành các chương trình thanh ghi. Mục thứ tư mã hóa các cấu hình của một máy thanh ghi bằng các số và chứng minh rằng một bước là đệ quy nguyên thủy. Sau đó nó chứng minh định lý dạng chuẩn của Kleene: mọi hàm tính được đều là $U(\mu s \, T(e, x, s))$ với $T$ và $U$ đệ quy nguyên thủy cố định. Mục thứ năm rút ra từ đó sự tương đương của các mô hình, và mục thứ sáu phát biểu luận đề Church-Turing. Mục thứ bảy đọc cùng các kết quả đó trong Mathlib. Gói Go `examples/F5/mu` tính giá trị các hạng thức đệ quy bộ phận với một ngân sách, dịch chúng thành các chương trình thanh ghi, và tính $T$ và $U$ trên các mã của các lần chạy. Với nó, bạn có thể tự kiểm tra các con số của chương.

## Mục tiêu

Sau chương này bạn có thể:

- tính giá trị một phép cực tiểu hóa, và nhận ra khi nào nó không xác định, cả vì không tìm được $y$ nào lẫn vì phép tìm kiếm gặp một giá trị không xác định;
- chứng minh rằng một hàm là đệ quy bộ phận, và hợp các hàm bộ phận với các miền xác định đúng;
- dịch một hạng thức đệ quy bộ phận thành một chương trình thanh ghi, và giải thích từng khối;
- mã hóa một cấu hình của một máy thanh ghi và cả một lần chạy bằng các số, và kiểm tra một lần chạy bằng vị từ $T$ của Kleene;
- chứng minh định lý dạng chuẩn của Kleene, và kết luận rằng một phép tìm kiếm không bị chặn là đủ;
- phát biểu sự tương đương của các máy thanh ghi, các máy Turing và các hàm đệ quy bộ phận, và dùng nó để chuyển giữa các mô hình;
- phát biểu luận đề Church-Turing, nói điều mà nó không khẳng định, và dùng nó theo cách tập sách này dùng.

## Kiến thức cần có

Từ Chương 1 bạn cần các hàm bộ phận và ký hiệu $\simeq$ (@def:rgm-partial-function), các hàm tính được (@def:rgm-computable), các cấu hình và các lần chạy (@def:rgm-configuration), các macro (@prop:rgm-macro) và phép đánh số các chương trình (@prop:rgm-numbering). Từ Chương 2 bạn cần @thm:turm-equivalence. Từ Chương 3 bạn cần các hàm đệ quy nguyên thủy (@def:prec-primitive-recursive), các quy tắc đóng cùng với cực tiểu hóa bị chặn (@thm:prec-closure, @def:prec-bounded-minimization) và phép mã hóa các dãy (@prop:prec-coding).
