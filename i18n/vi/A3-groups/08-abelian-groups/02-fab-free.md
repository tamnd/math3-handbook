---
title: Nhóm abel tự do
source: content/A3-groups/08-abelian-groups/02-fab-free.md
source_hash: "2a7da930"
translator: agent
reviewed_by: ""
---

Các vectơ $e_1 = (1, 0)$ và $e_2 = (0, 1)$ sinh ra $\mathbb{Z}^2$, và chúng còn làm được hơn thế: mỗi phần tử của $\mathbb{Z}^2$ là một tổ hợp $x e_1 + y e_2$ theo đúng một cách. Các vectơ $u = (2, 1)$ và $v = (3, 2)$ cũng vậy. Để viết $(x, y) = a u + b v$, ta giải $2a + 3b = x$ và $a + 2b = y$, và được
$$ a = 2x - 3y, \qquad b = 2y - x , $$
là các số nguyên với mọi số nguyên $x$ và $y$. Các vectơ $(2, 1)$ và $(1, 3)$ không sinh ra $\mathbb{Z}^2$. Cùng phép tính đó cho $a = (3x - y)/5$ và $b = (2y - x)/5$, không phải là số nguyên với $(x, y) = (1, 0)$. @fig:fab-lattice-bases cho thấy ba cặp này. Hình bình hành của một cặp sinh ra $\mathbb{Z}^2$ có diện tích 1 và không chứa điểm nào khác của lưới. Hình bình hành của $(2, 1)$ và $(1, 3)$ có diện tích 5 và chứa thêm bốn điểm.

::: figure fig:fab-lattice-bases {fig=a3-fab-lattice-bases width=1.0}
Ba cặp vectơ trong $\mathbb{Z}^2$ và các hình bình hành chúng căng. (a) Cơ sở chuẩn. (b) Các vectơ $(2, 1)$ và $(3, 2)$ lập thành một cơ sở khác của $\mathbb{Z}^2$; hình bình hành của chúng có diện tích 1. (c) Các vectơ $(2, 1)$ và $(1, 3)$ căng một dàn con chỉ số 5; bốn điểm bên trong hình bình hành của chúng không phải là tổ hợp nguyên của chúng.
:::

## Cơ sở

::: definition def:fab-free-abelian (Nhóm abel tự do)
Một *cơ sở* của một nhóm abel $F$ là một danh sách $f_1, \dots, f_n$ các phần tử của $F$ sao cho mọi phần tử của $F$ là một tổ hợp $a_1 f_1 + \dots + a_n f_n$ với các số nguyên $a_i$ theo đúng một cách. Một **nhóm abel tự do** là một nhóm abel có một cơ sở hữu hạn. Ta cũng coi nhóm tầm thường là tự do, với cơ sở rỗng.
:::

::: lean def:fab-free-abelian
:::

Một danh sách $f_1, \dots, f_n$ là một cơ sở của $F$ khi và chỉ khi ánh xạ $\mathbb{Z}^n \to F$, $(a_1, \dots, a_n) \mapsto a_1 f_1 + \dots + a_n f_n$, là một đẳng cấu. Ánh xạ là toàn ánh khi các $f_i$ sinh ra $F$, và nó là đơn ánh khi tổ hợp duy nhất bằng $0$ là tổ hợp có mọi $a_i = 0$. Vậy một nhóm abel tự do có một cơ sở gồm $n$ phần tử thì đẳng cấu với $\mathbb{Z}^n$. Đây là tương tự của một [[basis|cơ sở]] của không gian vectơ (@def:basis), với số nguyên thay cho các vô hướng của một trường.

Sự tương tự này có giới hạn. Một nhóm abel tự do là không xoắn, vì $n f = 0$ với $n \neq 0$ buộc mọi hệ số của $f$ bằng $0$. Vậy $\mathbb{Z}/2$ không tự do: phần tử sinh $1$ của nó thỏa mãn $2 \cdot 1 = 0$. Trong một không gian vectơ, mọi danh sách độc lập đều mở rộng được thành một cơ sở, nhưng $2 \in \mathbb{Z}$ độc lập mà không thuộc một cơ sở nào của $\mathbb{Z}$, vì các cơ sở duy nhất của $\mathbb{Z}$ là $1$ và $-1$.

## Đổi cơ sở

