---
title: "Chuẩn của các biến quen thuộc"
source: content/P8-high-dimensional-probability/01-sub-gaussian/03-sgv-examples.md
source_hash: "47258b1c"
translator: agent
reviewed_by: ""
---

Với một phân phối cho trước, hàm $s \mapsto \mathbb{E}\exp(X^2/s^2)$ giảm, và chuẩn là nơi hàm này đi qua mức 2.

::: example ex:sgv-norms (Bốn chuẩn)
1. Cho $\varepsilon_1$ là một dấu ngẫu nhiên, nên $\varepsilon_1 = \pm 1$, mỗi giá trị với xác suất $\frac{1}{2}$. Khi đó $\varepsilon_1^2 = 1$, và phương trình $e^{1/s^2} = 2$ cho $\lVert \varepsilon_1 \rVert_{\psi_2} = 1/\sqrt{\log 2} \approx 1.2011$.
2. Cho $g$ là một biến Gauss chuẩn tắc. Theo tích phân trong chứng minh của @thm:sgv-equivalence, $\mathbb{E}\exp(g^2/s^2) = (1 - 2/s^2)^{-1/2}$ với $s^2 > 2$. Giá trị này bằng 2 khi $1 - 2/s^2 = \frac{1}{4}$, nên $\lVert g \rVert_{\psi_2} = \sqrt{8/3} \approx 1.6330$. Một biến Gauss có kỳ vọng 0 và phương sai $\sigma^2$ có chuẩn $\sigma\sqrt{8/3}$.
3. Cho $X$ nhận mỗi giá trị $a$ và $-a$ với xác suất $q$, và nhận giá trị 0 trong trường hợp còn lại, trong đó $a > 0$ và $0 < q \le \frac{1}{2}$. Khi đó $1 - 2q + 2q\,e^{a^2/s^2} = 2$ cho
$$ \lVert X \rVert_{\psi_2} = \frac{a}{\sqrt{\log(1 + \frac{1}{2q})}} . $$ {#eq:sgv-three-points}
4. Cho $X$ có phân phối đều trên $[-1, 1]$. Phương trình $\int_0^1 e^{x^2/s^2}\,dx = 2$ không có nghiệm ở dạng đóng. Chương trình của @sec:sgv-computing cho $0.7727$ (xem thêm @exr:sgv-uniform).
:::

Hãy xét phân phối thứ ba khi $q$ nhỏ. Độ lệch chuẩn của nó là $a\sqrt{2q}$, nhỏ hơn nhiều so với chuẩn của nó: với $a = 1$ và $q = 0.05$, hai số này là $0.316$ và $0.646$. Chuẩn nhận ra những giá trị lớn hiếm gặp, còn phương sai hầu như không nhận ra chúng. Với $a = 1/\sqrt{2q}$ phương sai bằng 1 với mọi $q$, nhưng chuẩn tiến tới vô cực khi $q \to 0$. Vậy một định lý có hằng số phụ thuộc vào chuẩn đòi hỏi nhiều hơn một cận cho phương sai. @fig:sgv-psi2 vẽ phân phối thứ nhất, thứ hai và thứ tư.

::: figure fig:sgv-psi2 {fig=p8-sgv-psi2 width=0.8}
Hàm $s \mapsto \mathbb{E}\exp(X^2/s^2)$ cho phân phối đều trên $[-1, 1]$ (đường cong bên trái), một dấu ngẫu nhiên (ở giữa) và một biến Gauss chuẩn tắc (bên phải). Mỗi đường cong đi qua mức 2 (nét đứt) tại chuẩn dưới Gauss: $0.773$, $1.201$ và $1.633$. Đường cong của biến Gauss ra vô cực tại $s = \sqrt{2}$.
:::

## Đó là một chuẩn

::: proposition prop:sgv-norm (Các quy tắc cho chuẩn dưới Gauss) {lean="none: Mathlib không có chuẩn Orlicz"}
1. Nếu đồng nhất các biến bằng nhau hầu chắc chắn thì các biến dưới Gauss trên một không gian xác suất lập thành một không gian vectơ, và $\lVert \cdot \rVert_{\psi_2}$ là một chuẩn trên không gian đó. Nếu $|X| \le |Y|$ hầu chắc chắn thì $\lVert X \rVert_{\psi_2} \le \lVert Y \rVert_{\psi_2}$.
2. Nếu $|X| \le M$ hầu chắc chắn thì $\lVert X \rVert_{\psi_2} \le M/\sqrt{\log 2}$.
3. $\mathbb{E}[X^2] \le \lVert X \rVert_{\psi_2}^2$.
4. $\lVert X - \mathbb{E}[X] \rVert_{\psi_2} \le 2\lVert X \rVert_{\psi_2}$.
:::

::: proof
1. Sau định nghĩa ta đã thấy rằng chỉ $X = 0$ có chuẩn 0. Quy tắc $\lVert aX \rVert_{\psi_2} = |a|\,\lVert X \rVert_{\psi_2}$ và tính đơn điệu suy ra từ định nghĩa. Để chứng minh bất đẳng thức tam giác, đặt $a = \lVert X \rVert_{\psi_2}$ và $b = \lVert Y \rVert_{\psi_2}$. Nếu một trong hai số là $\infty$, hoặc nếu một trong hai số là 0 và biến tương ứng bằng 0 hầu chắc chắn, thì không có gì phải chứng minh. Bây giờ giả sử cả hai số dương và hữu hạn. Hàm $x \mapsto e^{x^2}$ lồi, và nó tăng với $x \ge 0$. Vậy
$$ \exp\Big(\frac{(X + Y)^2}{(a + b)^2}\Big) \le \exp\Big(\Big(\frac{a}{a + b}\cdot\frac{|X|}{a} + \frac{b}{a + b}\cdot\frac{|Y|}{b}\Big)^2\Big) \le \frac{a}{a + b}\,e^{X^2/a^2} + \frac{b}{a + b}\,e^{Y^2/b^2} . $$
Theo @eq:sgv-attained, kỳ vọng của vế phải không vượt quá 2, nên $\lVert X + Y \rVert_{\psi_2} \le a + b$.
2. Với $s = M/\sqrt{\log 2}$ ta có $\exp(X^2/s^2) \le e^{\log 2} = 2$.
3. Với $K = \lVert X \rVert_{\psi_2} > 0$, bất đẳng thức $1 + x \le e^x$ cho $1 + \mathbb{E}[X^2]/K^2 \le \mathbb{E}\exp(X^2/K^2) \le 2$.
4. Đặt $K = \lVert X \rVert_{\psi_2} > 0$ và $m = \mathbb{E}[X]$. Áp dụng bất đẳng thức Jensen cho hàm lồi $x \mapsto e^{x^2/K^2}$, ta được $e^{m^2/K^2} \le 2$. Vậy biến hằng $m$ có chuẩn không quá $K$, và bất đẳng thức tam giác cho $\lVert X - m \rVert_{\psi_2} \le 2K$.
:::

Phần 4 cho phép ta trừ đi kỳ vọng với cái giá là một nhân tử 2. Bước này gọi là quy tâm. Nếu thiếu bước này thì cận $\mathbb{E}[e^{\lambda X}] \le e^{K^2\lambda^2}$ sai, như @fig:sgv-centring cho thấy với một đồng xu. Biến $1 + \varepsilon_1$ có các giá trị 0 và 2, kỳ vọng 1 và chuẩn $K = 2/\sqrt{\log 3} \approx 1.908$. Gần $\lambda = 0$, hàm sinh mômen của biến này là $1 + \lambda + O(\lambda^2)$, còn $e^{K^2\lambda^2}$ chỉ là $1 + O(\lambda^2)$.

::: figure fig:sgv-centring {fig=p8-sgv-centring width=1.0 panels=2}
Quy tâm. (a) Với một dấu ngẫu nhiên, $\mathbb{E}[e^{\lambda\varepsilon_1}] = \cosh\lambda$ (nét liền) nằm dưới $e^{\lambda^2/2}$ (nét đứt), và thấp hơn nhiều so với $e^{K^2\lambda^2}$ với $K^2 = 1/\log 2$ (chấm chấm). (b) Biến $1 + \varepsilon_1$ có kỳ vọng 1 và chuẩn $K = 1.908$. Hàm $\frac{1}{2}(1 + e^{2\lambda})$ (nét liền) nằm trên $e^{K^2\lambda^2}$ (chấm chấm) từ 0 đến điểm được đánh dấu $\lambda = 0.3175$.
:::

::: check chk:sgv-examples
1. Hãy tìm $\lVert X \rVert_{\psi_2}$ khi $X$ có các giá trị 1 và 0, mỗi giá trị với xác suất $\frac{1}{2}$, rồi tìm chuẩn của $X - \frac{1}{2}$.
2. Hãy chặn chuẩn của một biến Gauss có kỳ vọng 3 và phương sai 4.
:::
