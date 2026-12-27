---
title: "Vì sao là lúc này"
source: content/C9-cryptography/11-post-quantum/01-pqcs-opening.md
source_hash: "a83accd0"
translator: agent
reviewed_by: ""
---

Các Chương 5 đến 8 đã xây dựng các lược đồ khóa công khai. Trừ các chữ ký chỉ được làm từ hàm băm, mỗi lược đồ đó dựa trên một trong hai bài toán: phân tích một số lớn ra thừa số, hoặc tìm một lôgarit rời rạc trong một nhóm. Thuật toán Shor giải cả hai bài toán trong thời gian đa thức trên một máy tính lượng tử đủ lớn [@shor1997]. @sec:rsac-factoring chứng minh nửa cổ điển của lập luận cho bài toán phân tích ra thừa số (@prop:rsac-order-factoring): cấp của một phần tử khả nghịch ngẫu nhiên cho một thừa số. Máy tính lượng tử tìm cấp đó. Không ai biết khi nào một máy có kích thước này sẽ tồn tại, hoặc một máy như vậy có tồn tại hay không. Vậy vì sao các khóa phải thay đổi ngay bây giờ?

## Ghi lại bây giờ, giải mã về sau

Một kẻ tấn công trên mạng có thể chép các bản mã hôm nay và giữ chúng. Phép trao đổi khóa của một phiên cho khóa phiên cho bất kỳ ai giải được bài toán lôgarit rời rạc của phép trao đổi đó. Vậy một kẻ tấn công có được máy tính lượng tử vào một năm nào đó về sau sẽ đọc được, trong năm đó, mọi phiên đã ghi lại có phép trao đổi khóa bị kẻ tấn công phá. Một chữ ký thì khác. Một kẻ giả mạo có máy tính lượng tử có thể ký các văn bản từ ngày đó trở đi, nhưng một chữ ký đã được kiểm tra trước ngày đó là do chủ của khóa tạo ra. Vậy phép trao đổi khóa là phần cấp bách hơn. Một chữ ký phải được kiểm tra lại trong nhiều năm, chẳng hạn một chữ ký trên phần mềm mà các thiết bị kiểm tra mỗi lần khởi động, gặp cùng vấn đề như phép trao đổi khóa.

Ba con số quyết định có vấn đề hay không. Gọi $x$ là số năm mà một văn bản phải giữ bí mật, và $y$ là số năm mà việc chuyển đổi lược đồ cần. Gọi $z$ là số năm cho đến khi một kẻ tấn công có một máy tính lượng tử lớn. Một văn bản được gửi bằng lược đồ cũ vào ngày cuối cùng của việc chuyển đổi phải giữ bí mật cho đến $y + x$ năm kể từ bây giờ. Nếu $x + y > z$, kẻ tấn công đọc được văn bản đó trong lúc văn bản vẫn phải giữ bí mật. Giá trị của $z$ chưa biết, nhưng $x$ và $y$ thường đã biết, và chúng có thể lớn. Một số hồ sơ phải giữ bí mật trong nhiều thập kỷ, và việc chuyển một hệ thống lớn sang các lược đồ mới mất nhiều năm. Vậy việc chuyển đổi phải bắt đầu rất lâu trước $z$.

**Mật mã hậu lượng tử** là ngành nghiên cứu các lược đồ khóa công khai chạy trên máy tính thông thường và được tin là chống lại được các kẻ tấn công có máy tính lượng tử. Các lược đồ là cổ điển. Chỉ có kẻ tấn công là lượng tử. Độ an toàn của các lược đồ này dựa trên các bài toán chưa có thuật toán lượng tử hiệu quả nào được biết: các vectơ ngắn trong dàn, việc giải mã các mã tuyến tính ngẫu nhiên, và việc nghịch đảo và tìm va chạm của hàm băm.

Các lược đồ đối xứng cần ít thay đổi hơn. NIST kỳ vọng rằng các tiêu chuẩn của mình cho mã khối và hàm băm vẫn giữ được khả năng chống chịu đáng kể trước các tấn công lượng tử. Phương pháp lượng tử đã biết để tìm khóa là thuật toán Grover. Đây là một phép tìm kiếm tổng quát: thuật toán tìm một trong $N$ ứng viên trong khoảng $\sqrt{N}$ bước, bất kể phép kiểm tra một ứng viên là gì. Nhưng thuật toán cần một phép tính tuần tự dài, và thuật toán mất phần lớn lợi ích khi được chia thành các phần song song. Vì vậy NIST đo độ mạnh của các lược đồ khóa công khai mới bằng chi phí của các tấn công lên AES và SHA-2 [@nistpqccriteria2026].

## Cuộc thi của NIST

