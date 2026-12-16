---
title: "Đo đạc bằng tam giác đồng dạng"
source: content/S16-euclidean-geometry/06-similar-triangles/05-smr-uses.md
source_hash: "e4fbc7fa"
translator: agent
reviewed_by: ""
---

Tam giác đồng dạng giúp đo những độ dài mà ta không thể với tới bằng thước dây: chiều cao của một cái cây, bề rộng của một con sông, khoảng cách đến một con tàu. Trong mỗi trường hợp, ta tìm một tam giác nhỏ đo được và một tam giác lớn có cùng các góc.

## Đo chiều cao nhờ bóng nắng

Quay lại với Thales và @fig:smr-opening. Ta giả định ba điều về thế giới thực: các tia nắng mặt trời song song với nhau, mặt đất phẳng, và chiều cao của kim tự tháp cũng như cây gậy đều vuông góc với mặt đất. Khi đó mỗi tam giác trong hai tam giác có một góc vuông ở mặt đất. Tia nắng đi qua đỉnh kim tự tháp và tia nắng đi qua đầu cây gậy song song với nhau, và mặt đất cắt cả hai, nên chúng tạo với mặt đất các góc đồng vị bằng nhau (@thm:pll-parallel-alternate). Theo @thm:smr-aa, hai tam giác đồng dạng, và các cạnh tương ứng cho
$$ \frac{H}{L} = \frac{h}{\ell} , \qquad H = \frac{h}{\ell} \cdot L . $$

::: example ex:smr-tree
Một cây thước mét có bóng dài 1.25 m. Cùng lúc đó, một cái cây có bóng dài 14 m. Chiều cao của cây là $H = \tfrac{1}{1.25} \cdot 14 = 11.2$ m.
:::

::: example ex:smr-pyramid
Đại Kim tự tháp có đáy là một hình vuông cạnh khoảng 230 m. Giả sử một cây gậy dài 1 m có bóng dài 1.5 m. Cùng lúc đó, bóng của kim tự tháp vươn ra 104 m tính từ trung điểm một cạnh của đáy, theo hướng ngược với mặt trời. Bóng $L$ trong công thức bắt đầu từ chân đường cao, tức là tâm của đáy, nên $L = 115 + 104 = 219$ m. Khi đó $H = \tfrac{1}{1.5} \cdot 219 = 146$ m, gần với chiều cao mà các nhà sử học đưa ra cho kim tự tháp lúc mới xây.
:::

Kim tự tháp cho thấy vì sao sự tương ứng quan trọng: phần bóng mà ta nhìn thấy bắt đầu từ mép đáy, nhưng cạnh của tam giác lại bắt đầu từ chân đường cao.

## Bề rộng của một con sông

Bạn đứng trên bờ một con sông và muốn biết bề rộng của nó, từ một cái cọc $A$ trên bờ bên này đến một cái cây $T$ ở ngay bờ đối diện. @fig:smr-river cho một cách làm chỉ cần một thước dây và một cách dựng góc vuông.

::: figure fig:smr-river {fig=s16-smr-river width=0.68}
Cọc $A$ nằm đối diện với cây $T$. Bạn đi dọc bờ sông từ $A$ đến $B$ rồi tiếp đến $C$, sau đó rẽ vuông góc đi ra xa con sông cho đến khi $D$, $B$ và $T$ thẳng hàng. Hai tam giác $TAB$ và $DCB$ đồng dạng.
:::

1. Từ $A$, đi dọc bờ sông theo hướng vuông góc với $AT$, cắm một cái cọc tại $B$, rồi đi tiếp đến $C$.
2. Tại $C$, rẽ vuông góc đi ra xa con sông và đi cho đến khi cọc $B$ che khuất cái cây. Gọi điểm này là $D$.
3. Đo $AB$, $BC$ và $CD$.

Hai tam giác $TAB$ và $DCB$ có góc vuông tại $A$ và tại $C$, và các góc tại $B$ là hai góc đối đỉnh, nên chúng bằng nhau (@thm:prf-vertical-angles). Theo @thm:smr-aa, $\triangle TAB \sim \triangle DCB$, và
$$ \frac{AT}{CD} = \frac{AB}{CB} , \qquad AT = \frac{AB}{CB} \cdot CD . $$

