---
title: Các phương pháp dùng hai không gian Krylov
source: content/C3-numerical-linear-algebra/11-gmres/07-gmr-bicg.md
source_hash: "f49fadd3"
translator: agent
reviewed_by: ""
---

Theo @thm:gmr-faber-manteuffel, một phương pháp cho ma trận tổng quát có hệ thức truy hồi ngắn không thể cực tiểu hóa một chuẩn của sai số. Các phương pháp của mục này từ bỏ cực tiểu. Chúng dùng một không gian Krylov thứ hai, dựng bằng $A^{\mathsf T}$, để giữ các hệ thức truy hồi ba số hạng.

## Song trực giao hóa Lanczos

Cho $v_1$ và $w_1$ thỏa mãn $w_1^{\mathsf T} v_1 \ne 0$. **Song trực giao hóa Lanczos** dựng $v_j \in \mathcal{K}_j(A, v_1)$ và $w_j \in \mathcal{K}_j(A^{\mathsf T}, w_1)$ với $w_i^{\mathsf T} v_j = 0$ khi $i \ne j$. Mỗi $v_{j + 1}$ mới là $A v_j$ trừ đi các bội của $v_j$ và $v_{j - 1}$, và mỗi $w_{j + 1}$ là $A^{\mathsf T} w_j$ trừ đi các bội của $w_j$ và $w_{j - 1}$. Các số hạng cũ hơn triệt tiêu: với $i < j - 1$, $w_i^{\mathsf T} A v_j = (A^{\mathsf T} w_i)^{\mathsf T} v_j = 0$, vì $A^{\mathsf T} w_i$ là một tổ hợp của $w_1, \dots, w_{i + 1}$. Như trong hệ thức Arnoldi (@thm:arn-arnoldi-relation),
$$ A V_k = V_{k + 1} \tilde{T}_k , $$ {#eq:gmr-two-sided}
với $\tilde{T}_k$ ba đường chéo, giờ không đối xứng. Các cột của $V_k$ không trực giao. Quá trình đổ vỡ khi $w_{j + 1}^{\mathsf T} v_{j + 1} = 0$ trong khi không vectơ nào bằng 0. Các phiên bản nhìn trước vượt qua phần lớn các đổ vỡ như vậy [@freund1991].

## BiCG

::: definition def:gmr-bicg (BiCG)
Cho $\tilde{r}_0$ thỏa mãn $\tilde{r}_0^{\mathsf T} r_0 \ne 0$. **Phương pháp gradient song liên hợp**, BiCG, lấy $x_k \in x_0 + \mathcal{K}_k(A, r_0)$ với $r_k \perp \mathcal{K}_k(A^{\mathsf T}, \tilde{r}_0)$.
:::

::: lean def:gmr-bicg
:::

Với $A$ đối xứng xác định dương và $\tilde{r}_0 = r_0$, đây là phương pháp gradient liên hợp. Trong trường hợp tổng quát, nó lấy $x_k = x_0 + V_k y$ với $T_k y = \beta e_1$, phương pháp tương tự của FOM. Các hệ thức truy hồi ghép đôi của phương pháp gradient liên hợp vẫn dùng được [@fletcher1976].

::: algorithm alg:gmr-bicg (BiCG)
1. $r_0 \leftarrow b - A x_0$; chọn $\tilde{r}_0$, thường là $\tilde{r}_0 = r_0$; $\ p_0 \leftarrow r_0$, $\tilde{p}_0 \leftarrow \tilde{r}_0$
2. với $k = 0, 1, \dots$
3. | $\alpha_k \leftarrow \tilde{r}_k^{\mathsf T} r_k / \tilde{p}_k^{\mathsf T} A p_k$
4. | $x_{k + 1} \leftarrow x_k + \alpha_k p_k$, $\ r_{k + 1} \leftarrow r_k - \alpha_k A p_k$, $\ \tilde{r}_{k + 1} \leftarrow \tilde{r}_k - \alpha_k A^{\mathsf T} \tilde{p}_k$
5. | $\beta_k \leftarrow \tilde{r}_{k + 1}^{\mathsf T} r_{k + 1} / \tilde{r}_k^{\mathsf T} r_k$
6. | $p_{k + 1} \leftarrow r_{k + 1} + \beta_k p_k$, $\ \tilde{p}_{k + 1} \leftarrow \tilde{r}_{k + 1} + \beta_k \tilde{p}_k$
:::

Một bước tốn một phép nhân với $A$, một phép nhân với $A^{\mathsf T}$, và khoảng $14 n$ phép toán. BiCG có thể hỏng theo hai cách: $\tilde{r}_k^{\mathsf T} r_k = 0$, một đổ vỡ của phép song trực giao hóa, hoặc $\tilde{p}_k^{\mathsf T} A p_k = 0$, khi $T_{k + 1}$ suy biến và bước lặp Galerkin $x_{k + 1}$ không tồn tại. Gần một điểm như vậy, phần dư có thể tăng lên nhiều lần.

## QMR, CGS và BiCGSTAB

QMR, **phương pháp phần dư tựa cực tiểu** của Freund và Nachtigal, xử lý @eq:gmr-two-sided như GMRES xử lý hệ thức Arnoldi [@freund1991]. Nó lấy $x_k = x_0 + V_k y_k$, trong đó $y_k$ cực tiểu hóa tựa phần dư $\lVert \beta e_1 - \tilde{T}_k y \rVert$. Các phép quay và phép cập nhật là của MINRES, nên hệ thức truy hồi ngắn. Với $v_j$ có chuẩn 1, $\lVert V_{k + 1} \rVert \le \sqrt{k + 1}$, nên
$$ \lVert r_k \rVert \le \sqrt{k + 1} \, \min_y \lVert \beta e_1 - \tilde{T}_k y \rVert . $$
Tựa phần dư không tăng, và phần dư thật trơn trong thực hành.

::: algorithm alg:gmr-qmr (QMR không nhìn trước)
1. $\gamma_1 \leftarrow \lVert r_0 \rVert$, $v_1 \leftarrow r_0 / \gamma_1$, $w_1 \leftarrow v_1$, $d_0 = d_{-1} \leftarrow 0$
2. với $k = 1, 2, \dots$
3. | nếu $w_k^{\mathsf T} v_k = 0$, dừng: đổ vỡ
4. | một bước của phép song trực giao hóa: cột $k$ của $\tilde{T}_k$, và $v_{k + 1}$, $w_{k + 1}$ có chuẩn 1
5. | các dòng 4 đến 6 của @alg:gmr-minres, với cột $k$ của $\tilde{T}_k$ thay cho $(\beta_{k - 1}, \alpha_k, \beta_k)$
:::

Một bước tốn một phép nhân với $A$ và một với $A^{\mathsf T}$. Hàm Go `QMR` theo đúng các dòng này và trả về các tựa phần dư $\lvert \gamma_{k + 1} \rvert$.

BiCG cần $A^{\mathsf T}$, mà có thể không có sẵn. Phần dư của nó là $\varphi_k(A) r_0$ với một đa thức $\varphi_k \in \mathcal{P}_k^0$, và các hệ số của nó chỉ dùng các tích trong $\tilde{r}_0^{\mathsf T} q(A) r_0$, trong đó $q$ là tích của hai đa thức BiCG. CGS của Sonneveld tính trực tiếp $\varphi_k(A)^2 r_0$, với hai phép nhân với $A$ mỗi bước [@sonneveld1989]. Nó thường hội tụ nhanh gấp đôi BiCG, nhưng nó cũng bình phương các chỗ nhô lên. **BiCGSTAB** của van der Vorst thay vào đó lấy $r_k = \psi_k(A) \varphi_k(A) r_0$, trong đó $\psi_k(z) = (1 - \omega_1 z) \cdots (1 - \omega_k z)$ và mỗi $\omega_j$ cực tiểu hóa phần dư của bước của nó [@vandervorst1992].

::: algorithm alg:gmr-bicgstab (BiCGSTAB)
1. $r_0 \leftarrow b - A x_0$, $\hat{r} \leftarrow r_0$, $p_0 \leftarrow r_0$
2. với $k = 0, 1, \dots$
3. | $v \leftarrow A p_k$, $\ \alpha \leftarrow \hat{r}^{\mathsf T} r_k / \hat{r}^{\mathsf T} v$, $\ s \leftarrow r_k - \alpha v$
4. | $t \leftarrow A s$, $\ \omega \leftarrow t^{\mathsf T} s / t^{\mathsf T} t$
5. | $x_{k + 1} \leftarrow x_k + \alpha p_k + \omega s$, $\ r_{k + 1} \leftarrow s - \omega t$
6. | $\beta \leftarrow (\hat{r}^{\mathsf T} r_{k + 1} / \hat{r}^{\mathsf T} r_k)(\alpha / \omega)$, $\ p_{k + 1} \leftarrow r_{k + 1} + \beta (p_k - \omega v)$
:::

@fig:gmr-bicg so sánh bốn phương pháp trên một bài toán. Để giảm phần dư đi một thừa số $10^{-6}$, GMRES cần 46 phép nhân và BiCGSTAB cần 76. QMR và BiCG mỗi phương pháp cần từ 100 đến 110; con số chính xác phụ thuộc vào cách làm tròn của máy. Phần dư BiCG tăng lên trên $300 \lVert b \rVert$ trước khi giảm, và QMR theo cùng xu hướng đó với những bước nhảy nhỏ hơn nhiều. GMRES dùng ít phép nhân nhất, nhưng bộ nhớ và khối lượng công việc của nó tăng theo $k$.

::: figure fig:gmr-bicg {fig=c3-gmr-bicg width=0.85}
BiCG, QMR, BiCGSTAB và GMRES đầy đủ trên ma trận đối lưu-khuếch tán của lưới $20 \times 20$ với $w = 20$, theo số phép nhân với $A$ hoặc $A^{\mathsf T}$. Với QMR, đường cong là phần dư thật.
:::

## Cách chọn

- Đối xứng xác định dương: phương pháp gradient liên hợp.
- Đối xứng không xác định: MINRES.
- Không đối xứng, hội tụ nhanh hoặc đủ bộ nhớ: GMRES, lựa chọn an toàn nhất.
- Không đối xứng, chậm, ít bộ nhớ: GMRES($m$), BiCGSTAB hoặc QMR. Không phương pháp nào trong số đó thắng trên mọi bài toán; Nachtigal, Reddy và Trefethen đã chỉ ra điều này cho GMRES, CGN và CGS [@nachtigal1992].

Bộ tiền điều kiện quan trọng hơn việc chọn giữa các phương pháp này (C1, @sec:itm-preconditioning).

## GMRES trong dấu phẩy động

Với Gram-Schmidt cải biên, các vectơ Arnoldi mất tính trực giao, như các vectơ Lanczos (@sec:arn-finite). Với GMRES điều này không gây hại. Cho $\varepsilon_{\mathrm{mach}}$ là epsilon máy.

::: theorem thm:gmr-mgs-stable (Paige, Rozložník và Strakoš) {lean="none: một phát biểu về sai số làm tròn trong dấu phẩy động với một đa thức pi(n) không xác định, và cuốn sách không có mô hình dấu phẩy động trong Lean"}
Cho $A$ khả nghịch với $\varepsilon_{\mathrm{mach}} \, \kappa(A) \, n^{c}$ đủ nhỏ với một hằng số $c$ vừa phải. GMRES với Gram-Schmidt cải biên trong dấu phẩy động tính được, ở một bước $k \le n$ nào đó, một $x_k$ có sai số ngược theo chuẩn
$$ \frac{\lVert b - A x_k \rVert}{\lVert b \rVert + \lVert A \rVert \lVert x_k \rVert} \le \pi(n) \, \varepsilon_{\mathrm{mach}} , $$
trong đó $\pi(n)$ là một đa thức bậc thấp theo $n$.
:::

Vậy MGS-GMRES ổn định ngược [@paige2006]. Tính trực giao chỉ mất khi sai số ngược đã đạt mức làm tròn. Cho đến lúc đó, phần dư thật bám theo $\lvert \gamma_{k + 1} \rvert$. Sau đó, $\lvert \gamma_{k + 1} \rvert$ tiếp tục giảm, nhưng phần dư thật ở lại mức $\varepsilon_{\mathrm{mach}} \lVert A \rVert \lVert x \rVert$.

::: check chk:gmr-bicg
1. Vì sao các số hạng với $w_i$, $i < j - 1$, biến mất khỏi phép song trực giao hóa?
2. Nêu tên hai kiểu đổ vỡ của BiCG.
3. Vì sao BiCGSTAB không cần phép nhân nào với $A^{\mathsf T}$?
:::
