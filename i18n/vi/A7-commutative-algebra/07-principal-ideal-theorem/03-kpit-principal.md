---
title: "Định lý iđêan chính"
source: content/A7-commutative-algebra/07-principal-ideal-theorem/03-kpit-principal.md
source_hash: "87bc5044"
translator: agent
reviewed_by: ""
---

Một phương trình hạ số chiều xuống nhiều nhất là một. Phát biểu bằng ngôn ngữ iđêan nguyên tố, đây là **định lý iđêan chính Krull**.

::: theorem thm:kpit-principal (Định lý iđêan chính Krull)
Cho $A$ là một vành Noether, $x \in A$, và $\mathfrak{p}$ là một iđêan nguyên tố tối tiểu trên $(x)$. Khi đó $\operatorname{ht}(\mathfrak{p}) \le 1$.
:::

::: lean thm:kpit-principal
:::

Chứng minh dùng các lũy thừa ký hiệu của Chương 4 và độ dài của một vành địa phương Artin từ Chương 3.

::: proof
*Đưa về một vành địa phương.* Vành $A_{\mathfrak{p}}$ là Noether theo @prop:lclz-noetherian, và là vành địa phương với iđêan tối đại $\mathfrak{p} A_{\mathfrak{p}}$ theo @prop:lclz-local. Theo @thm:lclz-prime-correspondence, các iđêan nguyên tố của nó tương ứng với các iđêan nguyên tố của $A$ nằm trong $\mathfrak{p}$. Vậy $\mathfrak{p} A_{\mathfrak{p}}$ là tối tiểu trên $(x/1)$, và nó có cùng độ cao với $\mathfrak{p}$ theo @prop:lclz-height. Thay $A$ bởi $A_{\mathfrak{p}}$, ta có thể giả sử $A$ là vành địa phương với iđêan tối đại $\mathfrak{m} = \mathfrak{p}$.

*Kế hoạch.* Sau bước rút gọn, cho $\mathfrak{q} \subsetneq \mathfrak{m}$ là một iđêan nguyên tố. Ta chứng tỏ $\operatorname{ht}(\mathfrak{q}) = 0$ qua bốn bước. (1) Vành $A/(x)$ có độ dài hữu hạn. (2) Do đó các iđêan $\mathfrak{q}^{(n)} + (x)$ dừng. (3) Bổ đề Nakayama trong $A$ loại bỏ $x$: chính các lũy thừa ký hiệu $\mathfrak{q}^{(n)}$ dừng. (4) Bổ đề Nakayama trong $A_{\mathfrak{q}}$ cho thấy một lũy thừa của $\mathfrak{q}A_{\mathfrak{q}}$ bằng $0$. Khi đó một xích $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_r = \mathfrak{m}$ có $r \le 1$, vì nếu không thì $\mathfrak{p}_{r - 1}$ sẽ có độ cao ít nhất là $1$. Chú ý rằng $x \notin \mathfrak{q}$, vì $\mathfrak{m}$ là tối tiểu trên $(x)$.

*Một vành Artin.* Mọi iđêan nguyên tố của $A$ đều nằm trong $\mathfrak{m}$. Vậy iđêan nguyên tố duy nhất chứa $x$ là $\mathfrak{m}$, và $A/(x)$ là một vành Noether có chiều $0$. Theo @thm:nart-akizuki nó là vành Artin, và là một vành địa phương nên nó có độ dài hữu hạn $\ell(A/(x))$ như một $A$-môđun, theo @prop:nart-local-length.

*Lũy thừa ký hiệu.* Cho $\mathfrak{q}^{(n)}$ là các lũy thừa ký hiệu của @def:pdec-symbolic-power. Chúng giảm dần, và theo @prop:pdec-symbolic mỗi lũy thừa là $\mathfrak{q}$-nguyên sơ. Các iđêan $J_n = \mathfrak{q}^{(n)} + (x)$ cũng giảm dần. Mỗi $A/J_n$ là một thương của $A/(x)$, nên theo @thm:flen-length-additive các độ dài $\ell(A/J_n)$ tăng dần và bị chặn bởi $\ell(A/(x))$. Do đó $\ell(J_n/J_{n + 1}) = 0$ với $n$ đủ lớn. Cố định một $n$ như vậy, để $J_n = J_{n + 1}$.

Cho $a \in \mathfrak{q}^{(n)}$. Khi đó $a = b + cx$ với $b \in \mathfrak{q}^{(n + 1)}$ và $c \in A$. Vậy $cx = a - b$ nằm trong $\mathfrak{q}^{(n)}$. Iđêan này là $\mathfrak{q}$-nguyên sơ và $x \notin \mathfrak{q}$, nên $c \in \mathfrak{q}^{(n)}$. Như vậy
$$ \mathfrak{q}^{(n)} = \mathfrak{q}^{(n + 1)} + x \mathfrak{q}^{(n)} . $$
Môđun hữu hạn sinh $M = \mathfrak{q}^{(n)}/\mathfrak{q}^{(n + 1)}$ thỏa mãn $M = xM \subseteq \mathfrak{m} M$. Theo bổ đề Nakayama (A6, @thm:jrad-nakayama), $M = 0$ và $\mathfrak{q}^{(n)} = \mathfrak{q}^{(n + 1)}$.

