---
title: Diện tích, thể tích và số pi
source: content/S12-geometry-and-transformations/06-similar-shapes/05-simf-area-volume.md
source_hash: "8ca7fc07"
translator: agent
reviewed_by: ""
---

Khi một tấm ảnh được phóng to với hệ số phóng 2, tờ giấy cần diện tích gấp 4 lần, chứ không phải gấp 2 lần. S9 đã tìm ra quy tắc này cho hình chữ nhật (@prop:scl-area). Bây giờ ta chứng minh nó cho mọi tam giác, mọi đa giác và mọi hình tròn. Sau đó ta giữ lời hứa của S7, và chứng minh rằng mọi đường tròn có cùng một số $\pi$.

## Diện tích

@fig:simf-area-triangle cho thấy một tam giác và ảnh của nó qua phép vị tự với hệ số phóng 2 từ đỉnh $B$. Đáy tăng gấp đôi, và chiều cao cũng tăng gấp đôi.

::: figure fig:simf-area-triangle {fig=s12-simf-area-triangle width=0.5}
Tam giác $ABC$ và ảnh $A'BC'$ của nó qua phép vị tự với hệ số phóng 2 từ $B$. Chân $H$ của đường cao đi tới chân $H'$. Đáy và chiều cao đều tăng gấp đôi, nên diện tích lớn gấp $2 \times 2 = 4$ lần.
:::

::: theorem thm:simf-area (Diện tích của hai hình đồng dạng)
Nếu hai tam giác, hai đa giác hoặc hai hình tròn đồng dạng với hệ số phóng $k$, thì diện tích của hình thứ hai bằng $k^2$ lần diện tích của hình thứ nhất.
:::

::: proof
Tam giác. Cho tam giác là $ABC$, và gọi $H$ là chân đường vuông góc kẻ từ $A$ đến đường thẳng $BC$. Phép vị tự đưa $A$, $B$, $C$, $H$ tới $A'$, $B'$, $C'$, $H'$. Các điểm $B$, $C$ và $H$ nằm trên một đường thẳng, nên các ảnh của chúng cũng nằm trên một đường thẳng, theo @prop:simf-basic. Góc $AHB$ là góc vuông, và phép vị tự giữ nguyên nó. Vậy $A'H'$ là chiều cao của $A'B'C'$ ứng với đáy $B'C'$. Ngoài ra $B'C' = k \times BC$ và $A'H' = k \times AH$. Theo @prop:cutm-triangle,
$$
\text{area of } A'B'C' = \tfrac{1}{2} \times k \times BC \times k \times AH = k^2 \times \text{area of } ABC.
$$
Các phép biến đổi sau phép vị tự giữ nguyên độ dài và góc vuông, nên theo cách tương tự chúng giữ nguyên đáy, chiều cao và diện tích.

Đa giác. Cắt đa giác thành các tam giác. Phép vị tự và các phép biến đổi đưa những tam giác này tới những tam giác ghép thành đa giác thứ hai. Diện tích của mỗi mảnh được nhân với $k^2$, nên tổng cũng được nhân với $k^2$.

Hình tròn. Phép vị tự từ tâm đưa hình tròn bán kính $r$ chồng khít lên hình tròn bán kính $kr$. Theo @prop:disc-area, diện tích của nó là
$$
\pi \times (kr)^2 = k^2 \times \pi r^2.
$$
:::

Một lỗi thường gặp là nhân diện tích với $k$. Độ dài đi theo $k$, nhưng một diện tích có độ dài theo hai chiều, nên nó đi theo $k \times k$.

::: example ex:simf-photo (Phóng to một tấm ảnh)
Một tấm ảnh có kích thước 10 cm nhân 15 cm. Nó được phóng to với hệ số phóng 3. Bản phóng to cần nhiều giấy gấp bao nhiêu lần?

Bước 1. Bản phóng to có kích thước 30 cm nhân 45 cm.

Bước 2. Các diện tích là $10 \times 15 = 150$ cm$^2$ và $30 \times 45 = 1350$ cm$^2$.

Bước 3. $1350 \div 150 = 9 = 3^2$. Bản phóng to cần nhiều giấy gấp 9 lần, chứ không phải gấp 3 lần.
:::

## Thể tích

Một hình khối có độ dài theo ba chiều. Nếu tất cả chúng được nhân với $k$, thì thể tích được nhân với $k \times k \times k$. S9 đã tìm ra quy tắc này cho các hình hộp (@prop:scl-volume). Với Chương 11, ta có thể chứng minh nó cho hình lăng trụ và hình trụ.

::: proposition prop:simf-volume (Thể tích của hai hình lăng trụ và hai hình trụ đồng dạng)
Lấy một hình lăng trụ đứng hoặc một hình trụ. Thay đáy của nó bằng một đáy đồng dạng với hệ số phóng $k$, và chiều cao $h$ của nó bằng $k \times h$. Khi đó thể tích được nhân với $k^3$.
:::

