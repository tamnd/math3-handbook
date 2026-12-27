---
title: "Ghi chú"
source: content/C9-cryptography/11-post-quantum/notes.md
source_hash: "e3473613"
translator: agent
reviewed_by: ""
---

## Lịch sử

McEliece đề xuất lược đồ của mình từ các mã Goppa vào năm 1978, và mã trong ví dụ của ông đã có độ dài 1024 [@mceliece1978]. Fujisaki và Okamoto đưa ra phép biến đổi của họ vào năm 1999; bản tạp chí ra đời năm 2013 [@fujisakiokamoto2013]. Hofheinz, Hövelmanns và Kiltz tách phép biến đổi thành hai bước với các cận chính xác, áp dụng được cả khi việc giải mã có thể thất bại [@hhk2017]. FIPS 203 trích dẫn cả hai bài báo cho phép biến đổi bên trong ML-KEM [@fips203].

Lyubashevsky đưa ra các chữ ký có hủy vào năm 2009, với các hộp đều như trong @thm:pqcs-aborts [@lyubashevsky2009]. Năm 2012, ông đưa ra dạng với các phân phối chuẩn [@lyubashevsky2012]. FIPS 204 trích dẫn cả hai bài báo là nguồn gốc của cách xây dựng trong tiêu chuẩn [@fips204].

Regev định nghĩa học với lỗi vào năm 2005, và bản tạp chí ra đời năm 2009 [@regev2009]. Lyubashevsky, Peikert và Regev đưa ra dạng trên vành tại EUROCRYPT 2010, với lược đồ trên $\mathbb{Z}_q[X]/(X^n + 1)$ mà K-PKE đi theo; bản tạp chí ra đời năm 2013 [@lpr2013]. Langlois và Stehlé định nghĩa các dạng môđun của SIS và LWE, nằm giữa các dạng thông thường và các dạng trên vành, và chứng minh rằng giải được các dạng này thì giải được các bài toán trường hợp xấu nhất trên các dàn môđun [@langloisstehle2015]. Kyber và Dilithium dùng các dạng môđun này, và FIPS 203 và 204 được xây dựng từ các bản đặc tả vòng thứ ba của hai lược đồ đó [@kyberspec2021; @dilithiumspec2021].

NIST kêu gọi các đề xuất vào ngày 20 tháng 12 năm 2016 [@nistpqctimeline2026] và nhận được 82 bản dự tuyển [@nistir8240]. NIST chọn bốn lược đồ vào ngày 5 tháng 7 năm 2022 [@nistpqc2022] và công bố FIPS 203, 204 và 205 vào ngày 13 tháng 8 năm 2024. Trong cuộc thi, khóa bí mật của Rainbow bị một tấn công chạy hơn hai ngày một chút trên một máy tính xách tay tìm ra [@nistir8413], và lược đồ đẳng giống SIKE sụp đổ trước tấn công của Castryck và Decru [@castryckdecru2023].

## Đi tiếp từ đây

@sec:pqcs-next liệt kê các công việc mà NIST vẫn đang làm: FN-DSA từ Falcon, HQC từ các mã, và các lược đồ chữ ký khác của đợt kêu gọi bổ sung. Mỗi lược đồ có chứng minh an toàn riêng và các kiểu thất bại riêng, nên phương pháp của chương này áp dụng được cho chúng: đọc bài toán khó, phép biến đổi, và các kích thước. Trao đổi khóa lai của mục đó nối chương này với các giao thức của Chương 8. Các mã của @sec:pqcs-link-d5 dẫn trở lại D5.

## Sách khác

[@katzlindell2020, Chương 14] trình bày mật mã hậu lượng tử trong khuôn khổ một giáo trình. [@peikert2016] khảo sát các bài toán dàn nằm dưới ML-KEM và ML-DSA và các chứng minh của chúng. Ba tiêu chuẩn [@fips203; @fips204; @fips205] là tài liệu tham khảo chính xác cho mọi tham số, định dạng byte và phép kiểm tra; các tiêu chuẩn này dài, và người đọc nên bắt đầu với phần tổng quan trong Mục 3 của mỗi tiêu chuẩn.
