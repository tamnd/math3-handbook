---
title: "Ghi chú"
source: content/C5-data-analysis/09-spectral-clustering/notes.md
source_hash: "3bc792e6"
translator: agent
reviewed_by: ""
---

## Lịch sử

W. Zachary quan sát một câu lạc bộ karate của một trường đại học trong ba năm, cho đến khi nó tách thành hai câu lạc bộ [@zachary1977]. Ông ghi lại các mối quan hệ giữa 34 thành viên và dự đoán sự chia tách bằng một lát cắt nhỏ nhất giữa huấn luyện viên và người quản lý. Lát cắt của ông xếp mọi thành viên trừ một người, thành viên 9, vào câu lạc bộ mà họ đã gia nhập. Dữ liệu của @sec:spc-opening là của ông.

W. Donath và A. Hoffman đề xuất năm 1973 việc phân hoạch một đồ thị bằng các vectơ riêng của nó, và họ chặn lát cắt bằng các trị riêng [@donath1973]. Cùng năm đó M. Fiedler gọi trị riêng thứ hai của ma trận Laplace là độ liên thông đại số của đồ thị [@fiedler1973]. J. Cheeger chứng minh năm 1970 rằng hằng số đẳng chu của một đa tạp Riemann compact chặn dưới trị riêng khác không đầu tiên của toán tử Laplace của nó [@cheeger1970]. N. Alon và V. Milman chứng minh các bất đẳng thức kiểu này cho đồ thị năm 1985 [@alon1985]. A. Sinclair và M. Jerrum dùng độ dẫn năm 1989 để chặn tốc độ trộn của một xích Markov, bằng bất đẳng thức của @thm:spc-cheeger cho ma trận chuyển [@sinclair1989]. F. Chung xây dựng lý thuyết của ma trận Laplace chuẩn hóa trong cuốn sách năm 1997 của bà [@chung1997].

J. Shi và J. Malik đưa ra lát cắt chuẩn hóa năm 2000 để phân đoạn ảnh, với các vectơ riêng của $L_{\mathrm{rw}}$ làm bài toán nới lỏng của nó [@shimalik2000]. A. Ng, M. Jordan và Y. Weiss đề xuất thuật toán của @alg:spc-njw năm 2002, và họ giải thích sự thành công của nó bằng trường hợp lý tưởng và một cận nhiễu loạn [@ngjordanweiss2002]. U. von Luxburg so sánh ba ma trận Laplace và ba loại đồ thị trong bài hướng dẫn năm 2007 của bà [@vonluxburg2007].

## Đi tiếp từ đây

Chương 11 của tập này đọc các trọng số Gauss như một nhân. Tập C12 Toán học của học máy dùng ma trận Laplace của đồ thị cho việc học trên đồ thị và học với ít nhãn.

## Sách khác

F. Chung [@chung1997] chứng minh bất đẳng thức Cheeger và nhiều cận khác cho ma trận Laplace chuẩn hóa, với bước ngẫu nhiên là ứng dụng chính. U. von Luxburg [@vonluxburg2007] cho một khảo sát ngắn về phân cụm phổ, với ba cách suy ra nó từ lát cắt, bước ngẫu nhiên và lý thuyết nhiễu loạn, cùng những lời khuyên thực hành về cách chọn đồ thị.
