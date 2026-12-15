---
title: Tổng trực tiếp và không gian con bất biến
source: content/A2-advanced-linear-algebra/04-invariant-subspaces/index.md
source_hash: "4dbd0776"
translator: agent
reviewed_by: ""
---

Cho $A$ là ma trận cỡ $3 \times 3$ dưới đây. Nó gửi mỗi vectơ của mặt phẳng $z = 0$ tới một vectơ của chính mặt phẳng đó: thành phần thứ ba của $A(x, y, 0)$ bằng $0$. Trên mặt phẳng này, $A$ quay mỗi vectơ một góc $45^\circ$ và kéo dài nó $\sqrt{2}$ lần. Vậy không có đường thẳng nào của mặt phẳng đi vào chính nó, và mặt phẳng không chứa vectơ riêng thực nào. Vectơ $e_3 = (0, 0, 1)$ rời khỏi đường thẳng của nó: $Ae_3 = (1, 0, 2)$. Nhưng vectơ $(1, 1, 2)$ là một vectơ riêng với trị riêng $2$, và đường thẳng của nó cùng với mặt phẳng lấp đầy $\mathbb{R}^3$. @fig:inv-opening cho thấy mặt phẳng, đường thẳng và vectơ rời khỏi đường thẳng của nó.
$$ A = \begin{bmatrix} 1 & -1 & 1 \\ 1 & 1 & 0 \\ 0 & 0 & 2 \end{bmatrix}, \qquad [A]_{\mathcal{B}} = \begin{bmatrix} 1 & -1 & 0 \\ 1 & 1 & 0 \\ 0 & 0 & 2 \end{bmatrix}. $$
Trong cơ sở $\mathcal{B} = (e_1, e_2, (1, 1, 2))$, ma trận của $A$ tách thành một khối $2 \times 2$ cho mặt phẳng và một khối $1 \times 1$ cho đường thẳng. Khối cho mặt phẳng là ma trận quay-co giãn của A1, và đa thức đặc trưng của $A$ là $(x^2 - 2x + 2)(x - 2)$.

::: figure fig:inv-opening {fig=a2-inv-opening width=0.9}
Mặt phẳng $z = 0$ đi vào chính nó dưới tác động của $A$: một vectơ $u$ của mặt phẳng và ảnh $Au$ của nó đều nằm trong mặt phẳng. Vectơ $e_3$ rời khỏi đường thẳng của nó, còn đường thẳng của $(1, 1, 2)$ đi vào chính nó.
:::

Một ma trận có một cơ sở gồm các vectơ riêng chia không gian thành các đường thẳng mà ma trận giữ nguyên. Một phép quay của mặt phẳng không giữ đường thẳng nào, và một ma trận thực có thể có quá ít vectơ riêng. Khi đó ta tìm những mảnh lớn hơn: các không gian con mà toán tử gửi vào chính chúng. Các không gian con bất biến này là công cụ chính của Phần II, nơi chúng dẫn tới dạng Jordan. Chương này cung cấp ngôn ngữ: tổng trực tiếp của nhiều không gian con, các phép chiếu cắt một vectơ thành các phần của nó, các không gian con bất biến và các ma trận khối mà chúng cho ta. Trên số phức, chương này chứng minh rằng mọi toán tử đều có một ma trận tam giác trên.

## Mục tiêu

Học xong chương này, bạn có thể:

- quyết định một tổng của nhiều không gian con có trực tiếp hay không, bằng năm phép thử tương đương;
- tìm một phần bù của một không gian con, và ma trận của phép chiếu lên một không gian con dọc theo một phần bù;
- phân biệt một phép chiếu xiên với một phép chiếu trực giao;
- tìm các không gian con bất biến của một toán tử, và thu hẹp của toán tử lên chúng;
- viết ma trận tam giác khối của một toán tử có một không gian con bất biến, và phân tích đa thức đặc trưng của nó;
- tam giác hóa một toán tử có đa thức đặc trưng tách thành các nhân tử bậc nhất, bằng tay và bằng thuật toán hạ bậc;
- tìm một vectơ riêng chung của các toán tử giao hoán, và chéo hóa đồng thời các toán tử chéo hóa được giao hoán với nhau.

## Kiến thức cần có

Từ A1 ta dùng [[subspace-sum|tổng của các không gian con]] và [[direct-sum|tổng trực tiếp]] của hai không gian con, [[basis|cơ sở]] và [[dimension|số chiều]], và [[matrix-of-map|ma trận của một ánh xạ tuyến tính]] trong một cơ sở cùng với [[similar-matrices|các ma trận đồng dạng]]. Ta dùng [[determinant|định thức]] với khai triển theo phần bù đại số, [[eigenvalue|các trị riêng]] và [[eigenspace|các không gian riêng]] của một ma trận, [[characteristic-polynomial|đa thức đặc trưng]] và các ma trận [[diagonalizable|chéo hóa được]]. Mục 4.2 so sánh với [[orthogonal-projection|phép chiếu trực giao]] của A1, Chương 10. Từ các chương đầu của sách này, ta dùng các không gian vectơ trên một trường $F$ bất kỳ và sự kiện rằng mọi không gian đều có một cơ sở. Ta cũng dùng không gian thương $V/U$ của Chương 2 và cơ sở gồm các lớp kề của nó.
