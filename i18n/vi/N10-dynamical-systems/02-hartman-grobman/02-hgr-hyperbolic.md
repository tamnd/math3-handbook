---
title: Điểm bất động hyperbolic
source: content/N10-dynamical-systems/02-hartman-grobman/02-hgr-hyperbolic.md
source_hash: "3be8a259"
translator: agent
reviewed_by: ""
---

Gần một điểm bất động $p$, một ánh xạ $C^1$ gần với đạo hàm của nó: $f(p + y) = p + Df(p) y + o(|y|)$. Mục này hỏi khi nào đạo hàm quyết định điều mà các quỹ đạo gần $p$ làm, và trả lời trong trường hợp đơn giản nhất, khi đạo hàm là co.

## Định nghĩa

::: definition def:hgr-hyperbolic-fixed-point (Điểm bất động hyperbolic)
Cho $f$ là một ánh xạ $C^1$ từ một tập mở $U \subseteq \mathbb{R}^n$ vào $\mathbb{R}^n$ có một điểm bất động $p$, và cho $A = Df(p)$ là khả nghịch. Điểm $p$ là một **điểm bất động hyperbolic** nếu $A$ là một ánh xạ tuyến tính hyperbolic (@def:hgr-hyperbolic-linear). Một điểm tuần hoàn $p$ có chu kỳ nguyên tố $k$ là một điểm tuần hoàn hyperbolic nếu nó là một điểm bất động hyperbolic của $f^k$.
:::

Một điểm bất động hyperbolic là một *điểm hút* nếu mọi trị riêng của $A$ có môđun nhỏ hơn $1$, là một *điểm đẩy* nếu mọi trị riêng có môđun lớn hơn $1$, và là một *điểm yên ngựa* trong các trường hợp còn lại. Trong số chiều một, $A = f'(p)$, và các điểm hút và điểm đẩy là các điểm bất động hút và đẩy của @thm:orb-attracting và @prop:orb-repelling với $f'(p) \ne 0$. Các điểm bất động trung hòa của @sec:orb-cobweb là những điểm không hyperbolic. Theo @prop:orb-cycle-derivative, $D(f^k)(p) = Df(f^{k-1}(p)) \cdots Df(f(p)) \, Df(p)$, và theo quy tắc dây chuyền, các ma trận ứng với các điểm khác nhau của một chu trình là liên hợp với nhau, nên hoặc mọi điểm của một chu trình đều hyperbolic, hoặc không điểm nào hyperbolic.