::: example ex:smr-river-numbers
Với $AB = 24$ m, $BC = 12$ m và $CD = 11$ m, bề rộng là $AT = \tfrac{24}{12} \cdot 11 = 22$ m. Nếu bạn đi tiếp qua $B$ một đoạn bằng đoạn từ $A$ đến $B$, sao cho $BC = AB$, thì hai tam giác bằng nhau và $AT = CD$: bạn đo con sông trên đất liền.
:::

## Định lý đường phân giác

Đường phân giác của một góc trong tam giác cắt cạnh đối diện. Hai đoạn được tạo ra tỉ lệ với hai cạnh kề góc đó.

::: theorem thm:smr-angle-bisector (Định lý đường phân giác)
Trong tam giác $ABC$, cho đường phân giác của góc $A$ cắt $BC$ tại $D$. Khi đó
$$ \frac{BD}{DC} = \frac{AB}{AC} . $$
:::

::: proof
Qua $C$ vẽ đường thẳng song song với $AD$ (@fig:smr-bisector). Nó cắt đường thẳng $BA$: nếu không, $AB$ và $AD$ sẽ là hai đường thẳng đi qua $A$ cùng song song với nó, trái với tiên đề song song (@def:pll-axiom-parallel). Gọi giao điểm là $E$. Điểm $A$ nằm giữa $B$ và $E$. Thật vậy, đường thẳng $CE$ không cắt đường thẳng $AD$, nên mọi điểm của nó, trong đó có $E$, đều nằm cùng phía với $C$ đối với $AD$. Điểm $B$ nằm ở phía bên kia, vì đoạn thẳng $BC$ cắt đường thẳng $AD$ tại $D$. Vậy đoạn thẳng $BE$ cắt đường thẳng $AD$ (@def:prf-axiom-plane), và điểm chung duy nhất của hai đường thẳng $BE$ và $AD$ là $A$.

Các góc $\angle AEC$ và $\angle BAD$ là hai góc đồng vị tạo bởi hai đường song song $EC$ và $AD$ với đường thẳng $BE$, nên chúng bằng nhau. Các góc $\angle ACE$ và $\angle DAC$ là hai góc so le trong tạo bởi cùng hai đường song song đó với $AC$, nên chúng cũng bằng nhau (@thm:pll-parallel-alternate). Vì $\angle BAD = \angle DAC$, ta được $\angle AEC = \angle ACE$. Một tam giác có hai góc bằng nhau thì hai cạnh đối diện bằng nhau (@thm:iso-converse), nên $AE = AC$.

Bây giờ trong tam giác $BEC$, đường thẳng $AD$ song song với cạnh $EC$, với $A$ trên $BE$ và $D$ trên $BC$. Theo @thm:smr-intercept, $BD / DC = BA / AE$, và $AE = AC$ cho $BD / DC = AB / AC$.
:::

::: figure fig:smr-bisector {fig=s16-smr-bisector width=0.57}
$AD$ là đường phân giác của góc $A$, và $CE$ song song với $AD$, với $E$ trên đường thẳng $BA$, ở phía ngoài $A$. Tam giác $ACE$ cân với $AE = AC$.
:::

Thứ tự của $B$, $A$ và $E$ là quan trọng: định lý Thales cần $A$ nằm trên cạnh $BE$ của tam giác $BEC$. @exr:smr-bisector-converse yêu cầu chứng minh định lý đảo, và @exr:smr-external-bisector xét đường phân giác của góc ngoài tam giác.

::: example ex:smr-bisector-numbers
Trong tam giác có $AB = 6$, $AC = 9$ và $BC = 10$, đường phân giác kẻ từ $A$ chia $BC$ theo tỉ số $6 : 9 = 2 : 3$. Vậy $BD = \tfrac{2}{5} \cdot 10 = 4$ và $DC = 6$. Đoạn dài hơn $DC$ nằm kề cạnh dài hơn $AC$.
:::

::: check chk:smr-uses
1. Một cây cột cao 2 m có bóng dài 3.2 m. Cùng lúc đó, một tòa nhà có bóng dài 40 m. Tòa nhà cao bao nhiêu?
2. Ở @fig:smr-river, $AB = 30$ m, $BC = 10$ m và $CD = 8$ m. Con sông rộng bao nhiêu?
3. Trong tam giác có $AB = 5$, $AC = 7$ và $BC = 9$, đường phân giác kẻ từ $A$ cắt $BC$ tại $D$. Tìm $BD$.
4. Phương pháp đo bằng bóng nắng giả định ba điều nào về thế giới thực?
:::
