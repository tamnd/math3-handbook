---
title: Tích trong và tính trực giao
source: content/A1-linear-algebra/10-orthogonality/index.md
source_hash: "c55cfb62"
translator: agent
reviewed_by: ""
---

Một điểm $\mathbf{b}$ nằm phía trên một mặt phẳng $W$ đi qua gốc tọa độ. Điểm nào của mặt phẳng gần nó nhất? Từ $\mathbf{b}$ hạ một đường thẳng vuông góc với mặt phẳng. Chân $\mathbf{p}$ của đường vuông góc là điểm gần nhất, và sai số $\mathbf{e} = \mathbf{b} - \mathbf{p}$ trực giao với mọi vectơ của mặt phẳng. Với mặt phẳng của @fig:orthogonality-opening, sinh bởi $(1, 1, 0)$ và $(0, 1, 1)$, và với $\mathbf{b} = (2, 2, 3)$, chân đường vuông góc là $\mathbf{p} = (1, 3, 2)$ và sai số là $\mathbf{e} = (1, -1, 1)$. Một góc vuông biến câu hỏi “điểm nào gần nhất?” thành một hệ phương trình tuyến tính.

::: figure fig:orthogonality-opening {fig=a1-orthogonality-opening width=0.6}
Hình chiếu của $\mathbf{b} = (2, 2, 3)$ lên mặt phẳng $W$ sinh bởi $(1, 1, 0)$ và $(0, 1, 1)$. Chân đường vuông góc $\mathbf{p} = (1, 3, 2)$ là điểm của $W$ gần $\mathbf{b}$ nhất, và sai số $\mathbf{e} = (1, -1, 1)$ vuông góc với $W$.
:::

Chương 1 đo độ dài và góc trong $\mathbb{R}^n$ bằng tích vô hướng. Chương này lấy bốn quy tắc mà tích vô hướng thỏa mãn và dùng chúng làm định nghĩa của tích trong. Khi đó các định lý cũ vẫn đúng cho hàm số, cho đa thức và cho dữ liệu có trọng số. Nhờ tính trực giao, ta tách một không gian thành một không gian con và phần bù trực giao của nó, chiếu lên các không gian con, và tìm điểm gần nhất. Quá trình Gram-Schmidt biến một cơ sở bất kỳ thành một cơ sở trực chuẩn, và dưới dạng ma trận, nó là phân tích $A = QR$. Các ma trận vuông có các cột trực chuẩn giữ nguyên mọi độ dài. Chương kết thúc với các phép phản xạ Householder, cách máy tính tìm $A = QR$ mà không mất độ chính xác. Chương 11 dùng tất cả những điều này để khớp đường thẳng và đường cong với dữ liệu.

## Mục tiêu

Học xong chương này, bạn có thể:

- kiểm tra một phép nhân trên không gian vectơ có phải là tích trong hay không, và dùng nó để tính độ dài và góc, kể cả cho hàm số;
- tìm tọa độ trong một cơ sở trực chuẩn bằng các tích trong, không phải giải hệ nào;
- tìm phần bù trực giao của một không gian con, và giải thích vì sao không gian null và không gian hàng của một ma trận là phần bù trực giao của nhau;
- chiếu một vectơ lên một không gian con bằng hệ phương trình chuẩn hoặc bằng một cơ sở trực chuẩn, và chứng minh rằng hình chiếu là điểm gần nhất;
- thực hiện quá trình Gram-Schmidt và viết kết quả dưới dạng $A = QR$;
- nhận ra các ma trận trực giao, và dùng các tính chất: chúng giữ nguyên độ dài và $Q^{-1} = Q^{\mathsf T}$;
- dựng một phép phản xạ Householder khử một cột, và giải thích vì sao phân tích QR bằng Householder chính xác hơn Gram-Schmidt.

## Kiến thức cần có

Bạn cần [[dot-product|tích vô hướng]], [[vector-length|độ dài]], [[angle]] và các vectơ [[orthogonal]] của Chương 1, cùng bất đẳng thức Cauchy-Schwarz. Từ Chương 3, bạn cần ma trận [[transpose]], ma trận [[inverse-matrix|nghịch đảo]] và đẳng thức $(A\mathbf{x}) \cdot \mathbf{y} = \mathbf{x} \cdot (A^{\mathsf T}\mathbf{y})$. Từ Chương 4 và Chương 5, bạn cần các [[subspace|không gian con]], [[direct-sum|tổng trực tiếp]], [[basis|cơ sở]] và [[dimension]], cùng bốn không gian con của một ma trận, đặc biệt là [[row-space|không gian hàng]] và [[null-space|không gian null]]. @sec:householder dùng [[determinant]] của Chương 7 và chi phí của phép khử ở Chương 2. Từ tập sách đi kèm về chứng minh, chương này dùng phép chứng minh quy nạp.
