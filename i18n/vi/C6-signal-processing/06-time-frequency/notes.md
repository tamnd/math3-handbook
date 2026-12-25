---
title: "Ghi chú"
source: content/C6-signal-processing/06-time-frequency/notes.md
source_hash: "7a034a79"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1946 Gabor đặt vấn đề mô tả một âm thanh theo thời gian và tần số cùng lúc, và ông khai triển các tín hiệu theo các nguyên tử Gauss trên một dàn gồm các ô có diện tích $1$ [@gabor1946]. Wigner tìm ra phân bố của ông năm 1932 cho cơ học thống kê của các hệ lượng tử [@wigner1932]. Ville đưa nó vào lĩnh vực tín hiệu năm 1948, cùng với tín hiệu giải tích. Chúng tôi trích dẫn bản dịch tiếng Anh [@ville1958]. Định lý Hudson ra đời năm 1974 [@hudson1974].

Duffin và Schaeffer định nghĩa khung năm 1952, trong một bài báo về các chuỗi Fourier không điều hòa [@duffinschaeffer1952]. Daubechies, Grossmann và Meyer biến khung thành một công cụ của phân tích tín hiệu năm 1986, với các cửa sổ của @thm:tfrq-painless [@daubechiesgrossmannmeyer1986]. Balian năm 1981 và Low năm 1985 tìm ra trở ngại tại diện tích $1$ [@balian1981; @low1985]. Chứng minh của Battle ra đời năm 1988 [@battle1988].

Griffin và Lim công bố thuật toán của họ năm 1984 [@griffinlim1984]. Năm 1986 Princen và Bradley chỉ ra các số hạng gương của những khối kề nhau triệt tiêu nhau thế nào [@princenbradley1986].

## Đi tiếp từ đây

Chương 7 thay cửa sổ có độ dài cố định bằng một cửa sổ ngắn ở các tần số cao và dài ở các tần số thấp. Đó là các sóng con, và chúng có những cơ sở trực chuẩn tốt. Chương 9 cố ý dùng các hệ có dư thừa, để viết một tín hiệu với ít hệ số. Bài toán khôi phục pha trở lại ở Mục 12.6 của C4.

## Sách khác

[@mallat2009, Chapters 4, 5 and 8] trình bày mặt phẳng thời gian và tần số, các khung và các côsin địa phương. [@grochenig2001] là cuốn sách chuẩn về phần toán học. [@daubechies1992, Chapters 2 to 4] so sánh các khung gồm các cửa sổ đã dời với các khung gồm các sóng con. [@oppenheimschafer2010, Chapter 10] trình bày biến đổi thời gian ngắn của các bản ghi cho kỹ sư.

Mathlib có toán tử liên hợp của một toán tử bị chặn, từ đó dựng được toán tử khung, dưới tên `ContinuousLinearMap.adjoint` [@mathlib2026].
