---
title: Bài tập
source: content/A2-advanced-linear-algebra/11-tensor-products/exercises.md
source_hash: "56575def"
translator: agent
reviewed_by: ""
---

::: exercise exr:tp-coordinates {level=1}
Trong $F^2 \otimes F^3$ cho $e_1, e_2$ và $f_1, f_2, f_3$ là các cơ sở chuẩn tắc.

1. Viết $(e_1 + 2e_2) \otimes (f_1 - f_3)$ trong cơ sở $e_i \otimes f_j$, và dưới dạng một bảng hệ số cỡ $2 \times 3$.
2. Viết $t = 2\, e_1 \otimes f_1 + e_1 \otimes f_2 + 4\, e_2 \otimes f_1 + 2\, e_2 \otimes f_2$ thành một tensor thuần $v \otimes w$.
3. $e_1 \otimes f_1 + e_1 \otimes f_2 + e_2 \otimes f_2$ có phải là một tensor thuần không?
:::

::: exercise exr:tp-complexify {level=1}
Cho $R = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$ với $0 < \theta < \pi$.

1. Chứng minh rằng $u = (1, -i)$ là một vectơ riêng của $R_{\mathbb{C}}$, và tìm trị riêng của nó.
2. Viết $u = x + iy$ với $x$ và $y$ thực, và kiểm tra các công thức @eq:tp-real-plane.
3. Ở đây @prop:tp-real-plane cho mặt phẳng nào, và ma trận của $R$ trong cơ sở $x, y$ là gì?
:::

::: exercise exr:tp-strassen-expand {level=1}
Khai triển $M_1 + M_4 - M_5 + M_7$, $M_2 + M_4$ và $M_1 - M_2 + M_3 + M_6$ từ @eq:tp-strassen-products, với phần tử của $A$ ở bên trái trong mỗi số hạng. Kiểm tra rằng chúng là các phần tử $C_{11}$, $C_{21}$ và $C_{22}$ của $AB$.
:::

::: exercise exr:tp-rank-2x2 {level=2}
Một tensor trong $F^2 \otimes F^2$ có dạng $t = \sum_{i, j} t_{ij}\, e_i \otimes e_j$.

1. Chứng minh rằng $t$ có hạng 1 đúng khi $t \ne 0$ và $t_{11} t_{22} - t_{12} t_{21} = 0$.
2. Tìm hạng của $e_1 \otimes e_2 - e_2 \otimes e_1$ và của $2\, e_1 \otimes e_1 + 6\, e_1 \otimes e_2 + e_2 \otimes e_1 + 3\, e_2 \otimes e_2$, và viết mỗi tensor thành tổng của đúng chừng ấy tensor thuần.
3. Trên trường $\mathbb{F}_2$ có hai phần tử, $\mathbb{F}_2^2 \otimes \mathbb{F}_2^2$ có 16 phần tử. Có bao nhiêu phần tử trong số đó là tensor thuần?
:::

::: exercise exr:tp-kronecker-eigen {level=2}
1. Cho $A = \begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix}$ và $B = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$. Tìm các trị riêng của $A \otimes B$ và của $A \otimes I_2 + I_2 \otimes B$. $A \otimes B$ có khả nghịch không?
2. Cho $L$ là ma trận cỡ $n \times n$ với 2 trên đường chéo, $-1$ ở các vị trí kề đường chéo và 0 ở những chỗ khác. Các trị riêng của nó là $2 - 2\cos\bigl(k\pi/(n+1)\bigr)$ với $k = 1, \dots, n$. Ma trận $L \otimes I_n + I_n \otimes L$ là toán tử Laplace rời rạc trên một lưới $n \times n$ điểm. Tìm các trị riêng của nó, và trị riêng nhỏ nhất của nó khi $n = 3$.
:::

::: exercise exr:tp-sylvester-solve {level=2}
Cho $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$ và $C = \begin{bmatrix} 3 & 4 \\ 3 & 4 \end{bmatrix}$.

