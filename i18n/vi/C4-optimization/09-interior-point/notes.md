---
title: "Ghi chú"
source: content/C4-optimization/09-interior-point/notes.md
source_hash: "c983338d"
translator: agent
reviewed_by: ""
---

## Lịch sử

R. Courant thêm bình phương của một ràng buộc vào một bài toán biến phân năm 1943, để giải nó bằng các phương pháp cho bài toán không ràng buộc [@courant1943]. R. Frisch đề xuất thế vị lôgarit cho quy hoạch tuyến tính trong một bản ghi nhớ năm 1955 [@frisch1955]. A. Fiacco và G. McCormick xây dựng lý thuyết về các dãy bài toán không ràng buộc, với hàm phạt và hàm chắn, trong cuốn sách năm 1968 của họ [@fiacco1968]. Điều kiện xấu của các bài toán con dẫn M. Hestenes và M. Powell tới phương pháp nhân tử năm 1969, mỗi người một cách độc lập [@hestenes1969; @powell1969]. I. Dikin đề xuất phương pháp co giãn afin cho quy hoạch tuyến tính năm 1967 [@dikin1967], và phương pháp này vẫn không được biết đến ở phương Tây trong hai mươi năm.

L. Khachiyan chứng minh năm 1979 rằng phương pháp ellipsoid giải quy hoạch tuyến tính trong thời gian đa thức [@khachiyan1979], nhưng phương pháp này chậm trong thực tế. N. Karmarkar đưa ra một phương pháp xạ ảnh với cận đa thức năm 1984 [@karmarkar1984], và những khẳng định của ông về tốc độ đã mở ra một khối lượng lớn công trình. Người ta sớm nhận ra rằng phương pháp của ông gần với phương pháp hàm chắn của Frisch, Fiacco và McCormick. J. Renegar đưa ra phương pháp bám đường đầu tiên với $O(\sqrt n \log(1/\varepsilon))$ bước năm 1988 [@renegar1988]. Phương pháp dự báo-hiệu chỉnh năm 1992 của S. Mehrotra [@mehrotra1992] là nền tảng của phần lớn các chương trình cho quy hoạch tuyến tính. Y. Nesterov và A. Nemirovski định nghĩa các hàm tự tương hợp và mở rộng lý thuyết sang quy hoạch nón [@nesterov1994]. L. Vandenberghe và S. Boyd tổng quan quy hoạch nửa xác định và các ứng dụng của nó năm 1996 [@vandenberghe1996].

## Đi về đâu

Chương 10 tách hàm Lagrange tăng cường của @sec:ipm-augmented theo các khối biến, và điều này cho phương pháp nhân tử hướng luân phiên (@def:prox-admm). Các chương trình cho quy hoạch phi tuyến có ràng buộc kết hợp hàm chắn của @sec:ipm-barrier với tìm kiếm theo đường và vùng tin cậy của Chương 8, và Chương 12 gặp các bài toán không lồi. Quy hoạch nửa xác định cho các cận và các xấp xỉ cho những bài toán tổ hợp khó, chẳng hạn bài toán phân hoạch của Chương 4.

## Các sách khác

S. Wright [@wright1997] trình bày các phương pháp gốc-đối ngẫu cho quy hoạch tuyến tính, với chứng minh đầy đủ của các cận và các chi tiết thực hành. S. Boyd và L. Vandenberghe [@boyd2004, Chapter 11] trình bày phương pháp hàm chắn, tính tự tương hợp và quy hoạch nón ở mức của chương này. J. Nocedal và S. Wright [@nocedal2006] trình bày hàm phạt và hàm Lagrange tăng cường trong Chương 17, các phương pháp điểm trong cho quy hoạch tuyến tính trong Chương 14 và cho quy hoạch phi tuyến trong Chương 19. Y. Nesterov [@nesterov2018, Chapter 5] trình bày lý thuyết về các hàm chắn tự tương hợp.
