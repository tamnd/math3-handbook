---
title: Siêu tích
source: content/F2-logic/08-compactness-lowenheim-skolem/03-lsk-ultraproducts.md
source_hash: "2818634c"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:lsk-compactness tìm ra một mô hình của $T$ thông qua phép suy dẫn, và nó không chỉ ra mô hình nào. Mục này dựng mô hình từ các mô hình của các tập con hữu hạn của $T$. Công cụ là siêu tích: nó lấy nhiều cấu trúc và tạo thành một cấu trúc, trong đó một câu đúng khi nó đúng trong “phần lớn” các cấu trúc đã cho. Một siêu lọc của Chương 2 cho biết “phần lớn” nghĩa là gì. Bổ đề siêu lọc mà ta dùng là một dạng của tiên đề chọn, và trong mục này ta dùng tiên đề chọn một cách thoải mái.

Ta viết $\varphi(x_1, \dots, x_n)$ cho một công thức có các biến tự do nằm trong số $x_1, \dots, x_n$. Với các phần tử $a_1, \dots, a_n$ của một cấu trúc $\mathfrak{A}$, ta viết $\mathfrak{A} \models \varphi[a_1, \dots, a_n]$ khi $\mathfrak{A} \models \varphi[s]$ với một phép gán $s$ có $s(x_k) = a_k$ với mỗi $k$. Theo bổ đề trùng khớp (@thm:fol-coincidence), giá trị của $s$ tại các biến khác không quan trọng. Phần còn lại của chương dùng ký hiệu này.

## Siêu lọc trên một tập

Cho $I$ là một tập không rỗng. Một *siêu lọc trên $I$* là một siêu lọc của đại số Boole $\mathcal{P}(I)$ gồm mọi tập con của $I$ (@def:bool-ultrafilter). Theo @def:bool-filter và @prop:bool-ultrafilter-char, một tập $U$ gồm các tập con của $I$ là một siêu lọc trên $I$ khi và chỉ khi:

1. $I \in U$ và $\emptyset \notin U$;
2. nếu $X \in U$ và $Y \in U$, thì $X \cap Y \in U$;
3. nếu $X \in U$ và $X \subseteq Y \subseteq I$, thì $Y \in U$;
4. với mỗi $X \subseteq I$, $X \in U$ hoặc $I \setminus X \in U$.

Đọc $X \in U$ là “$X$ lớn”. Theo phần 1 và 2, $X$ và $I \setminus X$ không thể cùng lớn. Theo phần 3 của @prop:bool-ultrafilter-char, nếu $X \cup Y$ lớn, thì $X$ hoặc $Y$ lớn. Với mỗi $i_0 \in I$, tập $\{X \subseteq I : i_0 \in X\}$ là một siêu lọc, gọi là siêu lọc *chính* của $i_0$. Nếu $\{i_0\} \in U$, thì $U$ là siêu lọc chính của $i_0$. Thật vậy, một tập $X \in U$ giao với $\{i_0\}$, vì $X \cap \{i_0\} \in U$ không rỗng. Một tập chứa $i_0$ thì chứa $\{i_0\}$, nên nó nằm trong $U$ theo phần 3. Một tập hữu hạn trong $U$ là hợp của hữu hạn tập $\{i\}$, nên một trong các tập này nằm trong $U$. Do đó một siêu lọc không chính không chứa tập hữu hạn nào, và theo phần 4 nó chứa mỗi tập có phần bù hữu hạn. Cuối Chương 2 đã chỉ ra rằng các siêu lọc như vậy tồn tại trên mỗi tập vô hạn. Bổ đề tiếp theo cho các siêu lọc mà ta cần.

::: lemma lem:lsk-fip (Siêu lọc chứa một họ tập)
Cho $\mathcal{X}$ là một tập gồm các tập con của $I$ sao cho mỗi giao $X_1 \cap \dots \cap X_k$ của hữu hạn phần tử của $\mathcal{X}$, với $k \geq 1$, đều không rỗng. Khi đó có một siêu lọc $U$ trên $I$ với $\mathcal{X} \subseteq U$.
:::

