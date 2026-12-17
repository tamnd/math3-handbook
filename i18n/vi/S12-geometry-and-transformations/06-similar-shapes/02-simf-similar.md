---
title: Hai hình đồng dạng
source: content/S12-geometry-and-transformations/06-similar-shapes/02-simf-similar.md
source_hash: "891ed922"
translator: agent
reviewed_by: ""
---

Một tấm ảnh và bản phóng to của nó có cùng hình dạng. Một tấm bản đồ và thị trấn có cùng hình dạng. Trong Chương 5, hai hình bằng nhau khi các phép biến đổi đưa hình này chồng khít lên hình kia. Bây giờ ta cho phép thêm một phép vị tự.

## Cùng hình dạng

::: definition def:simf-similar (Hai hình đồng dạng)
Hai hình là đồng dạng khi một phép vị tự, theo sau là một chuỗi các phép trượt, phép lật và phép quay, đưa hình này chồng khít lên hình kia. Ta gọi chúng là **hai hình đồng dạng**. Hệ số phóng của phép vị tự là hệ số phóng từ hình thứ nhất đến hình thứ hai.
:::

Ta viết $ABC \sim DEF$ khi tam giác $ABC$ đồng dạng với tam giác $DEF$, và các phép biến đổi đưa $A$ tới $D$, $B$ tới $E$ và $C$ tới $F$. Cũng như với $\cong$ trong Chương 5, thứ tự của các chữ cái cho biết các đỉnh nào tương ứng với nhau. @fig:simf-chain cho thấy hai bước.

::: figure fig:simf-chain {fig=s12-simf-chain width=0.85}
Hai tam giác đồng dạng. Phép vị tự từ $O$ với hệ số phóng 1.5 đưa $ABC$ tới tam giác nét đứt. Sau đó một phép quay một phần tư vòng và một phép trượt đặt tam giác nét đứt chồng khít lên $DEF$. Vậy $ABC \sim DEF$.
:::

Hai hình bằng nhau là đồng dạng, với hệ số phóng 1. Phép vị tự với $k = 1$ giữ mọi điểm ở nguyên chỗ, và chỉ còn lại các phép dời hình. Vậy @def:cng-congruent là một phần của định nghĩa mới.

## Những gì hai tam giác đồng dạng có chung

::: proposition prop:simf-parts (Hai tam giác đồng dạng có các góc bằng nhau và các cạnh theo cùng một tỉ số)
Nếu $ABC \sim DEF$ với hệ số phóng $k$, thì
$$
\angle A = \angle D, \qquad \angle B = \angle E, \qquad \angle C = \angle F,
$$
và
$$
DE = k \times AB, \qquad EF = k \times BC, \qquad FD = k \times CA.
$$
:::

::: proof
Phép vị tự giữ nguyên mọi góc và nhân mọi cạnh với $k$, theo @prop:simf-basic. Các phép trượt, phép lật và phép quay giữ nguyên mọi góc và mọi độ dài, theo @prop:mov-basic. Vậy mỗi góc của $DEF$ bằng góc tương ứng của $ABC$, và mỗi cạnh của $DEF$ bằng $k$ lần cạnh tương ứng của $ABC$.
:::

Ta có thể viết dòng thứ hai thành một dãy các tỉ số bằng nhau:
$$
\frac{DE}{AB} = \frac{EF}{BC} = \frac{FD}{CA} = k.
$$
Ta nói các cạnh tỉ lệ với nhau, và dãy đẳng thức này là một [[proportion|tỉ lệ thức]]. Để tìm một cạnh còn thiếu, hãy tìm $k$ từ một cặp cạnh tương ứng, rồi nhân.

::: example ex:simf-three-four-five (Một tam giác có các cạnh 3, 4 và 5)
Một tam giác có các cạnh 3 cm, 4 cm và 5 cm. Một tam giác đồng dạng với nó có cạnh ngắn nhất dài 6 cm. Tìm các cạnh còn lại của nó.

Bước 1. Hệ số phóng nhân mọi cạnh với cùng một số dương, nên cạnh ngắn nhất đi tới cạnh ngắn nhất. Hệ số phóng là $k = 6 \div 3 = 2$.

Bước 2. Các cạnh còn lại là $2 \times 4 = 8$ cm và $2 \times 5 = 10$ cm.
:::

::: example ex:simf-letters (Đọc các chữ cái)
Ta biết $ABC \sim PQR$, với $AB = 6$ cm, $BC = 8$ cm, $PQ = 9$ cm và $RP = 12$ cm. Tìm $QR$ và $CA$.

Bước 1. Các chữ cái ghép $A$ với $P$, $B$ với $Q$ và $C$ với $R$. Vậy $PQ$ tương ứng với $AB$, và $k = 9 \div 6 = 1.5$.

Bước 2. $QR$ tương ứng với $BC$, nên $QR = 1.5 \times 8 = 12$ cm.

Bước 3. $RP$ tương ứng với $CA$, nên $12 = 1.5 \times CA$, và $CA = 12 \div 1.5 = 8$ cm.
:::

Một lỗi thường gặp là cộng thay vì nhân. Các cạnh 3, 4 và 5, mỗi cạnh cộng thêm 3, cho 6, 7 và 8. Tam giác đó có hình dạng khác: các cạnh của nó không theo cùng một tỉ số, vì $6 \div 3 = 2$ nhưng $7 \div 4 = 1.75$.

## Các góc bằng nhau không đủ khi có bốn cạnh

Với tam giác, @sec:simf-two-angles chứng minh rằng các góc bằng nhau là đủ để hai hình đồng dạng. Với tứ giác thì điều này sai, và một trường hợp chỉ dùng các cạnh cũng sai. @fig:simf-quads cho thấy vì sao.

::: figure fig:simf-quads {fig=s12-simf-quads width=0.85}
(a) Một hình vuông và một hình chữ nhật. Mọi góc của chúng đều là góc vuông, nhưng các cạnh của hình chữ nhật không theo cùng một tỉ số với các cạnh của hình vuông. (b) Một hình vuông và một hình thoi. Bốn cạnh của mỗi hình bằng nhau, nên các cạnh theo cùng một tỉ số, nhưng các góc khác nhau.
:::

Trong (a), một hình vuông và một hình chữ nhật có cùng bốn góc. Nếu chúng đồng dạng, mỗi cạnh của hình chữ nhật sẽ bằng $k$ lần một cạnh của hình vuông. Khi đó cả bốn cạnh của hình chữ nhật sẽ bằng nhau, và nó sẽ là một hình vuông. Trong (b), mọi cạnh của hình thoi đều bằng $k$ lần cạnh của hình vuông. Nhưng một hình thoi có một góc $60^\circ$ không thể đồng dạng với một hình vuông, vì hai hình đồng dạng có các góc bằng nhau. Vậy với một tứ giác, ta phải kiểm tra cả các góc lẫn tỉ số của các cạnh.

::: check chk:simf-similar
1. Ta biết $ABC \sim XYZ$. Góc nào của $XYZ$ bằng $\angle B$? Cạnh nào tương ứng với $CA$?
2. Hai tam giác đồng dạng với hệ số phóng 3. Một cạnh của tam giác thứ nhất dài 7 cm, và một góc bằng $40^\circ$. Cạnh và góc tương ứng của tam giác thứ hai là bao nhiêu?
3. Hai hình vuông có luôn đồng dạng không? Hai hình chữ nhật có luôn đồng dạng không?
:::
