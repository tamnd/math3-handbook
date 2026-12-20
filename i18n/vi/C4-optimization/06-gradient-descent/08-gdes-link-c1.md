---
title: "Liên hệ: phương pháp đường dốc nhất và gradient liên hợp"
source: content/C4-optimization/06-gradient-descent/08-gdes-link-c1.md
source_hash: "56e2c237"
translator: agent
reviewed_by: ""
---

C1 và C3 giải một hệ đối xứng xác định dương $Ax = b$ bằng các phép lặp, mà nói cách khác chính là các phương pháp của chương này. Mục này đặt hai cách nhìn cạnh nhau và cho thấy phương pháp gradient liên hợp được lợi gì. Các chương sau không phụ thuộc vào mục này.

## Hệ tuyến tính như một bài toán cực tiểu hóa {#sec:gdes-link-cg link=C1,C3}

Cho $A$ đối xứng xác định dương. Theo @prop:itm-quadratic của C1, hàm bậc hai @eq:itm-quadratic, $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$, có gradient $Ax - b = -r$, tức là trừ phần dư. Điểm cực tiểu của nó là nghiệm $x^* = A^{-1} b$, và $f(x) - f^* = \frac12 \lVert x - x^* \rVert_A^2$. Các hằng số của nó là $\mu = \lambda_{\min}(A)$ và $L = \lambda_{\max}(A)$, nên $\kappa$ là số điều kiện của $A$ theo chuẩn 2.

| Chương này | C1 và C3 |
| --- | --- |
| gradient $\nabla f(x)$ | trừ phần dư, $-r = Ax - b$ |
| khoảng cách giá trị $f(x) - f^*$ | $\frac12 \lVert e \rVert_A^2$ với $e = x^* - x$ |
| phương pháp hạ gradient với cỡ bước cố định $t$ | phép lặp Richardson với $\alpha = t$ |
| tìm kiếm theo đường chính xác | phương pháp đường dốc nhất |
| hạ theo tọa độ với thứ tự tuần hoàn | phép lặp Gauss-Seidel |
| co giãn bởi $\mathrm{diag}(A)^{-1/2}$ với $t = 1$ | phép lặp Jacobi |

Với cỡ bước cố định, phương pháp hạ gradient là $x_{k+1} = x_k + t r_k$, tức [[richardson-iteration|phép lặp Richardson]] của C3 (@def:cit-richardson). Cỡ bước tốt nhất của nó trong @prop:cit-richardson-optimal là $2/(\lambda_{\min} + \lambda_{\max})$, với bán kính phổ $(\kappa - 1)/(\kappa + 1)$. Đó là @prop:gdes-optimal-step với $\mu = \lambda_{\min}$ và $L = \lambda_{\max}$. Với tìm kiếm theo đường chính xác, phương pháp hạ gradient là phương pháp đường dốc nhất của C1 (@def:itm-steepest-descent), mà cỡ bước @eq:itm-line-search với $p = r$ là cỡ bước của hàm `Exact`. Khi đó @thm:itm-descent-rate cho $\lVert e_{k+1} \rVert_A \le \frac{\kappa - 1}{\kappa + 1} \lVert e_k \rVert_A$. Vì $f - f^* = \frac12 \lVert e \rVert_A^2$, một tốc độ $q$ theo chuẩn A là tốc độ $q^2$ cho khoảng cách giá trị, và đó là @prop:gdes-exact-line-search. @fig:itm-zigzag vẽ cùng đường zigzag như @fig:gdes-opening.

### Gradient liên hợp

Phương pháp hạ gradient không có trí nhớ: $x_{k+1}$ phụ thuộc vào $x_k$ và không vào gì trước đó. [[conjugate-gradient|Phương pháp gradient liên hợp]] giữ thêm một vectơ, là hướng trước đó, và làm cho mỗi hướng mới liên hợp theo A với mọi hướng trước. Theo @thm:nla-cg-optimal, với $x_0 = 0$, điểm lặp $x_k$ cực tiểu hóa chuẩn A của sai số trên không gian Krylov $\mathcal{K}_k(A, b)$, nên nó cực tiểu hóa $f$ trên đó. Phương pháp hạ gradient với các cỡ bước bất kỳ $t_0, \dots, t_{k-1}$ có $e_k = (I - t_{k-1} A) \cdots (I - t_0 A) e_0$, và $x_k$ của nó nằm trong cùng không gian ấy. Vậy ở bước $k$, phương pháp gradient liên hợp tốt ít nhất bằng phương pháp hạ gradient với $k$ cỡ bước tốt nhất.

