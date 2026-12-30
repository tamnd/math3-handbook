---
title: "Một định nghĩa cho cả ba đường cong"
source: content/S24-precalculus/05-focus-directrix/03-fdx-eccentricity.md
source_hash: "bfb21d1f"
translator: agent
reviewed_by: ""
---

Parabol là tập hợp các điểm cách tiêu điểm một khoảng bằng khoảng cách đến đường chuẩn. Điều gì xảy ra nếu hai khoảng cách không bằng nhau mà có một tỉ số cố định? Một điểm cách tiêu điểm xa gấp đôi khoảng cách đến đường thẳng, hoặc chỉ bằng một nửa, vạch nên một đường cong khác. Mục này chỉ ra rằng các đường cong ta nhận được chính là các đường elip và các đường hypebol của Chương 4, nên một định nghĩa bao quát cả ba loại đường cônic.

## Tỉ số $e$

::: definition def:fdx-conic (Đường cônic theo tiêu điểm và đường chuẩn)
Cho $F$ là một điểm, $\ell$ là một đường thẳng không đi qua $F$, và $e > 0$ là một số. Đường cônic có tiêu điểm $F$, đường chuẩn $\ell$ và **tâm sai** $e$ là tập hợp các điểm $P$ thỏa mãn
$$ PF = e \cdot d(P, \ell). $$
:::

Với $e = 1$, đây là parabol của @def:fdx-parabola. Với $e = \frac{1}{2}$, mỗi điểm cách $F$ chỉ bằng một nửa khoảng cách đến $\ell$, nên đường cong ở gần $F$. Với $e = 2$, mỗi điểm cách $F$ xa gấp đôi khoảng cách đến $\ell$, và đường cong có thể đến gần $\ell$ trong khi vẫn ở xa $F$. @fig:fdx-family vẽ bốn đường cong có cùng tiêu điểm và đường chuẩn.

::: figure fig:fdx-family {fig=s24-fdx-family width=0.6}
Các đường cônic có tiêu điểm $F = (0, 0)$, đường chuẩn $\ell$ cho bởi $x = -1$, và các tâm sai $0.5$, $0.8$, $1$ và $1.5$. Hai đường đầu là đường elip, đường thứ ba là một parabol, và đường cuối là nhánh gần của một đường hypebol.
:::

::: theorem thm:fdx-eccentricity (Ba loại đường cônic)
Đường cônic có tâm sai $e$ là một đường elip nếu $e < 1$, một parabol nếu $e = 1$ và một đường hypebol nếu $e > 1$. Với $e \neq 1$, điểm $F$ là một trong các tiêu điểm của nó, và $e = \frac{c}{a}$, trong đó $a$ bằng một nửa khoảng cách giữa hai đỉnh và $c$ là khoảng cách từ tâm đến một tiêu điểm.
:::

::: proof
Xoay và tịnh tiến mặt phẳng sao cho $F = (0, 0)$ và $\ell$ là đường thẳng $x = -p$ với $p > 0$; điều này không làm thay đổi khoảng cách. Với $P = (x, y)$, $PF = \sqrt{x^2 + y^2}$ và $d(P, \ell) = |x + p|$, và vì cả hai vế đều không âm, điều kiện tương đương với bình phương của nó:
$$ x^2 + y^2 = e^2(x + p)^2, \qquad\text{hay}\qquad (1 - e^2)x^2 - 2e^2px + y^2 = e^2p^2. $$
Nếu $e = 1$, đây là $y^2 = 2px + p^2$, một parabol. Cho $e \neq 1$ và đặt $x_0 = \frac{e^2p}{1 - e^2}$. [[completing-the-square|Hoàn thành bình phương]] theo $x$ ta được
$$ (1 - e^2)(x - x_0)^2 + y^2 = e^2p^2 + \frac{e^4p^2}{1 - e^2} = \frac{e^2p^2}{1 - e^2}. $$
Nếu $e < 1$, cả hai hệ số ở vế trái và vế phải đều dương. Chia cho vế phải:
$$ \frac{(x - x_0)^2}{a^2} + \frac{y^2}{b^2} = 1, \qquad a = \frac{ep}{1 - e^2}, \quad b = \frac{ep}{\sqrt{1 - e^2}}. $$
Đây là một đường elip có tâm $(x_0, 0)$. Vì $a^2 - b^2 = \frac{e^2p^2}{(1 - e^2)^2}\left(1 - (1 - e^2)\right) = \frac{e^4p^2}{(1 - e^2)^2}$, các tiêu điểm của nó cách tâm một khoảng $c = \frac{e^2p}{1 - e^2} = x_0$. Vậy tiêu điểm bên trái là $(x_0 - c, 0) = (0, 0) = F$, và $\frac{c}{a} = e$.

Nếu $e > 1$, thì $1 - e^2 < 0$, và $x_0 = -\frac{e^2p}{e^2 - 1}$ là số âm. Nhân với $-1$ rồi chia:
$$ \frac{(x - x_0)^2}{a^2} - \frac{y^2}{b^2} = 1, \qquad a = \frac{ep}{e^2 - 1}, \quad b = \frac{ep}{\sqrt{e^2 - 1}}. $$
Đây là một đường hypebol có tâm $(x_0, 0)$. Ở đây $a^2 + b^2 = \frac{e^2p^2}{(e^2 - 1)^2}\left(1 + (e^2 - 1)\right)$, nên $c = \frac{e^2p}{e^2 - 1} = -x_0$. Tiêu điểm bên phải là $(x_0 + c, 0) = F$, và một lần nữa $\frac{c}{a} = e$.
:::

