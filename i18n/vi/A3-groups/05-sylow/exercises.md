---
title: Bài tập
source: content/A3-groups/05-sylow/exercises.md
source_hash: "f51cb7bb"
translator: agent
reviewed_by: ""
---

::: exercise exr:syl-small-groups {level=1}
Với mỗi nhóm sau, tìm tất cả các nhóm con Sylow của nó ứng với mỗi số nguyên tố chia hết cấp của nhóm, và kiểm tra @thm:syl-third.

1. $S_3$.
2. $D_5$.
3. $\mathbb{Z}/12$.
:::

::: exercise exr:syl-admissible-orders {level=1}
Liệt kê các giá trị của $n_p$ mà @thm:syl-third cho phép, với mỗi số nguyên tố $p$ chia hết cấp. Cho biết những nhóm con Sylow nào bắt buộc phải chuẩn tắc.

1. Một nhóm cấp 20.
2. Một nhóm cấp 42.
3. Một nhóm cấp 63.
4. Một nhóm cấp 100.
:::

::: exercise exr:syl-gl2-f2 {level=1}
Nhóm $\mathrm{GL}_2(\mathbb{F}_2)$ có cấp 6. Tìm các 2-nhóm con Sylow và 3-nhóm con Sylow của nó, dưới dạng các tập ma trận. Nhóm con nào trong số đó là $U_2(\mathbb{F}_2)$?
:::

::: exercise exr:syl-order-45 {level=1}
Cho $G$ là một nhóm cấp 45. Chứng minh rằng $n_3 = n_5 = 1$, do đó cả hai nhóm con Sylow đều chuẩn tắc.
:::

::: exercise exr:syl-pq-examples {level=2}
1. Chứng minh rằng mọi nhóm cấp 15, 33 hoặc 35 đều cyclic.
2. Tìm chỗ mà chứng minh của @prop:syl-order-pq-cyclic không còn đúng với cấp 21.
3. Với những số nguyên tố $q$ nào thì mọi nhóm cấp $3q$ đều cyclic?
:::

::: exercise exr:syl-not-simple-orders {level=2}
Chứng minh rằng không có nhóm nào cấp 20, 80 hoặc 105 là nhóm đơn. Với cấp 80, hãy đếm các phần tử cấp 5 khi $n_5 > 1$. Với cấp 105, hãy đếm các phần tử cấp 5 và cấp 7.
:::

::: exercise exr:syl-units {level=2}
Tìm các nhóm con Sylow của $U(13)$ và của $U(28)$, cả hai đều có cấp 12. Chứng minh rằng 2-nhóm con Sylow của một trong hai nhóm là cyclic, còn của nhóm kia thì không.
:::

::: exercise exr:syl-gl2-f3 {level=2}
Cho $G = \mathrm{GL}_2(\mathbb{F}_3)$, có cấp 48.

1. Liệt kê các phần tử của 3-nhóm con Sylow $U_2(\mathbb{F}_3)$ và của liên hợp của nó qua $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$.
2. Dùng $n_3 = 4$ để đếm các phần tử cấp 3 trong $G$.
3. @thm:syl-third cho phép những giá trị nào của $n_2$? Giá trị thực tế là 3; hãy kiểm tra rằng giá trị này được cho phép.
:::

::: exercise exr:syl-dihedral {level=2}
1. Cho $n$ lẻ và $p$ là một số nguyên tố lẻ chia hết $n$. Chứng minh rằng $p$-nhóm con Sylow của $D_n$ là chuẩn tắc, và $D_n$ có $n$ 2-nhóm con Sylow.
2. Tìm các 2-nhóm con Sylow của $D_6$, nhóm có cấp 12. Chứng minh rằng có ba nhóm con như vậy, và cho biết chuẩn hóa tử của một trong số chúng.
:::

::: exercise exr:syl-compute {level=2 compute=true}
Dùng gói `examples/A3/sylow/`.

1. Với mỗi cấp $n < 1000$ và mỗi số nguyên tố $p$ chia hết $n$, liệt kê các giá trị của $n_p$ mà @thm:syl-third cho phép. Những cấp nào dưới 1000 có nhiều giá trị được phép của $n_2$ nhất?
2. Chạy @alg:syl-sieve với cận 999. Nó để ngỏ bao nhiêu cấp? Kiểm tra rằng các cấp 60, 168, 360, 504 và 660 nằm trong số đó. Đây là cấp của các nhóm đơn không cyclic dưới 1000.
:::

::: exercise exr:syl-binomial-proof {level=3}
Bài tập này đưa ra một chứng minh thứ hai cho @lem:syl-binomial-mod-p, với $n = p^k m$ và $p \nmid m$.

1. Chứng minh rằng $\binom{n}{p^k} = m \prod_{i=1}^{p^k - 1} \frac{n - i}{p^k - i}$.
2. Cho $1 \leq i < p^k$, và cho $p^v$ là lũy thừa lớn nhất của $p$ chia hết $i$. Chứng minh rằng $p^v$ cũng là lũy thừa lớn nhất của $p$ chia hết $n - i$ và $p^k - i$.
3. Chứng minh rằng sau khi giản ước $p^v$, tử số và mẫu số của thừa số ứng với $i$ đồng dư với nhau modulo $p$ và không phải là bội của $p$.
4. Kết luận rằng $\binom{n}{p^k} \equiv m \pmod p$.
:::