::: example ex:hgr-henon (Các điểm bất động của ánh xạ Hénon)
Ánh xạ Hénon [@henon1976] là
$$ H(x, y) = (1 - a x^2 + y, \ b x) , $$ {#eq:hgr-henon}
với $a = 1.4$ và $b = 0.3$. Một điểm bất động có $y = bx$ và $a x^2 + (1 - b) x - 1 = 0$, nên
$$ x = \frac{-(1 - b) \pm \sqrt{(1 - b)^2 + 4a}}{2a} , $$
tức là $x_+ = 0.6314$ và $x_- = -1.1314$. Đạo hàm là ma trận với các hàng $(-2ax, 1)$ và $(b, 0)$, có vết $-2ax$ và định thức $-b$. Tại $p_+ = (0.6314, 0.1894)$, các trị riêng của nó là $-1.9237$ và $0.1559$, nên $p_+$ là một điểm yên ngựa, có phản xạ ở phía không ổn định. Tại $p_- = (-1.1314, -0.3394)$, chúng là $3.2598$ và $-0.0920$, và $p_-$ cũng là một điểm yên ngựa. @fig:hgr-opening cho thấy các quỹ đạo gần $p_+$.
:::

## Dòng và ánh xạ thời gian một của chúng

Một dòng và ánh xạ thời gian một của nó có cùng các điểm cân bằng và điểm bất động, và cùng một khái niệm hyperbolic.

::: proposition prop:hgr-time-one (Ánh xạ thời gian một tại một điểm cân bằng)
Cho $\mathbf{p}$ là một điểm cân bằng của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ với $\mathbf{f}$ thuộc lớp $C^1$, cho $B = D\mathbf{f}(\mathbf{p})$, và cho $\varphi_1$ là ánh xạ thời gian một của dòng. Khi đó $D\varphi_1(\mathbf{p}) = e^{B}$, và $\mathbf{p}$ là một điểm bất động hyperbolic của $\varphi_1$ khi và chỉ khi nó là một điểm cân bằng hyperbolic (@def:lzn-hyperbolic). Không gian con ổn định của $e^B$ là không gian con ổn định của $B$, và điều tương tự đúng cho các không gian con không ổn định.
:::

::: proof
Theo @prop:lzn-flow-derivative, $D\varphi_t(\mathbf{p}) = e^{tB}$. Nếu $\mu$ là một trị riêng của $B$ thì $e^{\mu}$ là một trị riêng của $e^B$, với cùng không gian riêng suy rộng, và mọi trị riêng của $e^B$ đều xuất hiện theo cách này. Vì $|e^{\mu}| = e^{\operatorname{Re} \mu}$, môđun nhỏ hơn $1$, bằng $1$ hay lớn hơn $1$ khi $\operatorname{Re} \mu$ là âm, bằng không hay dương.
:::

Chiều ngược lại không đúng với các ánh xạ không phải là ánh xạ thời gian một. Ánh xạ phẳng $(x, y) \mapsto (-2x, y/2)$ là một điểm yên ngựa hyperbolic, nhưng không dòng tuyến tính nào có nó làm ánh xạ thời gian một, theo nhận xét ở cuối @sec:hgr-linear-maps. @fig:hgr-time-one so sánh một dòng gần một điểm yên ngựa với các quỹ đạo của ánh xạ thời gian một của nó.

::: figure fig:hgr-time-one {fig=n10-hgr-time-one panels=2 width=1.0}
(a) Các nghiệm của hệ $x' = -x$, $y' = y + x^2$ gần điểm yên ngựa tại gốc tọa độ của nó, với đường cong ổn định $y = -x^2/3$ và đường cong không ổn định $x = 0$ được tô màu. (b) Các quỹ đạo của ánh xạ thời gian một của cùng hệ đó: các điểm là những điểm mà các nghiệm đi qua tại các thời điểm nguyên, và chúng nằm trên các đường cong của hình (a).
:::

## Điểm hút thì hút

Chuẩn thích nghi biến phép co tuyến tính thành một phép co của $f$ gần $p$.

::: proposition prop:hgr-sink (Điểm hút thì hút)
Cho $p$ là một điểm hút của ánh xạ $C^1$ $f$, và cho $\lambda < 1$ và chuẩn $\lVert \cdot \rVert$ như trong @thm:hgr-adapted-norm với $A = Df(p)$, với $E^s = \mathbb{R}^n$. Với mọi $\mu$ thỏa $\lambda < \mu < 1$, có một $r > 0$ sao cho quả cầu $B$ bán kính $r$ tâm $p$ theo chuẩn này có $f(B) \subseteq B$, và
$$ \lVert f^k(x) - p \rVert \le \mu^k \lVert x - p \rVert \qquad (x \in B, \ k \ge 0) . $$
:::

::: proof
Viết $f(p + y) = p + Ay + R(y)$. Khi đó $DR(0) = 0$, và vì $DR$ liên tục nên có một $r > 0$ với $\lVert DR(y) \rVert \le \mu - \lambda$ khi $\lVert y \rVert \le r$. Quả cầu là lồi, nên bất đẳng thức giá trị trung bình (@thm:bder-mean-value) cho $\lVert R(y) \rVert \le (\mu - \lambda) \lVert y \rVert$ ở đó. Khi đó $\lVert f(p + y) - p \rVert \le \lambda \lVert y \rVert + (\mu - \lambda) \lVert y \rVert = \mu \lVert y \rVert$, điều này chứng minh $f(B) \subseteq B$, và phép quy nạp cho ước lượng.
:::

Mệnh đề này là dạng cho ánh xạ của @thm:lzn-attracting của N4, và trong số chiều một nó là @thm:orb-attracting. Một điểm đẩy là một điểm hút của $f^{-1}$, ánh xạ tồn tại gần $p$ theo định lý hàm ngược (@thm:bder-inverse-function), nên mọi điểm khác $p$ gần một điểm đẩy đều rời khỏi một lân cận. Một điểm yên ngựa thì khó hơn: một số điểm dần tới $p$, phần lớn rời đi, và mục tiếp theo chỉ ra rằng bức tranh vẫn là bức tranh của ánh xạ tuyến tính.

::: check chk:hgr-hyperbolic
1. Phân loại điểm bất động $0$ của $(x, y) \mapsto (x/2 + y^2, 3y + x^3)$.
2. Tìm các điểm bất động của ánh xạ Hénon với $a = 0$ và $b = 0.3$, và phân loại chúng.
3. Hệ $x' = -x$, $y' = -2y$ có ánh xạ thời gian một $(x, y) \mapsto (e^{-1} x, e^{-2} y)$. Gốc tọa độ có là một điểm hút của ánh xạ này không?
:::
