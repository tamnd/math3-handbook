---
title: Đáp án bài kiểm tra
source: content/D3-graph-theory/99-back/01-d3-answers.md
source_hash: "33cc9713"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:d3-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của D1 hay A1 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Theo bổ đề bắt tay, tổng các bậc bằng hai lần số cạnh, nên tổng đó là số chẵn. Chín đỉnh bậc 3 cho tổng lẻ 27, nên không có đồ thị như vậy. Tám đỉnh bậc 3 cho tổng 24, nên đồ thị có 12 cạnh. (D1, Mục 9.3.)
2. $Q_3$ là đồ thị hai phía: các đỉnh của nó là các từ ba bit, và mỗi cạnh nối một từ có số chữ số một chẵn với một từ có số chữ số một lẻ. Đồ thị Petersen không phải là đồ thị hai phía, vì chu trình độ dài 5 ở vòng ngoài của nó là một chu trình lẻ, và một đồ thị hai phía không có chu trình lẻ. (D1, Mục 9.4 và 10.7.)
3. Chỉ có $34$ là cầu. Một cạnh là cầu khi và chỉ khi nó không nằm trên chu trình nào. Các cạnh $12$, $13$ và $23$ nằm trên tam giác $123$, và các cạnh $45$, $46$ và $56$ nằm trên tam giác $456$, nhưng không chu trình nào dùng $34$. (D1, Mục 10.4.)
4. Một cây có $n$ đỉnh thì có $n - 1$ cạnh, nên cây thứ nhất có 9 cạnh. Giả sử cây thứ hai có $\ell$ lá. Nó có $\ell + 4$ đỉnh và $\ell + 3$ cạnh, và tổng các bậc của nó là $\ell + 12$. Bổ đề bắt tay cho $\ell + 12 = 2(\ell + 3)$, nên $\ell = 6$. (D1, Mục 11.1 và 11.2.)
5. Một đồ thị liên thông có chu trình Euler khi và chỉ khi mọi đỉnh đều có bậc chẵn. Cả ba đồ thị đều liên thông. $K_4$ có các bậc bằng 3, nên không có. $K_5$ có các bậc bằng 4, và $K_{2,4}$ có các bậc 4 và 2, nên cả hai đều có. (D1, Mục 10.5.)
6. Định lý Hall: một đồ thị hai phía có hai phần $X$ và $Y$ có một cặp ghép phủ $X$ khi và chỉ khi $|N(S)| \ge |S|$ với mọi tập $S \subseteq X$. Ở đây $S = \{a, b, c\}$ có $N(S) = \{1, 2\}$, với $|N(S)| = 2 < 3$. Vậy không có cặp ghép nào phủ $a$, $b$, $c$ và $d$. (D1, Mục 12.2.)
7. Các đỉnh 1 và 6 không được $M$ phủ, và đường đi $1, 2, 3, 4, 5, 6$ dùng các cạnh $12$, $23$, $34$, $45$ và $56$, lần lượt nằm ngoài và nằm trong $M$. Vậy nó là một đường tăng. Đổi các cạnh trên nó để được $\{12, 34, 56\}$, một cặp ghép hoàn hảo. Định lý Berge: một cặp ghép là lớn nhất khi và chỉ khi nó không có đường tăng. (D1, Mục 12.4.)
8. Định lý Kőnig: trong một đồ thị hai phía, kích thước lớn nhất của một cặp ghép bằng kích thước nhỏ nhất của một phủ đỉnh. Trong $K_{2,3}$ với hai phần $\{a, b\}$ và $\{1, 2, 3\}$, cặp ghép $\{a1, b2\}$ có kích thước 2, và tập $\{a, b\}$ là một phủ đỉnh có kích thước 2. Không cặp ghép nào lớn hơn, vì mọi cạnh đều gặp $\{a, b\}$. (D1, Mục 12.3.)
9. Thuật toán tham lam tô màu các đỉnh theo một thứ tự nào đó và gán cho mỗi đỉnh màu nhỏ nhất mà không đỉnh kề nào đã tô màu của nó có. Một đỉnh có nhiều nhất $\Delta(G)$ đỉnh kề, nên luôn có một trong các màu $1, \dots, \Delta(G) + 1$ còn trống. $\chi(C_5) = 3$: một chu trình lẻ cần ba màu, và ba màu là đủ. Đồ thị Petersen cũng có $\chi = 3$. Nó có một chu trình độ dài 5, nên cần ba màu, và định lý Brooks cho ba màu, vì nó liên thông, chính quy bậc ba, và không phải đồ thị đầy đủ cũng không phải chu trình lẻ. (D1, Mục 13.2 đến 13.4.)
10. Công thức Euler $n - m + f = 2$ cho $f = 2 - 10 + 15 = 7$. Với chặn trên, lấy một đồ thị phẳng đã vẽ liên thông với $n \ge 3$ (thêm cạnh nếu nó không liên thông). Mỗi mặt có ít nhất 3 cạnh trên biên của nó và mỗi cạnh nằm trên nhiều nhất 2 mặt, nên $3f \le 2m$. Khi đó $2 = n - m + f \le n - m + 2m/3$, cho ta $m \le 3n - 6$. $K_5$ có $10 > 3 \cdot 5 - 6 = 9$ cạnh, nên nó không phẳng. (D1, Mục 13.5 và 13.6.)
11. Cho $12$ và $34$ màu thứ nhất, $13$ và $24$ màu thứ hai, và $14$ và $23$ màu thứ ba. Mỗi màu là một cặp ghép hoàn hảo, nên các cạnh có chung một đầu nhận các màu khác nhau. Trong $K_3$, hai cạnh bất kỳ đều có chung một đầu, nên ba cạnh cần ba màu. (D1, Mục 13.8.)
12. Một cạnh $uv$ có hai đầu khác màu với xác suất $1/2$: màu của $v$ khác màu của $u$ trong một nửa số trường hợp. Theo tính tuyến tính của kỳ vọng, kỳ vọng của số cạnh như vậy là $m/2$. Một biến ngẫu nhiên đạt ít nhất giá trị kỳ vọng của nó ở một kết quả nào đó, nên có một cách tô màu cho ít nhất $m/2$ cạnh như vậy. Khi đó các đỉnh đỏ và các đỉnh xanh cho một lát cắt có ít nhất $m/2$ cạnh. (D1, Mục 15.4 và 15.7.)
13. $2 \cdot (2 \cdot 2 - (-1)(-1)) - (-1) \cdot ((-1) \cdot 2 - (-1) \cdot 0) + 0 = 2 \cdot 3 - 2 = 4$. (A1, Mục 7.5.)
14. $A = J - I$, trong đó $J$ là ma trận $3 \times 3$ toàn số một. Khi đó $A^2$ có 2 trên đường chéo và 1 ở các vị trí khác, còn $A^3$ có 2 trên đường chéo và 3 ở các vị trí khác. Vậy có 2 hành trình đóng độ dài 3 bắt đầu tại một đỉnh: đi một vòng quanh tam giác theo mỗi chiều. Trong một đồ thị bất kỳ, một tam giác cho 6 hành trình đóng độ dài 3, hai hành trình từ mỗi đỉnh của nó, và mọi hành trình đóng độ dài 3 đều đi vòng quanh một tam giác. Vậy số tam giác là $\operatorname{tr}(A^3)/6$. (A1, Mục 3.8.)
15. $L = \begin{bmatrix} 1 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 1 \end{bmatrix}$. Phép nhân cho $L(1, 1, 1) = (0, 0, 0)$, $L(1, 0, -1) = (1, 0, -1)$ và $L(1, -2, 1) = (3, -6, 3)$. Vậy các trị riêng là 0, 1 và 3. Đúng một trị riêng bằng 0, và số trị riêng bằng 0 của $L$ là số thành phần liên thông của đồ thị. (A1, Mục 8.1 và 9.3.)
