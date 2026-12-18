---
title: Các rẽ nhánh toàn cục
source: content/N10-dynamical-systems/05-bifurcations/07-bif-global.md
source_hash: "8f03ad37"
translator: agent
reviewed_by: ""
---

Các rẽ nhánh cho tới giờ xảy ra gần một điểm bất động và được tìm ra từ các hệ số Taylor của nó. Một quỹ đạo tuần hoàn cũng có thể xuất hiện hoặc biến mất ở xa mọi điểm cân bằng đổi loại. Khi đó phân tích địa phương tại các điểm cân bằng không thấy gì, và rẽ nhánh được gọi là **toàn cục**. Mục này xét hai rẽ nhánh kết thúc một quỹ đạo tuần hoàn của một dòng phẳng bằng cách làm cho chu kỳ của nó vô hạn: quỹ đạo chạy vào một điểm yên ngựa, hoặc một điểm yên-nút xuất hiện trên nó.

## Một vòng lặp đồng luân

Một [quỹ đạo đồng luân]{.idx} của một điểm yên ngựa $p$ là một quỹ đạo khác $p$ dần tới $p$ cả khi $t \to \infty$ lẫn khi $t \to -\infty$. Nó nằm trong cả đa tạp ổn định lẫn đa tạp không ổn định của $p$. Trong mặt phẳng, nó cùng với $p$ bao một miền, và nó là một đường nối yên ngựa từ $p$ tới chính nó, nên theo @thm:sst-peixoto, một trường có một quỹ đạo đồng luân không ổn định cấu trúc. Trong một họ, một quỹ đạo đồng luân thường chỉ tồn tại tại các tham số cô lập. Một **rẽ nhánh đồng luân** là sự thay đổi của chân dung pha tại một tham số như vậy. Ở một phía, một quỹ đạo tuần hoàn gần vòng lặp tồn tại. Khi tham số tiến tới giá trị tới hạn, nó lớn dần thành vòng lặp, và chu kỳ của nó dần tới vô cùng.

