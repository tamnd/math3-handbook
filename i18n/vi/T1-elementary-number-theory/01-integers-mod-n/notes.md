---
title: Ghi chú
source: content/T1-elementary-number-theory/01-integers-mod-n/notes.md
source_hash: "96331449"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các bài toán về số dư đã có từ lâu. Bài toán của Sunzi, từ một sách hướng dẫn Trung Hoa của thế kỷ 3 đến thế kỷ 5, hỏi một số có các số dư cho trước modulo 3, 5 và 7. Phương pháp Garner trong @sec:zn-computing giải nó lần lượt từng môđun một. Nhưng trong một thời gian dài mỗi bài toán như vậy được giải riêng, không có một ngôn ngữ chung.

Gauss đưa ra ngôn ngữ đó trong cuốn *Disquisitiones Arithmeticae* năm 1801 của ông [@gauss1801]. Ông đưa ra từ môđun và ký hiệu $\equiv$ trong hai điều đầu tiên của cuốn sách. Phần 2 của cuốn sách bàn về các phương trình đồng dư bậc nhất và các hệ của chúng, với các kết quả của @sec:zn-linear và @sec:zn-crt. Trong điều 43 Gauss chứng minh rằng một phương trình đồng dư bậc $m$ modulo một số nguyên tố có nhiều nhất $m$ nghiệm, và ông nói rằng Lagrange đã tìm ra điều này trước tiên. Ông ghi nhận rằng định lý sai với các môđun là hợp số.

Định lý Wilson có một lịch sử lạ, được Weil kể lại [@weil1984]. Edward Waring phát biểu nó trong cuốn *Meditationes Algebraicae* năm 1770 và ghi công cho học trò của ông là John Wilson, nhưng cả hai đều không có chứng minh. Lagrange chứng minh nó năm 1771 bằng cách so sánh các hệ số của hai đa thức, ý tưởng của @exr:zn-wilson-history. Trong các điều 76 đến 78 Gauss kể lại câu chuyện này và chứng minh định lý bằng cách ghép các nghịch đảo thành cặp. Trong điều 78 ông phát biểu kết quả của @exr:zn-gauss-product về tích của các phần tử khả nghịch modulo một $n$ bất kỳ.

Kurt Hensel đưa ra các số $p$-adic năm 1897 [@hensel1897]. Ông viết một số dưới dạng một chuỗi $a_0 + a_1 p + a_2 p^2 + \dots$ theo các lũy thừa của một số nguyên tố và tìm các chữ số của nó lần lượt từng chữ số một, như trong @fig:zn-hensel-tree. Phép nâng của @thm:zn-hensel là một bước của cách dựng đó, và kết quả cho các số $p$-adic mang tên ông.

Năm 1959 Harvey Garner đề xuất chế tạo các máy tính lưu một số nguyên bằng các số dư của nó modulo nhiều môđun nguyên tố cùng nhau [@garner1959]. Khi đó tổng và tích được tính modulo mọi môđun cùng lúc, không có phép nhớ giữa chúng, và @alg:zn-crt chuyển các số dư trở lại các chữ số thông thường. Các chương trình hiện đại dùng cùng ý tưởng này để nhân những số rất lớn. Việc tìm cách ngắn nhất để tính $x^e$, các dãy cộng của @sec:zn-computing, được Knuth bàn kỹ [@knuth1997, Section 4.6.3].

## Đi tiếp từ đây

Phần còn lại của tập làm việc bên trong $(\mathbb{Z}/n\mathbb{Z})^{\times}$. Chương 2 nghiên cứu cấp của các phần tử khả nghịch, chứng minh bằng @thm:zn-lagrange rằng $(\mathbb{Z}/p\mathbb{Z})^{\times}$ có một phần tử mà các lũy thừa của nó cho mọi phần tử khả nghịch, và xác định những $n$ nào có tính chất này. Chương 3 và 4 hỏi những phần tử khả nghịch nào là bình phương, và cách đếm nghiệm của @prop:zn-root-count trở lại với $x^2 \equiv a$. Chương 11 kiểm tra tính nguyên tố bằng bình phương lặp, phân tích các số ra thừa số, và trở lại với RSA, dùng định lý Euler, @alg:zn-power-mod và @alg:zn-crt. Gói `modarith` được nhập trong tất cả các chương đó. Ngoài tập này, A3 xem $(\mathbb{Z}/n\mathbb{Z})^{\times}$ như một nhóm, và T2 và T5 tiếp tục với các số $p$-adic của Hensel.

## Sách khác

[@irelandrosen1990, Chapters 3 and 4] bàn về đồng dư thức, định lý phần dư Trung Hoa như một phát biểu về vành, và cấu trúc của các phần tử khả nghịch modulo $n$, với nhịp nhanh hơn và nhiều đại số hơn. [@nivenzuckerman1991, Chapter 2] bàn về đồng dư thức, định lý phần dư Trung Hoa, môđun là lũy thừa nguyên tố và tính toán nhanh, với nhiều bài tập, và đi tiếp tới căn nguyên thủy.
