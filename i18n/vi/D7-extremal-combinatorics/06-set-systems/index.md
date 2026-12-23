---
title: "Hệ tập: Sperner, Erdős-Ko-Rado và Kruskal-Katona"
source: content/D7-extremal-combinatorics/06-set-systems/index.md
source_hash: "876fe6d5"
translator: agent
reviewed_by: ""
---

Bạn có thể chọn bao nhiêu tập con của một tập có bốn phần tử sao cho không tập nào được chọn chứa một tập khác được chọn? Sáu cặp là một cách chọn tốt. @fig:sset-opening cho thấy cả 16 tập con xếp thành năm tầng, và các cặp là tầng ở giữa. Liệu trộn khéo các tập nhỏ và các tập lớn có thể tốt hơn không?

::: figure fig:sset-opening {fig=d7-sset-opening width=1}
Cả 16 tập con của $\{1, 2, 3, 4\}$, với một tầng cho mỗi kích thước từ 0 đến 4. Một đoạn thẳng nối hai tập khi tập ở trên có thêm một phần tử. Các tầng có $1, 4, 6, 4, 1$ tập. Sáu cặp được đánh dấu là một họ lớn nhất trong đó không tập nào chứa một tập khác.
:::

Đây là câu hỏi đầu tiên trong ba câu hỏi về các họ tập hợp. Trong mỗi câu hỏi, một quy tắc giới hạn họ, và ta hỏi họ đó có thể lớn đến đâu. Quy tắc thứ hai là hai tập bất kỳ có một phần tử chung. Câu hỏi thứ ba đổi chiều. Một họ gồm $m$ tập có kích thước $k$ phủ nhiều tập có kích thước $k - 1$. Số tập được phủ có thể nhỏ đến đâu?

Cả ba câu hỏi đều có lời giải chính xác, với mọi kích thước của tập nền, và các họ tốt nhất đều dễ mô tả. Các chứng minh dùng ba công cụ mà bạn sẽ còn gặp lại. Công cụ thứ nhất là phép đếm hai cách dọc theo các xích hoặc các đường tròn. Công cụ thứ hai là một phân hoạch của tất cả các tập con thành các xích. Công cụ thứ ba là phép nén: ta thay đổi một họ từng bước cho đến khi nó có dạng đơn giản, và không bước nào làm nó xấu đi.

## Mục tiêu

Học xong chương này, bạn có thể:

- chặn kích thước của một họ không có quan hệ bao hàm bằng bất đẳng thức LYM, và nói được những họ nào là lớn nhất;
- chia tất cả các tập con của $[n]$ thành các xích đối xứng, và dùng một phân hoạch như vậy để đếm các tổng nằm gần nhau;
- chứng minh định lý Erdős, Ko và Rado bằng một đường tròn, và tìm họ lớn nhất không có phần tử chung;
- chứng minh định lý Kruskal và Katona bằng các phép nén, và đọc bóng nhỏ nhất của $m$ tập từ biểu diễn thác của $m$;
- tìm một tập bị tách hoàn toàn trong một họ lớn, và chặn số cạnh bên trong một tập đỉnh của hình lập phương;
- liệt kê các tập theo thứ tự colex bằng một vài phép toán trên các bit.

## Kiến thức cần có

Bạn cần các hệ số nhị thức và phép đếm hai cách từ D1, và [[power-set|tập lũy thừa]] từ F1. Từ D4 Chương 1, bạn cần bất đẳng thức cho các cặp tập (@eq:fmm-lym); nó cho một chứng minh thứ hai trong @sec:sset-sperner. Từ D4 Chương 8, bạn cần [[down-set|các tập dưới]] và một kết quả về hợp của các họ giao nhau (@prop:corr-kleitman-union). Một bài tập dùng cận tỉ số của D3 (@thm:gmx-ratio-bound). Không cần chương nào khác của tập sách này. Chương 7 và Chương 8 dùng các kết quả của chương này.
