---
title: "Chứng minh của Euclid bằng các hình vuông"
source: content/S16-euclidean-geometry/07-pythagoras-three-ways/02-pyt-euclid.md
source_hash: "8c7f728e"
translator: agent
reviewed_by: ""
---

Euclid không nhân các độ dài với nhau. Với ông, định lý Pythagore là một mệnh đề về các hình vuông: hình vuông dựng trên cạnh huyền có diện tích bằng tổng diện tích hai hình vuông dựng trên hai cạnh góc vuông. Đó là Mệnh đề 47 của Quyển I bộ *Cơ sở* [@heath1908], và hình vẽ của nó là một trong những hình nổi tiếng nhất của toán học. Chứng minh trong mục này đi theo Euclid. Nó dùng các sự kiện sau về diện tích từ S7, Chương 7:

1. hai tam giác bằng nhau có diện tích bằng nhau;
2. nếu một hình được cắt thành hai mảnh thì diện tích của nó bằng tổng diện tích hai mảnh;
3. hình chữ nhật có hai cạnh $x$ và $y$ có diện tích $xy$;
4. tam giác có diện tích $\tfrac12 \cdot \text{đáy} \cdot \text{chiều cao}$, trong đó đáy là một cạnh bất kỳ, và chiều cao là khoảng cách từ đỉnh đối diện đến đường thẳng chứa cạnh đó.

Chương 10 lấy một số sự kiện trong đó làm tiên đề về diện tích và chứng minh các sự kiện còn lại từ chúng. Các chứng minh ở đó không dùng định lý Pythagore, nên ở đây ta được phép dùng các sự kiện này.

## Hình vẽ

Dựng các hình vuông trên ba cạnh của tam giác vuông $ABC$, mỗi hình vuông nằm ở phía của đường thẳng không chứa tam giác, như trong @fig:pyt-euclid. Hình vuông trên $AB$ là $ABDE$, hình vuông trên $AC$ là $ACFG$, và hình vuông trên $BC$ là $BCMN$. Gọi $H$ là chân đường vuông góc kẻ từ $C$ đến $AB$, và gọi $L$ là giao điểm của đường thẳng $CH$ với $ED$. Theo @lem:pyt-foot-between, $H$ nằm giữa $A$ và $B$. Các đường thẳng $AE$, $HL$ và $BD$ đều vuông góc với $AB$, nên chúng song song với nhau (@thm:pll-alternate-parallel), và $HL$ chia hình vuông $ABDE$ thành hai hình chữ nhật $AHLE$ và $HBDL$.

::: figure fig:pyt-euclid {fig=s16-pyt-euclid width=0.95}
(a) Các hình vuông trên ba cạnh. Hai tam giác $GAB$ và $CAE$ bằng nhau: quay một tam giác một phần tư vòng quanh $A$ thì nó trùng với tam giác kia. (b) Hình vuông $ACFG$ và hình chữ nhật $AHLE$ có cùng diện tích, hình vuông $BCMN$ và hình chữ nhật $HBDL$ cũng vậy.
:::

::: theorem thm:pyt-euclid (Euclid I.47)
Trong hình trên, hình vuông $ACFG$ có cùng diện tích với hình chữ nhật $AHLE$, và hình vuông $BCMN$ có cùng diện tích với hình chữ nhật $HBDL$. Do đó hình vuông trên cạnh huyền có diện tích bằng tổng diện tích hai hình vuông trên hai cạnh góc vuông.
:::

::: proof
Ta chứng minh khẳng định thứ nhất qua bốn bước. Khẳng định thứ hai có cùng chứng minh, với $B$ ở vị trí của $A$.

*Bước 1: ba điểm $B$, $C$ và $F$ thẳng hàng.* Các góc $\angle ACB$ và $\angle ACF$ là góc vuông, và $B$, $F$ nằm ở hai phía của đường thẳng $AC$. Vậy hai góc này hợp thành một góc bẹt, và $F$ nằm trên tia đối của tia $CB$. Tương tự, $A$, $C$ và $M$ thẳng hàng.

