---
title: Từ dòng tới ánh xạ
source: content/N10-dynamical-systems/01-orbits/07-orb-flows-maps.md
source_hash: "6e0b4fe9"
translator: agent
reviewed_by: ""
---

Poincaré đã biến các câu hỏi về quỹ đạo tuần hoàn của phương trình vi phân thành các câu hỏi về ánh xạ. N4 đã xây dựng ánh xạ quay về của ông cho một chu trình trong mặt phẳng (@def:pbt-poincare-map). Mục này xây dựng nó trong số chiều bất kỳ, chỉ ra rằng mọi phép đồng phôi đều sinh ra theo cách này, và giải thích vì sao phần còn lại của cuốn sách chủ yếu làm việc với ánh xạ.

## Ánh xạ Poincaré trong $\mathbb{R}^n$

Cho $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ là một hệ ôtônôm với $\mathbf{f}$ thuộc lớp $C^1$ trên một tập mở $W \subseteq \mathbb{R}^n$, và cho $\varphi_t$ là dòng của nó. Cho $\Gamma$ là một quỹ đạo tuần hoàn chu kỳ $T > 0$, đi qua điểm $\mathbf{p}$. Một *mặt cắt* qua $\mathbf{p}$ là một mảnh của siêu phẳng
$$ \Sigma = \{ \mathbf{x} : \mathbf{n} \cdot (\mathbf{x} - \mathbf{p}) = 0 \} $$
với một pháp vectơ $\mathbf{n}$ sao cho $\mathbf{n} \cdot \mathbf{f}(\mathbf{p}) \ne 0$, để quỹ đạo cắt ngang $\Sigma$ tại $\mathbf{p}$ và không trượt dọc theo nó. Trong mặt phẳng, $\Sigma$ là đoạn cắt ngang của N4.

