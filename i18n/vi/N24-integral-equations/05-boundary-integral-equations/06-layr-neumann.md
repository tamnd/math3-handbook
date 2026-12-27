---
title: "Bài toán Neumann và miền ngoài"
source: content/N24-integral-equations/05-boundary-integral-equations/06-layr-neumann.md
source_hash: "33d561e6"
translator: agent
reviewed_by: ""
---

Trong bài toán Neumann, dòng chảy qua biên được cho trước: tìm $u$ điều hòa trong $\Omega$ với $\partial_n^{\mathrm{in}} u = g$. Trước mọi tính toán, ta đã biết hai điều. Theo @eq:layr-energy-inside, một nghiệm chỉ tồn tại nếu $\int_\Gamma g \, ds = 0$: trong một dòng dừng không có nguồn, lượng đi vào bằng lượng đi ra. Hơn nữa, nếu $u$ là nghiệm thì $u + c$ cũng là nghiệm với mỗi hằng số $c$.

Thế vị lớp đơn phù hợp với bài toán này, vì ta đã biết đạo hàm theo pháp tuyến của nó. Theo @eq:layr-single-jump, $u = S_0\psi$ là một nghiệm nếu
$$ \big( K' + \tfrac12 \big) \psi = g . $$ {#eq:layr-neumann}
Lần này, phương trình với $g = 0$ có một nghiệm khác 0. Thật vậy, $(K + \frac12) 1 = 0$ theo bổ đề Gauss, và với các toán tử $K + \frac12$ và $K' + \frac12$, hai hạt nhân có cùng số chiều.

::: theorem thm:layr-neumann (Bài toán Neumann) {lean="none: thư viện không có thế vị của các lớp và không có phương trình tích phân trên một đường cong"}
1. Các nghiệm $\varphi \in C(\Gamma)$ của $(K + \frac12)\varphi = 0$ là các hằng số. Các nghiệm $\psi \in C(\Gamma)$ của $(K' + \frac12)\psi = 0$ là các bội của một hàm $\psi_0$ có $\int_\Gamma \psi_0 \, ds = 1$.
2. Với $g \in C(\Gamma)$, phương trình $(K' + \frac12)\psi = g$ có nghiệm khi và chỉ khi $\int_\Gamma g \, ds = 0$. Khi đó có đúng một nghiệm thỏa mãn $\int_\Gamma \psi \, ds = 0$.
3. Cho $g \in C(\Gamma)$. Có một hàm điều hòa $u$ trong $\Omega$ với đạo hàm theo pháp tuyến $\partial_n^{\mathrm{in}} u = g$ khi và chỉ khi $\int_\Gamma g \, ds = 0$. Khi đó các hàm $S_0\psi + c$ là tất cả các nghiệm, trong đó $\psi$ là một nghiệm của $(K' + \frac12)\psi = g$ và $c$ là một hằng số.
:::

::: proof
*Phần 1.* Cho $(K' + \frac12)\psi = 0$ và $\int_\Gamma \psi \, ds = 0$. Ta chỉ ra rằng $\psi = 0$. Thế vị $v = S_0\psi$ có $\partial_n^{\mathrm{in}} v = K'\psi + \frac12 \psi = 0$. Theo phần 1 của @lem:layr-parallel, $v$ bằng một hằng số $c$ trong $\Omega$, và do tính liên tục, cũng bằng $c$ trên $\Gamma$. Từ phía ngoài, $\partial_n^{\mathrm{ex}} v = K'\psi - \frac12 \psi = - \psi$. Tổng điện tích bằng 0, nên phần 2 của @lem:layr-parallel nói rằng
$$ \int_{\Omega'} |\nabla v|^2 \, dx = \int_\Gamma \bar v \, \psi \, ds = \bar c \int_\Gamma \psi \, ds = 0 . $$
Vậy $v$ là hằng số trong $\Omega'$, và $\psi = - \partial_n^{\mathrm{ex}} v = 0$.

Do đó ánh xạ tuyến tính $\psi \mapsto \int_\Gamma \psi \, ds$ là đơn ánh trên hạt nhân của $K' + \frac12$, và hạt nhân này có số chiều nhiều nhất là 1. Hạt nhân của $K + \frac12$ chứa các hằng số. Theo @thm:fdet-alternative cho nhân $-2k$, hai số chiều bằng nhau. Vậy cả hai đều bằng 1. Hạt nhân của $K' + \frac12$ có một hàm khác 0, và tích phân của hàm ấy khác 0. Ta chia cho tích phân này và được $\psi_0$.

*Phần 2.* Phương trình là $\psi + 2K'\psi = 2g$. Theo phần 2 của @thm:fdet-alternative, phương trình này giải được khi và chỉ khi $\int_\Gamma g \varphi \, ds = 0$ với mọi $\varphi$ sao cho $\varphi + 2K\varphi = 0$, tức là với các $\varphi$ hằng số. Hai nghiệm sai khác nhau một bội của $\psi_0$. Nếu $\psi$ là một trong các nghiệm, thì $\psi - (\int_\Gamma \psi \, ds) \, \psi_0$ là nghiệm duy nhất có tích phân bằng 0.

*Phần 3.* Nếu có một nghiệm $u$, thì $\int_\Gamma g \, ds = 0$, theo @eq:layr-energy-inside. Ngược lại, giả sử $\int_\Gamma g \, ds = 0$, và lấy $\psi$ như trong phần 2. Khi đó $S_0\psi$ là một nghiệm, theo @eq:layr-single-jump. Hiệu $v$ của hai nghiệm có $\partial_n^{\mathrm{in}} v = 0$, nên $v$ là hằng số, theo @lem:layr-parallel.
:::

Trong một chương trình, ma trận của $K' + \frac12$ gần như suy biến, vì toán tử này có hạt nhân khác $0$. Ta cộng số $\int_\Gamma \psi \, ds$ vào vế trái: phương trình
$$ \big( K' + \tfrac12 \big) \psi + \int_\Gamma \psi \, ds = g $$ {#eq:layr-neumann-program}
có đúng một nghiệm với mỗi $g$. Để chứng minh khẳng định này, ta lấy tích phân trên $\Gamma$. Theo @eq:layr-adjoint-charge, số hạng thứ nhất cho 0, nên $|\Gamma| \int_\Gamma \psi \, ds = \int_\Gamma g \, ds$. Với $g = 0$, tích phân của $\psi$ bằng 0, và khi đó $\psi = 0$, theo phần 2 của định lý. Bây giờ ta dùng phần 3 của @thm:fdet-alternative cho nhân $-2k(y, x) - 2$. Nếu $\int_\Gamma g \, ds = 0$, thì nghiệm này là nghiệm có $\int_\Gamma \psi \, ds = 0$. Với $e^{x_1} \cos x_2$ trên elip của ta, trong đó $g$ là đạo hàm theo pháp tuyến chính xác, chương trình với 64 nút tìm được $S_0\psi(x) = e^{x_1} \cos x_2 - 1.90291$ tại $x = (.5, .3)$, và sai số nhỏ hơn $10^{-11}$. Ta sẽ trở lại với hằng số này trong @sec:layr-neumann-poincare.

## Bài toán Dirichlet ngoài

Ở bên ngoài một đường cong, bài toán Dirichlet cần một điều kiện ở vô cực. Bên ngoài đường tròn đơn vị, $\log|x|$ và 0 có cùng các giá trị biên. Ta đòi hỏi một nghiệm bị chặn. Hàm $D\varphi$ bị chặn ở miền ngoài, nhưng hàm này tiến tới 0 ở vô cực, và như thế là quá nhiều: với $f = 1$, nghiệm là 1. Vì vậy ta cộng thêm một hằng số, và ta lấy tích phân toàn phần $\int_\Gamma \varphi \, ds$ làm hằng số ấy.

::: theorem thm:layr-exterior (Bài toán Dirichlet ngoài) {lean="none: thư viện không có thế vị của các lớp và không có phương trình tích phân trên một đường cong"}
Cho $f \in C(\Gamma)$. Phương trình
$$ \big( K + \tfrac12 \big) \varphi + \int_\Gamma \varphi \, ds = f $$ {#eq:layr-exterior}
có đúng một nghiệm $\varphi \in C(\Gamma)$. Hàm
$$ u = D\varphi + \int_\Gamma \varphi \, ds \text{ trong } \Omega' , \qquad u = f \text{ trên } \Gamma , $$
là hàm liên tục bị chặn duy nhất trên $\Omega' \cup \Gamma$ điều hòa trong $\Omega'$ và bằng $f$ trên $\Gamma$. Hàm này có giới hạn ở vô cực, và
$$ \lim_{|x| \to \infty} u(x) = \int_\Gamma \varphi \, ds = \int_\Gamma f \psi_0 \, ds . $$ {#eq:layr-exterior-limit}
:::

::: proof
*Phương trình.* Cho $\varphi$ là một nghiệm. Ta nhân @eq:layr-exterior với $\psi_0$ rồi lấy tích phân. Theo @eq:layr-pairing, số hạng thứ nhất cho $\int_\Gamma \varphi \, (K' + \frac12)\psi_0 \, ds = 0$. Vậy $\int_\Gamma \varphi \, ds = \int_\Gamma f \psi_0 \, ds$. Với $f = 0$, ta suy ra $\int_\Gamma \varphi \, ds = 0$ và $(K + \frac12)\varphi = 0$. Khi đó $\varphi$ là hằng số, theo phần 1 của @thm:layr-neumann, và hằng số ấy bằng 0. Phương trình có dạng $\varphi - L\varphi = 2f$, trong đó $L$ có nhân liên tục $-2k(x, y) - 2$. Theo phần 3 của @thm:fdet-alternative, có đúng một nghiệm với mỗi $f$.

*Hàm số.* Theo @thm:layr-double-jump, $u$ liên tục trên $\Omega' \cup \Gamma$, và hàm này điều hòa trong $\Omega'$. Theo @eq:layr-double-decay, hàm này bị chặn và có giới hạn $\int_\Gamma \varphi \, ds$ ở vô cực.

*Tính duy nhất.* Gọi $w$ là hiệu của hai nghiệm bị chặn, với $|w| \le M$. Ta có thể giả sử $w$ nhận giá trị thực. Chọn một hình tròn đóng $\{ |x - z| \le \rho \}$ trong $\Omega$. Với $\varepsilon > 0$, đặt
$$ h(x) = w(x) - \varepsilon \log \frac{|x - z|}{\rho} , \qquad x \in \Omega' \cup \Gamma . $$
Hàm này điều hòa trong $\Omega'$ và không vượt quá 0 trên $\Gamma$. Nếu $R$ lớn, hàm này cũng không vượt quá 0 trên đường tròn $|x - z| = R$, vì $w \le M$ và lôgarit tiến tới vô cực. Ta dùng @thm:harm-maximum trên mỗi thành phần liên thông của tập các điểm của $\Omega'$ nằm bên trong đường tròn này, và được $h \le 0$ ở đó. Bất đẳng thức này đúng với mọi $R$ lớn, nên $w(x) \le \varepsilon \log \frac{|x - z|}{\rho}$ trong $\Omega'$. Cho $\varepsilon \to 0$, ta được $w \le 0$. Cùng chứng minh ấy cho $-w$ dẫn tới $w = 0$.
:::

::: example ex:layr-exterior-ellipse (Một bài toán ngoài)
Cho $\Gamma$ là elip có các bán trục 2 và 1, và cho $f(x) = x_1^2$. Chương trình với 64 nút tìm được giới hạn 2 ở vô cực, $u(3, 0) = 2.60612$ và $u(3, 2) = 2.09983$. Ta kiểm tra kết quả này bằng một công thức. Với $\zeta \in \mathbb{C}$ sao cho $|\zeta| \ge 1$, đặt $x_1 + i x_2 = \frac12 \big( 3\zeta + \frac1\zeta \big)$. Với $\zeta = e^{it}$, đó là điểm $(2 \cos t, \sin t)$, và tại đó $f = 4 \cos^2 t = 2 + 2 \cos 2t$. Vậy $u = 2 + 2 \operatorname{Re} \zeta^{-2}$. Điểm $(3, 0)$ ứng với $\zeta = 1 + \sqrt{2/3}$, và $u = 2 + 2 \zeta^{-2} = 2.60612$.
:::

## Bài toán Neumann ngoài

Trong bốn bài toán, còn lại một bài toán. Các bước 1 đến 3 trong chứng minh của @thm:layr-dirichlet đã giải bài toán này.

::: proposition prop:layr-outer-neumann (Bài toán Neumann ngoài) {lean="none: thư viện không có thế vị của các lớp và không có phương trình tích phân trên một đường cong"}
Cho $g \in C(\Gamma)$.

1. Phương trình $(K' - \frac12)\psi = g$ có đúng một nghiệm $\psi \in C(\Gamma)$. Hàm $u = S_0\psi$ điều hòa trong $\Omega'$ với $\partial_n^{\mathrm{ex}} u = g$, và
$$ \int_\Gamma \psi \, ds = - \int_\Gamma g \, ds , \qquad u(x) = \frac{1}{2\pi} \Big( \int_\Gamma g \, ds \Big) \log|x| + O \Big( \frac{1}{|x|} \Big) . $$ {#eq:layr-outer-flux}
2. Có một hàm điều hòa bị chặn trong $\Omega'$ có đạo hàm theo pháp tuyến từ phía ngoài bằng $g$ khi và chỉ khi $\int_\Gamma g \, ds = 0$. Hai hàm như vậy sai khác nhau một hằng số.
:::

::: proof
*Phần 1.* Ta đã thấy rằng $\psi = 2K'\psi$ chỉ có nghiệm 0. Vậy theo @thm:fdet-alternative, phương trình $\psi - 2K'\psi = -2g$ có đúng một nghiệm $\psi$. Đạo hàm theo pháp tuyến có trong @eq:layr-single-jump. Ta lấy tích phân của phương trình trên $\Gamma$, dùng @eq:layr-adjoint-charge, và được $-\int_\Gamma \psi \, ds = \int_\Gamma g \, ds$. Khi đó @eq:layr-single-infinity cho công thức cuối cùng.

*Phần 2.* Nếu $\int_\Gamma g \, ds = 0$, thì $S_0\psi$ bị chặn trong $\Omega'$. Ngược lại, cho $v$ bị chặn với $\partial_n^{\mathrm{ex}} v = g$. Theo @thm:layr-exterior cho các giá trị biên của $v$, có $\varphi$ và một hằng số $c$ sao cho $v = D\varphi + c$. Vậy $v - c$ thỏa mãn các cận ở vô cực trong phần 2 của @lem:layr-parallel, theo @eq:layr-double-decay. Công thức thứ hai của bổ đề đó nói rằng $\int_\Gamma g \, ds = 0$. Nếu $v$ là hiệu của hai nghiệm, thì $g = 0$, và công thức thứ nhất nói rằng $v - c$ là hằng số.
:::

@fig:layr-diagram và bảng dưới đây tập hợp các kết quả. Bốn toán tử tạo thành hai cặp toán tử chuyển vị của nhau, và mỗi cặp ứng với một bài toán trong và một bài toán ngoài.

::: figure fig:layr-diagram {fig=n24-layr-diagram width=0.9}
Bốn bài toán và bốn toán tử. Một đường nằm ngang nối hai toán tử chuyển vị của nhau. Hạt nhân của chúng có cùng số chiều: 0 ở hàng thứ nhất và 1 ở hàng thứ hai.
:::

| bài toán | nghiệm | phương trình | điều kiện |
| --- | --- | --- | --- |
| Dirichlet trong | $D\varphi$ | $(K - \frac12)\varphi = f$ | không có |
| Neumann ngoài | $S_0\psi$ | $(K' - \frac12)\psi = g$ | không có, bị chặn nếu $\int g = 0$ |
| Neumann trong | $S_0\psi + c$ | $(K' + \frac12)\psi = g$ | $\int g = 0$ |
| Dirichlet ngoài | $D\varphi + \int\varphi$ | $(K + \frac12)\varphi + \int\varphi = f$ | không có |

::: check chk:layr-neumann
1. Cho $\Gamma$ là đường tròn đơn vị và $g = \cos\theta$. Tìm nghiệm $\psi$ của $(K' + \frac12)\psi = g$ có tích phân bằng 0, và tìm tất cả các nghiệm của bài toán Neumann trong.
2. Cho $\Gamma$ là đường tròn đơn vị và $f = 1 + \cos\theta$. Hãy đoán nghiệm bị chặn ở miền ngoài. Giới hạn của nghiệm ấy ở vô cực là gì?
3. Cho $\Gamma$ là đường tròn đơn vị và $g = 1$. Giải $(K' - \frac12)\psi = g$. Hàm $S_0\psi$ ở miền ngoài là gì?
:::
