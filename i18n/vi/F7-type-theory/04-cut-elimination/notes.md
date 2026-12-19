---
title: Ghi chú
source: content/F7-type-theory/04-cut-elimination/notes.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Lịch sử

Gentzen đưa ra các phép tính dãy suy diễn LJ và LK trong luận án của ông, xuất bản thành hai phần năm 1935 [@gentzen1935; @gentzen1935b]. Phần thứ nhất trình bày các phép tính và Hauptsatz, cho logic vị từ, bằng quy tắc trộn của @exr:cutel-gentzen1935. Phần thứ hai rút ra các hệ quả: một phương pháp quyết định cho logic mệnh đề trực giác, một dạng mạnh hơn của Hauptsatz, tính phi mâu thuẫn của số học không có quy nạp, và sự tương đương giữa các phép tính dãy suy diễn với suy diễn tự nhiên. Mục tiêu của ông là một chứng minh tính phi mâu thuẫn của số học, mà ông đưa ra năm 1936.

Các phép tính không có quy tắc cấu trúc ra đời muộn hơn. Năm 1944, Ketonen nhận thấy rằng các quy tắc của logic cổ điển có thể được làm cho khả nghịch, và Kleene, trong cuốn sách năm 1952 của ông, đưa ra các phép tính G3 trong đó phép làm yếu và phép co được gắn sẵn vào các quy tắc [@kleene1952]. Troelstra và Schwichtenberg đặt tên G3ip và G3cp cho các dạng dùng ở đây và chứng minh tính chấp nhận được bảo toàn chiều cao cho chúng [@troelstra2000]. Craig chứng minh định lý nội suy của ông cho logic vị từ năm 1957 [@craig1957]. Maehara đưa ra chứng minh từ các phép suy dẫn không có phép cắt bằng cách chia vế trái, và Schütte chuyển nó sang logic trực giác.

Việc tìm kiếm trong LJ có thể lặp vô hạn, và ba người đã tìm ra cách khắc phục ở @sec:cutel-g4ip. Vorob'ev mô tả một phép tính loại này vào những năm 1950, Dyckhoff đưa ra G4ip, trong bài báo của ông gọi là LJT, cùng với một chứng minh rằng mọi quá trình tìm kiếm trong nó đều dừng [@dyckhoff1992], và Hudelmaier dùng một phép tính cùng loại cho một thủ tục quyết định với bộ nhớ $O(n \log n)$ [@hudelmaier1993]. Tactic `itauto` của Mathlib là một bộ chứng minh loại này.

## Đi tiếp từ đây

Chương 5 thêm các lượng từ trên các kiểu, và System F của nó là logic mệnh đề cấp hai; một phép tính dãy suy diễn cho nó không còn tính chất công thức con, vì một trường hợp của $\forall X.A$ có thể là bất kỳ công thức nào. F13, Lý thuyết chứng minh, tiếp tục với phép tính dãy suy diễn cho logic vị từ và số học: khử cắt cùng các chặn của nó, là các tháp lũy thừa, và chứng minh tính phi mâu thuẫn của số học của Gentzen. Chương 12 quay lại Lean, với những gì các tactic như `itauto` có thể làm và những gì chỉ có nhân làm.

## Sách khác

[@troelstra2000] là tài liệu tham khảo chuẩn về các phép tính dãy suy diễn: nó trình bày LJ, LK và G4ip với mọi biến thể của các quy tắc, khử cắt cùng các chặn, và nội suy. [@negri2001] xây dựng mọi thứ trên các phép tính G3 của chương này, với tính chấp nhận được bảo toàn chiều cao là công cụ chính, và mở rộng chúng cho các lý thuyết được cho bởi các quy tắc. [@sorensen2006] có một chương về phép tính dãy suy diễn và mối liên hệ của nó với suy diễn tự nhiên và hạng thức chứng minh, gần với @sec:cutel-translation.
