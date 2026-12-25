---
title: Môđun trái trên một vành bất kỳ
source: content/A6-modules/01-modules-over-rings/02-lmod-left.md
source_hash: "d783ddfa"
translator: agent
reviewed_by: ""
---

Từ đây trở đi, một vành $R$ có $1$ nhưng không nhất thiết giao hoán, như trong A4, @def:rng-ring. Các ma trận $M_n(k)$, các quaternion $\mathbb{H}$ và các tự đồng cấu của một không gian vectơ là những vành mà ta nghĩ tới. Định nghĩa môđun cần một lựa chọn: các vô hướng tác động từ phía nào.

## Định nghĩa

::: definition def:lmod-left-module (Môđun trái)
Cho $R$ là một vành. Một **môđun trái** trên $R$, hay một $R$-môđun trái, là một nhóm abel $(M, +)$ với một phép nhân $R \times M \to M$, viết là $(r, m) \mapsto rm$, sao cho với mọi $r, s \in R$ và $m, n \in M$:

1. $r(m + n) = rm + rn$;
2. $(r + s)m = rm + sm$;
3. $(rs)m = r(sm)$;
4. $1m = m$.
:::

::: lean def:lmod-left-module
:::

Các tiên đề giống hệt từng chữ các tiên đề của A4, @def:modh-module. Điều mới là $rs$ và $sr$ có thể khác nhau, và tiên đề 3 cố định thứ tự: để tác động bởi $rs$, ta tác động trước bởi $s$ rồi sau đó bởi $r$. Các quy tắc dấu vẫn đúng với cùng chứng minh (A4, @prop:modh-signs). Ta viết ${}_R M$ khi cần gọi tên vành. Trừ khi nói khác đi, trong cuốn sách này “môđun” có nghĩa là môđun trái.

[[submodule|Môđun con]], [[quotient-module|môđun thương]] và [[module-homomorphism|đồng cấu]] được định nghĩa như trong A4, và @sec:lmod-carry-over kiểm tra những gì còn giữ được. Một vành $R$ là một môđun trái trên chính nó với phép nhân bên trái, và các môđun con của nó là các iđêan trái của nó, tức là các nhóm con $I$ với $rI \subseteq I$ với mọi $r \in R$.

## Ma trận tác động lên cột

::: example ex:lmod-columns (Các cột là một môđun trên các ma trận)
Cho $k$ là một trường và $R = M_n(k)$. Các cột $k^n$ tạo thành một $R$-môđun trái, với $Av$ là tích của một ma trận và một cột. Tiên đề 3 là luật kết hợp $(AB)v = A(Bv)$. Các môđun con chỉ là $0$ và $k^n$. Thật vậy, cho $N$ là một môđun con chứa một vectơ $v \neq 0$. Với mỗi $w \in k^n$ có một ma trận $A$ với $Av = w$: nếu $v_j \neq 0$, lấy ma trận có cột $j$ là $w/v_j$ và các cột còn lại bằng $0$. Vậy $w \in N$, và $N = k^n$.
:::

Cũng các cột đó là một môđun trên những vành nhỏ hơn. Trên vành $T_2(k)$ các ma trận tam giác trên cỡ $2 \times 2$, $k^2$ có các môđun con $0$, $\langle e_1 \rangle$ và $k^2$, vì $\begin{pmatrix} a & b \\ 0 & d \end{pmatrix} e_1 = ae_1$. Trên vành con các ma trận vô hướng $aI$, nó là không gian vectơ $k^2$, có vô hạn môđun con khi $k$ vô hạn. Vành càng nhỏ thì càng có nhiều môđun con.

Vành $M_n(k)$ cũng là một môđun trái trên chính nó. Các cột của nó được xử lý từng cột một: với $A, X \in M_n(k)$, cột $j$ của $AX$ bằng $A$ nhân với cột $j$ của $X$. Vậy $M_n(k)$ là tổng trực tiếp của $n$ môđun con $L_1, \dots, L_n$, trong đó $L_j$ là tập các ma trận bằng không ngoài cột $j$, và mỗi $L_j$ là một bản sao của $k^n$. Đây là các iđêan trái của $M_n(k)$, và chúng không là iđêan hai phía, vì phép nhân bên phải làm dịch chuyển một cột.

## Đại số nhóm

Một nhóm hữu hạn tác động lên các không gian vectơ bằng các ma trận, như các phép quay của một đa giác đều tác động lên mặt phẳng. Có một vành chứa mọi tác động như vậy.

::: definition def:lmod-group-algebra (Đại số nhóm)
Cho $G$ là một nhóm hữu hạn và $k$ là một trường. **Đại số nhóm** $k[G]$ là không gian vectơ trên $k$ với cơ sở $G$, nên các phần tử của nó là các tổng hình thức $\sum_{g \in G} a_g g$ với $a_g \in k$. Phép nhân của nó mở rộng phép nhân của $G$ nhờ các luật phân phối:
$$ \Bigl(\sum_{g} a_g g\Bigr)\Bigl(\sum_{h} b_h h\Bigr) = \sum_{g, h} a_g b_h \, gh . $$
:::

