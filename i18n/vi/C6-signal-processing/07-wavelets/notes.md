---
title: "Ghi chú"
source: content/C6-signal-processing/07-wavelets/notes.md
source_hash: "7b97f0d3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Haar đưa ra hệ trực chuẩn của ông năm 1910. Ông tìm một hệ mà khai triển của mọi hàm liên tục theo nó hội tụ đều [@haar1910]. Meyer dựng các sóng con trơn của ông vào giữa những năm 1980. Sau đó Mallat và Meyer tìm ra ý tưởng về giải tích đa phân giải. Bài báo năm 1989 của Mallat nối nó với các dàn bộ lọc của kỹ sư và với hình ảnh [@mallat1989]. Các bộ lọc của @def:wvlt-conjugate-mirror đã được biết đến trong mã hóa tiếng nói trước đó vài năm.

Daubechies công bố các bộ lọc của bà năm 1988 [@daubechies1988]. Cohen tìm ra điều kiện chính xác cho $m_0$ năm 1990 [@cohen1990]. Các cặp đối xứng ra đời năm 1992 [@cohendaubechiesfeauveau1992], và sơ đồ nâng đến từ công trình của Sweldens năm 1996 [@sweldens1996].

## Đi tiếp từ đây

Chương 8 dùng biến đổi của một ảnh để nén và so sánh nó với biến đổi côsin. Chương 9 chỉ ra rằng tổng của một ít sóng con gần như là tốt nhất có thể với các hàm có bước nhảy, và rằng việc co các hệ số lại loại bỏ được nhiễu.

## Sách khác

[@mallat2009, Chapters 6 and 7] trình bày độ lớn của các hệ số, giải tích đa phân giải, dàn bộ lọc và hình ảnh, với nhiều hình vẽ. [@daubechies1992, Chapters 5 to 8] có đầy đủ chứng minh của các kết quả được phát biểu ở đây, về điều kiện Cohen, độ trơn và các cặp đối xứng.

Mathlib có các hệ trực chuẩn đầy đủ dưới tên `HilbertBasis`, và định lý Plancherel dưới tên `MeasureTheory.Lp.norm_fourier_eq` [@mathlib2026].
