---
title: Hai góc bằng nhau
source: content/S12-geometry-and-transformations/06-similar-shapes/04-simf-two-angles.md
source_hash: "c2e7bf53"
translator: agent
reviewed_by: ""
---

Để chứng tỏ hai tam giác đồng dạng, ta không cần tìm phép vị tự và các phép biến đổi. Cũng như với hai hình bằng nhau trong Chương 5, một trường hợp ngắn gọn là đủ. Với hai tam giác đồng dạng, trường hợp này chỉ cần hai góc.

## Trường hợp g.g

::: theorem thm:simf-aa (Trường hợp g.g)
Cho $ABC$ và $DEF$ là các tam giác với
$$
\angle A = \angle D, \qquad \angle B = \angle E.
$$
Khi đó $ABC \sim DEF$. Vậy $\angle C = \angle F$, và
$$
\frac{DE}{AB} = \frac{EF}{BC} = \frac{FD}{CA}.
$$
:::

Tên g.g nghĩa là “góc, góc”. Khẳng định của @thm:simf-aa là **trường hợp đồng dạng góc góc**. @fig:simf-aa-proof cho thấy hai bước của chứng minh: trước hết là một phép vị tự đến đúng kích thước, rồi đến trường hợp g.c.g của Chương 5.

::: figure fig:simf-aa-proof {fig=s12-simf-aa-proof width=0.85}
Chứng minh trường hợp g.g. Phép vị tự từ $A$ với hệ số phóng $k = DE \div AB$ đưa $ABC$ tới $AB_1C_1$, với $AB_1 = DE$. Khi đó $AB_1C_1$ và $DEF$ có một cạnh và hai góc ở hai đầu của nó bằng nhau, nên chúng bằng nhau.
:::

::: proof
Đặt $k = DE \div AB$. Phép vị tự từ $A$ với hệ số phóng $k$ đưa $B$ tới $B_1$ và $C$ tới $C_1$. Khi đó $AB_1 = k \times AB = DE$.

Góc của $AB_1C_1$ tại $A$ có cùng các cạnh với góc của $ABC$ tại $A$, vì $B_1$ nằm trên tia $AB$ và $C_1$ nằm trên tia $AC$. Vậy nó bằng $\angle A$, và do đó bằng $\angle D$. Góc tại $B_1$ bằng $\angle B$, theo @prop:simf-basic, và do đó bằng $\angle E$.

Vậy $AB_1C_1$ và $DEF$ có $AB_1 = DE$ và các góc ở hai đầu của các cạnh này bằng nhau. Theo @thm:cng-asa, $AB_1C_1 \cong DEF$. Một chuỗi các phép trượt, phép lật và phép quay đưa $AB_1C_1$ chồng khít lên $DEF$. Phép vị tự rồi đến chuỗi này đưa $ABC$ chồng khít lên $DEF$, nên $ABC \sim DEF$. Phần còn lại suy ra từ @prop:simf-parts.
:::

Tổng các góc của Chương 2 giải thích vì sao hai góc là đủ. Nếu hai góc của một tam giác bằng hai góc của một tam giác khác, thì các góc thứ ba cũng bằng nhau, theo @cor:asum-third-angle. Vậy trường hợp g.g nói rằng: các tam giác có cùng ba góc thì đồng dạng. Với hai tam giác vuông, chỉ cần thêm một cặp góc bằng nhau nữa là đủ.

Hãy so sánh điều này với @sec:simf-similar. Với tứ giác, các góc bằng nhau không cho hai hình đồng dạng. Với tam giác thì có. Một tam giác không thể thay đổi hình dạng mà vẫn giữ nguyên các góc, như một hình vuông biến thành một hình chữ nhật.

## Chiều cao từ bóng

Mặt Trời ở rất xa, nên các tia nắng của nó song song. Tại một thời điểm, chúng tạo cùng một góc với mặt đất phẳng ở mọi nơi. @fig:simf-shadow cho thấy một cái cây và một cây gậy dưới nắng.

