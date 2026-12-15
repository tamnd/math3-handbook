---
title: Đa thức của toán tử
source: content/A2-advanced-linear-algebra/05-polynomials-of-operators/index.md
source_hash: "d262a65f"
translator: agent
reviewed_by: ""
---

Cho $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$. Các ma trận thực cỡ $2 \times 2$ tạo thành một không gian số chiều $4$, và $I$, $A$, $A^2$, $A^3$ là bốn điểm của không gian này. Chúng không độc lập. Một phép tính ngắn cho
$$ A^2 = \begin{bmatrix} 7 & 10 \\ 15 & 22 \end{bmatrix} = 5A + 2I, \qquad A^3 = \begin{bmatrix} 37 & 54 \\ 81 & 118 \end{bmatrix} = 27A + 10I. $$
Vậy $A^2$ và $A^3$ nằm trong mặt phẳng sinh bởi $I$ và $A$ (@fig:minp-opening), và mọi lũy thừa của $A$ cũng vậy. Đa thức $m(x) = x^2 - 5x - 2$ triệt tiêu $A$: $m(A) = A^2 - 5A - 2I = 0$. Các nghiệm $\tfrac{1}{2}(5 \pm \sqrt{33})$ của nó là các trị riêng của $A$. Từ $A(A - 5I) = 2I$ ta đọc ra ngay nghịch đảo $A^{-1} = \tfrac{1}{2}(A - 5I)$, không cần biến đổi hàng.

::: figure fig:minp-opening {fig=a2-minp-opening width=0.8}
Tọa độ của $I$, $A$, $A^2$ và $A^3$ trong mặt phẳng mà $I$ và $A$ sinh ra bên trong không gian bốn chiều của các ma trận cỡ $2 \times 2$. Các lũy thừa $A^2 = 5A + 2I$ và $A^3 = 27A + 10I$ không rời khỏi mặt phẳng này.
:::

Mọi ma trận vuông đều như vậy. Các lũy thừa của một toán tử $T$ trên một không gian số chiều $n$ nằm trong một không gian số chiều $n^2$, nên có một đa thức triệt tiêu $T$. Đa thức có bậc nhỏ nhất triệt tiêu $T$ là đa thức tối tiểu của nó. Nó chứa các trị riêng của $T$, nó cho biết $T$ có chéo hóa được hay không, và các nhân tử của nó tách $V$ thành các không gian con bất biến. Chương này trước hết chứng minh số học của đa thức trên một trường bất kỳ: phép chia có dư, thuật toán Euclid và sự phân tích duy nhất. Sau đó chương áp dụng số học này cho toán tử, và chứng minh định lý Cayley-Hamilton: đa thức đặc trưng triệt tiêu toán tử.

## Mục tiêu

Học xong chương này, bạn có thể:

- chia đa thức trên một trường bất kỳ, tính ước chung lớn nhất của chúng bằng thuật toán Euclid, và tìm các đa thức Bézout;
- xét xem một đa thức bậc nhỏ có bất khả quy trên $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$ hay $\mathbb{F}_p$ hay không;
- tính $p(A)$, và dùng sự kiện rằng các đa thức của $T$ giao hoán với nhau;
- tìm đa thức tối tiểu của một ma trận bằng tay, và bằng dãy Krylov;
- chứng minh và dùng định lý Cayley-Hamilton, để tính nghịch đảo và lũy thừa bậc cao của một ma trận;
- tách một không gian thành các không gian con bất biến theo các nhân tử của đa thức tối tiểu, với các phép chiếu là đa thức của $T$;
- xét xem một toán tử có chéo hóa được hay không nhờ đa thức tối tiểu;
- viết một toán tử thành tổng của một toán tử chéo hóa được và một toán tử lũy linh giao hoán với nhau.

## Kiến thức cần có

Từ các cuốn sách phổ thông ta dùng đa thức, bậc của đa thức, phép chia đa thức theo cột và ước chung lớn nhất của hai đa thức, trên tập số thực. Mục 5.1 chứng minh lại các sự kiện này trên một trường bất kỳ. Từ F1 ta dùng [[euclidean-algorithm|thuật toán Euclid]] và [[bezout-identity|đẳng thức Bézout]] cho số nguyên, vì các chứng minh cho đa thức có cùng dạng. Từ A1 ta dùng [[determinant|định thức]] và [[adjugate|ma trận phụ hợp]], [[eigenvalue|các trị riêng]] và [[eigenvector|các vectơ riêng]] của một ma trận, [[characteristic-polynomial|đa thức đặc trưng]], các ma trận [[diagonalizable|chéo hóa được]] và [[matrix-exponential|hàm mũ ma trận]]. Từ Chương 4 ta dùng [[direct-sum-family|tổng trực tiếp]] của nhiều không gian con, [[projection-operator|các phép chiếu]], [[invariant-subspace|các không gian con bất biến]] và dạng tam giác của một toán tử có đa thức đặc trưng tách thành các nhân tử bậc nhất.
