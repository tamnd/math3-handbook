---
title: "Ghi chú"
source: content/D4-probabilistic-method/10-discrepancy/notes.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cận của @thm:dsc-random suy ra từ cận đuôi của W. Hoeffding [@hoeffding1963]. Năm 1964, K. F. Roth chứng minh rằng mọi phép tô màu của $[n]$ có một cấp số cộng với tổng có cỡ ít nhất $n^{1/4}$ [@roth1964]. Năm 1981, J. Beck chỉ ra rằng cỡ này gần như chặt, và để làm điều đó ông đưa ra phương pháp tô màu một phần. Cùng năm đó, Beck và T. Fiala chứng minh @thm:dsc-beck-fiala bằng phép tô màu thả nổi và nêu giả thuyết của họ [@beckfiala1981].

Năm 1985, J. Spencer chứng minh rằng $n$ tập trên $n$ điểm có độ lệch không quá $6 \sqrt{n}$, trong một bài báo có nhan đề “Six standard deviations suffice” (sáu độ lệch chuẩn là đủ) [@spencer1985]. Vài năm sau, E. D. Gluskin tìm ra một chứng minh khác bằng hình học của các vật thể lồi. L. Lovász, J. Spencer và K. Vesztergombi định nghĩa độ lệch di truyền và độ lệch tuyến tính và chứng minh @thm:dsc-lindisc năm 1986 [@lovaszspencervesztergombi1986]. Năm 1996, J. Matoušek và J. Spencer chỉ ra rằng độ lệch của các cấp số cộng trong $[n]$ có cỡ $n^{1/4}$ [@matousekspencer1996]. Năm 1998, W. Banaszczyk chứng minh cận $O(\sqrt{t \log n})$ cho các hệ trong đó mỗi điểm nằm trong không quá $t$ tập [@banaszczyk1998].

Trong 25 năm, các chứng minh của định lý Spencer không cho thuật toán hiệu quả nào. N. Bansal đưa ra thuật toán đầu tiên năm 2010 [@bansal2010]. S. Lovett và R. Meka tìm ra bước đi trên cạnh của @sec:dsc-algorithms năm 2012, và bản đăng tạp chí xuất hiện năm 2015 [@lovettmeka2015].

## Đi tiếp từ đây

Chương 11 của tập này tìm một phép tô màu đạt cận của @thm:dsc-random bằng một thuật toán tất định, với các ước lượng bi quan. Khái niệm entropy đằng sau phép đếm hộp thuộc về lý thuyết thông tin, được trình bày trong một tập sau.

## Sách khác

[@alon2016, Chapter 13] trình bày độ lệch, với định lý Spencer, định lý Beck và Fiala và độ lệch tuyến tính. [@matousek1999, Chapter 4] trình bày độ lệch tổ hợp, với các phép tô màu một phần và các cận của Lovász, Spencer và Vesztergombi.
