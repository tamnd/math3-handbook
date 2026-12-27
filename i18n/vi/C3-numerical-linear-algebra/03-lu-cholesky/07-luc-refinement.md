---
title: Tinh chỉnh lặp trong độ chính xác hỗn hợp
source: content/C3-numerical-linear-algebra/03-lu-cholesky/07-luc-refinement.md
source_hash: "1d01c51a"
translator: agent
reviewed_by: ""
---

C1 đã chứng minh rằng [[iterative-refinement|tinh chỉnh lặp]] hội tụ khi các hiệu chỉnh tính được tốt tới một độ chính xác tương đối cố định (@thm:dls-refinement). Nó cũng lưu ý rằng các nhân tử có thể đến từ một độ chính xác thấp hơn phần còn lại. Mục này làm cho nhận xét đó chính xác. Mục đích là tốc độ: phép phân tích tốn $\frac{2}{3} n^{3}$ flop, còn mỗi bước tinh chỉnh chỉ tốn $O(n^{2})$.

Độ chính xác đơn có đơn vị làm tròn $u_f = 2^{-24} \approx 6.0 \cdot 10^{-8}$ (@sec:bks-precision). LU trong độ chính xác đơn chạy nhanh khoảng gấp đôi trên hầu hết các bộ xử lý, và độ chính xác nửa trên phần cứng được xây dựng cho nó còn nhanh hơn nữa.

## Phương pháp

::: algorithm alg:luc-mixed-refinement (Tinh chỉnh với các nhân tử trong độ chính xác thấp)
1. phân tích $P A = L U$ trong độ chính xác $u_f$
2. giải $L U x_0 = P b$ trong độ chính xác $u_f$
3. với $k = 0, 1, 2, \dots$
4. | $r_k \leftarrow b - A x_k$ trong độ chính xác làm việc $u$
5. | giải $L U d_k = P r_k$ trong độ chính xác $u_f$
6. | $x_{k + 1} \leftarrow x_k + d_k$ trong độ chính xác làm việc $u$
:::

Hàm `Refine` của gói `lu` lấy $u_f$ là độ chính xác đơn và $u$ là độ chính xác kép. Nó làm tròn $A$ về độ chính xác đơn, phân tích nó với chọn trụ một phần trong độ chính xác đơn, và giữ $A$, $b$ và các bước lặp trong độ chính xác kép.

## Sự hội tụ

Định lý của C1 giả sử một phép cập nhật chính xác. Ở đây phép cập nhật được làm tròn trong độ chính xác làm việc, và định lý cần thêm một số hạng.

