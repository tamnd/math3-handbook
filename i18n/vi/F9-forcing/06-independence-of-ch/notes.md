---
title: "Ghi chú"
source: content/F9-forcing/06-independence-of-ch/notes.md
source_hash: "cba1ddea"
translator: agent
reviewed_by: ""
---

## Lịch sử

Paul Cohen thông báo các kết quả của mình vào mùa xuân năm 1963 và công bố chúng trong hai phần [@cohen1963; @cohen1964]. Một bản thảo tháng 4 năm 1963 đã có bốn kết quả trong số đó. Hai kết quả đầu là một số thực mới, và nhiều số thực mới cùng với việc CH sai. Trong mô hình thứ ba, các số thực không có thứ tự tốt nào, và trong mô hình thứ tư, tiên đề chọn sai với một họ đếm được các cặp. Cohen tự mình tìm ra bổ đề hệ Δ và dùng nó để chỉ ra rằng các bản số được bảo toàn. Tháng 6 năm 1963, Cohen và Robert Solovay, mỗi người một cách độc lập, tìm ra rằng continuum trong mô hình đầu tiên mà CH sai là đúng $\aleph_2$ [@kanamori2008]. Cuốn sách của Cohen trình bày các chứng minh ở dạng của năm 1966 [@cohen1966].

Bổ đề hệ Δ cho các họ không đếm được các tập hữu hạn có nguồn gốc từ một bài báo ngắn của N. A. Shanin [@shanin1946]. Erdős và Rado nghiên cứu các hệ như vậy cho các tập có lực lượng tùy ý, và đưa ra chặn trong Mục 6.9 [@erdosrado1960]. Solovay xác định những giá trị mà $2^{\aleph_0}$ có thể nhận [@solovay1965]. William Easton làm việc này cho mọi bản số chính quy cùng một lúc [@easton1970].

Mô hình của Mục 6.8 thường được gọi là mô hình Cohen cơ bản. Ý tưởng dùng các hoán vị để có một mô hình mà tiên đề chọn sai đã có từ trước: Fraenkel và Mostowski đã dựng các mô hình của lý thuyết tập hợp với các nguyên tử theo cách này. Năm 1963, Solomon Feferman và Azriel Lévy tìm ra một mô hình của ZF mà trong đó tập các số thực là hợp của đếm được tập đếm được [@kanamori2008]. J. D. Halpern và Lévy chứng minh rằng trong mô hình Cohen cơ bản, mỗi đại số Boole có một ideal nguyên tố, mặc dù tiên đề chọn sai [@halpernlevy1971].

## Đi tiếp từ đây

Chương 7 nghiên cứu điều kiện xích đếm được và các biến thể của nó, và hỏi những poset nào khác bảo toàn các bản số. Chương 8 thay đổi $2^{\kappa}$ cho nhiều bản số $\kappa$ cùng một lúc. Chương 9 cưỡng bức hết lần này đến lần khác, và được một mô hình mà trong đó mọi tập gồm $\aleph_1$ số thực đều có độ đo không và giả thuyết Suslin đúng. Chương 12 kể lại việc định lý của Mục 6.4 đã được kiểm tra bằng máy tính như thế nào.

Cùng định lý này có một chứng minh bằng các bó: các điều kiện trở thành các tập mở của một site, và các tên trở thành các đối tượng của một topos. Tập F10 về các phạm trù và các topos trình bày chứng minh đó.

## Sách khác

Cuốn sách [@kunen2011, Chapters III and IV] gần với chương này nhất, và trình bày kỹ hơn về tổ hợp của điều kiện xích đếm được. Cuốn sách [@jech2003, Chapters 14 and 15] dùng các mô hình có giá trị Boole, và có một mục về các mô hình con đối xứng với nhiều ví dụ hơn. Nik Weaver giải thích forcing cho các nhà toán học thuộc những lĩnh vực khác, với nhiều ứng dụng ngắn [@weaver2014]. Trong Lean với Mathlib, CH là đẳng thức `Cardinal.continuum = Cardinal.aleph 1` giữa hai bản số của thư viện. Jesse Han và Floris van Doorn đã chứng minh tính độc lập trong Lean 3 [@han2020].