Cận @thm:itm-cg-chebyshev là
$$ \lVert e_k \rVert_A \le 2 \Bigl( \frac{\sqrt\kappa - 1}{\sqrt\kappa + 1} \Bigr)^k \lVert e_0 \rVert_A , $$
tức cận @eq:itm-cg-bound. Hệ số của một bước khoảng $1 - 2/\sqrt\kappa$, so với $1 - 2/\kappa$ cho phương pháp hạ gradient với cỡ bước cố định tốt nhất. Một bước của mỗi phương pháp tốn một phép nhân với $A$. Bảng cho số bước mà các cận cần để giảm chuẩn A của sai số đi một thừa số $10^{-6}$.

| $\kappa$ | cỡ bước $1/L$, hệ số $1 - 1/\kappa$ | cỡ bước tốt nhất hoặc đường dốc nhất | gradient liên hợp |
| --- | --- | --- | --- |
| $10^2$ | $1375$ | $691$ | $73$ |
| $10^4$ | $138\,149$ | $69\,078$ | $726$ |

Cái lợi là một thừa số khoảng $\sqrt\kappa$. Chương 7 đạt $\sqrt\kappa$ thay cho $\kappa$ với các hàm lồi mạnh $L$-trơn tổng quát. Phép lặp Chebyshev của C3 (@thm:cit-chebyshev-semi) gần với điều đó nhất: các hệ số cố định của nó cần $\lambda_{\min}$ và $\lambda_{\max}$, như Chương 7 cần $\mu$ và $L$. Phương pháp gradient liên hợp tính các hệ số của nó từ các tích vô hướng và không cần đại lượng nào trong hai đại lượng đó.

C3 chứng minh lại cận này (@cor:cgm-kappa-bound) và áp dụng nó với một [[preconditioner|bộ tiền điều kiện]] $M$, trong đó $\kappa(M^{-1} A)$ thay cho $\kappa(A)$. Phép co giãn của @sec:gdes-practice là cùng ý tưởng đó cho phương pháp hạ gradient. Bước @eq:gdes-scaled với $DD^{\mathsf T} = \mathrm{diag}(A)^{-1}$ và $t = 1$ là $x_{k+1} = x_k + \mathrm{diag}(A)^{-1} r_k$, tức [[jacobi-iteration|phép lặp Jacobi]] của C1 (@def:itm-jacobi). Theo @eq:gdes-contraction-factor và lập luận của @exr:gdes-quadratic-steps, nó hội tụ từ mọi điểm xuất phát khi và chỉ khi các trị riêng của $\mathrm{diag}(A)^{-1} A$ đều nhỏ hơn $2$. Vậy phép lặp Jacobi có thể thất bại với một $A$ đối xứng xác định dương: cỡ bước $1$ của nó có thể quá dài.

### Bình phương tối thiểu

Với $f(x) = \frac12 \lVert Ax - b \rVert^2$, gradient là $A^{\mathsf T}(Ax - b)$. Phương pháp hạ gradient là phép lặp Richardson trên hệ phương trình chuẩn $A^{\mathsf T} A x = A^{\mathsf T} b$ của @thm:normal-equations. Đó là phép lặp Landweber của @sec:gdes-least-squares, với $\kappa(f) = \kappa(A)^2$ theo @prop:gdes-least-squares-constants. Phương pháp gradient liên hợp trên hệ phương trình chuẩn, chạy mà không lập $A^{\mathsf T} A$, là [[cgnr|CGNR]], và CGLS (@alg:cgm-cgls) là một cách chạy nó cẩn thận. Theo @prop:cgm-cgnr-rate, hệ số mỗi bước của nó là $(\kappa - 1)/(\kappa + 1)$ với $\kappa = \kappa(A)$. Vậy CGLS cần cỡ $\kappa(A)$ bước trong khi phép lặp Landweber cần cỡ $\kappa(A)^2$ bước. [[lsqr|LSQR]] (@alg:cgm-lsqr) cho cùng các điểm lặp trong số học chính xác (@thm:cgm-lsqr-cgls) và chạy tốt hơn trong dấu phẩy động. CGLS và LSQR cũng có hiện tượng bán hội tụ của @fig:gdes-least-squares, và dừng sớm làm chúng thành các phương pháp chính quy hóa [@hansen2010].

