---
title: "Ghi chú"
source: content/S15-polynomials-and-quadratic-equations/05-factoring/notes.md
source_hash: "0f78a66f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bạn có biết? Nhân tử chung lớn nhất của Mục 1 có một tổ tiên lâu đời. Quyển VII của cuốn Cơ sở (Elements) của Euclid, vào khoảng năm 300 trước Công nguyên, tìm độ đo chung lớn nhất của hai số tự nhiên: lấy số lớn trừ đi số nhỏ, lặp đi lặp lại, cho đến khi hai số bằng nhau [@heath1921v1]. Đây là thuật toán Euclid. Khi thay phép trừ lặp lại bằng phép chia, nó vẫn là cách chuẩn để tìm ước chung lớn nhất của hai số lớn.

Việc phân tích đa thức thành nhân tử cần dùng chữ thay cho số, và nó chỉ xuất hiện cùng với đại số của Viète và Harriot vào khoảng năm 1600, mà Chương 6 mô tả. Trước đó, al-Khwarizmi và những người kế tục ông đã giải các bài toán bậc hai bằng các hình vẽ hình vuông và hình chữ nhật [@oconnor1999a], gần với các tấm của chương này.

Việc phân tích các số lớn thành thừa số có một lịch sử riêng lâu dài. Pierre de Fermat, một luật sư ở Toulouse làm toán trong thời gian rảnh [@oconnor2002f], đã nghĩ ra một phương pháp mới để phân tích các số lớn, và ông đã trình bày nó với $2027651281 = 44021 \cdot 46061$ [@oconnor2018p]. Hai thừa số gần nhau, và đó là trường hợp mà phương pháp của @exr:fac-fermat chạy nhanh. Fermat cũng phỏng đoán rằng các số $2^{n} + 1$ là số nguyên tố mỗi khi $n$ là một lũy thừa của 2. Chúng là số nguyên tố với $n = 1, 2, 4, 8$ và $16$. Nhưng Leonhard Euler sau đó đã chỉ ra rằng $2^{32} + 1 = 4294967297$ có thừa số 641 [@oconnor2018p].

Ngày nay, sự khó khăn của việc phân tích thành thừa số lại có ích. Năm 1978 Rivest, Shamir và Adleman mô tả một loại mã trong đó một số mà ai cũng có thể thấy là tích của hai số nguyên tố lớn [@rivest1978]. Nhân hai số nguyên tố đó thì nhanh. Loại mã này an toàn chỉ vì không ai biết một phương pháp nhanh để tìm lại hai số nguyên tố từ tích.

## Kiến thức này dẫn tới đâu

Chương 6 dùng dạng tích để giải phương trình: $(x + 2)(x + 3) = 0$ khi và chỉ khi $x = -2$ hoặc $x = -3$. Với các tam thức không phân tích được với các số nguyên, Chương 7 hoàn thành bình phương, và Chương 8 đưa ra công thức cho các nghiệm và phép thử phân tích thành nhân tử bằng biệt thức $b^2 - 4ac$.

Quy tắc tổng và tích quay lại ở Chương 11 dưới dạng hệ thức Vi-ét: các nghiệm $r$ và $s$ của $x^2 + bx + c = 0$ có tổng $-b$ và tích $c$. Trong S16, các đa thức bậc cao hơn được chia cho $x - r$, và định lý về nhân tử cho biết khi nào $x - r$ là một nhân tử.

## Sách tham khảo

Gelfand và Shen [@gelfand1993] đưa ra nhiều bài toán phân tích thành nhân tử, như @exr:fac-hidden-square, trong đó một hạng tử được cộng vào rồi trừ đi để tạo thành một bình phương. Rusczyk [@rusczyk2007] trình bày chi tiết tổng và tích của các số trong một tam thức, với các bài toán giống @exr:fac-which-b. Jacobs [@jacobs1979] phân tích các tam thức thành nhân tử bằng các hình chữ nhật diện tích, như ở phần mở đầu. Sách giáo khoa lớp 9 của Nhật Bản [@kodaira1992b] phân tích thành nhân tử bằng các hằng đẳng thức đáng nhớ và bằng một chữ mới thay cho một biểu thức trong ngoặc, như trong @exr:fac-substitution.
