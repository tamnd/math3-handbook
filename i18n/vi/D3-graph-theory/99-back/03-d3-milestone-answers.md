---
title: "Đáp án bài kiểm tra cột mốc"
source: content/D3-graph-theory/99-back/03-d3-milestone-answers.md
source_hash: "71a0b0a4"
translator: agent
reviewed_by: ""
---

Đây là đáp án của @sec:d3-milestone-check. Sau mỗi đáp án, phần trong ngoặc nêu tên các mục cần đọc lại. Một chứng minh hay một cách dựng đúng khác cũng đúng.

## Tính liên thông và cặp ghép

1. Các đường đi $000, 100, 110, 111$ và $000, 010, 011, 111$ và $000, 001, 101, 111$ chỉ có chung các đầu mút. Một đường đi thứ tư sẽ rời $000$ qua một cạnh thứ tư, nhưng $000$ có bậc 3. Ba đỉnh kề $100$, $010$ và $001$ của $000$ tách nó khỏi $111$, và không có hai đỉnh nào làm được điều đó. Định lý Menger nói rằng cỡ nhỏ nhất của một tập tách bằng số lớn nhất các đường đi như vậy, ở đây là 3. (@sec:kcon-separators và @sec:kcon-menger.)
2. Các khối là tam giác $abv$, tam giác $cdv$ và cạnh $ce$. Các đỉnh cắt là $v$ và $c$. Cây khối là một đường đi: khối $abv$, đỉnh $v$, khối $cdv$, đỉnh $c$, và khối $ce$. (@sec:kcon-blocks.)
3. Lấy $S = \{z\}$. Khi đó $G - S$ có ba tam giác là các thành phần lẻ, nên $\operatorname{odd}(G - S) - |S| = 2$, và công thức Tutte-Berge cho nhiều nhất $(10 - 2)/2 = 4$ cạnh trong một cặp ghép. Cặp ghép $\{zx, yy'\}$ trong tam giác thứ nhất $xyy'$, cùng một cạnh trong mỗi tam giác trong hai tam giác còn lại, có 4 cạnh. Vậy cỡ lớn nhất là 4. (@sec:gmat-tutte và @sec:gmat-tutte-berge.)
4. Lấy một đỉnh $v$ và ba bản sao của $K_4$ với một cạnh được chia nhỏ. Nối $v$ với đỉnh chia nhỏ của mỗi bản sao. Mọi đỉnh có bậc 3, và đồ thị có 16 đỉnh. Mỗi bản sao có 5 đỉnh, nên $G - v$ có ba thành phần lẻ, và điều kiện Tutte không đúng với $S = \{v\}$. Ba cạnh tại $v$ là các cầu, nên đồ thị không thỏa mãn giả thiết "không có cầu" của định lý Petersen. (@sec:fctr-petersen.)

## Chu trình và tô màu

5. Xóa $m$ đỉnh của phần nhỏ hơn. Việc này để lại $n > m$ đỉnh cô lập. Một đồ thị Hamilton có nhiều nhất $|S|$ thành phần sau khi xóa một tập $S$, nên $K_{m,n}$ không phải là đồ thị Hamilton. Trong $K_{3,3}$ các cặp không kề nhau nằm trong một phần, và tổng bậc của chúng là $3 + 3 = 6 = n$. Vậy bao đóng thêm tất cả các cặp đó, và bao đóng là $K_6$. Theo định lý Bondy và Chvátal, $K_{3,3}$ là đồ thị Hamilton, như chu trình quanh lục giác cho thấy. (@sec:ham-closure và @sec:ham-toughness.)
6. $M(G)$ có $2n + 1$ đỉnh và $3m + n$ cạnh, nên $M(C_5)$ có 11 đỉnh và 20 cạnh. Sắc số của nó là $\chi(C_5) + 1 = 4$. Nó không có tam giác, vì phép dựng Mycielski giữ cho đồ thị không có tam giác, và nó có chu trình độ dài 4 $v_1 v_2 v_3 u_2$, vì bản sao $u_2$ của $v_2$ được nối với các đỉnh kề $v_1$ và $v_3$ của $v_2$. Vậy chu trình ngắn nhất của nó có độ dài 4. (@sec:vcol-mycielski.)
7. $K_5$ có 10 cạnh, và một cặp ghép trong nó có nhiều nhất 2 cạnh. Vậy bốn màu phủ nhiều nhất 8 cạnh, và $\chi'(K_5) = 5$: đồ thị quá đầy, nên nó thuộc lớp hai. $K_{3,4}$ là đồ thị hai phía với $\Delta = 4$, nên $\chi'(K_{3,4}) = 4$ theo định lý Kőnig. (@sec:ecol-konig và @sec:ecol-classes.)
8. Cho $x$ và $y$ là hai đỉnh của một phần. Cho $x$ danh sách $\{1, 2\}$, $y$ danh sách $\{3, 4\}$, và bốn đỉnh còn lại các danh sách $\{1, 3\}$, $\{1, 4\}$, $\{2, 3\}$ và $\{2, 4\}$. Mỗi cách chọn màu cho $x$ và $y$ dùng hết toàn bộ danh sách của một đỉnh khác. Không phải mọi đồ thị phẳng đều 4-chọn được: Voigt đã dựng một đồ thị phẳng không 4-chọn được. Thomassen chứng minh rằng mọi đồ thị phẳng đều 5-chọn được. (@sec:lcol-two-choosable, @sec:lcol-thomassen và @sec:lcol-voigt.)

## Cực trị và có hướng

9. Theo định lý Turán, đồ thị lớn nhất có 10 đỉnh và không có $K_4$ là đồ thị Turán $T(10, 3)$, với các phần có cỡ 4, 3 và 3. Nó có $45 - 6 - 3 - 3 = 33$ cạnh. Theo định lý Mantel, một đồ thị có 7 đỉnh và không có tam giác có nhiều nhất $\lfloor 49/4 \rfloor = 12$ cạnh, và $K_{3,4}$ đạt được số này. (@sec:tur-mantel và @sec:tur-turan.)
10. Có. Tổng là $10 = \binom{5}{2}$, và tổng của $k$ số hạng đầu là $0, 1, 4, 7, 10$, các tổng này ít nhất bằng $\binom{k}{2} = 0, 1, 3, 6, 10$. Vậy điều kiện Landau đúng. Trong một giải đấu ứng với dãy này, $v_1$ thua mọi trận, $v_2$ chỉ thắng $v_1$, và $v_3$, $v_4$, $v_5$ thắng $v_1$ và $v_2$ và tạo thành một chu trình có hướng độ dài 3. (@sec:dig-kings-scores.)

## Đại số tuyến tính

11. Xóa một hàng và cột cùng chỉ số của ma trận Laplace $L = 4I - J$ của $K_4$. Định thức con là $\det \begin{bmatrix} 3 & -1 & -1 \\ -1 & 3 & -1 \\ -1 & -1 & 3 \end{bmatrix} = 16$. Các trị riêng của $L$ là 0 và ba lần 4, nên số đếm là $(4 \cdot 4 \cdot 4)/4 = 16$. Cả hai khớp với công thức Cayley $4^{4 - 2}$. (@sec:gmx-matrix-tree.)
12. Trị riêng $k = 3$ có bội 1. Hai trị riêng còn lại là các nghiệm của $x^2 - (a - c)x - (k - c) = x^2 + x - 2$, tức là $r = 1$ và $s = -2$. Các bội $f$ và $g$ của chúng thỏa mãn $f + g = 9$ và $3 + f - 2g = 0$, vì vết của $A$ bằng 0. Vậy $f = 5$ và $g = 4$. (@sec:srg-eigenvalues.)

## Tính phẳng

13. Giả sử $K_{3,3}$ được vẽ trong mặt phẳng. Nó không có tam giác, nên mỗi mặt có ít nhất 4 cạnh trên biên, và $4f \le 2m = 18$. Công thức Euler cho $f = 2 - 6 + 9 = 5$, nhưng $4 \cdot 5 > 18$. Với đồ thị Petersen, mỗi mặt có ít nhất 5 cạnh, nên $5f \le 2m = 30$ và $f \le 6$. Công thức Euler cho $f = 2 - 10 + 15 = 7$, một mâu thuẫn. (@sec:kur-plane-graphs.)
14. Xóa đường chéo $\{0, 4\}$. Lấy các phần $\{1, 3, 6\}$ và $\{2, 5, 7\}$. Các cạnh $12$, $15$, $32$, $37$, $62$, $65$ và $67$ nối chúng trực tiếp, và các đường đi $1, 0, 7$ và $3, 4, 5$ nối hai cặp cuối cùng. Một phép chia nhỏ của $K_5$ cần năm đỉnh bậc 4, nhưng $V_8$ là đồ thị bậc ba. Vậy $V_8$ không phẳng, và các đồ thị con Kuratowski của nó là các phép chia nhỏ của $K_{3,3}$. (@sec:kur-minors và @sec:kur-kuratowski.)
15. Đỉnh thứ tư là trung bình của ba đỉnh kề của nó, $(1, 1)$. Số Heawood là $H(2) = \lfloor (7 + \sqrt{97})/2 \rfloor = 8$. Đồ thị $K_8$ có giống $\lceil 4 \cdot 5 / 12 \rceil = 2$ theo định lý của Ringel và Youngs, và nó cần 8 màu. (@sec:kur-tutte-embedding và @sec:kur-heawood.)
