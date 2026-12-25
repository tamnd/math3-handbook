---
title: "Mở rộng phân nhánh hiền"
source: content/T5-local-fields/06-unramified-ramified/06-lunr-tame.md
source_hash: "5f0de3e4"
translator: agent
reviewed_by: ""
---

Một đa thức Eisenstein bậc $n$ có $n$ hệ số. Nếu đặc số thặng dư không phải là ước của $n$ thì chỉ cần một số là đủ.

::: definition def:lunr-tame (Mở rộng phân nhánh hiền)
Cho $K$ là một trường đầy đủ với một định giá rời rạc và đặc số thặng dư $p \geq 0$. Một mở rộng hữu hạn $L/K$ là một **mở rộng phân nhánh hiền** nếu $\ell/k$ tách được và $p$ không phải là ước của $e(L/K)$. Khi $p = 0$, điều kiện thứ hai luôn đúng.
:::

::: lean def:lunr-tame
:::

Ta nói gọn là *hiền*. Mỗi mở rộng không phân nhánh đều là hiền. Một mở rộng không phải là hiền được gọi là *hoang dã*, và Chương 7 đo xem nó hoang dã đến mức nào.

::: theorem thm:lunr-tame (Mở rộng hiền phân nhánh hoàn toàn) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $K$ là một trường đầy đủ với một định giá rời rạc, và cho $e \geq 1$ không chia hết cho đặc số thặng dư.

1. Với mỗi phần tử đơn trị hóa $\pi'$ của $K$ và mỗi nghiệm $\Pi$ của $x^e - \pi'$, trường $K(\Pi)$ phân nhánh hoàn toàn bậc $e$ trên $K$.
2. Cho $L/K$ là một mở rộng phân nhánh hoàn toàn bậc $e$. Khi đó có một phần tử đơn trị hóa $\pi'$ của $K$ và một phần tử đơn trị hóa $\Pi$ của $L$ sao cho
$$ L = K(\Pi) , \qquad \Pi^e = \pi' . $$ {#eq:lunr-tame}
:::

::: proof
Phần 1 đúng vì $x^e - \pi'$ là một đa thức Eisenstein. Với phần 2, lấy $\Pi_0$ là một phần tử đơn trị hóa bất kỳ của $L$. Khi đó $\Pi_0^e = u\pi$ với $u \in U_L$. Các trường thặng dư của $L$ và $K$ bằng nhau, nên có $w \in U_K$ thuộc lớp của $u$. Khi đó $u/w \in U_L^{(1)}$. Số $e$ là một phần tử khả nghịch của $L$, nên theo @prop:lhen-powers, có $z \in U_L$ với $z^e = u/w$. Ta đặt $\Pi = \Pi_0/z$ và $\pi' = w\pi$. Khi đó $\Pi^e = w\pi = \pi'$, và $L = K(\Pi)$ theo @thm:lunr-eisenstein.
:::

Nói bằng lời: ta nhân phần tử đơn trị hóa với một phần tử khả nghịch chính sao cho lũy thừa bậc $e$ của nó nằm trong $K$. Ta làm được như vậy vì mỗi phần tử khả nghịch chính có một căn bậc $e$. Khi $p \mid e$, điều này sai, và do đó định lý cũng sai: $\mathbb{Q}_2(\sqrt3)$ không được sinh bởi căn bậc hai của một phần tử đơn trị hóa.

