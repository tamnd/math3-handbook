---
title: "Hai hướng"
source: content/C6-signal-processing/07-wavelets/09-wvlt-image.md
source_hash: "fec22cea"
translator: agent
reviewed_by: ""
---

Một ảnh là một hàm của hai biến. Ta biến đổi nó theo hướng $x$ rồi theo hướng $y$. Với một bước, ta được bốn phần tư: trung bình theo cả hai hướng, chi tiết theo một trong hai hướng, và chi tiết theo cả hai. Nói bằng các hàm:

::: proposition prop:wvlt-two-dimensions (Sóng con trong mặt phẳng) {lean="none: the wavelets in the plane need a multiresolution analysis on L^2 of the line and tensor products of Hilbert bases of L^2, which Mathlib does not have"}
Cho $\varphi$ và $\psi$ là hàm tỉ lệ và sóng con của một giải tích đa phân giải. Các hàm
$$ \varphi_{j, k}(x) \, \psi_{j, l}(y) , \qquad \psi_{j, k}(x) \, \varphi_{j, l}(y) , \qquad \psi_{j, k}(x) \, \psi_{j, l}(y) , \qquad j, k, l \in \mathbb{Z} , $$ {#eq:wvlt-plane}
là một cơ sở trực chuẩn của $L^2(\mathbb{R}^2)$.
:::

Các tích $\varphi_{j, k}(x) \varphi_{j, l}(y)$ sinh ra một không gian lớn dần theo $j$. Bước từ $j$ đến $j + 1$ thêm vào ba loại chi tiết, vì $(V_j \oplus W_j) \otimes (V_j \oplus W_j)$ có ba phần ngoài $V_j \otimes V_j$. Chứng minh là nội dung của @exr:wvlt-two-dimensions.

Ba loại này thấy những thứ khác nhau. Tích $\varphi(x) \psi(y)$ là một trung bình dọc theo $x$ và một hiệu dọc theo $y$, nên nó phản ứng với các cạnh nằm ngang. Tích $\psi(x) \varphi(y)$ phản ứng với các cạnh thẳng đứng, và $\psi(x) \psi(y)$ với các góc và các cạnh xiên.

::: example ex:wvlt-small-image (Một ảnh nhỏ)
Lấy các bộ lọc Haar và ảnh có bốn hàng và bốn cột
$$ \begin{pmatrix} 2 & 2 & 2 & 6 \\ 2 & 2 & 2 & 6 \\ 2 & 2 & 2 & 6 \\ 8 & 8 & 8 & 8 \end{pmatrix} . $$
Một khối $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ gồm bốn điểm ảnh cho trung bình $\frac12 (a + b + c + d)$ và các chi tiết $\frac12 (a + b - c - d)$ dọc theo $y$, $\frac12 (a - b + c - d)$ dọc theo $x$, và $\frac12 (a - b - c + d)$ dọc theo cả hai. Với bốn khối, các kết quả là
$$ \begin{pmatrix} 4 & 8 \\ 10 & 12 \end{pmatrix} , \qquad \begin{pmatrix} 0 & 0 \\ -6 & -4 \end{pmatrix} , \qquad \begin{pmatrix} 0 & -4 \\ 0 & -2 \end{pmatrix} , \qquad \begin{pmatrix} 0 & 0 \\ 0 & -2 \end{pmatrix} . $$
Bảng thứ hai cho thấy cạnh phía trên hàng cuối, và bảng thứ ba cho thấy cạnh phía trước cột cuối. Năng lượng của ảnh là $400$, và bốn bảng giữ $324$, $52$, $20$ và $4$ của nó.
:::

Một bước trên một ảnh có $N$ điểm ảnh tốn ít hơn $2LN$ phép tính cho các hàng và cũng chừng ấy cho các cột. Bước tiếp theo có $\frac N4$ điểm ảnh. Vậy cả phép biến đổi cần ít hơn $4LN (1 + \frac14 + \dots) = \frac{16}{3} LN$ phép tính.

Trong @fig:wvlt-image, hầu hết các chi tiết gần bằng $0$. Nếu ta giữ các hệ số lớn nhất và đặt các hệ số khác bằng $0$ thì các cạnh vẫn sắc nét và các phần trơn vẫn trơn. Chương 8 so sánh cách này với biến đổi côsin trong việc nén ảnh, và Chương 9 hỏi một tổng ngắn như vậy có thể tốt đến đâu. Cũng có một giới hạn. Một cạnh cong có độ dài $1$ gặp khoảng $2^j$ hình vuông của tỉ lệ $j$, nên một cạnh trong mặt phẳng tốn nhiều hệ số hơn hẳn một bước nhảy trên đường thẳng.

::: figure fig:wvlt-image {fig=c6-wvlt-image width=0.95}
Một ảnh thử có $128 \times 128$ điểm ảnh (bên trái) và biến đổi của nó qua hai tỉ lệ với bộ lọc bốn hệ số (bên phải). Hình vuông nhỏ ở góc trên bên trái chứa các trung bình. Trong các phần khác, màu sẫm nghĩa là một chi tiết lớn. Các chi tiết chỉ lớn tại các cạnh.
:::

::: check chk:wvlt-image
1. Một ảnh là hằng dọc theo $x$. Những loại chi tiết nào trong ba loại bằng $0$?
2. Trong biến đổi của một ảnh có $N$ điểm ảnh, bao nhiêu số là trung bình sau ba bước?
:::
