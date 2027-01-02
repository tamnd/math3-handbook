---
title: Ghi chú
source: content/C24-control-theory/01-feedback/notes.md
source_hash: "c501e0ce"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1868, Maxwell nghiên cứu các bộ điều tốc của máy hơi nước [@maxwell1868]. Ông quy tính ổn định của chúng về điều kiện là mọi nghiệm thực, và phần thực của mọi nghiệm phức, của một phương trình đều âm. Ở trang thứ hai của bài báo, ông viết rằng ông chưa thể xác định đầy đủ các điều kiện này cho các phương trình có bậc cao hơn ba. Năm 1895, Hurwitz trả lời câu hỏi đó cho mọi bậc [@hurwitz1895]. Ở trang đầu tiên, tr. 273, ông nói rằng câu hỏi đến từ người đồng nghiệp Stodola của ông, người đã dùng kết quả này để điều chỉnh các tuabin ở Davos. Định lý với các định thức mà @cor:fbck-hurwitz-minors chứng minh nằm ở tr. 274. Năm 1932, Nyquist chuyển sang các bộ khuếch đại có phản hồi [@nyquist1932]. Quy tắc của ông ở tr. 136 quyết định tính ổn định chỉ từ đường cong mà độ lợi phức của vòng hở vẽ ra trong mặt phẳng, và Chương 8 chứng minh quy tắc đó.

## Đi tiếp đến đâu

Chương 2 hỏi điều khiển có thể tới được những trạng thái nào. Chương đó dùng ánh xạ điểm cuối của @thm:fbck-variational và công thức nghiệm của @prop:fbck-linear. Chương 4 đặt các nghiệm của $\det(s I - A - B K)$ vào chỗ ta muốn, và phép kiểm tra Hurwitz của @cor:fbck-hurwitz-minors quyết định một độ lợi cho trước có dùng được hay không. Chương 5 dùng các luật điều khiển chỉ liên tục, và nói rõ ở đó nghiệm của vòng kín là gì. Chương 9 và 10 dùng @prop:fbck-start cho một $f$ không có đạo hàm theo $u$.

## Sách khác

Cuốn sách của Sontag [@sontag1998] gần với chương này nhất. Chương 1 của sách so sánh phản hồi với điều khiển tính sẵn từ trước. Chương 2 của sách tính vi phân của ánh xạ điểm cuối và trình bày việc lấy mẫu, và Phụ lục C của sách chứng minh sự tồn tại với các điều khiển đo được. Cuốn sách của Åström và Murray [@astrommurray2008] giải thích phản hồi cho các nhà khoa học và kỹ sư, với nhiều ví dụ trong ba chương đầu. Chương 3 của cuốn sách của Coron [@coron2007] trình bày tính điều khiển được của các hệ phi tuyến trong số chiều hữu hạn. Chương 3 của cuốn sách của Liberzon [@liberzon2012] thiết lập các hệ điều khiển và biến phân thứ nhất của một chi phí. Bechhoefer [@bechhoefer2021] viết cho các nhà vật lý và có một chương về các giới hạn của điều khiển.
