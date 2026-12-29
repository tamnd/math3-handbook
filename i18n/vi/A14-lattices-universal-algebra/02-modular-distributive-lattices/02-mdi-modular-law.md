---
title: "Luật môđula"
source: content/A14-lattices-universal-algebra/02-modular-distributive-lattices/02-mdi-modular-law.md
source_hash: "e8b28fdb"
translator: agent
reviewed_by: ""
---

Mục này đặt tên cho hai luật của chương. Mục chứng minh rằng các dàn của @sec:mdi-opening thỏa mãn luật yếu hơn. Sau đó mục giới thiệu hai dàn có năm phần tử không thỏa mãn các luật đó.

## Dàn môđula và dàn phân phối

Trong mỗi dàn, $x \le z$ kéo theo
$$ x \vee (y \wedge z) \le (x \vee y) \wedge z . $$ {#eq:mdi-modular-inequality}
Thật vậy, $x$ nằm dưới $x \vee y$ và dưới $z$, còn $y \wedge z$ nằm dưới $y \le x \vee y$ và dưới $z$. Vậy cả hai số hạng của vế trái đều nằm dưới vế phải.

::: definition def:mdi-modular (Dàn môđula) {lean="none: Mathlib has IsModularLattice, with the field sup_inf_le_assoc_of_le, at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Một dàn $L$ là *môđula* khi $x \le z$ kéo theo $x \vee (y \wedge z) = (x \vee y) \wedge z$ với mọi $x, y, z \in L$.
:::

Lấy đối ngẫu của luật môđula: đổi chỗ $\vee$ và $\wedge$, và đảo ngược thứ tự. Kết quả là chính luật đó, với hai tên $x$ và $z$ đổi chỗ cho nhau. Vậy đối ngẫu của một dàn môđula là môđula. Một dàn con của một dàn môđula là môđula, vì luật chỉ nói về hội, giao và thứ tự.

::: definition def:mdi-distributive (Dàn phân phối) {lean="none: Mathlib has the class DistribLattice at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Một dàn $L$ là *phân phối* khi với mọi $x, y, z \in L$
$$ x \wedge (y \vee z) = (x \wedge y) \vee (x \wedge z) . $$ {#eq:mdi-d1}
:::

::: proposition prop:mdi-distributive-dual (Hai luật phân phối) {lean="none: Mathlib proves the two laws from one in DistribLattice.ofInfSupLe at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Một dàn thỏa mãn @eq:mdi-d1 với mọi $x, y, z$ khi và chỉ khi nó thỏa mãn $x \vee (y \wedge z) = (x \vee y) \wedge (x \vee z)$ với mọi $x, y, z$. Mỗi dàn phân phối là môđula.
:::

::: proof
Giả sử dàn thỏa mãn @eq:mdi-d1. Ta áp dụng luật này hai lần, cùng với luật hấp thụ và luật kết hợp:
$$ \begin{aligned} (x \vee y) \wedge (x \vee z) &= ((x \vee y) \wedge x) \vee ((x \vee y) \wedge z) = x \vee (x \wedge z) \vee (y \wedge z) \\ &= x \vee (y \wedge z) . \end{aligned} $$
Chiều ngược lại là lập luận đối ngẫu. Bây giờ cho $L$ phân phối và $x \le z$. Theo luật thứ hai, $x \vee (y \wedge z) = (x \vee y) \wedge (x \vee z) = (x \vee y) \wedge z$.
:::

Đây là con đường của Burris và Sankappanavar [@burrissankappanavar1981, Theorems I.3.2 and I.3.4]. Các xích, các ước của một số và các tập con của một tập lập thành các dàn phân phối (@exr:mdi-chain, @exr:mdi-divisors).

## Ngũ giác và hình thoi

*Ngũ giác* $N_5$ có các phần tử $0 < a < b < 1$ và một phần tử thứ năm $c$ với $a \wedge c = b \wedge c = 0$ và $a \vee c = b \vee c = 1$. *Hình thoi* $M_3$ có một phần tử nhỏ nhất $0$, một phần tử lớn nhất $1$, và ba phần tử $a$, $b$, $c$ nằm giữa hai phần tử đó. Hai phần tử bất kỳ trong $a$, $b$, $c$ có giao là $0$ và hội là $1$. @fig:mdi-n5-m3 vẽ cả hai dàn. Burris và Sankappanavar viết $M_5$ cho hình thoi [@burrissankappanavar1981, Section I.3]. Cuốn sách này viết $M_3$, theo ba phần tử ở giữa của dàn.

::: figure fig:mdi-n5-m3 {fig=a14-mdi-n5-m3 width=0.6}
Trái: ngũ giác $N_5$, dàn này không môđula. Phải: hình thoi $M_3$, dàn này môđula nhưng không phân phối.
:::

Ngũ giác không môđula: $a \le b$, nhưng $a \vee (c \wedge b) = a$ và $(a \vee c) \wedge b = b$.

Hình thoi là môđula. Cho $x \le z$ trong $M_3$, và cho $y \in M_3$. Nếu $x = z$, thì cả hai vế của luật đều bằng $x$, theo luật hấp thụ:
$$ x \vee (y \wedge x) = x , \qquad (x \vee y) \wedge x = x . $$
Nếu $x < z$, thì $x = 0$ hoặc $z = 1$, vì phần tử duy nhất nằm thực sự trên một nguyên tử là $1$. Với $x = 0$, hai vế là
$$ 0 \vee (y \wedge z) = y \wedge z , \qquad (0 \vee y) \wedge z = y \wedge z . $$
Với $z = 1$, hai vế là
$$ x \vee (y \wedge 1) = x \vee y , \qquad (x \vee y) \wedge 1 = x \vee y . $$
Hình thoi không phân phối: $a \wedge (b \vee c) = a$, còn $(a \wedge b) \vee (a \wedge c) = 0$.

::: example ex:mdi-klein (Các nhóm con của nhóm bốn Klein)
Nhóm bốn Klein $V = \{1, u, v, uv\}$ có ba nhóm con cấp $2$: $\langle u \rangle$, $\langle v \rangle$ và $\langle uv \rangle$. Hai nhóm con bất kỳ trong số đó có giao là $1$ và sinh ra $V$. Vậy dàn các nhóm con của $V$ là $M_3$. Vì $V$ là nhóm abel, các nhóm con này chuẩn tắc. Vậy dàn các nhóm con chuẩn tắc của một nhóm không nhất thiết phân phối. Burris và Sankappanavar yêu cầu tìm dàn này trong một bài tập [@burrissankappanavar1981, Section I.3, Exercise 5]. Phép thử của gói tìm được năm nhóm con và kiểm tra rằng chúng lập thành $M_3$.
:::

Dàn các nhóm con chuẩn tắc luôn môđula, như ta chứng minh ngay sau đây.

## Dàn môđula từ đại số

::: proposition prop:mdi-modular-examples (Dàn môđula trong đại số) {lean="none: Mathlib has instances of IsModularLattice for Submodule and for the subgroups of a commutative group at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Mỗi họ sau đây, sắp thứ tự theo quan hệ bao hàm, là một dàn môđula:

1. các nhóm con chuẩn tắc của một nhóm;
2. các nhóm con của một nhóm abel;
3. các môđun con của một môđun trên một vành;
4. các iđêan của một vành.
:::

::: proof
Cho $G$ là một nhóm, và cho $\mathcal{S}$ là một tập các nhóm con của $G$ sao cho $H \cap K \in \mathcal{S}$ và $HK \in \mathcal{S}$ với mọi $H, K \in \mathcal{S}$. Mỗi nhóm con chứa $H$ và $K$ thì chứa $HK$. Vậy $HK$ là hội của $H$ và $K$ trong $\mathcal{S}$, và $H \cap K$ là giao của chúng. Vậy $\mathcal{S}$ là một dàn, và @eq:mdi-normal-law là luật môđula trong $\mathcal{S}$.

Còn phải kiểm tra các điều kiện trên $\mathcal{S}$. Với phần 1, nếu $N$ và $K$ chuẩn tắc, thì $NK$ là một nhóm con, vì $nk \, n'k' = n (kn'k^{-1}) kk'$ và $(nk)^{-1} = k^{-1}n^{-1} = (k^{-1}n^{-1}k)k^{-1}$. Nhóm con này chuẩn tắc, vì $g \, nk \, g^{-1} = (gng^{-1})(gkg^{-1})$. Giao của các nhóm con chuẩn tắc là một nhóm con chuẩn tắc. Phần 2 suy ra từ đó, vì mỗi nhóm con của một nhóm abel là chuẩn tắc. Với phần 3, các môđun con là các nhóm con của nhóm abel $(M, +)$, và $N + P$ và $N \cap P$ là các môđun con khi $N$ và $P$ là các môđun con. Với phần 4, các iđêan là các nhóm con của $(R, +)$, và tổng và giao của hai iđêan là các iđêan (@prop:rng-ideal-operations).
:::

::: check chk:mdi-modular-law

1. Chứng minh rằng đối ngẫu của $N_5$ đẳng cấu với $N_5$.
2. Tìm ba không gian con của $\mathbb{R}^2$ lập thành một dàn con đẳng cấu với $M_3$.
:::