::: exercise exr:syl-normalizer-overgroup {level=3}
Cho $P$ là một $p$-nhóm con Sylow của một nhóm hữu hạn $G$, và cho $H$ là một nhóm con với $N_G(P) \subseteq H$. Chứng minh rằng $N_G(H) = H$. Dùng lập luận Frattini cho $H$ bên trong $N_G(H)$. Suy ra @prop:syl-normalizer-self như một trường hợp đặc biệt.
:::

::: exercise exr:syl-p-subgroup-normalizer {level=3}
Cho $P$ là một $p$-nhóm con Sylow của $G$ và $Q$ là một $p$-nhóm con với $Q \subseteq N_G(P)$.

1. Chứng minh rằng $QP$ là một nhóm con của $G$, và cấp của nó là một lũy thừa của $p$. Dùng @prop:cos-product-formula.
2. Kết luận rằng $Q \subseteq P$.
3. Dùng phần 2 để đưa ra một chứng minh khác của $n_p \equiv 1 \pmod p$: trong tác động của $P$ lên $\operatorname{Syl}_p(G)$ bằng phép liên hợp, chứng minh rằng $P$ là điểm bất động duy nhất mà không dùng @thm:syl-second.
:::

::: exercise exr:syl-p2q {level=3}
Cho $p$ và $q$ là hai số nguyên tố phân biệt. Chứng minh rằng không có nhóm nào cấp $p^2 q$ là nhóm đơn.

1. Nếu $p > q$, chứng minh rằng $n_p = 1$.
2. Nếu $p < q$ và $n_q > 1$, chứng minh rằng $n_q = p^2$, và $q$ chia hết $p + 1$. Kết luận rằng $p = 2$ và $q = 3$.
3. Kết thúc bằng trường hợp 1 trong chứng minh của @prop:syl-not-simple.
:::

::: exercise exr:syl-a5-counts {level=3}
Cho $G$ là một nhóm đơn cấp 60.

1. Chứng minh rằng $n_5 = 6$, và đếm các phần tử cấp 5.
2. Chứng minh rằng $n_3 = 10$. Loại trừ $n_3 = 4$ bằng tác động lên các 3-nhóm con Sylow, như trong trường hợp 3 của chứng minh của @prop:syl-not-simple.
3. Chứng minh rằng $n_2 \neq 3$ theo cùng cách đó. Kiểm tra rằng $A_5$ có $n_5 = 6$ và $n_3 = 10$.
:::

::: exercise exr:syl-order-132 {level=3}
Chứng minh rằng không có nhóm nào cấp $132 = 4 \cdot 3 \cdot 11$ là nhóm đơn. Giả sử có một nhóm như vậy là nhóm đơn, rồi đếm các phần tử cấp 11 và cấp 3.
:::

::: exercise exr:syl-sylow-1872 {level=4 source=sylow1872}
Sylow phát biểu các định lý của ông cho các nhóm phép thế, tức là các nhóm hoán vị của một tập hữu hạn. Ông chứng minh rằng một nhóm như vậy có cấp $p^k m$, với $p \nmid m$, có một nhóm con cấp $p^k$, rằng có $1 + jp$ nhóm con như thế với một $j \geq 0$ nào đó, và rằng chúng liên hợp với nhau.

1. Dùng định lý Cayley (@thm:act-cayley) để chứng minh rằng ba khẳng định cho các nhóm hoán vị kéo theo ba khẳng định đó cho mọi nhóm hữu hạn.
2. Cho $p$ là một số nguyên tố. Tìm số $p$-nhóm con Sylow của $S_p$. Dùng @thm:syl-third để chứng minh định lý Wilson, $(p - 1)! \equiv -1 \pmod p$.
3. Chứng minh rằng lũy thừa lớn nhất của $p$ chia hết $(p^2)!$ là $p^{p+1}$.
4. Chia $\{1, \dots, p^2\}$ thành $p$ khối, mỗi khối gồm $p$ số liên tiếp. Gọi $c_i$ là chu trình độ dài $p$ quay vòng khối $i$, và gọi $t$ là hoán vị $x \mapsto x + p$, trong đó các số được lấy modulo $p^2$ trong $\{1, \dots, p^2\}$. Chứng minh rằng nhóm sinh bởi $c_1, \dots, c_p$ và $t$ là một $p$-nhóm con Sylow của $S_{p^2}$.
:::

::: exercise exr:syl-wielandt-general {level=4 source=wielandt1959}
Chứng minh của @thm:syl-first là của Wielandt. Bài tập này mở rộng chứng minh đó. Cho $|G| = p^k m$ với $p \nmid m$, và cho $0 \leq j \leq k$.

1. Cho $n = p^k m$. Chứng minh rằng $\binom{n}{p^j} = p^{k-j} m \binom{n - 1}{p^j - 1}$, và $p$ không chia hết $\binom{n - 1}{p^j - 1}$. Dùng phần 2 của @exr:syl-binomial-proof cho $\binom{n-1}{p^j - 1} = \prod_{i=1}^{p^j - 1} \frac{n - i}{i}$.
2. Cho $G$ tác động lên các tập con kích thước $p^j$ của nó bằng phép nhân trái. Chứng minh rằng có một quỹ đạo có kích thước mà $p^{k-j+1}$ không chia hết.
3. Chứng minh rằng nhóm con ổn định của một tập con nằm trong một quỹ đạo như vậy có cấp $p^j$. Do đó $G$ có một nhóm con cấp $p^j$ với mỗi $j \leq k$.
4. Chứng minh theo một cách khác rằng một nhóm cấp $p^k$ có một nhóm con với mỗi cấp $p^j$, bằng quy nạp, dùng @prop:act-p-group-center và định lý Cauchy.
:::
