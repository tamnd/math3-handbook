---
title: "Đường thẳng và diện tích"
source: content/G24-olympiad-geometry/09-barycentric/02-bry-lines.md
source_hash: "10575483"
translator: agent
reviewed_by: ""
---

Trong Chương 4, định lý Ceva và định lý Menelaus cần hai chứng minh riêng, và phải xét thêm trường hợp các đường thẳng song song. Với tọa độ trọng tâm, cả hai trở thành cùng một phép tính. Công cụ là diện tích của một tam giác khi biết tọa độ các đỉnh.

## Công thức diện tích

Với ba bộ ba, ta dùng định thức, khai triển theo hàng thứ nhất:
$$ \begin{vmatrix} x_1 & y_1 & z_1 \\ x_2 & y_2 & z_2 \\ x_3 & y_3 & z_3 \end{vmatrix} = x_1 (y_2 z_3 - y_3 z_2) - y_1 (x_2 z_3 - x_3 z_2) + z_1 (x_2 y_3 - x_3 y_2) . $$
Định thức là tổng của sáu tích $\pm x_i y_j z_k$, mỗi tích ứng với một thứ tự $(i, j, k)$ của $(1, 2, 3)$. Dấu là cộng với các thứ tự $(1, 2, 3)$, $(2, 3, 1)$, $(3, 1, 2)$, và là trừ với ba thứ tự còn lại. Nếu hai hàng bằng nhau thì định thức bằng $0$, vì sáu tích triệt tiêu từng cặp.

::: proposition prop:bry-area-formula (Diện tích tính từ tọa độ) {lean="none: G24 không viết Lean; chứng minh khai triển các diện tích đại số"}
Cho các bộ ba chuẩn hóa $P_i = (x_i, y_i, z_i)$ với $i = 1, 2, 3$. Khi đó $[P_1 P_2 P_3]$ bằng định thức của ba hàng này nhân với $[ABC]$. Nếu các bộ ba không chuẩn hóa mà có tổng là $t_1$, $t_2$, $t_3$ thì ta chia định thức cho $t_1 t_2 t_3$. Trong cả hai trường hợp, $P_1$, $P_2$, $P_3$ thẳng hàng khi và chỉ khi định thức bằng $0$.
:::

::: proof
Với $Y$ và $Z$ cố định, hàm $P \mapsto [PYZ]$ là hàm afin, theo lập luận cho $[PBC]$ trong @sec:bry-areas. Theo @lem:cev-signed-rules (b), $[XYZ] = [YZX] = [ZXY]$, nên $[XYZ]$ cũng là hàm afin theo $Y$ và theo $Z$. Ta dùng @eq:bry-affine tại từng vị trí trong ba vị trí. Khi đó $[P_1 P_2 P_3]$ là tổng của $27$ số hạng $c_1 c_2 c_3 [V_1 V_2 V_3]$. Ở đây mỗi $V_i$ là một trong các điểm $A$, $B$, $C$, và $c_i$ là tọa độ của $P_i$ ứng với $V_i$.

Một số hạng có hai đỉnh trùng nhau bằng $0$ theo @lem:cev-signed-rules (a). Trong sáu số hạng còn lại, $[V_1 V_2 V_3] = \pm [ABC]$ theo @lem:cev-signed-rules (b), với dấu cộng cho $ABC$, $BCA$, $CAB$. Sáu số hạng này là sáu tích của định thức. Nếu tổng của hàng $i$ là $t_i$, ta đưa thừa số $1/t_i$ của hàng đó ra ngoài. Theo @lem:cev-signed-rules (a), diện tích bằng $0$ khi và chỉ khi ba điểm thẳng hàng.
:::

Ta có thể nhân một hàng với một số bất kỳ khác $0$, nên khi kiểm tra ba điểm thẳng hàng, ta không cần chuẩn hóa.

## Phương trình của đường thẳng

::: proposition prop:bry-line (Phương trình của đường thẳng) {lean="none: G24 không viết Lean; chứng minh dùng hàm afin và phương trình đường thẳng theo vectơ pháp tuyến của S23"}
(a) Cho $p$, $q$, $r$ là các số không đồng thời bằng nhau, tức là có ít nhất hai số khác nhau. Các điểm $(x : y : z)$ thỏa mãn $px + qy + rz = 0$ tạo thành một đường thẳng. Còn nếu $p = q = r \ne 0$ thì không có điểm nào thỏa mãn phương trình.

(b) Mỗi đường thẳng có một phương trình dạng này.

(c) Đường thẳng đi qua hai điểm khác nhau $P_1$ và $P_2$ có phương trình nhận được khi cho định thức với các hàng $(x, y, z)$, $P_1$, $P_2$ bằng $0$.
:::

