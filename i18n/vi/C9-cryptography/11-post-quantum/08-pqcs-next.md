---
title: "Tình hình hiện nay"
source: content/C9-cryptography/11-post-quantum/08-pqcs-next.md
source_hash: "9ac4bd8e"
translator: agent
reviewed_by: ""
---

Ba tiêu chuẩn của tháng 8 năm 2024 chỉ là một khởi đầu. Khóa và thông điệp trở nên lớn hơn, các lược đồ còn non trẻ, và NIST vẫn đang làm việc với các lược đồ khác. Mục này kể cách các lược đồ mới đi vào các giao thức hiện nay, những gì NIST còn đang chuẩn bị, và những gì người đọc nên chú ý. Tình trạng của mỗi tiêu chuẩn là tình trạng ghi trên các trang của NIST vào ngày 26 tháng 12 năm 2026.

## Hai trao đổi khóa cùng lúc

Một trao đổi khóa từ một cơ chế đóng gói khóa (@def:rsac-kem) rất đơn giản. Máy khách tạo một cặp khóa mới và gửi khóa công khai. Máy chủ đóng gói một khóa cho khóa công khai đó và gửi bản mã lại. Bây giờ cả hai bên giữ cùng một bí mật chung, và cặp khóa bị vứt bỏ sau lần chạy, điều này cho bí mật chuyển tiếp như trong @def:dsig-forward-secrecy.

Nhưng một lược đồ mới vài năm tuổi có thể bị một máy tính thông thường phá vỡ. Điều này đã xảy ra ngay trong cuộc thi, và có hai trường hợp nổi bật. Rainbow, một lược đồ chữ ký vào vòng cuối, đã bị một tấn công chạy hơn hai ngày một chút trên một máy tính xách tay tìm ra khóa bí mật của bộ tham số ở hạng 1, và NIST đã không chọn lược đồ này [@beullens2022; @nistir8413]. SIKE, một bản dự tuyển của vòng thứ tư [@nistir8545], được xây dựng trên trao đổi khóa SIDH, và Castryck và Decru đã tìm ra một tấn công cổ điển khôi phục khóa bí mật của SIDH [@castryckdecru2023]. Vậy các lần triển khai đầu tiên không thay thế trao đổi khóa cũ. Các lần triển khai đó chạy trao đổi khóa cũ và trao đổi khóa mới song song với nhau.

Một **trao đổi khóa lai** chạy hai trao đổi khóa trong cùng các thông điệp và suy ra các khóa phiên từ cả hai bí mật chung. Mục đích là để các khóa phiên vẫn bí mật nếu ít nhất một trong hai trao đổi khóa an toàn.

Lý do ngắn gọn khi phép suy ra khóa là một máy tiên tri ngẫu nhiên $F$ áp dụng cho cặp $(K_1, K_2)$ gồm hai bí mật và bản ghi. Giả sử kẻ tấn công không tính được $K_2$, trừ khi xảy ra một biến cố có xác suất không đáng kể. Giá trị $F(K_1, K_2, \dots)$ có phân phối đều và độc lập với mọi thứ khác, trừ khi kẻ tấn công hỏi $F$ tại một điểm có $K_2$ đúng. Với $q$ truy vấn, mỗi truy vấn đúng với xác suất không vượt quá $\epsilon$, theo cận hợp việc này có xác suất không vượt quá $q \epsilon$. Vậy khóa phiên là giả ngẫu nhiên ngay cả khi kẻ tấn công biết $K_1$. Trong TLS, phép suy ra khóa là HKDF, không phải một máy tiên tri ngẫu nhiên, và các chứng minh cho HKDF đòi hỏi nhiều công sức hơn; phác thảo này chỉ trình bày ý tưởng.

TLS 1.3 có một nhóm như vậy, X25519MLKEM768 [@rfc10024]. Quá trình bắt tay có dạng như trong Chương 8: một thông điệp từ máy khách kèm phần chia sẻ khóa của nó và một câu trả lời từ máy chủ.

