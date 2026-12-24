---
title: "Trị riêng chính"
source: content/N11-elliptic-equations/08-eigenvalue-problems/04-eei-principal.md
source_hash: "58bc76f3"
translator: agent
reviewed_by: ""
---

## Dòng trôi

Một giọt mực nằm trong một con kênh, và nước chảy sang phải với tốc độ $b$. Các bức tường ở hai đầu nuốt mực. Sau một thời gian dài, lượng mực giảm như $e^{-\lambda t}$. Nhanh đến mức nào?

::: example ex:eei-drift (Dòng trôi trên một khoảng)
Lấy $Lu = -u'' + bu'$ trên $(0, 1)$ với một hằng số $b$. Đặt $u = e^{bx/2} v$. Khi đó $Lu = e^{bx/2} \big( -v'' + \frac{b^2}{4} v \big)$. Vậy $Lu = \lambda u$ với $u(0) = u(1) = 0$ có nghĩa là $-v'' = \big( \lambda - \frac{b^2}4 \big) v$, và
$$ \lambda_k = k^2 \pi^2 + \frac{b^2}{4} , \qquad u_k = e^{bx/2} \sin k \pi x . $$ {#eq:eei-drift}
Với $b = 4$, trị riêng đầu tiên là $\pi^2 + 4 = 13.8696$ với $u_1 = e^{2x} \sin \pi x > 0$. Dòng trôi đẩy mực vào một bức tường, nên mực biến mất nhanh hơn (@fig:eei-principal).
:::

::: figure fig:eei-principal {fig=n11-eei-principal width=0.8}
Các hàm riêng dương của $-u'' + bu'$ trên $(0, 1)$ với $b = 0$, $4$ và $12$, có giá trị lớn nhất bằng $1$. Các trị riêng là $9.870$, $13.87$ và $45.87$.
:::

Trong trường hợp một chiều, một phép đổi ẩn hàm khử được số hạng trôi. Trong mặt phẳng, cách này chỉ dùng được khi $b$ là một gradient (@exr:eei-gradient-drift). Một dòng trôi xoay vòng có một hiệu ứng khác.

::: example ex:eei-rotation (Khuấy)
Lấy $U$ là đĩa đơn vị và $Lu = -\Delta u + \beta \, \partial_\theta u$, trong đó $\partial_\theta = x \partial_y - y \partial_x$ là đạo hàm dọc theo các đường tròn. Các hàm $u = J_m(j_{m,k} r) \, e^{\pm i m \theta}$ của @thm:psv-disc thỏa mãn $-\Delta u = j_{m,k}^2 u$ và $\partial_\theta u = \pm i m u$. Vậy các trị riêng là
$$ \lambda = j_{m,k}^2 \pm i \beta m , \qquad m \ge 0 , \ k \ge 1 . $$ {#eq:eei-rotation}
Với $\beta \ne 0$, chỉ các trị riêng có $m = 0$ là số thực. Phần thực nhỏ nhất thuộc về $j_{0,1}^2 = 5.783$. Đây là một số thực, hàm riêng $J_0(j_{0,1} r)$ của nó dương, và nó không phụ thuộc vào $\beta$ (@fig:eei-complex).
:::

::: figure fig:eei-complex {fig=n11-eei-complex width=0.95}
Các trị riêng trong mặt phẳng phức. (a) $-\Delta + \beta \partial_\theta$ trong đĩa đơn vị với $\beta = 6$, từ @eq:eei-rotation. (b) $-\Delta + b \cdot \nabla$ trong hình vuông đơn vị với $b = 60 \, (\frac12 - y, x - \frac14)$, được tính trên một lưới có $40$ bước theo mỗi hướng. Các chấm lớn là các trị riêng chính $5.783$ và $34.95$. Mọi trị riêng khác nằm bên phải các đường nét đứt.
:::

Đây không phải là sự tình cờ. Trong cả hai ví dụ, có một trị riêng là số thực, có một hàm riêng dương, và nằm bên trái mọi trị riêng khác.

## Các hàm dương

Trong mục này, giả sử $U$ bị chặn và liên thông với biên thuộc lớp $C^\infty$, và toán tử
$$ Lu = -\sum_{i,j=1}^n a_{ij} \, \partial_{ij} u + b \cdot \nabla u + cu $$ {#eq:eei-operator}
eliptic đều với $a_{ij} = a_{ji}$, $b_i$ và $c$ thuộc $C^{0,\gamma}(\bar U)$, $0 < \gamma < 1$. Dấu của $c$ là tùy ý. Một số phức $\lambda$ là một *trị riêng* của $L$ nếu có một hàm phức $u \ne 0$ thuộc lớp $C^2$ trên $\bar U$ với $Lu = \lambda u$ trong $U$ và $u = 0$ trên $\partial U$. Trường $\nu$ là pháp tuyến hướng ra ngoài.

Ta nói rằng một hàm $g$ thuộc lớp $C^1$ trên $\bar U$ là *dương ngặt* nếu $g > 0$ trong $U$, và $g = 0$ và $\partial_\nu g < 0$ trên $\partial U$. Theo @cor:emx-positive, một hàm $u$ thuộc lớp $C^2$ trên $\bar U$ với $u \ge 0$ và $Lu \ge 0$ trong $U$, $u = 0$ trên $\partial U$, thì bằng $0$ hoặc dương ngặt. Điều này đúng với mọi dấu của $c$. Bổ đề Hopf được dùng ở đây, và một lần nữa trong chứng minh của phần 3 dưới đây.

::: lemma lem:eei-order (Các hàm dương ngặt trội hơn các hàm khác)
Cho $g$ dương ngặt, và cho $h$ thuộc lớp $C^1$ trên $\bar U$ với $h = 0$ trên $\partial U$. Khi đó có một số $M$ sao cho $|h| \le M g$ trong $U$.
:::

::: proof
Gọi $m > 0$ là giá trị nhỏ nhất của $-\partial_\nu g$ trên $\partial U$. Biên trơn và $\nabla g$ liên tục đều. Vậy có $t_0 > 0$ sao cho mỗi $x \in U$ có khoảng cách $t < t_0$ tới $\partial U$ đều có dạng $x = y - t \nu(y)$ với $y \in \partial U$, đoạn thẳng từ $y$ tới $x$ nằm trong $\bar U$, và $-\nabla g \cdot \nu(y) \ge \frac m2$ trên đoạn đó. Khi đó $g(x) \ge \frac m2 t$, và $|h(x)| \le t \max |\nabla h|$. Vậy $|h| \le \frac2m \max |\nabla h| \, g$ ở gần biên. Các điểm khác của $U$ lập thành một tập compact, trên đó $g$ có giá trị nhỏ nhất dương.
:::

Trong các chứng minh dưới đây, ta lấy một bội $tg$ nằm phía trên $h$, và hạ nó xuống cho tới khi không thể xuống thấp hơn. Bổ đề nói rằng điều này làm được. Nếu $tg - h$ vẫn còn dương ngặt thì bội này còn có thể xuống thấp hơn.

::: theorem thm:eei-principal (Trị riêng chính)
Cho $U$ và $L$ như ở trên.

1. Có một trị riêng thực $\lambda_1$ của $L$ và một hàm riêng $\varphi_1 \in C^{2,\gamma}(\bar U)$ ứng với nó, dương ngặt.
2. $\lambda_1$ là đơn: mỗi hàm riêng ứng với $\lambda_1$ là một bội của $\varphi_1$, và $(L - \lambda_1) u = \varphi_1$ không có nghiệm $u$ nào thuộc lớp $C^2$ trên $\bar U$ với $u = 0$ trên $\partial U$.
3. Mỗi trị riêng $\lambda \ne \lambda_1$ của $L$ thỏa mãn $\operatorname{Re} \lambda > \lambda_1$.
4. Không có hàm riêng nào ứng với một trị riêng khác mà lại $\ge 0$ trong $U$.
:::

Số $\lambda_1 = \lambda_1(L)$ là **trị riêng chính** của $L$, và $\varphi_1$ là một *hàm riêng chính*. Kế hoạch chứng minh như sau. Nghịch đảo của $L$, sau một phép dịch chuyển, biến các hàm dương thành các hàm dương ngặt. Ta tìm một điểm bất động của nghịch đảo này trong tập các hàm dương, và định lý Schauder cho ta điểm đó. Các phần còn lại so sánh các hàm với $\varphi_1$.

::: proof
*Phần 1.* Lấy $K \ge 0$ sao cho $c + K \ge 0$. Các hàm riêng không thay đổi nếu $L$ được thay bằng $L + K$, còn $\lambda$ trở thành $\lambda + K$. Vậy có thể giả sử $c \ge 0$.

Gọi $X$ là không gian các hàm thuộc lớp $C^1$ trên $\bar U$ và bằng $0$ trên $\partial U$, với chuẩn của $C^1(\bar U)$. Một tập bị chặn của $X$ thì bị chặn trong $C^{0,\gamma}(\bar U)$. Với $f \in X$, gọi $Gf \in C^{2,\gamma}(\bar U)$ là nghiệm của $L(Gf) = f$ trong $U$, $Gf = 0$ trên $\partial U$ (@thm:esc-solvability). Theo @eq:esc-solvability, $G$ biến các tập bị chặn của $X$ thành các tập bị chặn của $C^{2,\gamma}(\bar U)$. Theo @prop:esc-compact, các tập này có bao đóng compact trong $X$. Vậy $G \colon X \to X$ tuyến tính và compact. Nếu $f \ge 0$ và $f \ne 0$ thì $Gf$ dương ngặt: nó $\ge 0$ theo @prop:emx-bound áp dụng cho $-Gf$, và nó khác $0$. Vậy $f \le g$ kéo theo $Gf \le Gg$.

Đặt $P = \{ u \in X : u \ge 0 \}$, và gọi $w$ là nghiệm của $Lw = 1$ trong $U$, $w = 0$ trên $\partial U$. Nó thuộc $P$ và khác $0$. Theo @lem:eei-order, có $M > 0$ sao cho $w \le M \, Gw$.

*Một thừa số quá lớn.* Lấy $\mu > M$. Ta khẳng định rằng không $u \in P$ nào thỏa mãn $u = \mu \, G(u + w)$. Thật vậy, với một $u$ như vậy ta sẽ có $u \ge \mu \, Gw \ge \frac\mu M w$. Nếu $u \ge s w$ với một $s > 0$, thì $u \ge \mu \, Gu \ge \mu s \, Gw \ge \frac{\mu}{M} s \, w$. Vậy $u \ge \big( \frac\mu M \big)^k w$ với mọi $k$, và điều này vô lý.

*Các điểm bất động trên các mặt cầu lớn.* Cố định $\mu = 2M$, và đặt $S(u) = \mu \, G(u + w)$ với $u \in P$. Với $R > 0$, đặt $P_R = \{ u \in P : \lVert u \rVert \le R \}$, với chuẩn của $X$. Tập này đóng, bị chặn và lồi. Ánh xạ
$$ S_R(u) = \begin{cases} S(u) , & \lVert S(u) \rVert \le R , \\ R \, S(u) / \lVert S(u) \rVert , & \lVert S(u) \rVert > R , \end{cases} $$
biến $P_R$ vào chính nó. Nó liên tục, và tập giá trị của nó có bao đóng compact, vì $S(P_R)$ cũng vậy. Theo @thm:fred-schauder-fixed-point, có $u_R \in P_R$ với $S_R(u_R) = u_R$. Khẳng định trên loại trừ trường hợp thứ nhất. Vậy $u_R = t_R S(u_R)$ với $0 < t_R < 1$, và $\lVert u_R \rVert = R$.

*Giới hạn.* Đặt $v_R = u_R / R$ và $\mu_R = 2M t_R$. Khi đó $\lVert v_R \rVert = 1$, $v_R \ge 0$ và
$$ v_R = \mu_R \, G\Big( v_R + \frac wR \Big) , \qquad 0 < \mu_R < 2M . $$ {#eq:eei-fixed}
Cho $R \to \infty$. Theo một dãy các giá trị $R$, các số $\mu_R$ hội tụ tới một $\mu_0$, và các hàm $G(v_R + \frac wR)$ hội tụ trong $X$, vì $G$ compact. Vậy $v_R$ hội tụ trong $X$ tới một hàm $v \ge 0$ với $\lVert v \rVert = 1$ và $v = \mu_0 Gv$. Vì $v \ne 0$, ta có $\mu_0 > 0$. Vậy $Lv = \mu_0 v$, và $v$ dương ngặt. Lấy $\varphi_1 = v$ và $\lambda_1 = \mu_0$; với toán tử trước khi dịch chuyển, trị riêng là $\mu_0 - K$.

*Phần 2.* Cho $u$ là một hàm riêng thực ứng với $\lambda_1$. Sau khi đổi dấu nếu cần, ta có $u > 0$ tại một điểm nào đó. Gọi $t$ là số nhỏ nhất với $t \varphi_1 \ge u$. Số này tồn tại theo @lem:eei-order, và $t > 0$. Hàm $z = t \varphi_1 - u \ge 0$ thỏa mãn $(L - \lambda_1) z = 0$. Nếu $z \ne 0$ thì $z$ dương ngặt, nên theo bổ đề $z \ge \delta \varphi_1$ với một $\delta > 0$, và $t$ có thể nhỏ hơn. Vậy $u = t \varphi_1$. Với $u$ phức, xét phần thực và phần ảo.

Giả sử $(L - \lambda_1) u = \varphi_1$ với $u = 0$ trên $\partial U$. Ta có thể lấy $u$ thực. Các hàm $u + s \varphi_1$ thỏa mãn cùng phương trình đó. Gọi $s$ là số nhỏ nhất với $z = u + s \varphi_1 \ge 0$. Khi đó $(L - \lambda_1) z = \varphi_1 \ge 0$ và $z \ne 0$. Vậy $z$ dương ngặt, và $s$ có thể nhỏ hơn.

*Phần 3.* Giả sử $Lu = \lambda u$ với một hàm phức $u \ne 0$ và $\operatorname{Re} \lambda \le \lambda_1$. Ta chứng tỏ $\lambda = \lambda_1$. Ở gần một điểm có $u \ne 0$, viết $u = r e^{i \vartheta}$ với các hàm thực $r > 0$ và $\vartheta$ thuộc lớp $C^2$. Quy tắc đạo hàm của tích và của hàm hợp cho ta
$$ e^{-i\vartheta} L(r e^{i\vartheta}) = Lr + r \, A \nabla \vartheta \cdot \nabla \vartheta + i q $$
với một hàm thực $q$. Vế trái là $\lambda r$. Vậy các phần thực cho ta
$$ (L - \lambda_1) r = (\operatorname{Re} \lambda - \lambda_1) \, r - r \, A \nabla \vartheta \cdot \nabla \vartheta \le 0 \qquad \text{ở nơi } u \ne 0 . $$ {#eq:eei-modulus}
Theo @lem:eei-order áp dụng cho phần thực và phần ảo của $u$, thương $|u| / \varphi_1$ bị chặn trong $U$. Gọi $t > 0$ là cận trên đúng của thương này, và đặt $z = t \varphi_1 - |u| \ge 0$.

Trước hết giả sử $z = 0$ tại một điểm nào đó của $U$. Tại một điểm như vậy $u \ne 0$, và $(L - \lambda_1) z \ge 0$ trong một hình cầu quanh điểm đó. Theo @cor:emx-positive, $z = 0$ trong hình cầu này. Vậy tập $\{ z = 0 \}$ vừa mở vừa đóng trong $U$, nên tập này bằng $U$. Bây giờ $r = |u| = t \varphi_1$ trong $U$, và vế trái của @eq:eei-modulus bằng $0$. Cả hai số hạng ở vế phải đều $\le 0$, nên cả hai bằng $0$. Số hạng thứ hai cho ta $\nabla \vartheta = 0$. Do đó $u$ là một hằng số nhân với $\varphi_1$, và $\lambda = \lambda_1$.

Bây giờ giả sử $z > 0$ trong $U$. Khi đó có các điểm $x_j \in U$ với $|u(x_j)| / \varphi_1(x_j) \to t$, và sau khi chuyển sang một dãy con thì $x_j \to x_0 \in \partial U$. Trên $\partial U$, các gradient của $\varphi_1$ và của hai phần của $u$ có phương $\nu$. Như trong chứng minh của bổ đề, các thương hội tụ tới $|\partial_\nu u(x_0)| / |\partial_\nu \varphi_1(x_0)|$. Vậy $|\partial_\nu u(x_0)| = t \, |\partial_\nu \varphi_1(x_0)| > 0$. Do đó $u \ne 0$ trong $B_\delta(x_0) \cap U$ với một $\delta > 0$, và ở đó $(L - \lambda_1) z \ge 0$ và $z > 0$, với $z(x_0) = 0$. Chọn một hình cầu $B \subset B_\delta(x_0) \cap U$ tiếp xúc với $\partial U$ tại $x_0$. Theo @lem:emx-hopf, trường hợp 3, áp dụng cho $-z$
$$ \liminf_{\tau \to 0^+} \frac{z(x_0 - \tau \nu)}{\tau} > 0 . $$
Nhưng giới hạn này là $t \, |\partial_\nu \varphi_1(x_0)| - |\partial_\nu u(x_0)| = 0$. Vậy trường hợp này không xảy ra.

*Phần 4.* Giả sử $Lu = \lambda u$ với $u \ge 0$, $u \ne 0$. Khi đó $\lambda$ thực, và $\lambda \ge \lambda_1$ theo phần 3. Vì $(L - \lambda) u = 0$, hàm $u$ dương ngặt. Gọi $s$ là số lớn nhất với $z = u - s \varphi_1 \ge 0$. Theo bổ đề, số này tồn tại và $s > 0$. Ta có $(L - \lambda_1) z = (\lambda - \lambda_1) u \ge 0$. Nếu $z$ dương ngặt thì $s$ có thể lớn hơn. Vậy $z = 0$, và $\lambda = \lambda_1$.
:::

Với ma trận có các phần tử dương, các phần 1 và 2 là một định lý của Perron; với toán tử compact biến các hàm dương thành các hàm dương ngặt, đó là một định lý của Krein và Rutman (@exr:eei-perron). Nếu $L$ đối xứng và có dạng của @sec:eei-symmetric với $\rho = 1$, thì $\lambda_1$ là trị riêng thứ nhất ở đó. Hàm $\varphi_1$ cũng là một hàm riêng theo nghĩa của @eq:eei-weak. Hàm riêng thứ nhất ở đó chỉ có một dấu (@exr:eei-simple), nên hai hàm không trực giao, và chúng ứng với cùng một trị riêng.

## Dấu của trị riêng chính

Chương 5 đã hỏi: trong các toán tử có $c < 0$, nguyên lý cực đại đúng với những toán tử nào? Đây là câu trả lời.

::: theorem thm:eei-maximum (Nguyên lý cực đại và trị riêng chính)
Cho $U$ và $L$ như trong @thm:eei-principal. Các điều sau tương đương.

1. $\lambda_1(L) > 0$.
2. Có một hàm $w$ thuộc lớp $C^2$ trên $\bar U$ với $w > 0$ trên $\bar U$ và $Lw \ge 0$ trong $U$.
3. *Nguyên lý cực đại đúng:* nếu $u$ thuộc lớp $C^2$ trên $U$ và liên tục trên $\bar U$, với $Lu \le 0$ trong $U$ và $u \le 0$ trên $\partial U$, thì $u \le 0$ trong $U$.
:::

::: proof
*Từ 1 suy ra 2.* Theo phần 3 của @thm:eei-principal, $0$ không là trị riêng. Theo @cor:esc-fredholm, có $w \in C^{2,\gamma}(\bar U)$ với $Lw = 0$ trong $U$ và $w = 1$ trên $\partial U$. Gọi $s \ge 0$ là số nhỏ nhất với $z = w + s \varphi_1 \ge 0$ trong $U$. Số này tồn tại, vì $w > 0$ ở gần $\partial U$ và $\varphi_1$ có giá trị nhỏ nhất dương trên các tập con compact của $U$. Ta có $Lz = s \lambda_1 \varphi_1 \ge 0$, và $z = 1$ trên $\partial U$. Theo @cor:emx-positive, $z > 0$ trong $U$, nên $z$ có giá trị nhỏ nhất dương trên $\bar U$. Nếu $s > 0$ thì $s$ có thể nhỏ hơn. Vậy $s = 0$ và $w = z > 0$ trên $\bar U$.

*Từ 2 suy ra 3.* Đây là @prop:emx-supersolution.

*Từ 3 suy ra 1.* Nếu $\lambda_1 \le 0$ thì $L \varphi_1 = \lambda_1 \varphi_1 \le 0$ trong $U$ và $\varphi_1 = 0$ trên $\partial U$. Nhưng $\varphi_1 > 0$, nên nguyên lý cực đại sai.
:::

Với $c \ge 0$, hàm $w = 1$ cho thấy $\lambda_1 > 0$. Với $-u'' - \mu u$ trên $(0, 1)$, ta có $\lambda_1 = \pi^2 - \mu$, và định lý cho ta ngưỡng $\mu < \pi^2$ của @ex:emx-threshold. Một dòng trôi có ích: với $-u'' + 4u' - \mu u$, nguyên lý cực đại đúng khi $\mu < 13.8696$.

Làm sao tìm được $\lambda_1$ mà không giải một phương trình nào? Với các toán tử đối xứng, mỗi hàm thử nghiệm cho ta một cận trên, nhờ thương Rayleigh. Công thức tiếp theo không cần tính đối xứng, và nó cho ta các cận dưới.

::: corollary cor:eei-min-max (Một công thức với các hàm dương)
Cho $U$ và $L$ như trong @thm:eei-principal. Khi đó
$$ \lambda_1(L) = \max_{w} \ \inf_{x \in U} \frac{Lw(x)}{w(x)} , $$ {#eq:eei-min-max}
trong đó $w$ chạy trên các hàm thuộc lớp $C^2$ trên $U$ với $w > 0$ trong $U$. Vậy mỗi $w$ như thế cho ta một cận dưới của $\lambda_1$.
:::

::: proof
Với $w = \varphi_1$, thương này là hằng số $\lambda_1$. Cho $w > 0$ thuộc lớp $C^2$ trên $U$, và giả sử $\lambda = \inf_U \frac{Lw}{w} > \lambda_1$. Khi đó $(L - \lambda_1) w \ge (\lambda - \lambda_1) w > 0$.

*Một dải.* Ta cần nguyên lý cực đại cho $L - \lambda_1$ ở gần biên, nơi $w$ có thể có dáng điệu bất kỳ, miễn là không âm. Có $\delta > 0$ và một hàm $g$ thuộc lớp $C^2$ với $1 \le g \le 2$ và $(L - \lambda_1) g \ge 0$ trên $N = \{ x \in U : \operatorname{dist}(x, \partial U) < \delta \}$. Thật vậy, gọi $d$ là khoảng cách tới $\partial U$, thuộc lớp $C^2$ ở gần $\partial U$ với $|\nabla d| = 1$, và lấy $g = 2 - (1 - d/\delta)^2$. Khi đó $A \nabla d \cdot \nabla d \ge a_0$, và
$$ (L - \lambda_1) g \ge \frac{2 a_0}{\delta^2} - \frac{C}{\delta} - C \ge 0 $$
với $\delta$ nhỏ, trong đó $C$ phụ thuộc vào $U$, $\lambda_1$ và các cận của hệ số.

*Khẳng định.* Nếu $s > 0$ và $sw \ge \varphi_1$ trên $U \setminus N$, thì $sw \ge \varphi_1$ trong $U$. Với $\varepsilon > 0$, đặt $u = \varphi_1 - sw - \varepsilon g$ trong $N$. Khi đó $(L - \lambda_1) u \le 0$. Trên biên trong của $N$ ta có $u \le 0$. Vì $w > 0$ và $\varphi_1 = 0$ trên $\partial U$, ta có $u < 0$ tại mọi điểm với $d(x) \le \eta$, nếu $\eta$ nhỏ. Vậy $u \le 0$ trên biên của $\{ \eta < d < \delta \}$, và theo @prop:emx-supersolution với hàm $g$, điều này cũng đúng ở bên trong. Cho $\eta \to 0$ rồi $\varepsilon \to 0$.

*Kết thúc.* $U \setminus N$ compact và $w > 0$ trên đó. Theo khẳng định trên, có một số $s$ nhỏ nhất với $sw \ge \varphi_1$ trong $U$, và $s > 0$. Đặt $z = sw - \varphi_1 \ge 0$. Khi đó $(L - \lambda_1) z > 0$. Vậy $z \ne 0$, và $z > 0$ trong $U$ theo @cor:emx-positive. Trên tập compact $U \setminus N$, ta có thể giảm $s$ một chút mà vẫn có $sw \ge \varphi_1$. Theo khẳng định trên, điều này đúng trong $U$, mâu thuẫn với cách chọn $s$.
:::

::: example ex:eei-barta (Một cận dưới trong một dòng)
Với $-\Delta$ trong đĩa đơn vị, lấy $w = 1 - r^4$. Khi đó $-\Delta w = 16 r^2$, và cận dưới đúng của thương bằng $0$, nên vô dụng. Với $w = 1 - r^2$, nó là $\inf \frac{4}{1 - r^2} = 4$. Một tổ hợp tốt hơn: $w = (1 - r^2)(3 - r^2) = 3 - 4r^2 + r^4$ có $-\Delta w = 16 (1 - r^2)$, nên
$$ \frac{-\Delta w}{w} = \frac{16}{3 - r^2} \ge \frac{16}3 = 5.333 . $$
Giá trị đúng là $5.783$. Hàm này không phải do đoán mà có: $-\Delta w$ bằng $16$ lần hàm thử nghiệm $1 - r^2$ ở trên. Một bước với nghịch đảo của $L$ đã làm cho cận tốt hơn, và @sec:eei-computing biến điều này thành một thuật toán.
:::

::: check chk:eei-principal
1. Trong @ex:eei-drift, hãy tìm $\lambda_1$ với $b = -4$. Vì sao nó bằng giá trị với $b = 4$?
2. Trong chứng minh của phần 1, việc $M$ hữu hạn được dùng ở đâu?
3. Giả sử ta cộng một hằng số $\beta$ vào $L$. Khi đó $\lambda_1$ và $\varphi_1$ thay đổi thế nào?
4. Cho $\lambda_1(L) > 0$. Hãy chứng tỏ rằng $Lu = f$ với $u = 0$ trên $\partial U$ có đúng một nghiệm với mỗi $f \in C^{0,\gamma}(\bar U)$, và $f \ge 0$ kéo theo $u \ge 0$.
5. @cor:eei-min-max có còn đúng không nếu $w$ có thể đổi dấu và cận dưới đúng được lấy trên các điểm có $w \ne 0$?
:::
