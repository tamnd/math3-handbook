---
title: Đa thức bậc bốn
source: content/A5-galois-theory/10-computing-galois-groups/03-cgal-quartics.md
source_hash: "b4ea0cd6"
translator: agent
reviewed_by: ""
---

Nhóm của một đa thức bậc bốn bất khả quy là một nhóm con bắc cầu của $S_4$. Có nhiều nhóm như vậy hơn ở bậc 3, và riêng biệt thức không phân biệt được chúng. Một đa thức thứ hai, giải thức bậc ba, làm phần việc còn lại.

## Các nhóm con bắc cầu của S4

Đánh số các nghiệm là $1, 2, 3, 4$. Trong chương này, $V_4$ là nhóm bốn Klein (@def:grp-klein-four) gồm các tích hai chuyển vị rời nhau, $V_4 = \{e, (12)(34), (13)(24), (14)(23)\}$. Nó là một nhóm con chuẩn tắc của $S_4$, vì phép liên hợp giữ nguyên kiểu chu trình. Nhóm nhị diện $D_4$ cấp 8 (@def:grp-dihedral) tác động lên các đỉnh của một hình vuông. Gán nhãn các đỉnh lần lượt là $1, 3, 2, 4$ quanh hình vuông. Khi đó $D_4 = \langle (1324), (12) \rangle$, và $C_4 = \langle (1324) \rangle$ là nhóm con các phép quay của nó.

::: proposition prop:cgal-transitive-s4 (Các nhóm con bắc cầu của S4) {lean="none: phát biểu là một phân loại các nhóm con của S_4 sai khác liên hợp, một phép tính được để lại cho một lượt sau"}
Một nhóm con bắc cầu của $S_4$ liên hợp với đúng một trong các nhóm
$$ S_4 \ (24), \quad A_4 \ (12), \quad D_4 \ (8), \quad C_4 \ (4), \quad V_4 \ (4) . $$
$S_4$, $A_4$ và $V_4$ chuẩn tắc trong $S_4$. Mỗi nhóm $D_4$ và $C_4$ có ba liên hợp.
:::

::: proof
Cho $H$ bắc cầu. Quỹ đạo của 1 có 4 phần tử, nên $4$ chia hết $\lvert H\rvert$ theo định lý quỹ đạo-nhóm con ổn định, và $\lvert H\rvert \in \{4, 8, 12, 24\}$.

Cấp 24 cho $S_4$. Một nhóm con cấp 12 có chỉ số 2, nên nó chuẩn tắc và chứa bình phương của mọi phần tử. Bình phương của một 3-chu trình là một 3-chu trình, và tám 3-chu trình sinh ra $A_4$, nên nhóm con đó là $A_4$. Một nhóm con cấp 8 là một 2-nhóm con Sylow. Các nhóm này liên hợp với nhau, và $D_4$ là một trong số đó, với ba liên hợp giữ nguyên các cách ghép cặp $\{12 \mid 34\}$, $\{13 \mid 24\}$ và $\{14 \mid 23\}$.

Cấp 4 cho một nhóm cyclic hoặc một nhóm bốn Klein. Một nhóm con cyclic cấp 4 được sinh bởi một 4-chu trình. Mỗi 4-chu trình là bắc cầu, và sáu 4-chu trình cho ba nhóm con, là các liên hợp của $C_4$. Trong một nhóm bốn Klein, các phần tử cấp 2 giao hoán với nhau. Hai chuyển vị giao hoán đúng khi chúng rời nhau, và một chuyển vị chỉ giao hoán với một tích hai chuyển vị, là tích chứa nó. Vậy các nhóm bốn Klein là $V_4$ và ba nhóm $\langle (ab), (cd) \rangle$. Mỗi nhóm trong ba nhóm sau có hai quỹ đạo $\{a, b\}$ và $\{c, d\}$, nên chỉ $V_4$ là bắc cầu.
:::

## Giải thức bậc ba

Ba cách ghép cặp các nghiệm cho ba phần tử của trường phân rã.

::: definition def:cgal-resolvent-cubic (Giải thức bậc ba)
Cho $f = x^4 + ax^3 + bx^2 + cx + d \in K[x]$ có các nghiệm $\alpha_1, \dots, \alpha_4$. Đặt
$$ \theta_1 = \alpha_1\alpha_2 + \alpha_3\alpha_4, \qquad \theta_2 = \alpha_1\alpha_3 + \alpha_2\alpha_4, \qquad \theta_3 = \alpha_1\alpha_4 + \alpha_2\alpha_3 . $$
**Giải thức bậc ba** của $f$ là $R = (x - \theta_1)(x - \theta_2)(x - \theta_3)$.
:::

