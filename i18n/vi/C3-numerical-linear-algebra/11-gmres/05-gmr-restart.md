---
title: Khởi động lại và các hệ thức truy hồi ngắn
source: content/C3-numerical-linear-algebra/11-gmres/05-gmr-restart.md
source_hash: "232683f6"
translator: agent
reviewed_by: ""
---

Bước $k$ của GMRES cần cả $k$ vectơ cơ sở, và $k$ bước tốn khoảng $2 n k^2$ phép toán. Với một ma trận lớn và sự hội tụ chậm, điều này là quá nhiều, nên trong thực hành người ta khởi động lại.

::: definition def:gmr-restarted (GMRES khởi động lại)
**GMRES khởi động lại**, hay GMRES($m$), chạy $m$ bước của GMRES từ $x_0$, thay $x_0$ bằng $x_m$, và lặp lại. Mỗi $m$ bước lập thành một chu kỳ.
:::

::: lean def:gmr-restarted
:::

Bộ nhớ là $m + 1$ vectơ, và một chu kỳ tốn khoảng $2 n m^2$ phép toán ngoài $m$ phép nhân. Phần dư vẫn không tăng, vì mỗi chu kỳ bắt đầu từ bước lặp cuối. Nhưng mỗi chu kỳ quên không gian Krylov của chu kỳ trước, và phương pháp có thể đình trệ.

::: proposition prop:gmr-stagnation (Đình trệ trên phép dịch vòng) {lean="none: phát biểu cần các không gian Krylov của phép dịch vòng với mọi k < n và quá trình chạy của GMRES(m) qua các lần khởi động lại, một phép tính dài trên chỉ số chưa được làm ở đây"}
Cho $S$ là phép dịch vòng cấp $n$, với $S e_j = e_{j + 1}$ cho $j < n$ và $S e_n = e_1$, và cho $b = e_1$, $x_0 = 0$. Khi đó GMRES có $r_k = e_1$ với $k < n$ và $r_n = 0$. GMRES($m$) với $m < n$ không bao giờ thay đổi $x_0$.
:::

::: proof
$\mathcal{K}_k(S, e_1)$ được sinh bởi $e_1, \dots, e_k$, nên $S \mathcal{K}_k$ được sinh bởi $e_2, \dots, e_{k + 1}$. Với $k < n$, không gian này trực giao với $b = e_1$. Vậy $S x$ tốt nhất là 0, $x_k = 0$ và $r_k = e_1$. Tại $k = n$, $S \mathcal{K}_n = \mathbb{R}^n$ và $r_n = 0$. Một chu kỳ của GMRES($m$) kết thúc với $x_m = 0$, nên chu kỳ tiếp theo bắt đầu từ cùng một điểm.
:::

Mọi trị riêng của $S$ là căn bậc $n$ của đơn vị. Với $\deg p < n$, trung bình của $p$ trên các căn bậc $n$ của đơn vị là $p(0) = 1$, nên mọi $p \in \mathcal{P}_k^0$ với $k < n$ có $\max \lvert p(\lambda_i) \rvert \ge 1$. Ở đây cận bằng trị riêng là sát, và $S$ thậm chí là chuẩn tắc.

@fig:gmr-restart cho thấy một trường hợp điển hình. Ma trận là $h^2$ nhân với ma trận sai phân trung tâm của $-\Delta u + w (u_x + u_y)$ trên lưới $30 \times 30$, $n = 900$. Để giảm phần dư đi một thừa số $10^{-6}$, GMRES đầy đủ cần 77 phép nhân, GMRES(20) cần 127, GMRES(10) cần 189 và GMRES(5) cần 244. Các số đếm này bỏ qua một phép nhân mỗi chu kỳ dùng để lập phần dư mới. GMRES đầy đủ lưu 78 vectơ và GMRES(5) lưu 6. $m$ tốt nhất cân bằng bộ nhớ và việc trực giao hóa với các phép nhân, và nó phụ thuộc vào bài toán; một $m$ nhỏ hơn đôi khi còn nhanh hơn.

::: figure fig:gmr-restart {fig=c3-gmr-restart width=0.85}
GMRES($m$) với $m = 5, 10, 20$ và GMRES đầy đủ trên ma trận đối lưu-khuếch tán của lưới $30 \times 30$ với $w = 5$, theo số phép nhân với $A$. Số đếm bỏ qua một phép nhân mỗi chu kỳ dùng để lập phần dư mới. Các nhãn nằm ở chỗ mỗi đường cong đạt $10^{-6}$.
:::

## Phương pháp trực giao hóa đầy đủ

Một cách thứ hai để chọn $x_k \in x_0 + \mathcal{K}_k$ là điều kiện Galerkin $r_k \perp \mathcal{K}_k$.

