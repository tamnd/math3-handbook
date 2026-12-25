---
title: Môđun phải và song môđun
source: content/A6-modules/01-modules-over-rings/03-lmod-right.md
source_hash: "4f0630f7"
translator: agent
reviewed_by: ""
---

Các ma trận $M_n(k)$ tác động lên các cột từ bên trái. Chúng tác động lên các hàng từ bên phải (@fig:lmod-rows-columns): một hàng $u$ nhân với một ma trận $A$ là hàng $uA$, và $u(AB) = (uA)B$. Mục này đặt tên cho loại môđun thứ hai và cho các đối tượng mang cả hai loại tác động.

::: figure fig:lmod-rows-columns {fig=a6-lmod-rows-columns width=0.9}
Một ma trận $A$, hai tác động. Bên trái: $A$ tác động lên một cột $v$ từ bên trái, và các thành phần của $Av$ là các hàng của $A$ nhân với $v$. Bên phải: $A$ tác động lên một hàng $u$ từ bên phải, và các thành phần của $uA$ là $u$ nhân với các cột của $A$. Tác động bởi $A$ rồi sau đó bởi $B$ cho $BAv$ trên các cột và $uAB$ trên các hàng.
:::

## Môđun phải và vành đối

::: definition def:lmod-right-module (Môđun phải)
Cho $R$ là một vành. Một **môđun phải** trên $R$ là một nhóm abel $M$ với một phép nhân $M \times R \to M$, viết là $(m, r) \mapsto mr$, sao cho $(m + n)r = mr + nr$, $m(r + s) = mr + ms$, $m(rs) = (mr)s$ và $m1 = m$ với mọi $r, s \in R$ và $m, n \in M$. Ta viết $M_R$ cho một $R$-môđun phải.
:::

::: lean def:lmod-right-module
:::

Các hàng $k^n$ tạo thành một $M_n(k)$-môđun phải, và vành $R$ là một môđun phải trên chính nó với phép nhân bên phải; các môđun con của nó là các iđêan phải của nó. Trong vành ma trận, các iđêan phải được tạo từ các hàng theo cách mà các iđêan trái của @sec:lmod-left được tạo từ các cột. Tập các ma trận bằng không ngoài hàng $i$ là một iđêan phải của $M_n(k)$, và là một bản sao của các hàng $k^n$.

Một môđun phải là một môđun trái trên một vành khác. Vấn đề duy nhất là thứ tự của phép nhân, và ta khắc phục nó bằng cách đảo ngược phép nhân của $R$.

::: definition def:lmod-opposite-ring (Vành đối)
**Vành đối** $R^{\mathrm{op}}$ của một vành $R$ là nhóm abel $R$ với phép nhân $r * s = sr$.
:::

::: lean def:lmod-opposite-ring
:::

Phép nhân $*$ có tính kết hợp, phân phối đối với phép cộng, và nhận $1$ làm phần tử đơn vị, nên $R^{\mathrm{op}}$ là một vành. Nếu $R$ giao hoán, thì $R^{\mathrm{op}} = R$.

::: proposition prop:lmod-right-is-left (Môđun phải là môđun trái trên vành đối)
Cho $M$ là một $R$-môđun phải. Khi đó $M$ là một $R^{\mathrm{op}}$-môđun trái với $r \cdot m = mr$, và mọi $R^{\mathrm{op}}$-môđun trái đều xuất hiện theo cách này.
:::

::: proof
Chỉ có tiên đề 3 cần kiểm tra: $(r * s) \cdot m = m(sr) = (ms)r = r \cdot (s \cdot m)$. Các tiên đề còn lại giống nhau ở cả hai dạng. Chiều ngược lại đi theo các bước trên theo thứ tự ngược lại.
:::

::: lean prop:lmod-right-is-left
:::

Vậy mỗi định lý về môđun trái có một định lý song sinh cho môđun phải, và ta chỉ chứng minh một trong hai. Với một số vành, vành đối không có gì mới.

::: example ex:lmod-opposites (Các vành đối)
1. Với một đại số nhóm, $g \mapsto g^{-1}$ mở rộng thành một đẳng cấu $k[G] \to k[G]^{\mathrm{op}}$, vì $(gh)^{-1} = h^{-1}g^{-1}$.
2. Với các ma trận tam giác trên $T_2(k)$, ánh xạ $A \mapsto JA^{\mathsf{T}}J$ với $J = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ là một đẳng cấu $T_2(k) \to T_2(k)^{\mathrm{op}}$. Nó lấy đối xứng một ma trận qua đường chéo phụ của nó (@fig:lmod-opposite).
3. Với $M_n(k)$, phép chuyển vị là một đẳng cấu $M_n(k) \to M_n(k)^{\mathrm{op}}$ (@exr:lmod-transpose-op). Qua đẳng cấu này, một hàng $u$ với tác động phải $uA$ trở thành cột $u^{\mathsf{T}}$ với tác động trái $A^{\mathsf{T}}u^{\mathsf{T}}$ (@fig:lmod-rows-columns).
:::