::: lean def:cgal-resolvent-cubic
:::

Một hoán vị các nghiệm hoán vị ba cách ghép cặp, nên nó hoán vị các $\theta_i$. Vậy các hệ số của $R$ đối xứng theo các nghiệm, và theo @cor:splf-symmetric-roots, chúng nằm trong $K$. Khai triển chúng theo các đa thức đối xứng sơ cấp, ta được
$$ R = x^3 - bx^2 + (ac - 4d)x - (a^2d - 4bd + c^2) . $$
Với $x^4 + px^2 + qx + r$, đây là $x^3 - px^2 - 4rx + 4pr - q^2$. @exr:kumm-lagrange-quartic của Chương 8 đã gặp chính đa thức bậc ba này, với cùng các nghiệm, ở đó được viết là $p - \theta_i$ với các $\theta_i$ của @thm:kumm-quartic.

::: theorem thm:cgal-quartic (Nhóm của một đa thức bậc bốn) {lean="none: phép phân trường hợp theo giải thức bậc ba cần các nhóm con bắc cầu của S_4, và chứng minh được để lại cho một lượt sau"}
Cho $K$ có đặc số 0, và cho $f \in K[x]$ là một đa thức bậc bốn monic bất khả quy với biệt thức $\Delta$, giải thức bậc ba $R$ và nhóm $G$. Khi đó $R$ có các nghiệm phân biệt, $\Delta(R) = \Delta$, và:

1. nếu $R$ không có nghiệm trong $K$ thì $G = A_4$ khi $\Delta$ là một bình phương trong $K$, và $G = S_4$ trong trường hợp còn lại;
2. nếu $R$ tách thành các nhân tử tuyến tính trên $K$ thì $G = V_4$;
3. nếu $R$ có đúng một nghiệm trong $K$ thì $G$ là $D_4$ hoặc $C_4$.
:::

::: proof
Trừ các $\theta_i$ theo từng cặp, ta được
$$ \theta_1 - \theta_2 = (\alpha_1 - \alpha_4)(\alpha_2 - \alpha_3), \quad \theta_1 - \theta_3 = (\alpha_1 - \alpha_3)(\alpha_2 - \alpha_4), \quad \theta_2 - \theta_3 = (\alpha_1 - \alpha_2)(\alpha_3 - \alpha_4) . $$
Sáu nhân tử ở vế phải là sáu hiệu của các nghiệm, sai khác dấu. Vậy tích các bình phương là $\delta^2$, và $\Delta(R) = \Delta(f) \neq 0$. Đặc biệt, các $\theta_i$ phân biệt.

Mỗi $\sigma \in S_4$ hoán vị ba cách ghép cặp, và điều này cho một đồng cấu $S_4 \to S_3$. Hạt nhân của nó là $V_4$, gồm các phần tử giữ nguyên mọi cách ghép cặp. Nhóm con ổn định của cách ghép cặp $\{12 \mid 34\}$ là $D_4$. Vì các $\theta_i$ phân biệt, $\sigma \in G$ giữ cố định $\theta_1$ đúng khi $\sigma \in D_4$, và giữ cố định cả ba đúng khi $\sigma \in V_4$. Ngoài ra $G$ bắc cầu (@prop:ftgt-transitive), nên nó là một trong các nhóm của @prop:cgal-transitive-s4.

1. Một đa thức bậc ba không có nghiệm trong $K$ thì bất khả quy, nên $G$ hoán vị các $\theta_i$ một cách bắc cầu. Khi đó 3 chia hết $\lvert G\rvert$, và 4 cũng vậy, nên $\lvert G\rvert$ là 12 hoặc 24. Nhóm là $A_4$ hoặc $S_4$, và @thm:cgal-discriminant-square quyết định.
2. Mọi $\theta_i$ nằm trong $K$, nên $G$ giữ cố định cả ba, và $G \subseteq V_4$. Tính bắc cầu cho $G = V_4$.
3. Đánh số các nghiệm sao cho $\theta_1 \in K$. Khi đó $G$ giữ cố định $\theta_1$, nên $G \subseteq D_4$, và $G \not\subseteq V_4$, vì $\theta_2 \notin K$. Các nhóm con cấp 4 của $D_4$ là $C_4$, $V_4$ và $\langle (12), (34) \rangle$, và nhóm cuối không bắc cầu. Vậy $G$ là $D_4$ hoặc $C_4$.

