---
title: Tự đẳng cấu Frobenius
source: content/A5-galois-theory/05-finite-fields/05-ffld-frobenius.md
source_hash: "de48cbf0"
translator: agent
reviewed_by: ""
---

A4 đã gặp ánh xạ Frobenius $\operatorname{Fr}(a) = a^p$ như một đồng cấu vành trong đặc số $p$. Trên một trường hữu hạn, nó còn hơn thế: nó là một tự đẳng cấu, và các lũy thừa của nó là mọi tự đẳng cấu.

## Nhóm tự đẳng cấu là cyclic

::: definition def:ffld-frobenius (Tự đẳng cấu Frobenius)
Cho $q = p^n$. **Tự đẳng cấu Frobenius** của $\mathbb{F}_q$ là ánh xạ $\operatorname{Fr} : \mathbb{F}_q \to \mathbb{F}_q$, $\operatorname{Fr}(a) = a^p$.
:::

::: lean def:ffld-frobenius
:::

Cái tên được biện minh ngay. $\operatorname{Fr}$ là một đồng cấu vành theo @prop:idom-frobenius-hom. Nó là đơn ánh, vì mọi đồng cấu trường đều là đơn ánh (@prop:fext-hom-injective). Một đơn ánh từ một tập hữu hạn vào chính nó là toàn ánh. Nó giữ cố định mỗi phần tử của $\mathbb{F}_p$, theo định lý Fermat nhỏ. Vậy $\operatorname{Fr}$ là một phần tử của $\operatorname{Aut}(\mathbb{F}_q/\mathbb{F}_p)$. Đây cũng là lý do các trường hữu hạn là hoàn chỉnh (@thm:sepn-perfect-fields).

::: theorem thm:ffld-galois-cyclic (Các tự đẳng cấu của một trường hữu hạn)
Cho $q = p^n$. Nhóm $\operatorname{Aut}(\mathbb{F}_q/\mathbb{F}_p)$ là nhóm cyclic cấp $n$, sinh bởi $\operatorname{Fr}$. Tổng quát hơn, nếu $m$ chia hết $n$ thì $\operatorname{Aut}(\mathbb{F}_{p^n}/\mathbb{F}_{p^m})$ là nhóm cyclic cấp $n/m$, sinh bởi $\operatorname{Fr}^m$.
:::

::: proof
Lũy thừa $\operatorname{Fr}^k$ là ánh xạ $a \mapsto a^{p^k}$. Theo @prop:ffld-roots-xq, $\operatorname{Fr}^n(a) = a^{p^n} = a$ với mọi $a$, nên $\operatorname{Fr}^n$ là ánh xạ đồng nhất. Nếu $\operatorname{Fr}^k$ là ánh xạ đồng nhất với một $0 < k < n$ nào đó thì mọi $p^n$ phần tử đều là nghiệm của $x^{p^k} - x$, đa thức có không quá $p^k$ nghiệm. Vậy $\operatorname{Fr}$ có cấp đúng bằng $n$.

Mặt khác, $\mathbb{F}_q$ là trường phân rã của $x^q - x$, đa thức có các nghiệm phân biệt. Theo @thm:splf-aut-bound, $\lvert\operatorname{Aut}(\mathbb{F}_q/\mathbb{F}_p)\rvert \leq [\mathbb{F}_q : \mathbb{F}_p] = n$. $n$ lũy thừa của $\operatorname{Fr}$ lấp đầy nhóm.

Với khẳng định thứ hai, một tự đẳng cấu giữ cố định $\mathbb{F}_{p^m}$ đúng khi nó là $\operatorname{Fr}^k$ với $a^{p^k} = a$ với mọi $a \in \mathbb{F}_{p^m}$, tức là với $m \mid k$. Bước cuối đúng vì $\operatorname{Fr}$ có cấp $m$ trên $\mathbb{F}_{p^m}$, theo khẳng định thứ nhất áp dụng cho $\mathbb{F}_{p^m}$. Các lũy thừa của $\operatorname{Fr}$ với $m \mid k$ tạo thành nhóm con sinh bởi $\operatorname{Fr}^m$, có cấp $n/m$.
:::

