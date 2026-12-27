---
title: "Ghi chú"
source: content/C9-cryptography/07-elliptic-curves/notes.md
source_hash: "6bcc9ebe"
translator: agent
reviewed_by: ""
---

## Lịch sử

Miller và Koblitz đã độc lập đề xuất dùng nhóm các điểm của đường cong eliptic cho mật mã. Bài báo của Miller nằm trong kỷ yếu của CRYPTO '85, xuất bản năm 1986 [@miller1986]. Bài báo của Koblitz xuất bản năm 1987 [@koblitz1987]. Các tấn công dùng điểm có cấp nhỏ xuất hiện muộn hơn. Lim và Lee đã mô tả các tấn công này vào năm 1997 cho các nhóm số modulo $p$ [@limlee1997], và Biehl, Meyer và Müller đã chỉ ra các tấn công đường cong không hợp lệ vào năm 2000 [@biehl2000]. Năm 2006, Bernstein đưa ra Curve25519 cùng với thang trên tọa độ thứ nhất [@bernstein2006]. Năm 2007, Bernstein và Lange chứng minh rằng dạng Edwards với một giá trị $d$ không chính phương có luật cộng đầy đủ [@bernsteinlange2007]. Gallant, Lambert và Vanstone đưa ra cách tách một bội bằng một tự đồng cấu vào năm 2001 [@gallant2001].

Phép chuyển đầu tiên của một lôgarit sang một trường hữu hạn là phép chuyển của Menezes, Okamoto và Vanstone, năm 1993, dùng cặp ghép Weil [@mov1993]. Với đường cong dị thường, Semaev công bố một phương pháp cho các điểm cấp $p$ vào năm 1998 [@semaev1998], và Smart công bố phương pháp dùng phép nâng vào năm 1999 [@smart1999]. Thuật toán Miller cho cặp ghép xuất hiện trên một tạp chí vào năm 2004 [@miller2004].

Sau đó cặp ghép trở thành một công cụ. Joux đưa ra cách trao đổi khóa giữa ba bên trong một vòng [@joux2004], và Boneh và Franklin đưa ra mã hóa dựa trên định danh, trả lời câu hỏi mà Shamir đặt ra năm 1984 [@bonehfranklin2003, Mục 1]. Các đường cong cho cặp ghép xuất hiện theo từng họ, và bản đặc tả của IETF đưa ra BLS12-381 với mức an toàn dự kiến là 126 bit [@sakemi2026, Mục 4.2.1].

Charles, Goren và Lauter đã đề xuất hàm băm trên đồ thị các đường cong siêu kỳ dị [@charlesgorenlauter2009], và Jao và De Feo đã đề xuất trao đổi khóa SIDH. Bài tổng quan năm 2017 của De Feo trình bày cả hai [@defeo2017, Mục 13 và 14]. CSIDH xuất hiện năm 2018 [@castryck2018]. Năm 2022, Castryck và Decru đã khôi phục các số bí mật của SIDH từ ảnh của các điểm xoắn [@castryckdecru2023], và sau đó NIST đã loại SIKE khỏi vòng thứ tư [@nistir8545, Mục 3.4]. Vào tháng 5 năm 2026, NIST đã chọn SQIsign cho vòng thứ ba của quy trình cho các chữ ký bổ sung [@nistir8610].

## Đi tiếp từ đây

Chương 8 ký bằng các đường cong. EdDSA dùng dạng Edwards của @sec:eccp-edwards, và các chữ ký ngắn của Boneh, Lynn và Shacham dùng một cặp ghép của @sec:eccp-pairings. Chương 9 xây dựng các cam kết và các chứng minh trên các nhóm có cấp nguyên tố, và các nhóm của chương này được dùng ở đó. Chương 10 chuyển sang các dàn và các lược đồ không dựa trên lôgarit. Chương 11, Các tiêu chuẩn hậu lượng tử, trình bày các lược đồ mà NIST đã đưa thành tiêu chuẩn cho một thế giới có máy tính lượng tử cỡ lớn. Trong thế giới đó, các lược đồ của chương này đều không an toàn, có lẽ trừ các lược đồ trên đẳng giống.

## Sách khác

[@bonehshoup2023, Chương 15] trình bày các đường cong và các cặp ghép với các lợi thế chính xác, và mã hóa dựa trên định danh. [@washington2008, Chương 5 và 6] trình bày các tấn công của @sec:eccp-anomalous và @sec:eccp-mov với đầy đủ phần toán học, và các chương sau của sách chứng minh các tính chất của cặp ghép Weil. [@silverman2009, Chương XI] trình bày khía cạnh thuật toán, bao gồm các tấn công của chương này. [@defeo2017] là một bài nhập môn cẩn thận về đẳng giống cho mật mã.