::: theorem thm:orb-poincare-map (Ánh xạ Poincaré)
Trong tình huống này có một lân cận mở $U$ của $\mathbf{p}$ trong $\Sigma$ và một hàm lớp $C^1$ $\tau \colon U \to \mathbb{R}$ với $\tau(\mathbf{p}) = T$ và $\varphi_{\tau(\mathbf{x})}(\mathbf{x}) \in \Sigma$ với mọi $\mathbf{x} \in U$. Ánh xạ
$$ P(\mathbf{x}) = \varphi_{\tau(\mathbf{x})}(\mathbf{x}) $$ {#eq:orb-poincare-map}
từ $U$ tới $\Sigma$ thuộc lớp $C^1$, và $P(\mathbf{p}) = \mathbf{p}$. Nếu $U$ đủ nhỏ, $\tau(\mathbf{x})$ là thời điểm $t > 0$ đầu tiên mà nghiệm của $\mathbf{x}$ gặp $\Sigma$ gần $\mathbf{p}$.
:::

::: proof
Dòng thuộc lớp $C^1$ trên một tập mở chứa $(T, \mathbf{p})$, theo @thm:dep-differentiable của N4. Đặt
$$ G(t, \mathbf{x}) = \mathbf{n} \cdot (\varphi_t(\mathbf{x}) - \mathbf{p}) . $$
Khi đó $G$ thuộc lớp $C^1$, $G(T, \mathbf{p}) = \mathbf{n} \cdot (\mathbf{p} - \mathbf{p}) = 0$, và
$$ \partial_t G(T, \mathbf{p}) = \mathbf{n} \cdot \mathbf{f}(\varphi_T(\mathbf{p})) = \mathbf{n} \cdot \mathbf{f}(\mathbf{p}) \ne 0 . $$
Theo định lý hàm ẩn (@thm:bder-implicit-function, với biến $\mathbf{x} \in \mathbb{R}^n$ và ẩn $t \in \mathbb{R}$), có một hàm lớp $C^1$ $\tau$ trên một lân cận của $\mathbf{p}$ trong $\mathbb{R}^n$ với $\tau(\mathbf{p}) = T$ và $G(\tau(\mathbf{x}), \mathbf{x}) = 0$. Vậy $\varphi_{\tau(\mathbf{x})}(\mathbf{x}) \in \Sigma$. Thu hẹp lên $\Sigma$ cho ta $U$, và $P$ là hợp của các ánh xạ lớp $C^1$.

Với khẳng định cuối cùng, $\varphi_t(\mathbf{p})$ giữ một khoảng cách dương tới $\mathbf{p}$ với $\varepsilon \le t \le T - \varepsilon$, vì $T$ là chu kỳ nhỏ nhất. Theo tính liên tục của dòng, $\varphi_t(\mathbf{x})$ nằm ngoài một lân cận của $\mathbf{p}$ với các $t$ này khi $\mathbf{x}$ gần $\mathbf{p}$. Với $0 < t < \varepsilon$ và với $t$ gần $T$, hàm $t \mapsto G(t, \mathbf{x})$ đơn điệu ngặt, vì $\partial_t G$ gần $\mathbf{n} \cdot \mathbf{f}(\mathbf{p})$. Vậy trong khoảng thời gian $[0, \tau(\mathbf{x})]$, nghiệm gặp $\Sigma$ gần $\mathbf{p}$ chỉ tại $t = 0$ và tại $t = \tau(\mathbf{x})$.
:::

Ánh xạ $P$ của @eq:orb-poincare-map là ánh xạ Poincaré của N4, ở phiên bản cho $\mathbb{R}^n$. Nó là một ánh xạ từ một mảnh của một siêu phẳng, có số chiều $n - 1$, vào siêu phẳng đó. Điểm bất động $\mathbf{p}$ là quỹ đạo tuần hoàn, và một điểm tuần hoàn chu kỳ $k$ của $P$ là một quỹ đạo tuần hoàn cắt $\Sigma$ gần $\mathbf{p}$ $k$ lần trước khi khép lại. Một quỹ đạo của $P$ ghi lại các lần cắt liên tiếp của một nghiệm, và nó quên những gì nghiệm làm ở giữa các lần cắt.

::: example ex:orb-poincare-cylinder
Trong tọa độ trụ $(r, \theta, z)$, xét
$$ r' = a r (1 - r) , \qquad \theta' = 1 , \qquad z' = -b z , $$
với $a = 0.12$ và $b = 0.1$. Đường tròn $r = 1$, $z = 0$ là một quỹ đạo tuần hoàn chu kỳ $2\pi$. Lấy mặt cắt $\theta = 0$, nửa mặt phẳng đi qua phần dương của trục $x$. Mọi nghiệm quay lại mặt cắt sau thời gian $2\pi$, và giải phương trình logistic theo $r$ cho ánh xạ Poincaré
$$ P(r, z) = \Big( \frac{r E}{1 - r + r E} , \, z e^{-2\pi b} \Big) , \qquad E = e^{2\pi a} . $$
Đạo hàm của nó tại điểm bất động $(1, 0)$ là ma trận đường chéo với các phần tử $e^{-2\pi a} = 0.47$ và $e^{-2\pi b} = 0.53$. Vậy điểm bất động hút, và chu trình cũng vậy (@fig:orb-poincare-section).
:::

::: figure fig:orb-poincare-section {fig=n10-orb-poincare-section width=1.0}
Dòng của @ex:orb-poincare-cylinder trong $\mathbb{R}^3$, với quỹ đạo tuần hoàn $r = 1$, $z = 0$ (màu nhấn) và mặt cắt $\theta = 0$ (màu xám). Nghiệm từ $(r, z) = (0.35, 0.7)$ cuộn ba vòng quanh trục $z$. Các lần nó cắt mặt cắt là các điểm đầu tiên của một quỹ đạo của ánh xạ Poincaré, quỹ đạo này dần tới điểm bất động $(1, 0)$.
:::

Chương 2 chỉ ra rằng các trị riêng của $DP(\mathbf{p})$ là các nhân tử Floquet của $\Gamma$ (@def:lvar-floquet-multiplier) khác nhân tử tầm thường $1$, đây là sự tổng quát hóa của @thm:pbt-cycle-stability. Chu trình được gọi là hyperbolic khi không có nhân tử nào nằm trên đường tròn đơn vị. Trong @ex:orb-poincare-cylinder các nhân tử là $1$, $e^{-2\pi a}$ và $e^{-2\pi b}$.

## Mọi phép đồng phôi đều là một ánh xạ quay về

Ngược lại, mọi phép đồng phôi đều là ánh xạ Poincaré của một dòng. Cho $f \colon X \to X$ là một phép đồng phôi. Trên $X \times [0, 1]$, dán mỗi điểm $(x, 1)$ với điểm $(f(x), 0)$, và cho $Y$ là không gian thu được. Dòng $\psi_t(x, s) = (x, s + t)$ di chuyển các điểm đi lên với vận tốc đơn vị, và một điểm chạm tới đỉnh tại $(x, 1)$ đi tiếp từ $(f(x), 0)$. Dòng $\psi$ là *phép treo* của $f$. Ánh xạ quay về của nó lên mặt cắt $X \times \{ 0 \}$ là $f$, và thời gian quay về bằng $1$ ở mọi nơi. Với phép quay $R_\alpha$, không gian $Y$ là mặt xuyến, và phép treo là dòng tuyến tính trên mặt xuyến với hệ số góc $\alpha$, đã gặp trong @sec:pbt-next của N4. Theo @thm:orb-irrational-rotation, các quỹ đạo của nó trù mật khi $\alpha$ vô tỉ và đóng khi $\alpha$ hữu tỉ.

Vậy một dòng trong số chiều $n$ cho một ánh xạ trong số chiều $n - 1$, và một ánh xạ trong số chiều $n - 1$ cho một dòng trong số chiều $n$. Đặc biệt, các ánh xạ của mặt phẳng tương ứng với các dòng trong không gian. Điều này giải thích một khuôn mẫu của cuốn sách. Một phép đồng phôi của đường thẳng là tăng hoặc giảm, và các quỹ đạo của nó đơn điệu hoặc luân phiên, cũng như các dòng trên mặt phẳng là thuần theo định lý Poincaré-Bendixson. Các ánh xạ của mặt phẳng, giống như các dòng trong $\mathbb{R}^3$, có thể hỗn loạn. Các ánh xạ của khoảng không đơn ánh, như ánh xạ logistic, hoàn toàn không đến từ dòng nào, và chúng đã hỗn loạn ngay trong một chiều.

## Kế hoạch của cuốn sách

Từ Chương 2 trở đi, cuốn sách chủ yếu làm việc với ánh xạ. Một ánh xạ dễ tính toán hơn: một quỹ đạo của một ánh xạ là một dãy, còn một quỹ đạo của một dòng cần một bộ giải số. Các định lý cho ánh xạ cho ta các định lý cho dòng qua ánh xạ thời gian một và ánh xạ Poincaré, như Chương 2 làm với định lý Hartman-Grobman.

Phần I nghiên cứu một ánh xạ gần một điểm bất động. Chương 2 chỉ ra rằng gần một điểm bất động hyperbolic, một ánh xạ trông giống phần tuyến tính của nó. Chương 3 chỉ ra rằng các điểm có quỹ đạo dần tới điểm bất động tạo thành một đường cong hoặc mặt trơn, đa tạp ổn định. Phần II hỏi điều gì còn lại sau một thay đổi nhỏ của ánh xạ, và điều gì xảy ra khi thay đổi đó đi qua một rẽ nhánh. Phần III quay lại một chiều, với các phép đồng phôi đường tròn và họ logistic. Phần IV đạt tới cột mốc của cuốn sách. Móng ngựa Smale kéo giãn một hình vuông thành một dải dài và gấp dải đó trở lại lên hình vuông. Chương 9 chứng minh rằng các điểm ở lại trong hình vuông mãi mãi tạo thành một tập Cantor, trên đó móng ngựa liên hợp với phép dịch trên các dãy hai ký hiệu. Vậy móng ngựa có các điểm tuần hoàn với mọi chu kỳ và một quỹ đạo trù mật. Phần V chuyển sang các trung bình dọc theo quỹ đạo, các ánh xạ bảo toàn diện tích và các đa thức $z^2 + c$.

::: check chk:orb-flows-maps
1. Với hệ phẳng $r' = r(1 - r^2)$, $\theta' = 2$, tìm chu kỳ của chu trình $r = 1$ và thời gian quay về nửa đường thẳng $\theta = 0$.
2. Trong @ex:orb-poincare-cylinder, tính $P(0.5, 0.5)$ với ba chữ số.
3. Phép treo của ánh xạ đồng nhất của một điểm là gì? Của ánh xạ $x \mapsto -x$ của $\{ -1, 1 \}$?
:::
