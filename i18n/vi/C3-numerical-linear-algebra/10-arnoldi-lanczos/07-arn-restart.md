---
title: Khởi động lại và các trị riêng bên trong
source: content/C3-numerical-linear-algebra/10-arnoldi-lanczos/07-arn-restart.md
source_hash: "31a028b4"
translator: agent
reviewed_by: ""
---

Quá trình Arnoldi lưu $k$ vectơ và tốn $2 n k^{2}$ flop cho phép trực giao hóa, và trực giao hóa lại đầy đủ cho Lanczos cùng lượng bộ nhớ đó và, với hai lượt, gấp đôi số flop. Với $n = 10^{6}$, bộ nhớ giới hạn $k$ ở vài trăm. Khi các giá trị Ritz cần tìm chưa hội tụ tới lúc đó, ta phải khởi động lại. Mục này chỉ ra cách khởi động lại mà không mất những gì cơ sở đã tìm được, và cách đạt tới các trị riêng bên trong phổ.

## Khởi động lại với một bộ lọc đa thức

Với $k$ trị riêng cần tìm, tốt hơn là khởi động lại với một cơ sở gồm $k$ vectơ thay vì với một vectơ Ritz duy nhất. Theo @thm:arn-minimal, vectơ ban đầu quyết định những gì không gian Krylov có thể tìm được. Một vectơ ban đầu mới tốt là $\psi(A) v_1$, trong đó đa thức $\psi$ nhỏ trên phần phổ không cần và lớn trên phần phổ cần tìm. Khi đó các thành phần của vectơ ban đầu theo các vectơ riêng không cần trở nên nhỏ.

Chính các giá trị Ritz cho biết phần không cần nằm ở đâu. Sorensen [@sorensen1992] nhận ra rằng các bước QR có dịch của @thm:nla-qr-step, tức là các bước của thuật toán QR ở Chương 7, áp dụng một bộ lọc như vậy lên cả một phân tích Arnoldi, mà không cần phép nhân mới nào với $A$.

::: definition def:arn-implicit-restart (Khởi động lại ẩn) {lean="none: a definition of an algorithm by a sequence of shifted QR steps, and Mathlib has no QR factorization of a matrix"}
Cho $A V_m = V_m H_m + f_m e_m^{\mathsf T}$ là một phân tích Arnoldi có độ dài $m = k + p$, với $V_m^{\mathsf T} V_m = I$, $V_m^{\mathsf T} f_m = 0$ và $H_m$ là ma trận Hessenberg trên không rút gọn. Chọn các phép dịch $\mu_1, \dots, \mu_p$. Với $j = 1, \dots, p$, phân tích $H - \mu_j I = Q_j R_j$ và thay $H$ bằng $Q_j^{\mathsf T} H Q_j$, bắt đầu từ $H = H_m$. Cho $Q = Q_1 \cdots Q_p$ và $H^{+} = Q^{\mathsf T} H_m Q$. Phép **khởi động lại ẩn** giữ
$$ V_k^{+} = V_m Q \begin{bmatrix} I_k \\ 0 \end{bmatrix} , \qquad H_k^{+} = \text{khối } k \times k \text{ đầu của } H^{+} , \qquad f_k^{+} = h^{+}_{k + 1, k} V_m Q e_{k + 1} + q_{mk} f_m , $$
trong đó $q_{mk}$ là phần tử $(m, k)$ của $Q$. Sau đó nó chạy thêm $p$ bước Arnoldi từ phân tích có độ dài $k$ này.
:::

Các phép dịch chính xác là $p$ giá trị Ritz không cần, tức là các trị riêng của $H_m$ xa phần phổ cần tìm nhất. Chúng là lựa chọn thông thường.

::: theorem thm:arn-implicit-restart (Khởi động lại ẩn) {lean="none: the statement is about the algorithm of def:arn-implicit-restart, which is also not stated, and it needs the QR factorization, which Mathlib does not have"}
Trong bối cảnh của @def:arn-implicit-restart, cho $\psi(t) = (t - \mu_1) \cdots (t - \mu_p)$. Vì $H_m$ không rút gọn, $v_1, \dots, A^{m - 1} v_1$ độc lập và $\psi(A) v_1 \ne 0$. Khi đó

