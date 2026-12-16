---
title: "Chứng minh bằng diện tích"
source: content/S16-euclidean-geometry/10-area-of-polygons/04-ara-proofs.md
source_hash: "45a33908"
translator: agent
reviewed_by: ""
---

Diện tích là một công cụ để chứng minh, kể cả với những định lý không nhắc đến diện tích. Ý tưởng của @cor:ara-heights là điển hình: tính một diện tích theo hai cách rồi so sánh. Mục này đưa ra thêm các ví dụ.

## Đường trung tuyến và chiều cao chung

::: proposition prop:ara-median (Một đường trung tuyến chia đôi diện tích)
Cho $M$ là trung điểm của cạnh $BC$ của tam giác $ABC$. Khi đó đường trung tuyến $AM$ cắt tam giác thành hai tam giác có diện tích bằng nhau.
:::

::: proof
Hai tam giác $ABM$ và $AMC$ có các đáy $BM$ và $MC$ nằm trên đường thẳng $BC$, và có chung đỉnh trên $A$. Vậy chúng có cùng chiều cao $h$, là khoảng cách từ $A$ đến đường thẳng $BC$. Vì $BM = MC$ nên @thm:ara-triangle cho $\operatorname{area}(ABM) = \tfrac12 \cdot BM \cdot h = \tfrac12 \cdot MC \cdot h = \operatorname{area}(AMC)$.
:::

Nói chung, hai nửa này không bằng nhau, như @fig:ara-median (a) cho thấy. Diện tích bằng nhau không đòi hỏi hai hình bằng nhau. Tương tự, ba đường trung tuyến cắt một tam giác thành sáu tam giác có diện tích bằng nhau (@exr:ctr-six-triangles).

::: figure fig:ara-median {fig=s16-ara-median width=0.95}
(a) Đường trung tuyến $AM$ cắt tam giác thành hai nửa có diện tích bằng nhau nhưng không bằng nhau. (b) Hai tam giác $ADE$ và $ABC$ có chung góc tại $A$. (c) Một điểm $P$ nằm trong một tam giác đều và các khoảng cách từ nó đến ba cạnh.
:::

Chứng minh của @prop:ara-median là một trường hợp của @lem:smr-same-height ở Chương 6: các tam giác có chung đỉnh trên và có đáy nằm trên một đường thẳng thì có tỉ số diện tích bằng tỉ số các đáy. Bổ đề đó dùng công thức diện tích tam giác, giờ đây dựa trên Tiên đề 7. Dùng bổ đề đó hai lần, ta được một quy tắc cho các tam giác có chung một góc.

::: proposition prop:ara-common-angle (Các tam giác có chung một góc)
Cho $D$ là một điểm của tia $AB$ và $E$ là một điểm của tia $AC$, khác $A$. Khi đó
$$ \frac{\operatorname{area}(ADE)}{\operatorname{area}(ABC)} = \frac{AD \cdot AE}{AB \cdot AC} . $$
:::

::: proof
Xem @fig:ara-median (b). Hai tam giác $ADE$ và $ABE$ có chung đỉnh trên $E$ và có các đáy $AD$ và $AB$ nằm trên đường thẳng $AB$. Hai tam giác $ABE$ và $ABC$ có chung đỉnh trên $B$ và có các đáy $AE$ và $AC$ nằm trên đường thẳng $AC$. Theo @lem:smr-same-height,
$$ \frac{\operatorname{area}(ADE)}{\operatorname{area}(ABE)} = \frac{AD}{AB} , \qquad \frac{\operatorname{area}(ABE)}{\operatorname{area}(ABC)} = \frac{AE}{AC} . $$
Nhân hai đẳng thức với nhau. Diện tích của $ABE$ được giản ước.
:::

::: example ex:ara-parallelogram-four (Bốn tam giác có diện tích bằng nhau)
Hai đường chéo của một hình bình hành $ABCD$ cắt nhau tại $O$, là trung điểm của mỗi đường (@thm:pgm-properties). Trong tam giác $ABC$, đoạn $BO$ là một đường trung tuyến, nên $\operatorname{area}(ABO) = \operatorname{area}(CBO)$. Tương tự, đường trung tuyến $CO$ của tam giác $BCD$ và đường trung tuyến $DO$ của tam giác $CDA$ cho $\operatorname{area}(BCO) = \operatorname{area}(DCO)$ và $\operatorname{area}(CDO) = \operatorname{area}(ADO)$. Vậy hai đường chéo cắt hình bình hành thành bốn tam giác có diện tích bằng nhau, mỗi tam giác bằng một phần tư toàn hình.
:::

