---
title: "Từ địa phương đến toàn cục"
source: content/T5-local-fields/08-different-discriminant/06-ldif-local-global.md
source_hash: "9d2e9b34"
translator: agent
reviewed_by: ""
---

Bây giờ cho $E/F$ là một mở rộng các trường số. Với một iđêan nguyên tố $\mathfrak{P}$ của $E$ nằm trên iđêan nguyên tố $\mathfrak{p}$ của $F$, gọi $E_\mathfrak{P}$ và $F_\mathfrak{p}$ là các bổ sung đầy đủ, với các vành số nguyên $\mathcal{O}_\mathfrak{P}$ và $\mathcal{O}_\mathfrak{p}$. T2 định nghĩa iđêan sai phân $\mathfrak{D}_{E/F}$ bằng các vết của $E/F$ (@def:ramk-different). Ta chứng tỏ rằng số mũ của nó tại $\mathfrak{P}$ chỉ phụ thuộc vào mở rộng $E_\mathfrak{P}/F_\mathfrak{p}$.

::: theorem thm:ldif-local-global (Iđêan sai phân có tính địa phương) {lean="none: Mathlib có iđêan sai phân, nhưng không có tính tương thích của nó với phép bổ sung đầy đủ"}
1. Với mọi iđêan nguyên tố $\mathfrak{P}$ của $E$, số mũ của $\mathfrak{P}$ trong $\mathfrak{D}_{E/F}$ là $d(E_\mathfrak{P}/F_\mathfrak{p})$. Tức là, $\mathfrak{D}_{E/F}\mathcal{O}_\mathfrak{P} = \mathfrak{D}_{E_\mathfrak{P}/F_\mathfrak{p}}$.
2. Khi $F = \mathbb{Q}$, ta có
$$ \lvert d_E \rvert = \prod_p p^{s_p} , \qquad s_p = \sum_{\mathfrak{P} \mid p} f(\mathfrak{P}/p)\,d(E_\mathfrak{P}/\mathbb{Q}_p) = \sum_{\mathfrak{P} \mid p} v_p(\mathfrak{d}_{E_\mathfrak{P}/\mathbb{Q}_p}) . $$ {#eq:ldif-local-global}
:::

::: proof
*Phần 1.* Gọi $\mathfrak{P}^m$ là lũy thừa của $\mathfrak{P}$ trong $\mathfrak{D}_{E/F}$, và đặt $d = d(E_\mathfrak{P}/F_\mathfrak{p})$. Ta dùng sự kiện là vết của $E/F$ bằng tổng các vết địa phương: $\operatorname{Tr}_{E/F}(z) = \sum_{\mathfrak{Q} \mid \mathfrak{p}} \operatorname{Tr}_{E_\mathfrak{Q}/F_\mathfrak{p}}(z)$ với $z \in E$ (@cor:lext-local-norm).

*$m \leq d$.* Iđêan $\mathfrak{D}_{E/F}^{-1} = \mathcal{O}_E^\vee$ có một phần tử $x$ với $v_\mathfrak{P}(x) = -m$. Ta chứng tỏ rằng $x$ thuộc đối ngẫu của $\mathcal{O}_\mathfrak{P}$. Lấy $y \in \mathcal{O}_\mathfrak{P}$. Theo @prop:dede-crt, có một $z \in \mathcal{O}_E$ gần $y$ trong $E_\mathfrak{P}$ và gần $0$ trong $E_\mathfrak{Q}$ với mọi $\mathfrak{Q} \mid \mathfrak{p}$ khác. Ta chọn $z$ đủ gần để $x(z - y)$ thuộc $\mathcal{O}_\mathfrak{P}$ và $xz$ thuộc $\mathcal{O}_\mathfrak{Q}$ với mọi $\mathfrak{Q}$ đó. Khi đó
$$ \operatorname{Tr}_{E_\mathfrak{P}/F_\mathfrak{p}}(xy) = \operatorname{Tr}_{E/F}(xz) - \operatorname{Tr}_{E_\mathfrak{P}/F_\mathfrak{p}}(x(z - y)) - \sum_{\mathfrak{Q} \neq \mathfrak{P}} \operatorname{Tr}_{E_\mathfrak{Q}/F_\mathfrak{p}}(xz) . $$
Mọi hạng tử ở vế phải đều thuộc $\mathcal{O}_\mathfrak{p}$, trong đó hạng tử đầu thuộc $\mathcal{O}_\mathfrak{p}$ vì $x \in \mathcal{O}_E^\vee$.

*$d \leq m$.* Theo @prop:dede-crt, có một $x \in \mathfrak{P}^{-d}$ với $v_\mathfrak{P}(x) = -d$. Khi đó $v_\mathfrak{Q}(x) \geq 0$ với mọi iđêan nguyên tố $\mathfrak{Q}$ khác của $E$. Lấy $y \in \mathcal{O}_E$. Tại một iđêan nguyên tố $\mathfrak{q}$ của $F$, phần tử $\operatorname{Tr}_{E/F}(xy)$ là một tổng các vết địa phương. Các vết tại $\mathfrak{Q} \neq \mathfrak{P}$ là nguyên vì $xy$ là nguyên ở đó. Vết tại $\mathfrak{P}$ là nguyên vì $x$ thuộc đối ngẫu của $\mathcal{O}_\mathfrak{P}$. Do đó $\operatorname{Tr}_{E/F}(xy)$ là nguyên tại mọi iđêan nguyên tố của $F$, tức là nó nằm trong $\mathcal{O}_F$. Vậy $x \in \mathcal{O}_E^\vee = \mathfrak{D}_{E/F}^{-1}$, và $-d \geq -m$.

*Phần 2.* Theo @thm:ramk-different-norm, $\lvert d_E \rvert$ là chuẩn của $\mathfrak{D}_{E/\mathbb{Q}}$. Chuẩn của $\mathfrak{P}$ là $p^{f(\mathfrak{P}/p)}$. Từ đó ta được công thức thứ nhất cho $s_p$, và công thức thứ hai là phần 1 của @prop:ldif-rules.
:::

Định lý này biến mỗi kết quả về các trường đầy đủ thành một kết quả về các trường số. Chẳng hạn, @thm:ldif-exponent nói rằng số mũ của $\mathfrak{P}$ trong iđêan sai phân của một trường số không vượt quá $e - 1 + e\,v_p(e)$. T2 chỉ có cận dưới.

Để dùng định lý, ta cần các bổ sung đầy đủ. Nếu $E = \mathbb{Q}(a)$ và $h(x)$ là đa thức tối tiểu của $a$ thì các bổ sung đầy đủ đến từ các nhân tử của $h(x)$ trên $\mathbb{Q}_p$. Đa thức này cũng cho ta một cận trên của số mũ.

::: corollary cor:ldif-factors (Các nhân tử của đa thức) {lean="none: chứng minh cần dạng địa phương của iđêan sai phân, mà Mathlib không có"}
Cho $a \in \mathcal{O}_E$ với $E = \mathbb{Q}(a)$, và gọi $h = h_1 \cdots h_g$ là phân tích của đa thức tối tiểu của $a$ thành tích các đa thức bất khả quy trên $\mathbb{Q}_p$ có hệ số cao nhất 1. Đặt $L_j = \mathbb{Q}_p[x]/(h_j)$. Khi đó
$$ v_p(d_E) = \sum_{j = 1}^g v_p(\mathfrak{d}_{L_j/\mathbb{Q}_p}) , \qquad v_p(\operatorname{disc}h) = \sum_{j = 1}^g v_p(\operatorname{disc}h_j) + 2\sum_{i < j} v_p(\operatorname{Res}(h_i, h_j)) . $$ {#eq:ldif-factors}
Ở đây $\operatorname{Res}(h_i, h_j)$ là [[resultant|kết thức]] của hai đa thức.
:::

::: proof
Công thức thứ nhất là định lý trên, vì các $L_j$ là các bổ sung đầy đủ của $E$ nằm trên $p$ (@thm:lext-tensor). Đối với công thức thứ hai, ta viết $\operatorname{disc}h$ thành tích của mọi $(\alpha - \beta)^2$, lấy theo các cặp nghiệm của $h(x)$. Các cặp nằm trong cùng một nhân tử $h_j(x)$ cho $\operatorname{disc}h_j$. Các cặp gồm một nghiệm của $h_i(x)$ và một nghiệm của $h_j(x)$ cho $\operatorname{Res}(h_i, h_j)^2$.
:::

Theo @thm:nrmd-index, $\operatorname{disc}h$ bằng $d_E$ nhân với bình phương của một số nguyên. Do đó $v_p(\operatorname{disc}h) - v_p(d_E)$ là số chẵn và không âm.

Vậy có hai lý do khiến số mũ của một số nguyên tố trong $\operatorname{disc}h$ quá lớn. Vành $\mathbb{Z}_p[x]/(h_j)$ của một nhân tử có thể quá nhỏ, hoặc nghiệm của các nhân tử khác nhau có thể nằm gần nhau.

::: example ex:ldif-cube-root-ten (Mọi số nguyên tố của $\mathbb{Q}(\sqrt[3]{10})$)
Khi $p = 2$ và $p = 5$, có một chỗ với $e = 3$ và $f = 1$. Chỗ này phân nhánh hiền, nên $d = 2$. Khi $p = 3$, các chỗ có $e = 1$ và $e = 2$. Cả hai đều phân nhánh hiền, với $d = 0$ và $d = 1$. Khi $p = 7$, có một chỗ với $f = 3$ và $d = 0$. @fig:ldif-local-global minh họa các chỗ này. Do đó $\lvert d_E \rvert = 2^2 \cdot 3 \cdot 5^2 = 300$. Ta không cần đạo hàm, cũng không cần cơ sở nguyên, mà chỉ cần $e$ và $f$.
:::

::: figure fig:ldif-local-global {fig=t5-ldif-local-global width=0.95}
Các chỗ của $E = \mathbb{Q}(\sqrt[3]{10})$ nằm trên $2$, $3$, $5$ và $7$. Mỗi ô là một bổ sung đầy đủ, với các số $e$, $f$ và $d$ của nó. Chiều rộng của ô là bậc $ef$. Tổng các số $f \cdot d$ trong một hàng là số mũ của $p$ trong $d_E = -300$.
:::

::: example ex:ldif-dedekind (Trường bậc ba của Dedekind)
Chương 3 mở đầu với $P(x) = x^3 + x^2 - 2x + 8$, có biệt thức $-2012 = -4 \cdot 503$. Gọi $E$ là trường sinh bởi một nghiệm. Thừa số $4$ có phải là một phần của $d_E$ hay không? Trên $\mathbb{Q}_2$, đa thức có ba nghiệm, với các định giá $0$, $1$ và $2$. Do đó mọi bổ sung đầy đủ nằm trên $2$ đều là $\mathbb{Q}_2$, và số mũ của $2$ trong $d_E$ bằng $0$. Thừa số $4$ đến từ hai nghiệm chẵn. Hiệu của chúng có định giá $1$, và bình phương của hiệu này bằng $4$ nhân với một phần tử khả nghịch.

Số nguyên tố $503$ có số mũ $1$ trong $\operatorname{disc}P$. Các số mũ của $503$ trong $\operatorname{disc}P$ và trong $d_E$ hơn kém nhau một số chẵn, nên $503$ cũng có số mũ $1$ trong $d_E$. Vậy $\lvert d_E \rvert = 503$. Trong T2, kết quả này cần đến cơ sở nguyên của Dedekind.
:::

::: example ex:ldif-sextic (Trường phân rã của $x^3 - 2$)
Xét $E = \mathbb{Q}(\zeta_3, \sqrt[3]2)$, có bậc $6$. Trên $3$ có một chỗ với $e = 6$, vì bổ sung đầy đủ trong @ex:lunr-splitting có bậc $6$. Theo @ex:ldif-hilbert, số mũ tại chỗ này là $d = 7$, suy ra từ các điểm nhảy $0$ và $1$. Trên $2$ có một chỗ với $e = 3$ và $f = 2$. Chỗ này phân nhánh hiền, nên $d = 2$ và $s_2 = 2 \cdot 2 = 4$. Mọi số nguyên tố khác đều không phân nhánh, vì chúng không phải là ước của biệt thức của $x^3 - 2$ và của $x^2 + x + 1$. Do đó
$$ \lvert d_E \rvert = 2^4 \cdot 3^7 = 34992 . $$
Trường $E$ có ba cặp phép nhúng phức và không có phép nhúng thực nào, nên $d_E = -34992$ theo @prop:nrmd-sign.
:::

::: pitfall pit:ldif-global (Số mũ của biệt thức là một tổng)
Số mũ của $p$ trong $d_E$ không phải là số mũ của một iđêan sai phân địa phương duy nhất. Mọi chỗ nằm trên $p$ đều được tính, và mỗi chỗ được tính với hệ số $f$. Với các trường Galois, mọi chỗ nằm trên $p$ có cùng $e$, $f$ và $d$, và số mũ là $\frac{[E : \mathbb{Q}]}e \cdot d$. Với @ex:ldif-sextic và $p = 2$, số mũ này là $\frac63 \cdot 2 = 4$.
:::

::: check chk:ldif-local-global
1. Tìm biệt thức của $\mathbb{Q}(i, \sqrt5)$ từ các bổ sung đầy đủ nằm trên $2$ và $5$.
2. Đa thức $x^3 - x - 2$ có biệt thức $-104$. Tìm $d_E$ cho trường $E$ sinh bởi một nghiệm của nó.
3. Cho $E$ là trường sinh bởi một nghiệm của $h(x)$, trong đó $h(x) \equiv (x - 1)^2(x - 2) \pmod p$ và $v_p(\operatorname{disc}h) = 1$. Khi $p$ lẻ, $E$ có những chỗ nào nằm trên $p$?
:::