Viết các vectơ $f_1, \dots, f_n$ của $\mathbb{Z}^n$ thành các hàng của một ma trận $n \times n$ $B$. Tổ hợp $a_1 f_1 + \dots + a_n f_n$ là vectơ hàng $aB$, trong đó $a = (a_1, \dots, a_n)$.

::: proposition prop:fab-unimodular (Cơ sở của $\mathbb{Z}^n$)
Các hàng của một ma trận số nguyên $n \times n$ $B$ lập thành một cơ sở của $\mathbb{Z}^n$ khi và chỉ khi $\det B = \pm 1$.
:::

::: proof
Giả sử các hàng lập thành một cơ sở. Mỗi $e_i$ là một tổ hợp nguyên của các hàng, nên có một ma trận số nguyên $C$ với $CB = I$. Theo quy tắc tích (@thm:det-product), $\det C \cdot \det B = 1$. Cả hai thừa số là số nguyên, nên $\det B = \pm 1$.

Ngược lại, giả sử $\det B = \pm 1$. Theo @prop:adjugate, $B^{-1} = (\det B)^{-1} \operatorname{adj} B = \pm \operatorname{adj} B$. Ma trận phụ hợp gồm các phần bù đại số của $B$, là các số nguyên. Vậy $C = B^{-1}$ là một ma trận số nguyên. Mỗi $x \in \mathbb{Z}^n$ là $x = (xC) B$, một tổ hợp nguyên của các hàng với các hệ số $xC$. Tổ hợp này duy nhất, vì $aB = a'B$ cho $a = a'$ sau khi nhân với $C$.
:::

::: lean prop:fab-unimodular
:::

Một ma trận vuông số nguyên có định thức $\pm 1$ được gọi là *unimodular*. Các ma trận này lập thành một nhóm với phép nhân, $\mathrm{GL}_n(\mathbb{Z})$, vì nghịch đảo của một ma trận như vậy lại là một ma trận số nguyên có định thức $\pm 1$. Với $u = (2, 1)$ và $v = (3, 2)$, định thức là $2 \cdot 2 - 1 \cdot 3 = 1$, và công thức cho $a$ và $b$ ở đầu mục chính là ma trận nghịch đảo. Với $(2, 1)$ và $(1, 3)$, định thức là $5$.

## Hạng

Nhóm $\mathbb{Z}^2$ có các cơ sở gồm hai phần tử, và mọi cơ sở của nó dường như đều có hai phần tử. Với không gian vectơ, đây là tính bất biến của số chiều. Trên $\mathbb{Z}$, ta đưa về một phép đếm.

::: theorem thm:fab-rank-invariant (Hạng được định nghĩa tốt)
Nếu $\mathbb{Z}^m \cong \mathbb{Z}^n$, thì $m = n$. Vậy hai cơ sở bất kỳ của một nhóm abel tự do có cùng số phần tử.
:::

::: proof
Cho $\varphi \colon \mathbb{Z}^m \to \mathbb{Z}^n$ là một đẳng cấu. Nó biến $2\mathbb{Z}^m$, tập các phần tử gấp đôi $2x$, lên $2\mathbb{Z}^n$, vì $\varphi(2x) = 2\varphi(x)$ và $\varphi$ là toàn ánh. Vậy $\varphi$ cảm sinh một đẳng cấu
$$ \mathbb{Z}^m / 2\mathbb{Z}^m \to \mathbb{Z}^n / 2\mathbb{Z}^n . $$
Một vectơ của $\mathbb{Z}^m$ nằm trong $2\mathbb{Z}^m$ khi và chỉ khi mọi tọa độ của nó đều chẵn. Vậy hai vectơ nằm trong cùng một lớp kề khi các tọa độ của chúng bằng nhau modulo 2, và nhóm thương có $2^m$ phần tử. Tương tự, nhóm thương thứ hai có $2^n$ phần tử. Do đó $2^m = 2^n$ và $m = n$.
:::

::: lean thm:fab-rank-invariant
:::

::: definition def:fab-rank (Hạng)
**Hạng** của một nhóm abel tự do $F$ là số phần tử của một cơ sở của $F$. Theo @thm:fab-rank-invariant, nó không phụ thuộc vào cơ sở.
:::

::: lean def:fab-rank
:::

## Nhóm con của nhóm tự do

Trong một không gian vectơ $n$ chiều, mọi không gian con có số chiều không quá $n$. Điều tương tự cũng đúng với các nhóm con của $\mathbb{Z}^n$, với một chứng minh mới, vì ta không thể chia.

