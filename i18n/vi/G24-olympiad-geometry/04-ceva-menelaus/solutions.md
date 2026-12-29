---
title: "Lời giải"
source: content/G24-olympiad-geometry/04-ceva-menelaus/solutions.md
source_hash: "ae89c90b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cev-ratios
1. $[ABC] = \tfrac12 (1 \cdot 1 - 0 \cdot 0) = \tfrac12$, và $[ACB] = -\tfrac12$ theo (b) của @lem:cev-signed-rules. Các điểm $A$, $B$, $C$ chạy ngược chiều kim đồng hồ.
2. Tỉ số âm, nên $D$ nằm ngoài đoạn thẳng $BC$. Với một cái thước đặt $B$ ở số $0$ và $C$ ở số $1$, điểm $D$ ở số $d$ thỏa mãn $d/(1 - d) = -3$, nên $d = 3/2$. Vậy $C$ nằm giữa $B$ và $D$, và $\lvert CD \rvert = \tfrac12 \lvert BC \rvert$.
3. Điểm $P$ nằm ngoài đường thẳng chứa cạnh $BC$, và nó khác $A$. Nó cũng nằm ngoài $AB$ và $CA$: đường trung tuyến chỉ cắt mỗi đường thẳng này tại $A$. Chân của đường trung tuyến là trung điểm $D$, nên @eq:cev-area-ratio cho $[PAB]/[PCA] = \overline{BD}/\overline{DC} = 1$.
:::

::: answer chk:cev-ceva
1. $F$ là trung điểm của $AB$. Tích là $1 \cdot 1 \cdot \overline{AF}/\overline{FB}$, và nó phải bằng $1$.
2. $(-2)(-2)\,\overline{AF}/\overline{FB} = 1$ cho $\overline{AF}/\overline{FB} = \tfrac14$. Tỉ số này dương, nên $F$ nằm bên trong cạnh $AB$, với $\lvert AF \rvert = \tfrac15 \lvert AB \rvert$.
3. Nếu cả ba chân nằm ngoài các cạnh thì cả ba tỉ số đều âm, và tích của chúng âm. Nhưng theo @thm:cev-ceva, tích bằng $1$.
:::

::: answer chk:cev-menelaus
1. Không có điểm nào. Tích của hai tỉ số đầu là $1 \cdot 1 = 1$, nên $DE \parallel AB$ theo (b) của @thm:cev-menelaus.
2. $2 \cdot 3 \cdot \overline{AF}/\overline{FB} = -1$ cho $\overline{AF}/\overline{FB} = -\tfrac16$. Điểm $F$ nằm ngoài đoạn thẳng $AB$, và $\lvert AF \rvert < \lvert FB \rvert$, nên $A$ nằm giữa $F$ và $B$, với $\lvert FA \rvert = \tfrac15 \lvert AB \rvert$. Phần (b) cho thấy $DE$ không song song với $AB$, vì $2 \cdot 3 \ne 1$.
3. Không. Ba điểm nằm bên trong các cạnh cho ba tỉ số dương, và tích của chúng không thể bằng $-1$.
:::

::: answer chk:cev-uses
1. $\overline{BD}/\overline{DC} = c/b = 4/5$ theo @thm:smr-angle-bisector.
2. Một chân. Chân $D$ của đường cao kẻ từ $A$ nằm bên trong $BC$, còn các chân $E$ và $F$ nằm ngoài các cạnh của chúng (@prop:cev-centres (c)). Có một chân nằm bên trong là phù hợp với @ex:cev-positions.
3. Nếu góc tại $C$ vuông thì đường cao kẻ từ $A$ là đường thẳng $AC$, và chân của nó là đỉnh $C$. Chân đường cao kẻ từ $B$ cũng là $C$. Khi đó $\overline{BD}/\overline{DC}$ có mẫu bằng $0$, và $AD$ không phải là một đường cevian.
:::