::: proof
Gọi $G$ là tập các tập con $Y$ của $I$ sao cho $Y = I$ hoặc $Y \supseteq X_1 \cap \dots \cap X_k$ với một $k \geq 1$ và $X_1, \dots, X_k \in \mathcal{X}$ nào đó. Khi đó $G$ là một lọc của $\mathcal{P}(I)$: nó chứa $I$, nó đóng với phép lấy tập lớn hơn, và nếu $Y \supseteq X_1 \cap \dots \cap X_k$ và $Y' \supseteq X'_1 \cap \dots \cap X'_l$, thì $Y \cap Y'$ chứa giao của mọi $X_j$ và $X'_j$. Nó là lọc thực sự, vì mỗi giao như vậy không rỗng. Theo bổ đề siêu lọc (@thm:bool-ultrafilter-lemma), $G$ nằm trong một siêu lọc $U$, và $\mathcal{X} \subseteq G \subseteq U$.
:::

::: lean lem:lsk-fip
:::

## Siêu tích của các cấu trúc

Cho $(\mathfrak{A}_i)_{i \in I}$ là một họ các $\mathcal{L}$-cấu trúc với các miền $A_i$. *Tích* $\prod_{i \in I} A_i$ là tập các hàm $a$ trên $I$ có $a(i) \in A_i$ với mỗi $i$. Hãy nghĩ về $I$ như một tập các cột, với $\mathfrak{A}_i$ ở cột $i$; một phần tử $a$ của tích chọn một phần tử $a(i)$ trong mỗi cột. Với một công thức $\varphi(x_1, \dots, x_n)$ và $a_1, \dots, a_n$ trong tích, đặt
$$ \| \varphi[a_1, \dots, a_n] \| = \{ i \in I : \mathfrak{A}_i \models \varphi[a_1(i), \dots, a_n(i)] \} $$
là tập các cột trong đó $\varphi$ đúng.

::: definition def:lsk-ultraproduct (Siêu tích)
Cho $U$ là một siêu lọc trên $I$. Với $a, b \in \prod_{i \in I} A_i$, đặt $a \sim_U b$ khi $\{i \in I : a(i) = b(i)\} \in U$, và viết $[a]$ cho lớp của $a$. **Siêu tích** $\prod_{i \in I} \mathfrak{A}_i / U$ là $\mathcal{L}$-cấu trúc $\mathfrak{A}$ có miền $A = \{[a] : a \in \prod_{i \in I} A_i\}$ và:

1. $c^{\mathfrak{A}} = [a]$, trong đó $a(i) = c^{\mathfrak{A}_i}$ với mỗi $i$;
2. $f^{\mathfrak{A}}([a_1], \dots, [a_n]) = [b]$, trong đó $b(i) = f^{\mathfrak{A}_i}(a_1(i), \dots, a_n(i))$ với mỗi $i$;
3. $([a_1], \dots, [a_n]) \in R^{\mathfrak{A}}$ khi $\| R(x_1, \dots, x_n)[a_1, \dots, a_n] \| \in U$.

Khi mọi $\mathfrak{A}_i$ là cùng một cấu trúc $\mathfrak{B}$, siêu tích được gọi là *siêu lũy thừa* $\mathfrak{B}^I / U$.
:::

::: lean def:lsk-ultraproduct
:::

Quan hệ $\sim_U$ là một quan hệ tương đương. Nó phản xạ vì $I \in U$, và đối xứng do dạng của nó. Nó bắc cầu theo phần 2 và 3, vì $\{i : a(i) = b(i)\} \cap \{i : b(i) = c(i)\} \subseteq \{i : a(i) = c(i)\}$. Định nghĩa không phụ thuộc vào cách chọn đại diện. Nếu $a_k \sim_U a'_k$ với $k = 1, \dots, n$, thì tập các cột có $a_k(i) = a'_k(i)$ với mọi $k$ là giao của $n$ tập lớn, nên nó lớn. Trong các cột này hai vế của phần 2 bằng nhau, và hai vế của phần 3 cũng vậy. Vậy hai giá trị trong phần 2 tương đương, và hai tập trong phần 3 cùng lớn hoặc cùng không lớn, theo phần 3 của danh sách.

Nếu $U$ là siêu lọc chính của $i_0$, thì $a \sim_U b$ nghĩa là $a(i_0) = b(i_0)$, và siêu tích đẳng cấu với $\mathfrak{A}_{i_0}$. Vậy chỉ các siêu lọc không chính mới cho cấu trúc mới. @fig:lsk-ultraproduct cho thấy các cột.

