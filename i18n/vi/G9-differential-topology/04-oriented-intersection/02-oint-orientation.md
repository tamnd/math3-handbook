---
title: "Định hướng một nghịch ảnh"
source: content/G9-differential-topology/04-oriented-intersection/02-oint-orientation.md
source_hash: "952a0d4e"
translator: agent
reviewed_by: ""
---

Một định lý về dấu là một phát biểu về các quy ước. Ở đây ta cố định chúng một lần, và bảng ở cuối mục liệt kê chúng. Một định hướng của một không gian vectơ $V$ là một lớp các cơ sở, trong đó phép đổi giữa hai cơ sở bất kỳ của lớp có $\det > 0$ (@def:stk-orientation). Với $V = \{\mathbf{0}\}$, một định hướng là một dấu, $+1$ hoặc $-1$. Ta viết $-V$ và $-M$ cho định hướng ngược lại.

## Tổng có thứ tự

Cho $V = A \oplus B$ với $\dim A = a$ và $\dim B = b$. Nếu $A$ và $B$ có định hướng thì một cơ sở dương của $A$ rồi đến một cơ sở dương của $B$ tạo thành một cơ sở dương của $V$. Nếu $A$ hoặc $B$ có số chiều $0$, ta nhân với dấu của không gian đó. Vậy định hướng của hai trong ba không gian xác định định hướng của không gian còn lại. Thứ tự có ý nghĩa. Để đưa $B$ lên trước $A$, mỗi vectơ trong $b$ vectơ của nó phải đi qua $a$ vectơ, nên
$$ B \oplus A = (-1)^{ab} \, A \oplus B . $$ {#eq:oint-swap}

## Quy tắc

Trong mục này, $X$ là một đa tạp có định hướng, có biên hoặc không có biên, $N$ là một đa tạp không có biên, và $Z \subseteq N$ là một đa tạp con không có biên, có đối chiều $k$. Ánh xạ $f \colon X \to N$ trơn, với $f \pitchfork Z$ và $\partial f \pitchfork Z$, và $W = f^{-1}(Z)$. Theo @thm:trnv-preimage-boundary, $W$ là một đa tạp với $\partial W = W \cap \partial X$, và $T_xW$ là nghịch ảnh của $T_{f(x)}Z$ qua $df_x$. Vậy $df_x$ cho một đơn ánh
$$ T_xX / T_xW \longrightarrow T_{f(x)}N / T_{f(x)}Z . $$ {#eq:oint-normal-iso}
Ánh xạ này là toàn ánh do tính hoành. Ta gọi $T_zN / T_zZ$ là không gian pháp của $Z$ tại $z$. Một định hướng của phân thớ pháp là một cách chọn định hướng cho mỗi không gian pháp, thay đổi liên tục theo $z$.

::: definition def:oint-preimage-orientation (Định hướng nghịch ảnh) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con"}
Giả sử phân thớ pháp của $Z$ có định hướng. Tại $x \in W$, chọn một phần bù $H$ của $T_xW$ trong $T_xX$. Theo @eq:oint-normal-iso, $df_x$ là một đẳng cấu từ $H$ lên không gian pháp của $Z$, và điều này cho $H$ một định hướng. **Định hướng nghịch ảnh** của $W$ là định hướng của $T_xW$ sao cho
$$ T_xX = H \oplus T_xW . $$ {#eq:oint-normal-first}
Nếu $N$ và $Z$ có định hướng thì không gian pháp tại $z$ nhận định hướng của một phần bù $\nu$ của $T_zZ$ với $T_zN = \nu \oplus T_zZ$.
:::

Nói bằng lời: không gian pháp đứng trước. *Cách chọn $H$ không quan trọng.* Cho $h_1, \dots, h_k$ là một cơ sở của $H$, và cho $H'$ là một phần bù thứ hai. Các vectơ $h_i' \in H'$ có cùng ảnh trong không gian pháp là $h_i' = h_i + w_i$ với $w_i \in T_xW$. Vậy phép đổi từ $(h, w)$ sang $(h', w)$ có định thức $1$. Tương tự, định hướng của không gian pháp không phụ thuộc vào $\nu$. *Định hướng thay đổi liên tục.* Ở gần $z \in Z$ có một phép ngập $\Phi \colon U \to \mathbb{R}^k$ với $Z \cap U = \Phi^{-1}(\mathbf{0})$, dương trên các không gian pháp, nếu cần thì sau một phép phản xạ; với $k = 0$, dấu là hằng địa phương. Ở gần $x$ ta có $W = (\Phi \circ f)^{-1}(\mathbf{0})$, và có các trường trơn $h_i$ với $d(\Phi \circ f)(h_i) = \mathbf{e}_i$. Chúng sinh ra một phần bù $H$ tại mỗi điểm gần $x$.

Trường hợp quan trọng nhất là $\dim X = k$. Khi đó $W$ gồm các điểm, $H = T_xX$, và định hướng của một điểm là một dấu. Lấy $\nu = df_x(T_xX)$, đó là một phần bù của $T_zZ$. Nếu $N$ và $Z$ có định hướng thì quy tắc trở thành: điểm $x$ có
$$ \text{dấu } +1 \text{ khi và chỉ khi } df_x(T_xX) \oplus T_zZ = T_zN \text{ như các không gian có định hướng,} \qquad z = f(x) . $$ {#eq:oint-sign}
Vậy hãy viết một cơ sở dương của $df_x(T_xX)$, rồi một cơ sở dương của $T_zZ$, và lấy dấu của định thức. @fig:oint-orientation (a) minh họa điều này trong mặt phẳng.

::: figure fig:oint-orientation {fig=g9-oint-orientation width=0.95}
(a) Vectơ pháp $\mathbf{n}$ và vectơ tiếp xúc $\mathbf{z}$ của $Z$ tạo thành một cơ sở dương $(\mathbf{n}, \mathbf{z})$ của mặt phẳng. $X$ cắt $Z$ theo hướng của $\mathbf{n}$ tại điểm $+1$ và ngược hướng đó tại điểm $-1$. (b) Nghịch ảnh $W$ kết thúc trên $\partial X$. Định hướng của nó là định hướng của mũi tên, vì $(H, W)$ là dương. Vectơ hướng ra ngoài $\mathbf{n}$ tiếp xúc với $W$ nhưng ngược hướng mũi tên, nên điểm đầu mút có dấu $-1$ trong $\partial W$. Trong $\partial X$ điểm đó có dấu $+1$, vì $(\mathbf{n}, H)$ là dương.
:::

::: example ex:oint-sphere (Mặt cầu)
Cho $f \colon \mathbb{R}^{n} \to \mathbb{R}$, $f(\mathbf{x}) = |\mathbf{x}|^2$, và $Z = \{1\}$ với dấu $+1$. Khi đó $W = S^{n-1}$, và $H$ được sinh bởi $\mathbf{x}$, vì $df_{\mathbf{x}}(\mathbf{x}) = 2 > 0$. Vậy một cơ sở $w$ của $T_{\mathbf{x}}S^{n-1}$ là dương khi và chỉ khi $(\mathbf{x}, w)$ là dương trong $\mathbb{R}^n$. Vectơ $\mathbf{x}$ hướng ra ngoài quả cầu, nên định hướng nghịch ảnh là định hướng của $S^{n-1}$ khi xem nó là biên của quả cầu. Trong chương này các mặt cầu luôn có định hướng đó.
:::

## Biên của một nghịch ảnh

Tập $\partial W$ có hai định hướng. Nó là biên của $W$, và nó là nghịch ảnh của $Z$ qua $\partial f \colon \partial X \to N$. @fig:oint-orientation (b) cho thấy một trường hợp trong đó hai định hướng này khác nhau.

::: lemma lem:oint-boundary-sign (Biên của một nghịch ảnh) {lean="none: Mathlib không có tính hoành của ánh xạ với một đa tạp con và không có định hướng của đa tạp có biên"}
Giả sử phân thớ pháp của $Z$ có định hướng. Đặt $k = \operatorname{codim} Z$ và $W = f^{-1}(Z)$ như trên. Khi đó
$$ \partial \bigl( f^{-1}(Z) \bigr) = (-1)^k \, (\partial f)^{-1}(Z) $$ {#eq:oint-boundary-sign}
như các đa tạp có định hướng. Vế trái mang định hướng biên của định hướng nghịch ảnh, còn vế phải mang định hướng nghịch ảnh ứng với định hướng biên của $\partial X$.
:::

::: proof
Cho $x \in \partial W$. Vì $\partial f \pitchfork Z$, có một phần bù $H$ của $T_x\partial W$ trong $T_x\partial X$, và $\dim H = k$. Ta có $T_xW \cap T_x\partial X = T_x \partial W$, vì cả hai vế đều gồm các vectơ của $T_x\partial X$ được $df_x$ biến vào $T_{f(x)}Z$. Vậy $H \cap T_xW = \{\mathbf{0}\}$, và theo số chiều, $H$ cũng là một phần bù của $T_xW$ trong $T_xX$. Lấy $h$ là một cơ sở dương của $H$.

Cho $n \in T_xW$ là một vectơ hướng ra ngoài đối với $W$. Đó là vận tốc của một đường cong trong $W \subseteq X$ kết thúc tại $x$, và nó không tiếp xúc với $\partial X$. Vậy $n$ cũng hướng ra ngoài đối với $X$. Cho $a$ là một cơ sở của $T_x\partial W$, dương đối với định hướng biên của $\partial W$. Khi đó $(n, a)$ là dương trong $T_xW$, và $(h, n, a)$ là dương trong $T_xX$ theo @eq:oint-normal-first. Chuyển $n$ qua $k$ vectơ của $h$. Vậy $(n, h, a)$ có dấu $(-1)^k$ trong $T_xX$, và $(h, a)$ có dấu $(-1)^k$ trong $T_x\partial X$. Do đó $a$ có dấu $(-1)^k$ đối với định hướng nghịch ảnh của $(\partial f)^{-1}(Z)$. Nếu $\partial W$ gồm các điểm thì $a$ rỗng, và ta dùng dấu của điểm thay cho $a$.
:::

Bổ đề này có ích nhất với các đường cong. Một đa tạp compact có định hướng $W$ có số chiều $1$ gồm các đường tròn và các cung (@prop:pou-one-manifolds). Một cung có hướng, và theo quy tắc cho biên, điểm cuối của nó có dấu $+1$ còn điểm đầu có dấu $-1$. Vậy
$$ \sum_{x \in \partial W} \operatorname{sign}(x) = 0 . $$ {#eq:oint-sum-zero}
Nếu $W = f^{-1}(Z)$ là một đường cong như thế thì @lem:oint-boundary-sign cho thấy các dấu của $(\partial f)^{-1}(Z)$ cũng có tổng $0$, vì thừa số chung $(-1)^k$ không ảnh hưởng gì.

## Các quy ước của cuốn này

| Đối tượng | Quy ước | Chỗ nêu |
| --- | --- | --- |
| tổng $A \oplus B$ | một cơ sở của $A$, rồi một cơ sở của $B$ | @eq:oint-swap |
| tích $X \times Y$ | $X$ trước; vậy $[0, 1] \times X$ có $\partial_t$ đứng trước | @eq:oint-swap |
| biên | vectơ hướng ra ngoài trước; $\partial([0, 1] \times X) = \{1\} \times X - \{0\} \times X$ nếu $\partial X = \emptyset$ | @def:stk-boundary-orientation |
| nghịch ảnh | không gian pháp trước | @def:oint-preimage-orientation |
| giao điểm của $f$ và $Z$ | $df(TX)$ trước, rồi $TZ$ | @eq:oint-sign |
| bậc của $f$ | số giao của $f$ và một điểm, tức là tổng các dấu của $\det df$ | @lem:oint-degree-homology |
| hai ánh xạ $f$, $g$ | $df(TX)$ trước, rồi $dg(TY)$ | @prop:oint-symmetry |
| dạng đối ngẫu $\eta_S$ | $\int_S \omega = \int_M \eta_S \wedge \omega$ | @prop:oint-dual-form |
| không gian toàn phần của một phân thớ | thớ trước, rồi đáy | @def:oint-euler-number |
| điểm bất động của $f$ | dấu của $\det(1 - df)$ | @thm:oint-lefschetz-count |
| số móc nối của $K$ và $L$ | bậc của $(x, y) \mapsto (y - x)/\lvert y - x \rvert$ trên $K \times L$ | @def:oint-linking-number |

Quy tắc cho biên là quy tắc của G4. Đơn hình của G5 có cùng quy tắc đó. Công thức biên @eq:shom-boundary gán dấu $+1$ cho mặt đối diện với đỉnh thứ nhất, và một vectơ hướng ra ngoài rồi đến các cạnh của mặt này tạo thành một cơ sở dương. Các sách khác nhau ở những hàng còn lại. Bott và Tu [@bott1982] đặt thớ sau cùng và lấy tích phân của $\omega \wedge \eta_S$. Mục 4.6 nói rõ điều này thay đổi những gì.

::: check chk:oint-orientation
1. Cho $N = \mathbb{R}^3$, cho $Z$ là trục $z$ hướng lên trên, và cho $X$ là mặt phẳng $z = 0$ với cơ sở $(\mathbf{e}_2, \mathbf{e}_1)$. Dấu của giao điểm là gì?
2. Điểm đầu mút của $W$ trong @fig:oint-orientation (b) nhận dấu nào nếu bạn đảo ngược định hướng của $X$? Dấu trong $\partial W$, và dấu trong $(\partial f)^{-1}(Z)$?
3. Cho $X$ là nửa mặt phẳng trên đóng với $(\mathbf{e}_1, \mathbf{e}_2)$. Đường $\partial X$ chạy theo hướng nào?
:::
