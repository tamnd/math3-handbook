---
title: Sắp xếp LU
source: content/C3-numerical-linear-algebra/03-lu-cholesky/02-luc-lu.md
source_hash: "b88604a6"
translator: agent
reviewed_by: ""
---

A1 đã định nghĩa phân tích LU (@def:lu-factorization), chứng minh rằng phép khử không đổi chỗ hàng tạo ra nó (@thm:lu) và viết nó thành @alg:lu. Phép khử trên một ma trận $n \times n$ tốn khoảng $\frac{2}{3} n^{3}$ flop (@prop:elimination-count). Mục này giữ nguyên phần số học và thay đổi thứ tự thực hiện nó. Thứ tự không làm thay đổi kết quả, kể cả trong dấu phẩy động khi không dùng phép nhân cộng hợp nhất, nhưng nó làm thay đổi tốc độ.

## Dạng tích ngoài

Tách hàng đầu và cột đầu của $A$, với $a_{11} \ne 0$:
$$ A = \begin{pmatrix} a_{11} & w^{\mathsf T} \\ v & A_{22} \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ v / a_{11} & I \end{pmatrix} \begin{pmatrix} a_{11} & w^{\mathsf T} \\ 0 & A_{22} - v w^{\mathsf T} / a_{11} \end{pmatrix} . $$ {#eq:luc-outer}
Nhân ra sẽ kiểm tra được khối $(2, 2)$. Cột đầu của $L$ là $(1, v/a_{11})$, hàng đầu của $U$ là $(a_{11}, w^{\mathsf T})$, và phần còn lại của phép phân tích là phép phân tích của ma trận $A_{22} - v w^{\mathsf T}/a_{11}$ cấp $n - 1$. Ma trận này là phần bù Schur của $a_{11}$, chủ đề của @sec:luc-schur. Mỗi bước trừ một tích ngoài, một ma trận hạng một, khỏi khối đang xử lý.

Hàm `Factor` của gói `lu` chạy bước này cho mọi chiến lược chọn trụ và giữ lại phần tử lớn nhất cho hệ số tăng trưởng.

## Ba thứ tự của các vòng lặp

Phần tử $u_{ij}$ với $i \le j$ là $a_{ij} - \sum_{k < i} l_{ik} u_{kj}$, và phần tử $l_{ij}$ với $i > j$ là $(a_{ij} - \sum_{k < j} l_{ik} u_{kj})/u_{jj}$. Phép khử là một vòng lặp ba tầng theo $i$, $j$ và $k$, và nó có thể chạy theo bất kỳ thứ tự nào tính mỗi $l_{ik}$ và $u_{kj}$ trước khi dùng chúng. Ba thứ tự có tên riêng.

- Thứ tự $kij$ là dạng tích ngoài ở trên. Nó nhìn sang phải: ở bước $k$ nó cập nhật toàn bộ khối bên phải cột $k$.
- Thứ tự $jki$ nhìn sang trái. Nó tính cột $j$ của $L$ và $U$ từ các cột bên trái nó, và nó không chạm vào cột nào bên phải $j$. Nó hợp với một ma trận được lưu theo cột.
- Thứ tự $ijk$ tính mỗi phần tử bằng một tích trong. Đó là dạng của Doolittle và Crout, và nó hợp với một máy tính có bộ tích lũy nhanh cho các tích trong.

Trong cả ba thứ tự, mỗi phần tử nhận các phép trừ $- l_{ik} u_{kj}$ theo thứ tự $k = 1, 2, \dots$, từng phép một. Vậy khi không có phép nhân cộng hợp nhất, ba thứ tự thực hiện cùng các phép toán dấu phẩy động trên cùng các số, và chúng cho cùng các nhân tử tới từng bit. Chúng khác nhau ở cách di chuyển dữ liệu, và đây là chủ đề của phần còn lại của mục.

## Các khối

Một bộ xử lý hiện đại làm số học nhanh hơn nhiều so với việc nó di chuyển dữ liệu từ bộ nhớ chính, và nó giữ dữ liệu mới dùng trong các bộ nhớ đệm, những bộ nhớ nhỏ và nhanh ở gần lõi. Một thuật toán nhanh khi nó làm nhiều flop trên mỗi số mà nó đưa vào một bộ nhớ đệm.

::: definition def:luc-blocked (Thuật toán khối) {lean="none: một định nghĩa về cách sắp xếp phép tính cho bộ nhớ, không có nội dung toán học để phát biểu"}
Một **thuật toán khối** làm việc trên các khối gồm $b$ hàng hoặc cột mỗi lần, với $1 < b \ll n$, sao cho phần lớn các flop của nó là các tích ma trận của các khối. Số $b$ là cỡ khối.
:::

LU khối nhìn sang phải tách $A$ thành một cột khối có độ rộng $b$ và phần còn lại:
$$ A = \begin{pmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{pmatrix} = \begin{pmatrix} L_{11} & 0 \\ L_{21} & I \end{pmatrix} \begin{pmatrix} U_{11} & U_{12} \\ 0 & A_{22} - L_{21} U_{12} \end{pmatrix} , $$ {#eq:luc-blocked}
trong đó $A_{11}$ có cỡ $b \times b$. Thuật toán có ba phần.

1. Phân tích dải cột $\begin{pmatrix} A_{11} \\ A_{21} \end{pmatrix} = \begin{pmatrix} L_{11} \\ L_{21} \end{pmatrix} U_{11}$ bằng các vòng lặp không chia khối, với chọn trụ một phần bên trong dải cột. Áp dụng các phép đổi chỗ hàng cho toàn bộ các hàng.
2. Giải $L_{11} U_{12} = A_{12}$ để có hàng khối $U_{12}$, bằng phép thế xuôi với $b$ hàng và $n - b$ vế phải.
3. Cập nhật khối phía sau, $A_{22} \leftarrow A_{22} - L_{21} U_{12}$, bằng một tích ma trận, và phân tích nó theo cùng cách.

@fig:luc-blocked cho thấy một bước, và hàm `Blocked` chạy ba phần này.

::: figure fig:luc-blocked {fig=c3-luc-blocked width=0.9}
Một bước của LU khối nhìn sang phải với cỡ khối $b$. Dải cột (màu nhấn) được phân tích bằng các vòng lặp không chia khối. Hàng khối $U_{12}$ (màu nhạt) đến từ một phép giải tam giác với $L_{11}$. Khối phía sau $A_{22}$ (màu xám) nhận phép cập nhật $-L_{21} U_{12}$, một tích ma trận với chiều trong $b$. Hàng khối và cột khối đầu tiên (màu trắng) là cuối cùng.
:::

Dạng khối thay đổi thời điểm mỗi phép trừ xảy ra, chứ không thay đổi những phép trừ nào xảy ra hay thứ tự chúng đến một phần tử. Phép kiểm thử `TestBlocked` phân tích một ma trận ngẫu nhiên cấp 200 với $b = 1, 8, 32, 64$ và $200$, và các nhân tử khớp với các nhân tử của `Factor` tới bit cuối (@exr:luc-blocked-order).

## BLAS

::: definition def:luc-blas (BLAS) {lean="none: một định nghĩa về một giao diện phần mềm, không có nội dung toán học để phát biểu"}
**BLAS**, Basic Linear Algebra Subprograms (các chương trình con đại số tuyến tính cơ bản), là một tập chuẩn các phép toán trên vectơ và ma trận, chia thành ba cấp. Cấp 1 gồm các phép toán trên vectơ, như $y \leftarrow \alpha x + y$ và $x^{\mathsf T} y$. Cấp 2 gồm các phép toán của một ma trận với các vectơ, như $y \leftarrow A x + y$, phép cập nhật $A \leftarrow A + x y^{\mathsf T}$ và phép giải $T x = b$ với một $T$ tam giác. Cấp 3 gồm các phép toán của ma trận với ma trận, như $C \leftarrow A B + C$ và phép giải $T X = B$.
:::

Dạng tích ngoài không chia khối tiêu các flop của nó ở cấp 2, trong phép cập nhật hạng một. LU khối tiêu chúng ở cấp 3. Mệnh đề sau đo sự khác nhau này.

::: proposition prop:luc-blas-ratio (Số flop trên mỗi số được di chuyển)
Với các vectơ độ dài $n$ và các ma trận cấp $n$, đếm các số mà một phép toán đọc hoặc ghi, mỗi số một lần. Khi đó $y \leftarrow \alpha x + y$ làm $2n$ flop trên $3n$ số, $y \leftarrow A x + y$ làm $2n^{2}$ flop trên $n^{2} + 3n$ số, và $C \leftarrow A B + C$ làm $2n^{3}$ flop trên $4n^{2}$ số. Vậy các tỉ số giữa flop và số được di chuyển là $\frac{2}{3}$, nhỏ hơn 2, và $\frac{n}{2}$.
:::

::: proof
Phép cập nhật $\alpha x + y$ làm một phép nhân và một phép cộng cho mỗi phần tử, đọc $x$ và $y$ và ghi $y$. Tích $A x + y$ làm một phép nhân và một phép cộng cho mỗi phần tử của $A$; nó đọc $A$, $x$ và $y$ và ghi $y$, tức là $n^{2} + 3n$ số, và $2n^{2}/(n^{2} + 3n) < 2$. Tích $A B + C$ làm $n$ phép nhân và $n$ phép cộng cho mỗi phần tử trong $n^{2}$ phần tử của $C$; nó đọc $A$, $B$ và $C$ và ghi $C$.
:::

::: lean prop:luc-blas-ratio
:::

Chỉ cấp 3 có một tỉ số tăng theo $n$. Nếu $A$, $B$ và $C$ là các khối cấp $b$ cùng vừa trong một bộ nhớ đệm, tích này làm $b/2$ flop cho mỗi số được đưa từ bộ nhớ vào. Với $b$ cỡ hàng chục hay hàng trăm, bộ xử lý chạy gần tốc độ tối đa của nó.

Bao nhiêu phần của LU khối là cấp 3? Các dải cột và các phép giải tam giác của các khối đường chéo, mỗi loại làm khoảng $\frac{1}{2} n^{2} b$ flop trên toàn bộ phép phân tích, và dải cột là cấp 2. Phần còn lại, tức là tất cả trừ $O(n^{2} b)$ trong số $\frac{2}{3} n^{3}$ flop, là phép cập nhật các khối phía sau. Vậy phần nằm ngoài cấp 3 là khoảng $3b/(4n)$, dưới 5 phần trăm với $n = 1000$ và $b = 64$ (@exr:luc-blocked-cost). BLAS cấp 3 được định nghĩa năm 1990 cho mục đích này [@dongarra1990], và LAPACK xây dựng LU, Cholesky và QR của nó trên chúng.

::: check chk:luc-lu
1. Làm một bước của dạng tích ngoài @eq:luc-outer trên ma trận có các hàng $(2, 1, 1)$, $(4, 3, 3)$ và $(8, 7, 9)$. Khối đang xử lý cấp 2 là gì?
2. Đếm số flop của phép cập nhật $A \leftarrow A - x y^{\mathsf T}$ cho một ma trận $n \times n$, và các số mà nó di chuyển. Nó thuộc cấp nào của BLAS?
3. Giải $T X = B$ với $T$ tam giác cấp $n$ và $B$ cỡ $n \times n$ tốn $n^{3}$ flop. Nó thuộc cấp nào, và tỉ số giữa flop và số được di chuyển của nó là bao nhiêu?
:::
