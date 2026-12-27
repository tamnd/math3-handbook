---
title: "Cách dùng cuốn sách này"
source: content/A9-lie-algebras/00-front/01-a9-how-to-use.md
source_hash: "86bc0006"
translator: agent
reviewed_by: ""
---

Hãy lấy ba ma trận $e = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, $h = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ và $f = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$. Các hoán tử của chúng là $[h, e] = 2e$, $[h, f] = -2f$ và $[e, f] = h$. Ba quy tắc này quyết định mọi môđun hữu hạn chiều của đại số $\mathfrak{sl}_2$ mà các ma trận này sinh ra. Có đúng một môđun bất khả quy trong mỗi số chiều $m + 1$, và trên môđun đó $h$ có các trị riêng $m, m - 2, \dots, -m$. Trong $\mathfrak{sl}_3$ các ma trận chéo đóng vai trò của $h$. Các trị riêng của chúng trên sáu ma trận đơn vị ngoài đường chéo là sáu đỉnh của một lục giác đều, hệ nghiệm $A_2$. Cuốn sách này chứng minh rằng mọi đại số Lie nửa đơn trên $\mathbb{C}$ đến từ một hình như vậy, và rằng các hình này không nhiều. @fig:a9-chapter-graph cho thấy mười hai chương của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:a9-chapter-graph {fig=a9-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong năm phần, với tên rút gọn. Mỗi hộp ghi tên phần của nó, và các hộp của mỗi phần có cùng một màu. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên đến nó.
:::

## Vì sao nên đọc

Một đại số Lie là một không gian vectơ với một phép nhân, gọi là móc, song tuyến tính, thay phiên và thỏa mãn đồng nhất thức Jacobi. Mọi không gian ma trận đóng với hoán tử $[x, y] = xy - yx$ là một đại số Lie, và $\mathbb{R}^3$ với tích có hướng cũng vậy. Không gian tiếp xúc tại phần tử đơn vị của một nhóm ma trận là một đại số Lie.

Nửa đầu của cuốn sách là lý thuyết cấu trúc. Một đại số nửa đơn trên $\mathbb{C}$ có một dạng Killing không suy biến và một đại số con Cartan, tác động lên phần còn lại bằng các ma trận chéo giao hoán với nhau. Các trị riêng của tác động này là các nghiệm. Chúng tạo thành một hệ nghiệm, và một hệ nghiệm có một mã ngắn, sơ đồ Dynkin của nó. Có bốn họ sơ đồ vô hạn, $A_n$, $B_n$, $C_n$ và $D_n$, và năm sơ đồ ngoại lệ, $E_6$, $E_7$, $E_8$, $F_4$ và $G_2$. Vì vậy các đại số Lie nửa đơn trên $\mathbb{C}$ nằm trong một danh sách vừa trên một trang.

Nửa sau là lý thuyết môđun. Theo định lý Weyl, mọi môđun hữu hạn chiều của một đại số nửa đơn trên $\mathbb{C}$ là tổng trực tiếp của các môđun bất khả quy. Mỗi môđun bất khả quy có một trọng cao nhất. Công thức đặc trưng Weyl cho số chiều của mỗi không gian trọng của nó, và công thức số chiều Weyl cho số chiều của nó dưới dạng một tích trên các nghiệm dương.

Khi học xong cuốn sách, bạn có thể:

- viết ra bảng móc của một đại số Lie nhỏ, kiểm tra đồng nhất thức Jacobi, và tìm các iđêan, tâm và đại số dẫn xuất của nó;
- dựng mọi môđun bất khả quy của $\mathfrak{sl}_2$, phân tích các tích tensor bằng công thức Clebsch-Gordan, và tính phần tử Casimir trên mỗi môđun;
- tính một dạng Killing, chứng minh các tiêu chuẩn Cartan, và dùng dạng Killing để quyết định một đại số có nửa đơn hay không;
- chứng minh định lý Weyl nói rằng mọi môđun hữu hạn chiều của một đại số Lie nửa đơn trên $\mathbb{C}$ là nửa đơn;
- tìm một đại số con Cartan và phân tích không gian nghiệm của $\mathfrak{sl}_n$, $\mathfrak{so}_n$ và $\mathfrak{sp}_{2n}$, và chứng minh rằng mỗi không gian nghiệm có số chiều 1;
- tìm một cơ sở của một hệ nghiệm, nghiệm cao nhất và nhóm Weyl của nó, và chứng minh rằng nhóm Weyl tác động tự do và bắc cầu lên các buồng Weyl;
- chứng minh phân loại các sơ đồ Dynkin liên thông, dựng mỗi hệ nghiệm, và đọc ra số chiều của mỗi đại số Lie đơn;
- dựng các môđun Verma và các thương bất khả quy của chúng, và chứng minh rằng $L(\lambda)$ hữu hạn chiều khi và chỉ khi $\lambda$ là trọng nguyên trội;
- tính bội của các trọng bằng công thức Freudenthal, chứng minh công thức đặc trưng Weyl, và tính số chiều bằng công thức số chiều Weyl.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ tư đại học đã học xong A6 Môđun. A11 Nhóm đại số, A19 Biểu diễn quiver, A20 Đại số Kac-Moody, A28 Hạng tensor, C14 Cơ học lượng tử, F25 Phạm trù tensor và G12 Nhóm Lie bắt đầu từ cuốn sách này.

Từ A6 bạn cần các Chương 1, 2, 5, 8, 9 và 10, tạo thành lộ trình đọc của A6 đến cuốn sách này. Các chương này cho môđun, dãy khớp, tích tensor, đại số tensor và đại số đối xứng, độ dài, và các môđun nửa đơn cùng bổ đề Schur.

Từ A2 Đại số tuyến tính nâng cao bạn cần các Chương 4, 5, 10, 11 và 12. Các chương này cho các toán tử giao hoán, phân tích Jordan-Chevalley, dạng song tuyến tính, tích tensor và các lũy thừa đối xứng và lũy thừa ngoài. Định lý Lie trong Chương 3 mở rộng vectơ riêng chung của A2, Chương 4 từ các toán tử giao hoán sang một đại số toán tử giải được.

Từ A3 Nhóm bạn cần các Chương 10 và 11, cùng Mục 7.6. Các chương này cho dãy dẫn xuất và dãy tâm dưới, nhóm giải được và nhóm lũy linh, phép trình bày nhóm và các phép đối xứng của hình lập phương. Chương 3 của cuốn sách này chép lại hai dãy của A3 cho đại số Lie. Các nhóm nhị diện và các phép đối xứng của hình lập phương trở lại trong Chương 8 dưới dạng các nhóm Weyl của $A_2$, $B_2$, $G_2$ và $B_n$.

Từ A1 Đại số tuyến tính bạn cần tích có hướng, vết, các phép phản xạ qua một siêu phẳng và các phép thử cho một ma trận xác định dương. Bao đóng của cuốn sách này cũng chứa A4, F1, N1 và các cuốn sách phổ thông trừ S22. G4 Đa tạp, A8 Biểu diễn của nhóm hữu hạn và D2 Tổ hợp không nằm trong bao đóng. Bốn mục liên kết đến chúng, và bạn có thể bỏ qua các mục này: Mục 1.9 đến G4, Mục 2.9 đến D2, và các Mục 5.8 và 12.10 đến A8. Hãy làm bài kiểm tra @sec:a9-are-you-ready trước. Bài kiểm tra mất khoảng 45 phút. Mỗi đáp án nêu tên mục của A2, A3 hay A6 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mở đầu về một trong các đại số của @sec:a9-algebras, chẳng hạn những ma trận nào của $\mathfrak{sl}_2$ giao hoán với $h$. Chương trả lời câu hỏi bằng tay trên đại số đó trước khi phát biểu một định lý cho mọi đại số.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Mỗi mục trình bày các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ có lời giải. Một chứng minh dài bắt đầu bằng kế hoạch của nó theo các bước đánh số, và chứng minh đi theo kế hoạch đó.
5. Chương trình. Mỗi chương có một gói trong ngôn ngữ Go, trong thư mục `examples/A9` của mã nguồn cuốn sách, với các phép kiểm thử kiểm tra nó. Mỗi chương cũng có 9 đến 11 hình, mỗi hình được một chương trình trong thư mục `figs/A9` vẽ ra.
6. "Tự kiểm tra" ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
8. Một bản tóm tắt.
9. Mười tám bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục, và bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo kinh điển. Một bài tập yêu cầu bạn tính toán bằng chương trình của chương, và một bài yêu cầu bạn viết một chứng minh bằng Lean. Mọi bài tập đều có lời giải hoặc gợi ý.

Một vài định lý được phát biểu không có chứng minh, vì chứng minh của chúng cần nhiều hơn những gì cuốn sách này chứa được. Trong số đó có các định lý Levi và Ado trong Chương 5, tính liên hợp của các đại số con Cartan trong Chương 6 và định lý Serre trong Chương 9. Văn bản đánh dấu từng định lý như vậy, nói nơi tìm chứng minh của nó, và kiểm tra nó trên các đại số của cuốn sách.

Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh, và F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. Thư viện của bộ sách có một module cho mỗi chương của cuốn sách này. Thư viện Lean Mathlib có đại số Lie, các định lý Engel và Lie, dạng Killing, hệ nghiệm và nhóm Weyl. Nó không có định lý Weyl về tính hoàn toàn khả quy, không có định lý PBW và không có công thức đặc trưng Weyl, nên các kết quả này chưa có chứng minh Lean.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc chứng minh của một định lý tổng quát, hãy kiểm tra định lý bằng tay trên một trong các đại số. Sau khi đọc một chứng minh, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Cuốn sách giữ ba quy tắc.

- Các đại số như nhau xuất hiện suốt cuốn sách, và @sec:a9-algebras liệt kê chúng. Các hệ nghiệm $A_2$, $B_2$ và $G_2$ trong mặt phẳng trở lại trong mọi chương từ Chương 6 trở đi, và Chương 9 thêm $E_8$ trong $\mathbb{R}^8$.
- Một hình vẽ hay một móc đã tính sẵn đi trước mỗi bước trừu tượng, và theo sau mỗi định lý là một phép kiểm tra trên một trong các đại số.
- Một chương trình Go tính lại mọi bảng móc, dạng Killing, hệ nghiệm, cấp của nhóm Weyl và đặc trưng của văn bản, bằng số học hữu tỉ chính xác.

Bạn có thể kiểm tra một số con số của cuốn sách ngay bây giờ. Trong cơ sở $e, h, f$ của $\mathfrak{sl}_2$ dạng Killing có $\kappa(e, f) = 4$ và $\kappa(h, h) = 8$. Vậy $\kappa(x, y) = 4 \operatorname{tr}(xy)$, và định thức của ma trận của nó là $-128$. Trên $\mathfrak{sl}_3$ dạng Killing là $6 \operatorname{tr}(xy)$, và trên $\mathfrak{so}_3$ nó bằng $-2$ lần tích vô hướng. Môđun của $\mathfrak{sl}_3$ có trọng cao nhất $(2, 2)$ có số chiều 27, và không gian trọng của trọng 0 của nó có số chiều 3. Hệ nghiệm $E_8$ có 240 nghiệm, và nhóm Weyl của nó có cấp 696729600. Các Chương 4, 8, 9 và 12 giải thích các con số này.

## Ký hiệu

Mọi đại số Lie đều trên một trường $k$, và từ Chương 4 trở đi trên $\mathbb{C}$ trừ khi một mục nói khác. $L$ là một đại số Lie và $\mathfrak{g}$ là một đại số Lie nửa đơn. $[x, y]$ là móc, và $\operatorname{ad} x$ là ánh xạ $y \mapsto [x, y]$. $\mathfrak{n}_n$ và $\mathfrak{b}_n$ là các ma trận $n \times n$ tam giác trên ngặt và tam giác trên. $V(m)$ là môđun bất khả quy của $\mathfrak{sl}_2$ có số chiều $m + 1$. $L^{(i)}$ là dãy dẫn xuất, $L^i$ là dãy tâm dưới, $Z(L)$ là tâm và $\kappa$ là dạng Killing.

$\mathfrak{h}$ là một đại số con Cartan, $\Phi$ là tập các nghiệm và $L_\alpha$ là không gian nghiệm của một nghiệm $\alpha$. $\langle \beta, \alpha \rangle = 2(\beta, \alpha)/(\alpha, \alpha)$, và $s_\alpha$ là phép phản xạ theo $\alpha$. $\alpha_1, \dots, \alpha_\ell$ là các nghiệm đơn, $\Phi^+$ là các nghiệm dương, $W$ là nhóm Weyl, $\omega_1, \dots, \omega_\ell$ là các trọng cơ bản và $\rho$ là vectơ Weyl. $U(L)$ là đại số bao phổ dụng, $M(\lambda)$ là môđun Verma và $L(\lambda)$ là thương bất khả quy của nó.

Các nghiệm được viết trong cơ sở các nghiệm đơn, và các trọng trong cơ sở các trọng cơ bản, như $(2, 2)$ cho $2\omega_1 + 2\omega_2$. Các ma trận Cartan và cách đánh số các nghiệm đơn theo Bourbaki: phần tử $(i, j)$ là $\langle \alpha_i, \alpha_j \rangle$. Chữ $h$ là tên của phần tử của $\mathfrak{sl}_2$, và $\mathfrak{h}$ là một đại số con Cartan. Một tham chiếu như "A2, Định lý 5.4" chỉ đến một kết quả của A2.

## Năm phần

Phần I, gồm Chương 1 và 2, là đại số Lie và $\mathfrak{sl}_2$. Chương 1 dựng móc, các đại số cổ điển, iđêan, phép suy dẫn và môđun, và chứng minh rằng $\mathfrak{sl}_2$ là đơn. Chương 2 dựng mọi môđun bất khả quy của $\mathfrak{sl}_2$ từ một cái thang các đơn thức.

Phần II, gồm các Chương 3 đến 5, bàn về các đại số giải được và nửa đơn. Chương 3 chứng minh các định lý Engel và Lie. Chương 4 dựng dạng Killing và chứng minh các tiêu chuẩn Cartan. Chương 5 dựng phân tích Jordan trừu tượng và phần tử Casimir, và chứng minh định lý Weyl.

Phần III, gồm các Chương 6 đến 8, là lý thuyết nghiệm. Chương 6 tìm phân tích không gian nghiệm và một bản sao của $\mathfrak{sl}_2$ cho mỗi nghiệm. Chương 7 phát biểu các tiên đề của một hệ nghiệm và vẽ bốn hệ nghiệm hạng 2. Chương 8 dựng nhóm Weyl và tác động của nó lên các buồng.

Phần IV, gồm Chương 9, là phép phân loại, cột mốc của cuốn sách. Nó chứng minh rằng các sơ đồ Dynkin liên thông là chín kiểu $A_n$, $B_n$, $C_n$, $D_n$, $E_6$, $E_7$, $E_8$, $F_4$ và $G_2$. Rồi nó đi ngược từ các hệ nghiệm về các đại số Lie đơn.

Phần V, gồm các Chương 10 đến 12, bàn về môđun. Chương 10 dựng đại số bao phổ dụng và chứng minh định lý Poincaré-Birkhoff-Witt. Chương 11 dựng các môđun Verma và ghép các môđun bất khả quy hữu hạn chiều với các trọng trội. Chương 12 chứng minh công thức Freudenthal và các công thức Weyl cho đặc trưng và số chiều.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn đến một nhóm các cuốn sách sau. Chương trình của @fig:a9-chapter-graph kiểm tra rằng mỗi lộ trình chứa mọi chương mà các chương của nó dùng.

- Phần lõi, cho mọi bạn đọc: các Chương 1 đến 6.
- Lộ trình đến cột mốc, và đến A11 Nhóm đại số và A19 Biểu diễn quiver: phần lõi, rồi các Chương 7, 8 và 9. Mục 9.7 phát biểu thế nào là một đại số Lie cho bởi phần tử sinh và hệ thức, và Mục 10.6 dựng đại số Lie tự do đứng sau nó.
- Lộ trình đến G12 Nhóm Lie: phần lõi, rồi các Chương 7 đến 12. G12 dùng danh sách mọi kiểu trong Chương 9 để phân loại các nhóm compact.
- Lộ trình đến A20 Đại số Kac-Moody, F25 Phạm trù tensor, A28 Hạng tensor và C14 Cơ học lượng tử: các Chương 1 đến 12, theo thứ tự.
- Lộ trình cho bạn đọc muốn học lý thuyết của $\mathfrak{sl}_2$ trước: các Chương 1 và 2, rồi các Mục 10.1 đến 10.5 về đại số bao phổ dụng của $\mathfrak{sl}_2$.
- Một khóa học một học kỳ: các Chương 1 đến 7.
