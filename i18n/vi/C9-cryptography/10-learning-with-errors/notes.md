---
title: "Ghi chú"
source: content/C9-cryptography/10-learning-with-errors/notes.md
source_hash: "09a1c184"
translator: agent
reviewed_by: ""
---

## Lịch sử

Minkowski đặt nền móng cho hình học số trong một cuốn sách có phần đầu ra đời năm 1896, với định lý về vật lồi là công cụ chính [@minkowski1896]. Năm 1914, Blichfeldt tìm ra nguyên lý dời các mảnh vào cùng một ô [@blichfeldt1914]. Trong phần lớn thế kỷ hai mươi, các dàn phục vụ lý thuyết số, và các thuật toán trên dàn chỉ dành cho số chiều nhỏ.

Thuật toán LLL năm 1982 đã thay đổi điều đó. Lenstra, Lenstra và Lovász thiết kế thuật toán để phân tích các đa thức có hệ số hữu tỉ, và thuật toán rút gọn một cơ sở trong thời gian đa thức với mọi số chiều [@lenstralenstralovasz1982]. Năm 1986, Babai bổ sung thuật toán mặt phẳng gần nhất [@babai1986]. Trong những năm sau đó, LLL trở thành một công cụ tấn công, trước hết là đối với các hệ mã cái túi và về sau là đối với các chữ ký có số dùng một lần yếu. Năm 2001, Howgrave-Graham và Smart đưa ra tấn công của Mục 10.3 cho DSA [@howgravegraham2001].

Bước ngoặt đến vào năm 1996, khi Ajtai chứng minh rằng SIS trên các đầu vào ngẫu nhiên khó như một bài toán dàn trong trường hợp xấu nhất [@ajtai1996]. Ajtai và Dwork xây dựng một hệ mã trên loại chứng minh này, còn Hoffstein, Pipher và Silverman đề xuất NTRU, một hệ mã nhanh trên các dàn đặc biệt nhưng không có chứng minh như vậy. Bài khảo sát của Peikert kể lại cả hai câu chuyện [@peikert2016, Mục 3.1 và 3.2]. Micciancio và Regev đưa ra tham số làm trơn và dùng nó để làm các phép quy dẫn chặt hơn [@micciancioregev2007].

Regev định nghĩa học với lỗi vào năm 2005 và chứng minh độ khó của bài toán bằng một phép quy dẫn lượng tử; bản tạp chí ra đời năm 2009 [@regev2009]. Hệ mã của ông là hệ mã của Mục 10.6, và chứng minh của ông là chứng minh của Mục 10.8. Năm 2009, Peikert đưa ra một phép quy dẫn cổ điển cho GapSVP, với môđun là hàm mũ theo số chiều [@peikert2009]. Sau đó, việc tìm một hệ mã đứng vững trước thuật toán Shor [@shor1997] đã làm cho LWE trở nên thực dụng. Năm 2024, NIST công bố ML-KEM, một tiêu chuẩn có độ an toàn dựa trên một dạng của LWE trên môđun [@fips203].

## Đi tiếp từ đây

Chương 11 biến lược đồ của Regev thành các tiêu chuẩn. Chương đó thay ma trận $A$ bằng các ma trận trên vành $\mathbb{Z}_q[x]/(x^{256} + 1)$, để một khóa chỉ tốn vài kilobyte chứ không phải vài megabyte. Chương đó mã hóa mỗi lần 256 bit, mỗi bit trong một hệ số của một đa thức, một ý tưởng gần với ma trận các bí mật của @exr:latw-many-bits. Chương đó cũng thêm một phép biến đổi chống lại tấn công chọn bản mã, vì những thay đổi mà @pit:latw-regev-malleable mô tả. Các chữ ký của Chương 11 dựa trên SIS và LWE trên cùng các vành đó.

Khi Peikert viết bài khảo sát của mình, có hai câu hỏi còn bỏ ngỏ [@peikert2016, Mục 7.1]. Có một phép quy dẫn cổ điển làm được mọi điều mà phép quy dẫn lượng tử làm không? Phép quy dẫn của Peikert chỉ áp dụng cho GapSVP và cần một môđun lớn. Cấu trúc thêm vào của vành và môđun có mở đường cho các tấn công mới không? Các định lý về trường hợp xấu nhất nói về một thừa số cỡ $n/\alpha$, và các tham số của các tiêu chuẩn đến từ các tấn công tốt nhất đã biết, là những họ hàng mạnh hơn của LLL, chứ không đến từ các định lý.

## Sách khác

[@peikert2016, Mục 2, 4 và 5] trình bày các dàn, SIS, LWE và các cách xây dựng, với các phép quy dẫn chi tiết hơn chương này. [@miccianciogoldwasser2002, Chương 1 và 2] chứng minh cẩn thận các sự kiện cơ bản về dàn và thuật toán LLL, và các chương sau chứng minh các kết quả về độ khó. [@katzlindell2020, Mục 14.3] trình bày mã hóa khóa công khai cho một thế giới có máy tính lượng tử, bằng ngôn ngữ các trò chơi của Chương 1. [@bonehshoup2023, Chương 17] là một giáo trình dài hơn về mật mã dựa trên dàn. [@cassels1997] là cuốn sách kinh điển về hình học số.
