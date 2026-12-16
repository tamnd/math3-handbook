---
title: Ghi chú
source: content/T1-elementary-number-theory/03-quadratic-residues/notes.md
source_hash: "19b53689"
translator: agent
reviewed_by: ""
---

## Lịch sử

Fermat biết những số nguyên tố nhỏ nào chia hết các số dạng $x^2 + 1$ và $x^2 - 2$, và Euler dành nhiều năm cho câu hỏi những số nguyên tố nào chia hết $x^2 - a$. Ông tìm ra tiêu chuẩn của @thm:qres-euler-criterion vào những năm 1740 và chứng minh nó trong một bài báo viết năm 1755 và in năm 1761 [@euler1761]. Trong cùng công trình đó, ông nghiên cứu thặng dư của các lũy thừa bậc cao hơn, chủ đề của @thm:ord-power-residue.

Adrien-Marie Legendre đưa ra ký hiệu $\left(\frac{a}{p}\right)$ trong cuốn *Essai sur la théorie des nombres* năm 1798 [@legendre1798]. Với nó, ông phát biểu luật thuận nghịch bậc hai dưới dạng mà Chương 4 chứng minh, nhưng chứng minh của ông có lỗ hổng. Gauss dành Phần 4 của cuốn *Disquisitiones Arithmeticae* năm 1801 cho thặng dư bậc hai [@gauss1801]. Ông tìm ra từng trường hợp $-1$, $\pm 2$, $\pm 3$, $\pm 5$ và $\pm 7$, rồi đưa ra chứng minh đầy đủ đầu tiên của luật thuận nghịch. Bổ đề của @thm:qres-gauss-lemma đến từ chứng minh thứ ba của ông, công bố năm 1808.

Alberto Tonelli công bố thuật toán tìm căn bậc hai của mình năm 1891 [@tonelli1891], và Michele Cipolla đưa ra phương pháp của mình năm 1903. Daniel Shanks tìm lại phương pháp của @alg:qres-sqrt và mô tả nó năm 1973 [@shanks1973]. Từ đó nó trở thành phương pháp chuẩn cho môđun nguyên tố.

Phi thặng dư nhỏ nhất có một lịch sử dài của riêng nó. Ivan Vinogradov chứng minh năm 1919 rằng $n_p < p^{c}$ với mỗi $c > 1/(2\sqrt{e})$ và $p$ lớn. David Burgess cải thiện số mũ thành $1/(4\sqrt{e})$ năm 1957 [@burgess1957], với một chặn mới cho tổng của ký hiệu Legendre trên các khoảng ngắn. Eric Bach chứng minh chặn $n_p < 2 (\ln p)^2$ với giả thuyết Riemann tổng quát năm 1990 [@bach1990]. Nhờ nó, thuật toán Tonelli-Shanks trở thành tất định, với giả thiết đó.

## Đi tiếp từ đây

Chương 4 chứng minh luật thuận nghịch bậc hai, luật tính $\left(\frac{q}{p}\right)$ từ $\left(\frac{p}{q}\right)$, và mở rộng ký hiệu cho các môđun lẻ thành ký hiệu Jacobi. Chương 6 bắt đầu từ một căn bậc hai của $-1$ modulo một số nguyên tố $p \equiv 1 \pmod 4$, tìm như trong @sec:qres-minus-one-two, và viết $p$ thành tổng của hai bình phương. Chương 11 biến tiêu chuẩn Euler thành phép thử nguyên tố Solovay-Strassen. Ngoài tập này, các phép đếm của @sec:qres-sums là những trường hợp đầu tiên của việc đếm điểm trên các đường cong trên trường hữu hạn, một chủ đề của T2.

## Sách khác

[@irelandrosen1990, Chapter 5] trình bày thặng dư, bổ đề Gauss và luật thuận nghịch trong vài trang, với nhiều đại số hơn. [@nivenzuckerman1991, Section 3.1] có nội dung của chương này với nhiều bài tập, kể cả các phương trình đồng dư modulo $2^k$.
