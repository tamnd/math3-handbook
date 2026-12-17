---
title: "Thuật toán là gì: máy thanh ghi"
source: content/F5-computability/01-register-machines/index.md
source_hash: "be05b7ae"
translator: agent
reviewed_by: ""
---

Phương pháp của Euclid tìm ước chung lớn nhất của hai số bất kỳ, và các bảng chân trị của F2 quyết định xem một công thức bất kỳ của logic mệnh đề có là hằng đúng hay không. Năm 1928, Hilbert đòi hỏi một phương pháp cùng loại cho toàn bộ logic bậc nhất: một phương pháp nhận một công thức và quyết định, sau hữu hạn bước, xem nó có hằng đúng logic hay không. Năm 1936, Church và Turing trả lời rằng không có phương pháp nào như vậy. Nhưng “không có phương pháp nào” là một mệnh đề về mọi phương pháp, và để chứng minh nó ta cần một định nghĩa chính xác của một phương pháp. Định nghĩa đó nên là gì? @fig:rgm-opening cho thấy câu trả lời của chương này khi hoạt động: một máy với vài thanh ghi chứa các số, và một chương trình gồm bảy lệnh cộng hai số $3$ và $2$.

::: figure fig:rgm-opening {fig=f5-rgm-opening width=1.0}
Chương trình Add của @prop:rgm-add, và lần chạy của nó trên đầu vào $3, 2$. Mỗi hàng là một cấu hình: bước $t$, số thứ tự $\ell$ của lệnh tiếp theo và các thanh ghi $R_0$, $R_1$, $R_2$. Một ô tô đậm là một thanh ghi mà bước cuối cùng đã thay đổi. Sau $17$ bước, máy tới lệnh halt, với $5 = 3 + 2$ trong $R_0$.
:::

Chương này xây dựng mô hình tính toán đầu tiên của tập sách, máy thanh ghi. Một chương trình là một danh sách được đánh số gồm ba loại lệnh: cộng $1$ vào một thanh ghi, trừ $1$ khỏi một thanh ghi hoặc nhảy nếu nó chứa $0$, và dừng. Một chương trình tính một hàm bộ phận, một hàm có thể không xác định ở những chỗ chương trình chạy mãi mãi. Với các macro để sao chép và để gọi các chương trình khác, máy tính được tổng, tích, thương và số dư của số học phổ thông. Với các mã cho các cặp, các dãy hữu hạn và các xâu, các số là tất cả dữ liệu mà máy cần. Một tập là quyết định được khi một chương trình tính hàm chỉ thị của nó. Mục cuối cùng đếm: có đếm được chương trình và không đếm được hàm, nên phần lớn các hàm không tính được, và một lập luận đường chéo chỉ ra một hàm như vậy. Gói Go `examples/F5/regm` chạy mọi chương trình của chương và in ra các vết chạy của chúng, để bạn có thể tự kiểm tra từng con số trong bài.

## Mục tiêu

Học xong chương này, bạn có thể:

- giải thích một định nghĩa chính xác của thuật toán phải cho ta những gì, và vì sao cần nó để chứng minh rằng một bài toán không có thuật toán;
- chạy một chương trình thanh ghi bằng tay, viết các cấu hình của nó thành một vết chạy, và nói khi nào một lần chạy dừng hay lặp lại;
- nói khi nào một chương trình tính một hàm bộ phận, và viết các chương trình cho phép cộng, phép nhân, phép trừ cắt cụt và phép chia có dư, cùng với số bước của chúng;
- dùng các macro goto, clear, copy và call, và khai triển chúng thành các lệnh thường;
- mã hóa các cặp, các dãy hữu hạn và các xâu bằng các số, và tính các mã và các phần của chúng bằng chương trình;
- chứng minh rằng các tập quyết định được đóng với phép lấy phần bù, phép hợp và phép giao;
- đánh số các chương trình, và chứng minh bằng phép đếm và bằng một lập luận đường chéo rằng có những hàm không tính được.

## Kiến thức cần có

Từ F1 bạn cần hàm, dãy và quy nạp, các tập đếm được và phép ghép cặp $\pi(m, n) = T(m + n) + n$ (@prop:card-pairing), các dãy hữu hạn của một tập đếm được (@prop:card-finite-sequences) và lập luận đường chéo của Cantor (@thm:cantor-diagonal). Từ F2 bạn cần các bảng chân trị của logic mệnh đề (@alg:plf-truth-table), các số Gödel của các xâu (@def:inc-godel-number), và các từ không hình thức “quyết định được” và “liệt kê được” ở cuối Chương 11, cùng với định lý Church (@cor:inc-church). Chương này không dùng gì khác từ F2.
