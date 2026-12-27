---
title: "Ghi chú"
source: content/C7-combinatorial-optimization/11-semidefinite/notes.md
source_hash: "c24f4ce1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Delorme và Poljak nghiên cứu một cận cho lát cắt lớn nhất từ các trị riêng. Họ chọn hiệu chỉnh tốt nhất trên đường chéo của ma trận Laplace [@delormepoljak1993]. Đây là bài toán đối ngẫu của Mục 11.2 nói bằng lời khác.

Sahni và Gonzalez đưa ra một phương pháp có tỉ số $\frac12$ vào năm 1976 [@sahnigonzalez1976]. Mặt phẳng ngẫu nhiên là của Goemans và Williamson. Họ tìm ra nó năm 1994 và công bố đầy đủ năm 1995, cùng với kết quả về các mệnh đề tuyển có hai literal [@goemanswilliamson1995]. Đó là lần đầu tiên một bài toán quy hoạch nửa xác định được dùng cho tỉ số của một thuật toán xấp xỉ. Mahajan và Ramesh cho thấy cách thay mặt phẳng ngẫu nhiên bằng một phép tính [@mahajanramesh1999].

Bổ đề về tích của các phần tử là của Schur [@schur1911]. Nesterov dùng nó cùng với arcsin để có $\frac2\pi$ cho mọi ma trận nửa xác định dương [@nesterov1998]. Alon và Naor đưa ra các ví dụ mà ở đó ngay cả các dấu tốt nhất cũng không đạt nhiều hơn trong giới hạn, và họ đi tiếp đến các ma trận tổng quát [@alonnaor2006]. Về chính mặt phẳng ngẫu nhiên, xem @exr:sdpr-two-over-pi. Cận cho hạng được Barvinok [@barvinok1995] và Pataki [@pataki1998] tìm ra. Karger, Motwani và Sudan đưa ra các phép tô màu vectơ [@kargermotwanisudan1998].

Các đồ thị mà với chúng cận này xấu đến mức tối đa là của Feige và Schechtman [@feigeschechtman2002]. Các giới hạn cho mọi thuật toán là của Håstad [@hastad2001] và, dưới giả thuyết của Khot [@khot2002], của Khot, Kindler, Mossel và O'Donnell [@khotkindlermosselodonnell2007].

## Đi tiếp từ đây

Chương 12 trở lại với các bài toán quy hoạch tuyến tính, cho bài toán người bán hàng.

Ba bài viết của OpenAI vào tháng 9 năm 2026 thuộc chủ đề này. Chúng tôi xem lại chúng vào ngày 27 tháng 12 năm 2026. Cả ba đều là các tuyên bố chưa qua bình duyệt, và không định lý nào của chương này dùng đến chúng. Một bài ngày 23 tháng 9 tuyên bố có một chứng minh cho giả thuyết trò chơi duy nhất [@openai2026av]. Một bài thứ hai cùng ngày tuyên bố rằng không thuật toán đa thức nào cho lát cắt lớn nhất có hằng số tốt hơn $\alpha_{\mathrm{GW}}$ nếu P $\neq$ NP, không cần giả thuyết đó [@openai2026ay]. Một bài ngày 24 tháng 9 tuyên bố rằng việc tô màu một đồ thị có một cách tô ba màu là NP-khó, với mỗi số màu cho phép cố định [@openai2026ax]. Điều này sẽ không mâu thuẫn với @thm:sdpr-coloring, vì số màu trong định lý đó tăng theo đồ thị.

## Sách khác

[@williamsonshmoys2011, Chapter 6] trình bày lát cắt lớn nhất, các dạng toàn phương, phân cụm theo tương quan (correlation clustering) và các cách tô màu bằng mặt phẳng ngẫu nhiên. [@vazirani2001, Chapter 26] có lát cắt lớn nhất và các mệnh đề tuyển có hai literal. Về các bài toán quy hoạch nửa xác định như một phần của tối ưu lồi, xem [@boyd2004] và bài tổng quan [@vandenberghe1996].

Mathlib có các ma trận nửa xác định dương dưới tên `Matrix.PosSemidef`, các bảng tích trong dưới tên `Matrix.gram` và góc giữa hai vectơ dưới tên `InnerProductGeometry.angle` [@mathlib2026]. Bổ đề Schur là `Matrix.PosSemidef.hadamard`. Theo những gì chúng tôi tìm thấy, Mathlib không có bài toán quy hoạch nửa xác định và không có siêu phẳng ngẫu nhiên. @exr:sdpr-lean-gram chứng minh nửa đầu của @prop:sdpr-gram.