::: lean def:lmod-group-algebra
:::

Phần tử đơn vị của $G$ là phần tử $1$ của $k[G]$, và $k$ nằm trong $k[G]$ dưới dạng các bội của $1$. Luật kết hợp của $k[G]$ đến từ luật kết hợp của $G$, nên $k[G]$ là một vành có số chiều $|G|$ trên $k$. Nó giao hoán khi và chỉ khi $G$ là nhóm abel. Với nhóm cyclic $C_n = \langle g \rangle$, ánh xạ $k[x] \to k[C_n]$ với $x \mapsto g$ là toàn ánh, và hạt nhân của nó là $(x^n - 1)$, nên $k[C_n] \cong k[x]/(x^n - 1)$.

::: proposition prop:lmod-group-action (Môđun trên một đại số nhóm) {lean="none: thư viện này chỉ có chiều từ một biểu diễn đến một môđun"}
Cho $G$ là một nhóm hữu hạn và $k$ là một trường. Một $k[G]$-môđun trái cũng chính là một không gian vectơ $V$ trên $k$ cùng một đồng cấu nhóm $\rho: G \to \mathrm{GL}(V)$. Hai cấu trúc liên hệ với nhau bởi $gv = \rho(g)v$ và $\bigl(\sum a_g g\bigr)v = \sum a_g \rho(g)v$.
:::

::: proof
Cho $V$ là một $k[G]$-môđun. Nó là một không gian vectơ trên $k \subseteq k[G]$, và mỗi $g$ tác động bởi một ánh xạ tuyến tính $\rho(g)$, vì $g(av + w) = a(gv) + gw$ theo tiên đề 1 và $ga = ag$ trong $k[G]$. Tiên đề 3 cho $\rho(gh) = \rho(g)\rho(h)$, và tiên đề 4 cho $\rho(1) = I$. Vậy $\rho(g)\rho(g^{-1}) = I$, mỗi $\rho(g)$ khả nghịch, và $\rho$ là một đồng cấu vào $\mathrm{GL}(V)$.

Ngược lại, cho trước $\rho$, ta định nghĩa $\bigl(\sum a_g g\bigr)v = \sum a_g \rho(g) v$. Các tiên đề 1, 2 và 4 là hiển nhiên. Với tiên đề 3, nhờ các luật phân phối, ta chỉ cần xét hai phần tử cơ sở $g$ và $h$, và khi đó tiên đề nói rằng $\rho(gh)v = \rho(g)\rho(h)v$.
:::

Một đồng cấu $\rho: G \to \mathrm{GL}(V)$ là một biểu diễn của $G$, chủ đề của A8. Vậy các biểu diễn của $G$ trên $k$ chính là các $k[G]$-môđun, và các môđun con là các không gian con mà mọi $\rho(g)$ đều biến vào chính nó.

::: example ex:lmod-group-modules (Môđun trên các đại số nhóm nhỏ)
1. $C_2 = \{1, g\}$. Một $k[C_2]$-môđun là một không gian vectơ $V$ cùng một ánh xạ tuyến tính $T = \rho(g)$ thỏa mãn $T^2 = I$. Trên $k = \mathbb{F}_2$, chính môđun $k[C_2]$, với $T$ là phép đổi chỗ hai tọa độ, chỉ có một đường thẳng $\langle 1 + g \rangle$ mà $T$ giữ cố định, và đường thẳng đó không có phần bù. Ở các đặc số khác, $V$ tách thành các không gian riêng (@exr:lmod-c2-modules).
2. $C_3 = \langle g \rangle$ tác động lên $\mathbb{R}^2$, với $g$ là phép quay một góc $2\pi/3$, chỉ có các môđun con $0$ và $\mathbb{R}^2$ (@exr:lmod-rotation-c3). Chính môđun $\mathbb{R}[C_3]$ có hai môđun con đáng chú ý ở đây. Một là đường thẳng $\langle 1 + g + g^2 \rangle$, mà trên đó mỗi phần tử của $C_3$ tác động như ánh xạ đồng nhất. Hai là mặt phẳng $\{a_0 + a_1 g + a_2 g^2 : a_0 + a_1 + a_2 = 0\}$, mà trên đó $g$ tác động như phép quay này trong một cơ sở thích hợp (@fig:lmod-group-action). Mỗi tập này là một môđun con, vì phép nhân với $g$ biến nó vào chính nó.
3. $S_3$ tác động lên $k^3$ bằng cách hoán vị các tọa độ, và điều này biến $k^3$ thành một $k[S_3]$-môđun. Đường thẳng $L = \langle (1, 1, 1) \rangle$ và mặt phẳng $P = \{v : v_1 + v_2 + v_3 = 0\}$ là các môđun con. Nếu đặc số của $k$ khác 3, thì $k^3 = L \oplus P$. Nếu đặc số bằng 3, thì $(1, 1, 1)$ nằm trong $P$, nên $L \subset P$, và $k^3$ không là $L \oplus P$.
:::

