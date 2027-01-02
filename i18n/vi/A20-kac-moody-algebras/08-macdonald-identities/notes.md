---
title: "Ghi chú"
source: content/A20-kac-moody-algebras/08-macdonald-identities/notes.md
source_hash: "d16b0632"
translator: agent
reviewed_by: ""
---

## Lịch sử

Jacobi đưa ra tích ba năm 1829, dưới dạng lượng giác của @sec:macd-classical [@jacobi1829, §64, p. 180]. Định lý số ngũ giác Euler thì có trước. Ở đây định lý này, chuỗi theta của Gauss và công thức của Jacobi cho $\varphi^3$ đều đến từ một đồng nhất thức duy nhất @eq:macd-triple.

Macdonald chứng minh các đồng nhất thức cho mọi hệ nghiệm afin năm 1972 [@macdonald1972]. Winquist, Dyson và Atkin đã tìm ra các trường hợp riêng trước ông, như @sec:macd-next kể lại [@macdonald1972, pp. 94-95]. Macdonald lấy công thức lạ từ cuốn sách của Freudenthal và de Vries [@macdonald1972, p. 95]. Sau đó Kac chứng minh các đồng nhất thức như là các đồng nhất thức mẫu thức của các đại số afin, và báo cáo của Demazure trình bày chứng minh này [@demazure1977, pp. 198-199]. Kostant viết rằng đồng nhất thức mẫu thức của Kac cho một cách hiểu mới về công thức của Macdonald cho lũy thừa bậc $\dim \dot{\mathfrak{g}}$ của tích Euler [@kostant2004, Section 0.1].

## Đi tiếp từ đây

Chương 9 gặp lại công thức lạ, trong các số $h_\Lambda - c/24$ của cách dựng Sugawara. Chương 10 biến các đặc trưng thành các hàm trên nửa mặt phẳng trên, và ở đó nhân tử $q^{1/24}$ của @sec:macd-strange trở thành một phần của một quy luật biến đổi modula. Chương 11 dựng môđun cơ bản $L(\Lambda_0)$ bằng các toán tử đỉnh.

Kostant đưa ra một dạng khác của @eq:macd-eta. Trong dạng đó, tổng chạy trên các môđun bất khả quy, và mỗi hệ số bằng $-1$, $0$ hoặc $1$ nhân với số chiều của môđun [@kostant2004, Theorem 0.1].

Trong Mathlib [@mathlib2026], thư mục `Mathlib/Combinatorics/Enumerative/Pentagonal` chứng minh định lý số ngũ giác Euler. Ở đó `PowerSeries.WithPiTopology.tprod_one_sub_X_pow` nói rằng tích vô hạn của các $1 - X^{n+1}$ là `PowerSeries.pentagonalSeries`. Bổ đề `PowerSeries.coeff_pentagonalSeries_pentagonal` cho hệ số $(-1)^k$ của chuỗi đó tại `pentagonal k`, tức là số $k(3k - 1)/2$. Vậy @cor:macd-euler có trong Mathlib, và @exr:macd-lean-euler dùng nó. Chúng tôi không tìm thấy tích ba trong Mathlib.

## Sách khác

Báo cáo của Demazure [@demazure1977] là một bài tổng quan ngắn về các đồng nhất thức, về công thức lạ và về chứng minh bằng đồng nhất thức mẫu thức. Với chứng minh trong sách của Kac, Kostant dẫn tới Chương 12 của sách đó [@kostant2004, Section 0.1]. Về công thức đặc trưng Weyl và mẫu thức của $\dot{\mathfrak{g}}$, mà chương này dùng, xem A9 Chương 12.

## Cùng trao đổi

1. Chứng minh của @cor:macd-euler bằng nhóm Weyl và chứng minh bằng một phép đối hợp trên các phân hoạch đều giải thích vì sao hầu hết các số hạng triệt tiêu nhau. Mỗi chứng minh nói gì về các số hạng còn lại?
2. Chứng minh của @thm:macd-strange không dùng đại số afin nào. Vì sao công thức vẫn thuộc về chương này?
3. Trong @eq:macd-phi8, hệ số của $q^{4k+3}$ bằng $0$ vì không có số hạng nào có số mũ này, chứ không phải vì các số hạng triệt tiêu nhau. Hãy giải thích điều này cho một người bạn, và tìm một phát biểu tương tự cho $\varphi^3$.
4. @cor:macd-jacobi chia cho $1 - v$ trước khi đặt $v = 1$. Vì sao thứ tự ngược lại làm mất hết thông tin?
5. Dự án nhỏ: dùng chương trình `examples/A20/macdonald` để tính $\varphi^{14}$ từ @thm:macd-eta cho kiểu $G_2$, và tìm các số mũ đến $50$ có hệ số bằng $0$. Những số mũ nào trong số đó hoàn toàn không có số hạng nào?
