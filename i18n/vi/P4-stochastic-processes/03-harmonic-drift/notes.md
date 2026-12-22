---
title: Ghi chú
source: content/P4-stochastic-processes/03-harmonic-drift/notes.md
source_hash: "fe58063a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1921, George Pólya đặt câu hỏi liệu một bước ngẫu nhiên trên một lưới có quay lại điểm xuất phát không. Ông tìm ra sự khác biệt giữa hai chiều và ba chiều [@polya1921]. Cuốn sách năm 1953 của Joseph Doob biến các định lý hội tụ cho martingale và martingale trên thành một công cụ chuẩn [@doob1953]. Tiêu chuẩn của chương này mang tên bài báo cùng năm của F. G. Foster, về các ma trận của các quá trình hàng đợi [@foster1953]. Tên thứ hai của tiêu chuẩn nhắc đến Aleksandr Lyapunov, người có các hàm cho phương trình vi phân là chủ đề của mục Liên kết. Sean Meyn và Richard Tweedie mở rộng các điều kiện độ trôi cho các xích trên không gian trạng thái tổng quát, và cuốn sách của họ là tài liệu tham khảo chuẩn [@meyn2009].

## Đi tiếp từ đây

Chương tiếp theo, về thời gian trộn, hỏi một xích tiến gần đến phân phối dừng của nó nhanh đến đâu. Ở đó, các điều kiện độ trôi kiểm soát thời gian trước khi một phép ghép cặp có thể bắt đầu. Chương về các xích thời gian liên tục cần các điều kiện độ trôi cho một câu hỏi mới: liệu một xích có thể thực hiện vô hạn bước nhảy trong một thời gian hữu hạn hay không. Các chương sau về chuyển động Brown thay $Pf - f$ bằng một nửa toán tử Laplace của $f$, và ở đó các hàm $\log |x|$ và $|x|^{2 - d}$ quyết định tính hồi quy và tính tạm thời.

## Sách khác

James Norris (1997) trình bày các xác suất chạm như các nghiệm không âm nhỏ nhất, cùng tính hồi quy và tính tạm thời bằng cùng các công cụ đó [@norris1997]. Rick Durrett (2019) trình bày các định lý hội tụ martingale và các xích trong cùng một cuốn sách [@durrett2019]. Sean Meyn và Richard Tweedie (2009) phát triển đầy đủ các điều kiện độ trôi cho tính ổn định, trên các không gian trạng thái tổng quát [@meyn2009].

## Lean

Mathlib có `MeasureTheory.Supermartingale` và định lý hội tụ cho martingale dưới, `MeasureTheory.Submartingale.exists_ae_tendsto_of_bdd`. @exr:drift-lean-supermartingale suy ra trường hợp của @lem:drift-supermartingale từ định lý đó. Quá trình bị dừng tại một thời điểm ngẫu nhiên là `MeasureTheory.stoppedProcess`. Mathlib chưa có hàm điều hòa của một ma trận chuyển, chưa có tiêu chuẩn hồi quy qua độ trôi và chưa có tiêu chuẩn Foster-Lyapunov [@mathlib2026].