::: corollary cor:lunr-tame-count (Số các mở rộng hiền) {lean="none: chứng minh cần mô tả các mở rộng phân nhánh hiền qua các căn của phần tử đơn trị hóa, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương với $k = \mathbb{F}_q$, và cho $e$ nguyên tố cùng nhau với $q$. Đặt $g = \gcd(e, q - 1)$. Các mở rộng phân nhánh hoàn toàn bậc $e$ được chia thành $g$ lớp đẳng cấu trên $K$. Mỗi lớp gồm $\frac eg$ trường con của $\bar K$, nên có tất cả $e$ trường con.
:::

::: proof
Cho $\pi$ và $w\pi$ với $w \in U_K$ là hai phần tử đơn trị hóa. Ta khẳng định rằng chúng cho các trường đẳng cấu khi và chỉ khi $w \in U_K^e$. Nếu $w = z^e$ thì $z\sqrt[e]\pi$ là một nghiệm của $x^e - w\pi$. Ngược lại, giả sử một trường $L$ chứa $\Pi$ và $\Pi'$ với $\Pi^e = \pi$ và $\Pi'^e = w\pi$. Khi đó $y = \Pi'/\Pi$ là một phần tử khả nghịch với $y^e = w$. Lớp của $y$ nằm trong $\ell = k$, nên lớp của $w$ là một lũy thừa bậc $e$ trong $k^\times$. Theo @prop:lhen-newton áp dụng cho $x^e - w$, một phần tử khả nghịch có lớp là một lũy thừa bậc $e$ thì chính nó là một lũy thừa bậc $e$. Từ đó suy ra khẳng định.

Do đó số lớp là chỉ số của $k^{\times e}$ trong nhóm cyclic $k^\times$ cấp $q - 1$, và chỉ số này là $g$. Số trường con đẳng cấu với $L = K(\Pi)$ bằng $e$ chia cho số nghiệm của $x^e - \pi'$ trong $L$. Thương của các nghiệm này là các căn của đơn vị trong $L$ có cấp là ước của $e$. Trường thặng dư của $L$ là $\mathbb{F}_q$, nên có $g$ căn như vậy (@prop:lhen-roots-of-unity).
:::

::: example ex:lunr-cbrt-two (Căn bậc ba của 2 trên $\mathbb{Q}_2$)
Ở đây $e = 3$, $q = 2$ và $g = 1$. Do đó mọi mở rộng bậc ba phân nhánh hoàn toàn của $\mathbb{Q}_2$ đều đẳng cấu với nhau. Chẳng hạn, một nghiệm của $x^3 + 2x + 2$ sinh ra một trường đẳng cấu với $\mathbb{Q}_2(\sqrt[3]2)$. Trong $\bar{\mathbb{Q}}_2$ có ba trường như vậy, là $\mathbb{Q}_2(\zeta_3^i\sqrt[3]2)$ với $i = 0, 1, 2$. Không trường nào trong số đó là mở rộng Galois, vì một mở rộng Galois bằng mọi trường liên hợp của nó. Trường phân rã là $\mathbb{Q}_2(\sqrt[3]2, \zeta_3)$ với $e = 3$ và $f = 2$.
:::

## Nhóm Galois

::: proposition prop:lunr-tame-group (Hai phần tử sinh và một hệ thức) {lean="none: chứng minh cần mô tả các mở rộng phân nhánh hiền qua các căn của phần tử đơn trị hóa, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương với $k = \mathbb{F}_q$, và cho $L/K$ là một mở rộng Galois hiền hữu hạn với $e = e(L/K)$ và $f = f(L/K)$. Đặt $I = \operatorname{Gal}(L/L_0)$, và cho $\Pi$ là một phần tử đơn trị hóa của $L$.

1. Lớp của $\frac{\sigma(\Pi)}\Pi$ trong $\ell^\times$ là như nhau với mọi phần tử đơn trị hóa $\Pi$. Lớp này cho một đơn cấu $\theta \colon I \to \ell^\times$. Do đó $I$ là nhóm cyclic cấp $e$, và $e$ là ước của $q^f - 1$.
2. Cho $\tau$ là một phần tử sinh của $I$, và cho $\varphi \in \operatorname{Gal}(L/K)$ là một phần tử bất kỳ tác động trên $\ell$ như ánh xạ $\alpha \mapsto \alpha^q$. Khi đó $\tau$ và $\varphi$ sinh ra $\operatorname{Gal}(L/K)$, và
$$ \varphi\tau\varphi^{-1} = \tau^q . $$ {#eq:lunr-tame-relation}
:::

::: proof
*Phần 1.* Một phần tử $\sigma \in I$ giữ cố định $L_0$, và $L_0$ có trường thặng dư $\ell$. Do đó $\sigma$ tác động như ánh xạ đồng nhất trên $\ell$, và $\frac{\sigma(u)}u$ có lớp $1$ với mọi phần tử khả nghịch $u$ của $L$. Nếu ta thay $\Pi$ bằng $u\Pi$ thì lớp không thay đổi. Với $\sigma, \sigma' \in I$, ta có
$$ \frac{\sigma\sigma'(\Pi)}\Pi = \frac{\sigma(\sigma'(\Pi))}{\sigma'(\Pi)} \cdot \frac{\sigma'(\Pi)}\Pi , $$
và $\sigma'(\Pi)$ cũng là một phần tử đơn trị hóa. Do đó $\theta$ là một đồng cấu.

Theo @thm:lunr-tame áp dụng cho $L/L_0$, ta có thể chọn $\Pi$ sao cho $\Pi^e \in L_0$. Khi đó $\sigma(\Pi) = \xi\Pi$ với $\xi^e = 1$. Nếu $\theta(\sigma) = 1$ thì $\xi$ thuộc lớp của $1$, và $\xi = 1$ vì $x^e - 1$ tách được modulo $p$. Do đó $\sigma(\Pi) = \Pi$ và $\sigma$ là ánh xạ đồng nhất. Nhóm $\ell^\times$ là nhóm cyclic cấp $q^f - 1$, và $I$ có cấp $[L : L_0] = e$.

*Phần 2.* Mở rộng $L_0/K$ là mở rộng Galois với nhóm $\operatorname{Gal}(L/K)/I$. Nhóm này được sinh bởi lớp của $\varphi$. Do đó $\varphi$ và $\tau$ sinh ra toàn bộ nhóm. Nhóm con $I$ là chuẩn tắc. Để chứng minh hệ thức, đặt $\Pi' = \varphi^{-1}(\Pi)$. Khi đó
$$ \frac{\varphi\tau\varphi^{-1}(\Pi)}\Pi = \varphi\Bigl( \frac{\tau(\Pi')}{\Pi'} \Bigr) , $$
nên $\theta(\varphi\tau\varphi^{-1}) = \theta(\tau)^q = \theta(\tau^q)$. Vì $\theta$ là đơn ánh, ta suy ra @eq:lunr-tame-relation.
:::

@fig:lunr-tame cho thấy cả hai phần tử sinh trên các nghiệm của $x^5 - \pi$ khi $q = 2$.

::: figure fig:lunr-tame {fig=t5-lunr-tame width=0.95}
Các nghiệm $\zeta^j\Pi$ của $x^5 - \pi$ trên một trường địa phương với $q = 2$, trong đó $\zeta$ là một căn của đơn vị có cấp $5$. Số bên cạnh mỗi điểm là $j$. Bên trái: $\tau$ là một phép quay, $j \mapsto j + 1$. Bên phải: phần tử $\varphi$ với $\varphi(\Pi) = \Pi$ ánh xạ $\zeta$ thành $\zeta^2$, nên nó là ánh xạ $j \mapsto 2j$. Hai ánh xạ này sinh ra một nhóm cấp $20$.
:::

Trong ví dụ $x^3 - 2$ trên $\mathbb{Q}_2$, hệ thức là $\varphi\tau\varphi^{-1} = \tau^2 = \tau^{-1}$, và nhóm là $S_3$. Nếu nhóm của một mở rộng hiền là nhóm abel thì $\tau^{q - 1} = 1$. Khi đó $e$ là ước của $q - 1$, chứ không chỉ là ước của $q^f - 1$.

::: example ex:lunr-fourth-roots (Các căn bậc bốn)
Gọi $M$ là trường phân rã của $x^4 - p$ trên $\mathbb{Q}_p$ với một số nguyên tố lẻ $p$. Trường này là $\mathbb{Q}_p(\sqrt[4]p, i)$ với $i^2 = -1$, và $\tau$ ánh xạ $\Pi = \sqrt[4]p$ thành $i\Pi$.

Nếu $p \equiv 1 \pmod 4$ thì $i \in \mathbb{Q}_p$. Trường $\mathbb{Q}_p(\sqrt[4]p)$ là mở rộng Galois, và nhóm của nó là nhóm cyclic cấp $4$, sinh bởi $\tau$.

Nếu $p \equiv 3 \pmod 4$ thì $\mathbb{Q}_p(i)$ không phân nhánh bậc $2$. Do đó $e = 4$, $f = 2$, và phần tử $\varphi$ với $\varphi(\Pi) = \Pi$ ánh xạ $i$ thành $i^p = -i$. Hệ thức là $\varphi\tau\varphi^{-1} = \tau^p = \tau^{-1}$, và nhóm là nhóm nhị diện có $8$ phần tử. Hệ thức còn cho biết nhiều hơn: $\mathbb{Q}_p$ không có mở rộng abel nào phân nhánh hoàn toàn bậc $4$, vì $4$ không phải là ước của $p - 1$.
:::

Các mở rộng hiền hữu hạn cũng cùng nằm trong một trường, là hợp của chúng.

::: proposition prop:lunr-maximal-tame (Mở rộng hiền cực đại) {lean="none: chứng minh cần mô tả các mở rộng phân nhánh hiền qua các căn của phần tử đơn trị hóa, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương với một phần tử đơn trị hóa $\pi$. Mỗi mở rộng hiền hữu hạn của $K$ trong $\bar K$ nằm trong một trường $K_r(\sqrt[m]\pi)$ với $p \nmid m$ và $m \mid q^r - 1$. Các trường này là mở rộng hiền và là mở rộng Galois của $K$. Do đó hợp của mọi mở rộng hiền hữu hạn là trường
$$ K^{ur}(\sqrt[m]\pi \text{ với mọi } m \text{ sao cho } p \nmid m) . $$ {#eq:lunr-maximal-tame}
:::

::: proof
Đặt $M = K_r(\sqrt[m]\pi)$ với $m \mid q^r - 1$. Trường này chứa mọi căn của đơn vị có cấp $m$, nên nó là trường phân rã của $x^m - \pi$ trên $K_r$. Nó là trường hợp thành của các trường phân rã của $x^m - \pi$ và $x^{q^r - 1} - 1$ trên $K$. Hai đa thức này tách được, nên $M$ là mở rộng Galois của $K$. Nó có $e = m$, nên nó là hiền.

Bây giờ cho $L$ là một mở rộng hiền hữu hạn với $e = e(L/K)$, và đặt $L_0 = K_f$. Theo @thm:lunr-tame, $L = L_0(\Pi)$ với $\Pi^e = u\pi$ và $u \in U_{L_0}$. Đa thức $x^e - u$ tách được modulo $\mathfrak{m}$, nên các nghiệm của nó sinh ra một mở rộng không phân nhánh của $L_0$. Ta chọn $r$ sao cho $K_r$ chứa $L_0$ và các nghiệm này, và $e \mid q^r - 1$. Khi đó $\Pi = \sqrt[e]u\sqrt[e]\pi$ với một cách chọn các căn, và mọi cách chọn đều nằm trong $K_r(\sqrt[e]\pi)$.
:::

::: check chk:lunr-tame
1. Trong $\bar{\mathbb{Q}}_3$, trường $\mathbb{Q}_3$ có bao nhiêu mở rộng phân nhánh hoàn toàn bậc $4$, và chúng tạo thành bao nhiêu lớp? Có mở rộng nào trong số đó là mở rộng Galois không?
2. Cho $L/\mathbb{Q}_2$ là một mở rộng Galois hiền hữu hạn với $e = 7$. Bạn có thể nói gì về $f$?
3. Chứng minh của @thm:lunr-tame dùng $f(L/K) = 1$ ở đâu?
:::
