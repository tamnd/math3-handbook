---
title: Một ma trận tăng trưởng
source: content/C3-numerical-linear-algebra/03-lu-cholesky/01-luc-opening.md
source_hash: "744d3091"
translator: agent
reviewed_by: ""
---

C1 đã gặp ma trận $W_n$ có 1 trên đường chéo và ở cột cuối, $-1$ dưới đường chéo và 0 ở những chỗ khác. Với $n = 4$,
$$ W_4 = \begin{pmatrix} 1 & 0 & 0 & 1 \\ -1 & 1 & 0 & 1 \\ -1 & -1 & 1 & 1 \\ -1 & -1 & -1 & 1 \end{pmatrix} . $$
Ta gọi nó là ma trận Wilkinson, theo tên tác giả đã dùng nó để chứng tỏ rằng cận $2^{n - 1}$ của @prop:dls-growth-bound là chặt [@wilkinson1961]. Ma trận này có điều kiện tốt, nên thất bại của nó là lỗi của thuật toán, và ta có thể thấy thất bại ấy từng chữ số một.

## Các nhân tử

::: theorem thm:luc-wilkinson-matrix (Ma trận Wilkinson) {lean="none: the statement is about the run of elimination with partial pivoting on a matrix of every order, and Mathlib has no Gaussian elimination with pivoting"}
Phép khử với chọn trụ một phần trên $W_n$ không đổi chỗ hàng nào. Nó cho $W_n = LU$, trong đó $L$ có 1 trên đường chéo và $-1$ bên dưới, còn $U$ là ma trận đơn vị trừ cột cuối, cột này là $(1, 2, 4, \dots, 2^{n - 1})^{\mathsf T}$. Vậy hệ số tăng trưởng là $\rho_n = 2^{n - 1}$. Nghịch đảo $V = W_n^{-1}$ có các phần tử
$$ v_{ii} = \tfrac{1}{2} , \quad v_{ij} = -2^{i - j - 1} \ (i < j < n) , \quad v_{in} = -2^{i - n} \ (i < n) , \quad v_{nj} = 2^{-j} \ (j < n) , \quad v_{nn} = 2^{1 - n} , $$
và 0 ở những chỗ khác. Do đó $\lVert W_n \rVert_\infty = n$, $\lVert W_n^{-1} \rVert_\infty = 1$ và $\kappa_\infty(W_n) = n$.
:::

::: proof
Giả sử sau $k - 1$ bước, khối đang xử lý, gồm các hàng và cột từ $k$ tới $n$, có 1 trên đường chéo, $-1$ bên dưới, và 0 bên trên trừ ở cột cuối. Giả sử thêm rằng mọi hàng của cột cuối của nó chứa $2^{k - 1}$. Điều này đúng với $k = 1$. Mọi ứng viên cho phần tử trụ trong cột $k$ đều là $\pm 1$, và chọn trụ một phần lấy ứng viên đầu tiên, phần tử đường chéo. Các hệ số nhân là $-1$, nên bước $k$ cộng hàng $k$ vào mỗi hàng bên dưới nó. Hàng $k$ có 1 ở cột $k$, 0 ở giữa, và $2^{k - 1}$ ở cột cuối. Vậy các phần tử dưới đường chéo trong cột $k$ trở thành 0, phần còn lại của khối giữ nguyên dạng của nó, và cột cuối bên dưới hàng $k$ trở thành $2^{k - 1} + 2^{k - 1} = 2^{k}$. Điều này chứng minh giả thiết cho $k + 1$, và nó cho $L$ và $U$. Phần tử lớn nhất của mọi ma trận là $u_{nn} = 2^{n - 1}$, và phần tử lớn nhất của $W_n$ là 1.

Với nghịch đảo, ta dùng $V = U^{-1} L^{-1}$. Giải $L z = e_j$ cho $z_j = 1$ và $z_i = z_j + \dots + z_{i - 1}$ với $i > j$, nên $z_{j + m} = 2^{m - 1}$: nghịch đảo của $L$ có 1 trên đường chéo và $2^{i - j - 1}$ bên dưới. Giải $U x = y$ cho $x_n = 2^{1 - n} y_n$ và $x_i = y_i - 2^{i - 1} x_n$, nên $U^{-1}$ là ma trận đơn vị trừ cột cuối, cột này có $-2^{i - n}$ ở hàng $i < n$ và $2^{1 - n}$ ở hàng $n$. Do đó hàng $i < n$ của $V$ là hàng $i$ của $L^{-1}$ trừ $2^{i - n}$ lần hàng $n$ của $L^{-1}$. Ở cột $j < i$, giá trị này là $2^{i - j - 1} - 2^{i - n} \cdot 2^{n - j - 1} = 0$, ở cột $i$ nó là $1 - \frac{1}{2}$, ở một cột $i < j < n$ nó là $-2^{i - n} \cdot 2^{n - j - 1}$, và ở cột $n$ nó là $-2^{i - n}$. Hàng $n$ của $V$ là $2^{1 - n}$ lần hàng $n$ của $L^{-1}$, điều này cho $v_{nj} = 2^{1 - n} \cdot 2^{n - j - 1} = 2^{-j}$ và $v_{nn} = 2^{1 - n}$.

