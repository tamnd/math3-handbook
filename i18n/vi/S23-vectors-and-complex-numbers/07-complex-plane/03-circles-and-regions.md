---
title: Đường tròn và miền
source: content/S23-vectors-and-complex-numbers/07-complex-plane/03-circles-and-regions.md
source_hash: "dea29719"
translator: agent
reviewed_by: ""
---

Một phương trình hoặc một bất phương trình theo $z$ mô tả một tập điểm của mặt phẳng phức. Vì $|z - c|$ là khoảng cách từ $z$ đến $c$, nhiều tập điểm như vậy rất dễ hình dung.

## Đường tròn

::: proposition prop:plane-circle (Đường tròn)
Cho $c = p + qi$ là một số phức và $r > 0$ là một số thực. Các điểm $z$ thỏa mãn
$$ |z - c| = r $$ {#eq:plane-circle}
tạo thành đường tròn tâm $c$ bán kính $r$. Với $z = x + yi$, phương trình này là $(x - p)^2 + (y - q)^2 = r^2$.
:::

::: proof
Theo @eq:plane-distance, $|z - c|$ là khoảng cách giữa $z$ và $c$. Vậy @eq:plane-circle đúng với đúng những điểm cách $c$ một khoảng $r$, tức là các điểm của đường tròn. Cả $|z - c|$ và $r$ đều không âm, nên @eq:plane-circle đúng khi và chỉ khi $|z - c|^2 = r^2$, tức là $(x - p)^2 + (y - q)^2 = r^2$.
:::

::: lean prop:plane-circle
:::

Vậy phương trình $|z - (2 + i)| = 2$ cho đường tròn tâm $2 + i$ bán kính 2 (@fig:plane-circle (a)). Theo tọa độ, phương trình đó là $(x - 2)^2 + (y - 1)^2 = 4$. Dạng phức ngắn hơn, và cho thấy ngay tâm và bán kính.

::: pitfall pit:plane-centre-sign (Dấu của tâm)
Đường tròn $|z + 1 - 2i| = 1$ không có tâm $1 - 2i$. Trước hết, hãy viết phương trình về dạng @eq:plane-circle: $z + 1 - 2i = z - (-1 + 2i)$. Vậy tâm là $-1 + 2i$ (@fig:plane-circle (b)). Tương tự, $|z + 3| = 2$ là đường tròn tâm $-3$.
:::

::: figure fig:plane-circle {fig=s23-plane-circle width=0.8}
(a) Đường tròn $|z - (2 + i)| = 2$: mỗi điểm $z$ trên đó cách tâm $2 + i$ một khoảng bằng 2. (b) Đường tròn $|z + 1 - 2i| = 1$ có tâm $-1 + 2i$. Điểm $1 - 2i$ là điểm đối xứng với tâm qua gốc tọa độ, một đáp án sai hay gặp.
:::

Một số phương trình cần biến đổi trước một bước. Theo @prop:plane-modulus-rules (c), phương trình $|2z - 6i| = 4$ chính là $2|z - 3i| = 4$, nên đó là đường tròn $|z - 3i| = 2$.

## Miền

Nếu thay dấu bằng bởi dấu bất đẳng thức, ta được một miền:

- $|z - c| < r$ là phần bên trong đường tròn, một [hình tròn]{.idx};
- $|z - c| \le r$ là hình tròn cùng với đường tròn biên của nó;
- $|z - c| > r$ là phần bên ngoài đường tròn.

Các điều kiện về phần thực và phần ảo cho ta nửa mặt phẳng và dải. Chẳng hạn $\operatorname{Re} z > 1$ là nửa mặt phẳng nằm bên phải đường thẳng đứng $x = 1$, còn $-1 \le \operatorname{Im} z \le 1$ là một dải nằm ngang. Trong hình vẽ, ta vẽ biên bằng nét liền nếu nó thuộc miền và bằng nét đứt nếu nó không thuộc miền (@fig:plane-regions).

::: figure fig:plane-regions {fig=s23-plane-regions width=0.9}
Ba miền. (a) Hình tròn $|z - 1 - i| \le 1$, kể cả biên. (b) Hình vành khăn $1 \le |z| \le 2$ nằm giữa hai đường tròn tâm 0. (c) Nửa mặt phẳng $\operatorname{Re} z > 1$; biên của nó vẽ nét đứt vì các điểm có $\operatorname{Re} z = 1$ không thuộc miền này.
:::

## Cách đều hai điểm

::: example ex:plane-bisector
Tìm các điểm $z$ thỏa mãn $|z - 2| = |z - 2i|$.

Đó là các điểm cách đều $2$ và $2i$. Trong hình học, chúng tạo thành [đường trung trực]{.idx} của đoạn thẳng nối $2$ và $2i$. Ta kiểm tra điều này bằng tọa độ. Với $z = x + yi$, bình phương hai vế:
$$ (x - 2)^2 + y^2 = x^2 + (y - 2)^2. $$
Khai triển và giản ước $x^2$ và $y^2$: $-4x + 4 = -4y + 4$, nên $y = x$. Tập hợp cần tìm là đường thẳng $y = x$ (@fig:plane-loci (a)). Đường thẳng này đi qua trung điểm $1 + i$ của đoạn thẳng và vuông góc với đoạn thẳng đó.
:::

Nếu tỉ số của hai khoảng cách khác 1 thì tập hợp là một đường tròn.

::: example ex:plane-apollonius
Tìm các điểm $z$ thỏa mãn $|z - 3| = 2|z|$.

Với $z = x + yi$, bình phương hai vế: $(x - 3)^2 + y^2 = 4(x^2 + y^2)$. Khai triển: $x^2 - 6x + 9 + y^2 = 4x^2 + 4y^2$, nên $3x^2 + 6x + 3y^2 = 9$ và $x^2 + 2x + y^2 = 3$. Thêm bớt để được bình phương đầy đủ:
$$ (x + 1)^2 + y^2 = 4. $$
Vậy tập hợp cần tìm là đường tròn $|z + 1| = 2$, tâm $-1$ bán kính 2 (@fig:plane-loci (b)). Kiểm tra hai điểm: với $z = 1$ ta có $|1 - 3| = 2 = 2|1|$, và với $z = -3$ ta có $|-6| = 6 = 2|-3|$.
:::

Đường tròn loại này gọi là [đường tròn Apollonius]{.idx}. Với hai điểm 0 và 1, @exr:plane-apollonius-general chứng minh rằng mỗi tỉ số khác 1 đều cho một đường tròn.

::: figure fig:plane-loci {fig=s23-plane-loci width=0.9}
(a) Các điểm thỏa mãn $|z - 2| = |z - 2i|$ tạo thành đường thẳng $y = x$, đường trung trực của đoạn thẳng nối 2 và $2i$. (b) Các điểm thỏa mãn $|z - 3| = 2|z|$ tạo thành đường tròn tâm $-1$ bán kính 2. Với điểm được đánh dấu $z = -1 + 2i$, hai khoảng cách là $\sqrt{20}$ và $\sqrt{5}$.
:::

::: check chk:plane-circles
1. Cho biết tâm và bán kính của $|z - 3 + i| = 4$ và của $|2z - 4| = 6$.
2. Điểm $1 + 2i$ nằm trong, nằm trên hay nằm ngoài đường tròn $|z - 4 - 6i| = 5$?
3. Những điểm $z$ nào thỏa mãn $|z + i| = |z - i|$?
:::
