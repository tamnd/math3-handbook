---
title: "Các bài toán Olympic"
source: content/G24-olympiad-geometry/07-lengths-sines/06-lgt-olympiad.md
source_hash: "afa6b9d5"
translator: agent
reviewed_by: ""
---

Hai bài toán sau cho thấy hai cách dùng các công cụ của chương. Trong bài thứ nhất, định lý Ptolemy cho một độ dài mà không cách biến đổi góc nào cho được. Trong bài thứ hai, định lý Ceva dạng sin đổi một câu hỏi về góc thành một bất đẳng thức giữa các tích của sin.

## Hai diện tích bằng nhau

::: example ex:lgt-imo2007 (IMO 2007, Bài 4)
Cho tam giác $ABC$. Đường phân giác của góc $BCA$ cắt lại đường tròn ngoại tiếp tại $R$, cắt đường trung trực của $BC$ tại $P$, và cắt đường trung trực của $AC$ tại $Q$. Gọi $K$ là trung điểm của $BC$ và $L$ là trung điểm của $AC$. Chứng minh rằng hai tam giác $RPK$ và $RQL$ có diện tích bằng nhau [@imo2007].
:::

Trong @fig:lgt-imo2007, hai tam giác này được tô màu.

::: figure fig:lgt-imo2007 {fig=g24-lgt-imo2007 width=0.6}
IMO 2007, Bài 4. Đường phân giác kẻ từ $C$ cắt các đường trung trực của $BC$ và $AC$ lần lượt tại $P$ và $Q$, và cắt đường tròn ngoại tiếp tại $R$. Hai tam giác $RPK$ và $RQL$ được tô màu.
:::

*Từ hình vẽ đến ý tưởng.* Trong @fig:lgt-imo2007, hai tam giác vuông $CKP$ và $CLQ$ có cùng góc $\gamma = \tfrac12 \angle C$ tại $C$. Vì vậy mọi cạnh của chúng đều bằng $a$ hoặc $b$ nhân với một hàm số của $\gamma$. Để tính $\lvert PR \rvert$ và $\lvert QR \rvert$, ta cần $\lvert CR \rvert$, và $CR$ là một đường chéo của tứ giác nội tiếp $ACBR$.

::: proof
Đặt $\gamma = \tfrac12 \angle C$, nên $0^\circ < \gamma < 90^\circ$. Tia phân giác gốc $C$ tạo với $CB$ góc $\gamma$. Tia này cắt đường thẳng đi qua $K$ và vuông góc với $CB$ tại $P$, với $\lvert CP \rvert = a/(2\cos\gamma)$ và $\lvert PK \rvert = \tfrac12 a \tan\gamma$. Theo cùng cách đó, $\lvert CQ \rvert = b/(2\cos\gamma)$ và $\lvert QL \rvert = \tfrac12 b \tan\gamma$.

Hai góc $RCA$ và $RCB$ đều bằng $\gamma$, nên theo @thm:law-sines-circle trong hai tam giác $RCA$ và $RCB$, $\lvert RA \rvert = \lvert RB \rvert = 2R_0 \sin\gamma$, với $R_0$ là bán kính đường tròn ngoại tiếp. Ngoài ra $c = 2R_0 \sin 2\gamma = 4R_0 \sin\gamma \cos\gamma$, nên $\lvert RA \rvert = c/(2\cos\gamma)$. Đường phân giác cắt cạnh $AB$ tại một điểm $D$ nằm bên trong đường tròn. Vì vậy $D$ nằm giữa $C$ và $R$, nên hai điểm $C$ và $R$ nằm khác phía đối với $AB$. Do đó $A$ và $B$ tách $C$ và $R$, và @thm:lgt-ptolemy cho
$$ \lvert AC \rvert \cdot \lvert BR \rvert + \lvert CB \rvert \cdot \lvert RA \rvert = \lvert AB \rvert \cdot \lvert CR \rvert , \qquad \text{nên} \qquad \lvert CR \rvert = \frac{a + b}{2\cos\gamma} . $$
Vì $\lvert CP \rvert < \lvert CR \rvert$, điểm $P$ nằm giữa $C$ và $R$, và $\lvert PR \rvert = b/(2\cos\gamma)$. Theo cùng cách đó, $\lvert QR \rvert = a/(2\cos\gamma)$.

