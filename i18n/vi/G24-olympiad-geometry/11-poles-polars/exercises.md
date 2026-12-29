---
title: "Bài tập"
source: content/G24-olympiad-geometry/11-poles-polars/exercises.md
source_hash: "bd034c17"
translator: agent
reviewed_by: ""
---

Trong mỗi chứng minh, hãy nói rõ những điểm nào có thể trùng nhau hoặc là $\infty$. Như trong @sec:plh-polar, $\omega$ là một đường tròn có tâm $O$ và bán kính $r$.

::: exercise exr:plh-harmonic-mean {level=1}
Cho $A$, $B$, $C$, $D$ là các điểm của một đường thẳng, có tọa độ lần lượt là $0$, $b$, $c$, $d$, với $b$, $c$, $d$ khác $0$ và $c \ne b$. Chứng minh rằng $(A, B; C, D) = -1$ khi và chỉ khi $2/b = 1/c + 1/d$. Tìm $d$ khi $b = 10$ và $c = 4$.
:::

::: exercise exr:plh-six-values {level=1}
Cho $A$, $B$, $C$, $D$ là bốn điểm khác nhau của một đường thẳng với $(A, B; C, D) = k$. Chứng minh rằng $(A, C; B, D) = 1 - k$. Từ đó suy ra rằng $24$ cách sắp thứ tự bốn điểm chỉ cho các giá trị $k$, $1/k$, $1 - k$, $1/(1 - k)$, $(k - 1)/k$, $k/(k - 1)$. Với một hàng điểm điều hòa, ta gặp những giá trị nào?
:::

::: exercise exr:plh-apollonius-numbers {level=1}
Cho $A = (0, 0)$ và $B = (4, 0)$. Hai điểm $C$ và $D$ của đường thẳng $AB$ có khoảng cách đến $A$ gấp ba lần khoảng cách đến $B$, và $C$ nằm giữa $A$ và $B$. Tìm $C$, $D$, tâm $N$ và bán kính $\rho$ của đường tròn Apollonius với tỉ số $3$. Kiểm tra rằng $X = (27/5, 6/5)$ nằm trên đường tròn đó và $\lvert XA \rvert = 3 \lvert XB \rvert$.
:::

::: exercise exr:plh-fourth-harmonic {level=2}
Cho ba điểm khác nhau $A$, $B$, $C$ của một đường thẳng $\ell$, trong đó $C$ không phải là trung điểm của $AB$. Chọn $F$ không nằm trên $\ell$ và $Q \notin \{F, C\}$ trên đường thẳng $FC$ sao cho $AQ \nparallel FB$ và $BQ \nparallel FA$. Gọi $U = AQ \cap FB$ và $V = BQ \cap FA$, và gọi $D$ là giao điểm của $UV$ và $\ell$. Chứng minh rằng $(A, B; C, D) = -1$. Vậy chỉ cần thước thẳng là tìm được điểm liên hợp điều hòa.
:::

::: exercise exr:plh-feet {level=2}
Cho tam giác nhọn $ABC$ với $\lvert AB \rvert \ne \lvert AC \rvert$. Gọi $D$, $E$, $F$ lần lượt là chân các đường cao kẻ từ $A$, $B$, $C$, và gọi $M$ là trung điểm của $BC$. Gọi $T$ là giao điểm của $EF$ và $BC$. Chứng minh rằng $(B, C; D, T) = -1$ và $\overline{MD} \cdot \overline{MT} = \lvert MB \rvert^2$.
:::

::: exercise exr:plh-chord-tangents {level=2}
Cho $CD$ là một dây cung của $\omega$, không phải là đường kính, nằm trên một đường thẳng đi qua một điểm $P \ne O$. Chứng minh rằng hai tiếp tuyến tại $C$ và $D$ cắt nhau trên đường đối cực của $P$. Điều gì xảy ra khi $CD$ là đường kính?
:::

::: exercise exr:plh-harmonic-apollonius {level=2}
Cho $ABCD$ là một tứ giác điều hòa nội tiếp đường tròn $\Gamma$, với $\lvert AB \rvert \ne \lvert BC \rvert$. Chứng minh rằng đường tròn Apollonius của $A$ và $C$ đi qua $B$ thì cũng đi qua $D$, và đường tròn này trực giao với $\Gamma$.
:::

::: exercise exr:plh-gergonne {level=3}
Đường tròn nội tiếp của tam giác $ABC$, với $\lvert AB \rvert \ne \lvert AC \rvert$, tiếp xúc với $BC$, $CA$, $AB$ lần lượt tại $D$, $E$, $F$. Gọi $T$ là giao điểm của $EF$ và $BC$. Dùng đường đối cực để chứng minh rằng $(B, C; D, T) = -1$.
:::

