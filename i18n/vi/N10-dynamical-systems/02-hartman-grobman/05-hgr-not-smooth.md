---
title: Phép liên hợp trơn tới mức nào?
source: content/N10-dynamical-systems/02-hartman-grobman/05-hgr-not-smooth.md
source_hash: "39cdce14"
translator: agent
reviewed_by: ""
---

Định lý Hartman-Grobman cho một phép đồng phôi và không hơn. Mục này chỉ ra rằng một phép liên hợp trơn hơn có thể không tồn tại, vì hai lý do. Một phép đồng phôi quên các trị riêng, còn một vi phôi thì không thể quên. Và ngay cả khi các trị riêng khớp nhau, một cộng hưởng giữa chúng có thể ngăn cản một phép liên hợp thuộc lớp $C^2$.

## Một phép liên hợp quên các trị riêng

Các ánh xạ $f(x) = x/2$ và $g(x) = x/4$ của $\mathbb{R}$ là liên hợp tô pô. Phép đồng phôi $h(x) = x |x|$ thỏa
$$ h(f(x)) = \frac{x}{2} \cdot \frac{|x|}{2} = \frac{h(x)}{4} = g(h(x)) . $$
Nó thuộc lớp $C^1$, nhưng $h'(0) = 0$, và nghịch đảo $\operatorname{sign}(y) \sqrt{|y|}$ của nó không khả vi tại $0$. Không vi phôi nào làm tốt hơn được. Nếu $k$ là một vi phôi gần $0$ với $k(0) = 0$ và $k \circ f = g \circ k$, quy tắc dây chuyền tại $0$ cho $k'(0)/2 = k'(0)/4$, nên $k'(0) = 0$.

Cùng lập luận đó đúng trong mọi số chiều. Nếu $k$ là một vi phôi $C^1$ với $k(p) = q$ và $k \circ f = g \circ k$ thì $Dk(p) \, Df(p) = Dg(q) \, Dk(p)$, nên $Df(p)$ và $Dg(q)$ là các ma trận đồng dạng. Một phép đồng phôi chỉ giữ lại số chiều của các không gian con ổn định và không ổn định và, với ánh xạ, việc $A$ giữ hay đảo hướng trên mỗi không gian con đó. @exr:hgr-classify làm rõ điều này cho các ánh xạ tuyến tính.

Vậy câu hỏi là $f$ có liên hợp với chính $Df(p)$ bởi một ánh xạ trơn hay không. Ở đây một vật cản mới xuất hiện.

## Cộng hưởng

