---
title: Môđun trên F[x] và dạng chính tắc hữu tỉ
source: content/A2-advanced-linear-algebra/07-rational-form/index.md
source_hash: "67c2b12e"
translator: agent
reviewed_by: ""
---

Dạng Jordan của Chương 6 cần các nghiệm của đa thức đặc trưng. Trên $\mathbb{Q}$ hay $\mathbb{R}$ các nghiệm có thể không tồn tại, và trên $\mathbb{C}$ ta không tính chúng chính xác được. Hãy lấy hai ma trận thực cỡ $4 \times 4$
$$ A = \begin{bmatrix} 0 & -1 & 0 & 0 \\ 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & -1 \\ 0 & 0 & 1 & 0 \end{bmatrix}, \qquad B = \begin{bmatrix} 0 & 0 & 0 & -1 \\ 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & -2 \\ 0 & 0 & 1 & 0 \end{bmatrix}. $$
Cả hai đều có $\chi = (x^2 + 1)^2$ và không có trị riêng thực. Nhưng $A^2 = -I$, nên $m_A = x^2 + 1$, trong khi $m_B = (x^2 + 1)^2$. Vậy $A$ và $B$ không đồng dạng. Mỗi ma trận là chéo khối với các ma trận đồng hành trên đường chéo, và các đa thức của các khối chia hết nhau (@fig:rcf-opening).

::: figure fig:rcf-opening {fig=a2-rcf-opening width=1.0}
Dạng chính tắc hữu tỉ của $A$ và $B$. Bên phải mỗi khối là đa thức mà khối đó là ma trận đồng hành của nó. Với $A$ hai khối có đa thức $x^2 + 1$, và đa thức thứ nhất chia hết đa thức thứ hai. Với $B$ có một khối, ứng với $(x^2 + 1)^2 = x^4 + 2x^2 + 1$.
:::

Chương này chứng minh rằng mọi ma trận vuông trên một trường $F$ đồng dạng với đúng một ma trận có hình dạng này: $C(d_1) \oplus \dots \oplus C(d_s)$, với các đa thức chuẩn hóa $d_1 \mid d_2 \mid \dots \mid d_s$. Đó là dạng chính tắc hữu tỉ. Các đa thức $d_i$ là các nhân tử bất biến của $A$. Chúng có được từ ma trận $xI - A$ bằng các phép biến đổi hàng và cột trên $F[x]$, không cần nghiệm và không cần tìm cơ sở. Vậy phép kiểm tra đồng dạng chạy được trên mọi trường, và chính xác trên $\mathbb{Q}$.

Công cụ là một sự thay đổi góc nhìn. Một toán tử $T$ trên $V$ cho mỗi đa thức tác động lên $V$, nên $V$ trở thành một môđun trên vành $F[x]$. Các không gian con bất biến trở thành các môđun con, và các toán tử đồng dạng cho các môđun đẳng cấu. Cấu trúc của môđun là cấu trúc của $T$. Ở cuối chương, phân tích các $d_i$ thành các đa thức bất khả quy lại cho dạng Jordan, theo một con đường thứ hai.

## Mục tiêu

Học xong chương này, bạn có thể:

- xem một toán tử $T$ trên $V$ như một môđun trên $F[x]$, và chuyển đổi qua lại giữa hai ngôn ngữ;
- tìm các không gian con cyclic, và viết ma trận đồng hành của một đa thức chuẩn hóa;
- đưa một ma trận trên $F[x]$ về dạng Smith của nó, và tìm dạng đó từ các ước chung lớn nhất của các định thức con;
- tìm các nhân tử bất biến và dạng chính tắc hữu tỉ của một ma trận vuông;
- xét xem hai ma trận có đồng dạng hay không trên một trường bất kỳ, bằng số học chính xác;
- đi từ các nhân tử bất biến tới các ước sơ cấp và ngược lại, và có được dạng Jordan từ chúng;
- chứng tỏ rằng hai ma trận thực đồng dạng trên $\mathbb{C}$ thì đồng dạng trên $\mathbb{R}$.

## Kiến thức cần có

Từ A1 ta dùng [[similar-matrices|các ma trận đồng dạng]], [[row-operation|các phép biến đổi hàng]], [[elementary-matrix|các ma trận sơ cấp]] và [[determinant|định thức]]. Từ Chương 4 ta dùng [[invariant-subspace|các không gian con bất biến]], [[direct-sum-family|tổng trực tiếp]] và không gian con bất biến nhỏ nhất chứa một vectơ. Từ Chương 5 ta dùng [[minimal-polynomial|đa thức tối tiểu]], đa thức tối tiểu $m_{T,v}$ của một vectơ, ước chung lớn nhất và sự phân tích duy nhất của đa thức, và [[characteristic-polynomial|đa thức đặc trưng]]. Từ Chương 6 ta dùng [[jordan-form|dạng Jordan]].
