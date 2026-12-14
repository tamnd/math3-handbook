---
title: Trị riêng và vectơ riêng
source: content/A1-linear-algebra/08-eigenvalues/index.md
source_hash: "3a84dd2b"
translator: agent
reviewed_by: ""
---

Một ma trận đưa hầu hết mọi vectơ ra khỏi đường thẳng chứa nó. Ma trận $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ đưa $(1, 0)$ thành $(4, 2)$ và $(0, 1)$ thành $(1, 3)$, và cả hai ảnh đều chỉ theo phương mới. Nhưng nó đưa $(1, 1)$ thành $(5, 5)$ và $(1, -2)$ thành $(2, -4)$. Hai vectơ này nằm yên trên đường thẳng của chúng: vectơ thứ nhất bị kéo giãn 5 lần, vectơ thứ hai 2 lần. @fig:eigenvalues-opening vẽ toàn bộ mặt phẳng dưới tác động của $A$. Lưới ô vuông bị uốn thành một lưới các hình bình hành, và chỉ có hai đường thẳng qua $(1, 1)$ và $(1, -2)$ được biến thành chính chúng.

::: figure fig:eigenvalues-opening {fig=a1-eigenvalues-opening width=1}
Hai đường thẳng không quay. (a) Lưới ô vuông, đường thẳng qua $(1, 1)$ và đường thẳng qua $(1, -2)$, cùng các vectơ $\mathbf{v}_1 = (\tfrac12, \tfrac12)$, $\mathbf{v}_2 = (\tfrac12, -1)$ và $\mathbf{x} = (\tfrac12, 0)$. (b) Ảnh của lưới qua $A$. Vectơ $\mathbf{v}_1$ biến thành $5\mathbf{v}_1$ và $\mathbf{v}_2$ biến thành $2\mathbf{v}_2$, mỗi vectơ trên đường thẳng của nó, còn $\mathbf{x}$ biến thành $(2, 1)$ và rời khỏi đường thẳng của mình.
:::

Một vectơ như vậy là một vectơ riêng, và hệ số kéo giãn của nó là một trị riêng. Vì sao ta quan tâm đến vài phương đặc biệt? Vì mọi vectơ khác là tổ hợp của chúng, và trên chúng ma trận chỉ là phép nhân với một số. Viết $(1, 0) = \tfrac23 (1, 1) + \tfrac13 (1, -2)$. Khi đó $A^{10}$ đưa $(1, 0)$ thành $\tfrac23 \cdot 5^{10} (1, 1) + \tfrac13 \cdot 2^{10} (1, -2)$, không cần một tích ma trận nào. Đây là câu hỏi của chương: làm sao tìm các phương mà ma trận không làm quay, và chúng cho ta biết gì về các lũy thừa $A^k$? Các lũy thừa này mô tả một quá trình lặp lại một bước nhiều lần.

Ta tìm các trị riêng như là nghiệm của một đa thức, đa thức đặc trưng, được dựng từ định thức của Chương 7. Ta tìm các vectơ riêng như là các không gian null. Khi có đủ vectơ riêng để lập thành một cơ sở, ma trận trở thành ma trận đường chéo trong cơ sở đó, và các lũy thừa của nó dễ tính. Có những ma trận không có đủ vectơ riêng, và có những ma trận thực có trị riêng phức; ta sẽ gặp cả hai trường hợp. Cuối chương, ta dùng trị riêng để tìm công thức cho các số Fibonacci, và tính trị riêng lớn nhất của một ma trận lớn bằng phép nhân lặp. Chương 9 dùng tất cả những điều này cho xích Markov, đồ thị và phương trình vi phân.

## Mục tiêu

Học xong chương này, bạn có thể:

- xác định một vectơ có là vectơ riêng của một ma trận hay không, và tìm các vectơ riêng của phép chiếu, phép đối xứng, phép trượt và phép quay từ hình vẽ;
- tính đa thức đặc trưng và các trị riêng của một ma trận, và dùng vết và định thức để kiểm tra;
- tìm một cơ sở của mỗi không gian riêng, và chứng minh rằng các vectơ riêng ứng với các trị riêng phân biệt thì độc lập tuyến tính;
- xác định một ma trận có chéo hóa được hay không, viết $A = PDP^{-1}$, và tính $A^k$;
- tính dạng thực của một ma trận $2 \times 2$ có trị riêng phức, và đọc ra phép quay và hệ số co giãn của nó;
- giải một hệ thức truy hồi tuyến tính như hệ thức của các số Fibonacci, và tìm trị riêng lớn nhất của một ma trận bằng phương pháp lũy thừa.

## Kiến thức cần có

Bạn cần [[null-space|không gian null]] của Chương 4, cùng [[basis|cơ sở]] và [[dimension]] của Chương 5. Từ Chương 3, bạn cần [[inverse-matrix|ma trận nghịch đảo]] và tiêu chuẩn của @thm:invertible-elementary; từ Chương 7, bạn cần [[determinant]], với @thm:det-invertible ($A$ khả nghịch khi và chỉ khi $\det A \neq 0$) và khai triển theo [[cofactor|phần bù đại số]]. Chương 6 chỉ ra rằng các ma trận $A$ và $P^{-1}AP$ mô tả cùng một ánh xạ tuyến tính trong hai cơ sở; ta nhắc lại những gì cần dùng ở @sec:diagonalization. @sec:complex-eigenvalues dùng số phức và nhắc lại các quy tắc của chúng. Từ tập sách đi kèm về chứng minh, chương này dùng phép chứng minh quy nạp.
