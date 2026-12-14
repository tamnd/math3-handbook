---
title: Ma trận đối xứng và định lý phổ
source: content/A1-linear-algebra/12-symmetric/index.md
source_hash: "2e6e3ff9"
translator: agent
reviewed_by: ""
---

Lấy ma trận $S = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$ và tác động nó lên mọi điểm của đường tròn đơn vị. Ảnh là một elip, như @fig:symmetric-opening cho thấy. Trục dài của elip nằm theo phương $(1, 1)$, trục ngắn nằm theo phương $(-1, 1)$, và hai phương này vuông góc với nhau. Một điểm trên trục dài biến thành bốn lần chính nó, một điểm trên trục ngắn biến thành hai lần chính nó. Mọi điểm khác vừa bị quay vừa bị kéo giãn: $\mathbf{x} = (1, 0)$ biến thành $(3, 1)$, điểm này không nằm trên đường thẳng chứa $\mathbf{x}$.

::: figure fig:symmetric-opening {fig=a1-symmetric-opening width=0.95}
Một ma trận đối xứng kéo giãn mặt phẳng dọc theo hai phương vuông góc. (a) Đường tròn đơn vị cùng các vectơ riêng đơn vị $\mathbf{q}_1 = (1, 1)/\sqrt2$ và $\mathbf{q}_2 = (-1, 1)/\sqrt2$ của $S = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$, và vectơ $\mathbf{x} = (1, 0)$. (b) Ảnh của đường tròn là một elip với các bán trục $4\mathbf{q}_1$ và $2\mathbf{q}_2$. Vectơ $S\mathbf{x} = (3, 1)$ không nằm trên đường thẳng chứa $\mathbf{x}$. Đường tròn màu xám là đường tròn đơn vị vẽ theo tỉ lệ của (b).
:::

Hai phương đó là các vectơ riêng của $S$, và các hệ số kéo giãn 4 và 2 là các trị riêng của nó. Chương 8 đã chỉ ra rằng nhiều ma trận có các vectơ riêng không vuông góc với nhau, và một số ma trận thực không có trị riêng thực nào. Ma trận đối xứng không gặp vấn đề nào trong hai vấn đề đó. Các trị riêng của nó là số thực, và nó có một bộ đầy đủ các vectơ riêng vuông góc với nhau. Đó là định lý phổ, kết quả chính của chương. Định lý nói rằng trong một cơ sở trực chuẩn thích hợp, ma trận đối xứng là một ma trận đường chéo.

Định lý này có nhiều ứng dụng, và chương này xét bốn ứng dụng. Nó biến một biểu thức bậc hai như $5x^2 + 4xy + 2y^2$ thành một tổng các bình phương, và nhờ đó nhận dạng được đường cong $5x^2 + 4xy + 2y^2 = 6$. Nó cho năm tiêu chuẩn nhận biết các ma trận có năng lượng $\mathbf{x}^{\mathsf T}A\mathbf{x}$ luôn dương, tức là các ma trận của những bài toán cực tiểu trong vật lý, thống kê và tối ưu hóa. Với các ma trận này, phép khử trở thành phân tích Cholesky $A = LL^{\mathsf T}$, với chi phí bằng một nửa phân tích $LU$. Cuối cùng, thương Rayleigh tìm trị riêng lớn nhất và trị riêng nhỏ nhất như một giá trị lớn nhất và một giá trị nhỏ nhất, và phương pháp Jacobi tính mọi trị riêng bằng một dãy các phép quay.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng một ma trận đối xứng thực có các trị riêng thực, và các vectơ riêng ứng với các trị riêng khác nhau thì vuông góc với nhau;
- chéo hóa một ma trận đối xứng bằng một ma trận trực giao, $A = Q\Lambda Q^{\mathsf T}$, kể cả khi có trị riêng lặp lại;
- viết một ma trận đối xứng thành tổng các phép chiếu hạng một, mỗi phép chiếu ứng với một trị riêng;
- tìm các trục chính của một dạng toàn phương và gọi tên đường cong $\mathbf{x}^{\mathsf T}A\mathbf{x} = 1$ trong mặt phẳng;
- xác định một ma trận đối xứng có xác định dương hay không bằng năm tiêu chuẩn tương đương, và biết khi nào nên dùng tiêu chuẩn nào;
- tính phân tích Cholesky bằng tay và bằng Go, và dùng nó để giải một hệ;
- chặn các trị riêng bằng thương Rayleigh, và chạy phương pháp Jacobi.

## Kiến thức cần có

Bạn cần các [[symmetric-matrix|ma trận đối xứng]] và ma trận [[transpose]] của Chương 3, đặc biệt là quy tắc $(A\mathbf{x}) \cdot \mathbf{y} = \mathbf{x} \cdot (A^{\mathsf T}\mathbf{y})$ của @eq:transpose-dot, cùng [[lu-factorization|phân tích LU]] và các [[pivot|phần tử trụ]] của phép khử. Từ Chương 7, bạn cần [[determinant]] và quy tắc tích của nó. Từ Chương 8, bạn cần trị riêng, vectơ riêng và đa thức đặc trưng, và từ Chương 10, bạn cần cơ sở trực chuẩn, ma trận trực giao và quá trình Gram-Schmidt. @sec:real-eigenvalues dùng các số phức $a + bi$ và liên hợp phức $a - bi$ của chúng, và tự nhắc lại những gì cần dùng. Từ tập sách đi kèm về chứng minh, chương này dùng phép chứng minh quy nạp.