Một đa thức bậc ba trong $K[x]$ có hai nghiệm trong $K$ thì có nghiệm thứ ba cũng trong $K$, vì tổng các nghiệm nằm trong $K$. Vậy ba trường hợp bao quát mọi $R$.
:::

Trường hợp 3 cần thêm một phép thử. Trong $C_4$, phần tử $(1324)^2 = (12)(34)$ chẵn, còn hai phần tử cấp 4 thì lẻ.

::: proposition prop:cgal-c4-d4 (Phân biệt C4 với D4) {lean="none: phép thử dựa vào phép phân trường hợp cho nhóm của một đa thức bậc bốn, phần này được để lại cho một lượt sau"}
Trong trường hợp 3 của @thm:cgal-quartic, cho $t \in K$ là nghiệm của $R$. Khi đó $\Delta$ không phải là một bình phương trong $K$. Gọi $u \in K$ là tốt nếu $u = 0$, hoặc $u$ là một bình phương trong $K$, hoặc $u\Delta$ là một bình phương trong $K$. Khi đó $G = C_4$ đúng khi $t^2 - 4d$ và $a^2 - 4(b - t)$ đều tốt. Điều này xảy ra đúng khi $f$ phân tích được trên $K(\sqrt\Delta)$.
:::

::: proof
Nhóm $G$ không nằm trong $A_4$, vì $D_4$ và $C_4$ chứa các 4-chu trình. Vậy $\Delta$ không phải là một bình phương, theo @thm:cgal-discriminant-square, và $K(\sqrt\Delta)$ có bậc 2, với $\operatorname{Gal}(L/K(\sqrt\Delta)) = G \cap A_4$ theo @thm:cgal-discriminant-square. Đánh số các nghiệm sao cho $t = \theta_1$. Các cặp $\alpha_1\alpha_2, \alpha_3\alpha_4$ và $\alpha_1 + \alpha_2, \alpha_3 + \alpha_4$ là các nghiệm của
$$ y^2 - ty + d \quad \text{và} \quad y^2 + ay + (b - t) , $$
vì $\alpha_1\alpha_2 + \alpha_3\alpha_4 = t$, tích của cả bốn nghiệm là $d$, tổng của chúng là $-a$, và $(\alpha_1 + \alpha_2)(\alpha_3 + \alpha_4) = b - t$. Một phần tử $u \in K$ là một bình phương trong $K(\sqrt\Delta)$ đúng khi nó tốt: nếu $(x + y\sqrt\Delta)^2 = u$ với $x, y \in K$ thì $2xy = 0$, nên $u = x^2$ hoặc $u\Delta = (y\Delta)^2$. Ngược lại, 0 và các bình phương là bình phương, và nếu $u\Delta = s^2$ thì $u = (s/\sqrt\Delta)^2$. Vậy cả hai đa thức bậc hai tách trên $K(\sqrt\Delta)$ đúng khi cả hai biệt thức đều tốt.

Nếu $G = C_4$ thì $G \cap A_4 = \langle (12)(34) \rangle$. Nhóm này giữ cố định $\alpha_1\alpha_2$ và $\alpha_1 + \alpha_2$, nên cả hai nằm trong $K(\sqrt\Delta)$, và cả hai đa thức bậc hai tách ở đó. Ngoài ra $\alpha_1, \alpha_2$ là các nghiệm của $x^2 - (\alpha_1 + \alpha_2)x + \alpha_1\alpha_2$, nên $f$ có nhân tử bậc hai này trên $K(\sqrt\Delta)$.

Nếu $G = D_4$ thì $G \cap A_4 = V_4$, là nhóm bắc cầu, nên $f$ bất khả quy trên $K(\sqrt\Delta)$ theo @prop:ftgt-transitive. Giả sử cả hai đa thức bậc hai tách trên $K(\sqrt\Delta)$. Khi đó $V_4$ giữ cố định $\alpha_1\alpha_2$ và $\alpha_1 + \alpha_2$. Phần tử $(13)(24)$ biến chúng thành $\alpha_3\alpha_4$ và $\alpha_3 + \alpha_4$, nên các phần tử này bằng chúng. Khi đó $\{\alpha_1, \alpha_2\}$ và $\{\alpha_3, \alpha_4\}$ đều là tập nghiệm của cùng một đa thức bậc hai, mâu thuẫn với việc các nghiệm phân biệt. Vậy không phải cả hai biệt thức đều tốt.
:::