::: answer chk:cev-lines
1. Điểm $D$ nằm trên $BC$ và trên đường thẳng thứ tư. Nếu $D = B$ thì $B$ nằm trên các đường thẳng $AB$, $BC$ và đường thẳng thứ tư, nên có ba trong bốn đường thẳng cùng đi qua một điểm. Theo cùng cách đó, $D \ne C$.
2. $CA \parallel C'A'$. Đây là (c) của @thm:cev-desargues sau khi hoán vị vòng quanh các chữ cái hai lần.
3. Đoạn đầu tiên. Hai đường thẳng $OA$ và $OB$ trùng nhau, nên hai tam giác không phối cảnh từ $O$, và $OAB$ không phải là một tam giác. Ngoài ra $AB = A'B'$, nên cặp $AB$, $A'B'$ không cắt nhau tại một điểm.
:::

::: answer chk:cev-olympiad
1. Với $r = \tfrac12$, điểm $M$ là đỉnh $G$ của tam giác $GCE$, mà định lý cần các điểm không phải là đỉnh.
2. Bước đầu tiên. Trong một tam giác nhọn, chân đường cao $D$ nằm giữa $B$ và $C$. Vậy $H$ nằm bên trong tam giác, các chân $E$ và $F$ nằm bên trong các cạnh, và mọi tỉ số đều dương.
:::

## Lời giải các bài tập

::: solution exr:cev-coordinates
$[ABC] = \tfrac12 (4 \cdot 3 - 0 \cdot 1) = 6$ và $[ACB] = -6$. Với $B - P = (2, -1)$ và $C - P = (-1, 2)$, ta được $[PBC] = \tfrac12 (4 - 1) = \tfrac32$. Theo cùng cách đó, $[PCA] = \tfrac12 \big((-1)(-1) - 2(-2)\big) = \tfrac52$ và $[PAB] = \tfrac12 \big((-2)(-1) - (-1) \cdot 2\big) = 2$. Tổng là $\tfrac32 + \tfrac52 + 2 = 6 = [ABC]$, đúng như (d).

Điểm $P$ nằm ngoài ba đường thẳng chứa cạnh $y = 0$, $y = 3x$ và $x + y = 4$. Theo @eq:cev-area-ratio, $\overline{BD}/\overline{DC} = [PAB]/[PCA] = 4/5$. Vậy $D - B = \tfrac45 (C - D)$, và $D = \tfrac19 (5B + 4C) = (\tfrac83, \tfrac43)$. Kiểm tra lại: $D = \tfrac43 P$ nằm trên đường thẳng $AP$, và $\tfrac83 + \tfrac43 = 4$.
:::

::: solution exr:cev-third-point
Các đường cevian cắt nhau tại một điểm hoặc song song với nhau khi và chỉ khi $2 \cdot \tfrac13 \cdot \overline{AF}/\overline{FB} = 1$, nên $\overline{AF}/\overline{FB} = \tfrac32$ (@thm:cev-ceva). Cả ba tỉ số đều dương, nên $D$, $E$, $F$ nằm bên trong các cạnh, và theo nhận xét sau @ex:cev-positions, các đường cevian cắt nhau tại một điểm nằm bên trong tam giác. Điểm $F$ thỏa mãn $\lvert AF \rvert = \tfrac35 \lvert AB \rvert$.