1. Với $B = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$, viết ma trận cỡ $4 \times 4$ của hệ @eq:tp-sylvester và giải $AX + XB = C$.
2. Với $B' = \begin{bmatrix} -1 & 0 \\ 0 & 5 \end{bmatrix}$, chứng minh rằng $AX + XB' = C$ có vô số nghiệm, và tìm một ma trận $C'$ sao cho $AX + XB' = C'$ vô nghiệm. Giải thích cả hai điều này bằng @cor:tp-sylvester.
:::

::: exercise exr:tp-distributive {level=2}
Cho $V_1$, $V_2$ và $W$ hữu hạn chiều.

1. Chứng minh đẳng cấu thứ tư của @thm:tp-isomorphisms: có đúng một ánh xạ tuyến tính $\psi : (V_1 \oplus V_2) \otimes W \to (V_1 \otimes W) \oplus (V_2 \otimes W)$ với $\psi((v_1 + v_2) \otimes w) = (v_1 \otimes w, v_2 \otimes w)$, và nó là một đẳng cấu. (Viết $v_1 + v_2$ cho phần tử $(v_1, v_2)$ của $V_1 \oplus V_2$.)
2. Suy ra rằng $F^k \otimes W$ đẳng cấu với tổng trực tiếp của $k$ bản sao của $W$.
:::

::: exercise exr:tp-unique {level=2}
Cho $(T, \otimes)$ và $(T', \otimes')$ là hai tích tensor của $V$ và $W$, và cho $\varphi : T \to T'$ và $\psi : T' \to T$ là các ánh xạ tuyến tính với $\varphi(v \otimes w) = v \otimes' w$ và $\psi(v \otimes' w) = v \otimes w$.

1. Áp dụng tính chất phổ dụng của $T$ cho chính ánh xạ song tuyến tính $\otimes$, và suy ra rằng $\psi \circ \varphi$ là ánh xạ đồng nhất của $T$.
2. Chứng minh rằng $\varphi$ là một đẳng cấu, điều này hoàn tất phần 2 của @thm:tp-universal.
:::

::: exercise exr:tp-rank-matrix {level=2}
Chứng minh chi tiết @prop:tp-rank-matrix.

1. Nếu $t$ là tổng của $r$ tensor thuần, chứng minh rằng ma trận hệ số $C$ của nó có hạng nhiều nhất là $r$.
2. Nếu $\operatorname{rank} C = r$, dùng một cơ sở của không gian cột của $C$ để viết $t$ thành tổng của $r$ tensor thuần.
:::

::: exercise exr:tp-associative {level=2}
Chứng minh đẳng cấu thứ hai của @thm:tp-isomorphisms.

1. Với $w \in W$ cố định, tìm một ánh xạ tuyến tính $L_w : U \otimes V \to U \otimes (V \otimes W)$ với $L_w(u \otimes v) = u \otimes (v \otimes w)$.
2. Chứng minh rằng $(x, w) \mapsto L_w(x)$ là song tuyến tính trên $(U \otimes V) \times W$, và suy ra một ánh xạ tuyến tính $\alpha$ với $\alpha((u \otimes v) \otimes w) = u \otimes (v \otimes w)$.
3. Dùng cơ sở để chứng minh rằng $\alpha$ là một đẳng cấu.
:::

::: exercise exr:tp-complexify-basis {level=2}
Chứng minh chi tiết @prop:tp-complex-basis: chứng minh rằng $x$ và $y$ trong phần 1 là duy nhất, rằng các tensor $1 \otimes e_k$ độc lập trên $\mathbb{C}$, và rằng ma trận của $T_{\mathbb{C}}$ là ma trận của $T$.
:::

::: exercise exr:tp-kronecker-eigen-proof {level=2}
Hoàn tất chứng minh của @prop:tp-kronecker-eigen. Chứng minh rằng $R \otimes R'$ là ma trận tam giác trên với các phần tử đường chéo $\lambda_i \mu_k$, và rằng cùng phép đồng dạng đó biến $A \otimes I_m + I_n \otimes B$ thành một ma trận tam giác trên với các phần tử đường chéo $\lambda_i + \mu_k$.
:::

