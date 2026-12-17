---
title: "Bài kiểm tra cột mốc"
source: content/G3-curves-and-surfaces/99-back/02-g3-milestone-check.md
source_hash: "d63efe47"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra cột mốc của cuốn sách: định lý Gauss-Bonnet cho một mặt compact đã định hướng, $\iint_S K\,dA = 2\pi\chi(S)$. Bạn có thể dùng nó để tìm độ cong toàn phần của một mặt từ hình dạng của nó, và để biết hình dạng của một mặt từ độ cong của nó. Bài cũng kiểm tra các công cụ dẫn tới định lý. Bài có 15 câu hỏi trong năm nhóm, mỗi nhóm cho một phần của cuốn sách và một nhóm cho cột mốc. Hãy làm bằng bút chì. Hầu hết mọi người cần khoảng 90 phút. Đáp án nằm trong @sec:g3-milestone-answers, và mỗi đáp án nêu tên các mục cần đọc lại.

## Đường cong

1. Tìm độ cong và độ xoắn của đường bậc ba xoắn $\boldsymbol{\gamma}(t) = (t, t^2, t^3)$ tại $t = 1$.
2. Tìm độ cong có dấu $\kappa_s(t)$ của đường elip $(3\cos t, \sin t)$, đi ngược chiều kim đồng hồ. Tìm giá trị lớn nhất và nhỏ nhất của nó, và các điểm nơi chúng đạt được. $\int \kappa_s\,ds$ trên một vòng bằng bao nhiêu, và định lý nào cho giá trị đó mà không cần tính?
3. Có đường cong đóng đơn nào trong mặt phẳng có độ dài $6$ và bao diện tích $3$ không?

## Mặt và các dạng của nó

4. Tìm $E$, $F$ và $G$ cho mặt đinh ốc $\mathbf{x}(u, v) = (v\cos u, v\sin u, u)$. Tìm diện tích của phần có $0 \le u \le 2\pi$ và $0 \le v \le 1$.
5. Với mặt yên ngựa $z = xy$ tại gốc tọa độ, tìm toán tử hình dạng, các độ cong chính và phương của chúng, $K$ và $H$. Độ cong pháp tuyến bằng $0$ theo những phương nào?
6. Trên mặt xuyến $\mathbf{x}(u, v) = ((2 + \cos v)\cos u, (2 + \cos v)\sin u, \sin v)$, $K$ dương, âm và bằng $0$ ở đâu? Tìm giá trị lớn nhất và nhỏ nhất của $K$, và các độ cong chính trên xích đạo ngoài $v = 0$.

## Hình học nội tại

7. Một mặt có dạng cơ bản thứ nhất $E = 1$, $F = 0$, $G = \cosh^2 u$. Tìm $K$. Một mảnh của nó có đẳng cự với một mảnh của mặt phẳng không?
8. Một đường trắc địa của mặt cầu đơn vị rời xích đạo về phía bắc với góc $30^\circ$ so với xích đạo. Dùng hệ thức Clairaut để tìm vĩ độ cao nhất mà nó đạt tới. Kiểm tra đáp án với đường tròn lớn mà đường trắc địa chạy dọc theo.
9. Trên mặt cầu đơn vị, tìm chu vi $C(\rho)$ và diện tích $A(\rho)$ của đường tròn trắc địa bán kính $\rho$ quanh cực bắc. Kiểm tra rằng $3(2\pi\rho - C(\rho))/(\pi\rho^3)$ dần tới $K$ khi $\rho \to 0$.
10. Một tam giác trắc địa trên mặt cầu bán kính $2$ có các góc $\pi/2$, $\pi/3$ và $\pi/3$. Tìm diện tích của nó.

## Các mặt đặc biệt

11. Với mặt dây xích $\mathbf{x}(u, v) = (\cosh v\cos u, \cosh v\sin u, v)$, tìm $E$, $F$, $G$, $e$, $f$ và $g$. Chứng tỏ rằng $H = 0$, và tìm $K$ và độ cong toàn phần của cả mặt dây xích. Ánh xạ Gauss của nó phủ phần nào của mặt cầu?
12. Trong mặt phẳng hyperbolic $\mathbb{H}$, tìm độ dài của đoạn trục $v$ từ $(0, 1)$ tới $(0, 2)$. Tìm diện tích của một tam giác trắc địa trong $\mathbb{H}$ có các góc $\pi/2$, $\pi/4$ và $\pi/6$.

## Cột mốc

13. Tìm $\iint_S K\,dA$ cho ellipsoid $x^2 + y^2/4 + z^2/9 = 1$ mà không tính $K$. Sau đó cho $S$ là một mặt compact trong $\mathbb{R}^3$ vi phôi với một mặt xuyến. Chứng tỏ rằng $S$ có một điểm tại đó $K > 0$ và một điểm tại đó $K < 0$.
14. Một mặt compact liên thông đã định hướng $S$ có một phép tam giác phân trong đó đúng sáu tam giác gặp nhau tại mỗi đỉnh. Tìm $\chi(S)$, giống của $S$ và $\iint_S K\,dA$. Nếu đúng năm tam giác gặp nhau tại mỗi đỉnh thì sao? Nêu tên một phép tam giác phân của mỗi loại.
15. Cho $S$ là một mặt compact liên thông đã định hướng có giống $2$. Tìm $\iint_S K\,dA$. $S$ có một trường vectơ tiếp xúc không có không điểm nào không? Một trường vectơ trên $S$ có các không điểm cô lập, và mỗi không điểm có chỉ số $-1$. Nó có bao nhiêu không điểm? Một lưới tam giác đóng có hình dạng của $S$. Tổng các khuyết góc của nó bằng bao nhiêu?

## Bắt đầu từ đâu

Nếu bạn làm đúng từ 12 câu trở lên, trong đó có các Câu 13 đến 15, bạn đã đạt cột mốc, và bạn đã sẵn sàng cho các cuốn của @sec:g3-where-next. Nếu bạn làm sai một câu, hãy đọc các mục mà đáp án của nó nêu tên, và làm lại câu đó. Nếu bạn làm sai từ hai câu trở lên trong một nhóm, hãy đọc lại các chương của phần đó, cùng các bài tập mức 2 của chúng.