Toàn bộ phép thử nằm gọn trong @fig:cgal-quartic-table, với một ví dụ ở mỗi lá.

::: figure fig:cgal-quartic-table {fig=a5-cgal-quartic-table width=0.95}
Nhóm của một đa thức bậc bốn bất khả quy $f$ từ giải thức bậc ba $R$ và biệt thức $\Delta$ của nó. Số nghiệm của $R$ trong $K$ chọn một nhánh. Trên nhánh trái, $\Delta$ quyết định; trên nhánh giữa, $G = V_4$. Với một nghiệm, $G = C_4$ khi $f$ phân tích được trên $K(\sqrt\Delta)$ (@prop:cgal-c4-d4), và $G = D_4$ trong trường hợp còn lại.
:::

::: algorithm alg:cgal-quartic (Nhóm của một đa thức bậc bốn bất khả quy trên Q)
1. đầu vào một đa thức monic bất khả quy $f = x^4 + ax^3 + bx^2 + cx + d \in \mathbb{Z}[x]$
2. $\Delta \gets \Delta(f)$ theo @alg:cgal-discriminant, và $R \gets$ giải thức bậc ba
3. tìm các nghiệm hữu tỉ của $R$; chúng là 0 hoặc các số nguyên chia hết hệ số khác 0 có bậc thấp nhất của nó
4. nếu không có nghiệm nào, trả về $A_4$ nếu $\Delta$ là một bình phương và $S_4$ trong trường hợp còn lại
5. nếu có ba nghiệm, trả về $V_4$
6. cho $t$ là nghiệm duy nhất; nếu $t^2 - 4d$ và $a^2 - 4(b - t)$ đều tốt, trả về $C_4$
7. ngược lại, trả về $D_4$
:::

Hàm `Group` chạy thuật toán này. Trước bước này, nó đã tính $\Delta$, và nó trả về $A_3$ hoặc $S_3$ với một đa thức bậc ba.

```go file=examples/A5/galoisgroup/galoisgroup.go region=quartic
roots := distinct(ResolventCubic(f))
switch len(roots) {
case 0: // the resolvent cubic is irreducible
    if square {
        return "A4", nil
    }
    return "S4", nil
case 3: // it splits
    return "V4", nil
}
// One rational root t = a1a2 + a3a4: G lies in D4, and G = C4 exactly
// when f factors over Q(sqrt(delta)), that is, when both
// y^2 - t y + d (roots a1a2, a3a4) and y^2 + a y + (b - t)
// (roots a1 + a2, a3 + a4) split over Q(sqrt(delta)).
t := roots[0]
a, b, d := new(big.Rat).SetInt(f.Coeff(3)), new(big.Rat).SetInt(f.Coeff(2)), new(big.Rat).SetInt(f.Coeff(0))
u1 := new(big.Rat).Mul(t, t)
u1.Sub(u1, new(big.Rat).Mul(big.NewRat(4, 1), d)) // t^2 - 4d
u2 := new(big.Rat).Sub(b, t)
u2.Mul(u2, big.NewRat(-4, 1)).Add(u2, new(big.Rat).Mul(a, a)) // a^2 - 4(b - t)
if inQSqrt(u1, delta) && inQSqrt(u2, delta) {
    return "C4", nil
}
return "D4", nil
```

::: example ex:cgal-quartic-groups (Năm đa thức bậc bốn, năm nhóm)
Cả năm đa thức đều bất khả quy trên $\mathbb{Q}$. Với $x^4 - 2$ và $x^4 - 4x^2 + 2$, đây là tiêu chuẩn Eisenstein tại 2, và $x^4 - x - 1$ là @ex:rcc-quartic. Với $x^4 + 1$, đây là @prop:irrt-x4-plus-1. Đa thức bậc bốn $x^4 + 8x + 12$ không có nghiệm hữu tỉ, và modulo 5 nó là tích của một nhân tử tuyến tính với một đa thức bậc ba bất khả quy, nên nó cũng không có nhân tử bậc hai.

