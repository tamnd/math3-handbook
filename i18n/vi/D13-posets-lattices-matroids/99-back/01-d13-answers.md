---
title: "Đáp án bài kiểm tra"
source: content/D13-posets-lattices-matroids/99-back/01-d13-answers.md
source_hash: "0bef1814"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:d13-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu ấy.

1. Biểu đồ có 1 ở dưới cùng, 2 và 3 ở trên nó, 4 và 6 ở trên 2, trong đó 6 cũng ở trên 3, và 12 ở trên cùng. Các xích dài nhất là $1, 2, 4, 12$ và $1, 2, 6, 12$ và $1, 3, 6, 12$. Mỗi xích có 4 phần tử và độ dài 3. Các phản xích lớn nhất có 2 phần tử, và đó là $\{2, 3\}$, $\{3, 4\}$ và $\{4, 6\}$. (D2, Mục 9.1.)
2. Hội là bội chung nhỏ nhất và giao là ước chung lớn nhất, nên $4 \vee 6 = 12$ và $4 \wedge 6 = 2$. Trong các tập con, hội là hợp của hai tập và giao là phần chung của hai tập. (D2, Mục 9.2.)
3. Ta có $\mu(1, n) = (-1)^k$ khi $n$ là tích của $k$ số nguyên tố khác nhau, và $\mu(1, n) = 0$ khi một số chính phương lớn hơn 1 chia hết $n$. Vậy $\mu(1, 12) = 0$ và $\mu(1, 6) = 1$. Phép nghịch đảo cho $\varphi(n) = \sum_{d \mid n} \mu(1, d) \, n/d$. Với $n = 12$, các ước 1, 2, 3 và 6 góp vào $12 - 6 - 4 + 2 = 4$, nên $\varphi(12) = 4$. (D2, Mục 9.5.)
4. $\mu(\emptyset, \emptyset) = 1$. Một tập có một phần tử nhận giá trị $-1$, và một tập có hai phần tử nhận giá trị $-(1 - 1 - 1) = 1$. Khi đó $\mu(\emptyset, \{1, 2, 3\}) = -(1 - 3 + 3) = -1$. Tổng quát, $\mu(\emptyset, S) = (-1)^k$ khi $S$ có $k$ phần tử. (D2, Mục 9.4.)
5. $\mu(\hat 0, a) = \mu(\hat 0, b) = \mu(\hat 0, c) = -1$. Vậy $\mu(\hat 0, \hat 1) = -(1 - 1 - 1 - 1) = 2$. (D2, Mục 9.4.)
6. Xích $\emptyset < \{1, 2, 3\}$ có độ dài 1, nên $c_1 = 1$. Một xích có độ dài 2 có ở giữa một tập với một hoặc hai phần tử, nên $c_2 = 6$. Một xích có độ dài 3 là một xích tối đại, ứng với mỗi cách xếp thứ tự ba phần tử có một xích, nên $c_3 = 6$. Khi đó $-1 + 6 - 6 = -1$, giá trị ở Câu 4. Đây là định lý của Philip Hall. (D2, Mục 9.6.)
7. Các đỉnh $a$, $b$ và $c$ chỉ có các đỉnh kề 1 và 2, nên điều kiện Hall không đúng với $\{a, b, c\}$, và một cặp ghép phủ nhiều nhất hai trong ba đỉnh đó. Cặp ghép $a1$, $b2$, $d3$ có 3 cạnh, và nó là một cặp ghép lớn nhất. Tập $\{1, 2, d\}$ gặp mọi cạnh, nên nó là một phủ đỉnh nhỏ nhất. Cả hai có 3 phần tử, như định lý Kőnig nói. (D1, Mục 12.2 và 12.3.)
8. Chu trình $C_5$ cần 3 màu, vì nó là một chu trình lẻ, và clique lớn nhất của nó có 2 đỉnh. Vậy $C_5$ không hoàn hảo. Đường đi có 4 đỉnh là một đồ thị hai phía, và mỗi đồ thị con cảm sinh của nó cũng vậy. Mỗi đồ thị con như thế, nếu có cạnh, thì có sắc số 2 và một clique lớn nhất gồm 2 đỉnh, còn nếu không có cạnh thì cả hai số đều không quá 1. Vậy đường đi này hoàn hảo. (D3, Mục 5.7.)
9. Xóa một cạnh thì được một đường đi có 4 đỉnh, với $t(t-1)^3$ cách tô màu. Co cạnh đó thì được một tam giác, với $t(t-1)(t-2)$ cách tô màu. Vậy $P(C_4, t) = t(t-1)^3 - t(t-1)(t-2) = t^4 - 4t^3 + 6t^2 - 3t$. Khi đó $P(C_4, 2) = 2$ và $P(C_4, 3) = 18$. (D3, Mục 5.6.)
10. Có $2^4 = 16$ phép định hướng. Chỉ có hai phép định hướng đi vòng quanh chu trình là có chu trình có hướng, nên 14 phép là không chu trình. Ngoài ra $P(C_4, -1) = 1 + 4 + 6 + 3 = 14$. Đây là định lý Stanley: $(-1)^n P(G, -1)$ đếm các phép định hướng không chu trình của một đồ thị có $n$ đỉnh. (D3, Mục 5.6.)
11. Công thức Euler cho $8 - 12 + f = 2$, nên $f = 6$. Đồ thị đối ngẫu có một đỉnh trong mỗi mặt trong 6 mặt, và một cạnh cắt ngang mỗi cạnh trong 12 cạnh của khối lập phương. Mỗi mặt của khối lập phương kề với bốn mặt khác, và mỗi đỉnh của khối lập phương nằm trên ba mặt. Vậy đồ thị đối ngẫu là khối bát diện, với 6 đỉnh, 12 cạnh và 8 mặt tam giác. (D3, Mục 12.1.)
12. Khai triển theo hàng thứ nhất cho $1 \cdot (1 - 0) - 1 \cdot (0 - 1) + 0 = 2$. Vậy $A$ có hạng 3 trên các số thực. Trên $\mathbb{F}_2$ định thức bằng 0, và tổng của hai hàng đầu là hàng thứ ba, nên hạng là 2. (A1, Mục 4.7 và 7.5.)
13. Một không gian con có số chiều 1 được sinh bởi một trong 7 vectơ khác 0, nên có 7 không gian con như vậy. Một không gian con có số chiều 2 là hạt nhân của một trong 7 ánh xạ $v \mapsto a \cdot v$ với $a \neq 0$, nên cũng có 7 không gian con. Hệ số nhị thức Gauss $\binom{3}{1}_2 = \binom{3}{2}_2 = 7$ cho cùng các số đó. (D2, Mục 4.4.)
14. Ba đường thẳng chỉ gặp nhau tại gốc tọa độ, và mỗi đường có $p$ điểm. Vậy chúng phủ $3(p - 1) + 1$ điểm, và còn lại $p^2 - 3p + 2 = (p - 1)(p - 2)$ điểm. Với $p = 5$ số này là 12. (A1, Mục 4.7.)
15. Ánh xạ là toàn ánh, nên ảnh của nó có số chiều 1, và định lý hạng và số khuyết cho một hạt nhân có số chiều $3 - 1 = 2$. Nó có $3^2 = 9$ vectơ. (A1, Mục 6.3.)