::: figure fig:simf-shadow {fig=s12-simf-shadow width=0.85}
Một cái cây và một cây gậy trên mặt đất phẳng tại cùng một thời điểm. Cây gậy cao 1.5 m và bóng của nó dài 2 m. Bóng của cái cây dài 12 m. Các tia nắng song song, nên hai tam giác vuông có cùng các góc.
:::

::: example ex:simf-shadow (Chiều cao của một cái cây)
Một cây gậy dài 1.5 m dựng thẳng đứng và có bóng dài 2 m. Tại cùng thời điểm đó, bóng của một cái cây dài 12 m. Cái cây cao bao nhiêu?

Bước 1. Cây gậy và cái cây đứng thẳng, nên mỗi cái tạo một góc vuông với mặt đất.

Bước 2. Các tia nắng song song, và mặt đất là một cát tuyến. Vậy các góc giữa các tia nắng và mặt đất là các góc đồng vị, và chúng bằng nhau theo @prop:apl-corresponding.

Bước 3. Theo @thm:simf-aa, tam giác của cái cây và tam giác của cây gậy đồng dạng. Các bóng tương ứng với nhau, nên hệ số phóng là $k = 12 \div 2 = 6$.

Bước 4. Chiều cao của cái cây là $6 \times 1.5 = 9$ m.
:::

Bạn cũng có thể viết câu trả lời thành một phương trình tỉ số. Nếu $h$ là chiều cao của cái cây, thì
$$
\frac{h}{1.5} = \frac{12}{2}, \qquad h = 1.5 \times 6 = 9.
$$

## Bề rộng của con sông

Bây giờ ta quay lại với Mai và con sông của phần mở đầu. @fig:simf-river cho thấy bốn cái cọc của Mai.

::: figure fig:simf-river {fig=s12-simf-river width=0.55}
Các cọc của Mai nhìn từ trên xuống. Các góc tại $A$ và $C$ là góc vuông, và hai góc tại $B$ là hai góc đối đỉnh. Vậy các tam giác $ABT$ và $CBD$ đồng dạng, và $AT \div CD = AB \div CB$.
:::

::: example ex:simf-river (Qua sông)
Cọc $A$ đối diện với cái cây $T$. Mai đo được $AB = 12$ m, $BC = 4$ m và $CD = 5$ m. Các góc tại $A$ và $C$ là góc vuông, và $T$, $B$ và $D$ nằm trên một đường thẳng. Con sông rộng bao nhiêu?

Bước 1. Các góc $ABT$ và $CBD$ là hai góc đối đỉnh, nên chúng bằng nhau theo @thm:apl-vertically-opposite.

Bước 2. Các góc tại $A$ và $C$ là góc vuông. Theo @thm:simf-aa, $ABT \sim CBD$.

Bước 3. Cạnh $AB$ tương ứng với $CB$, nên hệ số phóng từ $CBD$ đến $ABT$ là $12 \div 4 = 3$.

Bước 4. Cạnh $AT$ tương ứng với $CD$, nên $AT = 3 \times 5 = 15$ m. Con sông rộng 15 m.
:::

Trong Chương 5, một người đo đạc tìm bề rộng của một con sông bằng hai tam giác bằng nhau. Cách đó cần đi ra xa con sông một quãng dài bằng bề rộng của con sông. Mai chỉ đi ra xa con sông 5 m, vì Mai có thể làm cho $BC$ ngắn và nhân với hệ số phóng.

::: check chk:simf-two-angles
1. Một tam giác có các góc $50^\circ$ và $60^\circ$. Một tam giác khác có các góc $60^\circ$ và $70^\circ$. Chúng có đồng dạng không?
2. Một cây cột dài 2 m có bóng dài 3 m. Tại cùng thời điểm đó, một tòa nhà có bóng dài 18 m. Tòa nhà cao bao nhiêu?
3. Hai tam giác vuông, mỗi tam giác có một góc $30^\circ$. Chúng có đồng dạng không? Vì sao?
:::
