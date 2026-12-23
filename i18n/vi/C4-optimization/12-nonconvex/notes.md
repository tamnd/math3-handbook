---
title: "Ghi chú"
source: content/C4-optimization/12-nonconvex/notes.md
source_hash: "6c996466"
translator: agent
reviewed_by: ""
---

## Lịch sử

B. T. Polyak chứng minh năm 1963 rằng phương pháp hạ gradient hội tụ tuyến tính khi gradient chặn được khoảng cách tới giá trị nhỏ nhất, tức là bất đẳng thức của @sec:ncvx-pl [@polyak1963]. Cùng năm đó S. Łojasiewicz chứng minh bất đẳng thức mang tên ông cho các hàm giải tích thực, trong một nghiên cứu về các dòng gradient của những hàm như vậy [@lojasiewicz1963]. K. Kurdyka mở rộng nó năm 1998 cho các hàm định nghĩa được trong một cấu trúc o-minimal [@kurdyka1998]. H. Karimi, J. Nutini và M. Schmidt so sánh năm 2016 bất đẳng thức PL với các điều kiện khác cho tốc độ tuyến tính mà không cần tính lồi mạnh, và thấy nó thuộc loại yếu nhất [@karimi2016]. P.-A. Absil, R. Mahony và B. Andrews dùng bất đẳng thức Łojasiewicz năm 2005 để chứng minh rằng các điểm lặp của các phương pháp giảm hội tụ với các hàm giải tích [@absil2005].

S. A. Piyavskii [@piyavskii1972] và B. O. Shubert [@shubert1972] tìm ra phương pháp răng cưa cho các hàm Lipschitz một cách độc lập năm 1972. A. H. Land và A. G. Doig đề xuất nhánh và cận năm 1960 cho các bài toán quy hoạch nguyên [@land1960]. K. G. Murty và S. N. Kabadi chỉ ra năm 1987 rằng ngay cả câu hỏi địa phương cũng khó: quyết định xem một điểm có phải là điểm cực tiểu địa phương của một bài toán quy hoạch toàn phương, hay của một đa thức bậc bốn, hay không là NP-khó [@murty1987].

P. Baldi và K. Hornik nghiên cứu mặt sai số của các mạng nơ-ron tuyến tính năm 1989 và chứng minh rằng nó không có cực tiểu địa phương xấu [@baldi1989]. Sự quan tâm đến điểm yên ngựa quay trở lại cùng với học máy. R. Ge, F. Huang, C. Jin và Y. Yuan chứng minh năm 2015 rằng hạ gradient ngẫu nhiên có thêm nhiễu thoát khỏi các điểm yên ngựa ngặt trong thời gian đa thức [@ge2015]. J. D. Lee và các đồng tác giả chỉ ra năm 2016 rằng các điểm xuất phát ngẫu nhiên tránh được các điểm yên ngựa ngặt [@lee2016], và S. S. Du và các đồng tác giả chỉ ra rằng việc thoát có thể mất thời gian mũ [@du2017]. C. Jin và các đồng tác giả chứng minh năm 2017 rằng hạ gradient có nhiễu loạn thoát ra với số bước gần như không phụ thuộc vào số chiều [@jin2017]. Y. Carmon và các đồng tác giả chứng minh các cận dưới tương ứng cho các phương pháp bậc nhất [@carmon2020]. J. Sun, Q. Qu và J. Wright [@sun2018] cùng R. Ge, J. D. Lee và T. Ma [@ge2016] chứng minh rằng bài toán khôi phục pha và bài toán điền khuyết ma trận là lành tính.

## Đi về đâu

Mục cuối của chương nêu tên các tập sau: C5 cho thành phần chính và hồi quy, C7 cho quy hoạch nguyên, và tập về học máy cho việc huấn luyện mạng nơ-ron.

## Các sách khác

Y. Nesterov [@nesterov2018, Section 1.1] chứng minh cận dưới cho bài toán cực tiểu toàn cục các hàm Lipschitz trên một hình lập phương, như trong @prop:ncvx-lower-bound-dimension, và trình bày các phương pháp địa phương cho hàm không lồi. J. Nocedal và S. J. Wright [@nocedal2006, Chapter 4] đưa ra các phương pháp vùng tin cậy sử dụng độ cong âm. S. Boyd và L. Vandenberghe [@boyd2004] trình bày các phép nới lỏng lồi, nguồn cung cấp cận cho nhánh và cận khi có nhiều biến.
