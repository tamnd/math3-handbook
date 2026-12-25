---
title: Định lý nhỏ Wedderburn
source: content/A6-modules/13-central-simple-algebras/06-csa-little-wedderburn.md
source_hash: "78cc5704"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{R}$ có một đại số chia không giao hoán, đó là các quaternion. Trên một trường hữu hạn thì không có. Mục này chứng minh điều đó hai lần, bằng phương trình lớp và bằng các trường con tối đại, rồi phân rã mỗi đại số quaternion trên $\mathbb{F}_p$ bằng một thuật toán.

::: theorem thm:csa-little-wedderburn (Định lý nhỏ Wedderburn)
Mọi vành chia hữu hạn đều giao hoán, nên nó là một trường.
:::

::: lean thm:csa-little-wedderburn
:::

Đây là **định lý nhỏ Wedderburn** [@wedderburn1905]. A4 đã đưa ra một chứng minh có hướng dẫn ở @exr:rng-wedderburn, và chứng minh dưới đây đi theo cùng con đường đó.

## Chứng minh bằng phép đếm

Cho $D$ là một vành chia hữu hạn có tâm $Z$. Khi đó $Z$ là một trường có $q \geq 2$ phần tử, và $D$ là một không gian vectơ trên $Z$ có số chiều $n$ nào đó, nên $|D| = q^n$. Với $x \in D$, tâm hóa tử $C_D(x) = \{ y \in D : xy = yx \}$ là một vành chia chứa $Z$, nên $|C_D(x)| = q^{d}$ với một $d = d(x)$ nào đó. Nếu $x \notin Z$, thì $C_D(x)$ chứa $Z$ và $x$, nên $d > 1$. Ngoài ra $d < n$, vì $x$ không nằm trong tâm.

**Bước 1: $d$ chia hết $n$.** Vành $D$ là một không gian vectơ trái trên vành chia $C_D(x)$, có số chiều $e$ nào đó. Vậy $q^n = (q^d)^e$, và $n = de$.

