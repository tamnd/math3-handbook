---
title: Gram-Schmidt trong dấu phẩy động
source: content/C3-numerical-linear-algebra/04-qr-least-squares/05-qrl-gram-schmidt.md
source_hash: "96de6691"
translator: agent
reviewed_by: ""
---

A1 đã trình bày quá trình Gram-Schmidt (@alg:gram-schmidt). Mục này viết các dạng của nó thành thuật toán, giải thích vì sao Gram-Schmidt cải biên chỉ mất tính trực giao tỉ lệ với $\kappa$, và nêu những gì đã biết về mỗi dạng.

## Ba thuật toán

Trong cả ba thuật toán, $A = [a_1 \cdots a_n]$ có các cột độc lập, và đầu ra là $Q = [q_1 \cdots q_n]$ và ma trận tam giác trên $R$.

::: algorithm alg:qrl-cgs (Gram-Schmidt cổ điển)
1. với $j = 1, \dots, n$:
2. | $w \leftarrow a_j$
3. | với $i = 1, \dots, j - 1$: $r_{ij} \leftarrow q_i^{\mathsf T} a_j$, $w \leftarrow w - r_{ij} q_i$
4. | $r_{jj} \leftarrow \lVert w \rVert_2$, $q_j \leftarrow w / r_{jj}$
:::

::: algorithm alg:qrl-mgs (Gram-Schmidt cải biên)
1. với $j = 1, \dots, n$:
2. | $w \leftarrow a_j$
3. | với $i = 1, \dots, j - 1$: $r_{ij} \leftarrow q_i^{\mathsf T} w$, $w \leftarrow w - r_{ij} q_i$
4. | $r_{jj} \leftarrow \lVert w \rVert_2$, $q_j \leftarrow w / r_{jj}$
:::

Khác biệt duy nhất nằm ở dòng 3: $q_i^{\mathsf T} a_j$ so với $q_i^{\mathsf T} w$. Các hàm `CGS` và `MGS` theo sát hai thuật toán từng dòng một. Cả hai tốn $2 m n^{2}$ flop, bằng chi phí của QR Householder khi $m \gg n$. Gram-Schmidt cổ điển chạy hai lần lặp lại vòng lặp của dòng 3 trên vectơ mà nó đã tạo ra, và cộng hai bộ hệ số lại:

::: algorithm alg:qrl-cgs2 (Gram-Schmidt cổ điển chạy hai lần)
1. với $j = 1, \dots, n$:
2. | $w \leftarrow a_j$, $r_{ij} \leftarrow 0$ với $i < j$
3. | lặp lại hai lần:
4. | | $z \leftarrow w$
5. | | với $i = 1, \dots, j - 1$: $s \leftarrow q_i^{\mathsf T} z$, $r_{ij} \leftarrow r_{ij} + s$, $w \leftarrow w - s q_i$
6. | $r_{jj} \leftarrow \lVert w \rVert_2$, $q_j \leftarrow w / r_{jj}$
:::

Nó tốn $4 m n^{2}$ flop. Trong số học chính xác, lượt thứ hai tìm được $s = 0$ và không thay đổi gì. Trong dấu phẩy động, nó loại bỏ các thành phần theo $q_1, \dots, q_{j - 1}$ mà lượt thứ nhất còn để lại.

## Gram-Schmidt cải biên là QR Householder trá hình

Phân tích Gram-Schmidt cải biên dựa trên một nhận xét của Björck và Paige [@bjorckpaige1992]. Đặt một khối số 0 cỡ $n \times n$ lên trên $A$ và chạy QR Householder trên kết quả.

