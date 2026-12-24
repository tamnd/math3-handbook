---
title: Ghi chú
source: content/T1-elementary-number-theory/02-primitive-roots/notes.md
source_hash: "4e46f54a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euler đặt tên cho căn nguyên thủy trong một bài báo viết năm 1772 và in năm 1774 [@euler1774]. Ông nghiên cứu số dư của các lũy thừa $a^k$ modulo một số nguyên tố $p$, và chỉ ra rằng số các số dư này chia hết $p - 1$. Sau đó ông khẳng định rằng với mọi số nguyên tố, có những phần tử khả nghịch mà các lũy thừa của chúng cho đủ $p - 1$ số dư, và có $\varphi(p - 1)$ phần tử như vậy. Lập luận của ông đếm các nghiệm của $x^d \equiv 1$, nhưng có một lỗ hổng, và cố gắng sau đó của Legendre cũng có một lỗ hổng.

Gauss đưa ra các chứng minh đầy đủ đầu tiên trong Phần 3 của cuốn *Disquisitiones Arithmeticae* năm 1801 [@gauss1801]. Ông chứng minh sự tồn tại của căn nguyên thủy modulo một số nguyên tố bằng phép đếm của @thm:ord-sum-phi, và ông xử lý các lũy thừa của số nguyên tố và thừa số 2 như trong @sec:ord-which-n. Ông đưa ra từ “chỉ số” và các quy tắc của @prop:ord-index-rules, và so sánh chỉ số với lôgarit. Trong Phần 6, ông dùng chỉ số để tính các chữ số thập phân của phân số, chủ đề của @sec:ord-decimals. Jacobi in các bảng chỉ số cho mọi số nguyên tố dưới 1000 trong cuốn *Canon Arithmeticus* năm 1839, và những bảng như vậy được dùng để tính toán cho đến khi máy tính thay thế chúng.

Robert Carmichael đưa ra hàm $\lambda_C$ năm 1910 [@carmichael1910]. Trong cùng bài viết đó, ông chỉ ra rằng $a^{560} \equiv 1 \pmod{561}$ với mọi phần tử khả nghịch $a$, dù $561 = 3 \cdot 11 \cdot 17$ là hợp số. Những số như vậy nay mang tên ông, và Chương 11 sẽ trở lại với chúng.

Whitfield Diffie và Martin Hellman công bố phép trao đổi của họ năm 1976 [@diffie1976]. Bài báo của họ cũng đề xuất ý tưởng khóa công khai, mà RSA biến thành hiện thực một năm sau đó. Phương pháp bước nhỏ bước lớn, @alg:ord-bsgs, được Daniel Shanks mô tả vào khoảng năm 1971. Nó cho thấy vì sao số nguyên tố $p$ phải lớn: với phương pháp này, một chỉ số modulo $p$ tốn khoảng $\sqrt p$ bước.

Emil Artin phát biểu giả thuyết của mình trong một cuộc trò chuyện với Helmut Hasse năm 1927, cùng với một dự đoán cho tỉ lệ các số nguyên tố. Các tính toán sau này cho thấy dự đoán cần được hiệu chỉnh với một số giá trị của $a$, và dạng đã hiệu chỉnh vẫn là một giả thuyết. Christopher Hooley chứng minh nó năm 1967 với giả thuyết Riemann tổng quát [@hooley1967]. Không dùng giả thiết đó, Roger Heath-Brown chứng minh năm 1986 rằng có nhiều nhất hai số nguyên tố làm nó sai [@heathbrown1986], dựa trên công trình của Rajiv Gupta và Ram Murty. Nhưng tính đến tháng 12 năm 2026, chưa có chứng minh nào đã được bình duyệt cho thấy một số nguyên $a$ cụ thể là căn nguyên thủy modulo vô hạn số nguyên tố (@sec:ord-decimals).

## Đi tiếp từ đây

Chương 3 dùng một căn nguyên thủy để chứng minh tiêu chuẩn Euler: một phần tử khả nghịch modulo $p$ là số chính phương khi và chỉ khi chỉ số của nó chẵn, trường hợp $k = 2$ của @thm:ord-power-residue. Chương 11 chứng minh $n$ là số nguyên tố bằng cách tìm một phần tử khả nghịch cấp $n - 1$, như trong @prop:ord-test, và nghiên cứu các số Carmichael. Chương 12 dùng cấp để giải các bài toán về lũy thừa. Ngoài tập này, A3 chỉ ra rằng các nhóm của @thm:ord-which-n là nhóm cyclic và mọi nhóm abel hữu hạn đều là tích của các nhóm cyclic. Các hàm trên $(\mathbb{Z}/n\mathbb{Z})^{\times}$ xây dựng từ chỉ số dẫn đến các đặc trưng mà Dirichlet dùng để chứng minh rằng mọi cấp số $a, a + n, a + 2n, \dots$ với $\gcd(a, n) = 1$ chứa vô hạn số nguyên tố.

## Sách khác

[@irelandrosen1990, Chapter 4] chứng minh cấu trúc của $(\mathbb{Z}/n\mathbb{Z})^{\times}$ với mọi $n$, dùng nhiều đại số hơn và ít ví dụ hơn. [@nivenzuckerman1991, Section 2.8] trình bày căn nguyên thủy và thặng dư lũy thừa với nhiều bài tập. [@knuth1997, Section 3.2.1.2] dùng $\lambda_C$ và căn nguyên thủy để chọn hệ số nhân của một bộ sinh số ngẫu nhiên.
