---
title: "Các tiêu chuẩn hậu lượng tử"
source: content/C9-cryptography/11-post-quantum/index.md
source_hash: "394d2844"
translator: agent
reviewed_by: ""
---

Một kẻ tấn công ghi lại lưu lượng đã mã hóa của bạn hôm nay có thể giữ nó trong hai mươi năm. Nếu đến lúc đó có một máy tính lượng tử lớn, thuật toán Shor sẽ tìm các thừa số của một môđun RSA và các lôgarit rời rạc của Chương 6 và 7, và lưu lượng cũ bị giải mã. Vậy một phép trao đổi khóa phải chống lại được cỗ máy đó ngay bây giờ, trước khi có người chế tạo nó, nếu có người nào đó chế tạo được. Tháng 8 năm 2024, NIST công bố ba tiêu chuẩn cho mục đích này, FIPS 203, 204 và 205 [@fips203; @fips204; @fips205].

::: figure fig:pqcs-timeline {fig=c9-pqcs-timeline width=1.0}
Quá trình của NIST cho các tiêu chuẩn hậu lượng tử, với số lược đồ trong mỗi vòng (vòng 3 có 7 lược đồ vào vòng cuối và 8 lược đồ dự bị). Các mốc thời gian cho đến các tiêu chuẩn của tháng 8 năm 2024 lấy từ lịch trình của dự án [@nistpqctimeline2026], và số bản dự tuyển lấy từ [@nistir8240]. Việc chọn HQC lấy từ [@nisthqc2025], vòng thứ ba của các chữ ký bổ sung lấy từ [@nistir8610], và kế hoạch loại bỏ các lược đồ cũ chậm nhất vào năm 2035 lấy từ [@nistpqc2026]. Tất cả các trang được đọc vào ngày 25 tháng 12 năm 2026.
:::

Chương này nghiên cứu phần toán học mà các tiêu chuẩn này dùng. Các khóa của chúng nằm trong một vành đa thức, và một phép biến đổi nhanh thực hiện phép nhân trong vành đó. Một phép biến đổi tổng quát biến một lược đồ an toàn trước tấn công chọn bản rõ thành một cơ chế đóng gói khóa an toàn trước tấn công chọn bản mã. Một người ký dừng lại và bắt đầu lại sẽ che giấu được khóa của mình. Một chữ ký chỉ dựa trên hàm băm được xây dựng từ các dây và cây của Chương 8. Chương kết thúc với tình trạng của các tiêu chuẩn vào tháng 12 năm 2026 và một liên kết tới lý thuyết mã.

## Mục tiêu

Sau chương này bạn có thể:

- giải thích vì sao các khóa phải thay đổi trước khi có một máy tính lượng tử lớn, và nêu tên ba tiêu chuẩn cùng các ngày tháng của chúng;
- tính toán trong vành $\mathbb{Z}_q[X]/(X^n + 1)$, với dấu trừ ở các số hạng bị vòng lại;
- phát biểu học với lỗi trên môđun, và viết mỗi đầu vào của bài toán này thành một đầu vào của LWE với ma trận có một khuôn mẫu;
- nhân trong vành bằng biến đổi lý thuyết số, và chứng minh rằng $X^{256} + 1$ phân tích được theo môđun 3329 thành 128 nhân tử bậc 2;
- phát biểu lược đồ nằm bên trong ML-KEM, chứng minh rằng lược đồ giải mã đúng và an toàn trước tấn công chọn bản rõ, và đếm số byte của các khóa và bản mã của lược đồ;
- chứng minh độ an toàn của phép biến đổi Fujisaki-Okamoto trong mô hình tiên tri ngẫu nhiên, với phần mất mát chính xác, và trình bày tấn công lên một lược đồ không có lần mã hóa thứ hai;
- chứng minh rằng phép loại bỏ làm cho phân phối của một câu trả lời của chữ ký độc lập với khóa;
- suy ra số lần thử trung bình của ML-DSA và kích thước các khóa và chữ ký của lược đồ từ các tham số;
- tính kích thước của mọi chữ ký SLH-DSA từ các tham số của nó;
- đọc tình trạng của một tiêu chuẩn từ NIST, cùng với ngày đọc.

## Kiến thức cần có

Từ A4 bạn cần [[quotient-ring|vành thương]] (@def:rquo-quotient-ring). Từ A5 bạn cần các đa thức chia đường tròn: các đa thức này bất khả quy trên $\mathbb{Q}$ (@thm:cycl-irreducible), và theo môđun một số nguyên tố, chúng phân tích theo cấp của số nguyên tố đó (@thm:cycl-mod-q). Từ A2 bạn cần cơ sở Fourier (@prop:cip-dft-unitary), và từ P1 bạn cần lấy mẫu loại bỏ (@thm:rejection-correct). Từ Chương 10 bạn cần học với lỗi, bài toán SIS và hệ mã hóa Regev cùng chứng minh độ an toàn của nó (@def:latw-lwe, @def:latw-sis, @def:latw-regev, @thm:latw-regev-secure). Từ tập này bạn cũng cần cách đi từ trò chơi này sang trò chơi khác của Chương 1 (@lem:secd-difference) và độ an toàn trước tấn công chọn bản rõ và chọn bản mã (@def:symc-cpa, @def:symc-cca). Bạn cần mô hình tiên tri ngẫu nhiên (@def:hmsg-random-oracle), mã hóa khóa công khai và cơ chế đóng gói khóa (@def:rsac-public-key-encryption, @def:rsac-kem), và mã hóa ElGamal (@def:dlgc-elgamal). Từ Chương 8 bạn cần các khóa Lamport và Winternitz, cây Merkle và lược đồ định danh Schnorr (@def:dsig-lamport, @alg:dsig-winternitz, @thm:dsig-merkle-many, @def:dsig-schnorr).
