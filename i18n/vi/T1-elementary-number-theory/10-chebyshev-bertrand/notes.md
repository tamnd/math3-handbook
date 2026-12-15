---
title: Ghi chú
source: content/T1-elementary-number-theory/10-chebyshev-bertrand/notes.md
source_hash: "8b532f3f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1737, Euler chứng minh rằng $\sum 1/p$ phân kỳ, bằng tích của $(1 - p^{-s})^{-1}$ trên các số nguyên tố [@euler1737]. Legendre đề xuất $x/(\log x - 1.08366)$ cho $\pi(x)$ năm 1798 và 1808, và lần xuất bản thứ hai của cuốn Essai của ông chứa công thức cho số mũ của một số nguyên tố trong $n!$ [@legendre1798; @legendre1808]. Trong một lá thư năm 1849, Gauss nhớ lại rằng ông đã phỏng đoán mật độ $1/\log x$ vào khoảng năm 1792. Bertrand phát biểu định đề của ông năm 1845 và kiểm tra nó đến ba triệu [@bertrand1845]. Chebyshev chứng minh nó năm 1852, trong bản luận văn cũng chặn $\psi(x)$ giữa $0.92129\,x$ và $1.10555\,x$ [@chebyshev1852]. Quy tắc của Kummer cho hệ số nhị thức có trong bài báo năm 1852 của ông [@kummer1852], và Mertens tìm ra số hạng hằng của $\sum 1/p$ năm 1874 [@mertens1874].

Dirichlet chứng minh định lý của ông về cấp số cộng năm 1837 [@dirichlet1837]. Hadamard và de la Vallée Poussin chứng minh định lý số nguyên tố năm 1896 [@hadamard1896; @vallee1896]. Ramanujan đưa ra một chứng minh ngắn cho định đề Bertrand năm 1919 [@ramanujan1919]. Chứng minh năm 1932 của Erdős, với chặn $4^n$ cho giai thừa nguyên tố, là chứng minh của @sec:cheb-bertrand [@erdos1932], và chứng minh bằng phép đếm của ông cho sự phân kỳ của $\sum 1/p$ xuất hiện năm 1938 [@erdos1938]. Phương pháp của @sec:cheb-progressions cho các số nguyên tố $\equiv 1 \pmod n$ có từ thế kỷ mười chín. Năm 2004, Green và Tao chứng minh rằng các số nguyên tố chứa những cấp số cộng dài tùy ý [@greentao2008].

## Đi tiếp từ đây

Chương 11 cần các số nguyên tố có độ lớn cho trước. Theo định lý số nguyên tố, một số ngẫu nhiên gần $x$ là số nguyên tố với xác suất khoảng $1/\log x$. Vậy một phép tìm kiếm số nguyên tố 1024 bit thử vài trăm số lẻ. T3 chứng minh định lý Dirichlet bằng các đặc trưng và các hàm $L$, và chứng minh định lý số nguyên tố bằng hàm zeta Riemann, mà các không điểm của nó kiểm soát sai số $\pi(x) - \operatorname{li}(x)$. Định giá $v_p$ của @def:cheb-valuation trở thành giá trị tuyệt đối $p$-adic của N3 và của các số $p$-adic. Các đa thức chia đường tròn trở lại trong A3 và T2 như các đa thức tối tiểu của các căn của đơn vị.

## Sách khác

[@hardy2008] chứng minh các chặn Chebyshev, định đề Bertrand và các định lý của Mertens, và đưa ra một chứng minh sơ cấp của định lý số nguyên tố. [@apostol1974] trình bày $\theta$, $\psi$ và các dạng tương đương của định lý số nguyên tố, và chứng minh định lý Dirichlet. [@irelandrosen1990] chứng minh có vô hạn số nguyên tố $\equiv 1 \pmod n$ bằng các đa thức chia đường tròn.
