---
title: "Ghi chú"
source: content/P7-mathematical-statistics/12-convolution-theorem/notes.md
source_hash: "3b258dcb"
translator: agent
reviewed_by: ""
---

## Lịch sử

Joseph Hodges tìm ra ví dụ của ông năm 1951. Le Cam công bố ví dụ này năm 1953 và chỉ ra rằng một ước lượng chỉ có thể siêu hiệu quả trên một tập có độ đo Lebesgue $0$ [@lecam1953; @stigler2007; @vandervaart1997]. Hájek chứng minh định lý tích chập năm 1970 [@hajek1970]. Vào khoảng cùng thời gian đó, Inagaki tìm ra một kết quả tương tự dưới các điều kiện mạnh hơn [@inagaki1970]. Cũng trong năm đó, Hájek trình bày một báo cáo về cận minimax tiệm cận địa phương, được in năm 1972 [@hajek1972; @beran1995]. Le Cam đưa ra một chứng minh khác của định lý tích chập, từ giới hạn của các thí nghiệm [@lecam1972]. Bổ đề Anderson có từ năm 1955 [@anderson1955]. Bất đẳng thức tích phân được gọi theo tên của Prékopa [@prekopa1971] và Leindler [@leindler1972], do các bài báo của họ.

## Đi tiếp từ đây

P16 bàn về các mô hình trong đó một hàm chưa biết là tham số. Bất đẳng thức của Prékopa và Leindler có vị trí của nó trong hình học lồi (N20).

## Sách khác

Van der Vaart [@vandervaart1998] trình bày cả hai định lý và các mô hình nửa tham số.

## Lean

Mathlib có tích chập của hai phân phối chuẩn trên đường thẳng, `ProbabilityTheory.gaussianReal_conv_gaussianReal` [@mathlib2026]. Các bổ đề và các định lý chính của chương này không có ở đó.
