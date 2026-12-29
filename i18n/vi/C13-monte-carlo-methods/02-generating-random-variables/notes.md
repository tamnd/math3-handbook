---
title: "Ghi chú"
source: content/C13-monte-carlo-methods/02-generating-random-variables/notes.md
source_hash: "76cba7db"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong một bài nói được in năm 1951, von Neumann mô tả bộ sinh bình phương giữa và phương pháp loại bỏ: chấp nhận $X$ khi một số đều thứ hai nằm dưới $a f(X)$. Trong cùng văn bản đó, ông viết rằng bất kỳ ai xem xét các phương pháp số học để tạo ra các chữ số ngẫu nhiên đều đang ở “trong tình trạng tội lỗi” [@vonneumann1951]. Durstenfeld công bố phép xáo bài của @sec:rvgn-combinatorial năm 1964 [@durstenfeld1964]. Năm 1968, Marsaglia chứng minh rằng các bộ số của một bộ sinh nhân tính nằm trên ít siêu phẳng [@marsaglia1968].

Kinderman và Monahan đưa ra phương pháp tỉ số các biến đều năm 1977 [@kinderman1977], và Vitter phân tích lấy mẫu hồ chứa năm 1985 [@vitter1985]. Devroye tập hợp các phương pháp của thời đó trong cuốn sách năm 1986 của ông [@devroye1986]. Matsumoto và Nishimura công bố Mersenne Twister năm 1998 [@matsumoto1998]. Năm 2000, Marsaglia và Tsang công bố cả ziggurat [@marsaglia2000] lẫn phương pháp gamma của họ [@marsaglia2000a]. L'Ecuyer và Simard phát hành TestU01 năm 2007 [@lecuyer2007]. Salmon, Moraes, Dror và Shaw đề xuất các bộ sinh dựa trên bộ đếm năm 2011 [@salmon2011], và Steele, Lea và Flood đưa ra SplitMix năm 2014 [@steele2014].

## Đi tiếp từ đây

Chương 3 dùng các bộ lấy mẫu của chương này và làm cho các ước lượng chính xác hơn với cùng chi phí. Chương 4 thay đổi phân phối mà ta lấy mẫu, để các biến cố hiếm trở nên thường gặp. Chương 5 thay các điểm ngẫu nhiên bằng các điểm có độ chênh lệch thấp. Từ Chương 6 trở đi, các mục tiêu không có bộ lấy mẫu chính xác, và một xích Markov thay cho các mẫu độc lập.

## Sách khác

Cuốn sách của Devroye [@devroye1986] là tài liệu chuẩn về việc lấy mẫu từ một phân phối cho trước. Bài báo về TestU01 [@lecuyer2007] khảo sát và phân loại các phép kiểm định thống kê cho các bộ sinh.
