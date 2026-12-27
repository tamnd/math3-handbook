---
title: Phép đưa về dạng hai đường chéo Golub-Kahan
source: content/C3-numerical-linear-algebra/05-singular-value-decomposition/03-svdc-bidiagonal.md
source_hash: "808e359f"
translator: agent
reviewed_by: ""
---

Thuật toán QR cho một ma trận đối xứng bắt đầu bằng việc đưa ma trận về dạng ba đường chéo, để mỗi bước tốn $O(n)$ flop thay cho $O(n^{3})$. SVD có cùng giai đoạn đầu tiên đó. Các ánh xạ trực giao ở hai phía không làm thay đổi các giá trị kỳ dị. Golub và Kahan đã dùng chúng để đưa $A$ về một dạng có hai đường chéo, gọi là **phép đưa về dạng hai đường chéo Golub-Kahan** [@golub1965].

::: definition def:svdc-bidiagonal (Ma trận hai đường chéo)
Một ma trận vuông $B$ là **hai đường chéo trên** nếu $b_{ij} = 0$ trừ khi $j = i$ hoặc $j = i + 1$. Ta viết $d_i = b_{ii}$ cho đường chéo chính và $f_i = b_{i, i + 1}$ cho đường chéo trên. Ma trận là không suy giảm được nếu mọi $f_i$ đều khác không.
:::

::: lean def:svdc-bidiagonal
:::

Một [[bidiagonal-matrix|ma trận hai đường chéo]] cấp $n$ có $2n - 1$ số có thể khác không, và SVD của nó có $n$ giá trị kỳ dị. Nếu có một $f_i = 0$, thì $B$ là chéo khối với hai khối hai đường chéo, và SVD tách thành hai SVD nhỏ hơn.

## Các phép phản xạ từ hai phía

Phép rút gọn xen kẽ hai loại [[householder-reflection|phép phản xạ Householder]] (@alg:qrl-householder-qr). Một phép phản xạ $P_k$ từ bên trái làm cột $k$ bằng không dưới đường chéo. Một phép phản xạ $Q_k$ từ bên phải tác động lên các cột từ $k + 1$ tới $n$ và làm hàng $k$ bằng không ngoài đường chéo trên. Nó không chạm vào cột $k$, nên nó giữ lại các số không mà $P_k$ đã tạo ra.

::: algorithm alg:svdc-bidiagonalize (Phép đưa về dạng hai đường chéo Golub-Kahan)
1. với $k = 1, \dots, n$:
2. | $(p_k, \beta_k, d_k) \leftarrow \operatorname{House}(A(k{:}m, k))$; $A(k{:}m, k{+}1{:}n) \leftarrow P_k A(k{:}m, k{+}1{:}n)$
3. | nếu $k \le n - 2$:
4. | | $(q_k, \gamma_k, f_k) \leftarrow \operatorname{House}(A(k, k{+}1{:}n)^{\mathsf T})$; $A(k{+}1{:}m, k{+}1{:}n) \leftarrow A(k{+}1{:}m, k{+}1{:}n) Q_k$
5. | ngược lại, nếu $k = n - 1$: $f_k \leftarrow a_{k, k + 1}$
6. $U \leftarrow P_1 \cdots P_n$ và $V \leftarrow Q_1 \cdots Q_{n - 2}$, từ các vectơ đã lưu nếu cần đến chúng
:::

@fig:svdc-bidiagonal-steps cho thấy lần lượt từng phép phản xạ trên một ma trận cỡ $6 \times 4$.

::: figure fig:svdc-bidiagonal-steps {fig=c3-svdc-bidiagonal-steps width=0.95}
@alg:svdc-bidiagonalize trên một ma trận cỡ $6 \times 4$. Mỗi ô cho thấy ma trận sau thêm một phép phản xạ: $P_1$, $Q_1$, $P_2$, $Q_2$, $P_3$, $P_4$. Các phần tử mà phép phản xạ thay đổi được tô màu (màu nhấn), các số không mà nó tạo ra để trống và đánh dấu 0, các số không tạo ra trước đó để trống, và các phần tử mà nó giữ nguyên có màu xám.
:::