Góc $KPC$ bằng $90^\circ - \gamma$, nên $\angle KPR = 90^\circ + \gamma$ và $\sin \angle KPR = \cos\gamma$. Theo @prop:law-area, ta có
$$ \text{diện tích}(RPK) = \tfrac12 \cdot \frac{b}{2\cos\gamma} \cdot \tfrac12 a \tan\gamma \cdot \cos\gamma = \tfrac18 ab \tan\gamma . $$
Đổi vai trò của $a$ và $b$ trong phép tính này, ta được $\text{diện tích}(RQL) = \tfrac18 ab \tan\gamma$.
:::

Không bước nào chia cho $a - b$. Nếu $a = b$ thì $P = Q$, và hai tam giác đối xứng với nhau qua đường phân giác.

## Một góc không quá ba mươi độ

::: example ex:lgt-imo1991 (IMO 1991, Bài 5)
Cho $P$ là một điểm nằm bên trong tam giác $ABC$. Chứng minh rằng trong ba góc $PAB$, $PBC$, $PCA$, có ít nhất một góc nhỏ hơn hoặc bằng $30^\circ$ [@imo1991].
:::

*Từ hình vẽ đến ý tưởng.* Nếu cả ba góc đều lớn hơn $30^\circ$ thì sin của chúng đều lớn hơn $\tfrac12$, miễn là không góc nào đạt tới $150^\circ$. Định lý Ceva dạng sin nối ba góc này với ba góc còn lại tại các đỉnh. Vì vậy ta chứng minh rằng một tích của các sin không vượt quá một số nào đó.

::: proof
Viết $\alpha = \angle PAB$, $\beta = \angle PBC$, $\gamma = \angle PCA$, và $\alpha' = \angle PAC$, $\beta' = \angle PBA$, $\gamma' = \angle PCB$. Theo @thm:lgt-sine-ceva, $\sin\alpha \sin\beta \sin\gamma = \sin\alpha' \sin\beta' \sin\gamma'$. Theo @eq:lgt-product và @thm:dha-double, với $\alpha + \alpha' = A$, ta có
$$ 2 \sin\alpha \sin\alpha' = \cos(\alpha - \alpha') - \cos A \le 1 - \cos A = 2 \sin^2 \tfrac12 A . $$
Tại $B$ và $C$ ta có các bất đẳng thức tương tự. Vì mọi sin đều dương, ta được
$$ (\sin\alpha \sin\beta \sin\gamma)^2 = (\sin\alpha \sin\alpha')(\sin\beta \sin\beta')(\sin\gamma \sin\gamma') \le \bigl( \sin\tfrac12 A \, \sin\tfrac12 B \, \sin\tfrac12 C \bigr)^2 . $$
Đặt $x = \tfrac12 A$, $y = \tfrac12 B$, $z = \tfrac12 C$, nên $x + y + z = 90^\circ$ và $\cos(x + y) = \sin z$. Khi đó $2 \sin x \sin y = \cos(x - y) - \sin z \le 1 - \sin z$, và ta có
$$ \sin x \sin y \sin z \le \tfrac12 (1 - \sin z) \sin z \le \tfrac18 , $$
vì $t(1 - t) \le \tfrac14$ với mọi $t$. Do đó $\sin\alpha \sin\beta \sin\gamma \le \tfrac18$, và có ít nhất một trong ba sin nhỏ hơn hoặc bằng $\tfrac12$. Giả sử đó là $\sin\alpha$. Khi đó $\alpha \le 30^\circ$ hoặc $\alpha \ge 150^\circ$. Trong trường hợp thứ hai, $A > 150^\circ$, nên $B < 30^\circ$ và $\beta < B < 30^\circ$. Nếu đó là $\sin\beta$ hoặc $\sin\gamma$ thì lập luận cũng như vậy.
:::

Góc $150^\circ$ có sin bằng $\tfrac12$, nên chỉ riêng bất đẳng thức cho các sin thì chưa đủ để kết thúc chứng minh. Với tâm của một tam giác đều, cả ba góc đều bằng $30^\circ$, nên không thể thay $30^\circ$ bằng một số nhỏ hơn.

::: check chk:lgt-olympiad
1. Trong @ex:lgt-imo2007, tìm hai diện tích khi $ABC$ là tam giác đều có cạnh $2$.
2. Chứng minh của @ex:lgt-imo1991 dùng giả thiết $P$ nằm bên trong tam giác ở đâu?
:::