::: proof
(a) Khi ta nhân bộ ba với một số khác $0$, phương trình vẫn đúng, nên ta lấy bộ ba chuẩn hóa. Khi đó hàm $f(P) = (p[PBC] + q[APC] + r[ABP])/[ABC]$ bằng $px + qy + rz$, theo @thm:bry-areas. Hàm này là tổng của các hàm afin, nên $f(P) = \mathbf{n} \cdot P + k$ với một vectơ $\mathbf{n}$ và một số $k$ nào đó. Ngoài ra, $f(A) = p$, $f(B) = q$, $f(C) = r$. Nếu $\mathbf{n} = \mathbf{0}$ thì $f$ là hàm hằng và $p = q = r$. Vậy $\mathbf{n} \ne \mathbf{0}$, và $\mathbf{n} \cdot P = -k$ là một đường thẳng theo @prop:line-normal-equation. Nếu $p = q = r$ thì $px + qy + rz = p(x + y + z) = p$.

(b) Theo @prop:line-normal-equation, đường thẳng có phương trình $g(P) = 0$, trong đó $g(P) = \mathbf{n} \cdot P - c$ với $\mathbf{n} \ne \mathbf{0}$. Đặt $p = g(A)$, $q = g(B)$, $r = g(C)$. Theo @eq:bry-affine, $g(P) = px + qy + rz$ với tọa độ chuẩn hóa của $P$. Nếu $p = q = r$ thì $g$ là hàm hằng, và điều này sai vì $\mathbf{n} \ne \mathbf{0}$.

(c) Theo @prop:bry-area-formula, định thức bằng $0$ khi và chỉ khi $P$, $P_1$, $P_2$ thẳng hàng, tức là khi và chỉ khi $P$ nằm trên đường thẳng $P_1 P_2$.
:::

Chẳng hạn, đường thẳng $BC$ có phương trình $x = 0$, và đường thẳng đi qua $A$ và $(0 : y_0 : z_0)$ có phương trình $z_0 y - y_0 z = 0$.

## Giao điểm và đường thẳng song song

Một vectơ dịch chuyển $\mathbf{d} = d_1 A + d_2 B + d_3 C$ với $d_1 + d_2 + d_3 = 0$ được gọi là *dọc theo* đường thẳng $f(P) = px + qy + rz = 0$ nếu $f$ không đổi theo hướng của $\mathbf{d}$. Với một điểm $P = (x, y, z)$ viết bằng tọa độ chuẩn hóa, điểm $P + \mathbf{d}$ có bộ ba chuẩn hóa $(x + d_1, y + d_2, z + d_3)$. Vậy $f(P + \mathbf{d}) - f(P) = p d_1 + q d_2 + r d_3$, và $\mathbf{d}$ dọc theo đường thẳng khi và chỉ khi giá trị này bằng $0$. Khi đó, nếu $\mathbf{d} \ne \mathbf{0}$ thì $\mathbf{d}$ là một vectơ chỉ phương của đường thẳng.

::: proposition prop:bry-parallel (Vị trí của hai đường thẳng) {lean="none: G24 không viết Lean; chứng minh là một phép tính với các định thức"}
Cho $p_1 x + q_1 y + r_1 z = 0$ và $p_2 x + q_2 y + r_2 z = 0$ là hai đường thẳng khác nhau, và đặt
$$ \mathbf{w} = (q_1 r_2 - q_2 r_1 ,\; r_1 p_2 - r_2 p_1 ,\; p_1 q_2 - p_2 q_1) . $$
(a) Tổng của $\mathbf{w}$ là định thức với các hàng $(1, 1, 1)$, $(p_1, q_1, r_1)$, $(p_2, q_2, r_2)$. Nếu tổng này khác $0$ thì hai đường thẳng cắt nhau tại điểm $(w_1 : w_2 : w_3)$, trong đó $\mathbf{w} = (w_1, w_2, w_3)$. Nếu tổng bằng $0$ thì hai đường thẳng song song.

(b) Cho đường thẳng thứ ba $p_3 x + q_3 y + r_3 z = 0$, khác cả hai đường thẳng đó. Đường thẳng thứ ba này đi qua giao điểm của hai đường thẳng, hoặc song song với chúng, khi và chỉ khi định thức với các hàng $(p_i, q_i, r_i)$, theo thứ tự $i = 3, 1, 2$, bằng $0$.
:::

::: proof
(a) Giá trị $p_1 w_1 + q_1 w_2 + r_1 w_3$ là định thức với các hàng $(p_1, q_1, r_1)$, $(p_1, q_1, r_1)$, $(p_2, q_2, r_2)$, nên nó bằng $0$. Tương tự, $\mathbf{w}$ thỏa mãn phương trình thứ hai. Tổng của $\mathbf{w}$ là khai triển của định thức theo hàng $(1, 1, 1)$.