::: figure fig:lsk-ultraproduct {fig=f2-lsk-ultraproduct width=0.95}
Một siêu tích. Các cấu trúc $\mathfrak{A}_0, \mathfrak{A}_1, \mathfrak{A}_2, \dots$ đứng thành các cột. Một phần tử $[a]$ của siêu tích chọn một phần tử trong mỗi cột; hai cách chọn chỉ cùng một phần tử khi chúng trùng nhau trên một tập cột lớn. Một câu $\sigma$ đúng trong một số cột và sai trong các cột khác. Các cột trong đó nó đúng tạo thành một tập $\| \sigma \|$, và $\sigma$ đúng trong siêu tích đúng khi tập này nằm trong $U$.
:::

::: example ex:lsk-ultrapower-n (Một siêu lũy thừa của các số tự nhiên)
Cho $U$ là một siêu lọc không chính trên $\mathbb{N}$, và cho $\mathfrak{M} = \mathfrak{N}^{\mathbb{N}} / U$ là siêu lũy thừa của cấu trúc $\mathfrak{N}$ trong @sec:lsk-uses. Một phần tử của $\mathfrak{M}$ là lớp của một dãy số tự nhiên $(a(0), a(1), a(2), \dots)$. Giá trị của số hạng số $\bar{n}$ trong $\mathfrak{M}$ là lớp của dãy hằng $(n, n, n, \dots)$, theo phần 1 và phần 2 của @def:lsk-ultraproduct. Đặt $d = [(0, 1, 2, 3, \dots)]$. Với mỗi $n$, tập các cột $i$ có $n < i$ có phần bù hữu hạn, nên nó nằm trong $U$, và $\bar{n}^{\mathfrak{M}} <^{\mathfrak{M}} d$. Vậy $d$ nằm trên mọi số hạng số, như phần tử $c$ của @prop:lsk-nonstandard-n. Định lý tiếp theo chỉ ra rằng $\mathfrak{M}$ là một mô hình của $\operatorname{Th}(\mathfrak{N})$.
:::

## Định lý Łoś

Giá trị của hạng thức được tính theo từng cột. Cho $t(x_1, \dots, x_n)$ là một hạng thức và $\mathfrak{A} = \prod_{i \in I} \mathfrak{A}_i / U$. Khi đó giá trị của $t$ trong $\mathfrak{A}$ tại $[a_1], \dots, [a_n]$ là $[b]$, trong đó $b(i)$ là giá trị của $t$ trong $\mathfrak{A}_i$ tại $a_1(i), \dots, a_n(i)$. Điều này suy ra bằng quy nạp theo $t$ từ phần 1 và 2 của @def:lsk-ultraproduct. Công thức thì được siêu lọc quyết định, như định lý tiếp theo nói.

::: theorem thm:lsk-los (Łoś)
Cho $U$ là một siêu lọc trên $I$, cho $\mathfrak{A} = \prod_{i \in I} \mathfrak{A}_i / U$, và cho $\varphi(x_1, \dots, x_n)$ là một công thức. Với mọi $a_1, \dots, a_n \in \prod_{i \in I} A_i$,
$$ \mathfrak{A} \models \varphi[[a_1], \dots, [a_n]] \quad \text{khi và chỉ khi} \quad \| \varphi[a_1, \dots, a_n] \| \in U . $$
Nói riêng, một câu $\sigma$ đúng trong $\mathfrak{A}$ khi và chỉ khi $\{i \in I : \mathfrak{A}_i \models \sigma\} \in U$.
:::

Ta gọi @thm:lsk-los là **định lý Łoś**. Ta viết $\vec{a}$ cho $a_1, \dots, a_n$ và $[\vec{a}]$ cho $[a_1], \dots, [a_n]$.

::: proof
Quy nạp theo số phép nối và lượng từ trong $\varphi$.