::: figure fig:lmod-opposite {fig=a6-lmod-opposite width=0.9}
Vành $T_2(k)$ và vành đối của nó. Bên trái: phép nhân của $T_2(k)$ trên cơ sở $e_{11}$, $e_{12}$, $e_{22}$ của nó, dưới dạng một bảng với thừa số ở hàng đứng trước. Bên phải: bảng của $T_2(k)^{\mathrm{op}}$, là chuyển vị của bảng thứ nhất. Lấy đối xứng mỗi ma trận qua đường chéo phụ sẽ đổi chỗ $e_{11}$ và $e_{22}$ và giữ nguyên $e_{12}$, và phép này biến bảng thứ nhất thành bảng thứ hai.
:::

Phép liên hợp $q \mapsto \bar q$ làm điều tương tự cho các quaternion (@exr:lmod-quaternion-op). Có những vành không đẳng cấu với vành đối của chúng, và với một vành như vậy, các môđun trái và các môđun phải có thể hành xử theo những cách khác nhau.

## Song môđun

Một nhóm thường mang một tác động trái của một vành và một tác động phải của một vành khác, và hai tác động này không làm xáo trộn nhau.

::: definition def:lmod-bimodule (Song môđun)
Cho $R$ và $S$ là các vành. Một **song môđun** trên $R$ và $S$, hay một $(R, S)$-song môđun, là một nhóm abel $M$ vừa là một $R$-môđun trái vừa là một $S$-môđun phải, với $(rm)s = r(ms)$ với mọi $r \in R$, $m \in M$ và $s \in S$. Ta viết ${}_R M_S$.
:::

::: lean def:lmod-bimodule
:::

::: example ex:lmod-bimodules (Song môđun)
1. Mọi vành $R$ là một $(R, R)$-song môđun, với phép nhân ở cả hai phía. Luật kết hợp chính là điều kiện $(rm)s = r(ms)$. Các song môđun con của nó là các [[ideal|iđêan]] hai phía của nó.
2. Các ma trận $m \times n$ trên $k$ tạo thành một $(M_m(k), M_n(k))$-song môđun, với $A X B$ là các tích ma trận.
3. Nếu $R \subseteq S$ là một vành con, thì $S$ là một $(S, R)$-song môđun và là một $(R, S)$-song môđun. Chẳng hạn $\mathbb{H}$ là một $(\mathbb{H}, \mathbb{C})$-song môđun, với $\mathbb{C} = \mathbb{R} + \mathbb{R}i$ tác động bên phải. Vành con $\mathbb{C}$ không là một $(\mathbb{H}, \mathbb{C})$-song môđun, vì $j \cdot 1 = j$ không nằm trong $\mathbb{C}$.
:::

Ví dụ cuối cho thấy một công dụng của song môđun. $\mathbb{H}$-môđun trái $\mathbb{H}$ là một không gian vectơ trên $\mathbb{C}$ thông qua tác động phải, với cơ sở $1$ và $j$, vì mọi quaternion đều có dạng $z + ju$ với $z, u \in \mathbb{C}$. Quaternion $z + wj$ của @sec:lmod-left bằng $z + j\bar w$, vì $jz = \bar z j$ cho $wj = j\bar w$. Phép nhân bên trái với một quaternion là $\mathbb{C}$-tuyến tính đối với tác động phải, nhờ điều kiện $(rm)s = r(ms)$, nên nó có một ma trận phức $2 \times 2$. Điều này cho ta các quaternion dưới dạng các ma trận phức $2 \times 2$, rất giống các ma trận của @sec:lmod-left (@exr:lmod-hamilton), và Chương 13 sẽ trở lại với chúng.

Tâm của một vành, $Z(R) = \{z : zr = rz \text{ với mọi } r \in R\}$ (A4, @def:rng-center), là một vành con giao hoán. Mọi $R$-môđun trái đều là một môđun trên $Z(R)$, và vì các phần tử của tâm giao hoán với mọi phần tử của $R$, ánh xạ $m \mapsto zm$ là một đồng cấu $R$-môđun trái với mỗi $z \in Z(R)$. Với $M_n(k)$, tâm là tập các ma trận vô hướng, và với $\mathbb{H}$, tâm là $\mathbb{R}$.

::: check chk:lmod-right
1. Chứng tỏ rằng tập các ma trận $2 \times 2$ có hàng thứ hai bằng $0$ là một iđêan phải của $M_2(k)$ nhưng không là iđêan trái.
2. Viết tích $i * j$ trong $\mathbb{H}^{\mathrm{op}}$.
3. Các ma trận $2 \times 3$ là một môđun trái trên vành ma trận nào với phép nhân ma trận, và là một môđun phải trên vành ma trận nào?
:::