*Trở lại một vành địa phương.* Cho $\iota : A \to A_{\mathfrak{q}}$. Khi đó $\mathfrak{q}^{(n)} = \iota^{-1}(\mathfrak{q}^n A_{\mathfrak{q}})$, và theo @lem:lclz-ideals iđêan $\mathfrak{q}^n A_{\mathfrak{q}}$ là mở rộng của $\mathfrak{q}^{(n)}$. Điều tương tự đúng với $n + 1$. Vậy, với $\mathfrak{n} = \mathfrak{q} A_{\mathfrak{q}}$,
$$ \mathfrak{n}^n = \mathfrak{q}^{(n)} A_{\mathfrak{q}} = \mathfrak{q}^{(n + 1)} A_{\mathfrak{q}} = \mathfrak{n}^{n + 1} = \mathfrak{n} \cdot \mathfrak{n}^n . $$
Bổ đề Nakayama trong vành địa phương $A_{\mathfrak{q}}$ cho $\mathfrak{n}^n = 0$. Một iđêan lũy linh nằm trong mọi iđêan nguyên tố, nên $\mathfrak{n}$ là iđêan nguyên tố duy nhất của $A_{\mathfrak{q}}$. Do đó $\operatorname{ht}(\mathfrak{q}) = \dim A_{\mathfrak{q}} = 0$.
:::

::: example ex:kpit-symbolic-stop (Chứng minh trên một ví dụ)
Cho $A = k[u, v]_{(u, v)}/(u^2 v)$, với phần tử $u + v$ đóng vai trò của $x$ và iđêan nguyên tố $\mathfrak{q} = (u)$. Ở đây $A/(u + v) \cong k[u]_{(u)}/(u^3)$ có độ dài $3$, nên $\mathfrak{m} = (u, v)$ là tối tiểu trên $(u + v)$. Trong $A_{\mathfrak{q}}$ phần tử $v$ khả nghịch, nên ở đó $u^2 = 0$. Do đó $\mathfrak{q}^{(1)} = (u)$, và với $n \ge 2$ iđêan $\mathfrak{q}^{(n)}$ là hạt nhân của $A \to A_{\mathfrak{q}}$, tức là $(u^2)$. Các iđêan $\mathfrak{q}^{(n)} + (u + v)$ là $(u, v)$ khi $n = 1$ và $(u^2, u + v)$ khi $n \ge 2$, với các thương có độ dài $1, 2, 2, \dots$. Bước cuối cho $(\mathfrak{q}A_{\mathfrak{q}})^2 = 0$, nên $\operatorname{ht}(\mathfrak{q}) = 0$.

Hãy so sánh với $k[u, v]_{(u, v)}$, phần tử $v$ và $\mathfrak{q} = (u)$. Ở đó $\mathfrak{q}^{(n)} + (v) = (u^n, v)$ giảm mãi không dừng. Thương theo $(v)$ có độ dài vô hạn, vì $\mathfrak{m}$ không tối tiểu trên $(v)$.
:::

Trong một miền nguyên, chặn này đạt được.

::: proposition prop:kpit-principal-prime (Iđêan nguyên tố chính có độ cao một)
Cho $A$ là một miền Noether và $x \neq 0$ là một phần tử không khả nghịch. Mọi iđêan nguyên tố tối tiểu trên $(x)$ đều có độ cao $1$. Đặc biệt, một iđêan nguyên tố chính khác không của $A$ có độ cao $1$.
:::

::: lean prop:kpit-principal-prime
:::

Chứng minh là @exr:kpit-principal-prime. Xét một đa thức khác hằng $f$ trong $A = k[x_1, \dots, x_n]$ trên một trường. Các iđêan nguyên tố tối tiểu của $(f)$ là các iđêan $(g)$, với $g$ chạy qua các nhân tử bất khả quy của $f$. Vậy trong trường hợp đó, @cor:nlst-polynomial-dimension đã cho kết luận, và tập không điểm của $f$ là một hợp các siêu mặt (@fig:kpit-hypersurface). Định lý còn áp dụng được cho các vành không có phân tích duy nhất.

::: figure fig:kpit-hypersurface {fig=a7-kpit-hypersurface width=0.6}
Tập không điểm của $f = z(x^2 + y^2 - 1)$ trong $\mathbb{R}^3$. Nó có hai thành phần, mặt phẳng $z = 0$ và mặt trụ $x^2 + y^2 = 1$, cắt nhau theo một đường tròn. Cả hai đều là mặt, và các iđêan nguyên tố tối tiểu $(z)$ và $(x^2 + y^2 - 1)$ của $(f)$ có độ cao $1$.
:::

::: example ex:kpit-quadric-cone (Một nón theo bốn biến)
Cho $A = k[x, y, z, w]/(xw - yz)$, một miền nguyên có chiều $3$ vì $xw - yz$ bất khả quy. Các iđêan nguyên tố của $A$ chứa $x$ đến từ các iđêan nguyên tố của $k[x, y, z, w]$ chứa $(x, yz)$. Vậy các iđêan nguyên tố tối tiểu của $(x)$ trong $A$ là $(x, y)$ và $(x, z)$, và cả hai có độ cao $1$ theo @prop:kpit-principal-prime. Trong $k[x, y, z, w]$ chúng có độ cao $2$. @sec:kpit-consequences chứng tỏ rằng chúng không phải iđêan chính trong $A$.
:::

::: check chk:kpit-principal
1. Trong $\mathbb{Z}$, tìm các iđêan nguyên tố tối tiểu trên $(12)$ và độ cao của chúng.
2. Cho $A$ là một vành Noether và $x \in A$ lũy linh. Những iđêan nguyên tố nào là tối tiểu trên $(x)$, và độ cao của chúng là bao nhiêu?
:::
