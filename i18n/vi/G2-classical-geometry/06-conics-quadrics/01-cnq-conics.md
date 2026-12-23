---
title: Cônic trong mặt phẳng
source: content/G2-classical-geometry/06-conics-quadrics/01-cnq-conics.md
source_hash: "041b83ce"
translator: agent
reviewed_by: ""
---

Chương trình phổ thông định nghĩa [[ellipse|elip]] bằng hai tiêu điểm, [[parabola]] bằng một tiêu điểm và một đường chuẩn, và [[hyperbola|hypebol]] lại bằng hai tiêu điểm. Một định nghĩa bao quát cả ba. Nó dùng một điểm, một đường thẳng và một tỉ số.

::: definition def:cnq-conic-focus (Cônic theo tiêu điểm và đường chuẩn)
Cho $F$ là một điểm của mặt phẳng, cho $d$ là một đường thẳng không chứa $F$, và cho $e > 0$. Tập các điểm $P$ với
$$ |PF| = e \cdot \operatorname{dist}(P, d) $$
là cônic với tiêu điểm $F$, đường chuẩn $d$ và tâm sai $e$.
:::

::: lean def:cnq-conic-focus
:::

::: definition def:cnq-eccentricity (Tâm sai và loại)
Cônic của @def:cnq-conic-focus là một elip khi $e < 1$, một parabol khi $e = 1$ và một hypebol khi $e > 1$. Số $e$ là [[eccentricity|tâm sai]] của nó.
:::

::: lean def:cnq-eccentricity
:::

@fig:cnq-focus-directrix cho thấy một cônic của mỗi loại với cùng một tiêu điểm và đường chuẩn.

::: figure fig:cnq-focus-directrix {fig=g2-cnq-focus-directrix}
Ba cônic với tiêu điểm $F$ và đường chuẩn $d$. (a) Elip với $e = 1/2$. (b) Parabol với $e = 1$. (c) Hypebol với $e = 2$, với cả hai nhánh. Tại mỗi điểm $P$ được đánh dấu, đoạn $PF$ có độ dài bằng $e$ lần độ dài đoạn từ $P$ đến $d$.
:::

## Các phương trình

