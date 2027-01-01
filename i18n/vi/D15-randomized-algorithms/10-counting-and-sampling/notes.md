---
title: "Ghi chú"
source: content/D15-randomized-algorithms/10-counting-and-sampling/notes.md
source_hash: "a797391f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Valiant định nghĩa lớp #P năm 1979 và chứng minh rằng vĩnh thức của một ma trận gồm các số không và số một là #P-đầy đủ [@valiant1979; @jerrum2003, Theorem 2.2]. Vậy việc đếm các cặp ghép hoàn hảo của một đồ thị hai phía là khó, dù việc tìm một cặp ghép như vậy là dễ. Karp và Luby đưa ra bộ ước lượng của @sec:cntg-karp-luby cho các công thức ở dạng chuẩn tuyển và cho các hợp của các tập, và bài báo trên tạp chí của họ cùng với Madras trình bày nó đầy đủ [@karplubymadras1989]. Năm 1986, Jerrum, Valiant và Vazirani chứng minh rằng với các bài toán tự quy dẫn, đếm gần đúng và lấy mẫu gần đều là tương đương [@jerrumvaliantvazirani1986; @jerrum2003, Section 3.2]. Jerrum chứng minh cận cho các cách tô màu với $q > 2\Delta$ mà @thm:cntg-colourings dùng [@jerrum1995]. Năm 1991, Dyer, Frieze và Kannan đưa ra sơ đồ xấp xỉ đầu tiên cho thể tích của một vật thể lồi [@dyerfriezekannan1991; @jerrum2003, Chapter 6]. Năm 1961, Kasteleyn đếm các cách lát domino của một bàn cờ [@kasteleyn1961].

## Các phiên bản chúng tôi đã đọc

- Với [@jerrum2003], chúng tôi đọc bản PDF của cuốn sách năm 2003. Chúng tôi trích dẫn Định lý 1.11, Bổ đề 1.13 và Định lý 1.14 cho phương pháp của Kasteleyn, và Định lý 2.2 cho định lý của Valiant. Chúng tôi trích dẫn Nhận xét 3.2 cho vai trò khác nhau của $\varepsilon$ và $\delta$, và Mục 3.2 cho định lý của Jerrum, Valiant và Vazirani. Chúng tôi trích dẫn Mệnh đề 3.4 cho phép quy dẫn việc đếm các cặp ghép về việc lấy mẫu. Chúng tôi trích dẫn Hệ quả 4.6 cho các cách tô màu, và Chương 6 và Mục 6.7 cho thể tích. Về độ khó của việc đếm gần đúng, chúng tôi trích dẫn Sự kiện 7.3, Nhận xét 7.4, Sự kiện 7.5, Mệnh đề 7.7, Định lý 7.9 và Mệnh đề 7.11.
- Mệnh đề 3.4 của Jerrum dùng cùng dung sai $\varepsilon/(6m)$ như @thm:cntg-jvv-counting nhưng chỉ dùng $\lceil 74 m/\varepsilon^2 \rceil$ mẫu cho mỗi tỉ số. Hằng số $1152$ của chúng tôi đến từ một cách đếm thô hơn qua @thm:cntg-product-estimator, và chúng tôi chọn cách này để có một chứng minh ngắn hơn.
- Với [@dyerfriezekannan1991] và [@stockmeyer1983], chúng tôi chỉ đọc các tóm tắt.
- Chúng tôi không có được [@valiant1979], [@jerrumvaliantvazirani1986], [@karplubymadras1989], [@kasteleyn1961] và [@jerrum1995]. Chúng tôi trích dẫn chúng theo những gì [@jerrum2003] và Chương 9 nói về chúng.
- Với [@openai2026contsample] và [@openai2026contfpras], chúng tôi đọc các tệp PDF ngày 24 tháng 9 năm 2026 trong kho lưu trữ của OpenAI: các tóm tắt, các phát biểu của Định lý 1.1 và các trang đầu tiên của phần mở đầu.

## Hai bản thảo

Bản thảo thứ nhất của @sec:cntg-known, về việc lấy mẫu chính xác, làm việc với các bảng số nguyên không âm có $m$ hàng, $n$ cột, các tổng hàng $r$ và các tổng cột $c$, tất cả đều được viết ở hệ nhị phân. Định lý 1.1 của nó có hai phần. Một bộ lấy mẫu chạy trong một thời gian bị chặn cho, với mỗi số nguyên $k \ge 1$, một bảng có phân phối cách phân phối đều không quá $2^{-k}$ theo khoảng cách biến phân toàn phần, trong thời gian đa thức theo $m$, $n$, $\log_2(N + 1)$ và $k$. Một bộ lấy mẫu thứ hai cho một bảng đều chính xác, dừng với xác suất $1$, và có thời gian chạy kỳ vọng đa thức theo $m$, $n$ và $\log_2(N + 1)$. Phần thứ nhất là một bộ lấy mẫu gần đều thời gian đa thức đầy đủ theo nghĩa của @def:cntg-fpaus. Các tác giả nói rằng các số mũ của họ được cố ý để lớn, và bộ lấy mẫu chính xác có một nhánh hiếm thực hiện một phép tính vét cạn [@openai2026contsample].

Bản thảo thứ hai, về việc đếm, thêm một cận trên $b_{ij}$ cho mỗi phần tử, và cho phép $b_{ij} = 0$ để cấm một phần tử. Định lý 1.1 của nó tuyên bố một thuật toán ngẫu nhiên hóa cho dữ liệu và các số hữu tỉ $\varepsilon, \delta \in (0, 1)$. Thuật toán cho ra một ước lượng nằm trong phạm vi thừa số $1 \pm \varepsilon$ với xác suất ít nhất là $1 - \delta$, và nó cho ra $0$ khi không có bảng nào. Một đa thức theo độ dài $L$ của đầu vào, $1/\varepsilon$ và $\ln(1/\delta)$ chặn số phép toán bit của nó trong mọi lần chạy. Nó chỉ dùng các bit ngẫu nhiên cân đối và không dùng lời sấm nào cho việc đếm hay lấy mẫu [@openai2026contfpras].

## Đi tiếp từ đây

D14 Chương 7 định nghĩa các sơ đồ xấp xỉ và lớp #P, và chương đó chứng minh sơ đồ của Karp và Luby ở dạng dùng đồng xu cân đối.

## Sách khác

Các bài giảng của Jerrum [@jerrum2003] là nguồn chính của chương này. Chương 3 trình bày sự tương đương của việc đếm và việc lấy mẫu, Chương 4 trình bày các cách tô màu, Chương 5 trình bày các cặp ghép và Chương 7 trình bày độ khó của việc đếm gần đúng.

Mathlib có `PMF` và `PMF.map`, là các kiểu đúng cho phân phối của một bộ lấy mẫu, và cận `ProbabilityTheory.HasSubgaussianMGF.measure_sum_ge_le_of_iIndepFun` thuộc loại Hoeffding cho các tổng của các biến độc lập; cận này chứng minh mẹo trung vị. Chúng tôi đã kiểm tra các tên này ở phiên bản được ghim [@mathlib2026]. Chúng tôi không tìm thấy bộ ước lượng tích hay một định lý về các bài toán tự quy dẫn trong đó.