1. Công thức nguyên tử. $\| \bot \| = \emptyset \notin U$, và $\bot$ sai trong $\mathfrak{A}$. Với $t = u$, giá trị của $t$ và $u$ tại $[\vec{a}]$ là $[b]$ và $[b']$, với $b(i)$ và $b'(i)$ là các giá trị trong cột $i$. Vậy $\mathfrak{A} \models (t = u)[[\vec{a}]]$ khi và chỉ khi $\{i : b(i) = b'(i)\} \in U$, và tập này chính là $\| (t = u)[\vec{a}] \|$. Với $R(t_1, \dots, t_m)$, cùng lập luận đó dùng phần 3 của @def:lsk-ultraproduct.
2. $\neg \varphi$. $\mathfrak{A} \models \neg \varphi[[\vec{a}]]$ khi và chỉ khi $\| \varphi[\vec{a}] \| \notin U$, theo giả thiết quy nạp. Theo phần 1 và 4 của danh sách tính chất, điều này đúng khi và chỉ khi phần bù $\| \neg \varphi[\vec{a}] \|$ của nó nằm trong $U$.
3. $\varphi \wedge \psi$. $\| (\varphi \wedge \psi)[\vec{a}] \| = \| \varphi[\vec{a}] \| \cap \| \psi[\vec{a}] \|$. Theo phần 2 và 3, nó nằm trong $U$ khi và chỉ khi cả hai tập nằm trong $U$. Theo giả thiết quy nạp, điều này đúng khi và chỉ khi $\mathfrak{A}$ thỏa cả $\varphi$ lẫn $\psi$.
4. $\varphi \vee \psi$. $\| (\varphi \vee \psi)[\vec{a}] \| = \| \varphi[\vec{a}] \| \cup \| \psi[\vec{a}] \|$. Hợp của hai tập nằm trong $U$ khi và chỉ khi một trong hai tập nằm trong $U$, theo phần 3 của danh sách và phần 3 của @prop:bool-ultrafilter-char.
5. $\exists y \, \varphi(\vec{x}, y)$. Giả sử $\mathfrak{A} \models \exists y \, \varphi[[\vec{a}]]$. Khi đó $\mathfrak{A} \models \varphi[[\vec{a}], [b]]$ với một $b$ nào đó, và theo giả thiết quy nạp $\| \varphi[\vec{a}, b] \| \in U$. Tập này chứa trong $\| \exists y \, \varphi[\vec{a}] \|$, nên tập sau cũng nằm trong $U$. Ngược lại, đặt $X = \| \exists y \, \varphi[\vec{a}] \| \in U$. Với mỗi $i \in X$, chọn $b(i) \in A_i$ có $\mathfrak{A}_i \models \varphi[\vec{a}(i), b(i)]$, và với $i \notin X$, cho $b(i)$ là một phần tử bất kỳ của $A_i$. Khi đó $X \subseteq \| \varphi[\vec{a}, b] \|$, nên tập này nằm trong $U$, và theo giả thiết quy nạp $\mathfrak{A} \models \varphi[[\vec{a}], [b]]$. Vậy $\mathfrak{A} \models \exists y \, \varphi[[\vec{a}]]$.

Các trường hợp $\varphi \to \psi$, $\varphi \leftrightarrow \psi$ và $\forall y \, \varphi$ tương tự, và @exr:lsk-los-forall yêu cầu làm chúng. Câu cuối của định lý là trường hợp $n = 0$.
:::

::: lean thm:lsk-los
:::

@fig:lsk-los-step cho thấy trường hợp 5. Đó là chỗ duy nhất trong chứng minh có những lựa chọn: một nhân chứng trong mỗi cột, tức là một lần dùng tiên đề chọn.

::: figure fig:lsk-los-step {fig=f2-lsk-los-step width=0.9}
Bước cho $\exists y \, \varphi$ trong định lý Łoś. Trong mỗi cột $i$ của tập lớn $X = \| \exists y \, \varphi[\vec{a}] \|$, một nhân chứng $b(i)$ được chọn (chấm đặc). Ngoài $X$ phần tử $b(i)$ là tùy ý (chấm rỗng). Phần tử $[b]$ của siêu tích thỏa $\varphi$ cùng với $[\vec{a}]$, vì $\varphi$ đúng trong mọi cột của $X$.
:::

Với một siêu lũy thừa $\mathfrak{B}^I / U$, một câu hoặc đúng trong mọi cột hoặc không đúng trong cột nào. Vậy siêu lũy thừa thỏa đúng những câu mà $\mathfrak{B}$ thỏa. Trong @ex:lsk-ultrapower-n, siêu lũy thừa $\mathfrak{M}$ là một mô hình của $\operatorname{Th}(\mathfrak{N})$ có một phần tử nằm trên mọi số hạng số: một mô hình không chuẩn được dựng mà không cần phép suy dẫn nào và không dùng tính compact.

## Tính compact từ siêu tích

::: corollary cor:lsk-compactness-ultraproduct (Tính compact bằng siêu tích)
Cho $T$ là một tập câu, và giả sử mỗi tập con hữu hạn của $T$ có một mô hình. Khi đó một siêu tích của các mô hình của các tập con hữu hạn của $T$ là một mô hình của $T$.
:::

::: proof
Gọi $I$ là tập các tập con hữu hạn của $T$, và với mỗi $\Delta \in I$, chọn một mô hình $\mathfrak{A}_\Delta$ của $\Delta$. Với $\sigma \in T$, đặt $X_\sigma = \{\Delta \in I : \sigma \in \Delta\}$. Hữu hạn tập như vậy luôn có một phần tử chung: $\{\sigma_1, \dots, \sigma_k\} \in X_{\sigma_1} \cap \dots \cap X_{\sigma_k}$. Theo @lem:lsk-fip có một siêu lọc $U$ trên $I$ chứa mỗi $X_\sigma$. Đặt $\mathfrak{A} = \prod_{\Delta \in I} \mathfrak{A}_\Delta / U$. Với $\sigma \in T$ và $\Delta \in X_\sigma$, $\mathfrak{A}_\Delta$ là một mô hình của $\Delta$, nên $\mathfrak{A}_\Delta \models \sigma$. Vậy $\{\Delta : \mathfrak{A}_\Delta \models \sigma\}$ chứa $X_\sigma$ và nằm trong $U$. Theo @thm:lsk-los, $\mathfrak{A} \models \sigma$.
:::

Chứng minh này không dùng phép suy dẫn nào, và nó đúng với ngôn ngữ có cỡ bất kỳ. Đây là chứng minh tính compact trong Mathlib. Nó dùng bổ đề siêu lọc ở chỗ chứng minh thứ nhất dùng định lý đầy đủ.

## Nhìn xa hơn: các số vô cùng bé

Cho $\mathfrak{R}$ là trường sắp thứ tự các số thực trong ngôn ngữ $\{0, 1, +, -, \cdot, <\}$, và cho $U$ là một siêu lọc không chính trên $\mathbb{N}$. Siêu lũy thừa $\mathfrak{R}^{\mathbb{N}} / U$ thỏa mỗi câu mà $\mathfrak{R}$ thỏa. Vậy nó là một trường sắp thứ tự, mỗi phần tử dương của nó có căn bậc hai, và mỗi đa thức bậc lẻ có một nghiệm trong nó. Phần tử $\varepsilon = [(1, \tfrac{1}{2}, \tfrac{1}{3}, \dots)]$ dương. Với mỗi số thực $r > 0$, tập các cột $i$ có $\tfrac{1}{i + 1} < r$ có phần bù hữu hạn, nên $\varepsilon$ nằm dưới lớp của dãy hằng $r$. Vậy $\varepsilon$ là một số dương vô cùng bé. Giải tích với những số như vậy, thay cho giới hạn, là chủ đề của giải tích không chuẩn. N3 Giải tích thực có một phần nhìn xa hơn về nó.

::: check chk:lsk-ultraproducts
1. Cho $I = \{0, 1, 2\}$. Chỉ ra rằng mỗi siêu lọc trên $I$ đều là siêu lọc chính.
2. Trong @ex:lsk-ultrapower-n, $[(0, 1, 0, 1, 0, 1, \dots)]$ bằng $\bar{0}^{\mathfrak{M}}$ hay bằng $\bar{1}^{\mathfrak{M}}$? Câu nào đúng trong $\mathfrak{N}$ buộc nó phải bằng một trong hai?
3. Trong chứng minh của @cor:lsk-compactness-ultraproduct, tại sao ta không thể lấy $U$ là siêu lọc chính của một tập con hữu hạn $\Delta$?
:::
