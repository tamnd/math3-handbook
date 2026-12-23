---
title: "Giống nhau tại mỗi điểm"
source: content/G8-riemannian-geometry/10-space-forms/01-scc-opening.md
source_hash: "140a3dec"
translator: agent
reviewed_by: ""
---

Theo @thm:jac-local-isometry, một đa tạp có độ cong hằng $1$, $0$ hoặc $-1$ trông gần mỗi điểm giống như $S^n$, $\mathbb{R}^n$ hoặc $\mathbb{H}^n$. Một sinh vật nhỏ có một cái thước không thể biết nó đang ở đâu. Xét toàn thể thì các đa tạp này khác nhau. Các mặt $S^2$ và $\mathbb{R}P^2$ có $K = 1$. Mặt phẳng, mặt trụ, xuyến phẳng và chai Klein có $K = 0$.

Khối mười hai mặt cho các ví dụ có số chiều $3$. Nếu bạn nhìn thẳng vào một mặt, thì mặt đối diện ở phía sau bị xoay đi $36°$. Vậy phép dán các mặt đối diện cần một phép xoay theo một bội lẻ của $36°$, tức là $\frac{1}{10}$, $\frac{3}{10}$ hoặc $\frac{5}{10}$ vòng, sang trái hoặc sang phải. Khi đó $30$ cạnh được chia thành các lớp: hai cạnh nằm trong cùng một lớp nếu một dãy các phép dán biến cạnh này thành cạnh kia. Để có một đa tạp, các góc của một lớp phải có tổng bằng $360°$. Hàm `Dodecahedron` trong `examples/G8/spaceforms` đếm các lớp.

| Phép xoay | Các lớp cạnh | Số lớp đỉnh | Góc cần có | Hình học |
| --- | --- | --- | --- | --- |
| $\frac{1}{10}$ | $10$ lớp, mỗi lớp $3$ cạnh | $5$ | $120°$ | $S^3$ |
| $\frac{3}{10}$ | $6$ lớp, mỗi lớp $5$ cạnh | $1$ | $72°$ | $\mathbb{H}^3$ |
| $\frac{5}{10}$ | $15$ lớp, mỗi lớp $2$ cạnh | $10$ | $180°$ | $S^3$ |

Một khối mười hai mặt đều trong $\mathbb{R}^3$ có góc $116.565°$ với mọi kích thước. Trên mặt cầu, góc tăng theo kích thước, còn trong không gian hyperbolic thì góc giảm. Vậy cả ba dòng đều dựng được. Trong dòng cuối, các mặt nằm trong một mặt cầu lớn, khối mười hai mặt là một nửa của $S^3$, và đa tạp là $\mathbb{R}P^3$. Dòng thứ nhất là mặt cầu Poincaré (Mục 10.5), và dòng thứ hai là không gian Seifert-Weber (Mục 10.8).

Không dòng nào ứng với $\mathbb{R}^3$. Nhưng một hình lập phương có các mặt đối diện được dán bằng các phép tịnh tiến là một xuyến phẳng, vì các góc là $90°$ và mỗi lớp có bốn cạnh.

::: check chk:scc-opening
1. Các góc tại các đỉnh của một hình vuông là $90°$. Dán các cạnh đối diện của nó bằng các phép tịnh tiến. Có bao nhiêu lớp đỉnh, và tổng các góc là bao nhiêu?
2. Vì sao không thể dùng phép xoay $\frac{2}{10}$ vòng cho khối mười hai mặt?
3. Một mặt cầu bán kính $2$ và một mặt cầu bán kính $1$ có thể có các tập mở đẳng cự với nhau không?
:::
