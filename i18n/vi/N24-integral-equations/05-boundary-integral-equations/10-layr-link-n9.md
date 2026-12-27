---
title: "Liên kết: lý thuyết thế vị và sóng"
source: content/N24-integral-equations/05-boundary-integral-equations/10-layr-link-n9.md
source_hash: "16d4d699"
translator: agent
reviewed_by: ""
---

Dưới đây là ba chỗ mà thế vị của các lớp gặp những phần khác của lý thuyết phương trình đạo hàm riêng. Các phần sau không dựa vào mục này.

## Hàm Green {#sec:layr-link-green link=N9}

N9 giải bài toán Dirichlet bằng hàm Green $G(x, y) = \Phi(y - x) - h_x(y)$ của @def:pgn-green. Với $x \in \Omega$ cố định, hàm $h_x$ điều hòa trong $\Omega$ và có các giá trị $\Phi(\cdot - x)$ trên biên. Với hình cầu, có một công thức. Với các miền khác, bây giờ ta có một phương trình tích phân, và cùng với phương trình ấy là một chương trình: giải $(K - \frac12)\varphi = \Phi(\cdot - x)$ rồi đặt $h_x = D\varphi$.

Một lớp đơn cho biết nhiều hơn. Đặt $k_x(y) = \frac{\partial \Phi(x - y)}{\partial n(y)}$ với $y \in \Gamma$, và gọi $\omega_x \in C(\Gamma)$ là nghiệm của
$$ \big( K' - \tfrac12 \big) \, \omega_x = k_x . $$ {#eq:layr-link-sweep}
Đặt $v = S_0\omega_x - \Phi(\cdot - x)$. Theo @eq:layr-single-jump, đạo hàm theo pháp tuyến từ phía ngoài của $v$ bằng 0. Lấy tích phân của @eq:layr-link-sweep trên $\Gamma$, ta được $-\int_\Gamma \omega_x \, ds = -1$. Vậy $\omega_x$ có tổng điện tích 1, và $v$ tiến tới 0 ở vô cực. Theo @lem:layr-parallel, $v = 0$ trong $\Omega'$. Điều này có nghĩa là điện tích $\omega_x$ trên $\Gamma$ có cùng thế vị ở miền ngoài như một điện tích đơn vị tại $x$. Trên $\Gamma$, ta cũng có $S_0\omega_x = \Phi(\cdot - x)$, nên $h_x = S_0\omega_x$ trong $\Omega$. Nghiệm ứng với các giá trị biên $f$ là
$$ u(x) = \int_\Gamma k_x \, \big( K - \tfrac12 \big)^{-1} f \, ds = \int_\Gamma \omega_x \, f \, ds , $$
vì $K'$ là toán tử chuyển vị của $K$. Vậy vai trò của $\omega_x$ đối với $\Omega$ giống như vai trò của nhân Poisson đối với một hình tròn. Độ đo $\omega_x \, ds$ là [độ đo điều hòa]{.idx} của $\Omega$ nhìn từ $x$.

Mật độ cân bằng có cùng ý nghĩa đối với miền ngoài. Theo @eq:layr-exterior-limit, nghiệm bị chặn ở miền ngoài có giá trị $\int_\Gamma f \psi_0 \, ds$ ở vô cực. Vậy $\psi_0 \, ds$ là độ đo điều hòa của $\Omega'$ nhìn từ vô cực.

## Phương pháp Perron {#sec:layr-link-perron link=N9}

N9 có một định lý tồn tại khác. Phương pháp Perron dựng nghiệm bằng cận trên đúng của mọi hàm điều hòa dưới nằm dưới dữ kiện (@thm:pgn-perron). Theo @thm:pgn-regular, nghiệm này có đúng các giá trị biên đã cho nếu tại mỗi điểm biên có một hình cầu ở bên ngoài $\Omega$. Theo phần 4 của @lem:layr-tube, một đường cong lớp $C^2$ có các hình tròn như vậy ở cả hai phía. Vậy với các miền của ta, cả hai định lý đều đúng.

Hai định lý cho ta những điều khác nhau. Phương pháp Perron không cần vectơ pháp tuyến và không cần phần bù liên thông, và với một hàm chắn, phương pháp này dùng được cho nhiều miền có điểm gãy và có lỗ. Nhưng cận trên đúng của một họ hàm lớn không phải là một phương pháp tính. Phương trình tích phân cần một biên có độ cong. Bù lại, phương trình này cho một công thức của nghiệm, một hệ phương trình tuyến tính cỡ nhỏ, bài toán ngoài với cùng ma trận, và bài toán Neumann. Với các miền có biên không đều, không có vectơ pháp tuyến nào cả, nhưng nghiệm của Perron tồn tại, và độ đo điều hòa cũng tồn tại. Tập dự kiến Độ đo điều hòa và tính khả trường xét câu hỏi khi nào độ đo này vẫn có một mật độ đối với độ dài.

N9 cũng tính bằng các điện tích nằm bên ngoài miền (@alg:pgn-charges). Các cột của ma trận trong phương pháp ấy gần như phụ thuộc tuyến tính. Ma trận của @alg:layr-dirichlet thì gần với một toán tử loại hai có nghịch đảo bị chặn. Cả hai phương pháp đều kém chính xác ở gần biên vì cùng một lý do, đó là một nhân có đỉnh nhọn hẹp (@pit:pgn-near-boundary).

## Sóng và cộng hưởng giả {#sec:layr-link-waves link=N11}

Một sóng có một tần số trong $\mathbb{R}^3$ thỏa mãn phương trình Helmholtz $-\Delta u - k^2 u = 0$ với một số $k > 0$ (@def:pfs-helmholtz). Nghiệm cơ bản đi ra của phương trình này là $E_k(x) = \frac{e^{ik|x|}}{4\pi|x|}$ (@prop:pfs-helmholtz). Gradient của $E_k(x) - \frac{1}{4\pi|x|}$ bị chặn. Vậy các thế vị $S_k$ và $D_k$, với $E_k$ thay cho $\Phi$, có cùng các bước nhảy như trong @thm:layr-surface. Nếu một sóng gặp một vật $\Omega$, ta phải giải bài toán Dirichlet ngoài với một nghiệm đi ra. Bài toán này có đúng một nghiệm với mỗi $k > 0$. Với $u = D_k\varphi$, phương trình là
$$ \big( K_k + \tfrac12 \big) \varphi = f . $$ {#eq:layr-link-helmholtz}

Phương trình này không dùng được với một số $k$. Theo @prop:eei-neumann, có vô hạn số $\mu = k^2 > 0$ và các hàm $w \ne 0$ trong $\Omega$ sao cho $-\Delta w = k^2 w$ và $\partial_n w = 0$ trên $\Gamma$. Cho $\Gamma$ đủ trơn để $w$ thuộc lớp $C^1$ đến tận $\Gamma$. Biểu diễn Green đúng cho $w$ với $E_k$, vì chứng minh của nó chỉ dùng việc cả hai hàm thỏa mãn cùng một phương trình. Vậy $D_kw = -w$ trong $\Omega$ và $D_kw = 0$ trong $\Omega'$. Khẳng định thứ hai và hệ thức bước nhảy nói rằng $\varphi = w|_\Gamma$ là nghiệm của @eq:layr-link-helmholtz với $f = 0$. Hàm $\varphi$ này khác 0, vì nếu $\varphi = 0$ thì $w = -D_k\varphi = 0$.

Vậy tại các tần số của bài toán Neumann *trong*, phương trình của bài toán Dirichlet *ngoài* không còn dùng được, mặc dù bài toán ngoài không có cộng hưởng tại đó. Đây là các [cộng hưởng giả]{.idx}. Với hình cầu đơn vị, các hàm $w = \frac{\sin k|x|}{|x|}$ với $\tan k = k$ cho một số cộng hưởng như vậy, và số $k$ nhỏ nhất trong các số này là $4.4934$. Với $k$ ở gần một số như vậy, chương trình có một ma trận gần như suy biến.

Năm 1965, Brakhage và Werner tìm ra một cách khắc phục [@brakhagewerner1965]. Họ lấy một tổng của cả hai thế vị, $u = D_k\varphi - i\eta \, S_k\varphi$ với một số thực $\eta \ne 0$. Khi đó phương trình là
$$ \big( K_k + \tfrac12 - i\eta \, S_k \big) \varphi = f , $$
và phương trình này có đúng một nghiệm với mỗi $k > 0$. Trong @thm:layr-exterior, ta đã gặp một trường hợp nhỏ của cùng khó khăn ấy. Ở đó, hạt nhân của $K + \frac12$ gồm các hằng số, đến từ bài toán Neumann trong với $\mu = 0$, và một số hạng thêm vào khắc phục điều này. Tập dự kiến Sóng điện từ và quang tử xét các phương trình Maxwell, ở đó cùng khó khăn này xuất hiện trở lại.