Các điểm $D$, $E$, $F'$ thẳng hàng khi và chỉ khi tích bằng $-1$ (@thm:cev-menelaus), nên $\overline{AF'}/\overline{F'B} = -\tfrac32$. Với $A$ ở số $0$ và $B$ ở số $1$ trên một cái thước, $f/(1 - f) = -\tfrac32$ cho $f = 3$. Vậy $B$ nằm giữa $A$ và $F'$, và $\lvert BF' \rvert = 2 \lvert AB \rvert$.
:::

::: solution exr:cev-menelaus-numbers
Ở đây $\overline{AF}/\overline{FB} = 1$ và $\overline{CE}/\overline{EA} = \tfrac12$. Đường thẳng $EF$ không song song với $BC$, theo (b) của @thm:cev-menelaus sau khi hoán vị vòng quanh các chữ cái, vì $\tfrac12 \cdot 1 \ne 1$. Vậy nó cắt $BC$ tại một điểm $D$. Nếu $D = B$ thì đường thẳng này là $FB = AB$, và $E$ nằm trên cả $AB$ và $CA$, nên $E = A$. Điều này sai, và theo cùng cách đó $D \ne C$. Theo @thm:cev-menelaus, $\overline{BD}/\overline{DC} \cdot \tfrac12 \cdot 1 = -1$, nên $\overline{BD}/\overline{DC} = -2$. Với $B$ ở số $0$ và $C$ ở số $1$, $d/(1 - d) = -2$ cho $d = 2$. Vậy $C$ là trung điểm của $BD$.
:::

::: solution exr:cev-parallel-side
Theo (b) của @thm:cev-menelaus, sau khi hoán vị vòng quanh các chữ cái một lần, $EF \parallel BC$ cho $\overline{CE}/\overline{EA} \cdot \overline{AF}/\overline{FB} = 1$. Ngoài ra $\overline{BD}/\overline{DC} = 1$. Vậy tích trong định lý Ceva bằng $1$, và theo @thm:cev-ceva, các đường thẳng $AD$, $BE$, $CF$ cắt nhau tại một điểm hoặc song song với nhau.

Đặt $q = \overline{CE}/\overline{EA}$. Nếu các đường thẳng song song thì @eq:cev-parallel với $-k = 1$ cho $q = (1 - k)/k = -2$. Ngược lại, nếu $q = -2$ thì $BE$ không thể cắt $AD$, vì nếu cắt thì @ex:cev-median cho $\overline{AP}/\overline{PD} = -1$. Vậy các đường thẳng song song khi và chỉ khi $q = -2$. Khi đó $\overline{AF}/\overline{FB} = -\tfrac12$, và $A$ là trung điểm của $CE$ và của $BF$.
:::

::: solution exr:cev-masses
Các điểm $D$ và $E$ nằm bên trong các cạnh, với $\overline{BD}/\overline{DC} = 2$ và $\overline{CE}/\overline{EA} = 3$. Theo @lem:ctr-cevians-cross, hai đoạn thẳng cắt nhau tại một điểm $P$ nằm bên trong tam giác.

*Bằng diện tích.* Đặt $u = [PAB]$, $v = [PBC]$, $w = [PCA]$. Theo @eq:cev-area-ratio với các đường cevian đi qua $A$ và qua $B$, $u/w = 2$ và $v/u = 3$. Vậy $u : v : w = 2 : 6 : 1$, và $u + v + w = [ABC]$ theo (d) của @lem:cev-signed-rules. Như trong @ex:cev-two-cevians, $\overline{DA}/\overline{DP} = [ABC]/[PBC] = 9/6 = \tfrac32$. Trên một cái thước với $D$ ở số $0$ và $P$ ở số $p$, điểm $A$ ở số $\tfrac32 p$. Vậy $\overline{AP} = -\tfrac12 p$ và $\overline{PD} = -p$, và $\lvert AP \rvert / \lvert PD \rvert = \tfrac12$. Theo cùng cách đó, $\overline{EB}/\overline{EP} = [ABC]/[PCA] = 9$, và $\lvert BP \rvert / \lvert PE \rvert = 8$.

*Bằng định lý Menelaus.* Đường thẳng $BPE$ cắt các đường thẳng chứa cạnh $AD$, $DC$, $CA$ của tam giác $ADC$ tại $P$, $B$, $E$, không điểm nào là đỉnh. Trên một cái thước của $BC$ với $B$ ở số $0$, $D$ ở số $2$ và $C$ ở số $3$, $\overline{DB}/\overline{BC} = -\tfrac23$. Vậy
$$ \frac{\overline{AP}}{\overline{PD}} \cdot \left(-\frac23\right) \cdot 3 = -1 , \qquad \frac{\overline{AP}}{\overline{PD}} = \frac12 . $$
Đường thẳng $APD$ cắt các đường thẳng chứa cạnh của tam giác $BEC$ tại $P$, $A$, $D$. Ở đây $\overline{EA}/\overline{AC} = -\tfrac14$ và $\overline{CD}/\overline{DB} = \tfrac12$, nên $\overline{BP}/\overline{PE} \cdot (-\tfrac14) \cdot \tfrac12 = -1$, và $\overline{BP}/\overline{PE} = 8$.

Các số $v = 6$, $w = 1$, $u = 2$ là các *khối lượng* đặt tại $A$, $B$, $C$: tỉ số $\lvert AP \rvert / \lvert PD \rvert$ là $(w + u)/v$, và $\lvert BP \rvert / \lvert PE \rvert$ là $(u + v)/w$. Chương 9 biến các khối lượng này thành tọa độ.
:::

::: solution exr:cev-van-aubel
Điểm $P$ nằm bên trong tam giác, nên nó nằm ngoài các đường thẳng chứa cạnh, và ba chân nằm bên trong các cạnh. Đặt $u = [PAB]$, $v = [PBC]$, $w = [PCA]$; chúng cùng dấu với $[ABC]$, và $u + v + w = [ABC]$. Theo @eq:cev-area-ratio, sau khi hoán vị vòng quanh các chữ cái, $\overline{AF}/\overline{FB} = w/v$ và $\overline{CE}/\overline{EA} = v/u$, nên $\overline{AE}/\overline{EC} = u/v$. Như trong @ex:cev-two-cevians, $\overline{DA}/\overline{DP} = [ABC]/[PBC] = (u + v + w)/v$. Nếu $\overline{DA} = \lambda\,\overline{DP}$ thì $\overline{AP} = (1 - \lambda)\overline{DP}$ và $\overline{PD} = -\overline{DP}$, nên $\overline{AP}/\overline{PD} = \lambda - 1 = (u + w)/v$. Số này bằng $w/v + u/v$. Mọi tỉ số đều dương, nên chúng bằng thương của các độ dài thông thường.
:::

::: solution exr:cev-isotomic
Lấy một cái thước trên $BC$ với $B$, $C$, $D$ ở các số $b$, $c$, $d$. Ảnh đối xứng của $D$ qua trung điểm ở số $b + c - d$. Vậy $\overline{BD'} = c - d = \overline{DC}$ và $\overline{D'C} = d - b = \overline{BD}$, và
$$ \frac{\overline{BD'}}{\overline{D'C}} = \frac{\overline{DC}}{\overline{BD}} . $$
Ngoài ra $D' \ne B$ và $D' \ne C$, vì $D \ne C$ và $D \ne B$. Với $E'$ và $F'$ cũng vậy. Vậy tích của ba tỉ số mới là nghịch đảo của tích cũ, mà tích cũ bằng $1$ theo @thm:cev-ceva. Theo chiều đảo của định lý, $AD'$, $BE'$, $CF'$ cắt nhau tại một điểm hoặc song song với nhau. Khi $D$, $E$, $F$ là các tiếp điểm của đường tròn nội tiếp, điểm chung của các đường thẳng mới là *điểm Nagel* (Chương 5).
:::

::: solution exr:cev-ceva-from-menelaus
Giả sử $AD$, $BE$, $CF$ cùng đi qua $P$. Tam giác $ABD$ có các đường thẳng chứa cạnh là $BD = BC$, $DA$ và $AB$. Đường thẳng $CF$ cắt chúng tại $C$, $P$, $F$. Không điểm nào trong số đó là đỉnh: $C \ne B, D$; $P \ne A, D$, vì $P$ nằm ngoài $AB$ và $BC$; và $F \ne A, B$. Theo @thm:cev-menelaus,
$$ \frac{\overline{BC}}{\overline{CD}} \cdot \frac{\overline{DP}}{\overline{PA}} \cdot \frac{\overline{AF}}{\overline{FB}} = -1 . $$
Trong tam giác $ADC$, đường thẳng $BE$ cắt các đường thẳng chứa cạnh $DC$, $CA$, $AD$ tại $B$, $E$, $P$, nên
$$ \frac{\overline{DB}}{\overline{BC}} \cdot \frac{\overline{CE}}{\overline{EA}} \cdot \frac{\overline{AP}}{\overline{PD}} = -1 . $$
Nhân hai đẳng thức với nhau. Thừa số $\overline{BC}$ được rút gọn, và $\overline{DB}/\overline{CD} = \overline{BD}/\overline{DC}$. Ngoài ra $\frac{\overline{DP}}{\overline{PA}} \cdot \frac{\overline{AP}}{\overline{PD}} = (-1)(-1) = 1$. Vậy tích trong định lý Ceva bằng $1$.
:::

::: solution exr:cev-menelaus-parallels
Cho $D$, $E$, $F$ là các điểm của các đường thẳng chứa cạnh $BC$, $CA$, $AB$, cùng nằm trên một đường thẳng $\ell$, không điểm nào là đỉnh. Hai đường thẳng $BC$ và $CA$ chỉ cắt nhau tại $C$, nên $D \ne E$, và $\ell$ là đường thẳng $DE$. Đường thẳng $\ell$ không trùng với $AB$, vì $D$ nằm trên $BC$ và $D \ne B$. Vậy $\ell$ chỉ cắt $AB$ tại $F$, và $\ell$ không song song với $AB$. Gọi $g$ là đường thẳng đi qua $C$ và song song với $AB$. Nếu $\ell$ song song hoặc trùng với $g$ thì $\ell$ song song với $AB$, trái với điều vừa nêu. Vậy $\ell$ cắt $g$ tại một điểm $G$. Ngoài ra $G \ne C$: đường thẳng $\ell$ không trùng với $BC$, vì $E$ không nằm trên $BC$, nên nó chỉ cắt $BC$ tại $D \ne C$.

Gọi $\lambda$ là số sao cho $B - D = \lambda(C - D)$, và đặt $F_1 = D + \lambda(G - D)$. Điểm $F_1$ nằm trên $\ell$, vì $D$ và $G$ nằm trên $\ell$. Ngoài ra $F_1 - B = \lambda(G - C)$, và $G - C$ là một bội của $B - A$, vì $g \parallel AB$ (@prop:dan-laws (iii) và @lem:dan-direction (a)). Vậy $F_1$ nằm trên $AB$. Do đó $F_1 = F$, và $F - B = \lambda(G - C)$. Theo cùng cách đó, với $A - E = \mu(C - E)$, điểm $E + \mu(G - E)$ là $F$, và $F - A = \mu(G - C)$. Ở đây $\lambda \ne 0$ và $\mu \ne 0$, vì $D \ne B$ và $E \ne A$.

Bây giờ ta đọc ra các độ dài đại số. Viết $G - C = s w$ với $w$ là một vectơ đơn vị của $AB$ và $s \ne 0$. Khi đó $\overline{AF} = \mu s$ và $\overline{FB} = -\lambda s$. Ngoài ra $\overline{DB} = \lambda\,\overline{DC}$ và $\overline{EA} = \mu\,\overline{EC}$. Vậy
$$ \frac{\overline{BD}}{\overline{DC}} \cdot \frac{\overline{CE}}{\overline{EA}} \cdot \frac{\overline{AF}}{\overline{FB}} = (-\lambda) \cdot \left(-\frac1\mu\right) \cdot \left(-\frac{\mu}{\lambda}\right) = -1 . $$
:::

::: solution exr:cev-outer-bisectors
(a) Đặt $u = (B - A)/c$ và $v = (C - A)/b$. Đây là các vectơ đơn vị, và $u \ne \pm v$, vì $A$, $B$, $C$ không thẳng hàng. Các điểm $A$, $A + u$, $A + u + v$, $A + v$ tạo thành một hình thoi, và đường chéo kẻ từ $A$ của hình thoi này chia đôi góc tại $A$, nên đường phân giác trong có phương của $u + v$. Vì $(u + v) \cdot (u - v) = \lvert u \rvert^2 - \lvert v \rvert^2 = 0$, đường phân giác ngoài $\ell$ có phương của $u - v$.

Hãy dùng biểu thức ngoặc của Mục 4.1, với $X = A$ và $Y = A + u - v$ nằm trên $\ell$. Khi đó $2[XYB] = [u - v, cu] = c[u, v]$ và $2[XYC] = [u - v, bv] = b[u, v]$, và $[u, v] \ne 0$. Đường thẳng $\ell$ song song với $BC$ khi và chỉ khi $[u - v, C - B] = 0$. Ở đây $C - B = bv - cu$, và $[u - v, bv - cu] = (b - c)[u, v] \ne 0$. Vậy $\ell$ cắt $BC$ tại đúng một điểm $D$, và $D \ne C$ vì $[XYC] \ne 0$. Theo (a) của @lem:cev-area-ratio, $\overline{DB}/\overline{DC} = c/b$, nên $\overline{BD}/\overline{DC} = -c/b$.

(b) Các chân $D$, $E$, $F$ của ba đường phân giác ngoài cho $(-c/b)(-a/c)(-b/a) = -1$. Không chân nào là đỉnh, nên chúng thẳng hàng theo @thm:cev-menelaus.

(c) Các đường phân giác trong tại $B$ và $C$ cắt $CA$ và $AB$ tại $E_1$ và $F_1$, với $\overline{CE_1}/\overline{E_1A} = a/c$ và $\overline{AF_1}/\overline{F_1B} = b/a$ (@thm:smr-angle-bisector). Tích của chúng với $-c/b$ bằng $-1$, nên $D$, $E_1$, $F_1$ thẳng hàng. Ở đây chỉ cần $b \ne c$.
:::

::: solution exr:cev-cevian-triangle
Từ $\overline{BD}/\overline{DC} = x$ ta được $D - B = x(C - D)$, nên $D = \frac{1}{1 + x} B + \frac{x}{1 + x} C$. Theo cùng cách đó, $E = \frac{1}{1 + y} C + \frac{y}{1 + y} A$ và $F = \frac{1}{1 + z} A + \frac{z}{1 + z} B$. Theo (b) và (e) của @lem:cev-signed-rules, $[DEF]$ tuyến tính theo từng điểm trong ba điểm. Hãy khai triển nó theo cách này. Ta được tám số hạng $[XYZ]$ với $X \in \{B, C\}$, $Y \in \{C, A\}$ và $Z \in \{A, B\}$. Theo (a), số hạng nào có hai điểm trùng nhau thì bằng $0$. Chỉ còn lại $[BCA]$ và $[CAB]$, và cả hai đều bằng $[ABC]$. Các hệ số của chúng là $\frac{1}{(1 + x)(1 + y)(1 + z)}$ và $\frac{xyz}{(1 + x)(1 + y)(1 + z)}$. Công thức được chứng minh.

Với $x = y = z$, tỉ số là $\frac{1 + x^3}{(1 + x)^3} = \frac{1 - x + x^2}{(1 + x)^2}$. Nó bằng $\tfrac13$ khi $2x^2 - 5x + 2 = 0$, tức là với $x = 2$ và với $x = \tfrac12$. Nó bằng $\tfrac14$ khi $3(x - 1)^2 = 0$, tức là chỉ với $x = 1$, ứng với tam giác tạo bởi ba trung điểm. Với mọi $x$ khác, tỉ số lớn hơn $\tfrac14$.

Phép tính này không dùng đến việc các điểm nằm bên trong các cạnh. Với các điểm nằm trên các đường thẳng chứa cạnh và không phải là đỉnh, phép tính cho $[DEF] = 0$ khi và chỉ khi $xyz = -1$. Ta lại được định lý Menelaus.
:::

::: solution exr:cev-tangents
Gọi $O$ là tâm và $R$ là bán kính của đường tròn ngoại tiếp, và đặt $A - O = R e$ với $\lvert e \rvert = 1$. Tiếp tuyến $t$ tại $A$ vuông góc với $OA$ (@thm:cir-tangent-radius), nên nó là tập hợp các điểm $Q$ thỏa mãn $(Q - O) \cdot e = R$. Đặt $f(Q) = R - (Q - O) \cdot e$. Hàm số này bằng $0$ khi và chỉ khi $Q$ nằm trên $t$, và dọc theo một đường thẳng, nó là một đa thức bậc không quá $1$ theo số trên cái thước.

Với một điểm $Q$ của đường tròn, $\lvert AQ \rvert^2 = \lvert Q - O \rvert^2 - 2R(Q - O) \cdot e + R^2 = 2R f(Q)$. Vậy $f(B) = c^2/(2R)$ và $f(C) = b^2/(2R)$. Hai giá trị này khác nhau, nên $f$ không phải là hằng số trên $BC$, và $BC$ không song song với $t$. Vậy $t$ cắt $BC$ tại một điểm $X$, với $f(X) = 0$. Trên một cái thước của $BC$, $f$ có dạng $\alpha s + \beta$ với $\alpha \ne 0$, và do đó
$$ \frac{\overline{XB}}{\overline{XC}} = \frac{f(B)}{f(C)} = \frac{c^2}{b^2} , \qquad \frac{\overline{BX}}{\overline{XC}} = -\frac{c^2}{b^2} . $$
Điểm $X$ khác $B$ và $C$, vì $f(B)$ và $f(C)$ khác $0$. Nếu không có hai cạnh nào bằng nhau thì ba điểm cho tích $(-c^2/b^2)(-a^2/c^2)(-b^2/a^2) = -1$, nên chúng thẳng hàng theo @thm:cev-menelaus.
:::

::: solution exr:cev-quad-menelaus
Gọi $\ell$ là đường thẳng đã cho. Các đỉnh không nằm trên $\ell$: nếu $A$ nằm trên $\ell$ thì $\ell$ cắt $AB$ tại $A$, và $P = A$. Vậy $\ell \ne AC$, và $\ell$ cắt $AC$ tại một điểm $T$ hoặc song song với $AC$.

Nếu $\ell$ cắt $AC$ tại $T$ thì $T \ne A, C$. Theo @thm:cev-menelaus trong các tam giác $ABC$ và $ACD$,
$$ \frac{\overline{AP}}{\overline{PB}} \cdot \frac{\overline{BQ}}{\overline{QC}} \cdot \frac{\overline{CT}}{\overline{TA}} = -1 , \qquad \frac{\overline{CR}}{\overline{RD}} \cdot \frac{\overline{DS}}{\overline{SA}} \cdot \frac{\overline{AT}}{\overline{TC}} = -1 . $$
Nhân hai đẳng thức với nhau; các thừa số chứa $T$ cho $1$. Nếu $\ell \parallel AC$ thì (b) của @thm:cev-menelaus trong hai tam giác đó cho $\frac{\overline{AP}}{\overline{PB}} \cdot \frac{\overline{BQ}}{\overline{QC}} = 1$ và $\frac{\overline{CR}}{\overline{RD}} \cdot \frac{\overline{DS}}{\overline{SA}} = 1$. Trong cả hai trường hợp, tích bằng $1$.
:::

::: hint exr:cev-routh
Đặt $P = AD \cap BE$. Từ @eq:cev-area-ratio, $[PBC] : [PCA] : [PAB] = xy : 1 : x$. Hãy dùng phương pháp của @exr:cev-van-aubel để chứng minh rằng $P = (xyA + B + xC)/(xy + x + 1)$. Hoán vị vòng quanh các chữ cái để được hai đỉnh còn lại của tam giác tạo bởi ba đường cevian, và khai triển diện tích như trong @exr:cev-cevian-triangle. Định thức của các hệ số bằng $(xyz - 1)^2$. Với $x = y = z = 2$, tỉ số là $49/343 = 1/7$.
:::

::: hint exr:cev-imo1961
Đặt $\alpha = [PBC]$, $\beta = [PCA]$, $\gamma = [PAB]$. Như trong @exr:cev-van-aubel, $\lvert AP \rvert / \lvert PD \rvert = (\beta + \gamma)/\alpha = [ABC]/\alpha - 1$, và với $B$ và $C$ cũng vậy. Các thương $\alpha/[ABC]$, $\beta/[ABC]$, $\gamma/[ABC]$ đều dương và có tổng bằng $1$. Vậy thương nhỏ nhất không lớn hơn $\tfrac13$ và thương lớn nhất không nhỏ hơn $\tfrac13$.
:::

::: hint exr:cev-desargues-converse
Gọi $X$, $Y$, $Z$ là giao điểm của các cặp đường thẳng chứa cạnh; ba điểm này nằm trên một đường thẳng. Hai tam giác $ZBB'$ và $YCC'$ phối cảnh từ $X$: các đường thẳng $YZ$, $BC$, $B'C'$ đi qua $X$. Hãy dùng giả thiết về các đỉnh để kiểm tra từng điều kiện của @def:cev-perspective. Nếu $BB'$ cắt $CC'$ tại $O$ thì (a) của @thm:cev-desargues cho thấy $O$, $A'$, $A$ cùng nằm trên một đường thẳng, vì $B'Z \cap C'Y = A'$ và $ZB \cap YC = A$. Nếu $BB' \parallel CC'$ thì (b) cho $AA' \parallel BB'$.
:::
