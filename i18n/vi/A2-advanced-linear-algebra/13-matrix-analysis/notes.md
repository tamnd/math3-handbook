---
title: Ghi chú
source: content/A2-advanced-linear-algebra/13-matrix-analysis/notes.md
source_hash: "22257931"
translator: agent
reviewed_by: ""
---

## Lịch sử

O. Perron chứng minh định lý của ông cho các ma trận dương năm 1907, trong một nghiên cứu về liên phân số [@perron1907]. G. Frobenius mở rộng nó cho các ma trận không âm bất khả quy năm 1912 và tìm ra dạng của trường hợp tuần hoàn [@frobenius1912]. Chứng minh của @sec:man-perron-frobenius, với hàm $r(x)$, theo L. Collatz [@collatz1942] và H. Wielandt [@wielandt1950]. A. Markov đưa ra các xích của ông năm 1906, và cuốn sách của E. Seneta [@seneta2006] kể lại hai hướng này đã gặp nhau ra sao.

S. Gershgorin công bố các đĩa của ông năm 1931 [@gershgorin1931]. Tính khả nghịch của một ma trận trội đường chéo ngặt có từ trước đó; nó thường được gọi là định lý Lévy và Desplanques, theo các bài báo của thập niên 1880. F. Bauer và C. Fike chứng minh chặn của họ năm 1960 [@bauerfike1960], vào thời điểm máy tính làm cho câu hỏi về sự di chuyển của trị riêng trở thành vấn đề thực tế. H. Weyl chứng minh các bất đẳng thức của ông năm 1912, trong một bài báo về trị riêng của phương trình vi phân [@weyl1912]. E. Fischer đưa ra dạng min-max năm 1905 [@fischer1905], và R. Courant dùng nó cho các toán tử vi phân năm 1920 [@courant1920]. Việc phân tích sai số làm tròn và số điều kiện phát triển từ công trình của A. Turing và J. von Neumann trong thập niên 1940 và của J. Wilkinson sau họ; cuốn sách của N. Higham [@higham2002] là tài liệu chuẩn.

## Đi tiếp từ đây

Chương 14 dùng các chặn của @sec:man-perturbation để đánh giá thuật toán, và tính xen kẽ của @cor:man-interlacing để giải thích phương pháp Lanczos. Trong N2 và trong giải tích hàm, bán kính phổ và chuỗi Neumann của @prop:man-neumann dùng được cho các toán tử bị chặn trên không gian Banach, và @thm:man-gelfand trở thành một định lý về đại số Banach. Vectơ Perron của một ma trận liên kết lớn là PageRank của các trang web. Trong các mô hình dân số, nghiệm Perron của một ma trận Leslie là tốc độ tăng trưởng. Khe phổ của @sec:man-markov là điểm khởi đầu của lý thuyết đồ thị giãn nở và thời gian trộn [@levin2017]. @exr:man-huang cho thấy một lập luận xen kẽ ngắn có thể đi xa đến đâu.

## Sách khác

Cuốn *Matrix Analysis* của R. Horn và C. Johnson [@hornjohnson2013] là tài liệu tham khảo chuẩn cho toàn bộ chương này và nhiều hơn nữa. Higham [@higham2002] bàn sâu về sai số của tính toán. Seneta [@seneta2006] trình bày ma trận không âm và xích Markov cùng nhau, kèm theo lịch sử.