::: definition def:hgr-resonance (Giá trị riêng cộng hưởng)
Cho $\lambda_1, \ldots, \lambda_n$ là các trị riêng của một ma trận $A$, liệt kê kể cả bội. Một *cộng hưởng cấp $m$* là một hệ thức
$$ \lambda_i = \lambda_1^{m_1} \lambda_2^{m_2} \cdots \lambda_n^{m_n} , $$ {#eq:hgr-resonance}
với các số nguyên $m_j \ge 0$ và $m_1 + \cdots + m_n = m \ge 2$. Các trị riêng là **giá trị riêng cộng hưởng** nếu có một cộng hưởng ở một cấp nào đó.
:::

Các trị riêng $2$ và $4$ là cộng hưởng, vì $4 = 2^2$. Các trị riêng $\frac12$ và $3$ không thỏa cộng hưởng nào: mọi tích $2^{-m_1} 3^{m_2}$ với $m_1 + m_2 \ge 2$ đều khác $\frac12$ và khác $3$, theo tính duy nhất của phân tích ra thừa số. Một cộng hưởng là điều cho phép một số hạng bậc hai trong $f$ sống sót qua mọi phép đổi tọa độ đa thức, như mệnh đề tiếp theo chỉ ra.

::: proposition prop:hgr-no-c2 (Một ánh xạ cộng hưởng không có tuyến tính hóa $C^2$)
Cho $f(x, y) = (2x, \, 4y + x^2)$ và $A = \operatorname{diag}(2, 4)$.

1. Ánh xạ $h(x, y) = (x, \, y + g(x))$ với $g(x) = -\dfrac{x^2 \log|x|}{4 \log 2}$ và $g(0) = 0$ là một vi phôi $C^1$ của mặt phẳng với $h \circ f = A \circ h$.
2. Không có vi phôi $C^2$ nào $k$ xác định gần $0$ với $k(0) = 0$ thỏa $k \circ f = A \circ k$ gần $0$.
:::

::: proof
1. Phương trình $h \circ f = A \circ h$ nói rằng $4y + x^2 + g(2x) = 4y + 4g(x)$, tức là $g(2x) = 4g(x) - x^2$. Với $c = -1/(4 \log 2)$,
$$ g(2x) = 4 c x^2 (\log 2 + \log|x|) = 4 g(x) + 4 c \log 2 \cdot x^2 = 4 g(x) - x^2 . $$
Với $x \ne 0$, $g'(x) = c (2x \log|x| + x)$, dần tới $0$ khi $x \to 0$. Và $(g(x) - g(0))/x = c x \log|x| \to 0$, nên $g'(0) = 0$ và $g$ thuộc lớp $C^1$. Ánh xạ $h$ có nghịch đảo $C^1$ là $(x, y) \mapsto (x, y - g(x))$.

2. Giả sử $k$ là một ánh xạ như vậy. Định lý Taylor viết $k(z) = Lz + Q(z) + o(|z|^2)$ với $L = Dk(0)$ khả nghịch và $Q$ là một ánh xạ bậc hai. Các số hạng bậc nhất trong $k \circ f = A \circ k$ cho $LA = AL$. Vì $A$ là ma trận chéo với các phần tử phân biệt, $L = \operatorname{diag}(a, d)$ với $a d \ne 0$. Các số hạng bậc hai cho
$$ L \begin{pmatrix} 0 \\ x^2 \end{pmatrix} + Q(2x, 4y) = A \, Q(x, y) . $$
Viết thành phần thứ hai của $Q$ là $\alpha x^2 + \beta x y + \gamma y^2$. Thành phần thứ hai của phương trình là $d x^2 + 4 \alpha x^2 + 8 \beta x y + 16 \gamma y^2 = 4 \alpha x^2 + 4 \beta x y + 4 \gamma y^2$. Các hệ số của $x^2$ cho $d = 0$, một mâu thuẫn.
:::

Phần thứ hai cho thấy cộng hưởng đi vào ở đâu. Hệ số $\alpha$ của phép đổi tọa độ được nhân với $2^2$ ở vế trái, từ $Q(Ax)$, và với $4$ ở vế phải, từ $AQ$. Hai số này bằng nhau vì $4 = 2^2$, nên $\alpha$ triệt tiêu và không thể hấp thụ số hạng $d x^2$. Nếu không có cộng hưởng, ta có thể giải ra $\alpha$. @fig:hgr-resonance vẽ các phép liên hợp của mục này.

::: figure fig:hgr-resonance {fig=n10-hgr-resonance panels=2 width=1.0}
(a) Phép liên hợp $h(x) = x|x|$ từ $x/2$ tới $x/4$, có hệ số góc tại $0$ bằng $0$. (b) Với ánh xạ cộng hưởng $f(x, y) = (2x, 4y + x^2)$, các đường cong $y = c + x^2 \log_2|x| / 4$ mà phép liên hợp $C^1$ của @prop:hgr-no-c2 gửi tới các đường thẳng $y = c$. Chúng cong tại $0$ như $x^2 \log|x|$, hàm không có đạo hàm cấp hai tại đó.
:::

## Tuyến tính hóa trơn

Khi các trị riêng không cộng hưởng, mọi số hạng đa thức có thể lần lượt bị loại bỏ, và Sternberg đã chỉ ra rằng với các ánh xạ trơn, kết quả hội tụ tới một phép liên hợp trơn [@sternberg1957].

::: theorem thm:hgr-sternberg (Định lý Sternberg cho phép co)
Cho $f$ là một ánh xạ $C^\infty$ gần một điểm bất động $p$ sao cho các trị riêng của $A = Df(p)$ có $0 < |\lambda_i| < 1$ và không cộng hưởng. Khi đó có một vi phôi $C^\infty$ $k$ gần $p$ với $k(p) = 0$ và $k \circ f = A \circ k$.
:::

Ta không chứng minh @thm:hgr-sternberg. Về sau Sternberg đã mở rộng nó cho mọi điểm bất động hyperbolic. Trong số chiều một, một cộng hưởng sẽ nói rằng $\lambda = \lambda^m$ với $m \ge 2$, điều không thể xảy ra khi $0 < |\lambda| < 1$. @sec:hgr-koenigs chứng minh đầy đủ trường hợp một chiều, với một công thức cho phép liên hợp.

::: check chk:hgr-not-smooth
1. Tìm một phép đồng phôi của $\mathbb{R}$ liên hợp $x \mapsto 2x$ với $x \mapsto 8x$.
2. Các trị riêng $\frac13$ và $\frac19$ có cộng hưởng không? Còn $\frac12$ và $\frac13$ thì sao?
3. Chứng minh rằng $f(x, y) = (2x, 3y + x^2)$ liên hợp với $\operatorname{diag}(2, 3)$ bởi $h(x, y) = (x, y + c x^2)$ với một $c$ nào đó.
:::