Với một ma trận $A$ nhỏ và đặc, một phép phân tích ma trận tốt hơn. Phân tích QR cho sai số cỡ $\kappa(A) u$ khi phần dư nhỏ, còn hệ phương trình chuẩn cho $\kappa(A)^2 u$. Ngưỡng làm tròn @eq:gdes-rounding với $\kappa(f) = \kappa(A)^2$ là bậc hai, nên phép lặp Landweber đạt tốt nhất là độ chính xác của hệ phương trình chuẩn.

Các phương pháp gradient vẫn là công cụ đúng trong bốn trường hợp.

- Ma trận lớn và thưa, hoặc chỉ được cho dưới dạng một chương trình tính $Av$ và $A^{\mathsf T} w$. Một phép phân tích sẽ cần quá nhiều bộ nhớ.
- Độ chính xác thấp là đủ, hoặc dừng sớm chính là phép chính quy hóa.
- Các biến bị ràng buộc, chẳng hạn vào một hình hộp hay một đơn hình. Phương pháp gradient chiếu (@sec:gdes-projected) xử lý được các tập như vậy, còn phương pháp gradient liên hợp thì không.
- Hàm không phải bậc hai. Các tốc độ của chương này chỉ cần tính trơn và tính lồi, còn phương pháp gradient liên hợp là một phương pháp cho hàm bậc hai. Có các biến thể phi tuyến của phương pháp gradient liên hợp [@nocedal2006].

### Hạ theo tọa độ và Gauss-Seidel

Với thứ tự tuần hoàn, một bước hạ theo tọa độ trên $f$ đặt $(Ax - b)_i = 0$, nên
$$ x_i \leftarrow \frac{1}{a_{ii}} \Bigl( b_i - \sum_{j \ne i} a_{ij} x_j \Bigr) $$
với các giá trị mới nhất của các tọa độ khác. Một lượt quét là một bước @eq:itm-gauss-seidel của [[gauss-seidel-iteration|phép lặp Gauss-Seidel]]. C1 chứng minh sự hội tụ với mọi $A$ đối xứng xác định dương (@prop:itm-gauss-seidel-spd) bằng cách khảo sát các trị riêng. Chương này giải thích vì sao không cần điều kiện nào cho cỡ bước: mỗi bước là một phép cực tiểu hóa chính xác dọc một đường thẳng và hạ $f$ đi $g_i^2 / (2 a_{ii})$, theo @eq:gdes-coordinate-decrease. Phép lặp Jacobi là một bước gradient đã co giãn, và bước này có thể quá dài.

Phương pháp giảm dư liên tiếp cũng nằm trong cùng khung đó. Nó nhân mỗi bước theo tọa độ với một hệ số $\omega$, và cùng phép tính như cho @eq:gdes-coordinate-decrease cho
$$ f\Bigl( x - \omega \frac{g_i}{a_{ii}} e_i \Bigr) = f(x) - \omega (2 - \omega) \frac{g_i^2}{2 a_{ii}} . $$
Mỗi bước hạ $f$ khi và chỉ khi $0 < \omega < 2$, là điều kiện của định lý Ostrowski-Reich của C1 (@thm:itm-ostrowski-reich).

::: check chk:gdes-link-c1
Cho $A$ là ma trận $3 \times 3$ có $1$ trên đường chéo và $0.9$ ở mọi chỗ khác. Chứng minh rằng $A$ xác định dương. Tìm các trị riêng của $\mathrm{diag}(A)^{-1} A$, và xác định xem phép lặp Jacobi có hội tụ với mọi điểm xuất phát không. Phép lặp Gauss-Seidel có hội tụ không?
:::