1. Phần chia sẻ khóa của máy khách là khóa đóng gói của ML-KEM-768, dài 1184 byte, theo sau là phần chia sẻ X25519 dài 32 byte. Phần chia sẻ này có 1216 byte.
2. Phần chia sẻ khóa của máy chủ là bản mã của ML-KEM-768, dài 1088 byte, theo sau là phần chia sẻ X25519 dài 32 byte. Phần chia sẻ này có 1120 byte.
3. Bí mật chung là bí mật của ML-KEM, dài 32 byte, theo sau là bí mật của X25519, dài 32 byte. Bí mật chung có 64 byte và đi vào lịch khóa của TLS 1.3 ở vị trí của bí mật $g^{ab}$ của trao đổi khóa cũ.

Phần ML-KEM đứng trước, cả trong các phần chia sẻ khóa lẫn trong bí mật. Theo RFC, bí mật ML-KEM được đặt trước để phép suy ra khóa đáp ứng các quy định của NIST khi phần ML-KEM là lược đồ được phê duyệt [@rfc10024, Mục 5]. Hướng dẫn của NIST về các cơ chế đóng gói khóa, SP 800-227 của tháng 9 năm 2025, có một mục về các cách kết hợp như vậy giữa một lược đồ hậu lượng tử và một lược đồ cổ điển [@sp800227].

Cái giá nằm ở số byte. Một trao đổi khóa chỉ dùng X25519 gửi 32 byte mỗi chiều. Trao đổi khóa lai gửi khoảng 1.2 kilobyte mỗi chiều. @fig:pqcs-sizes minh họa các kích thước này bên cạnh các kích thước của chữ ký.

::: figure fig:pqcs-sizes {fig=c9-pqcs-sizes width=1.0}
Kích thước tính bằng byte của các giá trị công khai và của các giá trị được gửi lại, trên thang lôgarit. Với mỗi lược đồ, cột nhạt là khóa công khai hoặc giá trị công khai, và cột đậm là câu trả lời của bên kia hoặc chữ ký. Các số của ML-KEM, ML-DSA và SLH-DSA là các số của FIPS 203, 204 và 205 [@fips203; @fips204; @fips205]. X25519 gửi 32 byte mỗi chiều [@rfc10024], một chữ ký Ed25519 có 64 byte [@rfc8032], và khóa công khai của RSA-3072 được tính là môđun 384 byte của nó.
:::

Chữ ký tốn kém hơn trao đổi khóa. Một máy chủ TLS gửi một chuỗi chứng chỉ (@def:dsig-certificate) với một khóa công khai và một chữ ký trong mỗi chứng chỉ, và thêm một chữ ký trên bản ghi. Với ML-DSA-44, mỗi khóa công khai có 1312 byte và mỗi chữ ký có 2420 byte, so với 32 và 64 byte của Ed25519. Một chuỗi gồm hai chứng chỉ với một chữ ký trên bản ghi chứa hai khóa công khai và ba chữ ký. Với ML-DSA-44, con số đó là $2 \cdot 1312 + 3 \cdot 2420 = 9884$ byte, so với $2 \cdot 32 + 3 \cdot 64 = 256$ byte với Ed25519. Đây là một lý do vì sao trao đổi khóa chuyển đổi trước và chữ ký chuyển đổi sau: một trao đổi khóa phải an toàn ngay hôm nay trước việc bị ghi lại, còn một chữ ký chỉ cần an toàn vào thời điểm chữ ký được kiểm tra.

## Những gì NIST vẫn đang làm

**Falcon.** NIST đã chọn Falcon cho chữ ký vào tháng 7 năm 2022, bên cạnh Dilithium và SPHINCS+, cho các ứng dụng cần chữ ký nhỏ hơn chữ ký mà Dilithium cho. Giống như Dilithium và Kyber, Falcon được xây dựng trên các dàn có cấu trúc [@nistpqc2022]. Tiêu chuẩn sẽ là FIPS 206. Tại hội nghị của NIST vào tháng 9 năm 2025, tên dự kiến của tiêu chuẩn là FN-DSA, và NIST nói rằng bản dự thảo công khai đầu tiên sẽ sớm ra mắt [@perlner2025]. Trên trang của quá trình, được cập nhật ngày 14 tháng 12 năm 2026, NIST vẫn ghi FIPS 206 là “đang được phát triển” [@nistpqcprocess2026].

