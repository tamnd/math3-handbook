---
title: Một vài trị riêng của một ma trận lớn
source: content/C3-numerical-linear-algebra/10-arnoldi-lanczos/01-arn-opening.md
source_hash: "5bfe15ff"
translator: agent
reviewed_by: ""
---

Cho $A$ là ma trận 5 điểm của lưới $100 \times 100$ ở @sec:spm-opening, với $n = 10{,}000$. Theo @prop:itm-laplacian-eigen, các trị riêng của nó là
$$ \lambda_{ij} = 4 - 2 \cos i \pi h - 2 \cos j \pi h , \qquad 1 \le i, j \le 100 , \quad h = 1/101 . $$
Chúng lấp đầy khoảng $[4 - 4 \cos \pi h, \, 4 + 4 \cos \pi h] = [0.0019, 7.9981]$. Ta muốn một vài trị riêng ở hai đầu, chứ không phải cả 10,000 trị riêng.

Thuật toán QR của Chương 7 tìm tất cả chúng. Nó lưu $A$ như một mảng dày đặc 800 megabyte, và giai đoạn đầu, phép đưa về dạng ba đường chéo, tốn khoảng $\frac{4}{3} n^{3} \approx 1.3 \cdot 10^{12}$ flop. Một phương pháp cho ma trận thưa lớn chỉ được dùng $A$ qua các phép nhân $x \mapsto Ax$. Với ma trận này, một phép nhân tốn $2 \cdot 49{,}600$ flop.

Phương pháp lũy thừa của C1 chỉ dùng các phép nhân. Từ một vectơ ban đầu $x_0$, nó lập $x_k = A x_{k - 1} / \lVert A x_{k - 1} \rVert$ và thương Rayleigh $x_k^{\mathsf T} A x_k$. Tốc độ của nó phụ thuộc vào $\lambda_2 / \lambda_1$ (@thm:evc-power-rate). Ở đây hai trị riêng lớn nhất là $\lambda_1 = 7.998065$ và $\lambda_2 = 7.995164$, nên $\lambda_2 / \lambda_1 = 0.99964$. Sau 30 phép nhân, thương Rayleigh vẫn còn thấp hơn $\lambda_1$ một lượng 0.142.

Phương pháp lũy thừa chỉ giữ vectơ cuối $x_{30}$, nhưng 30 phép nhân sinh ra cả một không gian. Không gian con Krylov
$$ \mathcal{K}_k(A, v) = \operatorname{span} \{ v, A v, \dots, A^{k - 1} v \} $$
của @def:nla-krylov-subspace chứa $x_{k - 1}$ và mọi tổ hợp khác của các vectơ. Xấp xỉ tốt nhất trong không gian này tốt hơn nhiều. @fig:arn-opening cho thấy kết quả của quá trình Lanczos, mà @sec:arn-lanczos sẽ suy ra. Sau 30 phép nhân, ước lượng lớn nhất là 7.9855, với sai số 0.0126, nhỏ hơn sai số của phương pháp lũy thừa mười một lần. Ước lượng nhỏ nhất lớn hơn $\lambda_{\min}$ một lượng 0.0111, trong khi phương pháp lũy thừa hoàn toàn không tìm được trị riêng này nếu không có phép dịch.

Ở bước $k$, phương pháp cho $k$ ước lượng, gọi là các giá trị Ritz. Giá trị lớn nhất và nhỏ nhất di chuyển nhanh về hai đầu phổ, còn các giá trị ở bên trong di chuyển chậm. Chi phí nhỏ: 30 phép nhân và khoảng $9n$ flop mỗi bước cho hệ thức truy hồi, tổng cộng ít hơn $10^{7}$ flop, và ba vectơ bộ nhớ nếu ta chỉ muốn các trị riêng.

::: check chk:arn-opening
1. Ma trận của @fig:arn-opening có 49,600 phần tử khác không. 30 phép nhân của hình vẽ tốn bao nhiêu flop, và con số này so với $1.3 \cdot 10^{12}$ flop của phép đưa về dạng ba đường chéo thì thế nào?
2. Vì sao thương Rayleigh của phương pháp lũy thừa không bao giờ lớn hơn $\lambda_{\max}$ với một ma trận đối xứng?
3. Vectơ $x_{29}$ của phương pháp lũy thừa nằm trong $\mathcal{K}_{30}(A, x_0)$. Vì sao điều này cho thấy thương Rayleigh tốt nhất trên $\mathcal{K}_{30}$ ít nhất cũng tốt bằng thương Rayleigh của phương pháp lũy thừa sau 29 bước?
:::