::: exercise exr:tp-trace-cyclic {level=2}
Cho $V$ và $W$ hữu hạn chiều, $T : V \to W$ và $S : W \to V$.

1. Cho $T = \Phi(\alpha \otimes w)$ và $S = \Phi(\gamma \otimes v)$ với $\alpha \in V^{*}$, $w \in W$, $\gamma \in W^{*}$ và $v \in V$. Tính $ST$ và $TS$ dưới dạng ảnh qua $\Phi$, và dùng @prop:tp-trace-contraction để chứng minh rằng $\operatorname{tr}(ST) = \operatorname{tr}(TS)$.
2. Suy ra $\operatorname{tr}(ST) = \operatorname{tr}(TS)$ với mọi $S$ và $T$.
3. Chứng minh rằng $\operatorname{tr}(ABC) = \operatorname{tr}(CAB)$ với các ma trận vuông, và tìm các ma trận cỡ $2 \times 2$ với $\operatorname{tr}(ABC) \ne \operatorname{tr}(BAC)$.
:::

::: exercise exr:tp-sym-alt {level=2}
Cho $V$ có cơ sở $e_1, \dots, e_n$ trên một trường trong đó $2 \ne 0$, và cho $\sigma : V \otimes V \to V \otimes V$ là phép hoán đổi $v \otimes w \mapsto w \otimes v$. Cho $\mathrm{Sym}$ là tập các tensor với $\sigma t = t$ và $\mathrm{Alt}$ là tập các tensor với $\sigma t = -t$.

1. Chứng minh rằng $V \otimes V = \mathrm{Sym} \oplus \mathrm{Alt}$.
2. Chứng minh rằng các tensor $e_i \otimes e_j + e_j \otimes e_i$ với $i \le j$ lập thành một cơ sở của $\mathrm{Sym}$ và các tensor $e_i \otimes e_j - e_j \otimes e_i$ với $i < j$ lập thành một cơ sở của $\mathrm{Alt}$. Tìm hai số chiều đó.
3. Qua @eq:tp-matrices, những ma trận nào tương ứng với $\mathrm{Sym}$ và với $\mathrm{Alt}$?
4. Trên $\mathbb{F}_2$, chứng minh rằng $e_1 \otimes e_1$ nằm trong cả hai tập. Phần nào của chứng minh phần 1 không còn đúng?
:::

::: exercise exr:tp-strassen-speed {level=2 compute=true}
Phép thử `TestCrossover` trong `examples/A2/strassen` đo `Plain` và `Strassen` và in một dòng cho mỗi kích thước. Hãy chạy nó trên máy tính của bạn bằng `STRASSEN_TIMES=1 GOMAXPROCS=1 go test -run TestCrossover -v ./A2/strassen/` từ thư mục `examples`.

1. Tìm kích thước mà từ đó tích Strassen nhanh hơn trên máy tính của bạn, và so sánh với @fig:tp-strassen-speed.
2. Đổi ngưỡng cắt từ 64 thành 16, 32, 128 và 256, rồi lặp lại. Ngưỡng cắt nào tốt nhất tại $n = 1024$?
3. Sửa các hàm `add` và `sub` để chúng ghi vào một ma trận mà bạn cấp phát một lần cho mỗi tầng, rồi đo lại.
:::

::: exercise exr:tp-lean-finrank {level=2 lean=true}
Trong Mathlib, tích tensor của hai module là `TensorProduct R M N`, viết là `M ⊗[R] N`. Định lý `Module.finrank_tensorProduct` nói rằng `finrank` của một tích tensor là tích của hai giá trị `finrank`, và `Module.finrank_fin_fun` nói rằng `finrank R (Fin n → R) = n`.