Giả sử $\mathbf{w} = (0, 0, 0)$. Ta chỉ ra rằng khi đó hai bộ ba hệ số tỉ lệ với nhau. Bộ ba thứ hai có một số khác $0$, chẳng hạn $p_2$. Đặt $\lambda = p_1/p_2$; khi đó từ $p_1 q_2 = p_2 q_1$ ta được $q_1 = \lambda q_2$, và tương tự, $r_1 = \lambda r_2$. Vậy hai đường thẳng trùng nhau, trái giả thiết. Do đó $\mathbf{w} \ne \mathbf{0}$.

Nếu tổng khác $0$ thì $\mathbf{w}$ là một điểm nằm trên cả hai đường thẳng. Hai đường thẳng khác nhau có nhiều nhất một điểm chung, nên điểm này là giao điểm của chúng. Nếu tổng bằng $0$ thì $\mathbf{w}$ là một vectơ dịch chuyển dọc theo cả hai đường thẳng. Nếu hai đường thẳng cắt nhau tại $P$ thì cả hai chứa mọi điểm $P + t\mathbf{w}$, nên chúng trùng nhau, trái giả thiết. Vậy chúng song song.

(b) Khai triển theo hàng $(p_3, q_3, r_3)$, ta được $p_3 w_1 + q_3 w_2 + r_3 w_3$. Nếu tổng của $\mathbf{w}$ khác $0$ thì giá trị này bằng $0$ khi và chỉ khi điểm $\mathbf{w}$ nằm trên đường thẳng thứ ba. Nếu tổng của $\mathbf{w}$ bằng $0$ thì giá trị này bằng $0$ khi và chỉ khi vectơ dịch chuyển $\mathbf{w}$ dọc theo đường thẳng thứ ba, tức là khi và chỉ khi đường thẳng thứ ba song song với hai đường thẳng kia.
:::

::: example ex:bry-ceva-menelaus (Định lý Ceva và định lý Menelaus bằng định thức)
Cho $D = (0 : 1 : d)$, $E = (e : 0 : 1)$ và $F = (1 : f : 0)$ lần lượt là các điểm của các đường thẳng $BC$, $CA$, $AB$, không điểm nào là đỉnh. Áp dụng @eq:bry-foot cho từng cạnh, ta thấy các tỉ số đại số $\overline{BD}/\overline{DC}$, $\overline{CE}/\overline{EA}$, $\overline{AF}/\overline{FB}$ lần lượt là $d$, $e$, $f$. Mọi điểm nằm trên một đường thẳng chứa cạnh mà không phải là đỉnh đều có dạng này. Chứng minh định lý Ceva và định lý Menelaus.
:::

*Từ hình vẽ đến ý tưởng.* Mỗi định lý cho biết khi nào ba đường thẳng đồng quy, hoặc khi nào ba điểm thẳng hàng. Với tọa độ trọng tâm, ta trả lời mỗi câu hỏi bằng một định thức, và mỗi đỉnh ứng với một hàng có hai số $0$.

::: proof
Theo @prop:bry-line (c), đường thẳng $AD$ có phương trình $-dy + z = 0$, đường thẳng $BE$ có phương trình $x - ez = 0$, và đường thẳng $CF$ có phương trình $-fx + y = 0$. Hai đường thẳng $AD$ và $BE$ khác nhau, vì nếu chúng trùng nhau thì đường thẳng đó chứa $A$ và $B$, và khi đó $D = B$. Tương tự, $CF$ khác $AD$ và khác $BE$. Theo @prop:bry-parallel (b), ba đường thẳng cùng đi qua một điểm hoặc song song với nhau khi và chỉ khi
$$ \begin{vmatrix} 0 & -d & 1 \\ 1 & 0 & -e \\ -f & 1 & 0 \end{vmatrix} = 0 + d(0 - ef) + 1 \cdot (1 - 0) = 1 - def $$
bằng $0$. Đó là @thm:cev-ceva. Khi $def = 1$ và $ed + 1 + d \ne 0$, điểm chung là $(ed : 1 : d)$. Khi $def = 1$ và $ed + 1 + d = 0$, ba đường thẳng song song với nhau.

Với định lý Menelaus, định thức của các hàng $D$, $E$, $F$ là $0 \cdot (0 - f) - 1 \cdot (0 - 1) + d(ef - 0) = 1 + def$. Theo @prop:bry-area-formula, ba điểm thẳng hàng khi và chỉ khi $def = -1$. Đó là @thm:cev-menelaus (a).
:::

::: check chk:bry-lines
1. Tìm phương trình của đường thẳng đi qua trọng tâm $G$ và tâm đường tròn nội tiếp $I$ của một tam giác không đều.
2. Hai đường thẳng $x = y$ và $y = 2z$ cắt nhau tại điểm nào?
3. Tìm diện tích của tam giác có các đỉnh $(0, \tfrac12, \tfrac12)$, $(\tfrac12, 0, \tfrac12)$, $(\tfrac12, \tfrac12, 0)$.
:::
