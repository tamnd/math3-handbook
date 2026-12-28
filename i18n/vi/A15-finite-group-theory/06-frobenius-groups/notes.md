---
title: "Ghi chú"
source: content/A15-finite-group-theory/06-frobenius-groups/notes.md
source_hash: "6d577e35"
translator: agent
reviewed_by: ""
---

## Lịch sử

Burnside nghiên cứu các nhóm bắc cầu mà trong đó chỉ 1 giữ cố định hai điểm trong cuốn sách năm 1897 của ông [@burnside1897, Section 105]. Ông chứng minh mà không dùng đặc trưng rằng hạt nhân là một nhóm con nếu phần bù có cấp chẵn. Frobenius chứng minh định lý tổng quát năm 1901 [@frobenius1901]. Dạng tổng quát hơn trong Mục 6.3 còn mang tên Wielandt, người đã công bố một bài về các nhóm con chuẩn tắc của các nhóm hữu hạn năm 1958 [@wielandt1958].

Lần xuất bản thứ hai của cuốn sách của Burnside chứng minh rằng các nhóm con Sylow của một phần bù là cyclic hoặc có một phần tử cấp 2 duy nhất [@burnside1911, Section 248]. Sau đó cuốn sách kết luận rằng một phần bù cấp lẻ là cyclic. Điều này sai, như nhóm cấp 63 trong @ex:frbg-order-63 cho thấy. Zassenhaus mô tả các phần bù và các gần trường hữu hạn năm 1935 [@zassenhaus1935]. Allcock cho biết rằng bài báo này có một lỗi, và rằng chứng minh đúng đầu tiên là của Passman [@allcock2018].

Neumann chứng minh năm 1956 rằng một nhóm hữu hạn có một tự đẳng cấu không có điểm bất động cấp 3 thì có lớp lũy linh nhiều nhất là 2 [@neumann1956]. Đây là @exr:frbg-order-three. Định lý của Thompson ra đời năm 1959 [@thompson1959a]. Bài báo của Suzuki là của năm 1957 [@suzuki1957], và định lý cấp lẻ là của năm 1963 [@feitthompson1963].

Có chứng minh nào của định lý Frobenius mà không dùng đặc trưng không? Chúng tôi biết hai văn bản gần đây tuyên bố có một chứng minh như thế. Một bản thảo của He và Xu đã được rút lại ngày 20 tháng 11 năm 2020, với ghi chú rằng chứng minh của một bổ đề là sai [@hexu2020]. Một bản thảo của Zhang ngày 23 tháng 12 năm 2026 tuyên bố có một chứng minh của định lý Frobenius-Wielandt [@zhang2026]. Đến ngày 28 tháng 12 năm 2026, bản thảo này chưa qua bình duyệt, và chúng tôi chưa kiểm chứng nó.

## Đi tiếp từ đây

Chương 7 nghiên cứu nhóm con chuẩn tắc lũy linh lớn nhất của một nhóm hữu hạn. Với một nhóm Frobenius, đó là hạt nhân (@exr:frbg-fitting). Chương 11 giải thích định lý cấp lẻ mở đầu sự phân loại các nhóm đơn hữu hạn như thế nào.

## Sách khác

[@isaacs2008, Chapters 6 and 7] trình bày các phần bù Frobenius và định lý của Thompson. [@isaacs1976, Chapter 7] có các đặc trưng ngoại lệ. [@huppert1967, Chapter V] có một mục dài về các nhóm Frobenius. [@dixon1996, Chapters 3 and 7] liên hệ chúng với các nhóm hoán vị và các gần trường.

Mathlib có các phần của Mục 6.5 về song ánh và về các tự đẳng cấu cấp 2, dưới tên `MonoidHom.FixedPointFree` [@mathlib2026]. Các nhóm Frobenius và các gần trường thì không có ở đó.
