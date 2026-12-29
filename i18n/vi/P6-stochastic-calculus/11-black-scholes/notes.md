---
title: Ghi chú
source: content/P6-stochastic-calculus/11-black-scholes/notes.md
source_hash: "89cf2ed8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong luận án năm 1900, Bachelier mô hình hóa giá của một trái phiếu trên sở giao dịch Paris bằng một chuyển động Brown, và dùng nó để định giá các quyền chọn [@bachelier1900]; mô hình của ông là @exr:bsm-bachelier. Năm 1973, Black và Scholes tìm ra phương trình @eq:bsm-pde từ một danh mục đầu tư không có rủi ro gồm cổ phiếu và quyền chọn, rồi giải phương trình đó [@blackscholes1973]. Cùng năm đó, Merton đưa ra một chứng minh bằng giao dịch liên tục và nhiều mở rộng [@merton1973]. Trong số đó có giá trong @exr:bsm-forward và kết quả trong @exr:bsm-american-call rằng một quyền chọn mua kiểu Mỹ trên một cổ phiếu không trả cổ tức không bao giờ được thực hiện sớm. Năm 1979, Harrison và Kreps gắn sự vắng mặt của cơ hội kinh doanh chênh lệch giá với một độ đo martingale tương đương [@harrisonkreps1979]. Năm 1981, Harrison và Pliska xây dựng lý thuyết các chiến lược dưới dạng tích phân ngẫu nhiên, và lý thuyết về tính đầy đủ dựa trên biểu diễn martingale [@harrisonpliska1981]. Các Mục 11.2 đến 11.4 đi theo hướng của họ. Năm 1994, Delbaen và Schachermayer chứng minh định lý cơ bản tổng quát [@delbaenschachermayer1994]. Cùng năm đó, Dupire tìm ra độ biến động địa phương từ các giá quyền chọn mua [@dupire1994]. Năm 1998, El Karoui, Jeanblanc-Picqué và Shreve tính sai số của một phép phòng hộ với độ biến động sai [@elkarouijeanblancshreve1998]; đó là @prop:bsm-wrong-volatility. Gatheral, Jaisson và Rosenbaum phát hiện rằng độ biến động trong dữ liệu thị trường là gồ ghề, trong một bài báo được lưu hành năm 2014 và công bố năm 2018 [@gatheraljaissonrosenbaum2018].

## Đi tiếp từ đây

Chương 10 định giá các quyền chọn kiểu Mỹ như những bài toán dừng tối ưu. Mục 12.4 chứng minh công thức Feynman-Kac, công thức nối một trung bình có điều kiện của một quá trình khuếch tán với một phương trình parabolic, như @thm:bsm-pde làm với chuyển động Brown hình học. Các thị trường có bước nhảy, có nhiều nguồn nhiễu hơn tài sản, có độ biến động ngẫu nhiên hoặc có chi phí giao dịch thì không đầy đủ. Giá trong các thị trường đó là những khoảng, hoặc phụ thuộc vào việc chọn một độ đo. Quyển dự kiến C22 Toán tài chính trình bày chúng. Các mô hình có độ biến động gồ ghề và có tính bất định về chính mô hình thuộc về quyển dự kiến C35 Tính bất định của mô hình và độ biến động gồ ghề.

## Sách khác

Karatzas và Shreve [@karatzasshreve1991, Section 5.8] trình bày thị trường của các Mục 11.2 đến 11.5 với nhiều cổ phiếu, và phương trình Black-Scholes. Cuốn sách của Øksendal [@oksendal2003, Chapter 12] chứng minh các định lý cơ bản và tính đầy đủ cho các thị trường gồm các quá trình Itô, và định giá các quyền chọn kiểu Mỹ. Shreve [@shreve2004, Chapters 4 and 5] suy ra công thức từ phương trình và từ độ đo martingale, với nhiều ví dụ.

Mathlib có phân phối chuẩn `ProbabilityTheory.gaussianReal`, tích phân Gauss `integral_gaussian` và đạo hàm Radon-Nikodym `MeasureTheory.Measure.rnDeriv`. Nó không có tích phân ngẫu nhiên, không có mô hình thị trường, không có công thức Black-Scholes và không có định lý cơ bản của định giá tài sản (fundamental theorem of asset pricing) tại commit được dùng cho quyển này [@mathlib2026]. Bên ngoài Mathlib, Degenne, Ledvinka, Marion và Pfaffelhuber dựng chuyển động Brown trong Lean [@degenneledvinkamarionpfaffelhuber2025], và Coelho dựng tích phân Itô dựa trên công trình của họ [@coelho2026]. Vào ngày 2026-12-24, cả hai là bản thảo chưa qua phản biện. @exr:bsm-lean chứng minh hệ thức ngang giá của các khoản chi trả.
