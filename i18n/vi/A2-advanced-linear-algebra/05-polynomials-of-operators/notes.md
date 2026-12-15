---
title: Ghi chú
source: content/A2-advanced-linear-algebra/05-polynomials-of-operators/notes.md
source_hash: "ea38462a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Thuật toán Euclid còn cổ hơn cả đa thức. Simon Stevin đã áp dụng nó cho đa thức vào thế kỷ mười sáu, và các chứng minh trong @sec:minp-polynomials sao chép các chứng minh cho số nguyên của F1, Chương 9.

Arthur Cayley phát biểu định lý Cayley-Hamilton trong công trình năm 1858 của ông về ma trận [@cayley1858]. Ông kiểm tra nó cho các ma trận cỡ $2 \times 2$, nói rằng ông cũng đã kiểm tra nó cho các ma trận cỡ $3 \times 3$, và không cho rằng cần một chứng minh tổng quát. William Rowan Hamilton đã tìm ra một trường hợp của nó vài năm trước đó, cho các hàm tuyến tính của quaternion [@hamilton1853]. Ferdinand Georg Frobenius đưa ra chứng minh tổng quát đầu tiên vào năm 1878 [@frobenius1878]. Trong cùng bài báo đó, ông định nghĩa đa thức có bậc nhỏ nhất triệt tiêu một ma trận. Ông chứng tỏ rằng nó chia hết mọi đa thức triệt tiêu ma trận đó, và rằng nó có cùng các nhân tử bất khả quy với đa thức đặc trưng. Thomas Hawkins kể lại câu chuyện này, và cách nó nối với công trình của Weierstrass và Kronecker về các dạng chính tắc [@hawkins1977].

Camille Jordan đã dùng việc tách thành một phần chéo và một phần lũy linh trong công trình năm 1870 của ông về các nhóm phép thế. Claude Chevalley biến nó thành một công cụ cho các nhóm đại số vào năm 1951 [@chevalley1951], và phép phân tích này nay mang tên cả hai người. Trên một trường như $\mathbb{F}_p(t)$, một đa thức có thể bất khả quy mà vẫn có nghiệm lặp trong một trường lớn hơn. Khi đó phần nửa đơn của một toán tử có thể không tồn tại, và lý thuyết cần đến các trường hoàn thiện.

N. J. Fine và I. N. Herstein đã đếm các ma trận lũy linh trên một trường hữu hạn vào năm 1958 [@fine1958]. Câu trả lời $q^{n^2 - n}$ của họ rất đơn giản, và mỗi chứng minh đã biết của nó đều dài hơn phát biểu.

## Đi tiếp từ đây

Chương 6 lấy một thành phần nguyên sơ $\ker (T - \lambda I)^e$, nghiên cứu toán tử lũy linh $T - \lambda I$ trên đó, và tìm một cơ sở gồm các chuỗi: dạng Jordan. Chương 7 xem $V$ như một môđun trên $F[x]$, trong đó $x$ tác động như $T$. Khi đó phần số học của @sec:minp-polynomials trở thành lý thuyết của cả không gian, và dạng chính tắc hữu tỉ được suy ra trên mọi trường. Trong D1, Chương 6, một hệ thức truy hồi tuyến tính có một đa thức đặc trưng: đó là đa thức tối tiểu của phép dịch trên không gian các nghiệm của nó. Dãy Krylov trở lại trong đại số tuyến tính số, ở Chương 14, nơi các phương pháp của Lanczos và Arnoldi làm việc với $v, Av, A^2 v, \dots$ và không bao giờ lập ma trận $A^k$.

## Sách khác

[@axler2024, Chapter 5] xây dựng lý thuyết trị riêng từ đa thức tối tiểu, không dùng định thức, và chứng minh định lý Cayley-Hamilton sau đó. [@hoffmankunze1971, Chapters 4 and 6] chứng minh phần số học của $F[x]$ và phân tích nguyên sơ với các phép chiếu $E_i$ là đa thức của $T$, cùng phân tích thành một phần chéo hóa được và một phần lũy linh. [@roman2008, Chapter 8] trình bày cùng các kết quả bằng ngôn ngữ môđun. [@hornjohnson2013, Section 3.3] bàn về đa thức tối tiểu của một ma trận phức và mối liên hệ của nó với dạng Jordan của Chương 6. [@lang2002, Chapter XIV] chứng minh định lý Cayley-Hamilton trên một vành giao hoán.