Các chuẩn suy ra từ các tổng hàng. Hàng $i < n$ của $W_n$ có $i + 1$ phần tử có độ lớn 1, và hàng cuối có $n$, nên $\lVert W_n \rVert_\infty = n$. Hàng $i < n$ của $V$ có tổng các độ lớn $\frac{1}{2} + (2^{-2} + \dots + 2^{i - n}) + 2^{i - n} = \frac{1}{2} + (\frac{1}{2} - 2^{i - n}) + 2^{i - n} = 1$, và hàng cuối có $(\frac{1}{2} + \dots + 2^{1 - n}) + 2^{1 - n} = 1$.
:::

Định lý này chứa toàn bộ câu chuyện của chương trong một ma trận. Bài toán $W_n x = b$ có điều kiện tốt với mọi $n$: một thay đổi tương đối $\varepsilon$ trong dữ liệu làm nghiệm thay đổi nhiều nhất khoảng $n \varepsilon$. Thế nhưng chọn trụ một phần dựng nên số $2^{n - 1}$ trong $U$. Theo @thm:dls-wilkinson, nghiệm tính được giải $(W_n + \Delta A) \hat{x} = b$ với $\lvert \Delta A \rvert \le \gamma_{3n} \lvert L \rvert \lvert U \rvert$, và cột cuối của $\lvert L \rvert \lvert U \rvert$ có các phần tử $2^{i} - 1$, lên tới $2^{n} - 1$. Với $n = 60$, cận đó khoảng $2^{60} \cdot 180 u \approx 2 \cdot 10^{4}$, so với các phần tử có độ lớn 1. Nó không hứa hẹn gì cả.

## Sáu phần tử sai

Cận này là trường hợp xấu nhất, nhưng ở đây nó đạt được. Lấy $n = 60$ và nghiệm $x = (1, \dots, 1)^{\mathsf T}$, sao cho $b = W_{60} x$ có các phần tử $b_i = 3 - i$ với $i < 60$ và $b_{60} = -58$. Tất cả đều là các số nguyên nhỏ. Phép kiểm thử `TestWilkinsonSolve` của gói `lu` phân tích $W_{60}$ với chọn trụ một phần trong độ chính xác kép rồi giải.

Phép thế xuôi với $L$ cộng các phần tử trước đó, $y_i = b_i + y_1 + \dots + y_{i - 1}$. Trong số học chính xác, $y = Ux$, nên $y_i = 1 + 2^{i - 1}$ với $i < n$ và $y_n = 2^{n - 1}$. Trong độ chính xác kép, số nguyên $1 + 2^{i - 1}$ là một số dấu phẩy động chỉ khi $i - 1 \le 52$. Với $i = 54$, tổng $1 + 2^{53}$ nằm chính giữa $2^{53}$ và $2^{53} + 2$ và được làm tròn về số lân cận chẵn $2^{53}$, và với $i$ lớn hơn thì số 1 mất hẳn. Phép thế ngược khi đó tính $\hat{x}_{60} = 1$ và
$$ \hat{x}_i = \operatorname{fl}\bigl(\hat{y}_i - 2^{i - 1} \hat{x}_{60}\bigr) = 2^{i - 1} - 2^{i - 1} = 0 \qquad (54 \le i \le 59) . $$
@fig:luc-wilkinson-solve cho thấy nghiệm tính được. 53 phần tử đầu tiên đúng bằng 1, sáu phần tử $\hat{x}_{54}, \dots, \hat{x}_{59}$ bằng 0, và phần tử cuối lại bằng 1.

::: figure fig:luc-wilkinson-solve {fig=c3-luc-wilkinson-solve width=0.95}
Nghiệm tính được $\hat{x}$ của $W_n x = b$ với $x = (1, \dots, 1)$ bằng chọn trụ một phần trong độ chính xác kép, từng phần tử một. Với $n = 50$ (các vòng tròn xám), mọi phần tử đều bằng 1. Với $n = 60$ (các chấm màu nhấn), các phần tử 54 tới 59 bằng 0. Chọn trụ toàn phần cho 1 ở mọi phần tử với cả hai cấp.
:::

Cùng phép kiểm thử đó phân tích $W_{60}$ với chọn trụ toàn phần và được mọi phần tử đúng tới bit cuối. Chọn trụ toàn phần đưa cột cuối vào phép tìm, và @fig:luc-growth-wilkinson cho thấy sự tăng trưởng của nó trên $W_n$ là 2 với mọi $n$.

## Vì sao thực tế bỏ qua ví dụ này

Ví dụ này không phải một mẹo của vế phải. Với nghiệm có các phần tử $x_i = \sin i$, sai số tương đối của nghiệm tính được theo chuẩn $\infty$ là $10^{-11}$ với $n = 20$, $1.1 \cdot 10^{-5}$ với $n = 40$, $5.2 \cdot 10^{-3}$ với $n = 50$ và 1 với $n = 60$. Nó tăng đại khái như $2^n u$. Vậy vì sao mọi thư viện vẫn dùng chọn trụ một phần? Các ma trận có sự tăng trưởng lớn rất hiếm (@fig:dls-growth, @sec:luc-pivoting). Và chọn trụ toàn phần tìm trong toàn bộ khối còn lại ở mọi bước, khoảng $n^{3}/3$ phép so sánh, bằng một nửa chi phí của phần số học.

::: check chk:luc-opening
1. Viết ra $L$ và $U$ cho $W_3$, và kiểm tra rằng $LU = W_3$.
2. Những số nguyên nào trong các số $2^{52} + 1$, $2^{53} + 1$ và $2^{53} + 2$ là số của độ chính xác kép?
3. Tính $W_4^{-1}$ từ công thức của @thm:luc-wilkinson-matrix, và kiểm tra rằng tổng các độ lớn của mỗi hàng của nó bằng 1.
:::
