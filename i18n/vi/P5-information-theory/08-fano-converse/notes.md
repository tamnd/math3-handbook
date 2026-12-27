---
title: "Ghi chú"
source: content/P5-information-theory/08-fano-converse/notes.md
source_hash: "3a10c473"
translator: agent
reviewed_by: ""
---

## Lịch sử

Chính Robert Fano kể lại bất đẳng thức của ông bắt nguồn từ đâu [@fano2008]. Bất đẳng thức này xuất hiện lần đầu vào năm 1953 trong tập bài giảng cho khóa học sau đại học của ông tại MIT, và về sau trong giáo trình của ông năm 1961. Trong ấn bản đầu tiên của cuốn sách của họ, năm 1991, Thomas Cover và Joy Thomas viết rằng Fano đã chứng minh phần đảo của định lý Shannon bằng bất đẳng thức này.

Jacob Wolfowitz chứng minh phần đảo mạnh trong một bài báo năm 1957 [@wolfowitz1957]. Suguru Arimoto đưa ra một cận có số mũ vào năm 1973 [@arimoto1973].

Shannon chỉ ra vào năm 1956 rằng phản hồi không làm tăng dung lượng của một kênh không nhớ [@shannon1956]. Bài tổng quan của Sergio Verdú kể lại những gì diễn ra sau đó [@verdu1998]. Peter Elias và Shannon thấy rằng dung lượng không sai số có thể tăng khi có phản hồi. Shannon cũng kỳ vọng rằng phản hồi giúp ích cho các kênh có nhớ, và vấn đề này được nghiên cứu vào cuối những năm 1960.

Trong thống kê, Yuhong Yang và Andrew Barron dùng bất đẳng thức Fano để tìm các tốc độ hội tụ từ entropy mêtric của một tập các mật độ [@yangbarron1999]. Một bài báo của Bin Yu năm 1997 có nhan đề “Assouad, Fano, and Le Cam”, theo tên ba phương pháp tìm cận dưới [@yu1997].

## Đi tiếp từ đây

Chương 9 chứng minh nửa còn lại: mỗi tốc độ nhỏ hơn dung lượng đều đạt được. Chương 10 dùng phần đảo cho các đầu vào là số thực với một cận cho công suất. Bất đẳng thức Fano trở lại trong Chương 9, khi một nguồn được gửi qua một kênh, và trong Chương 12 cho nhiều bên gửi và nhiều bên nhận. P7 (Thống kê toán học) phát triển tiếp các cận dưới của @sec:cnvs-minimax.

## Sách khác

Cover và Thomas trình bày bất đẳng thức Fano trong Mục 2.10 và phần đảo, cùng với phản hồi, trong các Mục 7.9, 7.10 và 7.12 [@coverthomas2006]. Yury Polyanskiy và Yihong Wu trình bày bất đẳng thức Fano trong Mục 3.6, phần đảo yếu trong Chương 17, phần đảo mạnh trong Chương 22, phản hồi trong Chương 23, và phương pháp Fano trong Chương 31 [@polyanskiywu2025]. Imre Csiszár và János Körner trình bày các kênh bằng phương pháp kiểu [@csiszarkorner2011].

## Lean

Mathlib có hàm $\varphi_k$ với lôgarit tự nhiên, dưới tên `Real.qaryEntropy` [@mathlib2026]. Định lý `Real.strictConcaveOn_qaryEntropy` nói rằng hàm này lõm ngặt, và `Real.qaryEntropy_strictMonoOn` nói rằng hàm này tăng cho đến $1 - \frac1k$. Chúng tôi không tìm thấy ở đó bất đẳng thức Fano, các mã cho kênh và phần đảo. @exr:cnvs-lean-converse chứng minh bước cuối cùng của phần đảo yếu.