::: figure fig:lmod-group-action {fig=a6-lmod-group-action width=0.9}
Bên trái: nhóm $C_3$ tác động lên $\mathbb{R}^2$, với phần tử sinh $g$ là phép quay một góc $2\pi/3$; một vectơ và hai ảnh của nó tạo thành một tam giác đều. Bên phải: môđun $\mathbb{R}[C_3] = \mathbb{R}^3$ với $g$ hoán vị vòng quanh các trục. Môđun này tách thành đường thẳng qua $(1, 1, 1)$, mà $g$ giữ cố định, và mặt phẳng $x + y + z = 0$, trên đó $g$ tác động như phép quay ở hình bên trái.
:::

Những thất bại ở đặc số 2 và 3 không phải là ngẫu nhiên. A8 chứng minh định lý Maschke: mọi môđun con của một $k[G]$-môđun đều có phần bù khi đặc số của $k$ không chia hết $|G|$, và Chương 10 phát biểu định lý này.

## Các quaternion và đại số Weyl

Các quaternion $\mathbb{H}$ của A4, Mục 1.2 là một vành trong đó mọi phần tử khác không đều có nghịch đảo, tức là một [[division-ring|vành chia]]. Chúng tác động lên chính chúng bằng phép nhân bên trái, và lên $\mathbb{C}^2$ thông qua các ma trận phức của A4: $q = z + wj$ với $z, w \in \mathbb{C}$ tác động bởi $\begin{pmatrix} z & w \\ -\bar w & \bar z \end{pmatrix}$. Một môđun trái trên một vành chia $D$ được gọi là một không gian vectơ trên $D$, và @sec:lmod-free chỉ ra rằng các cơ sở của nó có cùng số phần tử, như trên một trường.

Ví dụ cuối cùng là một vành các toán tử trên đa thức. Cho $k$ là một trường, và trên $k[x]$ gọi $X$ là phép nhân với $x$ và $\partial$ là phép lấy đạo hàm $d/dx$. Theo quy tắc tích, $\partial(xf) = f + x\partial f$, nên
$$ \partial X - X \partial = 1 . $$ {#eq:lmod-weyl}

::: definition def:lmod-weyl-algebra (Đại số Weyl)
**Đại số Weyl** $A_1(k)$ là vành con của $\operatorname{End}_k(k[x])$ sinh bởi $k$, $X$ và $\partial$. Các phần tử của nó là các toán tử vi phân $\sum_{i} f_i(x) \partial^i$ với hệ số đa thức, và $k[x]$ là một $A_1(k)$-môđun trái.
:::

::: lean def:lmod-weyl-algebra
:::

Mọi tích của $X$ và $\partial$ đều có dạng này khi ta chuyển mỗi $\partial$ sang bên phải nhờ @eq:lmod-weyl.

::: proposition prop:lmod-weyl-no-finite (Đại số Weyl không có môđun nhỏ)
Cho $k$ là một trường có đặc số 0. Mọi $A_1(k)$-môđun trái khác không đều có số chiều vô hạn trên $k$.
:::

::: proof
Cho $V$ là một môđun có số chiều hữu hạn $n$, và gọi $P$ và $Q$ là các ma trận mà qua đó $\partial$ và $X$ tác động lên nó. Theo @eq:lmod-weyl, $PQ - QP = I$. Vết của $PQ - QP$ bằng $0$, còn vết của $I$ bằng $n$. Vậy $n = 0$ trong $k$, và vì đặc số bằng 0, ta có $n = 0$.
:::

::: lean prop:lmod-weyl-no-finite
:::

::: pitfall pit:lmod-order (Thứ tự của các thừa số)
Trong một môđun trái, $(rs)m$ có nghĩa là “trước hết $s$, sau đó $r$”. Quy tắc $(rs)m = s(rm)$ thì lại định nghĩa một môđun phải (@sec:lmod-right). Các cột $k^n$ thỏa mãn quy tắc thứ nhất mà không thỏa mãn quy tắc thứ hai.
:::

::: check chk:lmod-left
1. Trong $k[C_3]$, hãy tính $(1 + g)(1 - g + g^2)$.
2. Tìm mọi môđun con của $T_2(\mathbb{F}_2)$-môđun $\mathbb{F}_2^2$, và kiểm tra rằng có ba môđun con.
3. Chứng tỏ rằng phép lấy đạo hàm không là một đồng cấu môđun của $k[x]$-môđun $k[x]$.
:::
