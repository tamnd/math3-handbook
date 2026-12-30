---
title: "Đáp án bài kiểm tra"
source: content/A17-matrix-analysis/99-back/01-a17-answers.md
source_hash: "7cf2cd07"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:a17-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu ấy.

1. Các trị riêng là 3 và 1, với các vectơ riêng đơn vị $(1, 1)/\sqrt{2}$ và $(1, -1)/\sqrt{2}$. Vậy $A = 3P + Q$. Ở đây $P$ bằng một nửa ma trận có các hàng $(1, 1)$ và $(1, 1)$, và $Q$ bằng một nửa ma trận có các hàng $(1, -1)$ và $(-1, 1)$. (A1, Mục 12.1 và 12.2.)
2. Với $v = (1, 2)$, ma trận ấy là $v v^T / (v^T v)$, có các hàng $(1/5, 2/5)$ và $(2/5, 4/5)$. Các trị riêng của nó là 1 trên đường thẳng ấy và 0 trên đường thẳng vuông góc. Trong một cơ sở gồm các vectơ riêng, một phép chiếu lên một không gian con có số chiều $k$ có $k$ phần tử 1 trên đường chéo, và các phần tử khác của đường chéo là 0. Vậy vết của nó là $k$. (A1, Mục 10.4.)
3. Ma trận ấy xác định dương khi và chỉ khi $1 > 0$ và $4 - t^2 > 0$, tức là với $-2 < t < 2$. Với $t = 1$, ma trận $R$ có các hàng $(1, 1)$ và $(0, \sqrt{3})$. (A1, Mục 12.4 và 12.5.)
4. $N^* N = \operatorname{diag}(0, 1)$ và $N N^* = \operatorname{diag}(1, 0)$, nên $N$ không chuẩn tắc. $M^* M = M M^* = 2I$, nên $M$ chuẩn tắc. Đa thức đặc trưng của nó là $x^2 - 2x + 2$, và các trị riêng của nó là $1 + i$ và $1 - i$. Một ma trận tam giác trên là chuẩn tắc khi và chỉ khi nó là ma trận chéo. (A2, Mục 8.4 và 9.2.)
5. Có một ma trận unita $U$ sao cho $T = U^* A U$ là tam giác trên, và đường chéo của $T$ gồm các trị riêng của $A$. Chuẩn Frobenius không đổi dưới $A \mapsto U^* A U$, nên $\lVert A \rVert_F^2 = \lVert T \rVert_F^2 \ge \sum_i \lvert \lambda_i \rvert^2$. Trong ví dụ, hai vế là $1 + 9 = 10$ và $1 + 4 + 9 = 14$. (A2, Mục 9.1 và 13.1.)
6. $B$ biến không gian sinh bởi $e_1$ và $e_2$ vào chính nó, và $A$ là phép đồng nhất ở đó. Trên $e_3$, cả hai ma trận đều là phép nhân với một số. Vậy $AB = BA$. Một cơ sở trực chuẩn gồm các vectơ riêng chung là $(e_1 + e_2)/\sqrt{2}$, $(e_1 - e_2)/\sqrt{2}$, $e_3$. Các giá trị của $A$ là 1, 1, 2, và các giá trị của $B$ là 1, -1, 5. (A2, Mục 9.5.)
7. Căn bậc hai dương là $\sqrt{3} P + Q$. Hai phần tử trên đường chéo của nó là $(\sqrt{3} + 1)/2$, và hai phần tử kia là $(\sqrt{3} - 1)/2$. Một ma trận Hermite $X$ với $X^2 = A$ giao hoán với $A$, nên nó có cùng hai vectơ riêng ấy. Do đó $X = \pm \sqrt{3} P \pm Q$, và có bốn ma trận như vậy. Một trong số đó là dương. (A2, Mục 9.6.)
8. $A^* A = \operatorname{diag}(1, 4)$, nên $\lvert A \rvert = \operatorname{diag}(1, 2)$ và các giá trị kỳ dị là 2 và 1. Ma trận $U = A \lvert A \rvert^{-1}$ có các hàng $(0, 1)$ và $(1, 0)$. Các trị riêng của $A$ là $\sqrt{2}$ và $-\sqrt{2}$, nên câu trả lời cho câu hỏi cuối là không. Với một ma trận chuẩn tắc thì câu trả lời là có. (A2, Mục 9.7.)
9. $\lVert J \rVert_F = \sqrt{3}$. Ma trận $J^* J$ có vết 3 và định thức 1, nên các trị riêng của nó là $(3 \pm \sqrt{5})/2$. Chuẩn toán tử là căn bậc hai của trị riêng lớn hơn, tức là $(1 + \sqrt{5})/2$. Trị riêng duy nhất của $J$ là 1, nên bán kính phổ là 1. (A2, Mục 13.1 và 13.2.)
10. Theo các bất đẳng thức Weyl, trị riêng thứ $k$ dịch chuyển nhiều nhất là $\lVert E \rVert$. Vậy các trị riêng nằm trong $[4.5, 5.5]$, $[1.5, 2.5]$ và $[-0.5, 0.5]$. Trị riêng thứ hai của một ma trận Hermite $B$ là giá trị lớn nhất, trên mọi không gian con $S$ có số chiều 2, của giá trị nhỏ nhất của $x^* B x$ trên các vectơ đơn vị $x$ trong $S$. Đây là một trường hợp của định lý Courant-Fischer. (A2, Mục 13.5.)
11. Các trị riêng của $A \otimes B$ là các tích 3, 5, 6 và 10. Nếu $Ax = \lambda x$ và $By = \mu y$, thì $x \otimes y$ là một vectơ riêng của $A \otimes I + I \otimes B$ ứng với $\lambda + \mu$, nên các trị riêng là 4, 6, 5 và 7. Phương trình $AX - XB = Y$ có đúng một nghiệm với mỗi $Y$ khi và chỉ khi $A$ và $B$ không có trị riêng chung. (A2, Mục 11.4.)
12. Các vectơ $e_1 \wedge e_2$, $e_1 \wedge e_3$ và $e_2 \wedge e_3$ lập thành một cơ sở gồm các vectơ riêng, với các trị riêng 2, 3 và 6. Vết là 11 và định thức là 36. Tích $v \wedge w$ bằng 0 khi và chỉ khi $v$ và $w$ phụ thuộc tuyến tính. (A2, Mục 12.2 và 12.4.)
13. Các cột của một ma trận unita là các vectơ đơn vị, nên tập ấy bị chặn. Nó đóng vì $U^* U = I$ là một đẳng thức giữa các hàm liên tục của các phần tử. Trong một không gian hữu hạn chiều, một tập như vậy là compact, và một hàm thực liên tục trên một tập compact khác rỗng có giá trị lớn nhất. Trong $\ell^2$, hãy lấy hình cầu đơn vị đóng. Ở đó hàm $\sum_{n \ge 1} (1 - 1/n) \lvert x_n \rvert^2$ tới gần 1 tùy ý, nhưng không bao giờ bằng 1. (N3, Mục 4.5, 5.4 và 7.6.)
14. $f(X + H) = X^2 + XH + HX + H^2$, nên đạo hàm là ánh xạ tuyến tính $H \mapsto XH + HX$. Tại $X = I$, nó là $H \mapsto 2H$, và ánh xạ này khả nghịch. Theo định lý hàm ngược, $f$ ánh xạ một lân cận của $I$ một-một lên một lân cận của $f(I) = I$. (N3, Mục 11.1 và 11.6.)
15. Hàm $\alpha$ có một bước nhảy, với độ lớn 1, tại $1/2$, nên tích phân là giá trị của $x^2$ ở đó, tức là $1/4$. Điều kiện ấy là tính đồng liên tục, theo định lý Arzelà-Ascoli. (N3, Mục 10.3 và 12.4.)
