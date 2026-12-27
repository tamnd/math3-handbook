---
title: "Ghi chú"
source: content/N15-several-complex-variables/02-hartogs-extension/notes.md
source_hash: "6a34afb9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phần lịch sử ở đây theo bài tổng quan của Merker và Porten [@merkerporten2006], trừ những chỗ có ghi nguồn khác. Năm 1897, Hurwitz chỉ ra rằng một hàm trên $\mathbb{C}^2 \setminus \{0\}$ thác triển được vào gốc tọa độ. Năm 1906, Hartogs tổng quát hóa kết quả này bằng công thức Cauchy trên các họ đĩa. Bài báo dài của ông trong năm đó khảo sát các hàm nhiều biến bằng chuỗi lũy thừa theo một trong các biến [@hartogs1906].

Năm 1924, Osgood phát biểu định lý về các lỗ compact. Chứng minh của ông đúng với các tập đơn giản như vỏ cầu, nhưng không đầy đủ trong trường hợp tổng quát. Cuối thập niên 1930, Fueter đưa ra một chứng minh đầy đủ bằng một công thức tích phân nhiều biến, và năm 1943 Martinelli làm cho chứng minh này đơn giản hơn. Một bài báo của Bochner cũng trong năm đó thác triển các hàm bằng công thức Green [@bochner1943].

Năm 1961, Ehrenpreis tìm ra chứng minh ngắn dùng phương trình $\bar\partial$ [@ehrenpreis1961]. Đó là chứng minh của @thm:hart-extension. Demailly nêu một bài thông báo ngắn của Dolbeault năm 1953 là nguồn của bổ đề trong Mục 2.8 [@dolbeault1953; @demailly2012].

## Đi tiếp từ đây

Mỗi hàm chỉnh hình trên một hình Hartogs thác triển được lên một tập lớn hơn. Chương 3 nghiên cứu các miền mà trên đó có một hàm không thác triển được. Chương 4 xét các miền này ở gần biên, và các hình Hartogs trở lại ở đó.

Mục 2.9 cho thấy một miền mà trên đó phương trình $\bar\partial$ không phải lúc nào cũng giải được. Các Chương 5 và 6 giải phương trình này trên mọi miền chỉnh hình, trước hết với các ước lượng. Chương 10 ghép các nghiệm ở gần mỗi điểm thành các nhóm đo trở ngại, và @ex:hart-one-over-zw là ví dụ đầu tiên.

## Liên hệ: số chiều phức bằng một

Bổ đề của Mục 2.8 giải $\bar\partial u = f$ trên các đĩa mà không có điều kiện nào đối với $f$. Trên một mặt compact có thể có các điều kiện: Mục 4.5 của G6 tìm ra các điều kiện này trong @cor:hodg-dbar, và số các điều kiện bằng giống của mặt. Vậy phương trình giải được ở gần mỗi điểm, nhưng không phải lúc nào cũng giải được trên toàn bộ mặt.

## Sách khác

Các sách của Hörmander [@hormander1990], Range [@range1986] và Krantz [@krantz2001] trình bày định lý Hartogs và phương trình $\bar\partial$. Chương đầu tiên của cuốn sách truy cập mở của Demailly chứng minh định lý về các lỗ compact bằng phương trình $\bar\partial$, giống như cách làm ở đây [@demailly2012].

## Lean

Mathlib có công thức Cauchy cho một đĩa, chẳng hạn dưới tên `DiffContOnCl.circleIntegral_sub_inv_smul`, và một công thức cùng loại với @thm:hart-pompeiu cho các hình chữ nhật, `Complex.integral_boundary_rect_of_hasFDerivAt_real_off_countable` [@mathlib2026]. Ở đó ta không tìm thấy các định lý thác triển của chương này, các miền Reinhardt hay biến đổi Cauchy. Trong @exr:hart-lean, tích phân Cauchy có tham số là chỉnh hình. Đó là bước đầu tiên của @thm:hart-figure.
