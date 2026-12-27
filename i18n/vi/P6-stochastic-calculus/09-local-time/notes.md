---
title: Ghi chú
source: content/P6-stochastic-calculus/09-local-time/notes.md
source_hash: "b5f2e300"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lévy đưa ra khái niệm thời gian địa phương của chuyển động Brown trong cuốn sách năm 1948 của ông, như giới hạn của thời gian ở gần một điểm [@levy1948]. Trong đó ông chứng minh rằng cặp gồm $\lvert B \rvert$ và thời gian địa phương của chuyển động Brown có cùng phân phối với cặp gồm $S - B$ và $S$. Năm 1958, Trotter chứng minh rằng thời gian địa phương có một phiên bản liên tục theo cả hai biến [@trotter1958]. Skorokhod đặt ra và giải bài toán phản xạ của @lem:ltim-skorokhod vào năm 1961, để dựng các quá trình khuếch tán trong một miền có biên [@skorokhod1961b]. Năm 1963, Tanaka viết $\lvert B \rvert$ thành một tích phân ngẫu nhiên cộng với thời gian địa phương [@tanaka1963]. Cũng trong năm đó, Ray [@ray1963] và Knight [@knight1963] tìm ra phân phối của biên dạng $a \mapsto L^a_{T_1}$. Knight làm việc với các bước ngẫu nhiên rồi chuyển qua giới hạn, và @alg:ltim-rayknight làm theo cách của ông. Meyer mở rộng thời gian địa phương và công thức Itô-Tanaka cho mọi semimartingale liên tục, và thật ra cho mọi semimartingale, trong giáo trình năm 1976 của ông [@meyer1976].

## Đi tiếp từ đây

Chương 6 đã hỏi liệu các nghiệm của phương trình Tanaka có phải là các hàm của $B$ không; @thm:ltim-no-strong trả lời là không. Chương 10 lại gặp các hàm không đủ trơn: hàm giá trị của một bài toán dừng tối ưu thường chỉ thuộc $C^1$ khi đi qua biên của miền dừng. Ở đó công thức Itô-Tanaka áp dụng được, còn công thức Itô thì không. P4, Chương 12 đã chứng minh nguyên lý phản xạ và tìm phân phối của $S_t$; @thm:ltim-levy biến các kết quả này thành các kết quả về thời gian địa phương.

## Sách khác

Karatzas và Shreve [@karatzasshreve1991, Section 3.6] chứng minh công thức Tanaka, công thức thời gian lưu trú và định lý Trotter cho chuyển động Brown, cùng với định lý Lévy. Revuz và Yor [@revuzyor1999, Chapter VI] trình bày thời gian địa phương của các semimartingale liên tục ở mức tổng quát đầy đủ, với tính chính quy theo mức mà ta chỉ phát biểu, và Chương XI của họ chứng minh các định lý Ray-Knight bằng các quá trình Bessel bình phương. Le Gall [@legall2016, Chapter 9] cho một con đường ngắn đến công thức Tanaka và công thức thời gian lưu trú. Mörters và Peres [@morters2010, Chapter 6] dựng thời gian địa phương Brown từ các bước ngẫu nhiên và từ tập không điểm, và chứng minh định lý Ray-Knight.

Mathlib có thời điểm chạm của các quá trình thích nghi, `MeasureTheory.hittingBtwn` và `MeasureTheory.hittingAfter`, cùng loại với thời điểm $T_1$ trong Mục 9.8. Nó không có thời gian địa phương, không có tích phân ngẫu nhiên và không có công thức Tanaka tại commit được dùng cho quyển này [@mathlib2026]. Bên ngoài Mathlib, Degenne, Ledvinka, Marion và Pfaffelhuber dựng chuyển động Brown trong Lean [@degenneledvinkamarionpfaffelhuber2025], và Coelho dựng tích phân Itô theo chuyển động Brown dựa trên công trình của họ [@coelho2026]. Vào ngày 2026-12-24, cả hai là bản thảo chưa qua phản biện. @exr:ltim-lean chứng minh trong Lean ba tính chất của ánh xạ Skorokhod với thời gian rời rạc.