::: definition def:gmr-fom (Phương pháp trực giao hóa đầy đủ)
**Phương pháp trực giao hóa đầy đủ**, FOM, lấy $x_k = x_0 + V_k y_k$ với $H_k y_k = \beta e_1$, khi $H_k$ khả nghịch.
:::

::: lean def:gmr-fom
:::

Khi đó $V_k^{\mathsf T} r_k = \beta e_1 - H_k y_k = 0$ theo @eq:gmr-residual. FOM là phương pháp tương tự của phương pháp gradient liên hợp cho Arnoldi, và với $A$ đối xứng xác định dương nó chính là phương pháp gradient liên hợp. Chuẩn phần dư của nó là $h_{k + 1, k} \lvert e_k^{\mathsf T} y_k \rvert$, và nó liên hệ với GMRES qua các côsin của @prop:gmr-givens-residual [@saad2003]:
$$ \lVert r_k^{\mathrm{F}} \rVert = \frac{\lVert r_k^{\mathrm{G}} \rVert}{\lvert c_k \rvert} , \qquad \lvert c_k \rvert = \Bigl( 1 - \frac{\lVert r_k^{\mathrm{G}} \rVert^2}{\lVert r_{k - 1}^{\mathrm{G}} \rVert^2} \Bigr)^{1/2} . $$ {#eq:gmr-fom}
Khi GMRES đình trệ, $c_k = 0$, $H_k$ suy biến và FOM không có bước lặp. Khi GMRES tiến tốt, hai phương pháp gần nhau. Vậy FOM có thể chạy trên các phép quay của GMRES và theo dõi $\lvert \gamma_{k + 1} / c_k \rvert$.

::: algorithm alg:gmr-fom (FOM)
1. $r_0 \leftarrow b - A x_0$, $\gamma_1 \leftarrow \lVert r_0 \rVert$, $v_1 \leftarrow r_0 / \gamma_1$
2. với $k = 1, 2, \dots$
3. | các dòng 3 đến 5 của @alg:gmr-gmres
4. | nếu $c_k \ne 0$ và $\lvert \gamma_{k + 1} \rvert \le \mathrm{tol} \cdot \lVert b \rVert \, \lvert c_k \rvert$, thoát khỏi vòng lặp
5. giải $H_k y = \gamma_1 e_1$, $x_k \leftarrow x_0 + V_k y$
:::

Hàm Go `FOM` trả về các chuẩn phần dư $h_{k + 1, k} \lvert e_k^{\mathsf T} y_k \rvert$, và phép kiểm thử `TestFOM` kiểm tra @eq:gmr-fom.

## Các hệ thức truy hồi ngắn

Phương pháp gradient liên hợp dùng ba số hạng và lưu vài vectơ, vậy mà nó tối ưu. Có một phương pháp như vậy cho mọi ma trận không? Faber và Manteuffel đã trả lời là không [@faber1984]. Cho $d(A)$ là bậc của đa thức tối tiểu của $A$, và cho $A^{\dagger}$ là toán tử liên hợp của $A$ đối với một tích trong $\langle \cdot , \cdot \rangle$ trên $\mathbb{C}^n$.

::: theorem thm:gmr-faber-manteuffel (Faber và Manteuffel) {lean="none: phát biểu nói về các hệ thức truy hồi có độ dài cho trước với mọi vectơ xuất phát, mà bài chỉ định nghĩa không hình thức"}
Cho $s \ge 0$. Xét các bước lặp cực tiểu hóa sai số trong chuẩn của $\langle \cdot , \cdot \rangle$ trên $x_0 + \mathcal{K}_k(A, r_0)$. Chúng thỏa mãn một hệ thức truy hồi có $s + 2$ số hạng với mọi $r_0$ khi và chỉ khi $d(A) \le s + 2$ hoặc $A^{\dagger} = q(A)$ với một đa thức $q$ bậc không quá $s$.
:::

Với $s = 1$, điều kiện thứ hai nói rằng $A^{\dagger} = \alpha A + \gamma I$. Trong tích trong Euclid, điều này có nghĩa là $A$ chuẩn tắc với các trị riêng nằm trên một đường thẳng, chẳng hạn một bội đã dịch của một ma trận Hermite. Với một ma trận không đối xứng tổng quát, ta phải chọn: tối ưu với các hệ thức truy hồi dài, như GMRES, hoặc các hệ thức truy hồi ngắn không có cực tiểu, như các phương pháp của @sec:gmr-bicg [@liesen2013].

::: check chk:gmr-restart
1. Vì sao GMRES($m$) không bao giờ di chuyển trên phép dịch vòng khi $m < n$?
2. Điều gì xảy ra với FOM khi GMRES đình trệ?
3. Định lý Faber-Manteuffel nói gì với một ma trận không chuẩn tắc?
:::