| $f$ | $R$ | $\Delta$ | $G$ |
| --- | --- | --- | --- |
| $x^4 - x - 1$ | $x^3 + 4x - 1$, bất khả quy | $-283$ | $S_4$ |
| $x^4 + 8x + 12$ | $x^3 - 48x - 64$, bất khả quy | $331776 = 576^2$ | $A_4$ |
| $x^4 + 1$ | $x(x - 2)(x + 2)$ | $256 = 16^2$ | $V_4$ |
| $x^4 - 4x^2 + 2$ | $(x + 4)(x^2 - 8)$ | $2048 = 2 \cdot 32^2$ | $C_4$ |
| $x^4 - 2$ | $x(x^2 + 8)$ | $-2048$ | $D_4$ |

Với $x^4 - 4x^2 + 2$, nghiệm là $t = -4$, với $t^2 - 4d = 8$ và $a^2 - 4(b - t) = 0$. Ở đây $8\Delta = 128^2$, nên cả hai đều tốt và $G = C_4$. Với $x^4 - 2$, nghiệm là $t = 0$, với $t^2 - 4d = 8$, và cả $8$ lẫn $8 \cdot (-2048)$ đều không phải là bình phương. Vậy $G = D_4$, như @sec:ftgt-x4-minus-2 đã tìm bằng tay.
:::

Các nghiệm của $x^4 - 4x^2 + 2$ là $\pm\sqrt{2 \pm \sqrt 2}$. Vì $\sqrt{2 + \sqrt 2}\sqrt{2 - \sqrt 2} = \sqrt 2$, mỗi nghiệm là một đa thức theo bất kỳ nghiệm nào khác. Vậy trường phân rã có bậc 4, đúng như $C_4$ đòi hỏi.

## Mọi trường con của một đa thức bậc bốn có nhóm S4

Với $x^4 - x - 1$, nhóm là $S_4$, và định lý cơ bản cho một trường ứng với mỗi nhóm con trong 30 nhóm con của nó. Các nhóm con liên hợp cho các trường liên hợp (@prop:ftgt-conjugate-fields), nên một trường cho mỗi lớp liên hợp đã nói lên toàn bộ câu chuyện. @fig:cgal-s4-lattices vẽ 11 lớp nhóm con bên cạnh 11 trường tương ứng.

::: figure fig:cgal-s4-lattices {fig=a5-cgal-s4-lattices width=0.95}
Trái: các lớp liên hợp của nhóm con của $S_4$, mỗi lớp một đại diện, với độ cao tỉ lệ với lôgarit của chỉ số, để $\{1\}$ nằm ở trên cùng. Phải: các trường cố định với $f = x^4 - x - 1$, với $\alpha_1, \dots, \alpha_4$ là các nghiệm của nó và $\theta_1, \theta_2, \theta_3$ là các nghiệm của $R = x^3 + 4x - 1$. Các nhóm con bắc cầu và trường của chúng được vẽ bằng màu nhấn. Một đoạn thẳng nối hai lớp khi một phần tử của lớp trên là một nhóm con tối đại của một phần tử của lớp dưới.
:::

Một số trường có tên từ mục này. Trường cố định của $D_4$ là $\mathbb{Q}(\theta_1)$, có bậc $[S_4 : D_4] = 3$. Trường cố định của $V_4$ là $\mathbb{Q}(\theta_1, \theta_2, \theta_3)$, trường phân rã của $R$, có bậc 6. Trường cố định của $A_4$ là $\mathbb{Q}(\sqrt{-283})$. Nhóm con ổn định $S_3$ của $\alpha_1$ giữ cố định $\mathbb{Q}(\alpha_1)$, có bậc 4.

Nhóm $S_4$ có cấp 24, không phải là một lũy thừa của 2. Vậy theo @thm:ftgt-constructible-2group, không có nghiệm nào của $x^4 - x - 1$ dựng được, dù bậc của nó là 4. Điều này giữ lời hứa của @sec:ftgt-consequences, và nó hoàn tất @ex:rcc-quartic. Điều tương tự đúng với mọi đa thức bậc bốn có nhóm $A_4$ hoặc $S_4$, và không đúng với đa thức bậc bốn nào có nhóm $D_4$, $C_4$ hoặc $V_4$.

::: check chk:cgal-quartics
1. Tìm giải thức bậc ba và nhóm của $x^4 + 4x^2 + 2$.
2. Chứng tỏ rằng nhóm của $x^4 + bx^2 + d$, khi nó bất khả quy, nằm trong $D_4$. (Tìm một nghiệm của $R$.)
3. Những nhóm con bắc cầu nào của $S_4$ nằm trong $A_4$?
:::