*Bước 2: hai tam giác $GAB$ và $CAE$ bằng nhau.* Ta có $GA = CA$ và $AB = AE$, vì chúng là các cạnh của cùng một hình vuông. Góc $\angle GAB$ gồm góc vuông $\angle GAC$ và góc $\angle CAB$. Góc $\angle CAE$ gồm góc $\angle CAB$ và góc vuông $\angle BAE$. Vậy $\angle GAB = 90^\circ + \angle A = \angle CAE$, và trường hợp c.g.c (@def:cgr-axiom-sas) cho $\triangle GAB \cong \triangle CAE$. Nói riêng, hai tam giác có cùng diện tích.

*Bước 3: tam giác $GAB$ bằng một nửa hình vuông $ACFG$.* Lấy $AG$ làm đáy. Theo Bước 1, đường thẳng $BF$ vuông góc với $AC$, nên nó song song với $AG$. Vậy khoảng cách từ $B$ đến đường thẳng $AG$ bằng khoảng cách giữa hai đường thẳng song song $AG$ và $CF$, tức là $AC$ (@cor:pgm-parallel-segments). Diện tích tam giác là $\tfrac12 \cdot AG \cdot AC = \tfrac12 b^2$, bằng một nửa diện tích hình vuông.

*Bước 4: tam giác $CAE$ bằng một nửa hình chữ nhật $AHLE$.* Lấy $AE$ làm đáy. Điểm $C$ nằm trên đường thẳng $HL$, song song với $AE$. Vậy khoảng cách từ $C$ đến đường thẳng $AE$ bằng khoảng cách $AH$ giữa hai đường thẳng song song này. Diện tích tam giác là $\tfrac12 \cdot AE \cdot AH$, bằng một nửa diện tích hình chữ nhật $AHLE$.

Theo các Bước 2 đến 4, hình vuông $ACFG$ và hình chữ nhật $AHLE$ đều bằng hai lần cùng một diện tích, nên chúng có diện tích bằng nhau. Cùng với khẳng định thứ hai, hình vuông $ABDE$, gồm hai hình chữ nhật, có diện tích bằng tổng diện tích hai hình vuông $ACFG$ và $BCMN$.
:::

Tính bằng số, hình chữ nhật $AHLE$ có hai cạnh $AE = c$ và $AH = q$, nên chứng minh cho ta $b^2 = qc$, và tương tự $a^2 = pc$. Đây là hai đẳng thức của @thm:pyt-altitude. Hai chứng minh đi đến cùng các đẳng thức bằng hai con đường khác nhau: một bằng tỉ số của các tam giác đồng dạng, một bằng diện tích. Cộng các đẳng thức, ta được $a^2 + b^2 = (p + q)c = c^2$, chính là @eq:pyt-main.

::: example ex:pyt-euclid-numbers (Các hình chữ nhật tính bằng số)
Cho $a = 6$ và $b = 8$, tính bằng xăng-ti-mét, nên $c = 10$. Hình vuông trên $AC$ có diện tích $64$, và hình chữ nhật $AHLE$ có cạnh $AE = 10$, nên $AH = 6.4$. Tương tự, $BH = 36 / 10 = 3.6$. Đường thẳng $CL$ chia hình vuông có diện tích 100 thành hai hình chữ nhật có diện tích 64 và 36.
:::

::: remark rem:pyt-euclid-steps (Vì sao chứng minh lại quay một tam giác)
Bước 2 là cốt lõi của chứng minh. Hình vuông trên $AC$ và hình chữ nhật $AHLE$ có hình dạng khác nhau, và không có phép dời hình nào biến hình này thành hình kia. Chứng minh đi qua hai tam giác. Mỗi tam giác bằng một nửa một trong hai hình, vì nó có cùng đáy và cùng chiều cao với hình đó. Và hai tam giác bằng nhau: phép quay một phần tư vòng quanh $A$ biến $C$ thành $G$ thì biến $E$ thành $B$. Chương 10 tổng quát hóa ý này: các tam giác có cùng đáy và nằm giữa cùng hai đường thẳng song song thì có cùng diện tích.
:::

::: check chk:pyt-euclid
1. Trong @fig:pyt-euclid, hãy gọi tên tam giác bằng $\triangle CBD$, và phép quay biến tam giác này thành tam giác kia.
2. Một tam giác vuông có hai cạnh góc vuông $BC = 5$ cm và $CA = 12$ cm. Tính diện tích hai hình chữ nhật $AHLE$ và $HBDL$, và độ dài $AH$.
3. Bước 3 của chứng minh dùng sự kiện nào trong bốn sự kiện về diện tích?
:::