::: example ex:bif-homoclinic (Một chu trình lớn dần thành một vòng lặp)
Hệ
$$ x' = y , \qquad y' = \mu y + x - x^2 + xy $$ {#eq:bif-homoclinic}
được nghiên cứu trong [@strogatz2018, Section 8.4]. Các điểm cân bằng của nó là $(0, 0)$ và $(1, 0)$. Tại $(0, 0)$, ma trận Jacobi $\left(\begin{smallmatrix} 0 & 1 \\ 1 & \mu \end{smallmatrix}\right)$ có định thức $-1$, nên gốc tọa độ là một điểm yên ngựa, với các trị riêng $\lambda_\pm = \frac12 (\mu \pm \sqrt{\mu^2 + 4})$. Tại $(1, 0)$, ma trận là $\left(\begin{smallmatrix} 0 & 1 \\ -1 & \mu + 1 \end{smallmatrix}\right)$, với định thức $1$ và vết $\mu + 1$. Vậy $(1, 0)$ là một điểm tiêu mất tính ổn định tại $\mu = -1$, với $\alpha(\mu) = \frac12 (\mu + 1)$ và $\omega(-1) = 1$. Với $u = x - 1$, hệ tại $\mu = -1$ là $u' = y$, $y' = -u - u^2 + uy$, có hệ số Lyapunov thứ nhất bằng $-\frac18$ (@exr:bif-lyapunov-system). Vậy một quỹ đạo tuần hoàn ổn định sinh ra tại $\mu = -1$, với bán kính khoảng $2\sqrt{\mu + 1}$ theo @thm:bif-hopf. Với $\mu = -0.99$, giá trị dự đoán là $0.2$, và quỹ đạo tính được cắt trục $x$ tại các khoảng cách $0.186$ và $0.213$ từ $(1, 0)$, ở bên phải và bên trái của nó.

Khi $\mu$ tăng, quỹ đạo lớn dần về phía điểm yên ngựa. Đi theo nhánh của đa tạp không ổn định của gốc tọa độ rời đi vào miền $x > 0$. Với $\mu < \mu_c$, nó quay quanh $(1, 0)$ và quấn vào quỹ đạo tuần hoàn từ bên ngoài. Với $\mu > \mu_c$, nó đi qua bên ngoài đa tạp ổn định của gốc tọa độ và thoát ra. Tại $\mu = \mu_c$, nó trở lại gốc tọa độ, và nó là một quỹ đạo đồng luân. Phép chia đôi dựa trên hành vi này, với phương pháp Runge-Kutta bước $0.001$, cho
$$ \mu_c = -0.86455 . $$
Khi $\mu \to \mu_c$ từ dưới, quỹ đạo tuần hoàn ở gần điểm yên ngựa ngày càng lâu. Các chu kỳ tính được là $10.25$ tại $\mu_c - 10^{-2}$, $13.73$ tại $\mu_c - 10^{-3}$ và $17.23$ tại $\mu_c - 10^{-4}$. Mỗi thừa số $10$ thêm khoảng $3.5 = 1.52 \cdot \ln 10$, và $1/\lambda_+ = 1.52$ tại $\mu_c$. Vậy chu kỳ tăng như $-\ln(\mu_c - \mu)/\lambda_+$, như với một quỹ đạo đi qua một điểm yên ngựa ở khoảng cách tỉ lệ với $\mu_c - \mu$ (@exr:bif-homoclinic-period). Với $\mu > \mu_c$, không có quỹ đạo tuần hoàn nào gần vòng lặp (@fig:bif-homoclinic).
:::

::: figure fig:bif-homoclinic {fig=n10-bif-homoclinic panels=3 width=1.0}
Hệ @eq:bif-homoclinic với điểm yên ngựa tại $(0, 0)$ và điểm tiêu tại $(1, 0)$. (a) $\mu = -0.92$: nhánh phải của đa tạp không ổn định của điểm yên ngựa (màu mực) quấn vào quỹ đạo tuần hoàn ổn định (màu nhấn). (b) $\mu = \mu_c = -0.86455$: nhánh trở lại điểm yên ngựa dọc theo đa tạp ổn định của nó, một vòng lặp đồng luân. (c) $\mu = -0.8$: nhánh đi qua bên ngoài và thoát ra, và không có quỹ đạo tuần hoàn nào.
:::

Quỹ đạo chạy vào vòng lặp là hút, vì điểm yên ngựa có $\lambda_+ + \lambda_- = \mu_c < 0$. Gần điểm yên ngựa, sự co $e^{\lambda_- t}$ thắng sự giãn $e^{\lambda_+ t}$, và quỹ đạo ở đó phần lớn thời gian của nó. Khi $\lambda_+ + \lambda_- > 0$, quỹ đạo tuần hoàn gần vòng lặp lại đẩy [@kuznetsov2004, Section 6.2].

## Một điểm yên-nút trên một đường tròn bất biến

Trong rẽ nhánh toàn cục thứ hai, một quỹ đạo tuần hoàn mang một điểm gấp. Mô hình là phương trình
$$ \theta' = \mu - \sin\theta $$ {#eq:bif-snic}
trên đường tròn, bộ dao động không đều của [@strogatz2018, Section 4.3]. Nó cũng mô tả một con lắc cản mạnh được kéo bởi một mômen xoắn không đổi. Với $|\mu| < 1$, nó có hai điểm cân bằng với $\sin\theta = \mu$: điểm $\arcsin\mu$, nơi đạo hàm $-\cos\theta$ âm, là điểm hút, và $\pi - \arcsin\mu$ là điểm đẩy. Tại $\mu = 1$, chúng gặp nhau tại $\theta = \pi/2$ trong một rẽ nhánh gấp, và với $\mu > 1$ không có điểm cân bằng nào và mọi nghiệm đi vòng quanh đường tròn. Trong mặt phẳng, hệ $r' = r(1 - r^2)$ cùng với @eq:bif-snic có đường tròn bất biến $r = 1$. Với $|\mu| < 1$, nó mang một điểm nút và một điểm yên ngựa. Với $\mu > 1$, nó là một quỹ đạo tuần hoàn, và quỹ đạo này hút. **Rẽ nhánh yên-nút trên đường tròn bất biến** này là cách thứ hai để chu kỳ của một quỹ đạo tuần hoàn trở thành vô hạn.

::: proposition prop:bif-snic-period (Chu kỳ gần một điểm yên-nút trên một đường tròn)
Với $\mu > 1$, mọi nghiệm của @eq:bif-snic là tuần hoàn modulo $2\pi$, với chu kỳ
$$ T(\mu) = \int_0^{2\pi} \frac{d\theta}{\mu - \sin\theta} = \frac{2\pi}{\sqrt{\mu^2 - 1}} . $$
Khi $\mu \to 1$ từ trên, $T(\mu) \sqrt{\mu - 1} \to \sqrt2 \, \pi$.
:::

::: proof
Vì $\theta' \ge \mu - 1 > 0$, nghiệm đạt tới $\theta + 2\pi$ sau thời gian $\int d\theta/\theta'$ trên một vòng, và hàm dưới dấu tích phân tuần hoàn chu kỳ $2\pi$, nên thời gian như nhau với mọi vòng và mọi điểm xuất phát. Với tích phân, lấy $\theta$ trong $(-\pi, \pi)$ và thế $t = \tan(\theta/2)$, để $\sin\theta = 2t/(1 + t^2)$ và $d\theta = 2 \, dt/(1 + t^2)$:
$$ T = \int_{-\infty}^{\infty} \frac{2 \, dt}{\mu(1 + t^2) - 2t} = \int_{-\infty}^{\infty} \frac{2 \, dt}{\mu (t - 1/\mu)^2 + (\mu^2 - 1)/\mu} = \frac{2\pi}{\sqrt{\mu^2 - 1}} , $$
dùng $\int_{\mathbb{R}} ds/(\mu s^2 + k) = \pi/\sqrt{\mu k}$ với $\mu, k > 0$. Cuối cùng $\mu^2 - 1 = (\mu - 1)(\mu + 1)$ và $\mu + 1 \to 2$.
:::

Tốc độ $1/\sqrt{\mu - 1}$ là tốc độ của mọi rẽ nhánh gấp. Gần $\theta = \pi/2$, viết $\theta = \pi/2 + u$; khi đó $\theta' = (\mu - 1) + u^2/2 + O(u^4)$, và thời gian đi qua chỗ thắt gần với $\int_{\mathbb{R}} du/((\mu - 1) + u^2/2) = \sqrt2 \, \pi/\sqrt{\mu - 1}$. Phần còn lại của đường tròn mất một thời gian bị chặn. Cách đếm tương tự đã cho thời gian đi qua của rẽ nhánh gấp của một ánh xạ trong @sec:bif-saddle-node. Vì chu kỳ dần tới vô cùng trong khi quỹ đạo giữ nguyên kích thước (@fig:bif-snic), rẽ nhánh này cũng được gọi là một **rẽ nhánh chu kỳ vô hạn** [@strogatz2018, Section 8.4]. Trong một rẽ nhánh đồng luân, chu kỳ chỉ tăng như một hàm lôgarit.

::: figure fig:bif-snic {fig=n10-bif-snic panels=2 width=1.0}
Rẽ nhánh yên-nút trên đường tròn bất biến, $r' = r(1 - r^2)$, $\theta' = \mu - \sin\theta$. (a) Với $\mu = 0.95$, đường tròn $r = 1$ mang một điểm nút (chấm đặc) và một điểm yên ngựa (chấm rỗng), và các nghiệm từ bên trong và bên ngoài tiến tới điểm nút. Với $\mu > 1$, điểm nút và điểm yên ngựa biến mất, và đường tròn là một quỹ đạo tuần hoàn. (b) Chu kỳ $2\pi/\sqrt{\mu^2 - 1}$ theo $\mu$ (màu nhấn), tiệm cận $\sqrt2\,\pi/\sqrt{\mu - 1}$ của nó (nét đứt), và các chu kỳ đo được bằng cách tích phân @eq:bif-snic với phương pháp Runge-Kutta (các chấm).
:::

## Một danh mục

Bảng dưới tập hợp các rẽ nhánh một tham số của chương. Cột đầu tiên cho biết cái gì mất tính hyperbolic.

| tại tham số tới hạn | tên | điều xảy ra | mục |
|:--|:--|:--|:--|
| trị riêng $0$, nhân tử $1$ | gấp (yên-nút) | hai điểm bất động gặp nhau rồi biến mất | @sec:bif-saddle-node |
| như trên, với một điểm bất động với mọi $\mu$ | xuyên tới hạn | hai điểm bất động trao đổi tính ổn định | @sec:bif-families |
| như trên, với một tính đối xứng $x \mapsto -x$ | chĩa | một điểm bất động tách thành ba | @sec:bif-families |
| các trị riêng $\pm i\omega$ | Hopf | một quỹ đạo tuần hoàn bán kính $\sim \sqrt{\lvert\mu\rvert}$ | @sec:bif-hopf |
| nhân tử $-1$ | lật | một chu trình chu kỳ $2$ | @sec:bif-flip |
| các nhân tử $e^{\pm i\theta}$ | Neimark-Sacker | một đường cong đóng bất biến | @sec:bif-neimark-sacker |
| một quỹ đạo đồng luân của một điểm yên ngựa | đồng luân | một quỹ đạo tuần hoàn lớn dần thành vòng lặp, chu kỳ $\sim -\ln\lvert\mu - \mu_c\rvert$ | mục này |
| một điểm gấp trên một quỹ đạo tuần hoàn | yên-nút trên đường tròn bất biến | quỹ đạo vỡ tại một điểm nút và một điểm yên ngựa, chu kỳ $\sim \lvert\mu - \mu_c\rvert^{-1/2}$ | mục này |

Hai trong các mục của bảng áp dụng cho các quỹ đạo tuần hoàn cũng như cho các điểm bất động. Thông qua một ánh xạ Poincaré, một nhân tử $1$ của một quỹ đạo tuần hoàn cho một rẽ nhánh gấp của các quỹ đạo tuần hoàn, như trong @eq:bif-subcritical-model tại $\mu = -\frac14$. Một nhân tử $-1$ cho một sự nhân đôi chu kỳ của các quỹ đạo tuần hoàn trong số chiều ít nhất $3$. Với hai tham số có nhiều rẽ nhánh hơn, tại các điểm mà hai trong các điều kiện gặp nhau [@kuznetsov2004, Chapters 8 and 9].

::: check chk:bif-global
1. Với @eq:bif-snic và $\mu = 2$, tính chu kỳ.
2. Vì sao phân tích Hopf tại $(1, 0)$ trong @ex:bif-homoclinic không thấy rẽ nhánh đồng luân tại $\mu_c$?
3. Nếu chu kỳ của một quỹ đạo tuần hoàn tăng như $1/\sqrt{\mu - \mu_c}$ khi nó biến mất, rẽ nhánh nào trong hai rẽ nhánh toàn cục có nhiều khả năng là nguyên nhân hơn?
:::