1. Phát biểu và chứng minh trong Lean rằng `Module.finrank ℚ ((Fin 2 → ℚ) ⊗[ℚ] (Fin 3 → ℚ)) = 6`.
2. Giải thích phần nào của @thm:tp-basis được kiểm tra bởi điều này, và phần nào thì không.
:::

::: lean exr:tp-lean-finrank
:::

::: exercise exr:tp-lean-trace {level=3 lean=true}
Trong Mathlib, `A ⊗ₖ B` là tích Kronecker của các ma trận (sau `open scoped Kronecker`), được đánh chỉ số bởi các cặp, và `Matrix.trace_kronecker` là quy tắc 4 của @prop:tp-kronecker-rules.

1. Tìm `Matrix.trace_kronecker` và `Matrix.det_kronecker` trong Mathlib và so sánh các phát biểu của chúng với @prop:tp-kronecker-rules và @prop:tp-kronecker-det. Vì sao `det_kronecker` cần một vành giao hoán còn `trace_kronecker` thì không?
2. Chứng minh `Matrix.trace (A ⊗ₖ B) = Matrix.trace A * Matrix.trace B` cho các ma trận vuông trên một vành giao hoán mà không dùng `trace_kronecker`. (Các bổ đề `Matrix.kronecker_apply`, `Fintype.sum_prod_type` và `Finset.sum_mul_sum` sẽ giúp ích.)
:::

::: lean exr:tp-lean-trace
:::

::: exercise exr:tp-rank-r-vs-c {level=3}
Cho $t = e_1 \otimes e_1 \otimes e_1 - e_1 \otimes e_2 \otimes e_2 - e_2 \otimes e_1 \otimes e_2 - e_2 \otimes e_2 \otimes e_1$ trong $\mathbb{R}^2 \otimes \mathbb{R}^2 \otimes \mathbb{R}^2$. Viết $t = e_1 \otimes S_1 + e_2 \otimes S_2$, trong đó $S_1, S_2 \in \mathbb{R}^2 \otimes \mathbb{R}^2$ được đọc như các ma trận cỡ $2 \times 2$ theo @eq:tp-matrices.

1. Kiểm tra rằng $t = (e_1 + e_2) \otimes e_1 \otimes e_1 + (e_2 - e_1) \otimes e_2 \otimes e_2 - e_2 \otimes (e_1 + e_2) \otimes (e_1 + e_2)$, nên hạng của $t$ trên $\mathbb{R}$ nhiều nhất là 3.
2. Tìm $\det(sS_1 + uS_2)$ với $s$ và $u$ thực.
3. Giả sử $t = a_1 \otimes M_1 + a_2 \otimes M_2$ với $a_k \in \mathbb{R}^2$ và các ma trận $M_k$ có hạng nhiều nhất là 1. Tìm $(s, u) \ne (0, 0)$ thực sao cho $sS_1 + uS_2$ là một bội của $M_2$, và suy ra một mâu thuẫn với phần 2. Kết luận rằng $t$ có hạng 3 trên $\mathbb{R}$.
4. Với $z = e_1 + i e_2$ và $\bar z = e_1 - i e_2$ trong $\mathbb{C}^2$, chứng minh rằng $t = \tfrac12\, z \otimes z \otimes z + \tfrac12\, \bar z \otimes \bar z \otimes \bar z$. Vậy $t$ có hạng 2 trên $\mathbb{C}$.
:::

::: exercise exr:tp-c-tensor-c {level=3}
Biến $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$ thành một không gian vectơ phức qua nhân tử bên trái, như trong @def:tp-complexification, để nó là phức hóa của mặt phẳng thực $\mathbb{C}$.

