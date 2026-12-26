---
title: "Ghi chú"
source: content/D14-computational-complexity/05-randomized-classes/notes.md
source_hash: "e324c490"
translator: agent
reviewed_by: ""
---

## Lịch sử

J. Gill định nghĩa các lớp $\mathrm{RP}$, $\mathrm{BPP}$, $\mathrm{ZPP}$ và $\mathrm{PP}$ vào năm 1977 [@gill1977]. Cũng trong năm đó, R. Solovay và V. Strassen công bố phép kiểm tra của mình cho các số nguyên tố [@solovay1977]. R. Freivalds đưa ra phép kiểm tra một tích trong một bài báo về các thuật toán xác suất nhanh [@freivalds1979]. S. Even, A. L. Selman và Y. Yacobi nghiên cứu các bài toán có hứa hẹn trong mối liên hệ với mật mã học [@evenselmanyacobi1984].

Việc một đa thức có ít nghiệm trong một hộp đã được R. DeMillo và R. Lipton [@demillolipton1978], R. Zippel [@zippel1979] và J. Schwartz [@schwartz1980] dùng cho các phép kiểm tra. O. H. Ibarra và S. Moran nghiên cứu các phép kiểm tra xác suất cho những chương trình gồm các phép cộng và phép nhân [@ibarramoran1983]. V. Kabanets và R. Impagliazzo cho thấy một phép kiểm tra không có đồng xu sẽ kéo theo những gì [@kabanetsimpagliazzo2004].

M. Sipser chứng minh rằng $\mathrm{BPP}$ nằm trong hệ phân cấp đa thức [@sipser1983], và C. Lautemann tìm ra chứng minh ngắn [@lautemann1983]. K.-I. Ko nghiên cứu điều gì xảy ra nếu $\mathrm{NP} \subseteq \mathrm{BPP}$ [@ko1982]; xem @exr:bppr-np-in-bpp.

G. A. Margulis dựng các đồ thị giãn nở tường minh đầu tiên vào năm 1973 [@margulis1973]. O. Gabber và Z. Galil đưa ra các hằng số [@gabbergalil1981], và S. Jimbo và A. Maruoka tìm ra một chứng minh dùng các tổng trên các căn của đơn vị [@jimboamaruoka1987]. Bước ngẫu nhiên cho các đường đi trong đồ thị vô hướng có từ năm 1979 [@aleliunas1979]. Gần ba mươi năm sau, O. Reingold bỏ được các đồng xu nhờ các đồ thị giãn nở [@reingold2008].

## Đi tiếp từ đây

Chương 6 nghiên cứu các mạch và xét lại câu hỏi của @sec:bppr-coins: các hàm khó cho các bộ sinh đối với $\mathrm{BPP}$. Vĩnh thức và lớp các bài toán đếm gắn với vĩnh thức là chủ đề của Chương 7. Các Chương 11 và 12 dùng các đồ thị giãn nở trong những chứng minh về các chứng chỉ có thể kiểm tra được bằng ít câu hỏi.

## Sách khác

[@arora2009, Chương 7] trình bày các lớp từ @sec:bppr-classes đến @sec:bppr-sigma-two, và [@arora2009, Chương 21] trình bày các đồ thị giãn nở và định lý Reingold. [@sipser2013, Mục 10.2] có một phần giới thiệu ngắn về $\mathrm{BPP}$. Bài tổng quan [@hoory2006] viết về các đồ thị giãn nở và các ứng dụng của chúng.