::: theorem thm:fab-subgroup-free (Nhóm con của $\mathbb{Z}^n$)
Mọi nhóm con $H$ của $\mathbb{Z}^n$ đều tự do có hạng không quá $n$.
:::

::: proof
Ta quy nạp theo $n$. Với $n = 0$, nhóm $\mathbb{Z}^0$ tầm thường, và $H$ cũng vậy.

Cho $n \geq 1$, và cho $\pi \colon \mathbb{Z}^n \to \mathbb{Z}$ biến một vectơ thành tọa độ cuối của nó. Ảnh $\pi(H)$ là một nhóm con của $\mathbb{Z}$, nên $\pi(H) = d\mathbb{Z}$ với một số nguyên $d \geq 0$, theo @thm:cos-subgroups-of-z. Hạt nhân $H' = \{ h \in H : \pi(h) = 0 \}$ là một nhóm con của bản sao $\mathbb{Z}^{n-1} \times \{0\}$ của $\mathbb{Z}^{n-1}$. Theo giả thiết quy nạp, $H'$ có một cơ sở $h_1, \dots, h_k$ với $k \leq n - 1$.

Nếu $d = 0$, thì $H = H'$ và ta đã xong. Ngược lại, chọn $h \in H$ với $\pi(h) = d$. Ta chứng tỏ rằng $h_1, \dots, h_k, h$ là một cơ sở của $H$. Cho $x \in H$. Khi đó $\pi(x) = cd$ với một số nguyên $c$, nên $x - ch$ nằm trong $H$ và có tọa độ cuối bằng $0$. Vậy $x - ch \in H'$, và $x - ch = a_1 h_1 + \dots + a_k h_k$. Điều này viết $x$ thành một tổ hợp. Về tính duy nhất, giả sử $a_1 h_1 + \dots + a_k h_k + ch = 0$. Áp dụng $\pi$: $cd = 0$, nên $c = 0$. Khi đó $a_1 = \dots = a_k = 0$, vì các $h_i$ lập thành một cơ sở của $H'$. Vậy $H$ tự do có hạng $k + 1 \leq n$.
:::

::: lean thm:fab-subgroup-free
:::

Chứng minh này là một dạng của phép đưa về dạng bậc thang. Trong cơ sở mà nó xây dựng, phần tử khác không cuối cùng của mỗi vectơ nằm xa hơn về bên phải so với vectơ đứng trước. Có hai điều cần lưu ý. Một nhóm con hạng $n$ không nhất thiết là toàn bộ $\mathbb{Z}^n$; nhóm con $2\mathbb{Z}$ của $\mathbb{Z}$ có hạng 1. Và một cơ sở của $H$ không nhất thiết mở rộng được thành một cơ sở của $\mathbb{Z}^n$. @sec:fab-structure tìm một cơ sở của $\mathbb{Z}^n$ và một cơ sở của $H$ khớp với nhau.

::: corollary cor:fab-subgroup-fg (Nhóm con là hữu hạn sinh)
Mọi nhóm con của một nhóm abel hữu hạn sinh đều hữu hạn sinh.
:::

::: proof
Cho $G$ được sinh bởi $n$ phần tử, cho $\varphi \colon \mathbb{Z}^n \to G$ là ánh xạ của @prop:fab-quotient-of-zn, và cho $H \leq G$. Nghịch ảnh $\varphi^{-1}(H)$ là một nhóm con của $\mathbb{Z}^n$, nên nó có một cơ sở hữu hạn theo @thm:fab-subgroup-free. Ảnh của các vectơ cơ sở sinh ra $\varphi(\varphi^{-1}(H)) = H$, vì $\varphi$ là toàn ánh.
:::

::: lean cor:fab-subgroup-fg
:::

::: check chk:fab-free
1. Các hàng của $\begin{pmatrix} 3 & 5 \\ 4 & 7 \end{pmatrix}$ có lập thành một cơ sở của $\mathbb{Z}^2$ không? Viết $(1, 0)$ thành một tổ hợp của chúng.
2. Chứng tỏ rằng $\mathbb{Z}/3$ không có cơ sở.
3. Cho $H = \{(x, y) \in \mathbb{Z}^2 : x + y \text{ is even}\}$. Làm theo chứng minh của @thm:fab-subgroup-free để tìm một cơ sở của $H$.
:::
