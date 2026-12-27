---
title: "Ghi chú"
source: content/A15-finite-group-theory/03-schur-zassenhaus-hall/notes.md
source_hash: "bc50a9cc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1904 của Schur về các biểu diễn xạ ảnh cho một phần bù của một nhóm con nằm trong tâm có cấp nguyên tố cùng nhau với chỉ số [@schur1904]. Zassenhaus viết định lý tổng quát vào giáo trình năm 1937 của ông. Ông ghi nhận phần tồn tại là của Schur và chứng minh tính liên hợp khi $N$ hoặc $G/N$ giải được [@zassenhaus1937]. Định lý cấp lẻ năm 1963 bỏ được giả thiết này [@feitthompson1963]. Gaschütz công bố định lý của ông về các $p$-nhóm con chuẩn tắc abel năm 1952, trong một bài báo về các mở rộng của nhóm hữu hạn [@gaschutz1952].

P. Hall chứng minh năm 1928 rằng một nhóm giải được cấp $mn$, với $m$ và $n$ nguyên tố cùng nhau, có một nhóm con cấp $m$. Ông cũng chứng minh rằng tất cả các nhóm con cấp $m$ liên hợp với nhau [@hall1928]. Định lý đảo ra đời tiếp theo vào năm 1937, với định lý Burnside làm bước khởi đầu của quy nạp [@hall1937]. Một năm sau là bài báo của ông về các hệ Sylow [@hall1938]. Bổ đề về ba nhóm con giải được là một trường hợp đặc biệt của một định lý mà Wielandt công bố năm 1960 [@wielandt1960].

Bài báo năm 1954 của Huppert viết về các nhóm con tối đại của các nhóm hữu hạn, và @thm:schz-huppert được xem là kết quả của bài báo ấy [@huppert1954]. Carter tìm ra các nhóm con mang tên ông năm 1961 [@carter1961]. Bổ đề Glauberman có từ năm 1964 [@glauberman1964].

## Đi tiếp từ đây

Tác động nguyên tố cùng nhau là một công cụ hằng ngày trong phần còn lại của cuốn sách này. Chương 5 dùng nó để quyết định khi nào một nhóm có một $p$-phần bù chuẩn tắc. Trong Chương 6, một nhóm Frobenius là một tích nửa trực tiếp với các cấp nguyên tố cùng nhau, và @thm:schz-abelian tìm phần bù của nó khi hạt nhân là abel. Chương 11 xem xét chứng minh của định lý cấp lẻ, định lý này bỏ được các giả thiết về tính giải được trong @thm:schz-conjugacy và @lem:schz-glauberman. A10 giải thích @thm:schz-abelian và @thm:schz-gaschutz bằng các nhóm $H^1$ và $H^2$. Nhóm thứ nhất mô tả các lớp liên hợp của các phần bù, và nhóm thứ hai mô tả cản trở đối với một phần bù.

## Sách khác

[@isaacs2008, Chapter 3] trình bày các phần bù, các nhóm con Hall và tác động nguyên tố cùng nhau, trong đó các nhóm con Hall đứng trước tác động nguyên tố cùng nhau. [@kurzweil2004, Chapters 3, 6 and 8] ngắn hơn và có cả một chương về các nhóm tác động lên các nhóm. [@huppert1967, Chapters I and VI] là bản trình bày dài nhất, với các hệ Sylow, các nhóm con Carter và các nhóm siêu giải được. [@aschbacher2000, Chapter 6] thì ngắn gọn. Về thuật toán, xem [@holt2005].

Mathlib có phần tồn tại của định lý Schur-Zassenhaus dưới tên `Subgroup.exists_right_complement'_of_coprime`, và cũng kết quả ấy với phần bù ở phía bên kia [@mathlib2026]. Các nhóm con Hall, tác động nguyên tố cùng nhau, các nhóm con Carter, các nhóm siêu giải được và tính liên hợp của các phần bù không có ở đó.
