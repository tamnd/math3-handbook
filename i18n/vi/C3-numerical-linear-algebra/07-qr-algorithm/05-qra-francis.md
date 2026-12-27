---
title: Dịch chuyển kép Francis
source: content/C3-numerical-linear-algebra/07-qr-algorithm/05-qra-francis.md
source_hash: "f28feb2b"
translator: agent
reviewed_by: ""
---

Một ma trận thực có thể có trị riêng phức. Khi đó phép dịch Wilkinson của một khối thực $2 \times 2$ là số phức, và một bước có dịch chuyển đơn sẽ cần số học phức. Francis đã tìm ra cách lấy hai dịch chuyển liên hợp cùng một lúc bằng số học thực [@francis1962].

## Hai dịch chuyển trong một bước

Cho $\sigma_1$ và $\sigma_2$ là các trị riêng của khối $2 \times 2$ ở góc dưới của $H$, và đặt
$$ s = \sigma_1 + \sigma_2 = h_{n - 1, n - 1} + h_{nn} , \qquad t = \sigma_1 \sigma_2 = h_{n - 1, n - 1} h_{nn} - h_{n - 1, n} h_{n, n - 1} . $$ {#eq:qra-double-shift}
Cả hai đều là số thực, dù các dịch chuyển là số thực hay là một cặp liên hợp.

::: proposition prop:qra-double-shift-real (Hai dịch chuyển bằng số học thực)
Cho $H$ là ma trận Hessenberg trên thực, và cho $s$ và $t$ là số thực. Ma trận $M = H^{2} - s H + t I = (H - \sigma_1 I)(H - \sigma_2 I)$ là ma trận thực, và cột đầu tiên của nó là
$$ M e_1 = \bigl( h_{11}^{2} + h_{12} h_{21} - s h_{11} + t , \; h_{21} (h_{11} + h_{22} - s) , \; h_{21} h_{32} , \; 0 , \dots , 0 \bigr)^{\mathsf T} . $$ {#eq:qra-first-column}
Nếu không dịch chuyển nào là trị riêng của $H$ thì hai bước QR với các dịch chuyển $\sigma_1$ và $\sigma_2$ cho $Q^{\mathsf T} H Q$, trong đó $M = Q R$ là một phân tích QR thực.
:::

::: proof
$M$ là ma trận thực vì $s$ và $t$ là số thực. Cột đầu tiên của nó là $H (H e_1) - s H e_1 + t e_1$, với $H e_1 = (h_{11}, h_{21}, 0, \dots, 0)^{\mathsf T}$. Khi đó $H (H e_1)$ có các phần tử $h_{11}^{2} + h_{12} h_{21}$, $h_{21} h_{11} + h_{22} h_{21}$ và $h_{32} h_{21}$, và các số không ở bên dưới. Điều này cho @eq:qra-first-column.

Đặt $H - \sigma_1 I = Q_1 R_1$, $H_1 = R_1 Q_1 + \sigma_1 I = Q_1^{*} H Q_1$, và $H_1 - \sigma_2 I = Q_2 R_2$. Khi đó
$$ Q_1 Q_2 R_2 R_1 = Q_1 (H_1 - \sigma_2 I) R_1 = (H - \sigma_2 I) Q_1 R_1 = (H - \sigma_2 I)(H - \sigma_1 I) = M . $$
Vậy $Q_1 Q_2$ nhân với $R_2 R_1$ là một phân tích QR của $M$, một ma trận khả nghịch. Phân tích QR của một ma trận khả nghịch là duy nhất, sai khác một thừa số đường chéo unita. Vậy $Q = Q_1 Q_2$ bằng ma trận $Q$ thực của $M$, sai khác một thừa số đường chéo unita, và bằng đúng nó nếu $R_1$, $R_2$ và $R$ có đường chéo dương. Bước thứ hai cho $Q^{*} H Q$.
:::

::: lean prop:qra-double-shift-real
:::

Việc lập $M$ tốn cỡ $n^{3}$ flop. Định lý Q ẩn tránh được việc đó: ta chỉ cần $Q e_1$, một bội của $M e_1$.

::: definition def:qra-francis-step (Bước dịch chuyển kép Francis) {lean="none: một định nghĩa thuật toán bằng các phép phản xạ trong mã giả, và Mathlib không có phép phản xạ Householder trong các tọa độ cho trước"}
Cho $H$ là ma trận Hessenberg trên thực không rút gọn, và $s$ và $t$ là số thực. Một bước **dịch chuyển kép Francis** tìm một phép phản xạ $P_1$ trong các tọa độ $1, 2, 3$ biến $M e_1$ của @eq:qra-first-column thành một bội của $e_1$, và lập $P_1 H P_1$. Sau đó nó áp dụng các phép phản xạ $P_2, \dots, P_{n - 2}$, với $P_k$ trong các tọa độ $k, k + 1, k + 2$, và một phép phản xạ $P_{n - 1}$ trong các tọa độ $n - 1, n$. Mỗi $P_k$ khử các phần tử của cột $k - 1$ nằm dưới đường chéo phụ dưới. Kết quả là $H'' = Z^{\mathsf T} H Z$ với $Z = P_1 \cdots P_{n - 1}$.
:::

Bước [[francis-double-shift|dịch chuyển kép Francis]] có $Z e_1 = P_1 e_1$, một bội của $M e_1$, vì $P_2, \dots, P_{n - 1}$ không động đến tọa độ đầu tiên. Theo @thm:qra-implicit-q, bước này bằng hai bước có dịch chuyển của @prop:qra-double-shift-real, sai khác về dấu, miễn là kết quả không rút gọn.

## Chỗ phình

Phép đồng dạng bởi $P_1$ làm đầy các phần tử $(3, 1)$, $(4, 1)$ và $(4, 2)$, một tam giác nằm dưới đường chéo phụ dưới được gọi là **chỗ phình**. Phép phản xạ $P_2$ khử $(3, 1)$ và $(4, 1)$ từ bên trái. Từ bên phải nó làm đầy $(5, 2)$ và $(5, 3)$, nên chỗ phình đã dời xuống một hàng và sang phải một cột.

@fig:qra-bulge cho thấy quá trình đuổi. Việc [[bulge-chasing|đuổi chỗ phình]] này là toàn bộ bước: các dịch chuyển chỉ đi vào qua cột đầu tiên. Một phép phản xạ cấp 3 thay đổi ba hàng và ba cột, nên bước này tốn khoảng $10 n^{2}$ flop, và thêm $10 n^{2}$ để cập nhật $Z$.

::: figure fig:qra-bulge {fig=c3-qra-bulge width=1.0}
Một bước Francis trên một ma trận Hessenberg $6 \times 6$. Sau mỗi phép phản xạ $P_1, \dots, P_4$ cấp 3, chỗ phình (màu nhấn) nằm thấp hơn một bậc; sau $P_4$ chỉ còn lại phần tử $(6, 4)$, và $P_5$ cấp 2 khử nó.
:::

## Phép hạ bậc

Khi phép lặp chạy, các phần tử trên đường chéo phụ dưới trở nên không đáng kể, trước hết ở phía dưới. Ta đặt chúng bằng không và tách ma trận.

::: proposition prop:qra-deflation (Phép hạ bậc) {lean="none: cận cần chuẩn 2 của một ma trận có một phần tử khác không và cận của mỗi phần tử bởi chuẩn 2, và Mathlib chỉ có chuẩn 2 của ma trận như một instance có phạm vi, không có các tính chất này"}
Cho $H$ là ma trận Hessenberg trên với
$$ \lvert h_{k + 1, k} \rvert \le u \bigl( \lvert h_{kk} \rvert + \lvert h_{k + 1, k + 1} \rvert \bigr) . $$ {#eq:qra-deflation-test}
Gọi $\hat H$ là $H$ với $h_{k + 1, k}$ được thay bằng không. Khi đó $\hat H = H + E$ với $\lVert E \rVert_2 \le 2 u \lVert H \rVert_2$, và các trị riêng của $\hat H$ là các trị riêng của các khối đường chéo cấp $k$ và $n - k$ của nó.
:::

::: proof
$E = -h_{k + 1, k} e_{k + 1} e_k^{\mathsf T}$ có chuẩn $\lvert h_{k + 1, k} \rvert$, và mỗi phần tử đường chéo có độ lớn nhiều nhất là $\lVert H \rVert_2$. Ma trận $\hat H$ là ma trận tam giác trên theo khối, nên đa thức đặc trưng của nó là tích các đa thức đặc trưng của hai khối.
:::

[[matrix-deflation|Phép hạ bậc]] tốn một sai số ngược cỡ một lần làm tròn. Việc so sánh với các phần tử lân cận, thay vì với $\lVert H \rVert$, giữ cho các trị riêng nhỏ của các ma trận phân bậc được chính xác. Các chương trình trong `examples/C3/hqr/` dùng $2^{-52} = 2 u$ thay cho $u$ trong phép thử này, điều đó nhân đôi cận của $E$. @fig:qra-deflation cho thấy một lần tách.

::: figure fig:qra-deflation {fig=c3-qra-deflation width=0.8}
Một ma trận Hessenberg cấp 8 có phần tử $h_{54} = 10^{-17}$ thỏa @eq:qra-deflation-test. Đặt nó bằng không để lại hai khối đường chéo cấp 4 (màu nhấn nhạt). Các trị riêng của chúng khớp với các trị riêng của $H$ đến $10^{-15}$.
:::

Sau một lần tách, thuật toán làm việc trên khối thấp nhất chưa có dạng tam giác. Một khối cấp 1 là một trị riêng. Một khối cấp 2 chứa một cặp trị riêng thực hoặc một cặp phức (@sec:qra-schur).

## Dịch chuyển ngoại lệ

Các dịch chuyển có thể lặp vòng. Ma trận dịch chuyển vòng, với các số một trên đường chéo phụ dưới và ở góc $(1, n)$, có khối góc dưới với các hàng $(0, 0)$ và $(1, 0)$. Vậy $s = t = 0$, và $M = H^{2}$ là ma trận trực giao. Bước này trả lại chính $H$.

Nếu sau 10 hoặc 20 bước trên khối hiện tại vẫn chưa có phần tử nào bị hạ bậc, **dịch chuyển ngoại lệ** phá vỡ vòng lặp. Với $w = \lvert h_{m, m - 1} \rvert + \lvert h_{m - 1, m - 2} \rvert$ và $h = h_{mm} + 0.75 w$, nó lấy
$$ s = 2 h , \qquad t = h^{2} + 0.4375 \, w^{2} , $$ {#eq:qra-exceptional}
là vết và định thức của ma trận có các hàng $(h, -0.4375 w)$ và $(w, h)$. Các hằng số này đến từ EISPACK và dựa trên kinh nghiệm. Ngay cả với chúng vẫn chưa có chứng minh hội tụ nào, nhưng thất bại thì hiếm.

## Thuật toán

`Francis` trong `examples/C3/hqr/` làm theo @alg:qra-francis trên cửa sổ gồm các hàng và cột $l, \dots, m$.

::: algorithm alg:qra-francis (QR dịch chuyển kép Francis)
1. đưa $A$ về $H = Z^{\mathsf T} A Z$ bằng @alg:qra-hessenberg; $m \leftarrow n$
2. trong khi $m \ge 1$:
3. $\quad$ tìm $l \le m$ lớn nhất với $l = 1$ hoặc $h_{l, l - 1}$ không đáng kể theo @eq:qra-deflation-test, và đặt $h_{l, l - 1} \leftarrow 0$
4. $\quad$ nếu $l = m$ thì nhận $h_{mm}$, $m \leftarrow m - 1$, và quay lại bước 2
5. $\quad$ nếu $l = m - 1$ thì nhận khối $2 \times 2$, $m \leftarrow m - 2$, và quay lại bước 2
6. $\quad$ lấy $s$ và $t$ theo @eq:qra-exceptional ở bước thứ 10 và thứ 20 trên khối này, ngược lại theo @eq:qra-double-shift
7. $\quad$ làm một bước Francis trên các hàng và cột $l, \dots, m$, áp dụng mỗi $P_k$ cho toàn bộ $H$ và cho $Z$
8. $\quad$ dừng với một lỗi sau $30 n$ bước
9. trả về $T = H$ và $Z$
:::

Toàn bộ thuật toán tốn khoảng $10 n^{3}$ flop cho các trị riêng, và khoảng $25 n^{3}$ khi tính cả $Z$ [@golubvanloan2013, Section 7.5]. Trên ma trận Laplace cấp 100, chương trình cần 137 bước, ít hơn 1.4 bước cho mỗi trị riêng.

Với các ma trận lớn, LAPACK đuổi nhiều chỗ phình nhỏ cùng một lúc. Nó cũng dùng phép hạ bậc sớm tích cực [@bramanbyersmathias2002], phép này tính dạng Schur của một cửa sổ ở góc dưới và tìm các trị riêng có thể tách ra trước khi bất kỳ phần tử nào trên đường chéo phụ dưới trở nên nhỏ. Điều này tiết kiệm phần lớn số bước khi $n$ lớn.

::: check chk:qra-francis
1. Hãy tìm $M e_1$ cho ma trận có các hàng $(1, 2, 0)$, $(3, 4, 5)$ và $(0, 6, 7)$ với $s = t = 0$.
2. Chỗ phình của một bước Francis trên một ma trận $8 \times 8$ nằm ở đâu sau $P_3$?
3. Vì sao @eq:qra-deflation-test so sánh $h_{k + 1, k}$ với các phần tử lân cận mà không so sánh với $\lVert H \rVert$?
:::