::: theorem thm:qrl-mgs-householder (Gram-Schmidt cải biên như QR Householder) {lean="none: phát biểu so sánh từng bước quá trình chạy của hai thuật toán bằng mã giả, và Mathlib không có thuật toán nào trong hai thuật toán đó"}
Cho $A \in \mathbb{R}^{m \times n}$ có các cột độc lập, và cho @alg:qrl-mgs cho ra $Q = [q_1 \cdots q_n]$ và $R$. Chạy @alg:qrl-householder-qr, với $\alpha = -\lVert x \rVert_2$ khi $x_1 = 0$, trên
$$ \tilde{A} = \begin{bmatrix} 0_{n \times n} \\ A \end{bmatrix} \in \mathbb{R}^{(n + m) \times n} . $$ {#eq:qrl-padded}
Khi đó, trong số học chính xác, bước $k$ dùng $\beta_k = 1$ và vectơ $v_k = \begin{bmatrix} e_k \\ q_k \end{bmatrix}$ có độ dài $n + m$, và thừa số tam giác là $-R$.
:::

::: proof
Ta chứng minh bằng quy nạp theo $k$ rằng trước bước $k$ của QR Householder, cột $j \ge k$ của ma trận làm việc là
$$ \begin{bmatrix} -r_{1j} , \dots , -r_{k - 1, j} , 0 , \dots , 0 \\ w_j^{(k)} \end{bmatrix} , $$
trong đó phần trên có $n$ phần tử và $w_j^{(k)}$ là vectơ $w$ của Gram-Schmidt cải biên cho cột $j$ sau $k - 1$ phép trừ $q_1, \dots, q_{k - 1}$. Với $k = 1$ đây là @eq:qrl-padded, vì $w_j^{(1)} = a_j$.

Bước $k$ làm việc trên các phần tử của cột $k$ từ hàng $k$ trở xuống. Chúng là $x = (0, \dots, 0, w_k^{(k)})$, với $n - k + 1$ số 0 ở trên. Vectơ $w_k^{(k)}$ là $w$ cuối cùng của Gram-Schmidt cải biên cho cột $k$, nên $\lVert x \rVert_2 = r_{kk}$ và $\alpha = -r_{kk}$. Pháp tuyến là $x - \alpha e_1 = (r_{kk}, 0, \dots, 0, w_k^{(k)})$, và sau khi chuẩn hóa để phần tử đầu bằng 1 thì nó là $(1, 0, \dots, 0, q_k)$. Trong tọa độ của cả ma trận, đây là $v_k = (e_k, q_k)$. Bình phương chuẩn của nó là $1 + 1 = 2$, nên $\beta_k = 2/(v_k^{\mathsf T} v_k) = 1$. Bước này lưu $\alpha = -r_{kk}$ làm phần tử đường chéo.

Với một cột $j > k$, phép phản xạ $I - v_k v_k^{\mathsf T}$ trước hết tính $v_k^{\mathsf T} c$, trong đó $c$ là cột hiện tại. Phần tử $k$ của phần trên của $c$ bằng 0, nên $v_k^{\mathsf T} c = q_k^{\mathsf T} w_j^{(k)}$. Đây là hệ số $r_{kj}$ của @alg:qrl-mgs. Khi đó $c - r_{kj} v_k$ có $-r_{kj}$ ở phần tử $k$ của phần trên, các phần tử khác của phần trên không đổi, và $w_j^{(k)} - r_{kj} q_k = w_j^{(k + 1)}$ ở phần dưới. Đây là khẳng định cho $k + 1$. Sau $n$ bước, phần trên của cột $j$ chứa $-r_{1j}, \dots, -r_{j - 1, j}$ và phần tử đường chéo $-r_{jj}$, nên thừa số tam giác là $-R$.
:::

Hai chương trình thực hiện cùng các phép toán trên cùng các số. Các phép toán thêm của QR Householder là các phép cộng số 0 và các phép nhân với 0 và 1, và các phép này là chính xác. Vậy đẳng thức cũng đúng trong dấu phẩy động. Phép kiểm thử `TestMGSPadded` chạy `MGS` trên $A$ và `HouseholderQR` trên @eq:qrl-padded với $\kappa = 10^{2}$, $10^{8}$ và $10^{14}$. Nó tìm được $\hat{R}_H = -\hat{R}$, $\hat{\beta}_k = 1$ và các phần dưới của $\hat{v}_k$ bằng $\hat{q}_k$, tất cả đến bit cuối cùng.

Vậy $\hat{R}$ của Gram-Schmidt cải biên ổn định ngược, theo @thm:qrl-householder-stable áp dụng cho @eq:qrl-padded. Các $\hat{q}_k$ chỉ là phần dưới của các vectơ phản xạ, và không có gì buộc chúng phải trực giao (@exr:qrl-padded-q). Björck và Paige so sánh chúng với thừa số trực giao của @thm:qrl-householder-stable và chặn sự mất tính trực giao của chúng bằng một bội của $u \kappa$ [@bjorckpaige1992].

## Những gì đã biết

::: theorem thm:qrl-mgs-orthogonality (Sự mất tính trực giao của Gram-Schmidt) {lean="none: mô hình làm tròn là một giả thiết về phần cứng, như trong A2, và các hằng số chỉ được trích từ tài liệu"}
Cho $A \in \mathbb{R}^{m \times n}$ có hạng cột đầy đủ và $\kappa = \kappa_2(A)$, và cho $c_1$ và $c_2$ là các hằng số chỉ phụ thuộc vào $m$ và $n$. Theo @eq:bks-model:

1. Nếu $c_1 u \kappa < 1$, Gram-Schmidt cải biên tính được $\hat{Q}$ với $\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert_2 \le c_2 u \kappa / (1 - c_1 u \kappa)$ [@bjorck1967; @bjorckpaige1992].
2. Nếu $c_1 u \kappa^{2} < 1$, Gram-Schmidt cổ điển tính được $\hat{Q}$ với $\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert_2 \le c_2 u \kappa^{2}$ [@giraud2005].
3. Nếu $c_1 u \kappa < 1$, Gram-Schmidt cổ điển chạy hai lần tính được $\hat{Q}$ với $\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert_2 \le c_2 u$ [@giraud2005b].

Trong cả ba trường hợp, $\hat{Q} \hat{R} = A + \Delta A$ với $\lVert \Delta A \rVert_2 \le c_2 u \lVert A \rVert_2$.
:::

Ta không chứng minh định lý này. Phần 1 bắt đầu từ @thm:qrl-mgs-householder, còn phần 2 và 3 dùng quy nạp theo các cột. @fig:qrl-orthogonality cho thấy ba độ dốc với các số liệu của `TestOrthogonality`, với $\kappa = 10$ tới $10^{14}$ trên các ma trận cỡ $60 \times 12$. Gram-Schmidt cổ điển đi theo $u \kappa^{2}$ cho tới $\kappa = 10^{7}$, tại đó $u \kappa^{2} \approx 10^{-2}$. Từ $\kappa = 10^{9}$ trở đi, độ mất của nó có cỡ 1, và các cột được tính còn xa mới trực chuẩn. Gram-Schmidt cải biên đi theo $u \kappa$ tới hết khoảng: độ mất của nó là $1.7 \cdot 10^{-14}$ tại $\kappa = 10^{2}$ và $5.6 \cdot 10^{-9}$ tại $\kappa = 10^{8}$. Dạng cổ điển chạy hai lần và QR Householder giữ dưới $9.5 \cdot 10^{-16}$ với mọi $\kappa$ trong khoảng.

::: check chk:qrl-gram-schmidt
1. @alg:qrl-cgs và @alg:qrl-mgs khác nhau ở đâu, và thuật toán nào cần toàn bộ $a_j$ cho tới cuối vòng lặp?
2. Trong chứng minh của @thm:qrl-mgs-householder, tại sao $\beta_k = 1$?
3. Độ mất của Gram-Schmidt cải biên tăng lên bao nhiêu lần khi $\kappa$ tăng từ $10^{2}$ tới $10^{8}$?
:::