1. $A V_k^{+} = V_k^{+} H_k^{+} + f_k^{+} e_k^{\mathsf T}$, với $(V_k^{+})^{\mathsf T} V_k^{+} = I$ và $(V_k^{+})^{\mathsf T} f_k^{+} = 0$, nên đây là một phân tích Arnoldi có độ dài $k$;
2. cột đầu của $V_k^{+}$ là $v_1^{+} = \pm \psi(A) v_1 / \lVert \psi(A) v_1 \rVert$.

Vậy phân tích sau khi khởi động lại chính là phân tích mà $k$ bước của quá trình Arnoldi từ $\psi(A) v_1$ sẽ cho.
:::

::: proof
Mỗi $Q_j$ là nhân tử trực giao của một phân tích QR của một ma trận Hessenberg trên, nên theo @thm:nla-qr-step nó là một tích các phép quay mặt phẳng theo các tọa độ $i$ và $i + 1$. Vậy $Q_j$ là ma trận Hessenberg trên, và $Q_j^{\mathsf T} H Q_j$ vẫn là ma trận Hessenberg trên. Một tích của $p$ ma trận Hessenberg trên có các phần tử $(i, l)$ bằng không khi $i > l + p$. Do đó hàng cuối của $Q$ là $e_m^{\mathsf T} Q = (0, \dots, 0, q_{mk}, \dots, q_{mm})$, với $k - 1$ số không ở đầu.

Nhân bên phải phân tích với $Q$. Nó trở thành $A V_m Q = V_m Q H^{+} + f_m e_m^{\mathsf T} Q$. Lấy $k$ cột đầu của nó. Vì $H^{+}$ là ma trận Hessenberg trên, cột $l \le k$ của $V_m Q H^{+}$ là $V_k^{+} H_k^{+} e_l$, cộng thêm $h^{+}_{k + 1, k} V_m Q e_{k + 1}$ khi $l = k$. Do các số không trong $e_m^{\mathsf T} Q$, $k$ cột đầu của $f_m e_m^{\mathsf T} Q$ bằng không trừ cột $k$, cột này là $q_{mk} f_m$. Gộp lại, đây là phần 1. Các cột của $V_m Q$ trực chuẩn, và $f_m$ trực giao với tất cả chúng. Vậy $V_k^{+}$ có các cột trực chuẩn, và $f_k^{+}$ trực giao với chúng.

Với phần 2, viết $W_0 = V_m$, $W_j = W_{j - 1} Q_j$ và $b_j = (Q_1 \cdots Q_j)^{\mathsf T} e_m$, sao cho $A W_j = W_j H^{(j)} + f_m b_j^{\mathsf T}$, trong đó $H^{(j)}$ là ma trận sau $j$ bước. Theo lập luận về độ rộng băng, phần tử đầu của $b_j$ bằng không khi $j < m - 1$, và trong phần sau $j \le p - 1 < m - 1$. Khi đó
$$ (A - \mu_{j + 1} I) W_j = W_j Q_{j + 1} R_{j + 1} + f_m b_j^{\mathsf T} = W_{j + 1} R_{j + 1} + f_m b_j^{\mathsf T} . $$
Cột đầu cho $(A - \mu_{j + 1} I) w_1^{(j)} = \rho_{j + 1} w_1^{(j + 1)}$, trong đó $\rho_{j + 1}$ là phần tử $(1, 1)$ của $R_{j + 1}$ và $w_1^{(j)}$ là cột đầu của $W_j$. Bằng quy nạp, $\psi(A) v_1 = \rho_1 \cdots \rho_p \, v_1^{+}$. Vì $\psi(A) v_1 \ne 0$, tích $\rho_1 \cdots \rho_p$ khác không, và $v_1^{+}$ là một vectơ đơn vị. Đây là phần 2.
:::

Với các phép dịch chính xác, @exr:arn-restart-exact-shift chỉ ra rằng các trị riêng của $H_k^{+}$ là $k$ giá trị Ritz cần tìm của $H_m$.

Với $A$ đối xứng, ma trận $H_m$ là ma trận ba đường chéo $T_m$, và các bước QR có dịch giữ nó ở dạng ba đường chéo. Đây là phương pháp Lanczos khởi động lại ẩn của @alg:arn-irlm. Hàm Go `IRLM` dùng trực giao hóa lại đầy đủ, việc này tốn ít khi $m = k + p$ nhỏ. Phép kiểm tra là $\lVert f_m \rVert \lvert s_{mi} \rvert \le \mathrm{tol} \cdot \lvert \theta_i \rvert$ với mỗi cặp Ritz cần tìm, theo @prop:arn-residual.