Các đường cong của Chương 4 được định nghĩa bằng hai tiêu điểm, và các phương trình trong chứng minh chính là các dạng chuẩn của @thm:con-ellipse-equation và @thm:con-hyperbola-equation, được dời để tâm là $(x_0, 0)$. Vậy các đường cônic theo tiêu điểm và đường chuẩn chính là các đường cong đó. Chứng minh cũng giải thích tên gọi của số $e$. Với một đường elip, $e = \frac{c}{a}$ đo mức các tiêu điểm lệch khỏi tâm: một đường tròn có các tiêu điểm tại tâm, $c = 0$, và $e$ gần 0 nghĩa là một đường elip gần tròn.

::: example ex:fdx-half (Một đường elip từ $e = \frac{1}{2}$)
Lấy $F = (0, 0)$, đường chuẩn $x = -3$ và $e = \frac{1}{2}$. Điều kiện là $x^2 + y^2 = \frac{1}{4}(x + 3)^2$. Nhân với 4: $4x^2 + 4y^2 = x^2 + 6x + 9$, nên $3x^2 - 6x + 4y^2 = 9$. Hoàn thành bình phương: $3(x - 1)^2 + 4y^2 = 12$, hay
$$ \frac{(x - 1)^2}{4} + \frac{y^2}{3} = 1. $$
Vậy $a = 2$, $b = \sqrt{3}$ và $c = \sqrt{4 - 3} = 1$. Tâm là $(1, 0)$, các tiêu điểm là $(0, 0)$ và $(2, 0)$, và $\frac{c}{a} = \frac{1}{2} = e$, đúng như @thm:fdx-eccentricity khẳng định.
:::

::: pitfall pit:fdx-ratio (Một tỉ số, không phải một hiệu)
Tâm sai so sánh hai khoảng cách bằng phép chia: $PF = e \cdot d(P, \ell)$, nên $e = \frac{PF}{d(P, \ell)}$ với mọi điểm của đường cong. Nếu hiệu $PF - d(P, \ell)$ cố định và khác 0 thì tỉ số thay đổi từ điểm này sang điểm khác, và đường cong không có số $e$ như vậy ứng với $F$ và $\ell$ này. Chẳng hạn, $F = (0, 0)$, đường chuẩn $x = -1$ và hiệu $\frac{1}{2}$ cho đường cong $y^2 = 3x + \frac{9}{4}$. Đó là một parabol có tiêu điểm $F$, nhưng đường chuẩn của nó là đường thẳng $x = -\frac{3}{2}$.
:::

## Tâm sai quyết định hình dạng

Chương 4 đã chỉ ra rằng mọi parabol đều đồng dạng, @prop:con-parabolas-similar, trong khi các đường elip có nhiều hình dạng. Tâm sai giải thích cả hai sự kiện đó.

::: proposition prop:fdx-same-shape (Cùng tâm sai, cùng hình dạng)
Hai đường cônic có cùng tâm sai là hai hình đồng dạng.
:::

::: proof
Dời mỗi đường cônic sao cho tiêu điểm của nó là $(0, 0)$ và đường chuẩn của nó là $x = -p$, với $p > 0$ riêng của nó. Khi đó nó là đường cong $x^2 + y^2 = e^2(x + p)^2$. Phép phóng to $(x, y) \mapsto (kx, ky)$ với $k > 0$ biến nó thành $X^2 + Y^2 = e^2(X + kp)^2$, vì mọi số hạng đều được nhân thêm $k^2$. Vậy đường cônic với $e$ và $p$ là một phép phóng to của đường cônic với $e$ và $1$, với tỉ số $p$. Hai đường cônic có cùng $e$ đều là phép phóng to của cùng một đường cong.
:::

Mọi parabol đều có $e = 1$, nên chúng đều đồng dạng; đây lại là nội dung của @prop:con-parabolas-similar trong Chương 4. @sec:fdx-ellipse-hyperbola chỉ ra điều ngược lại: tâm sai có thể đọc ra từ hình dạng, qua tỉ số $\frac{b}{a}$.

## Nhìn trước: một phương trình ở dạng cực

Chứng minh cũng cho đường cônic theo khoảng cách $r = PF$ và góc $\theta$ từ chiều dương của trục $x$ đến $FP$. Khi đó $x = r\cos\theta$, và điều kiện $r = e(x + p)$ trở thành $r = e(r\cos\theta + p)$. Giải theo $r$:
$$ r = \frac{ep}{1 - e\cos\theta}. $$
Một phương trình cho đường elip, parabol và đường hypebol, tùy theo $e$. Với $e < 1$, mẫu số không bao giờ bằng 0 và $r$ luôn bị chặn; với $e \geq 1$, mẫu số đạt tới 0 và đường cong chạy ra vô cực. Đó là cách @fig:fdx-family được vẽ, và Chương 7 quay lại với nó bằng tọa độ cực.

::: check chk:fdx-eccentricity
1. Tìm đường cônic có tiêu điểm $(0, 0)$, đường chuẩn $x = -1$ và $e = 1$, và gọi tên nó.
2. Tìm đường cônic có tiêu điểm $(0, 0)$, đường chuẩn $x = -4$ và $e = \frac{1}{2}$, tâm của nó và tiêu điểm còn lại của nó.
3. Một đường cônic có $PF = 3\,d(P, \ell)$ với mọi điểm của nó. Nó thuộc loại nào?
4. Hai đường elip có tâm sai 0.6, và khoảng cách từ tiêu điểm đến đường chuẩn là 2 với đường thứ nhất và 5 với đường thứ hai. Chúng liên hệ với nhau thế nào?
:::