::: proof
Theo @thm:cyl-prism-volume và @thm:cyl-cylinder-volume, thể tích bằng diện tích $B$ của đáy nhân với chiều cao $h$. Theo @thm:simf-area, đáy mới có diện tích $k^2 \times B$. Vậy thể tích mới là
$$
k^2 B \times k h = k^3 \times Bh.
$$
:::

::: example ex:simf-tins (Hai cái hộp thiếc)
Một cái hộp thiếc cao 10 cm và chứa được 0.3 L. Một cái hộp thiếc đồng dạng với nó cao 20 cm. Nó chứa được bao nhiêu?

Bước 1. Hệ số phóng là $k = 20 \div 10 = 2$.

Bước 2. Thể tích được nhân với $2^3 = 8$. Cái hộp lớn chứa được $8 \times 0.3 = 2.4$ L.
:::

## Mọi đường tròn có cùng một số pi

Trong S7, bạn đã đo những vật tròn và thấy rằng chu vi chia cho đường kính lần nào cũng xấp xỉ 3.14 (@sec:circum-pi). S7 đã đưa ra một lý do: một đường tròn vẽ lớn gấp đôi thì mọi độ dài đều dài gấp đôi. Bây giờ ta có thể làm cho lý do này chặt chẽ. @fig:simf-same-pi cho thấy ý tưởng.

::: figure fig:simf-same-pi {fig=s12-simf-same-pi width=0.4}
Hai đường tròn có cùng tâm $O$ và các bán kính 1 và 2. Phép vị tự từ $O$ với hệ số phóng 2 đưa đường tròn nhỏ chồng khít lên đường tròn lớn, và lục giác nhỏ chồng khít lên lục giác lớn.
:::

::: theorem thm:simf-same-pi (Mọi đường tròn có cùng một số pi)
Với mọi đường tròn, chu vi chia cho đường kính là cùng một số.
:::

::: proof
Lấy hai đường tròn. Một phép trượt giữ nguyên độ dài, nên ta có thể trượt một đường tròn cho đến khi cả hai có cùng tâm $O$. Cho đường tròn nhỏ có đường kính $d$ và chu vi $C$, và đường tròn lớn có đường kính $D$ và chu vi $C'$. Đặt $k = D \div d$.

Bước 1. Phép vị tự từ $O$ với hệ số phóng $k$ đưa mỗi điểm cách $O$ một khoảng $\tfrac{1}{2} d$ tới một điểm cách $O$ một khoảng $\tfrac{1}{2} D$. Vậy nó đưa đường tròn nhỏ chồng khít lên đường tròn lớn.

Bước 2. Vẽ một [[regular-polygon|đa giác đều]] có $n$ cạnh bên trong đường tròn nhỏ, với các đỉnh nằm trên đường tròn. Gọi $p$ là chu vi của nó. Phép vị tự đưa các đỉnh của nó lên đường tròn lớn, và mỗi cạnh tới một cạnh dài gấp $k$ lần, theo @prop:simf-basic. Vậy nó cho một đa giác đều có $n$ cạnh bên trong đường tròn lớn, với chu vi $kp$. Hai đa giác cho cùng một tỉ số:
$$
\frac{kp}{D} = \frac{kp}{kd} = \frac{p}{d}.
$$

Bước 3. S7 đã cho thấy rằng, khi $n$ tăng, chu vi của các đa giác này tiến gần đến chu vi đường tròn tùy ý. Vậy các tỉ số $p \div d$ tiến gần đến $C \div d$ tùy ý, và cùng các tỉ số đó tiến gần đến $C' \div D$ tùy ý. Giả sử $C \div d$ và $C' \div D$ khác nhau. Khi đó với $n$ đủ lớn, một tỉ số $p \div d$ sẽ gần cả hai số, gần hơn một nửa khoảng cách giữa chúng. Điều đó không thể xảy ra. Vậy $C \div d = C' \div D$.
:::

Số này là $\pi$. Chứng minh dùng một ý từ S7: chu vi đường tròn là số mà chu vi của các đa giác bên trong tiến gần đến. Các tập sau nghiên cứu những số như vậy cẩn thận hơn.

::: check chk:simf-area-volume
1. Hai tam giác đồng dạng với hệ số phóng 3. Tam giác nhỏ có diện tích 4 cm$^2$. Diện tích của tam giác lớn là bao nhiêu?
2. Hai hình trụ đồng dạng cao 5 cm và 10 cm. Thể tích của hình trụ lớn gấp bao nhiêu lần thể tích của hình trụ nhỏ?
3. Một hình vuông cạnh 2 cm được vị tự với hệ số phóng $\tfrac{1}{2}$. Diện tích mới bằng bao nhiêu phần của diện tích cũ?
:::
