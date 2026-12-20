---
title: Điều kiện dây chuyền giảm
source: content/A4-rings/11-noetherian-rings/08-noeth-artinian.md
source_hash: "a9a206ce"
translator: agent
reviewed_by: ""
---

## Vành Artin

Lật ngược điều kiện dây chuyền.

::: definition def:noeth-artinian (Vành Artin)
Một vành $R$ là một **vành Artin** nếu mọi dây chuyền giảm các iđêan $I_1 \supseteq I_2 \supseteq I_3 \supseteq \cdots$ đều dừng: có một $n$ với $I_m = I_n$ với mọi $m \geq n$. Một môđun là *môđun Artin* nếu mọi dây chuyền giảm các môđun con đều dừng.
:::

::: lean def:noeth-artinian
:::

Các số nguyên là vành Noether, nhưng không phải là vành Artin. Dây chuyền
$$ 2\mathbb{Z} \supsetneq 4\mathbb{Z} \supsetneq 8\mathbb{Z} \supsetneq 16\mathbb{Z} \supsetneq \cdots $$
không bao giờ dừng, như @fig:noeth-artinian cho thấy. Mỗi iđêan trong đó có chỉ số $2$ trong iđêan đứng trước. Mọi số nguyên tố $p$ cho một dây chuyền như vậy với $p^k \mathbb{Z}$.

::: figure fig:noeth-artinian {fig=a4-noeth-artinian width=0.85}
Dây chuyền giảm $2\mathbb{Z} \supsetneq 4\mathbb{Z} \supsetneq 8\mathbb{Z} \supsetneq 16\mathbb{Z}$ trong $\mathbb{Z}$, với các số nguyên từ $0$ đến $32$ trên mỗi hàng. Hàng $k$ đánh dấu các bội của $2^k$, bằng một nửa số dấu của hàng phía trên. Dây chuyền tiếp tục với $32\mathbb{Z}$, $64\mathbb{Z}$, và cứ thế, và nó không bao giờ dừng.
:::

Cùng lập luận đó dùng được trong mọi miền không phải là trường.

::: proposition prop:noeth-artinian-domain (Một miền Artin là một trường)
Cho $R$ là một miền Artin. Khi đó $R$ là một trường.
:::

::: proof
Cho $a \in R$ khác không. Dây chuyền $(a) \supseteq (a^2) \supseteq (a^3) \supseteq \cdots$ dừng, nên $(a^n) = (a^{n+1})$ với một $n$ nào đó. Khi đó $a^n = r a^{n+1}$ với một $r \in R$ nào đó, và $a^n (1 - ra) = 0$. Vì $R$ là một miền và $a^n \neq 0$, ta được $ra = 1$. Vậy $a$ khả nghịch.
:::

::: lean prop:noeth-artinian-domain
:::

Một thương $R/I$ của một vành Artin là vành Artin, theo phép tương ứng của @thm:rquo-correspondence, như trong @prop:noeth-quotient. Nếu $P$ là một iđêan nguyên tố của một vành Artin $R$, thì $R/P$ là một miền Artin, nên là một trường. Vậy trong một vành Artin, mọi iđêan nguyên tố đều tối đại.

## Các ví dụ

::: proposition prop:noeth-artinian-examples (Vành hữu hạn và vành hữu hạn chiều)
1. Mọi vành hữu hạn đều là vành Artin và vành Noether.
2. Cho $F$ là một trường và $R$ là một vành chứa $F$ như một vành con và có số chiều hữu hạn như một không gian vectơ trên $F$. Khi đó $R$ là vành Artin và vành Noether. Đặc biệt, $F[x]/(f)$ là vành Artin và vành Noether với mọi $f \in F[x]$ khác không.
:::

::: proof
1. Trong một dây chuyền thực sự các iđêan của một vành hữu hạn, số phần tử thay đổi sau mỗi bước. Vậy một dây chuyền thực sự theo chiều nào cũng có ít hơn $|R|$ bước.
2. Mọi iđêan của $R$ là một không gian con trên $F$, vì nó đóng với phép nhân với các phần tử của $F \subseteq R$. Một bao hàm thực sự giữa các không gian con làm thay đổi số chiều. Vậy một dây chuyền thực sự theo chiều nào cũng có không quá $\dim_F R$ bước. Vành $F[x]/(f)$ có số chiều $\deg f$ trên $F$.
:::

::: lean prop:noeth-artinian-examples
:::

Vậy $\mathbb{Z}/n$ với $n \geq 1$, các trường, $F[x]/(x^2)$ và $\mathbb{C}[x, y]/(x^2, y^3)$ là vành Artin. Vành $F[x]$ thì không, vì $(x) \supsetneq (x^2) \supsetneq \cdots$ không bao giờ dừng.

Trong mọi ví dụ, vành Artin cũng là vành Noether. Đây là một định lý: một vành Artin, giao hoán và có $1$ như trong chương này, là vành Noether. A7 chứng minh điều này, cùng với một mô tả các vành đó như tích hữu hạn của các vành Artin, mỗi vành có một iđêan nguyên tố duy nhất.

::: pitfall pit:noeth-pruefer (Môđun Artin không nhất thiết là môđun Noether)
Định lý nói về vành, và nó sai với môđun. Cho $p$ là một số nguyên tố và cho $M$ là $\mathbb{Z}$-môđun $\mathbb{Z}[\tfrac1p]/\mathbb{Z}$. Các phần tử của nó là các lớp của các phân số $a/p^k$. Cho $M_k$ là môđun con gồm các lớp của các bội của $1/p^k$, một nhóm cyclic cấp $p^k$. Nếu một môđun con $N$ chứa lớp của $a/p^k$ với $p \nmid a$, chọn $u$ với $ua \equiv 1 \pmod{p^k}$. Khi đó $u \cdot a/p^k$ bằng $1/p^k$ cộng một số nguyên, nên $N \supseteq M_k$. Nếu các số mũ $k$ của các phần tử của $N$ không bị chặn, thì $N = M$. Ngược lại, $N = M_k$ với $k$ lớn nhất. Vậy các môđun con của $M$ là $M$ và các $M_k$:
$$ 0 = M_0 \subsetneq M_1 \subsetneq M_2 \subsetneq \cdots \subsetneq M . $$
Một dây chuyền giảm gồm các môđun con này phải dừng, còn dây chuyền tăng các $M_k$ thì không. Vậy $M$ là môđun Artin nhưng không phải là môđun Noether.
:::

::: check chk:noeth-artinian
1. Tìm một dây chuyền thực sự các iđêan của $\mathbb{Z}/12$ dài nhất có thể.
2. Những vành nào trong $\mathbb{Q}$, $\mathbb{Z}[x]$, $\mathbb{Z}/8 \times \mathbb{Z}/9$ và $\mathbb{Q}[x]/(x^3)$ là vành Artin?
3. Tìm các iđêan nguyên tố của $\mathbb{Q}[x]/(x^2(x - 1))$, và kiểm tra rằng chúng tối đại.
:::