**HQC.** Ngày 11 tháng 3 năm 2025, NIST đã chọn HQC, một cơ chế đóng gói khóa từ các mã sửa lỗi, làm phương án dự phòng cho ML-KEM, “dựa trên toán học khác” [@nisthqc2025]. NIST đã dự kiến một bản dự thảo tiêu chuẩn trong khoảng một năm và một tiêu chuẩn chính thức vào năm 2027. Ngày 14 tháng 12 năm 2026, trang dự án của NIST nói về Falcon và HQC rằng “quá trình đó đang được tiến hành” [@nistpqc2026]. @sec:pqcs-link-d5 trình bày ý tưởng của các lược đồ dựa trên mã.

**Thêm lược đồ chữ ký.** NIST cũng tiến hành một quá trình thứ hai cho thêm các lược đồ chữ ký. Vào tháng 5 năm 2026, NIST đã đưa chín lược đồ vào vòng thứ ba: FAEST, HAWK, MAYO, MQOM, QR-UOV, SDitH, SNOVA, SQIsign và UOV [@nistir8610].

**Ít chữ ký hơn cho mỗi khóa.** Các bộ tham số của FIPS 205 cho phép $2^{64}$ chữ ký với mỗi khóa. Bản dự thảo SP 800-230 của tháng 4 năm 2026 thêm sáu bộ tham số của SLH-DSA với chữ ký nhỏ hơn và phép kiểm tra nhanh hơn, cho các khóa chỉ dùng để ký nhiều nhất $2^{24}$ thông điệp [@sp800230ipd]. Bản dự thảo nói rằng các bộ này không được phê duyệt cho mục đích sử dụng chung. Thời gian lấy ý kiến của bản dự thảo đã kết thúc vào tháng 6 năm 2026.

## Những điều cần chú ý

Một người đọc dùng các lược đồ này nên chú ý ba điều.

Trước hết là các tấn công mới. Rainbow và SIDH cho thấy một lược đồ có thể trông ổn trong nhiều năm rồi sụp đổ chỉ sau một bài báo. Các lược đồ của ba tiêu chuẩn đã được nghiên cứu nhiều hơn, nhưng việc nghiên cứu vẫn tiếp tục. Các bộ tham số có một khoảng dự phòng, và các hạng của @sec:pqcs-opening nói mỗi bộ phải đạt tới mức nào. Một trao đổi khóa lai bảo vệ trước việc một trong hai phần đột ngột bị phá vỡ.

Tiếp theo là các kênh kề. Một lược đồ đúng có thể làm lộ khóa của nó qua thời gian, điện năng hoặc lỗi phần cứng trong một chương trình viết cẩu thả. Các lược đồ dựa trên dàn lấy mẫu nhiễu và loại bỏ một số giá trị, và chương trình của các lược đồ này không được để thời gian chạy phụ thuộc vào các giá trị bí mật. @sec:pqcs-fo đã cho thấy một bit thông tin có thể làm được gì: một phép mở gói cho biết lần mã hóa thứ hai có thất bại không sẽ trao cho kẻ tấn công máy tiên tri mà phép biến đổi đã lấy đi. FIPS 203 gọi kết quả của phép so sánh đó là dữ liệu bí mật phải được xóa bỏ, và tiêu chuẩn không cho phép trả kết quả đó ra dưới bất kỳ dạng nào [@fips203].

Cuối cùng là kích thước của thông điệp. Một giao thức được xây dựng cho các khóa 32 byte có thể hỏng với các khóa 1200 byte, chẳng hạn khi một thông điệp không còn vừa trong một gói tin. Những vấn đề như vậy thuộc về kỹ thuật, không thuộc về toán học, nhưng chúng quyết định tốc độ của sự chuyển đổi.

::: check chk:pqcs-next
1. Vì sao một trao đổi khóa lai đưa cả hai bí mật chung vào phép suy ra khóa, mà không chỉ đưa bí mật hậu lượng tử?
2. Hai phần chia sẻ khóa của X25519MLKEM768 có tổng cộng bao nhiêu byte, và bao nhiêu byte trong số đó đến từ X25519?
3. Trong Falcon và HQC, lược đồ nào là lược đồ chữ ký, và mỗi lược đồ được xây dựng trên phần toán học nào?
:::
