---
title: "Ghi chú"
source: content/F8-model-theory/04-quantifier-elimination/notes.md
source_hash: "cd594b62"
translator: agent
reviewed_by: ""
---

## Lịch sử

Langford khử lượng từ cho các thứ tự trù mật năm 1926 [@langford1926]. Presburger trình bày định lý của mình về các số nguyên với phép cộng tại Warsaw năm 1929 [@presburger1929]. Ông chỉ ra rằng lý thuyết này đầy đủ, và phương pháp của ông cũng cho ta một thủ tục quyết định. Các bài giảng của Tarski đã thôi thúc ông nghiên cứu vấn đề này. Tarski xử lý các số thực với phép cộng và phép nhân [@tarski1951].

Abraham Robinson viết về các trường có thứ tự và các hàm xác định (definite functions) năm 1955 [@robinson1955], và Chương 6 trở lại chủ đề này. Marker nói rằng phần lớn nội dung các bài giảng của mình là của Tarski hoặc của Robinson [@marker2000]. Bài báo của Eklof và Sabbagh về bổ sung mô hình (model completion) và các môđun ra đời năm 1971 [@eklofsabbagh1971]. Về tiêu chuẩn trong @thm:qelm-companion, các tác giả về sau dẫn Eklof và Sabbagh.

Năm 1972, Cooper chỉ ra cách làm việc mà không cần dạng chuẩn tắc tuyển [@cooper1972]. Fischer và Rabin chứng minh cận dưới nêu ở Mục 4.9 vào năm 1974 [@fischer1974]. Năm 1978, Oppen chỉ ra rằng thuật toán Cooper cần nhiều nhất thời gian mũ ba lần, và bài tổng quan của Haase kể lại câu chuyện này [@haase2018]. Reddy và Loveland cải tiến thủ tục này cho các câu trong đó hai loại lượng từ chỉ luân phiên ít lần [@reddyloveland1978].

## Đi tiếp từ đây

Chương 5 khử lượng từ cho các trường đóng đại số, và Chương 6 khử lượng từ cho các trường đóng thực. Chương 13 xuất phát từ @cor:qelm-doag-line. F5 xét các lý thuyết không quyết định được.

## Sách khác

- Các bài giảng trình bày phép khử lượng từ và tính đầy đủ theo mô hình trong vài trang, đọc miễn phí [@marker2000].
- Phép khử lượng từ trong một giáo trình sau đại học [@marker2002, Mục 3.1].
- Các định lý bảo toàn, phép khử lượng từ và các ví dụ, trình bày ngắn gọn [@tentziegler2012, Chương 3].
- Phép khử lượng từ bằng công thức và bằng trò chơi [@hodges1993, Mục 2.7 và 3.3]; Chương 8 của sách này có các mô hình đóng tồn tại và tính đầy đủ theo mô hình.
- Định lý `dlo_isComplete` về các thứ tự trù mật, và `definable_iff_isSemilinearSet` về các số tự nhiên với phép cộng [@mathlib2026].
