---
title: "Bạn đã sẵn sàng chưa?"
source: content/G17-geometric-group-theory/00-front/02-g17-are-you-ready.md
source_hash: "d2eb4e39"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ A3 Nhóm, G3 Đường cong và mặt, G5 Tôpô đại số và N7 Giải tích hàm. Bài có 15 câu hỏi. Hãy làm với một cây bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án ở cuối sách, trong @sec:g17-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của nó nêu tên trước khi bạn đến chương của cuốn sách này cần nó. Các câu 1, 2, 3, 7 và 10 cần cho Chương 1, và các câu 4, 5, 6, 8 và 11 cho Chương 2. Các câu 13 và 15 cần cho Chương 3, câu 9 cho Chương 6, và các câu 12 và 14 cho Chương 8.

## Nhóm

1. Cho $F$ là nhóm tự do trên $a$ và $b$. Tìm từ rút gọn của $abb^{-1}a^{-1}bab^{-1}$. Phần tử này có bằng $a$ không, và nó có liên hợp với $a$ không? Có bao nhiêu từ rút gọn có độ dài 3?
2. Cho $G$ là nhóm có phép trình bày $\langle a, t \mid tat^{-1} = a^2 \rangle$. Chứng minh rằng có một đồng cấu từ $G$ đến nhóm các song ánh của $\mathbb{R}$ biến $a$ thành $x \mapsto x + 1$ và $t$ thành $x \mapsto 2x$. Nhóm $G$ có abel không? Phần tử $a$ có cấp hữu hạn không?
3. Cho $x = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$ và $y = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix}$, và cho $H$ là nhóm mà chúng sinh ra. Tính $z = xyx^{-1}y^{-1}$. Chứng minh rằng $z$ giao hoán với $x$ và với $y$. Điều này nói gì về dãy tâm dưới của $H$?

## Mặt phẳng hyperbolic

4. Trong mô hình nửa mặt phẳng với mêtric $(dx^2 + dy^2)/y^2$, các đường trắc địa là gì? Tìm khoảng cách giữa $i$ và $4i$.
5. Một đa giác lồi có 8 cạnh trong mặt phẳng hyperbolic có góc $\pi/4$ tại mỗi đỉnh. Tìm diện tích của nó.
6. Chứng minh rằng $z \mapsto z + 1$ là một phép đẳng cự của mô hình nửa mặt phẳng. Chứng minh rằng với mỗi số dương cho trước, có những điểm mà nó dời đi một khoảng cách nhỏ hơn số đó. Có điểm nào mà nó dời đi một khoảng cách nhỏ nhất không?

## Nhóm cơ bản và phủ

7. Cho $X$ là một bó hai đường tròn. Vẽ một không gian phủ liên thông hai lá của $X$. Nhóm cơ bản của nó là gì? Một nhóm con có chỉ số 5 trong nhóm tự do hạng 2 có bao nhiêu phần tử sinh tự do?
8. Cho $a(x, y) = (x + 1, -y)$ và $b(x, y) = (x, y + 1)$ trên $\mathbb{R}^2$, và cho $G$ là nhóm mà chúng sinh ra. Tính $aba^{-1}$. Thương $\mathbb{R}^2/G$ là mặt nào, và nhóm cơ bản của nó là gì? Tìm một nhóm con có chỉ số 2 trong $G$ là một bản sao của $\mathbb{Z}^2$.
9. Một không gian được dán từ một hình vành khăn và hai đường tròn. Một đầu của hình vành khăn quấn hai vòng quanh đường tròn thứ nhất, và đầu kia quấn ba vòng quanh đường tròn thứ hai. Tìm nhóm cơ bản của không gian này. Chứng minh rằng nhóm này không abel.
10. Dán một đĩa vào một đường tròn bằng ánh xạ $z \mapsto z^3$. Nhóm cơ bản của không gian này là gì? Mô tả phủ phổ dụng của nó: phủ này có bao nhiêu đỉnh, cạnh và đĩa?
11. Đặc trưng Euler của mặt đóng định hướng giống $g$ là bao nhiêu? Một không gian phủ liên thông 3 lá của mặt giống 2 là một mặt đóng định hướng. Tìm giống của nó.

## Không gian Hilbert và toán tử

12. Cho $U$ là một toán tử unita trên một không gian Hilbert $\mathcal{H}$, và cho $V$ là tập mọi $v$ với $Uv = v$. Chứng minh rằng $V$ là một không gian con đóng, và rằng $U$ biến phần bù trực giao của $V$ vào chính phần bù đó.
13. Trên $\ell^2(\mathbb{Z})$ đặt $(Af)(n) = \tfrac{1}{2}(f(n - 1) + f(n + 1))$. Chứng minh rằng $A$ tự liên hợp và có chuẩn bằng 1. Có hàm $f \ne 0$ nào trong $\ell^2(\mathbb{Z})$ với $Af = f$ không?
14. Cho $C$ là một tập con lồi đóng khác rỗng của một không gian Hilbert. Chứng minh rằng có đúng một điểm của $C$ có chuẩn nhỏ nhất. Cho $U$ là một toán tử unita đưa $C$ vào chính nó. Chứng minh rằng $U$ giữ cố định điểm này.
15. Cho $T$ là một toán tử tự liên hợp bị chặn trên một không gian Hilbert, thỏa mãn $\langle Tx, x \rangle \ge 0$ với mỗi $x$, và cho $R$ là căn bậc hai dương của nó. Chứng minh rằng $Rx = 0$ khi và chỉ khi $Tx = 0$. Chứng minh rằng $\lVert Rx \rVert^2 = \langle Tx, x \rangle$.
