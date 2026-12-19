---
title: "Máy phổ dụng và bài toán dừng"
source: content/F5-computability/06-halting-problem/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Chương 1 đã đánh số các chương trình thanh ghi, và Chương 4 đã mã hóa các lần chạy của chúng bằng số. Chương này biến các mã đó thành hai kết quả. Kết quả thứ nhất là khẳng định: một chương trình, chương trình phổ dụng, chạy mọi chương trình từ số của nó, nên một máy làm được công việc của tất cả. Kết quả thứ hai là phủ định: không có chương trình nào quyết định được một chương trình cho trước có dừng trên một đầu vào cho trước hay không. Cả hai đến từ cùng một ý tưởng, một chương trình đọc các chương trình như dữ liệu, và @fig:halt-opening cho thấy kết quả thứ hai suy ra như thế nào từ lập luận đường chéo của Cantor.

::: figure fig:halt-opening {fig=f5-halt-opening width=1.0}
Bảng dừng. Với mười hai số $e$ và cùng mười hai số $x$ đó, ô ở hàng $e$ và cột $x$ được tô khi $P_e$ dừng trên $x$ và để trống khi lần chạy không bao giờ kết thúc. Các ô với $x = e$ tạo thành đường chéo và được đóng khung. Hàng $D$ bên dưới được tô đúng ở những chỗ đường chéo trống. Một chương trình $D$ dừng trên $e$ đúng khi ô $(e, e)$ trống thì khác mọi hàng, trong mọi bảng như vậy, nên nó không phải là $P_e$ nào cả. Đó là chứng minh của @thm:halt-halting.
:::

Gói Go `examples/F5/univ` có chương trình phổ dụng, bộ biến đổi s-m-n và phép chạy đan xen, để mọi vết của chương có thể được chạy lại bằng gói này.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm số của một chương trình ngắn và chương trình của một số, và tạo ra nhiều chỉ số của một hàm;
- giải thích cách chương trình phổ dụng chạy một chương trình từ số của nó, và theo dõi vết của nó;
- phát biểu và chứng minh định lý s-m-n, và dùng nó để dựng chương trình từ chương trình;
- chứng minh rằng bài toán dừng không quyết định được, cả với $K$ lẫn với các cặp;
- chứng minh rằng hàm hải ly bận rộn cuối cùng vượt mọi hàm tính được toàn phần;
- liệt kê các đầu vào mà một chương trình dừng trên đó bằng cách chạy đan xen, và nói vì sao thứ tự hiển nhiên thất bại.

## Kiến thức cần có

Từ Chương 1, bạn cần phép đánh số các chương trình $P_e$ và $\varphi_e$ (@prop:rgm-numbering), các macro (@prop:rgm-macro) và lập luận đường chéo của @thm:rgm-uncomputable-exists. Từ Chương 2, bạn cần các hàm tính được trên từ (@def:turm-computable), @thm:turm-equivalence, các hàm hải ly bận rộn (@def:turm-busy-beaver) và @exr:turm-two-symbols-proof. Từ Chương 3, bạn cần các quy tắc đóng (@thm:prec-closure) và cách mã hóa dãy (@prop:prec-coding). Từ Chương 4, bạn cần dạng chuẩn Kleene (@thm:murec-normal-form), hàm bước (@thm:murec-step-primitive) và @thm:murec-recursive-computable.
