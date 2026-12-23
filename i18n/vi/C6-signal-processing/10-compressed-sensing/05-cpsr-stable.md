---
title: "Nhiễu và tính thưa gần đúng"
source: content/C6-signal-processing/10-compressed-sensing/05-cpsr-stable.md
source_hash: "5433de3e"
translator: agent
reviewed_by: ""
---

Dữ liệu thực tế có sai số, và tín hiệu thực tế chỉ gần thưa. Các hệ số sóng con của một bức ảnh phần lớn là nhỏ, nhưng ít hệ số đúng bằng $0$. Một thay đổi nhỏ trong giả thiết có chỉ làm câu trả lời thay đổi một ít hay không?

Cho $y = Ax + e$ với một sai số $e$ có độ lớn $\lVert e \rVert \le \varepsilon$, trong đó ta biết $\varepsilon$ nhưng không biết $e$. Khi đó phương trình $Az = y$ quá chặt, và ta cho phép mọi $z$ giải thích được dữ liệu với sai số không quá $\varepsilon$:
$$ \text{cực tiểu hóa } \lVert z \rVert_1 \quad \text{với ràng buộc} \quad \lVert Az - y \rVert \le \varepsilon . $$ {#eq:cpsr-noisy}
Với $\varepsilon = 0$, đây là theo đuổi cơ sở. Số $\sigma_k(x)_1$ từ @sec:sprs-opening đo xem $x$ cách một vectơ $k$-thưa bao xa: nó là tổng độ lớn của mọi thành phần trừ $k$ thành phần lớn nhất.

::: theorem thm:cpsr-stable-recovery (Khôi phục ổn định) {lean="none: the stable recovery bound needs the robust null space property with the constants C_0 and C_1 and a block decomposition of the error, which has no short proof from Mathlib"}
Cho $2k \le N$ và $\delta = \delta_{2k} < \sqrt2 - 1$. Cho $x \in \mathbb{K}^N$ là một vectơ bất kỳ, cho $\lVert Ax - y \rVert \le \varepsilon$, và cho $z$ là một nghiệm của @eq:cpsr-noisy. Khi đó
$$ \lVert z - x \rVert \le C_0 \frac{\sigma_k(x)_1}{\sqrt k} + C_1 \varepsilon , $$ {#eq:cpsr-stable}
trong đó, với $\rho = \frac{\sqrt2 \, \delta}{1 - \delta} < 1$,
$$ C_0 = \frac{2(1 + \rho)}{1 - \rho} , \qquad C_1 = \frac{4 \sqrt{1 + \delta}}{(1 - \delta)(1 - \rho)} . $$ {#eq:cpsr-constants}
:::

::: proof
Ta theo chứng minh của Candès [@candes2008]. Cho $h = z - x$. Cho $S_0$ là tập chỉ số của $k$ thành phần lớn nhất của $x$, và cắt phần còn lại của $h$ thành các khối: $S_1$ là tập chỉ số của $k$ thành phần lớn nhất của $h$ ở ngoài $S_0$, $S_2$ là của $k$ thành phần tiếp theo, và cứ thế tiếp tục. Cho $T = S_0 \cup S_1$, và viết $a = \frac{1}{\sqrt k} \lVert h_{S_0^c} \rVert_1$ và $b = \frac{1}{\sqrt k} \sigma_k(x)_1$.

*Bước 1: các khối.* Như trong @eq:cpsr-blocks, nhưng bây giờ bắt đầu từ $S_1$, ta được $\sum_{j \ge 2} \lVert h_{S_j} \rVert \le a$.

*Bước 2: chuẩn 1.* Cả $x$ và $z$ thỏa mãn ràng buộc, nên $\lVert x \rVert_1 \ge \lVert x + h \rVert_1$. Ta tách vế phải:
$$ \lVert x \rVert_1 \ge \lVert x_{S_0} \rVert_1 - \lVert h_{S_0} \rVert_1 + \lVert h_{S_0^c} \rVert_1 - \lVert x_{S_0^c} \rVert_1 . $$
Vì $\lVert x_{S_0^c} \rVert_1 = \sigma_k(x)_1$, điều này nói rằng $\lVert h_{S_0^c} \rVert_1 \le \lVert h_{S_0} \rVert_1 + 2 \sigma_k(x)_1$. Cùng với $\lVert h_{S_0} \rVert_1 \le \sqrt k \, \lVert h_{S_0} \rVert$ ta được
$$ a \le \lVert h_{S_0} \rVert + 2b \le \lVert h_T \rVert + 2b . $$ {#eq:cpsr-cone}

*Bước 3: dữ liệu.* Ta có $\lVert Ah \rVert \le \lVert Az - y \rVert + \lVert y - Ax \rVert \le 2\varepsilon$. Vì $h_T$ là $2k$-thưa,
$$ (1 - \delta) \lVert h_T \rVert^2 \le \lVert A h_T \rVert^2 = \langle A h_T, Ah \rangle - \sum_{j \ge 2} \langle A h_T, A h_{S_j} \rangle . $$
Số hạng đầu không vượt quá $\sqrt{1 + \delta} \, \lVert h_T \rVert \cdot 2\varepsilon$. Trong các số hạng còn lại, $h_T = h_{S_0} + h_{S_1}$, và @lem:cpsr-disjoint chặn mỗi tích vô hướng bởi $\delta (\lVert h_{S_0} \rVert + \lVert h_{S_1} \rVert) \lVert h_{S_j} \rVert \le \sqrt2 \, \delta \lVert h_T \rVert \lVert h_{S_j} \rVert$. Nếu $h_T = 0$, cận tiếp theo là hiển nhiên. Nếu không, ta chia cho $(1 - \delta) \lVert h_T \rVert$ và dùng bước 1:
$$ \lVert h_T \rVert \le \alpha \varepsilon + \rho a , \qquad \alpha = \frac{2 \sqrt{1 + \delta}}{1 - \delta} . $$

*Bước 4: kết thúc.* Ta thay @eq:cpsr-cone vào cận cuối và giải theo $\lVert h_T \rVert$. Điều này làm được vì $\rho < 1$, và nó cho $\lVert h_T \rVert \le \frac{\alpha\varepsilon + 2\rho b}{1 - \rho}$. Cuối cùng
$$ \lVert h \rVert \le \lVert h_T \rVert + \sum_{j \ge 2} \lVert h_{S_j} \rVert \le \lVert h_T \rVert + a \le 2 \lVert h_T \rVert + 2b \le \frac{2\alpha}{1 - \rho} \varepsilon + \frac{2(1 + \rho)}{1 - \rho} b . $$
:::

Nếu $x$ là $k$-thưa và $\varepsilon = 0$, vế phải của @eq:cpsr-stable là $0$. Vậy định lý chứa cả sự khôi phục chính xác, với điều kiện yếu hơn $\delta_{2k} < 0.4142$ (@exr:cpsr-stable-exact).

::: example ex:cpsr-constants (Các hằng số với $\delta = 0.2$)
Cho $\delta_{2k} = 0.2$. Khi đó $\rho = \frac{0.2 \sqrt2}{0.8} = 0.35355$, và
$$ C_0 = \frac{2 \cdot 1.35355}{0.64645} = 4.1877 , \qquad C_1 = \frac{4 \sqrt{1.2}}{0.8 \cdot 0.64645} = 8.4728 . $$
Một sai số có độ lớn $0.001$ trong dữ liệu làm kết quả khôi phục của một vectơ $k$-thưa dời đi nhiều nhất $0.0085$. Nếu ta biết giá, bình phương tối thiểu với các cột ấy sẽ có sai số nhiều nhất là $\frac{\varepsilon}{\sqrt{1 - \delta}} = 1.118 \, \varepsilon$. Vậy cái giá phải trả vì không biết giá của vectơ là một thừa số hằng. @fig:cpsr-constants cho thấy các hằng số tăng thế nào theo $\delta_{2k}$.
:::

::: figure fig:cpsr-constants {fig=c6-cpsr-constants width=0.7}
Các hằng số $C_0$ (nét liền) và $C_1$ (nét đứt) của @thm:cpsr-stable-recovery. Cả hai tiến tới $\infty$ khi $\delta_{2k}$ tiến gần $\sqrt2 - 1$, và tại $\delta_{2k} = 0$ chúng là $2$ và $4$.
:::

Số hạng đầu có ý nghĩa gì? Cho độ lớn các thành phần của $x$, theo thứ tự giảm dần, là $1, \frac14, \frac19, \dots$. Khi đó $\sigma_k(x)_1 \le \sum_{j > k} \frac{1}{j^2} \le \frac1k$, và định lý chặn sai số với $\varepsilon = 0$ bởi $C_0 k^{-3/2}$. Xấp xỉ tốt nhất với $k$ số hạng, mà muốn có nó ta phải biết $x$, cũng có sai số cỡ $k^{-3/2}$. Vậy theo đuổi cơ sở làm tốt gần bằng một người nhìn thấy tín hiệu.

::: example ex:cpsr-noise (Vectơ xuyên suốt khi có nhiễu)
Ta lấy vectơ xuyên suốt $x$ và ma trận của @ex:cpsr-vector, rồi cộng vào mỗi số trong $64$ số liệu một sai số có phân phối chuẩn với độ lệch chuẩn $0.05$. Vectơ sai số có chuẩn $\varepsilon = 0.368$. Nghiệm $z$ của @eq:cpsr-noisy có $33$ thành phần khác không và sai số $\lVert z - x \rVert = 0.771$, tức là $2.1 \, \varepsilon$. Một phép tìm ngẫu nhiên như trong @sec:cpsr-isometry cho $\delta_{16} \ge \delta_8 \ge 1.1$ với ma trận này. Vậy giả thiết của định lý không đúng, và ở đây định lý không cho con số nào.

Các thành phần của $z$ tại $8$ vị trí đúng có độ lớn ít nhất $1.00$, còn thành phần lớn nhất tại một vị trí sai có độ lớn $0.12$. Vậy đồ thị của $z$ cho thấy giá. Nếu bây giờ ta giải một bài toán bình phương tối thiểu chỉ với $8$ cột này, sai số giảm xuống $0.171$. Nghiệm thứ nhất quá nhỏ ở các thành phần lớn, vì chuẩn 1 phạt các thành phần này. Bước thứ hai sửa điều này.
:::

## Điều kiện tốt nhất

Số $\sqrt2 - 1$ thuộc về chứng minh này chứ không thuộc về bài toán. Cai và Zhang chứng minh rằng $\delta_{2k} < \frac{1}{\sqrt2} \approx 0.707$ là đủ cho sự khôi phục ổn định, và không hằng số lớn hơn nào có thể đứng ở đó với mọi $k$ [@caizhang2014]. @exr:cpsr-sharp nói về phần thứ hai.

## Lasso

Người ta thường giải lasso (@def:prox-lasso), với $\frac12 \lVert Az - y \rVert^2 + \lambda \lVert z \rVert_1$, thay cho @eq:cpsr-noisy. Hai bài toán liên hệ chặt chẽ với nhau. Nếu $z$ là nghiệm của lasso với một $\lambda > 0$ nào đó, thì $z$ cũng là nghiệm của @eq:cpsr-noisy với $\varepsilon = \lVert Az - y \rVert$. Thật vậy, nếu $\lVert Aw - y \rVert \le \varepsilon$, thì $\lambda \lVert w \rVert_1 \ge \lambda \lVert z \rVert_1$, vì $z$ có tổng nhỏ nhất. Vậy định lý áp dụng được cho $z$ mỗi khi $\varepsilon$ này không nhỏ hơn độ lớn của sai số $e$.

::: check chk:cpsr-stable
1. Bước nào của chứng minh dùng việc $z$ là một nghiệm của @eq:cpsr-noisy, và những bước nào đúng với mọi $z$?
2. Điều gì xảy ra với cận nếu ta lấy $\varepsilon$ lớn gấp mười lần? Có thể có gì sai nếu nó quá nhỏ?
3. Cho $x$ có $100$ thành phần có độ lớn $1$ và các thành phần khác bằng $0$, và cho $k = 25$. Số hạng đầu của @eq:cpsr-stable lớn bao nhiêu với $C_0 = 4.1877$?
:::
