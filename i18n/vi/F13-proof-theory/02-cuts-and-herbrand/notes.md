---
title: "Ghi chú"
source: content/F13-proof-theory/02-cuts-and-herbrand/notes.md
source_hash: "b2982f87"
translator: agent
reviewed_by: ""
---

## Lịch sử

Gentzen công bố phép tính dãy suy diễn và *Hauptsatz*, định lý nói rằng có thể khử các phép cắt, năm 1935 [@gentzen1935; @gentzen1935b]. Phần thứ hai của bài báo chứa dạng tăng cường cho các công thức dạng tiền tố, đó là @thm:focl-midsequent. Các dãy suy diễn của ông là các danh sách với hai vế. Tait làm việc với các tập ở một phía, và với phủ định là một phép toán, trong một bài báo năm 1968 về các phép suy dẫn vô hạn [@tait1968]. Phép tính của chúng tôi và cận $a + b$ của @lem:focl-reduction theo dạng này.

Định lý Herbrand ra đời trước Hauptsatz. Định lý này có trong luận án năm 1930 của ông [@herbrand1930], trong đó ông xét các công thức có mọi dạng, kể cả các công thức không có dạng tiền tố. Một bổ đề trong chứng minh là sai. Dreben, Andrews và Aanderaa công bố một phản ví dụ năm 1963 [@drebenandrewsaanderaa1963]. Có thể sửa lại chứng minh, và định lý là đúng. Nhiều cuốn sách chỉ phát biểu trường hợp của @thm:focl-herbrand dưới tên Herbrand. Buss so sánh các phiên bản năm 1995 và đưa ra một chứng minh của phiên bản tổng quát [@buss1995].

Việc dùng các ký hiệu hàm thay cho lượng từ bắt nguồn từ Löwenheim và Skolem, những người đã dùng chúng trong các mô hình. Hilbert có một cách khác để đưa các lượng từ ra khỏi các chứng minh. Trong phép tính epsilon của ông, hạng thức $\varepsilon x \, A$ gọi tên một đối tượng có tính chất $A$, nếu có đối tượng như vậy, và $\exists x \, A$ được viết là $A[\varepsilon x \, A/x]$. Tập thứ hai của Hilbert và Bernays trình bày lý thuyết này ở dạng của năm 1939, với một chứng minh của định lý Herbrand bằng phương pháp đó [@hilbertbernays1939].

Craig chứng minh định lý nội suy năm 1957 [@craig1957], từ một dạng của định lý Herbrand. Beth đã chứng minh định lý của ông về các định nghĩa năm 1953 [@beth1953], và @exr:focl-beth rút ra định lý này từ phép nội suy. Lyndon tìm ra phiên bản có dấu năm 1959 [@lyndon1959]. Phương pháp của @sec:focl-interpolation, tách mỗi dãy suy diễn của một phép suy dẫn, đến từ một bài báo của Maehara năm 1961 [@maehara1961]. F8 chứng minh các định lý của Craig và Beth từ tính compact (@thm:cpct-craig và @thm:cpct-beth). Chứng minh đó không cho phương pháp nào để tìm công thức nội suy.

Việc không thể tránh các tháp đã được chứng minh độc lập bởi Statman [@statman1979b] và Orevkov trong các bài báo năm 1979. Bài báo của Orevkov ra bản tiếng Anh năm 1982 [@orevkov1982]. Các dãy suy diễn trong @sec:focl-lower-bound theo kiểu của Orevkov, và chứng minh cận dưới qua một cấu trúc ngắn gọn vì các dãy suy diễn này chỉ có lượng từ $\exists$.

## Đi tiếp từ đây

Chương 4 dùng phép tính này với một quy tắc mới cho các số, quy tắc này có vô hạn tiền đề. Khi đó các chiều cao là các số thứ tự, và cũng bổ đề rút gọn ấy chặn chúng bằng các tổng số thứ tự. Ở đó quy nạp không phải là một tiên đề, và vì vậy lại khử được các phép cắt. Trong số học với các phép suy dẫn hữu hạn, không thể khử tất cả các phép cắt: Chương 8 giữ lại các phép cắt trên một lớp nhỏ các công thức và đọc các cận từ những gì còn lại.

Cuốn sách dự kiến F22 rút các hạng thức và các cận ra khỏi các chứng minh trong giải tích. Công cụ đầu tiên của nó là phương pháp của @sec:focl-herbrand. Phép tìm kiếm của @sec:focl-computing là khởi đầu của chứng minh tự động. Các chương trình làm việc này dùng phép phân giải, tìm các hạng thức bằng cách giải các phương trình giữa các hạng thức. Cuốn sách dự kiến D24 Độ phức tạp mạch và chứng minh hỏi các chứng minh trong logic mệnh đề phải dài đến đâu.

## Sách khác

- Troelstra và Schwichtenberg [@troelstra2000], Chương 3 đến 5, trình bày song song nhiều phép tính dãy suy diễn. Họ so sánh các quy tắc với các danh sách, với các đa tập và với các tập, và họ có các cận với chứng minh đầy đủ.
- Schwichtenberg [@schwichtenberg1977] trình bày trong một bài viết phép tính một phía, việc khử cắt với chiều cao và hạng, và bước chuyển sang các phép suy dẫn vô hạn. Bài viết này chuẩn bị cho Chương 4.
- Takeuti [@takeuti1987], Chương 1, giữ phép tính của Gentzen và chứng minh của ông. Chương đó cũng có định lý dãy suy diễn giữa và phép nội suy.
- Buss [@buss1998], Chương 1, là một bài tổng quan có chứng minh. Bài này đo kích thước của các phép suy dẫn, và trình bày định lý Herbrand, phép nội suy và phép phân giải.
- Avigad [@avigad2022], Chương 6 và 7, là một giáo trình gần đây ở trình độ của chương này. Mục 7.5 bàn về phép Skolem hóa trong các lý thuyết cổ điển.
