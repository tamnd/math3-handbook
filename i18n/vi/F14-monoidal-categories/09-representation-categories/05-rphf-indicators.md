---
title: "Phép đối xứng thấy được nhiều hơn"
source: content/F14-monoidal-categories/09-representation-categories/05-rphf-indicators.md
source_hash: "92775a47"
translator: agent
reviewed_by: ""
---

Hai nhóm $D_4$ và $Q_8$ có cùng một bảng đặc trưng (@prop:ctab-d4-q8). Theo @eq:rphf-fusion, chúng có cùng các quy tắc hợp nhất: bốn đường thẳng, tạo thành một nhóm đẳng cấu với $(\mathbb{Z}/2)^2$, và một mặt phẳng $V$ sao cho $L V = V$ với mỗi đường thẳng $L$ và $V^2$ là tổng của bốn đường thẳng ấy. Vậy hai vành biểu diễn đẳng cấu với nhau. Nhưng theo @ex:rphf-invariant-line, phép đổi chỗ giữ nguyên tensor bất biến đối với $D_4$ và đổi dấu tensor bất biến đối với $Q_8$. Bây giờ ta tính dấu này từ đặc trưng, và chỉ ra rằng một tương đương của các phạm trù monoidal đối xứng không thể làm thay đổi dấu đó.

## Dấu của phép đổi chỗ trên các phần tử bất biến

Gọi $\sigma \colon V \otimes V \to V \otimes V$ là phép đổi chỗ. Nếu $u \colon \mathbb{C} \to V \otimes V$ là một cấu xạ của $\operatorname{Rep}_{\mathbb{C}}(G)$ thì $\sigma \circ u$ cũng vậy. Vậy $u \mapsto \sigma \circ u$ là một ánh xạ tuyến tính của không gian $\operatorname{Hom}_G(\mathbb{C}, V \otimes V)$, và bình phương của nó bằng 1.