::: algorithm alg:arn-irlm (Phương pháp Lanczos khởi động lại ẩn)
1. chạy $m = k + p$ bước Lanczos với trực giao hóa lại đầy đủ: $A V_m = V_m T_m + f e_m^{\mathsf T}$
2. lặp lại
3. | tìm các cặp riêng $(\theta_i, s_i)$ của $T_m$; nếu $k$ cặp lớn nhất có $\lVert f \rVert \lvert s_{mi} \rvert \le \mathrm{tol} \cdot \lvert \theta_i \rvert$, dừng
4. | $Q \leftarrow I$; với $j = 1, \dots, p$, với $\mu_j$ là giá trị Ritz nhỏ thứ $j$
5. | | phân tích $T_m - \mu_j I = Q_j R_j$; $T_m \leftarrow Q_j^{\mathsf T} T_m Q_j$; $Q \leftarrow Q Q_j$
6. | $f \leftarrow t_{k + 1, k} V_m Q e_{k + 1} + q_{mk} f$; $V_k \leftarrow$ $k$ cột đầu của $V_m Q$
7. | mở rộng $V_k$, $T_k$ và $f$ bằng $p$ bước Lanczos tới độ dài $m$
:::

@fig:arn-restart chạy phương pháp trên $A = \operatorname{diag}(1, \dots, 100)$ với $k = 5$ và $p = 10$. Chi phí là $15 + 16 \cdot 10 = 175$ phép nhân với $A$ và bộ nhớ cho 16 vectơ.

::: figure fig:arn-restart {fig=c3-arn-restart width=0.9}
Phương pháp Lanczos khởi động lại ẩn cho năm trị riêng lớn nhất của $A = \operatorname{diag}(1, \dots, 100)$ từ vectơ toàn số một, với $m = 15$ và $p = 10$. (a) Đa thức lọc $\lvert \psi(t) / \psi(100) \rvert$ của lần khởi động lại đầu tiên trên thang lôgarit. Các nghiệm của nó, đánh dấu bằng các chấm, là mười giá trị Ritz nhỏ nhất của $T_{15}$. Chương trình kiểm tra rằng nó nhiều nhất là $0.013$ trên $[1, 80]$. (b) Sai số của năm giá trị Ritz cần tìm sau mỗi lần khởi động lại. Phương pháp dừng sau 16 lần khởi động lại với cả năm sai số dưới $10^{-12}$, với chi phí 175 phép nhân với $A$.
:::

Khởi động lại ẩn là nền tảng của ARPACK [@lehoucq1998], thư viện đứng sau các hàm `eigs` của một số hệ thống. Phương pháp Krylov-Schur của Stewart [@stewart2002] làm cùng phép lọc với một dạng Schur của $H_m$ thay cho các bước QR. Nó giúp việc giữ cố định các vectơ Ritz đã hội tụ trong cơ sở đơn giản hơn.

## Trị riêng bên trong bằng phép dịch và nghịch đảo

Các phương pháp Krylov tìm các trị riêng ở hai đầu phổ trước, theo @thm:arn-kaniel-paige. Để tìm các trị riêng gần một điểm $\sigma$ bên trong phổ, ta chạy quá trình trên $(A - \sigma I)^{-1}$. Các trị riêng của nó là $1 / (\lambda_i - \sigma)$, và những trị riêng có môđun lớn nhất ứng với các $\lambda_i$ gần $\sigma$ nhất. Đây là phép lặp nghịch đảo (@prop:evc-inverse-rate) với một không gian Krylov thay cho một vectơ. Ta phân tích $A - \sigma I$ một lần, bằng một phép phân tích thưa và một thứ tự của @sec:spm-nested-dissection, và mỗi bước giải một hệ bằng các nhân tử. Vì $A - \sigma I$ không xác định dấu khi $\sigma$ nằm bên trong phổ, phép phân tích cần chọn trụ, và phân tích Cholesky không áp dụng được.

::: check chk:arn-restart
1. Một lần khởi động lại ẩn với $m = 15$ và $p = 10$ bắt đầu từ một phân tích có độ dài 15. Cần bao nhiêu phép nhân với $A$ để trở lại độ dài 15?
2. Vì sao phép dịch và nghịch đảo với $\sigma$ bên trong phổ của một ma trận $A$ đối xứng xác định dương cần một phép phân tích có chọn trụ?
3. Vì sao phần QR của một lần khởi động lại ẩn không cần phép nhân nào với $A$?
:::