Đặt tiêu điểm tại $F = (0, 0)$ và đường chuẩn tại $x = -p$ với $p > 0$. Bình phương điều kiện cho $x^2 + y^2 = e^2 (x + p)^2$, hay
$$ (1 - e^2) x^2 - 2 e^2 p x + y^2 = e^2 p^2 . $$ {#eq:cnq-focus-equation}
Với $e = 1$ phương trình này là $y^2 = 2p(x + p/2)$, một parabol có đỉnh tại $(-p/2, 0)$, ở giữa tiêu điểm và đường chuẩn. Với $e \ne 1$ ta bổ sung thành bình phương theo $x$. Với $x_0 = e^2 p / (1 - e^2)$ và $a = e p / |1 - e^2|$, phương trình trở thành
$$ \frac{(x - x_0)^2}{a^2} + \frac{y^2}{a^2 (1 - e^2)} = 1 . $$
Nếu $e < 1$, đặt $b^2 = a^2 (1 - e^2)$. Khi đó cônic là elip $X^2/a^2 + y^2/b^2 = 1$ trong tọa độ $X = x - x_0$. Nếu $e > 1$, đặt $b^2 = a^2 (e^2 - 1)$. Khi đó cônic là hypebol $X^2/a^2 - y^2/b^2 = 1$.

Trong tọa độ $X$, tiêu điểm là điểm $X = -x_0$, cách tâm một khoảng $|x_0| = e a$, và đường chuẩn là đường thẳng cách tâm một khoảng $|x_0 + p| = a / e$. Các phương trình đối xứng qua $X \mapsto -X$, nên phép phản xạ cho một tiêu điểm thứ hai và một đường chuẩn thứ hai. Vậy ta có các dạng chính tắc:

- elip $x^2/a^2 + y^2/b^2 = 1$ với $a > b > 0$ có $e = \sqrt{1 - b^2/a^2}$, các tiêu điểm $(\pm e a, 0)$ và các đường chuẩn $x = \pm a / e$;
- hypebol $x^2/a^2 - y^2/b^2 = 1$ có $e = \sqrt{1 + b^2/a^2}$, các tiêu điểm $(\pm e a, 0)$ và các đường chuẩn $x = \pm a / e$;
- parabol $y^2 = 2 p x$ có $e = 1$, tiêu điểm $(p/2, 0)$ và đường chuẩn $x = -p/2$.

Mỗi bước đều có thể đi ngược lại, nên mỗi đường cong trong danh sách này là cônic của @def:cnq-conic-focus với các dữ liệu đó. Một đường tròn là giới hạn $e \to 0$, với đường chuẩn ở rất xa. Nó không là một cônic theo nghĩa của @def:cnq-conic-focus, nhưng nó là một elip theo nghĩa của các mục sau.

## Hai tiêu điểm

::: theorem thm:cnq-two-foci (Các định nghĩa bằng hai tiêu điểm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $F_1 \ne F_2$ là các điểm với $|F_1 F_2| = 2c$, và cho $a > 0$.

1. Nếu $a > c$, tập các điểm $P$ với $|PF_1| + |PF_2| = 2a$ là elip với các tiêu điểm $F_1$, $F_2$ và tâm sai $c/a$.
2. Nếu $a < c$, tập các điểm $P$ với $\bigl| |PF_1| - |PF_2| \bigr| = 2a$ là hypebol với các tiêu điểm $F_1$, $F_2$ và tâm sai $c/a$.
:::

::: proof
Lấy $F_1 = (c, 0)$ và $F_2 = (-c, 0)$, và cho $e = c/a$. Với mọi điểm $P = (x, y)$,
$$ |PF_2|^2 - |PF_1|^2 = (x + c)^2 - (x - c)^2 = 4 c x . $$
Trong phần 1 cho $|PF_1| + |PF_2| = 2a$. Chia cho tổng ta được $|PF_2| - |PF_1| = 2 c x / a = 2 e x$, nên $|PF_1| = a - e x$. Bình phương đẳng thức này:
$$ x^2 - 2 c x + c^2 + y^2 = a^2 - 2 a e x + e^2 x^2 . $$
Vì $a e = c$, các số hạng chứa $x$ triệt tiêu, và $(1 - e^2) x^2 + y^2 = a^2 - c^2$. Đây là $x^2/a^2 + y^2/b^2 = 1$ với $b^2 = a^2 - c^2$. Ngược lại, một điểm của elip này có $|x| \le a < a/e$, nên khoảng cách từ nó đến đường chuẩn $x = a/e$ là $a/e - x$. Do đó $|PF_1| = e (a/e - x) = a - e x$, và tương tự $|PF_2| = a + e x$. Tổng là $2a$.

Phần 2 là cùng phép tính đó với $|PF_1| = |e x - a|$ và $|PF_2| = |e x + a|$, và với $b^2 = c^2 - a^2$.
:::

## Các mặt cầu Dandelin

Cho $K$ là mặt nón kép $x^2 + y^2 = z^2 \tan^2 \alpha$ trong $\mathbb{R}^3$, với đỉnh $V = 0$, trục $z$ là trục của nó và nửa góc ở đỉnh $\alpha$, $0 < \alpha < \pi/2$. Cho $\Pi$ là một mặt phẳng không chứa $V$, và cho $\beta \in [0, \pi/2]$ là góc giữa $\Pi$ và trục. Một **mặt cầu Dandelin** của $K$ và $\Pi$ là một mặt cầu tiếp xúc với $K$ dọc theo một đường tròn và tiếp xúc với $\Pi$ tại một điểm.

::: theorem thm:cnq-dandelin (Định lý Dandelin) {lean="none: phát biểu dùng mặt nón và mặt cầu Dandelin, mà thư viện này chưa định nghĩa"}
Có một mặt cầu Dandelin $S$ của $K$ và $\Pi$. Cho nó tiếp xúc với $\Pi$ tại $F$ và tiếp xúc với $K$ dọc theo một đường tròn trong mặt phẳng $\sigma$.

1. Nếu $\beta = \pi/2$, thiết diện $\Pi \cap K$ là một đường tròn với tâm $F$.
2. Nếu $\beta < \pi/2$, thiết diện $\Pi \cap K$ là cônic với tiêu điểm $F$, đường chuẩn $d = \Pi \cap \sigma$ và tâm sai $e = \cos\beta / \cos\alpha$.
:::

::: proof
Cho tâm của $S$ là $O = (0, 0, t)$. Các đường thẳng của mặt nón đi qua $V$ tạo với trục góc $\alpha$, nên một mặt cầu với tâm $O$ tiếp xúc với $K$ khi và chỉ khi bán kính của nó là $r = |t| \sin\alpha$. Viết $\Pi$ dưới dạng $n \cdot x = h$, với một pháp vectơ đơn vị $n$ và $h > 0$. Khi đó $n \cdot (0, 0, 1) = \pm \sin\beta$, và ta có thể lật ngược hình vẽ để có $+\sin\beta$. Khoảng cách từ $O$ đến $\Pi$ là $|t \sin\beta - h|$, và $t = h / (\sin\alpha + \sin\beta) > 0$ làm nó bằng $t \sin\alpha = r$. Vậy $S$ tồn tại.

Mặt cầu tiếp xúc với mặt nón tại các điểm cách $V$ một khoảng $t \cos\alpha$ trên các đường thẳng của $K$, nên $\sigma$ là mặt phẳng $z = t \cos^2\alpha$. Với mọi điểm $P = (x, y, z)$,
$$ |PO|^2 - r^2 - \frac{(z - t\cos^2\alpha)^2}{\cos^2\alpha} = x^2 + y^2 - z^2 \tan^2\alpha , $$ {#eq:cnq-dandelin-identity}
vì các số hạng chứa $tz$ và chứa $t^2$ triệt tiêu. Vậy $P \in K$ khi và chỉ khi $|PO|^2 - r^2 = h_P^2 / \cos^2\alpha$, trong đó $h_P = |z - t \cos^2\alpha|$ là khoảng cách từ $P$ đến $\sigma$.

Bây giờ cho $P \in \Pi$. Đoạn $OF$ vuông góc với $\Pi$, nên $|PO|^2 - r^2 = |PO|^2 - |OF|^2 = |PF|^2$. Nếu $\beta = \pi/2$, mặt phẳng $\Pi$ song song với $\sigma$, và $h_P$ như nhau với mọi $P \in \Pi$. Vậy $\Pi \cap K$ là một đường tròn với tâm $F$. Nếu $\beta < \pi/2$, các mặt phẳng $\Pi$ và $\sigma$ cắt nhau theo đường thẳng $d$ dưới góc $\pi/2 - \beta$, vì $\sigma$ vuông góc với trục. Vậy $h_P = \operatorname{dist}(P, d) \cos\beta$, và $P \in K$ khi và chỉ khi $|PF| = (\cos\beta / \cos\alpha) \operatorname{dist}(P, d)$.
:::

@fig:cnq-dandelin cho thấy hình vẽ đằng sau chứng minh. Với $P \in \Pi \cap K$, đường thẳng $VP$ của mặt nón tiếp xúc với $S$ tại một điểm $Q$ của đường tròn trong $\sigma$. Các đoạn $PF$ và $PQ$ là hai đoạn tiếp tuyến từ $P$ đến $S$, nên chúng có cùng độ dài. Đó là đẳng thức @eq:cnq-dandelin-identity nói bằng lời.

::: figure fig:cnq-dandelin {fig=g2-cnq-dandelin width=0.62}
Một mặt cầu Dandelin. Mặt cầu tiếp xúc với mặt nón dọc theo một đường tròn trong mặt phẳng $\sigma$, và tiếp xúc với mặt phẳng cắt tại tiêu điểm $F$. Đường thẳng $d$ nơi hai mặt phẳng cắt nhau là đường chuẩn. Với một điểm $P$ của thiết diện, các đoạn tiếp tuyến $PF$ và $PQ$ có cùng độ dài.
:::

Tâm sai $\cos\beta / \cos\alpha$ nhỏ hơn $1$ khi mặt phẳng ít dốc hơn các đường thẳng của mặt nón ($\beta > \alpha$), và khi đó $\Pi$ chỉ cắt một nửa của $K$ theo một elip. Nó bằng $1$ khi $\Pi$ song song với một đường thẳng của mặt nón, và lớn hơn $1$ khi $\Pi$ dốc hơn. Đây là quy luật của @fig:cnq-opening. Với một elip có một mặt cầu Dandelin thứ hai ở phía bên kia của $\Pi$, và nó cho tiêu điểm thứ hai (@exr:cnq-two-spheres).

## Tính chất phản xạ

Một tiếp tuyến của một cônic là một đường thẳng cắt nó tại một điểm kép. @sec:cnq-five-points làm điều này trở nên chính xác (@def:cnq-tangent). Ở đây ta dùng một sự kiện. Cho $q$ là một đa thức bậc $2$ có cônic là tập không điểm. Nếu $q$ dương trên một đường thẳng đi qua một điểm $P$ của cônic, trừ tại $P$, thì đường thẳng đó là tiếp tuyến tại $P$. Thật vậy, $t \mapsto q(P + t v)$ là một đa thức bậc nhiều nhất $2$, bằng $0$ tại $t = 0$ và dương ở mọi chỗ khác, nên $t = 0$ là một nghiệm kép.

::: proposition prop:cnq-reflective (Tính chất phản xạ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
1. Cho $P$ là một điểm của một elip với các tiêu điểm $F_1$ và $F_2$. Tiếp tuyến tại $P$ tạo các góc bằng nhau với $PF_1$ và $PF_2$.
2. Cho $P$ là một điểm của một parabol với tiêu điểm $F$ và đường chuẩn $d$, và cho $D$ là chân đường vuông góc hạ từ $P$ xuống $d$. Tiếp tuyến tại $P$ chia đôi góc $FPD$.
:::

::: proof
Với phần 1, cho $\ell$ là đường thẳng đi qua $P$ tạo các góc bằng nhau với $PF_1$ và $PF_2$ và nằm ngoài góc $F_1 P F_2$. Cho $F_2'$ là ảnh đối xứng của $F_2$ qua $\ell$. Khi đó $F_1$, $P$, $F_2'$ nằm trên một đường thẳng, như trong định luật phản xạ. Với $X \in \ell$ và $X \ne P$,
$$ |XF_1| + |XF_2| = |XF_1| + |XF_2'| > |F_1 F_2'| = |PF_1| + |PF_2| = 2a $$
theo bất đẳng thức tam giác. Bây giờ cho $g(X) = x^2/a^2 + y^2/b^2 - 1$ trong tọa độ chính tắc. Nếu $g(X) \le 0$, tia từ $F_1$ qua $X$ rời miền lồi $g \le 0$ tại một điểm $Y$ của elip, với $X$ nằm trên đoạn $F_1 Y$. Khi đó $|XF_1| + |XF_2| \le |XF_1| + |XY| + |YF_2| = 2a$. Vậy $g > 0$ trên $\ell$ trừ tại $P$, và $\ell$ là tiếp tuyến tại $P$.

Với phần 2, cho $\ell$ là đường phân giác của góc $FPD$. Vì $|PF| = |PD|$, phép phản xạ qua $\ell$ hoán đổi $F$ và $D$. Với $X \in \ell$ và $X \ne P$, ta có $|XF| = |XD| > \operatorname{dist}(X, d)$, vì $XD$ không vuông góc với $d$. Vậy $q(X) = |XF|^2 - \operatorname{dist}(X, d)^2$, một đa thức bậc $2$, dương trên $\ell$ trừ tại $P$.
:::

Vậy một tia sáng từ một tiêu điểm của một gương elip đi đến tiêu điểm kia, và các tia song song với trục của một gương parabol gặp nhau tại tiêu điểm. @fig:cnq-reflective cho thấy cả hai. Hypebol cũng có một tính chất phản xạ (@exr:cnq-hyperbola-reflect).

::: figure fig:cnq-reflective {fig=g2-cnq-reflective}
Tính chất phản xạ. (a) Tại một điểm $P$ của một elip, tiếp tuyến tạo các góc bằng nhau với $PF_1$ và $PF_2$. (b) Tại một điểm $P$ của một parabol, tiếp tuyến tạo các góc bằng nhau với $PF$ và với tia đi vào $P$ song song với trục.
:::

::: check chk:cnq-conics
1. Tìm tâm sai, các tiêu điểm và các đường chuẩn của elip $x^2/25 + y^2/9 = 1$.
2. Một mặt phẳng tạo góc $60°$ với trục của một mặt nón có nửa góc ở đỉnh $45°$. Thiết diện thuộc loại nào?
3. Tìm phương trình của hypebol với các tiêu điểm $(\pm 5, 0)$ và $\bigl| |PF_1| - |PF_2| \bigr| = 6$.
:::
