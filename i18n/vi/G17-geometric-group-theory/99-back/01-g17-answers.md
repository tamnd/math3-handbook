---
title: "Đáp án bài kiểm tra"
source: content/G17-geometric-group-theory/99-back/01-g17-answers.md
source_hash: "8f4c0044"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:g17-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó rồi làm lại câu hỏi.

1. Giản ước $bb^{-1}$ rồi $aa^{-1}$. Còn lại $bab^{-1}$, một từ đã rút gọn. Từ này có độ dài 3, nên phần tử không bằng $a$, và nó liên hợp với $a$ bởi $b$. Một từ rút gọn có độ dài 3 có 4 cách chọn chữ cái đầu tiên và 3 cách chọn mỗi chữ cái sau đó, nên có $4 \cdot 3 \cdot 3 = 36$ từ. (A3, các Mục 11.1 và 11.2.)
2. Ánh xạ $tat^{-1}$ biến $x$ thành $2(x/2 + 1) = x + 2$, và đó là ánh xạ $a^2$. Vậy hệ thức đúng với hai ánh xạ này, và định lý von Dyck cho đồng cấu cần tìm. Ánh xạ $ta$ biến $x$ thành $2x + 2$, còn $at$ biến $x$ thành $2x + 1$. Vậy các ảnh không giao hoán, và $G$ không abel. Ảnh của $a^n$ là $x \mapsto x + n$, nên $a$ có cấp vô hạn. (A3, Mục 11.3.)
3. Ma trận $z$ có các số 1 trên đường chéo, một số 1 ở góc trên bên phải và các số 0 ở những chỗ khác. Tích của $z$ với một ma trận của $H$, từ bên nào cũng vậy, cộng 1 vào số ở góc trên bên phải của ma trận đó, nên $z$ giao hoán với cả $H$. Thương của $H$ theo $\langle z \rangle$ là abel, nên nhóm con hoán tử là $\langle z \rangle$. Số hạng tiếp theo của dãy tâm dưới là $[H, \langle z \rangle] = 1$. Vậy $H$ là nhóm lũy linh có lớp lũy linh 2. (A3, các Mục 3.7 và 10.4.)
4. Các đường trắc địa là các nửa đường thẳng thẳng đứng và các nửa đường tròn có tâm trên trục thực. Hai điểm nằm trên một nửa đường thẳng thẳng đứng, và khoảng cách giữa chúng là $\int_1^4 dy/y = \ln 4 = 1.386$. (G3, Mục 12.3.)
5. Các đường chéo từ một đỉnh cắt đa giác thành 6 tam giác. Diện tích của một tam giác là $\pi$ trừ đi tổng các góc của nó. Vậy diện tích của đa giác là $6\pi - 8 \cdot \pi/4 = 4\pi$. (G3, Mục 12.3.)
6. Ánh xạ không làm thay đổi $dx$, $dy$ và $y$, nên nó bảo toàn mêtric. Đoạn nằm ngang từ $x + iy$ đến $x + 1 + iy$ có độ dài $1/y$, nên khoảng cách không quá $1/y$. Khoảng cách này nhỏ tùy ý khi $y$ lớn. Ánh xạ không có điểm bất động, nên không điểm nào bị dời đi một khoảng cách bằng 0, và không có khoảng cách nhỏ nhất. (G3, các Mục 4.4 và 12.3.)
7. Lấy hai đỉnh $p$ và $q$. Cho các cạnh của $a$ đi từ $p$ đến $q$ và từ $q$ đến $p$, và cho $b$ là một khuyên tại mỗi đỉnh. Đồ thị có 2 đỉnh và 4 cạnh, và một cây tối đại có 1 cạnh. Vậy nhóm là nhóm tự do hạng $4 - 1 = 3$. Với chỉ số 5 có 5 đỉnh và 10 cạnh, và hạng là $10 - 4 = 6$. (G5, các Mục 3.4 và 4.6.)
8. Ánh xạ $aba^{-1}$ biến $(x, y)$ thành $(x, y - 1)$, nên $aba^{-1} = b^{-1}$. Thương là chai Klein. Mặt phẳng đơn liên và tác động của $G$ lên nó là một tác động phủ, nên nhóm cơ bản của thương là $G$. Ánh xạ $a^2$ là $(x, y) \mapsto (x + 2, y)$. Vậy $a^2$ và $b$ sinh ra một nhóm các phép tịnh tiến là một bản sao của $\mathbb{Z}^2$. Mỗi phần tử của $G$ là $a^mb^n$ với các số nguyên $m$ và $n$, và nó thuộc nhóm con này khi và chỉ khi $m$ chẵn. Vậy chỉ số là 2. (G5, Mục 4.4.)
9. Định lý van Kampen cho $\langle x, y \mid x^2 = y^3 \rangle$. Cho $x$ ứng với phép chuyển vị $(1\,2)$ và $y$ ứng với chu trình $(1\,2\,3)$ trong $S_3$. Khi đó cả $x^2$ và $y^3$ đều biến thành 1, nên đây là một đồng cấu, và nó là toàn ánh. Nhóm $S_3$ không abel, nên nhóm cơ bản không abel. (G5, các Mục 3.2 và 3.3.)
10. Đĩa thêm hệ thức $a^3 = 1$ vào $\langle a \rangle$, nên nhóm là $\mathbb{Z}/3$. Phủ phổ dụng có 3 lá. Phía trên đường tròn với một đỉnh và một cạnh, nó có một đường tròn với 3 đỉnh và 3 cạnh. Phía trên đĩa nó có 3 đĩa, và biên của mỗi đĩa đi đúng một vòng quanh đường tròn này. (G5, các Mục 3.5 và 4.4.)
11. Đặc trưng Euler là $2 - 2g$, nên với giống 2 nó bằng $-2$. Một không gian phủ 3 lá có đặc trưng Euler gấp ba, tức là $-6 = 2 - 2g$. Vậy $g = 4$. (G5, các Mục 5.6 và 8.5.)
12. Tập $V$ là hạt nhân của toán tử bị chặn $U - I$, nên nó là một không gian con đóng. Cho $w$ trực giao với $V$ và $v$ thuộc $V$. Khi đó $v = U^{-1}v$, và $\langle Uw, v \rangle = \langle w, U^{-1}v \rangle = \langle w, v \rangle = 0$. Vậy $Uw$ trực giao với $V$. (N7, các Mục 2.3 và 8.2.)
13. Toán tử $A$ là một nửa tổng của phép dịch và phép dịch ngược, và phép dịch ngược cũng là toán tử liên hợp của phép dịch. Vậy $A$ tự liên hợp, và $\lVert A \rVert \le 1$. Cho $f$ bằng 1 trên $\{1, \dots, n\}$ và bằng 0 ở những chỗ khác. Khi đó $\langle Af, f \rangle = n - 1$ và $\langle f, f \rangle = n$, nên $\lVert A \rVert \ge 1 - 1/n$ với mỗi $n$. Nếu $Af = f$ thì $f(n + 1) - f(n)$ không phụ thuộc vào $n$. Vậy $f(n) = c + dn$, và hàm này chỉ thuộc $\ell^2(\mathbb{Z})$ khi $f = 0$. (N7, các Mục 3.2, 8.2 và 8.6.)
14. Theo bất đẳng thức Bessel, $\sum_k |\langle x, e_k \rangle|^2 \le \lVert x \rVert^2$ với mỗi $x$, nên $\langle x, e_k \rangle$ dần tới 0. Với $j \ne k$, khoảng cách giữa $e_j$ và $e_k$ là $\sqrt{2}$, nên không có giới hạn theo chuẩn. Trung bình $(e_1 + \cdots + e_n)/n$ có chuẩn $1/\sqrt{n}$, và chuẩn này dần tới 0. (N7, các Mục 2.5, 7.2 và 7.3.)
15. Toán tử $R$ tự liên hợp với $R^2 = T$. Vậy $\langle Tx, x \rangle = \langle R^2x, x \rangle = \langle Rx, Rx \rangle = \lVert Rx \rVert^2$. Nếu $Rx = 0$ thì $Tx = R(Rx) = 0$. Nếu $Tx = 0$ thì $\lVert Rx \rVert^2 = 0$, nên $Rx = 0$. (N7, Mục 11.6.)