::: theorem thm:luc-mixed-refinement (Tinh chỉnh với một phép cập nhật không chính xác)
Cho $A$ khả nghịch, $Ax = b$, và cho $\lVert \cdot \rVert$ là một chuẩn toán tử. Giả sử ở mỗi bước, hiệu chỉnh tính được thỏa $(A + E_k) d_k = r_k + f_k$, trong đó $r_k = b - A x_k$ là phần dư chính xác, và phép cập nhật tính được là $x_{k + 1} = x_k + d_k + g_k$. Giả sử với mọi $k$
$$ \lVert A^{-1} E_k \rVert \le \eta < \tfrac{1}{2} , \qquad \lVert A^{-1} f_k \rVert \le \varphi , \qquad \lVert g_k \rVert \le \psi . $$
Khi đó các sai số $e_k = x_k - x$ thỏa
$$ \lVert e_{k + 1} \rVert \le \frac{\eta}{1 - \eta} \lVert e_k \rVert + \frac{\varphi}{1 - \eta} + \psi , \qquad \limsup_{k \to \infty} \lVert e_k \rVert \le \frac{\varphi + (1 - \eta) \psi}{1 - 2 \eta} . $$ {#eq:luc-mixed-refinement}
:::

::: proof
Đặt $F = A^{-1} E_k$, sao cho $A + E_k = A (I + F)$ với $\lVert F \rVert \le \eta < 1$. Theo chuỗi Neumann, $I + F$ khả nghịch và $\lVert (I + F)^{-1} \rVert \le 1/(1 - \eta)$. Chứng minh của @thm:dls-refinement cho thấy $e_k + d_k = (I + F)^{-1} A^{-1} (E_k e_k + f_k)$. Vì $e_{k + 1} = e_k + d_k + g_k$,
$$ \lVert e_{k + 1} \rVert \le \frac{\eta \lVert e_k \rVert + \varphi}{1 - \eta} + \psi . $$
Đặt $c = \eta/(1 - \eta)$ và $\beta = \varphi/(1 - \eta) + \psi$. Khi đó $c < 1$ vì $\eta < \frac{1}{2}$, và bằng quy nạp
$$ \lVert e_k \rVert \le c^{k} \lVert e_0 \rVert + \beta (1 + c + \dots + c^{k - 1}) . $$
Số hạng đầu tiến tới 0 và tổng tiến tới $\beta/(1 - c)$. Vì $1 - c = (1 - 2\eta)/(1 - \eta)$,
$$ \frac{\beta}{1 - c} = \Bigl( \frac{\varphi}{1 - \eta} + \psi \Bigr) \frac{1 - \eta}{1 - 2 \eta} = \frac{\varphi + (1 - \eta) \psi}{1 - 2 \eta} . $$
:::

::: lean thm:luc-mixed-refinement
:::

Bây giờ ta thay các độ lớn cho @alg:luc-mixed-refinement, theo chuẩn $\infty$.

- **Phép giải.** Việc làm tròn $A$ về độ chính xác đơn thay đổi mỗi phần tử một lượng tương đối không quá $u_f$. Theo @thm:dls-wilkinson trong độ chính xác $u_f$, phép giải với các nhân tử tính được là chính xác cho một ma trận $A + E_k$ với $\lvert E_k \rvert \le u_f \lvert A \rvert + \gamma_{3n}^{f} P^{\mathsf T} \lvert \hat{L} \rvert \lvert \hat{U} \rvert$, trong đó $\gamma^{f}$ là $\gamma$ của @sec:bks-model với $u_f$ thay cho $u$. Việc làm tròn $r_k$ về độ chính xác đơn là một thay đổi tương đối không quá $u_f$ ở mỗi phần tử, và nó có thể được chuyển vào $E_k$ theo cùng cách. Vậy $\eta \le c_n u_f \kappa_\infty(A)$, trong đó $c_n$ tăng theo $n$ và theo hệ số tăng trưởng $\rho_n$.
- **Phần dư.** Trong độ chính xác kép, phần dư tính được có sai số $\lvert f_k \rvert \le \gamma_{n + 1} (\lvert b \rvert + \lvert A \rvert \lvert x_k \rvert)$. Vì $x_k$ gần $x$ và $\lvert b \rvert \le \lvert A \rvert \lvert x \rvert$, số điều kiện theo thành phần của @def:cond-skeel cho $\varphi \approx 2 \gamma_{n + 1} \operatorname{cond}(A, x) \lVert x \rVert_\infty$.
- **Phép cập nhật.** Việc làm tròn tổng cho $\lvert g_k \rvert \le u \lvert x_{k + 1} \rvert$, nên $\psi \approx u \lVert x \rVert_\infty$.

Vậy phương pháp hội tụ khi $c_n u_f \kappa_\infty(A) < \frac{1}{2}$, điều mà với $n$ vừa phải đòi hỏi $u_f \kappa(A)$ nhỏ hơn 1 nhiều. Mỗi bước nhân sai số với nhiều nhất khoảng $c_n u_f \kappa(A)$. Giới hạn có độ lớn $2 \gamma_{n + 1} \operatorname{cond}(A, x) + u$ theo nghĩa tương đối. Đó là độ chính xác của một phép giải ổn định ngược trong độ chính xác kép, và nó không phụ thuộc vào $u_f$. Độ chính xác thấp chỉ quyết định sai số giảm nhanh tới mức nào và liệu nó có giảm hay không.

## Một thí nghiệm

Phép kiểm thử `TestRefine` dựng ba ma trận cấp 100 dưới dạng $A = H_1 \Sigma H_2$, với hai phép phản xạ Householder ngẫu nhiên $H_1$, $H_2$ và các giá trị kỳ dị từ 1 giảm xuống $10^{-2}$, $10^{-6}$ và $10^{-10}$, cách đều nhau trên thang lôgarit. Vậy $\kappa_2(A) = 10^{2}$, $10^{6}$ và $10^{10}$, trong khi $u_f \kappa_2(A)$ khoảng $6 \cdot 10^{-6}$, $0.06$ và 600. Nghiệm $x$ có các phần tử chuẩn tắc tiêu chuẩn. @fig:luc-refinement cho thấy các sai số tương đối $\lVert x_k - x \rVert_\infty / \lVert x \rVert_\infty$.

- Với $\kappa = 10^{2}$, các sai số là $9.2 \cdot 10^{-7}$, $1.6 \cdot 10^{-12}$ và $9.7 \cdot 10^{-16}$ sau 0, 1 và 2 bước, rồi nằm giữa $6 \cdot 10^{-16}$ và $1.1 \cdot 10^{-15}$.
- Với $\kappa = 10^{6}$, các sai số là $1.1 \cdot 10^{-3}$, $2.0 \cdot 10^{-7}$ và $3.8 \cdot 10^{-11}$, rồi nằm giữa $3 \cdot 10^{-12}$ và $8 \cdot 10^{-12}$.
- Với $\kappa = 10^{10}$, sai số bắt đầu ở 46, nên nghiệm trong độ chính xác đơn không có chữ số đúng nào. Sau mười bước, nó vẫn là 3.6.

Trong hai lần chạy đầu, mỗi bước thu được một thừa số khoảng $2 \cdot 10^{-6}$ và khoảng $2 \cdot 10^{-4}$. Cả hai đều nhỏ hơn $u_f \kappa_2(A)$, như cận của định lý cho phép. LU với chọn trụ một phần trong độ chính xác kép cho các sai số $1.7 \cdot 10^{-15}$ và $6.7 \cdot 10^{-12}$ trên cùng các hệ, nên tinh chỉnh đạt độ chính xác của độ chính xác kép với chi phí của một phép phân tích trong độ chính xác đơn. Trong lần chạy thứ ba, giả thiết $\eta < \frac{1}{2}$ không thỏa, và định lý không hứa hẹn gì. LU trong độ chính xác kép cho sai số $1.5 \cdot 10^{-7}$ ở đó.

::: figure fig:luc-refinement {fig=c3-luc-refinement width=0.85}
Sai số tương đối của tinh chỉnh với LU trong độ chính xác đơn và phần dư trong độ chính xác kép, theo bước $k$. Các ma trận có cấp 100 và $\kappa_2 = 10^{2}$ (màu nhấn), $10^{6}$ (màu đen) và $10^{10}$ (màu xám), và các sai số nằm trên thang lũy thừa của mười. Đường nét đứt là đơn vị làm tròn $u$ của độ chính xác kép.
:::

Với các ma trận vượt quá $1/u_f$, có một cách dùng tốt hơn cho các nhân tử trong độ chính xác thấp. Thay vì giải với $L U$, ta giải phương trình cho hiệu chỉnh bằng GMRES, với tiền điều kiện $L U$. Khi đó tinh chỉnh hội tụ với $\kappa(A)$ lớn hơn nhiều, như Carson và Higham đã chỉ ra với ba độ chính xác [@carsonhigham2018]. Chương 11 quay lại vấn đề này sau khi đã phân tích GMRES.

::: check chk:luc-refinement
1. Trong @thm:luc-mixed-refinement, giới hạn của sai số là bao nhiêu với $\eta = \frac{1}{4}$, $\varphi = 10^{-15}$ và $\psi = 10^{-16}$?
2. Với LU trong độ chính xác nửa, $u_f = 2^{-11} \approx 4.9 \cdot 10^{-4}$. Có thể kỳ vọng tinh chỉnh hội tụ tới khoảng $\kappa(A)$ nào?
3. Vì sao giới hạn của tinh chỉnh không phụ thuộc vào $u_f$?
:::