::: theorem thm:svdc-golub-kahan (Phép đưa về dạng hai đường chéo Golub-Kahan) {lean="none: các phép đếm flop không có mô hình trong Lean, và phần tồn tại cần một dãy phép phản xạ Householder, mà Mathlib không có"}
Cho $A$ là một ma trận thực cỡ $m \times n$ với $m \ge n$. Tồn tại các ma trận trực giao $U$ cấp $m$ và $V$ cấp $n$ sao cho
$$ U^{\mathsf T} A V = \begin{pmatrix} B \\ 0 \end{pmatrix} , $$ {#eq:svdc-gk}
trong đó $B$ là ma trận hai đường chéo trên cấp $n$, và $A$ và $B$ có cùng các giá trị kỳ dị. @alg:svdc-bidiagonalize tính $B$ với $4 m n^{2} - \tfrac43 n^{3}$ flop, tính tới bậc dẫn đầu. Lập $n$ cột đầu của $U$ tốn thêm $2 m n^{2} - \tfrac23 n^{3}$, và lập $V$ tốn $\tfrac43 n^{3}$.
:::

::: proof
Trước bước $k$, giả sử các cột $1, \dots, k - 1$ bằng không dưới đường chéo và các hàng $1, \dots, k - 1$ bằng không ngoài đường chéo trên. Phép phản xạ $P_k$ tác động lên các hàng từ $k$ tới $m$, nên các hàng trước đó giữ nguyên mẫu của chúng, và nó làm cột $k$ bằng không dưới hàng $k$. Các cột $1, \dots, k - 1$ có số không ở các hàng từ $k$ tới $m$, và $P_k$ giữ lại chúng. Sau đó $Q_k$ chỉ tổ hợp các cột từ $k + 1$ tới $n$. Trong các hàng $1, \dots, k - 1$ các cột này bằng không, và trong cột $k$ không có gì thay đổi. Vậy $Q_k$ giữ nguyên mẫu và làm hàng $k$ bằng không ngoài đường chéo trên. Sau bước $n$ ma trận là $P_n \cdots P_1 A Q_1 \cdots Q_{n - 2}$, và điều này cho @eq:svdc-gk. Các giá trị kỳ dị trùng nhau vì $B$ và $A$ chỉ khác nhau các nhân tử trực giao. @exr:svdc-bidiag-cost đếm số flop.
:::

Số flop gấp đôi của QR Householder (@prop:qrl-householder-cost), vì mỗi cột và mỗi hàng tốn một phép phản xạ. Theo lập luận của @thm:qrl-householder-stable, áp dụng cho các phép phản xạ ở cả hai phía, $B$ tính được là dạng hai đường chéo chính xác của $A + \Delta A$ với $\lVert \Delta A \rVert_F$ là một bội vừa phải của $u \lVert A \rVert_F$. Vậy theo @thm:svdc-perturbation, giai đoạn đầu làm thay đổi các giá trị kỳ dị không quá lượng đó.

## QR trước khi ma trận cao

Khi $m \gg n$, phần lớn công việc trong @alg:svdc-bidiagonalize nằm ở các phép phản xạ dài từ bên trái. Chan đề xuất tính $A = Q R$ trước rồi đưa tam giác $R$ cấp $n$ về dạng hai đường chéo [@chan1982]. QR Householder tốn $2 m n^{2} - \tfrac23 n^{3}$ flop, và việc đưa $R$ về dạng hai đường chéo tốn $\tfrac83 n^{3}$. Tổng $2 m n^{2} + 2 n^{3}$ nhỏ hơn $4 m n^{2} - \tfrac43 n^{3}$ khi $m > \tfrac53 n$ (@exr:svdc-chan). Với $m = 10 n$ tổng là $22 n^{3}$, so với $\tfrac{116}{3} n^{3}$.

## Hai ma trận đối xứng mang cùng thông tin

Ma trận $B^{\mathsf T} B$ đối xứng và ba đường chéo, với các phần tử đường chéo $d_i^{2} + f_{i - 1}^{2}$ (trong đó $f_0 = 0$) và các phần tử ngoài đường chéo $d_i f_i$. Các trị riêng của nó là $\sigma_i^{2}$. Thuật toán QR đối xứng có thể chạy trên nó, nhưng việc lập ra nó bình phương các giá trị kỳ dị. Khi đó một giá trị $\sigma_i < \sqrt{u}\, \sigma_1$ nằm dưới các sai số làm tròn trong các phần tử cỡ $\sigma_1^{2}$, và nó bị mất.

Ma trận Jordan-Wielandt cho các giá trị kỳ dị mà không cần bình phương. Sắp các ẩn của $J(B)$ trong @eq:svdc-jw theo thứ tự $(v_1, u_1, v_2, u_2, \dots, v_n, u_n)$, tức là viết xen kẽ các tọa độ của hai nửa. Sau phép hoán vị đối xứng này, $J(B)$ trở thành ma trận ba đường chéo
$$ T_{\mathrm{GK}} = \begin{pmatrix} 0 & d_1 & & & & \\ d_1 & 0 & f_1 & & & \\ & f_1 & 0 & d_2 & & \\ & & d_2 & 0 & \ddots & \\ & & & \ddots & \ddots & d_n \\ & & & & d_n & 0 \end{pmatrix} $$ {#eq:svdc-tgk}
cấp $2n$, có đường chéo bằng không và các phần tử ngoài đường chéo $d_1, f_1, d_2, \dots, f_{n - 1}, d_n$. Theo @prop:svdc-jordan-wielandt, các trị riêng của nó là $\pm \sigma_1, \dots, \pm \sigma_n$. Các phần tử là các phần tử của $B$, không bị bình phương. Ma trận này nối SVD hai đường chéo với quá trình Lanczos: phép đưa về dạng hai đường chéo Golub-Kahan khởi đầu từ một vectơ chính là hệ thức truy hồi Lanczos của Chương 10 (@eq:arn-lanczos) trên $J(A)$.

::: check chk:svdc-bidiagonal
1. @alg:svdc-bidiagonalize dùng bao nhiêu phép phản xạ từ bên trái và từ bên phải trên một ma trận cỡ $6 \times 4$?
2. Viết $B^{\mathsf T} B$ với $B$ có $d = (1, 2)$ và $f_1 = 3$.
3. Với $m = n$, có đáng tính QR trước không?
:::
