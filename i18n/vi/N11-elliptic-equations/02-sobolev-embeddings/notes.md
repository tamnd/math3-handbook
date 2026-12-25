---
title: "Ghi chú"
source: content/N11-elliptic-equations/02-sobolev-embeddings/notes.md
source_hash: "37ff089f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các bất đẳng thức giữa một hàm có trung bình $0$ và gradient của nó bắt nguồn từ công trình của Poincaré về các trị riêng trong thập niên 1890. Bất đẳng thức cho các hàm tuần hoàn mang tên Wirtinger. Payne và Weinberger tìm ra hằng số $\frac d\pi$ cho các tập lồi [@payneweinberger1960]. Chứng minh của họ có một lỗ hổng khi $n \ge 3$, và Bebendorf đã lấp nó vào năm 2003 [@bebendorf2003].

Năm 1930, Rellich chứng minh rằng trên một miền bị chặn có biên tốt, một dãy bị chặn trong $H^1$ có một dãy con hội tụ trong $L^2$ [@rellich1930]. Sobolev tìm ra số mũ $p^*$ vào năm 1938 [@sobolev1938]. Ông viết $u$ như một thế vị của gradient của nó, và phương pháp này dùng được khi $p > 1$. Kondrachov mở rộng tính compact cho mọi số mũ nhỏ hơn $p^*$ vào năm 1945 [@kondrachov1945]. Năm 1938, Morrey chứng tỏ rằng nghiệm của các phương trình eliptic phi tuyến trong mặt phẳng là liên tục Hölder [@morrey1938].

Chứng minh bằng cách lấy tích phân dọc theo các đường thẳng đến sau đó hai mươi năm. Gagliardo và Nirenberg tìm ra nó một cách độc lập, và nó bao gồm cả $p = 1$ [@gagliardo1958; @nirenberg1959]. Bổ đề hình học đứng sau nó lấy từ một bài báo hai trang của Loomis và Whitney [@loomiswhitney1949].

Trudinger chứng minh bất đẳng thức khi $p = n$ vào năm 1967 bằng chuỗi của hàm mũ [@trudinger1967]. Yudovich đã công bố một bất đẳng thức thuộc loại này vào năm 1961 [@yudovich1961]. Moser tìm ra hằng số tốt nhất trong số mũ [@moser1971]. Các hằng số tốt nhất khi $1 < p < n$ là của Aubin và Talenti [@aubin1976; @talenti1976].

## Đi tiếp từ đây

Chương 3 dùng các bất đẳng thức Poincaré để giải phương trình trong $H_0^1(U)$, và dùng số mũ Sobolev để tìm những vế phải được phép. Chương 4 chặn nhiều đạo hàm trong $L^2$, và @thm:esm-embedding biến chúng thành các đạo hàm liên tục. Các không gian Hölder là khung làm việc của Chương 6. Trong Chương 8, nhờ tính compact ta có các trị riêng, còn việc mất tính compact tại $p^*$ dẫn tới những phương trình không có nghiệm. Chương 9 dùng @thm:esm-sobolev trên các hình cầu nhỏ hết lần này tới lần khác. N20 chứng minh bất đẳng thức đẳng chu cho các tập có chu vi hữu hạn.

## Sách khác

[@evans2010, Sections 5.6 to 5.8] có các bất đẳng thức, định lý về tính compact và tính khả vi hầu khắp nơi, trên các miền có biên lớp $C^1$. [@gilbargtrudinger2001, Sections 7.7 to 7.12] dùng các thế vị, như chúng tôi làm khi $p \ge n$, và cũng chứng minh bất đẳng thức Trudinger. [@brezis2011, Section 9.3] ngắn gọn và rõ ràng, với nhiều nhận xét về các trường hợp giới hạn.

Mathlib có bất đẳng thức của @lem:esm-loomis-whitney dưới dạng mà chứng minh cần, và @thm:esm-sobolev cho các hàm lớp $C^1$ có giá compact trên một không gian định chuẩn thực hữu hạn chiều [@mathlib2026]. Các mệnh đề chính là `eLpNorm_le_eLpNorm_fderiv_one` với $p = 1$ và `eLpNorm_le_eLpNorm_fderiv_of_eq` với $p < n$, cả hai đều thuộc không gian tên `MeasureTheory`. Với các giá bị chặn, `eLpNorm_le_eLpNorm_fderiv_of_le` có các số mũ nhỏ hơn. Phiên bản Mathlib mà chúng tôi dùng không có không gian Sobolev trên các miền, và do đó không có định lý Rellich và Kondrachov.