::: exercise exr:plh-polar-h {level=3}
Trong @exr:plh-feet, gọi $H$ là trực tâm. Chứng minh rằng $MH \perp AT$. Hãy dùng đường tròn đường kính $BC$.
:::

::: exercise exr:plh-butterfly {level=3}
Cho $M$ là trung điểm của một dây cung $PQ$ của $\Gamma$. Hai dây cung khác nhau $AB$ và $CD$, đều khác $PQ$, đi qua $M$. Hai đường thẳng $AD$ và $BC$ cắt đường thẳng $PQ$ lần lượt tại $X$ và $Y$. Chứng minh rằng $M$ là trung điểm của $XY$. Trước hết, hãy chỉ ra rằng $(P, Q; X, M) = (P, Q; M, Y)$.
:::

::: exercise exr:plh-imo1990 {level=3 source=imo1990}
(IMO 1990, Bài 1.) Hai dây cung $AB$ và $CD$ của một đường tròn cắt nhau tại một điểm $E$ nằm bên trong đường tròn. Cho $M$ là một điểm nằm bên trong đoạn thẳng $EB$. Tiếp tuyến tại $E$ của đường tròn đi qua $D$, $E$ và $M$ cắt các đường thẳng $BC$ và $AC$ lần lượt tại $F$ và $G$. Biết $AM/AB = t$, tính $EG/EF$ theo $t$.
:::

::: exercise exr:plh-brocard-parallel {level=3}
Cho $\omega$ là đường tròn đơn vị, và cho $A = (-a, h)$, $B = (a, h)$, $C = (-c, k)$, $D = (c, k)$ nằm trên $\omega$, với $a, c > 0$, $a \ne c$ và $h \ne k$. Vậy $AB \parallel CD$. Gọi $Q$ là giao điểm của $AD$ và $BC$, và gọi $R$ là giao điểm của $AC$ và $BD$. Tìm $Q$ và $R$, và chứng minh rằng $R$ nằm trên đường đối cực của $Q$.
:::

::: exercise exr:plh-ruler-tangent-point {level=4}
Cho một đường tròn $\omega$ đã vẽ sẵn và một điểm $U$ của $\omega$. Hãy dựng tiếp tuyến tại $U$ chỉ bằng thước thẳng.
:::

::: exercise exr:plh-self-polar {level=4}
Đường đối cực của mỗi đỉnh của tam giác $PQR$ đối với $\omega$ là đường thẳng chứa cạnh đối diện. Chứng minh rằng $O$ là trực tâm, tam giác có một góc tù, và có đúng một đỉnh nằm bên trong $\omega$.
:::

::: exercise exr:plh-imo2017 {level=4 source=imo2017}
(IMO 2017, Bài 4.) Cho $R$ và $S$ là hai điểm khác nhau trên một đường tròn $\Omega$ sao cho $RS$ không phải là đường kính. Gọi $\ell$ là tiếp tuyến của $\Omega$ tại $R$. Điểm $T$ thỏa mãn điều kiện $S$ là trung điểm của đoạn thẳng $RT$. Điểm $J$ được chọn trên cung nhỏ $RS$ của $\Omega$ sao cho đường tròn ngoại tiếp $\Gamma$ của tam giác $JST$ cắt $\ell$ tại hai điểm phân biệt. Gọi $A$ là điểm chung gần $R$ hơn của $\Gamma$ và $\ell$. Đường thẳng $AJ$ cắt lại $\Omega$ tại $K$. Chứng minh rằng đường thẳng $KT$ tiếp xúc với $\Gamma$.
:::

::: exercise exr:plh-imo2010 {level=4 source=imo2010}
(IMO 2010, Bài 4.) Cho $P$ là một điểm nằm bên trong tam giác $ABC$. Các đường thẳng $AP$, $BP$ và $CP$ cắt lại đường tròn ngoại tiếp $\Gamma$ của tam giác $ABC$ lần lượt tại $K$, $L$ và $M$. Tiếp tuyến của $\Gamma$ tại $C$ cắt đường thẳng $AB$ tại $S$. Giả sử $SC = SP$. Chứng minh rằng $MK = ML$.
:::

## Cùng trao đổi

- Phép chiếu từ một điểm không giữ nguyên trung điểm, nhưng giữ nguyên hàng điểm điều hòa. Hãy giải thích cho một bạn vì sao hai điều này có thể cùng đúng.
- $\infty$ có phải là một điểm không? Hãy nói xem bạn được lợi gì và phải chú ý điều gì khi coi nó là một điểm.
- Trong chương này, đường đối cực được định nghĩa theo hai cách: là đường thẳng đi qua điểm nghịch đảo, và là đường thẳng gồm các điểm liên hợp điều hòa. Bạn sẽ dạy cách nào trước, và vì sao?