::: lean thm:ffld-galois-cyclic
:::

Vậy $\lvert\operatorname{Aut}(\mathbb{F}_q/\mathbb{F}_p)\rvert = [\mathbb{F}_q : \mathbb{F}_p]$, và theo @prop:sepn-aut-equality, mở rộng $\mathbb{F}_q/\mathbb{F}_p$ chuẩn tắc và tách được. Ta cũng có thể thấy điều này trực tiếp: $\mathbb{F}_q$ là một trường phân rã, và $\mathbb{F}_p$ hoàn chỉnh. Chương 6 sẽ gọi một mở rộng như vậy là mở rộng Galois, và định lý này nói rằng nhóm Galois của nó là $\mathbb{Z}/n\mathbb{Z}$.

::: example ex:ffld-frob-f9 (Frobenius là phép liên hợp trên trường có chín phần tử)
Trong $\mathbb{F}_9 = \mathbb{F}_3[i]$, ánh xạ $\operatorname{Fr}(a + bi) = (a + bi)^3 = a^3 + b^3i^3 = a - bi$, vì $a^3 = a$, $b^3 = b$ và $i^3 = -i$. Vậy $\operatorname{Fr}$ là phép liên hợp phức, và trường cố định của nó là $\mathbb{F}_3$. Nhóm $\operatorname{Aut}(\mathbb{F}_9/\mathbb{F}_3)$ có hai phần tử, ánh xạ đồng nhất và phép liên hợp, như $\operatorname{Aut}(\mathbb{C}/\mathbb{R})$.
:::

## Các liên hợp

Các liên hợp của một phần tử là các nghiệm khác của đa thức tối tiểu của nó. Trên một trường hữu hạn, chúng là các ảnh của phần tử đó qua các lũy thừa của $\operatorname{Fr}$.

::: proposition prop:ffld-conjugates (Các liên hợp và ánh xạ Frobenius) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $a \in \mathbb{F}_{p^n}$, và gọi $d$ là số $k \geq 1$ nhỏ nhất với $a^{p^k} = a$. Khi đó:

1. các phần tử $a, a^p, a^{p^2}, \dots, a^{p^{d-1}}$ phân biệt;
2. đa thức tối tiểu của $a$ trên $\mathbb{F}_p$ là $g = (x - a)(x - a^p)\cdots(x - a^{p^{d-1}})$, có bậc $d$;
3. $\mathbb{F}_p(a) = \mathbb{F}_{p^d}$, và $d$ chia hết $n$.
:::

::: proof
1. Nếu $a^{p^i} = a^{p^j}$ với $0 \leq i < j < d$, áp dụng $\operatorname{Fr}^{n - i}$, dùng $\operatorname{Fr}^n = \mathrm{id}$. Điều này cho $a = a^{p^{j-i}}$ với $0 < j - i < d$, trái với cách chọn $d$.
2. $\operatorname{Fr}$ hoán vị vòng quanh $d$ nghiệm của $g$, vì $\operatorname{Fr}(a^{p^{d-1}}) = a^{p^d} = a$. Vậy áp dụng $\operatorname{Fr}$ cho mỗi hệ số của $g$ cho tích của cùng các nhân tử theo một thứ tự khác, tức là lại $g$. Một hệ số được $\operatorname{Fr}$ giữ cố định là một nghiệm của $x^p - x$, nên nó nằm trong $\mathbb{F}_p$. Như vậy $g \in \mathbb{F}_p[x]$ và $g(a) = 0$, nên đa thức tối tiểu $m$ của $a$ chia hết $g$. Ngược lại, mỗi $a^{p^i}$ là một nghiệm của $m$, vì $m(a^{p^i}) = \operatorname{Fr}^i(m(a)) = 0$. Vậy $m$ có $d$ nghiệm phân biệt của $g$, và $m = g$.
3. $[\mathbb{F}_p(a) : \mathbb{F}_p] = \deg g = d$ theo @thm:fext-degree-minpoly. Vậy $\mathbb{F}_p(a)$ có $p^d$ phần tử, và $d$ chia hết $n$ theo @thm:ffld-subfields.
:::

