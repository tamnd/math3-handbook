---
title: Ánh xạ logistic
source: content/N10-dynamical-systems/07-logistic-family/01-logi-family.md
source_hash: "68b729a9"
translator: agent
reviewed_by: ""
---

Ánh xạ logistic là ánh xạ phi tuyến đơn giản nhất của một khoảng, một parabol, và động lực của nó đã chứa phần lớn các hiện tượng của tập sách này. Mục này giới thiệu nó, tìm xem nó đến từ đâu, và chứng minh rằng các quỹ đạo của nó hiền hòa chừng nào $\mu \le 3$.

## Từ phương trình logistic đến ánh xạ logistic

Phương trình logistic @eq:ode-logistic của N1, $y' = r y (1 - y/K)$, mô tả một quần thể tăng trưởng liên tục về phía sức chứa $K$. Các nghiệm của nó đơn điệu và dần tới $K$. Phương pháp Euler với bước $h > 0$ thay nó bằng phép truy hồi
$$ y_{n+1} = y_n + h r y_n \left( 1 - \frac{y_n}{K} \right) . $$
Đặt $\mu = 1 + hr$ và $x_n = \dfrac{hr}{\mu K} \, y_n$. Một phép tính ngắn cho
$$ x_{n+1} = \mu x_n (1 - x_n) . $$ {#eq:logi-euler}
Vậy lược đồ Euler là ánh xạ logistic với $\mu = 1 + hr$, trong một biến đã đổi tỉ lệ. Sức chứa $y = K$ trở thành điểm bất động $x = hr/\mu = 1 - 1/\mu$. Khi bước $h$ nhỏ, $\mu$ gần $1$ và lược đồ bám theo các nghiệm. Khi $hr > 2$, lược đồ đi vào một dao động lâu dài quanh sức chứa, như mục sau cho thấy, dù phương trình mà nó xuất phát không bao giờ như vậy. Một quần thể côn trùng sinh sản mỗi năm một lần được mô tả bằng phép truy hồi tốt hơn bằng phương trình, và May đã đề xuất @eq:logi-euler làm một mô hình như thế [@may1976].

::: definition def:logi-logistic-map (Ánh xạ logistic)
Với $0 < \mu \le 4$, **ánh xạ logistic** là $f_\mu \colon [0, 1] \to [0, 1]$, $f_\mu(x) = \mu x (1 - x)$. Các ánh xạ $f_\mu$ tạo thành *họ logistic*.
:::

Đồ thị của $f_\mu$ là một parabol quay bề lõm xuống dưới, với $f_\mu(0) = f_\mu(1) = 0$ và giá trị lớn nhất $f_\mu(\frac12) = \mu/4$. Vậy $f_\mu$ ánh xạ $[0, 1]$ vào chính nó đúng khi $\mu \le 4$. Nó tăng trên $[0, \frac12]$ và giảm trên $[\frac12, 1]$, điểm tới hạn duy nhất của nó là $\frac12$, và nó đối xứng: $f_\mu(1 - x) = f_\mu(x)$. Đạo hàm của nó là $f_\mu'(x) = \mu (1 - 2x)$.

Theo @ex:orb-logistic-fixed, các điểm bất động của $f_\mu$ là $0$ và $p_\mu = 1 - 1/\mu$, điểm này nằm trong $(0, 1)$ khi $\mu > 1$. Các nhân tử là $f_\mu'(0) = \mu$ và $f_\mu'(p_\mu) = 2 - \mu$. Vậy $0$ hút khi $\mu < 1$ và đẩy khi $\mu > 1$, còn $p_\mu$ hút khi $1 < \mu < 3$ và đẩy khi $\mu > 3$, theo @thm:orb-attracting và @prop:orb-repelling. Tại $\mu = 1$ hai điểm bất động gặp nhau tại $0$ và trao đổi tính ổn định cho nhau.

## Dáng điệu toàn cục với tốc độ tăng trưởng nhỏ

Đạo hàm cho biết điều gì xảy ra gần một điểm bất động. Với $\mu \le 3$ ta có thể nói điều gì xảy ra với mọi quỹ đạo. Chứng minh dùng một sự kiện về các ánh xạ đơn điệu.

::: lemma lem:logi-monotone (Quỹ đạo của một ánh xạ tăng)
Cho $g$ là một ánh xạ liên tục không giảm của một khoảng $[a, b]$ vào chính nó. Khi đó mọi quỹ đạo của $g$ đơn điệu và hội tụ tới một điểm bất động của $g$.
:::

::: proof
Cho $x \in [a, b]$ với $g(x) \ge x$. Vì $g$ không giảm nên $g^2(x) \ge g(x)$, và bằng quy nạp $g^{n+1}(x) \ge g^n(x)$ với mọi $n$. Quỹ đạo tăng, bị chặn bởi $b$ và có một giới hạn $L$, và $g(L) = L$ do tính liên tục. Trường hợp $g(x) \le x$ cũng vậy với các bất đẳng thức đảo chiều.
:::

::: theorem thm:logi-global (Ánh xạ logistic với tốc độ tăng trưởng nhỏ)
Cho $0 < \mu \le 3$.

1. Nếu $\mu \le 1$ thì $f_\mu^n(x) \to 0$ với mọi $x \in [0, 1]$.
2. Nếu $1 < \mu \le 3$ thì $f_\mu^n(x) \to p_\mu$ với mọi $x \in (0, 1)$, trong khi $0$ là điểm bất động và $f_\mu(1) = 0$.
:::

::: proof
Viết $f = f_\mu$ và $p = p_\mu$. Với $x > 0$ ta có
$$ f(x) - x = \mu x (p - x) , $$ {#eq:logi-above-diagonal}
nên đồ thị nằm phía trên đường chéo trên $(0, p)$ và phía dưới nó ở bên phải $p$.

1. Nếu $\mu \le 1$ thì $p \le 0$, và @eq:logi-above-diagonal cho $f(x) < x$ với $x \in (0, 1]$. Quỹ đạo của $x$ giảm và bị chặn dưới bởi $0$, nên nó hội tụ, và giới hạn của nó là một điểm bất động. Điểm bất động duy nhất trong $[0, 1]$ là $0$.

2. Cho $1 < \mu \le 2$, sao cho $0 < p \le \frac12$, và $f$ tăng trên $[0, p]$ và trên $[p, \frac12]$. Nếu $0 < x < p$ thì $x < f(x) < f(p) = p$, nên quỹ đạo tăng bên trong $(0, p)$, và giới hạn của nó là một điểm bất động trong $(0, p]$, tức là $p$. Nếu $p \le x \le \frac12$ thì $p = f(p) \le f(x) \le x$, nên quỹ đạo giảm tới một điểm bất động trong $[p, \frac12]$, lại là $p$. Nếu $\frac12 < x < 1$ thì $f(x) = f(1 - x)$ nằm trong $(0, \mu/4] \subseteq (0, \frac12]$, và quỹ đạo tiếp tục như trong hai trường hợp đầu.

   Cho $2 < \mu \le 3$, sao cho $\frac12 < p \le \frac23$. Xét khoảng $I = [\frac12, \mu/4]$, trên đó $f$ giảm. Ảnh của nó là $[f(\mu/4), \mu/4]$, và
   $$ f\left( \frac{\mu}{4} \right) = \frac{\mu^2 (4 - \mu)}{16} \ge \frac12 , $$
   vì $\varphi(\mu) = \mu^2 (4 - \mu)$ có $\varphi(2) = 8$, $\varphi(3) = 9$ và chỉ một điểm tới hạn trong $[2, 3]$, một cực đại tại $\frac83$. Vậy $f(I) \subseteq I$, và $g = f^2$ là một ánh xạ không giảm của $I$ vào chính nó. Theo @lem:logi-monotone, $g^n(x)$ hội tụ tới một điểm bất động của $g$ trong $I$ với mọi $x \in I$. Các điểm bất động của $f^2$ là $0$, $p$ và các điểm của chu trình $2$ điểm của @ex:orb-logistic-two-cycle, chu trình này chỉ tồn tại khi $\mu > 3$; tại $\mu = 3$ nhân tử bậc hai của nó là $9x^2 - 12x + 4 = (3x - 2)^2$, với nghiệm $p = \frac23$. Vậy $g^n(x) \to p$ với $x \in I$, và khi đó $f^{2n+1}(x) = g^n(f(x)) \to p$ cũng vậy.

   Còn phải chứng tỏ rằng mọi quỹ đạo xuất phát từ $(0, 1)$ đều đi vào $I$. Nếu $\frac{\mu}{4} < x < 1$ thì $0 < f(x) < f(\mu/4) \le \frac{\mu}{4}$, vì $f$ giảm trên $[\frac12, 1]$, nên $f(x)$ nằm trong $(0, \frac12)$ hoặc trong $I$. Nếu $0 < x < \frac12$, quỹ đạo tăng chừng nào nó còn ở trong $(0, \frac12)$, theo @eq:logi-above-diagonal. Nó không thể ở đó mãi, vì khi đó giới hạn của nó sẽ là một điểm bất động trong $(0, \frac12]$. Điểm đầu tiên $f(y)$ của quỹ đạo với $f(y) \ge \frac12$ thỏa $f(y) \le f(\frac12) = \mu/4$, nên nó nằm trong $I$.
:::

@fig:logi-cobwebs cho thấy các biểu đồ mạng nhện tại bốn giá trị của $\mu$. Tại $\mu = 2.5$ quỹ đạo xoắn vào $p_\mu = 0.6$, đúng như định lý nói. Tại $\mu = 3.2$ và $3.5$ điểm bất động đẩy, và quỹ đạo đi vào một chu trình chu kỳ $2$ hoặc $4$. Tại $\mu = 3.9$ nó không đi vào gì cả.

::: figure fig:logi-cobwebs {fig=n10-logi-cobwebs panels=4 width=1.0}
Các biểu đồ mạng nhện của $f_\mu$ từ $x_0 = 0.2$, cùng đường chéo (nét đứt). $30$ bước đầu tiên mảnh và màu xám, và chu trình mà quỹ đạo đi vào được vẽ bằng màu nhấn. (a) $\mu = 2.5$: điểm bất động $0.6$. (b) $\mu = 3.2$: một chu trình chu kỳ $2$. (c) $\mu = 3.5$: một chu trình chu kỳ $4$. (d) $\mu = 3.9$: không có chu trình nào xuất hiện, và $40$ bước đầu tiên được vẽ.
:::

Tại $\mu = 3$ nhân tử của $p_\mu$ là $-1$, và @thm:orb-attracting không áp dụng được, nhưng định lý vẫn cho sự hội tụ. Sự hội tụ này chậm: khoảng cách tới $p_\mu$ giảm gần như $1/\sqrt{n}$, như tại điểm bất động trung hòa của @ex:orb-neutral.

::: check chk:logi-family
1. Với những bước $h$ nào thì lược đồ Euler của phương trình logistic cho một ánh xạ logistic có một điểm bất động hút tại sức chứa?
2. Tìm $p_\mu$ và nhân tử của nó với $\mu = 2.5$ và với $\mu = 4$.
3. Vì sao chứng minh của @thm:logi-global với $2 < \mu \le 3$ làm việc với $f^2$ trên $I$, mà không với $f$?
:::