1. Chứng minh rằng có đúng một ánh xạ tuyến tính thực $\psi : \mathbb{C} \otimes_{\mathbb{R}} \mathbb{C} \to \mathbb{C}^2$ với $\psi(z \otimes w) = (zw, z\bar w)$, và rằng nó tuyến tính phức.
2. Tính $\psi$ trên cơ sở thực $1 \otimes 1$, $1 \otimes i$, $i \otimes 1$, $i \otimes i$, và chứng minh rằng $\psi$ là một đẳng cấu.
3. Tìm các tensor mà $\psi$ biến thành $(1, 0)$ và thành $(0, 1)$.
4. Toán tử $J$ nhân với $i$ trên mặt phẳng thực $\mathbb{C}$ có ma trận $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$. Chứng minh rằng hai tensor của phần 3 là các vectơ riêng của $J_{\mathbb{C}}$, và tìm các trị riêng.
:::

::: exercise exr:tp-winograd {level=4 source=winograd1971}
Chứng minh rằng tensor $\langle 2, 2, 2 \rangle$ của @eq:tp-matmul-tensor có hạng đúng bằng 7: không có thuật toán song tuyến tính nào nhân hai ma trận cỡ $2 \times 2$ bằng sáu phép nhân. Hãy theo bài báo của Winograd. Một cách là bắt đầu từ một phân tích có sáu số hạng và chọn một phép nhân có dạng tuyến tính theo $A$ khác không. Sau đó thu hẹp $A$ vào hạt nhân của dạng đó, để còn lại một ánh xạ song tuyến tính với ít phép nhân hơn. Việc đếm các đầu ra mà ánh xạ này vẫn phải tạo ra sẽ dẫn tới mâu thuẫn.
:::

::: exercise exr:tp-alphatensor {level=4 source=fawzi2022 compute=true}
Một phân tích của $\langle n, n, n \rangle$ với $r$ số hạng là ba ma trận $U$, $V$, $W$ cỡ $n^2 \times r$: cột $k$ chứa các hệ số của $u_k$, $v_k$ và $W_k$.

1. Viết một chương trình kiểm tra một phân tích: với mọi $i, j, j', l, i', l'$ nó so sánh $\sum_k U[(i, j), k]\, V[(j', l), k]\, W[(i', l'), k]$ với 1 khi $j = j'$, $i = i'$ và $l = l'$, và với 0 trong các trường hợp còn lại. Cho nó làm việc trên các số nguyên và theo modulo 2.
2. Thử nó trên phân tích của Strassen, đọc từ @fig:tp-strassen-products, và trên phân tích với 49 số hạng mà hai tầng của phương pháp Strassen cho với các ma trận cỡ $4 \times 4$.
3. Fawzi và các cộng sự đã công bố các phân tích của họ cùng với bài báo. Lấy phân tích của $\langle 4, 4, 4 \rangle$ với 47 số hạng theo modulo 2 và kiểm tra nó bằng chương trình của bạn.
:::

## Cùng trao đổi

- Một tensor với ba chỉ số là một khối số, và nhiều phát biểu về ma trận không còn đúng với khối số: hạng khó tính, nó phụ thuộc vào trường, và giới hạn có thể làm nó tăng lên. Hãy thảo luận xem bạn sẽ tiếc tính chất nào của ma trận nhất, và vì sao các chứng minh cho ma trận không chuyển sang được.
- Phương pháp Strassen nhanh hơn với các ma trận lớn nhưng mất độ chính xác ở một số phần tử, và các thuật toán nhanh hơn cho $\omega$ không bao giờ được dùng. Hãy thảo luận khi nào một phương pháp có số mũ nhỏ hơn là đáng với cái giá của nó trong thực tế.
- Hãy dạy đẳng thức $\operatorname{tr}(ST) = \operatorname{tr}(TS)$ cho một người khác bằng các hình vẽ dây của @fig:tp-contraction, không có chỉ số và không có tổng.
- Dự án nhỏ: vẽ bảy phép nhân của Strassen lên một tấm áp phích, như trong @fig:tp-strassen-products, và dùng màu để cho thấy bốn phần tử của $C$ gom chúng lại thế nào. Hoặc đo phương pháp Strassen trên máy tính của bạn (@exr:tp-strassen-speed) và trình bày đồ thị của điểm giao.
