---
title: "Những điều phương pháp không đạt tới"
source: content/D4-probabilistic-method/11-derandomization/07-drnd-limits.md
source_hash: "464fe055"
translator: agent
reviewed_by: ""
---

Phương pháp cần một đại lượng dễ tính và không tăng. Một số chứng minh trong cuốn sách này không cho đại lượng nào như vậy.

## Bổ đề địa phương

Bổ đề địa phương của Chương 5 chỉ ra rằng các biến cố xấu có sự phụ thuộc hạn chế có thể cùng không xảy ra, ngay cả khi số trung bình các biến cố xấu lớn. Khi đó một trung bình có điều kiện của số đó không có ích gì. Thuật toán của Moser và Tardos trong Chương 5 tìm một điểm tốt bằng các lần sửa ngẫu nhiên [@mosertardos2010]. J. Beck đưa ra thuật toán đa thức tất định đầu tiên, với một điều kiện mạnh hơn nhiều so với điều kiện của bổ đề địa phương [@beck1991]. K. Chandrasekaran, N. Goyal và B. Haeupler đã làm cho thuật toán của Moser và Tardos trở thành tất định. Họ áp dụng phương pháp kỳ vọng có điều kiện cho bản ghi các lần sửa của nó, với một điều kiện mạnh hơn một chút so với điều kiện của bổ đề địa phương [@chandrasekarangoyalhaeupler2013].

## Định lý Spencer

Định lý Spencer (@thm:dsc-spencer) cho một phép tô màu $n$ tập trên $n$ điểm với độ lệch cỡ $\sqrt{n}$. Thuật toán của @thm:drnd-set-balancing chỉ đạt $\sqrt{2 n \ln(2n)}$. Các thuật toán của Chương 10 đạt cỡ $\sqrt{n}$ là các bước đi ngẫu nhiên (@sec:dsc-algorithms). N. Bansal và J. Spencer đã làm cho thuật toán bước đi ngẫu nhiên của Bansal [@bansal2010] trở thành tất định [@bansalspencer2013]. Sau đó A. Levy, H. Ramadas và T. Rothvoss tìm ra một thuật toán tất định khác. Họ thay bước đi ngẫu nhiên bằng các bước được chọn với các trọng số đóng vai trò một hàm ước lượng bi quan [@levyramadasrothvoss2017].

## Tính ngẫu nhiên như một tài nguyên

Chưa có quy tắc tổng quát nào biến mọi thuật toán ngẫu nhiên thời gian đa thức thành thuật toán tất định thời gian đa thức. Câu hỏi này thuộc về D14 Độ phức tạp tính toán, và D15 Thuật toán ngẫu nhiên nghiên cứu các thuật toán ngẫu nhiên như một chủ đề riêng. Các không gian mẫu có tính chất yếu hơn tính độc lập $k$-bộ và có ít điểm hơn nhiều là một phần của lý thuyết đó.

Chương 12 chuyển sang các ngưỡng: một tính chất của một cấu trúc ngẫu nhiên xuất hiện đột ngột khi một tham số tăng.

::: check chk:drnd-limits
1. Tại sao trung bình có điều kiện của số biến cố xấu không giúp được gì khi cần đến bổ đề địa phương?
2. Nêu một kết quả của Chương 10 mà @thm:drnd-set-balancing không làm cho trở thành tất định.
3. Thuật toán của Levy, Ramadas và Rothvoss dùng công cụ nào của chương này?
:::