Mệnh đề giải thích @ex:splf-kronecker-f2. Trên $\mathbb{F}_2$, nếu $\beta$ là một nghiệm của đa thức bậc ba bất khả quy $x^3 + x + 1$ thì các liên hợp của nó là $\beta^2$ và $\beta^4$. Ghép thêm một nghiệm của một đa thức bất khả quy trên một trường hữu hạn là ghép thêm mọi nghiệm của nó.

::: example ex:ffld-orbits-f16 (Các quỹ đạo của Frobenius trên trường có mười sáu phần tử)
Trong $\mathbb{F}_{16}$ của @ex:ffld-f16, $\operatorname{Fr}(\alpha^k) = \alpha^{2k}$, với các số mũ theo modulo 15. Các quỹ đạo được tìm bằng cách nhân đôi các số mũ:
$$ \{0\},\ \{1\},\ \{\alpha^5, \alpha^{10}\},\ \{\alpha, \alpha^2, \alpha^4, \alpha^8\},\ \{\alpha^3, \alpha^6, \alpha^{12}, \alpha^9\},\ \{\alpha^7, \alpha^{14}, \alpha^{13}, \alpha^{11}\} . $$
Theo @prop:ffld-conjugates, các đa thức tối tiểu trên $\mathbb{F}_2$ là $x$, $x + 1$, $x^2 + x + 1$, $x^4 + x + 1$, $x^4 + x^3 + x^2 + x + 1$ và $x^4 + x^3 + 1$. Với quỹ đạo của $\alpha^3$: nó có cấp 5, nên nó là một nghiệm của $(x^5 - 1)/(x - 1)$. Với quỹ đạo của $\alpha^7 = \alpha^{-8}$: các nghịch đảo của các nghiệm của $x^4 + x + 1$ là các nghiệm của đa thức đảo ngược $x^4 + x^3 + 1$. @fig:ffld-frobenius vẽ sáu chu trình.
:::

::: figure fig:ffld-frobenius {fig=a5-ffld-frobenius width=0.95}
Tự đẳng cấu Frobenius $a \mapsto a^2$ của $\mathbb{F}_{16}$ như một hoán vị của mười sáu phần tử của nó, viết bằng các số mũ của $\alpha$. Nó có hai điểm bất động, 0 và 1, một chu trình độ dài 2, và ba chu trình độ dài 4. Ba chu trình đầu gộp lại là trường con $\mathbb{F}_4$. Mỗi chu trình là tập các nghiệm của một đa thức bất khả quy trên $\mathbb{F}_2$.
:::

Độ dài của mỗi quỹ đạo chia hết 4, và các quỹ đạo độ dài 1 hoặc 2 tạo nên $\mathbb{F}_4$. Quỹ đạo độ dài 2 là $\mathbb{F}_4 \setminus \mathbb{F}_2$, và $\operatorname{Fr}^2$ giữ cố định mỗi phần tử của nó. Điều này khớp với @thm:ffld-galois-cyclic: $\operatorname{Fr}^2$ sinh ra $\operatorname{Aut}(\mathbb{F}_{16}/\mathbb{F}_4)$, có cấp 2.

::: check chk:ffld-frobenius
1. Tìm các quỹ đạo của $\operatorname{Fr}$ trên $\mathbb{F}_8$ của @ex:ffld-f8, và đa thức tối tiểu của mỗi phần tử trên $\mathbb{F}_2$.
2. Trong $\mathbb{F}_9$, những phần tử nào được $\operatorname{Fr}$ giữ cố định? Đa thức tối tiểu của $1 + i$ trên $\mathbb{F}_3$ là gì?
3. Cấp của $\operatorname{Fr}$ trên $\mathbb{F}_{3^{4}}$ là bao nhiêu, và trường cố định của $\operatorname{Fr}^2$ là gì?
:::