Tháng 12 năm 2016, NIST kêu gọi cả thế giới gửi các lược đồ khóa công khai loại này, và đến hạn chót ngày 30 tháng 11 năm 2017, NIST đã có 82 bản dự tuyển [@nistir8240]. Bất kỳ ai cũng có thể tấn công các ứng viên. @fig:pqcs-timeline trong phần mở đầu của chương cho thấy các vòng. Vòng 1 nhận 69 lược đồ vào tháng 12 năm 2017. Vòng 2 giữ lại 26 lược đồ vào tháng 1 năm 2019. Vòng 3 giữ lại 7 lược đồ vào vòng cuối và 8 lược đồ dự bị vào tháng 7 năm 2020. Ngày 5 tháng 7 năm 2022, NIST chọn bốn lược đồ: CRYSTALS-Kyber cho việc đóng gói khóa, và CRYSTALS-Dilithium, Falcon và SPHINCS+ cho chữ ký [@nistpqc2022]. Bản dự thảo của ba tiêu chuẩn được công bố vào ngày 24 tháng 8 năm 2023, và các tiêu chuẩn chính thức được công bố vào ngày 13 tháng 8 năm 2024.

| Tiêu chuẩn | Tên | Mục đích | Bài toán khó | Xuất phát từ |
| --- | --- | --- | --- | --- |
| FIPS 203 [@fips203] | ML-KEM | đóng gói khóa | dàn môđun | CRYSTALS-Kyber |
| FIPS 204 [@fips204] | ML-DSA | chữ ký | dàn môđun | CRYSTALS-Dilithium |
| FIPS 205 [@fips205] | SLH-DSA | chữ ký | hàm băm | SPHINCS+ |

Bảng liệt kê ba tiêu chuẩn. Các tên là dạng viết tắt của tiêu đề các tiêu chuẩn: cơ chế đóng gói khóa dựa trên dàn môđun, thuật toán chữ ký số dựa trên dàn môđun, và thuật toán chữ ký số không trạng thái dựa trên hàm băm. NIST nói rằng các tiêu chuẩn này “có thể và nên được đưa vào sử dụng ngay bây giờ”, và rằng NIST sẽ loại bỏ các thuật toán dễ bị tấn công lượng tử khỏi các tiêu chuẩn của mình chậm nhất vào năm 2035 [@nistpqc2026]. @sec:pqcs-next nêu tình trạng của các lược đồ khác vào tháng 12 năm 2026.

## Năm mức độ mạnh

Một chứng minh độ an toàn chặn lợi thế của một kẻ tấn công bởi lợi thế đối với một bài toán khó, và bài toán khó có một chi phí do các chuyên gia ước lượng. NIST yêu cầu mỗi bộ tham số của một lược đồ thuộc một trong năm hạng [@nistpqccriteria2026]. Một bộ tham số thuộc một hạng khi mỗi tấn công lên bộ tham số đó cần tài nguyên ít nhất là tương đương với tài nguyên của tấn công ở cột thứ hai.

| Hạng | Tấn công có cùng chi phí |
| --- | --- |
| 1 | tìm khóa của một mã khối có khóa 128 bit, như AES-128 |
| 2 | tìm va chạm của một hàm băm 256 bit, như SHA-256 |
| 3 | tìm khóa của một mã khối có khóa 192 bit, như AES-192 |
| 4 | tìm va chạm của một hàm băm 384 bit, như SHA-384 |
| 5 | tìm khóa của một mã khối có khóa 256 bit, như AES-256 |

Các hạng so sánh chi phí, không so sánh số bước, nên chúng vẫn có nghĩa khi các mô hình tính toán thay đổi. Mỗi tiêu chuẩn đưa ra các bộ tham số thuộc nhiều hạng. Các bộ ML-KEM-512, ML-KEM-768 và ML-KEM-1024 được công bố thuộc các hạng 1, 3 và 5 [@fips203]. Các bộ ML-DSA-44, ML-DSA-65 và ML-DSA-87 được công bố thuộc các hạng 2, 3 và 5 [@fips204]. Các bộ của SLH-DSA với đầu ra băm 16, 24 và 32 byte được công bố thuộc các hạng 1, 3 và 5 [@fips205].

::: check chk:pqcs-opening
1. Các hồ sơ phải giữ bí mật trong 10 năm, và việc chuyển đổi lược đồ mất 5 năm. Với giá trị $z$ đến mức nào thì có vấn đề?
2. Một lược đồ chữ ký và một phép trao đổi khóa đều bị phá vào năm 2040. Vì sao việc bị phá đó không thay đổi sự kiện rằng một hợp đồng được kiểm tra năm 2025 đã do chủ của khóa ký, trong khi việc bị phá đó mở được một thông điệp của năm 2025?
3. Một bộ tham số có tấn công tốt nhất tốn bằng một phép tìm khóa trên AES-192 thì thuộc hạng nào?
:::
