---
title: "Ghi chú"
source: content/N13-harmonic-analysis/03-hilbert-transform/notes.md
source_hash: "3e5df9e3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các ma trận $\frac{1}{i - j}$ và $\frac{1}{i + j}$ mang tên Hilbert, người đã nghiên cứu các dạng bị chặn theo vô hạn biến [@hilbert1906]. Schur đưa ra một chứng minh mới rằng cả hai bị chặn, và chỉ ra rằng $\pi$ là hằng số tốt nhất cho $\frac{1}{i + j}$ [@schur1911]. Kolmogorov chứng minh cận yếu cho hàm liên hợp năm 1925 [@kolmogorov1925]. Chứng minh của ông là gián tiếp. Nếu không có hằng số nào, thì một tổng các hàm thích hợp sẽ mâu thuẫn với một định lý của Privalov. Theo định lý này, hàm liên hợp có giới hạn hầu khắp nơi trên biên. Chứng minh bằng các hàm giải tích trong @exr:hht-kolmogorov-proof là một chứng minh khác. M. Riesz công bố định lý của mình năm 1928, cho hàm liên hợp và cho đường thẳng [@riesz1928]. Chứng minh của ông dùng các lũy thừa của các hàm giải tích. Cuốn sách của Titchmarsh trình bày đầy đủ lý thuyết trên đường thẳng [@titchmarsh1937]. Bất đẳng thức Cotlar ra đời năm 1955 [@cotlar1955], và quy luật chính xác cho các hàm chỉ thị là của Stein và Weiss [@steinweiss1959]. Pichorides tìm ra các hằng số tốt nhất của định lý Riesz năm 1972 [@pichorides1972].

Rademacher [@rademacher1922] và Menshov [@menshov1923] chứng minh định lý về các chuỗi trực giao. Năm 1923 Kolmogorov dựng một hàm khả tích có chuỗi Fourier phân kỳ hầu khắp nơi [@kolmogorov1923]. Năm 1966 Carleson chứng minh rằng điều này không thể xảy ra trong $L^2$ [@carleson1966], và Hunt mở rộng kết quả cho $p > 1$ [@hunt1968]. Fefferman [@fefferman1973] cùng Lacey và Thiele [@laceythiele2000] đưa ra các chứng minh mới.

## Đi tiếp từ đây

Cách chia thành một phần tốt và một phần xấu, các phép cắt và bất đẳng thức Cotlar trở lại trong Chương 4 cho các nhân trong $\mathbb{R}^n$. Chương 5 dùng các cận của $S_R$ để chia các tần số thành các khối nhị phân. Trong Chương 7, $H$ ánh xạ $L^\infty$ vào không gian các hàm có dao độ trung bình bị chặn, và điều này hoàn thiện @cor:hht-exponential. Trong Chương 9 các hàm trọng thay thế độ đo Lebesgue.

## Sách khác

Trong [@duoandikoetxea2001, Chapter 3] và [@grafakos2014, Section 5.1] có biến đổi trên đường thẳng. Trong [@katznelson2004, Chapter III] có hàm liên hợp trên đường tròn, và [@titchmarsh1937, Chapter V] trình bày các biến đổi Hilbert bằng các phương pháp cổ điển.

Mathlib chưa có biến đổi Hilbert [@mathlib2026]. Nó có các nhân tử Fourier cho các phân bố ôn hòa, nên có thể định nghĩa toán tử trên $L^2$ ở đó. Các định lý của chương này chưa có trong Mathlib.
