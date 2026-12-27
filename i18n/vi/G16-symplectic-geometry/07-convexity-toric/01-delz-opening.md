---
title: "Các đường chéo của ma trận"
source: content/G16-symplectic-geometry/07-convexity-toric/01-delz-opening.md
source_hash: "c534d899"
translator: agent
reviewed_by: ""
---

Lấy một ma trận Hermite $A$ cỡ $3 \times 3$ có các trị riêng $3$, $1$, $0$. Những vectơ nào có thể là đường chéo của nó? Vết cho $a_{11} + a_{22} + a_{33} = 4$, nên $a_{11}$ và $a_{22}$ xác định phần tử thứ ba. Mỗi phần tử nằm giữa trị riêng nhỏ nhất và trị riêng lớn nhất. Vậy $0 \le a_{11}, a_{22} \le 3$ và $1 \le a_{11} + a_{22} \le 4$, và các bất đẳng thức này mô tả lục giác của @fig:delz-hexagon. Chúng không cho ta biết những điểm nào của lục giác xuất hiện.

## Một thí nghiệm

Để có một $A$ ngẫu nhiên, hãy điền vào một ma trận cỡ $3 \times 3$ các số phức Gauss độc lập. Làm cho các cột của nó trực chuẩn bằng quá trình Gram-Schmidt, và gọi kết quả là $U$. Khi đó $A = U\operatorname{diag}(3, 1, 0)U^*$ có đường chéo
$$ a_{ii} = 3\lvert u_{i1}\rvert^2 + \lvert u_{i2}\rvert^2 . $$ {#eq:delz-diagonal-entry}
Mỗi điểm của đám mây trong @fig:delz-hexagon là một ma trận. Các điểm lấp đầy một lục giác có các đỉnh
$$ (3, 1), \quad (1, 3), \quad (0, 3), \quad (0, 1), \quad (1, 0), \quad (3, 0) . $$ {#eq:delz-hexagon-vertices}
Các điểm này là hai phần tử đầu của sáu hoán vị của $(3, 1, 0)$, nên chúng đến từ các ma trận chéo có phổ này. Lục giác có diện tích $\frac{13}{2}$. Không có lỗ thủng nào hiện ra.

::: example ex:delz-hexagon-point (Một ma trận)
Ma trận
$$ A = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 1 & 1 \\ 0 & 1 & 1 \end{pmatrix} $$ {#eq:delz-matrix}
có đa thức đặc trưng $x^3 - 4x^2 + 3x + 1$, với các nghiệm $2.802$, $1.445$ và $-0.247$. Sáu hoán vị của các số này cho một lục giác khác. Đường chéo $(2, 1, 1)$ cho một điểm bên trong, vì mỗi phần tử nằm thực sự ở giữa $-0.247$ và $2.802$.
:::

Đường chéo là một ánh xạ mômen. Theo @prop:momt-diagonal, nhóm $T^3$ các ma trận unita chéo tác động lên tập $\mathcal{O}_\lambda$ gồm các ma trận có phổ $\lambda$, và
$$ \mu(A) = \pi(a_{11}, a_{22}, a_{33}) . $$
Các điểm bất động là các ma trận chéo trong $\mathcal{O}_\lambda$. Vậy bức tranh nói rằng ảnh của $\mu$ là bao lồi của các giá trị tại các điểm bất động. Ta đã thấy điều tương tự với các mặt cầu và với $\mathbb{C}P^2$ trong @sec:momt-image.

## Hai câu hỏi

*Vì sao không có lỗ thủng?* Đám mây là ảnh của một đa tạp compact liên thông qua một ánh xạ trơn. Một ảnh như vậy có thể có các lỗ thủng và các chỗ lõm. Một mặt xuyến trong $\mathbb{R}^3$ nằm phẳng trên một mặt phẳng có bóng là một hình vành khăn.

*Vì sao các cạnh thẳng?* Các bất đẳng thức chỉ nói rằng ảnh nằm bên trong lục giác. Biên của một cái bóng thường cong, như với một mặt cầu.

Cả hai câu hỏi có một câu trả lời địa phương và một câu trả lời toàn cục. Ở gần một điểm $x$, một tác động của xuyến có một dạng chuẩn, trong đó ánh xạ mômen là tuyến tính theo các bình phương $\lvert z_j\rvert^2$. Vậy ảnh của một lân cận nhỏ của $x$ là một mảnh của một nón lồi, với các mặt bên phẳng (@sec:delz-normal-form). Còn lại việc ghép các mảnh với nhau. Để làm điều này, ta đo các độ dài trong ảnh và chứng tỏ rằng một đường ngắn nhất là một đoạn thẳng (@sec:delz-local-global). Kết quả là định lý lồi của @sec:delz-convexity, và thí nghiệm là một trường hợp của nó (@sec:delz-schur-horn).

## Đa diện biết những đa tạp nào?

Quỹ đạo $\mathcal{O}_\lambda$ với $\lambda = (3, 1, 0)$ có số chiều $6$. Các ma trận vô hướng tác động như ánh xạ đồng nhất, nên một xuyến có số chiều $2$ tác động trung thành. Thớ phía trên một điểm trong của lục giác có số chiều $4$, nhưng một quỹ đạo có số chiều không quá $2$. Vậy thớ chứa nhiều hơn những gì lục giác có thể cho biết.

Tình hình tốt hơn nếu một xuyến có số chiều $n$ tác động trung thành lên một đa tạp có số chiều $2n$. Đây là số chiều lớn nhất có thể có theo @thm:momt-torus-dimension. Khi đó mỗi thớ của ánh xạ mômen là một quỹ đạo, và đa diện xác định đa tạp cùng với dạng và tác động của nó. Một lục giác khác sẽ xuất hiện trong @sec:delz-reading. Nó thuộc về một đa tạp có số chiều $4$, là mặt phẳng xạ ảnh được nổ tại ba điểm.

Trong nửa sau của chương, ta tìm các đa diện xuất hiện (@sec:delz-construction), chứng minh rằng chúng xác định đa tạp (@sec:delz-uniqueness), và đọc các thể tích, các số Betti và các diện tích từ chúng (@sec:delz-reading).

::: check chk:delz-opening
1. Cạnh nào của lục giác ứng với $a_{33} = 0$, và cạnh nào ứng với $a_{33} = 3$?
2. Cho $A$ là ma trận Hermite có các trị riêng $1$, $1$, $0$. Sáu hoán vị cho tam giác nào?
3. Vì sao quỹ đạo $\mathcal{O}_\lambda$ không thể có một tác động trung thành của một xuyến có số chiều $4$ với một ánh xạ mômen?
:::