::: proposition prop:rphf-indicator (Chỉ số là một vết của phép đổi chỗ)
Cho $G$ là một nhóm hữu hạn và $V$ là một biểu diễn phức hữu hạn chiều với đặc trưng $\chi$. Vết của $u \mapsto \sigma \circ u$ trên $\operatorname{Hom}_G(\mathbb{C}, V \otimes V)$ là
$$ \dim (S^2 V)^G - \dim (\Lambda^2 V)^G = \nu(\chi) , $$ {#eq:rphf-indicator}
trong đó $\nu(\chi) = \frac{1}{|G|} \sum_g \chi(g^2)$ là [[frobenius-schur-indicator|chỉ số Frobenius-Schur]] của @def:fsi-indicator. Bây giờ giả sử $V$ bất khả quy. Nếu $V \cong V^*$ thì không gian ấy là một đường thẳng, và $\sigma \circ u = \nu(\chi) u$ với $\nu(\chi) = 1$ hoặc $-1$. Nếu $V \not\cong V^*$ thì không gian ấy bằng 0 và $\nu(\chi) = 0$.
:::

::: proof
Một cấu xạ $u \colon \mathbb{C} \to V \otimes V$ được cho bởi vectơ bất biến $u(1)$. Không gian $V \otimes V$ là tổng trực tiếp của không gian các tensor đối xứng $S^2 V$, trên đó $\sigma = 1$, và không gian các tensor phản đối xứng $\Lambda^2 V$, trên đó $\sigma = -1$. Cả hai đều là biểu diễn con. Vậy vết là hiệu của hai số chiều. Các đặc trưng của $S^2 V$ và $\Lambda^2 V$ tại $g$ là $\frac{1}{2} (\chi(g)^2 + \chi(g^2))$ và $\frac{1}{2} (\chi(g)^2 - \chi(g^2))$ theo @prop:chor-sym-alt. Số chiều của không gian các phần tử bất biến là trung bình của đặc trưng (@prop:chor-hom-dim). Vậy hiệu này là trung bình của $\chi(g^2)$.

Giả sử $V$ bất khả quy. Theo @prop:rgal-dual-tensor-hom, $\operatorname{Hom}_G(\mathbb{C}, V \otimes V) \cong \operatorname{Hom}_G(V^*, V)$. Theo bổ đề Schur, không gian này là một đường thẳng nếu $V^* \cong V$, và bằng 0 trong trường hợp ngược lại. Trên một đường thẳng, ánh xạ có bình phương bằng 1 là phép nhân với $1$ hoặc $-1$, và số này là vết của nó.
:::

@fig:rphf-invariant vẽ cả hai trường hợp.

::: figure fig:rphf-invariant {fig=f14-rphf-invariant width=0.95}
Tensor bất biến của mặt phẳng $V$, vẽ như một chỗ quay, theo sau là phép đổi chỗ. Đối với $D_4$, kết quả là chính chỗ quay ấy, còn đối với $Q_8$, kết quả là chỗ quay ấy với dấu trừ. Công thức của mỗi chỗ quay được viết bên dưới nó.
:::

Đối với mặt phẳng của $D_4$, ta có $\chi(1) = 2$, $\chi(r^2) = -2$ và $\chi = 0$ tại các phần tử khác. Bình phương là $r^2$ đối với hai phần tử có cấp 4 và là $1$ đối với sáu phần tử còn lại. Vậy $\nu = \frac{1}{8} (6 \cdot 2 - 2 \cdot 2) = 1$. Đối với $Q_8$, bình phương là $1$ với hai phần tử và là $-1$ với sáu phần tử, nên $\nu = \frac{1}{8} (2 \cdot 2 - 6 \cdot 2) = -1$. Theo cách nói của @thm:fsi-indicator, mặt phẳng của $D_4$ có kiểu thực và mặt phẳng của $Q_8$ có kiểu quaternion.

## Hai phạm trù không tương đương

::: corollary cor:rphf-d4-q8 (Nhóm nhị diện và nhóm quaternion)
Không có hàm tử monoidal bện nào từ $\operatorname{Rep}_{\mathbb{C}}(D_4)$ đến $\operatorname{Rep}_{\mathbb{C}}(Q_8)$ là một tương đương. Ở đây các phép bện là các phép đổi chỗ, và ta không đòi hỏi hàm tử là tuyến tính.
:::

::: proof
Giả sử $(F, \varphi, \varphi_0)$ là một hàm tử như thế. Một vật của $\operatorname{Rep}_{\mathbb{C}}(G)$ khả nghịch đối với $\otimes$ khi và chỉ khi nó có số chiều 1, vì số chiều của một tích tensor là tích của các số chiều, và $L \otimes L^* \cong \mathbb{C}$ với mỗi đường thẳng $L$. Một biểu diễn bất khả quy là một vật khác 0 chỉ có hai vật con là 0 và chính nó. Một tương đương bảo toàn tính chất này, và một tương đương monoidal còn bảo toàn và phản ánh các vật khả nghịch. Sai khác một đẳng cấu, mặt phẳng $V$ là vật bất khả quy duy nhất của $\operatorname{Rep}_{\mathbb{C}}(D_4)$ không khả nghịch, và khẳng định tương tự đúng với mặt phẳng $W$ của $Q_8$. Vậy $F(V) \cong W$.

Gọi $u \colon \mathbb{C} \to V \otimes V$ là tensor bất biến của $D_4$. Nó khác 0 và $\sigma \circ u = u$. Đặt
$$ w = \varphi_{V, V}^{-1} \circ F(u) \circ \varphi_0 \colon \mathbb{C} \to F(V) \otimes F(V) . $$
Vì $F$ trung thành và đưa mỗi cấu xạ $0$ đến một cấu xạ $0$, ta có $w \ne 0$. Theo @eq:brcr-braided-functor, $\sigma \circ \varphi_{V, V}^{-1} = \varphi_{V, V}^{-1} \circ F(\sigma)$. Do đó $\sigma \circ w = \varphi_{V, V}^{-1} \circ F(\sigma \circ u) \circ \varphi_0 = w$. Phép đổi chỗ là tự nhiên, nên một đẳng cấu $F(V) \cong W$ biến $w$ thành một cấu xạ $w' \colon \mathbb{C} \to W \otimes W$ khác 0 và thỏa mãn $\sigma \circ w' = w'$. Nhưng theo @prop:rphf-indicator, mỗi cấu xạ như thế thỏa mãn $\sigma \circ w' = -w'$. Mâu thuẫn.
:::

Chứng minh này chỉ dùng phép đổi chỗ. Nếu ta quên phép đổi chỗ và xét các hàm tử tuyến tính là các tương đương monoidal thì sao? Ta nêu hai kết quả mà không chứng minh. Hai nhóm hữu hạn được gọi là *đẳng phạm trù* (isocategorical) nếu có một tương đương monoidal tuyến tính giữa các phạm trù biểu diễn của chúng trên $\mathbb{C}$. Hai nhóm $D_4$ và $Q_8$ không đẳng phạm trù. Vậy hai phạm trù khác nhau ngay cả khi không có các phép đổi chỗ. Kết quả này suy ra từ phép phân loại của Tambara và Yamagami [@tambarayamagami1998], và Etingof và Gelaki chứng minh nó theo một cách khác [@etingofgelaki2001]. Nhưng nói chung phạm trù monoidal không xác định nhóm: Etingof và Gelaki xây dựng các cặp nhóm đẳng phạm trù mà không đẳng cấu. Khi có phép đối xứng, ta khôi phục được nhóm. Đó là chủ đề của Chương 10 và Chương 11.

::: check chk:rphf-indicators
1. Giá trị $\nu$ là bao nhiêu đối với một đặc trưng có số chiều 1 của một nhóm hữu hạn?
2. Những phần tử nào của $S_3$ có bình phương bằng 1? Tính $\nu$ cho mặt phẳng $V$.
3. Chứng minh của @cor:rphf-d4-q8 dùng giả thiết $F$ là bện ở chỗ nào?
:::