**Bước 2: phương trình lớp.** Áp dụng @thm:act-class-equation cho nhóm $G = D^\times$. Tâm của nó là $Z^\times$, có $q - 1$ phần tử, và tâm hóa tử của $x$ trong $G$ là $C_D(x)^\times$. Vậy
$$ q^n - 1 = (q - 1) + \sum_{i=1}^{m} \frac{q^n - 1}{q^{d_i} - 1} , $$ {#eq:csa-class-equation}
trong đó mỗi $d_i$ chia hết $n$ và $1 < d_i < n$.

**Bước 3: một đa thức chia hết mọi số hạng.** Với $n \geq 1$ đặt
$$ \Phi_n(t) = \prod_{\zeta} (t - \zeta) , $$
là tích trên các số phức $\zeta$ có cấp đúng bằng $n$ đối với phép nhân. Mỗi nghiệm của $t^n - 1$ có cấp chia hết $n$, nên $t^n - 1 = \prod_{e \mid n} \Phi_e(t)$. Bằng quy nạp theo $n$, $\Phi_n$ có hệ số nguyên: nó là $t^n - 1$ chia cho đa thức nguyên monic $\prod_{e \mid n,\, e < n} \Phi_e$, và phép chia có dư cho một đa thức monic không ra khỏi $\mathbb{Z}[t]$. Với một số nguyên tố $p$, $\Phi_p(t) = t^{p-1} + \dots + t + 1$, như trong @prop:irrt-cyclotomic-prime.

Cho $d \mid n$ với $d < n$. Các nhân tử $\Phi_e$ của $t^d - 1$ có $e \mid d$, nên chúng xuất hiện trong số các nhân tử của $t^n - 1$ khác $\Phi_n$. Do đó
$$ \frac{t^n - 1}{t^d - 1} = \Phi_n(t) \cdot \prod_{e \mid n,\ e \nmid d,\ e < n} \Phi_e(t) , $$
và $\Phi_n(q)$ chia hết số nguyên $(q^n - 1)/(q^d - 1)$. Nó cũng chia hết $q^n - 1$. Theo @eq:csa-class-equation, số nguyên $\Phi_n(q)$ chia hết $q - 1$.

**Bước 4: cận.** Cho $n \geq 2$, và cho $\zeta \neq 1$ có $|\zeta| = 1$. Khi đó $\operatorname{Re} \zeta < 1$, và $|q - \zeta|^2 = q^2 - 2q \operatorname{Re}\zeta + 1 > (q - 1)^2$. Vậy $|\Phi_n(q)|$ là một tích các nhân tử lớn hơn $q - 1 \geq 1$, và $|\Phi_n(q)| > q - 1$. Điều này mâu thuẫn với Bước 3. Vậy $n = 1$ và $D = Z$.

::: example ex:csa-class-equation (Một phương trình lớp không thể đúng)
Giả sử có một vành chia có tâm $\mathbb{F}_2$ và có $2^6 = 64$ phần tử. Các giá trị có thể của $d_i$ là $2$ và $3$, nên @eq:csa-class-equation sẽ có dạng $63 = 1 + 21a + 9b$ với các số nguyên $a, b \geq 0$. Ở đây $\Phi_6(t) = t^2 - t + 1$ và $\Phi_6(2) = 3$. Số $3$ chia hết $63$, $21$ và $9$, nên nó sẽ chia hết $1$. Không có vành nào như vậy.
:::

@fig:csa-class-equation so sánh $|\Phi_n(q)|$ với $q - 1$ khi $q = 2, 3$ và $n$ nhỏ.

::: figure fig:csa-class-equation {fig=a6-csa-class-equation width=0.95}
Các giá trị $\Phi_n(q)$ với $n = 2, \dots, 6$, với $q = 2$ ở bên trái và $q = 3$ ở bên phải, trên thang lôgarit. Đường nét đứt là $q - 1$. Mỗi giá trị nằm trên đường đó: với $q = 2$ các giá trị là $3, 7, 5, 31, 3$, và với $q = 3$ chúng là $4, 13, 10, 121, 7$.
:::

## Chứng minh bằng các trường con tối đại

Cho $D$ và $Z = \mathbb{F}_q$ như trên. Theo @prop:csa-dimension-square, $\dim_Z D = n^2$. Mỗi $x \in D$ nằm trong một trường con tối đại, vì $Z[x]$ là một trường (như trong chứng minh của @prop:csa-maximal-subfield) và một trường con có số chiều lớn nhất chứa nó là tối đại. Mỗi trường con tối đại $K$ có $[K : Z] = n$ theo @prop:csa-maximal-subfield. Vậy hai trường con tối đại bất kỳ, $K$ và $K'$, đều là trường phân rã của $t^{q^n} - t$ trên $Z$, và chúng đẳng cấu với nhau trên $Z$. Theo @thm:csa-skolem-noether, $K' = uKu^{-1}$ với một phần tử khả nghịch $u$. Vậy nhóm $G = D^\times$ là hợp của các liên hợp của nhóm con $H = K^\times$ của nó.

Nếu $n \geq 2$, thì $H$ có chỉ số $m \geq 2$ nào đó trong $G$. Liên hợp $uHu^{-1}$ chỉ phụ thuộc vào lớp kề $uH$, nên có nhiều nhất $m$ liên hợp, mỗi liên hợp có $|H|$ phần tử, và tất cả đều chứa $1$. Hợp của chúng có nhiều nhất $m(|H| - 1) + 1 = |G| - m + 1 < |G|$ phần tử, mâu thuẫn. Vậy $n = 1$ và $D = Z$.

## Nhóm Brauer của một trường hữu hạn

Một đại số chia tâm trên $\mathbb{F}_q$ là một vành chia hữu hạn, nên nó là một trường theo @thm:csa-little-wedderburn, và nó bằng tâm $\mathbb{F}_q$ của nó. Do đó
$$ \operatorname{Br}(\mathbb{F}_q) = 0 , $$
và mọi đại số đơn tâm trên $\mathbb{F}_q$ là một vành ma trận $M_n(\mathbb{F}_q)$. Với $q = p$ lẻ, mỗi $(a, b)_{\mathbb{F}_p}$ là $M_2(\mathbb{F}_p)$. Chuẩn của $x + yi + j$ là $x^2 - ay^2 - b$ theo @eq:csa-norm. Các bình phương $x^2$ với $x \in \mathbb{F}_p$ nhận $(p + 1)/2$ giá trị, và các phần tử $b + ay^2$ cũng vậy. Vì $(p + 1)/2 + (p + 1)/2 > p$, hai tập này giao nhau, và chuẩn có một không điểm. Thuật toán sau biến nó thành các ma trận.

::: algorithm alg:csa-split (Phân rã một đại số quaternion trên một trường nguyên tố) {lean="none: phương pháp cần một nghiệm của một phương trình bậc hai trên một trường nguyên tố và các ma trận cụ thể thỏa các hệ thức quaternion, một phép tính dài mà Lean chưa có"}
Đầu vào: một số nguyên tố lẻ $p$ và $a, b \in \mathbb{F}_p$ với $a, b \neq 0$. Đầu ra: $x, y \in \mathbb{F}_p$ với $x^2 - ay^2 = b$, và các ma trận $I, J \in M_2(\mathbb{F}_p)$ cho một đẳng cấu $(a, b)_{\mathbb{F}_p} \to M_2(\mathbb{F}_p)$ với $i \mapsto I$, $j \mapsto J$.

1. với $x = 0, 1, \dots, p - 1$ và $y = 0, 1, \dots, p - 1$: dừng ở cặp đầu tiên có $x^2 - ay^2 = b$
2. đặt $I = \begin{bmatrix} 0 & a \\ 1 & 0 \end{bmatrix}$ và $J = \begin{bmatrix} x & -ay \\ y & -x \end{bmatrix}$
3. kiểm tra $I^2 = a$, $J^2 = b$ và $IJ = -JI$; trả về $x, y, I, J$
:::

Bước 1 kết thúc nhờ lập luận đếm ở trên, sau nhiều nhất $p^2$ lần thử. Ở bước 2, $J^2 = (x^2 - ay^2) \cdot 1 = b$, và $IJ = \begin{bmatrix} ay & -ax \\ x & -ay \end{bmatrix} = -JI$. Vậy @lem:csa-quaternion-maps cho ánh xạ, và nó là đơn ánh theo @prop:csa-quaternion-simple. Với $a = b = -1$ các ma trận là các ma trận của @eq:csa-fp-matrices. Hàm `Split` của `examples/A6/quaternion` làm theo thuật toán này.

Các phép thử của nó chạy hàm với mỗi số nguyên tố lẻ $p < 60$ và nhiều cặp $a, b$, và đưa cho bước kiểm tra của nó một $I$ sai, một $J$ sai và một không điểm sai, để thấy từng phép thử của bước kiểm tra thất bại. @exr:csa-compute-split yêu cầu lập bảng các không điểm với $p < 50$.

::: check chk:csa-little-wedderburn
1. Tìm $\Phi_4(t)$ và $\Phi_4(3)$.
2. Viết phương trình lớp @eq:csa-class-equation mà một vành chia có tâm $\mathbb{F}_3$ và số chiều $4$ sẽ có, và chứng tỏ rằng nó không đúng.
3. Tìm $x, y \in \mathbb{F}_5$ với $x^2 - 2y^2 = 3$.
:::