## Một tổng các khoảng cách

::: proposition prop:ara-viviani (Định lý Viviani)
Với mọi điểm $P$ nằm trong một tam giác đều, tổng các khoảng cách từ $P$ đến ba cạnh bằng chiều cao của tam giác.
:::

::: proof
Cho tam giác $ABC$ có cạnh $s$ và chiều cao $h$, và gọi $x$, $y$ và $z$ là các khoảng cách từ $P$ đến các đường thẳng $BC$, $CA$ và $AB$ (@fig:ara-median (c)). Các đoạn $PA$, $PB$ và $PC$ cắt tam giác thành ba tam giác $PBC$, $PCA$ và $PAB$ không chồng lên nhau. Mỗi tam giác có đáy là một cạnh của $ABC$, với độ dài $s$. Theo Tiên đề 7 (c) và @thm:ara-triangle,
$$ \tfrac12 sh = \operatorname{area}(ABC) = \tfrac12 sx + \tfrac12 sy + \tfrac12 sz = \tfrac12 s (x + y + z) . $$
Chia cho $\tfrac12 s$.
:::

Vincenzo Viviani là học trò của Galileo. Chứng minh này cho thấy nhiều hơn những gì định lý phát biểu. Nếu tam giác không đều nhưng điểm vẫn nằm trong tam giác thì cùng phép tính đó cho $a x + b y + c z = 2 \operatorname{area}(ABC)$, với các cạnh $a$, $b$, $c$.

## Lại là tam giác đồng dạng

Sau @sec:ara-formulas, các kết quả của Chương 6 và Chương 7 lại được dùng. Với chúng, diện tích cho ta độ dài.

::: example ex:ara-half-area (Một đường cắt chia đôi tam giác)
Một đường thẳng song song với cạnh $BC$ của tam giác $ABC$ cắt $AB$ tại $D$ và cắt $AC$ tại $E$. Điểm $D$ phải nằm ở đâu để tam giác $ADE$ có diện tích bằng một nửa diện tích của $ABC$? Hai tam giác $ADE$ và $ABC$ đồng dạng theo @lem:smr-parallel-similar, với tỉ số $k = AD / AB$. Theo @thm:smr-area-ratio, tỉ số diện tích là $k^2$. Vậy $k^2 = \tfrac12$, và $AD = AB / \sqrt2 \approx 0.707 \cdot AB$. Không phải tại trung điểm: đường trung bình chỉ cắt ra một phần tư diện tích. @prop:ara-common-angle cho cùng đáp số với $AE / AC = AD / AB = k$.
:::

::: remark rem:ara-pythagoras (Một lần nữa, định lý Pythagore bằng diện tích)
Đặt bốn bản sao của một tam giác vuông có các cạnh góc vuông $a$ và $b$ và cạnh huyền $c$ vào một hình vuông có cạnh $a + b$, như ở @fig:pyt-garfield (b). Hai góc nhọn của tam giác có tổng bằng $90^\circ$ (@thm:pll-angle-sum), nên bốn cạnh huyền tạo thành một tứ giác có bốn góc vuông và bốn cạnh bằng $c$: một hình vuông. Tiên đề 7 (c) và (d) và @thm:ara-triangle cho $(a + b)^2 = 4 \cdot \tfrac12 ab + c^2$, và do đó $a^2 + b^2 = c^2$. Ở S12, chứng minh này dựa trên những sự kiện về diện tích lấy từ hình vẽ. Giờ đây mọi bước đều dựa trên các tiên đề, và chứng minh của Euclid cho @thm:pyt-euclid cũng dựa trên chúng theo cùng cách.
:::

::: check chk:ara-proofs
1. Một tam giác có diện tích 30 cm². Hai tam giác mà một đường trung tuyến cắt ra có diện tích bằng bao nhiêu?
2. Trong tam giác $ABC$, điểm $D$ nằm trên $AB$ với $AD = \tfrac13 AB$, và $E$ là trung điểm của $AC$. $\operatorname{area}(ADE)$ bằng bao nhiêu phần của $\operatorname{area}(ABC)$?
3. Một tam giác đều có chiều cao 9 cm. Một điểm nằm trong tam giác có khoảng cách đến hai cạnh là 2 cm và 3 cm. Nó cách cạnh thứ ba bao xa?
:::
