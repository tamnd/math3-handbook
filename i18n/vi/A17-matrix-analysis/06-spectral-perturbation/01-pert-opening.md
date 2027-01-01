---
title: Một phần tử cỡ 10^-10
source: content/A17-matrix-analysis/06-spectral-perturbation/01-pert-opening.md
source_hash: "569a9be4"
translator: agent
reviewed_by: ""
---

Gọi $N$ là ma trận cỡ $10 \times 10$ có các số một ngay trên đường chéo và các số 0 ở mọi chỗ khác. Cả mười trị riêng của $N$ đều bằng $0$, vì $N$ là ma trận tam giác trên có đường chéo bằng 0. Bây giờ hãy thay đổi một phần tử. Gọi $E = e_{10}e_1^{\mathsf T}$ là ma trận có số $1$ ở góc dưới bên trái và các số 0 ở mọi chỗ khác, và đặt
$$ M = N + \varepsilon E , \qquad \varepsilon = 10^{-10} . $$
Thay đổi này có chuẩn $\lVert \varepsilon E \rVert = 10^{-10}$. Theo @prop:jor-perturbation, đa thức đặc trưng của $M$ là $x^{10} - \varepsilon$. Vậy các trị riêng của $M$ là mười nghiệm phức của $x^{10} = 10^{-10}$, và mỗi nghiệm có giá trị tuyệt đối $(10^{-10})^{1/10} = 10^{-1}$. Một thay đổi cỡ $10^{-10}$ đã làm mỗi trị riêng dịch chuyển một khoảng $0.1$, gấp một tỉ lần cỡ của thay đổi.

Mười trị riêng mới là $0.1\,\omega^k$ với $k = 0, \dots, 9$, trong đó $\omega = e^{2\pi i/10}$. Chúng nằm cách đều nhau trên đường tròn bán kính $0.1$, như trong phần bên trái của @fig:pert-opening. Nếu các phần tử đến từ một phép đo hoặc từ một phép tính trước đó, thì một sai số $10^{-10}$ ở một phần tử là chuyện thường gặp. Khi đó một chương trình có thể trả về các trị riêng cỡ $0.1$, mặc dù các trị riêng chính xác của $N$ bằng $0$. Ngay cả một sai số làm tròn $10^{-16}$ ở phần tử này cũng làm chúng dịch chuyển một khoảng $(10^{-16})^{1/10} \approx 0.025$.

::: figure fig:pert-opening {fig=a17-pert-opening width=0.95}
Bên trái: trị riêng $0$ của $N$ (chấm đen, mười lần) và mười trị riêng của $N + 10^{-10}E$ (xanh dương) trên đường tròn bán kính $0.1$. Bên phải: mười trị riêng $2\cos(k\pi/11)$ của ma trận đối xứng $S = N + N^{\mathsf T}$ (đen) và các trị riêng của $S + F$ với $\lVert F \rVert = 10^{-10}$ (vòng xanh dương). Hai danh sách khác nhau ít hơn $10^{-10}$, nên mỗi chấm đen nằm ở giữa một vòng xanh dương.
:::

Một ma trận đối xứng hành xử theo một cách khác. Đặt $S = N + N^{\mathsf T}$, ma trận có các số một ngay trên và ngay dưới đường chéo. Các trị riêng của nó là $2\cos(k\pi/11)$ với $k = 1, \dots, 10$. Thay đổi $S$ bởi ma trận đối xứng $F = \varepsilon(e_1e_{10}^{\mathsf T} + e_{10}e_1^{\mathsf T})$. Ma trận $F$ đưa vectơ $e_1$ thành $\varepsilon e_{10}$ và $e_{10}$ thành $\varepsilon e_1$, và nó đưa các vectơ đơn vị khác về $0$. Vậy $\lVert F \rVert = \varepsilon$. Theo các bất đẳng thức Weyl (@cor:man-weyl),
$$ |\lambda_k(S + F) - \lambda_k(S)| \le \lVert F \rVert = 10^{-10} \qquad (k = 1, \dots, 10) . $$
Ở đây một thay đổi cỡ $10^{-10}$ không làm trị riêng nào dịch chuyển quá $10^{-10}$. Phần bên phải của @fig:pert-opening cho thấy hai danh sách.

Điều gì phân biệt hai trường hợp? Ma trận đối xứng $S$ là chuẩn tắc, và nó có một cơ sở trực chuẩn gồm các vectơ riêng. Ma trận $N$ chỉ có một vectơ riêng, sai khác một bội vô hướng, nên nó cách xa các ma trận chuẩn tắc. Chương này đo khoảng cách đến tính chuẩn tắc theo hai cách và cho một cận với mỗi trường hợp.

- Mục 6.2 chỉ ra rằng các trị riêng luôn dịch chuyển liên tục, theo một nghĩa thích hợp cho các danh sách.
- Mục 6.3 cho định lý của Bauer và Fike. Nó chặn độ dịch chuyển bằng số điều kiện của một ma trận các vectơ riêng. Với các ma trận chuẩn tắc số này bằng $1$.
- Mục 6.4 chặn mọi độ dịch chuyển cùng lúc cho hai ma trận chuẩn tắc, bằng bất đẳng thức của Hoffman và Wielandt.
- Mục 6.5 cho cận Elsner với hai ma trận bất kỳ. Nó có dạng $C\lVert E \rVert^{1/n}$, và ma trận $M$ ở trên cho thấy số mũ $1/n$ không thể lớn hơn.
- Các Mục 6.6 và 6.7 chặn độ dịch chuyển của các vectơ riêng và của các không gian các vectơ riêng của các ma trận Hermite. Kết quả là định lý của Davis và Kahan.
- Mục 6.8 lấy đạo hàm một trị riêng đơn và vectơ riêng của nó.

Trong chương này chuẩn $\lVert A \rVert$ là chuẩn toán tử ứng với độ dài Euclid, nên $\lVert A \rVert = \sigma_1(A)$. Với một ma trận khả nghịch $X$ ta đặt $\kappa(X) = \lVert X \rVert \, \lVert X^{-1} \rVert$, [[condition-number|số điều kiện]] của $X$. Với $A \in M_n$ ta viết $\Lambda(A)$ cho danh sách $n$ trị riêng của $A$, mỗi trị riêng được lặp lại theo bội đại số của nó, theo một thứ tự bất kỳ. Với một ma trận Hermite, $\lambda(A)$ là danh sách này theo thứ tự giảm dần.

::: check chk:pert-opening
1. Tìm các trị riêng của $N_2 + \varepsilon E$ với các ma trận cỡ $2 \times 2$ và $\varepsilon = 10^{-10}$.
2. Với $n = 10$ và $\varepsilon = 10^{-20}$, giá trị tuyệt đối của các trị riêng của $N + \varepsilon E$ là bao nhiêu?
3. Vì sao ma trận $N$ không chuẩn tắc? Hãy so sánh $N^*N$ và $NN^*$.
:::
