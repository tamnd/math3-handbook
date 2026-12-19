---
title: Sự tồn tại và tính duy nhất của bao đóng đại số
source: content/A5-galois-theory/11-algebraic-closure/02-aclo-closure.md
source_hash: "3a2f4519"
translator: agent
reviewed_by: ""
---

Trường $\overline{\mathbb{Q}}$ được tìm thấy bên trong $\mathbb{C}$. Một trường như $\mathbb{F}_p$ hay $\mathbb{F}_p(t)$ không nằm trong một trường đóng đại số nào đã biết, nên ta phải dựng một trường như vậy. Mục này dựng nó từ một vành đa thức có một biến cho mỗi đa thức, rồi chỉ ra rằng kết quả là duy nhất sai khác một đẳng cấu.

## Bao đóng đại số

::: definition def:aclo-closure (Bao đóng đại số)
Cho $K$ là một trường. Một **bao đóng đại số** của $K$ là một mở rộng $L/K$ sao cho $L$ đại số trên $K$ và $L$ đóng đại số. Ta viết $\overline{K}$ cho một bao đóng đại số của $K$.
:::

Hai điều kiện kéo về hai hướng ngược nhau. Điều kiện đại số trên $K$ giữ cho $L$ nhỏ, còn điều kiện đóng đại số làm cho $L$ lớn. Theo @prop:aclo-qbar-closed, $\overline{\mathbb{Q}}$ là một bao đóng đại số của $\mathbb{Q}$. Trường $\mathbb{C}$ là một bao đóng đại số của $\mathbb{R}$, vì $[\mathbb{C} : \mathbb{R}] = 2$. Nhưng $\mathbb{C}$ không phải là một bao đóng đại số của $\mathbb{Q}$, vì $\pi$ không đại số trên $\mathbb{Q}$. Tổng quát hơn, nếu $L/K$ là một mở rộng bất kỳ với $L$ đóng đại số thì các phần tử của $L$ đại số trên $K$ tạo thành một bao đóng đại số của $K$, cũng theo @prop:aclo-qbar-closed.

## Phép dựng của Artin

Việc ghép thêm một nghiệm cho ra một nghiệm của một đa thức (@cor:rquo-root-exists). Để có cùng lúc một nghiệm của mọi đa thức, Artin lấy một biến cho mỗi đa thức.

::: theorem thm:aclo-existence (Mọi trường đều có bao đóng đại số)
Cho $K$ là một trường. Khi đó $K$ có một bao đóng đại số.
:::

::: proof
**Bước 1: một nghiệm cho mỗi đa thức.** Cho $S$ là tập các đa thức monic trong $K[x]$ có bậc ít nhất 1. Cho $R = K[x_f : f \in S]$ là vành đa thức có một biến $x_f$ cho mỗi $f \in S$, và cho $I$ là iđêan của $R$ sinh bởi các phần tử $f(x_f)$.

Ta khẳng định rằng $I \neq R$. Giả sử $1 \in I$. Khi đó
$$ 1 = g_1 f_1(x_{f_1}) + \dots + g_n f_n(x_{f_n}) $$
với một số $f_1, \dots, f_n \in S$ và $g_1, \dots, g_n \in R$. Các $g_i$ chỉ dùng hữu hạn biến. Theo @thm:splf-existence, có một mở rộng hữu hạn $F/K$ trong đó mỗi $f_i$ có một nghiệm $\alpha_i$. Thế $\alpha_i$ vào $x_{f_i}$ và 0 vào mọi biến khác. Đây là một đồng cấu vành $R \to F$. Nó gửi mỗi $f_i(x_{f_i})$ tới $f_i(\alpha_i) = 0$, nên nó gửi vế phải tới 0 và vế trái tới 1. Điều này không thể xảy ra, nên $I \neq R$.

Theo @prop:rquo-maximal-exists, $I$ nằm trong một iđêan tối đại $\mathfrak{m}$ của $R$. Đặt $E_1 = R/\mathfrak{m}$. Nó là một trường, và ánh xạ $K \to E_1$ là đơn ánh, vì mọi đồng cấu trường đều là đơn ánh. Vậy $E_1$ là một mở rộng của $K$. Với mỗi $f \in S$, lớp $\bar x_f$ của $x_f$ thỏa mãn $f(\bar x_f) = 0$, vì $f(x_f) \in \mathfrak{m}$. Vậy mọi $f \in S$ đều có một nghiệm trong $E_1$. Trường $E_1$ được sinh trên $K$ bởi các phần tử $\bar x_f$, là các phần tử đại số, nên $E_1$ đại số trên $K$ theo @thm:fext-algebraic-subfield.

**Bước 2: lặp lại.** Áp dụng bước 1 cho $E_1$ để được $E_2$, rồi cho $E_2$ để được $E_3$, và cứ thế. Điều này cho một xích $K \subseteq E_1 \subseteq E_2 \subseteq \cdots$ trong đó mọi đa thức bậc ít nhất 1 trên $E_n$ đều có một nghiệm trong $E_{n+1}$. Cho $E$ là hợp của xích. Nó là một trường, vì hai phần tử bất kỳ cùng nằm trong một $E_n$.

**Bước 3: $E$ là một bao đóng đại số.** Mỗi $E_{n+1}$ đại số trên $E_n$, nên mỗi $E_n$ đại số trên $K$, theo @thm:fext-algebraic-tower và quy nạp. Vậy $E$ đại số trên $K$. Cho $f \in E[x]$ có bậc ít nhất 1. Hữu hạn hệ số của nó nằm trong một $E_n$ nào đó, nên $f$ có một nghiệm trong $E_{n+1} \subseteq E$. Vậy $E$ đóng đại số.
:::

@fig:aclo-artin cho thấy bước 1 với $K = \mathbb{Q}$.

::: figure fig:aclo-artin {fig=a5-aclo-artin width=0.95}
Phép dựng của Artin với $K = \mathbb{Q}$. Trái: vành $R$ có một biến $x_f$ cho mỗi đa thức monic $f$, chẳng hạn $x^2 - 2$, $x^2 + 1$ và $x^3 - x - 1$, và iđêan $I$ được sinh bởi các phần tử $f(x_f)$. Phải: trong trường $E_1 = R/\mathfrak{m}$, lớp $\bar x_f$ là một nghiệm của $f$, nên mọi đa thức hữu tỉ đều có một nghiệm trong $E_1$.
:::

Trường $E_1$ đã phụ thuộc vào một lựa chọn, đó là iđêan tối đại $\mathfrak{m}$, có được từ bổ đề Zorn. Vậy chứng minh không mô tả $\overline{K}$ một cách cụ thể. Với $K = \mathbb{Q}$, nó cho một trường đẳng cấu với $\overline{\mathbb{Q}}$, theo định lý tiếp theo, nhưng nó không đặt trường đó vào bên trong $\mathbb{C}$. Có thể chỉ ra rằng $E_1$ đã đóng đại số, nên bước 2 là không cần thiết, nhưng chứng minh điều đó dài hơn.

::: pitfall pit:aclo-one-polynomial (Nghiệm của từng đa thức một là không đủ)
Lấy trường phân rã của hết đa thức này đến đa thức khác thì được với một trường đếm được, vì các đa thức của nó có thể liệt kê được (@exr:aclo-countable-construction). Với một trường như $\mathbb{Q}(t_r : r \in \mathbb{R})$, các đa thức không thể liệt kê thành một dãy, và một xích các trường phân rã đánh chỉ số bởi $\mathbb{N}$ không bao giờ đạt tới tất cả chúng. Vành $R$ xử lý tất cả chúng cùng một lúc.
:::

## Mở rộng các phép nhúng

Tính duy nhất đến từ một định lý về các phép nhúng. Chương 2 đã mở rộng một đẳng cấu từ $K$ lên $K(\alpha)$ (@thm:splf-extension). Bổ đề Zorn mở rộng nó lên một mở rộng đại số bất kỳ, miễn là trường đích đóng đại số.

::: theorem thm:aclo-uniqueness (Mở rộng phép nhúng và tính duy nhất)
Cho $L/K$ là một mở rộng đại số, cho $C$ là một trường đóng đại số, và cho $\sigma \colon K \to C$ là một đồng cấu trường.

1. Có một đồng cấu $\tau \colon L \to C$ với $\tau(c) = \sigma(c)$ với mọi $c \in K$.
2. Nếu thêm nữa $L$ đóng đại số và $C$ đại số trên $\sigma(K)$ thì mọi $\tau$ như vậy là một đẳng cấu.

Nói riêng, nếu $L$ và $L'$ là hai bao đóng đại số của $K$ thì có một đẳng cấu $L \to L'$ là ánh xạ đồng nhất trên $K$.
:::

::: proof
1. Cho $P$ là tập các cặp $(M, \rho)$ với $K \subseteq M \subseteq L$ là một trường trung gian và $\rho \colon M \to C$ là một đồng cấu mở rộng $\sigma$. Sắp thứ tự $P$ bởi $(M, \rho) \leq (M', \rho')$ khi $M \subseteq M'$ và $\rho'$ mở rộng $\rho$. Tập $P$ khác rỗng, vì nó chứa $(K, \sigma)$. Một xích $(M_i, \rho_i)$ có một cận trên: hợp $M$ của các $M_i$ là một trường, và $\rho(a) = \rho_i(a)$ với $a \in M_i$ là một đồng cấu được định nghĩa tốt trên nó. Theo bổ đề Zorn (@thm:fld-zorn), $P$ có một phần tử tối đại $(M, \rho)$.

Giả sử $M \neq L$, và cho $\alpha \in L \setminus M$. Nó đại số trên $M$, với đa thức tối tiểu $m$. Đa thức $m^\rho$, có được bằng cách áp dụng $\rho$ vào các hệ số của $m$ như ở Chương 2, có một nghiệm $\beta$ trong $C$, vì $C$ đóng đại số. Theo @thm:splf-extension, $\rho$ mở rộng thành một đồng cấu $M(\alpha) \to C$ với $\alpha \mapsto \beta$. Điều này mâu thuẫn với tính tối đại của $(M, \rho)$. Vậy $M = L$, và $\tau = \rho$.

2. Ảnh $\tau(L)$ là một trường đẳng cấu với $L$, nên nó đóng đại số. Cho $c \in C$. Nó đại số trên $\sigma(K) \subseteq \tau(L)$, nên đa thức tối tiểu của nó trên $\tau(L)$ có bậc 1 theo @thm:aclo-closed-equiv. Vậy $c \in \tau(L)$, và $\tau$ là toàn ánh. Một đồng cấu trường là đơn ánh, nên $\tau$ là một đẳng cấu.

Với khẳng định cuối, lấy $C = L'$ và cho $\sigma$ là phép bao hàm $K \to L'$. Trường $L'$ đại số trên $K$, nên phần 2 áp dụng được.
:::

Đẳng cấu trong định lý không duy nhất. Lấy $K = \mathbb{R}$ và $L = L' = \mathbb{C}$. Cả ánh xạ đồng nhất lẫn phép liên hợp phức đều là các đẳng cấu trên $\mathbb{R}$. Với $K = \mathbb{Q}$, có không đếm được tự đẳng cấu của $\overline{\mathbb{Q}}$ trên $\mathbb{Q}$ (@exr:aclo-galois-qbar). Vì vậy ta nói “một” bao đóng đại số, và $\overline{K}$ chỉ gọi tên nó sai khác một đẳng cấu mà ta không cố định.

Phần 1 có một ứng dụng riêng. Mọi mở rộng đại số của $K$ đều nhúng được vào $\overline{K}$ trên $K$. Vậy ta có thể xem mọi mở rộng đại số của $K$ là các trường con của một trường duy nhất. Với $K = \mathbb{Q}$, mọi trường số đều nhúng được vào $\overline{\mathbb{Q}}$, và do đó vào $\mathbb{C}$.

## Bao đóng đại số của một trường hữu hạn

Với $K = \mathbb{F}_p$, bao đóng có thể được mô tả qua các trường con hữu hạn của nó. Công cụ chính là @thm:ffld-subfields: các trường con của $\mathbb{F}_{p^n}$ là các $\mathbb{F}_{p^m}$ với $m \mid n$.

::: proposition prop:aclo-fpbar (Bao đóng đại số của $\mathbb{F}_p$)
Cho $\Omega$ là một bao đóng đại số của $\mathbb{F}_p$.

1. Với mỗi $m \geq 1$, $\Omega$ có đúng một trường con có $p^m$ phần tử, đó là tập các nghiệm của $x^{p^m} - x$. Gọi nó là $\mathbb{F}_{p^m}$.
2. $\mathbb{F}_{p^m} \subseteq \mathbb{F}_{p^n}$ đúng khi $m \mid n$.
3. $\Omega$ là hợp của xích $\mathbb{F}_{p^{1!}} \subset \mathbb{F}_{p^{2!}} \subset \mathbb{F}_{p^{3!}} \subset \cdots$.
:::

::: proof
1. Đa thức $x^{p^m} - x$ phân rã trên $\Omega$ và có đạo hàm $-1$, nên nó có $p^m$ nghiệm phân biệt. Chúng tạo thành một trường theo @thm:ffld-existence. Mọi trường con $F$ có $p^m$ phần tử đều thỏa mãn $a^{p^m} = a$ với mọi $a \in F$, vì $F^\times$ có cấp $p^m - 1$. Vậy $F$ chứa trong tập các nghiệm, và hai tập có cùng số phần tử.
2. Đây là @thm:ffld-subfields áp dụng cho $\mathbb{F}_{p^n}$, vì cả hai trường đều nằm trong $\Omega$ và mỗi trường là trường con duy nhất có cỡ của nó.
3. Theo phần 2, các trường tạo thành một xích, vì $n! \mid (n + 1)!$. Cho $\alpha \in \Omega$. Nó đại số trên $\mathbb{F}_p$ với một bậc $m$ nào đó, nên $\mathbb{F}_p(\alpha)$ có $p^m$ phần tử và bằng $\mathbb{F}_{p^m}$ theo phần 1. Vì $m \mid m!$, phần 2 cho $\alpha \in \mathbb{F}_{p^{m!}}$.
:::

@fig:aclo-fpbar cho thấy xích của phần 3 và các trường con $\mathbb{F}_{p^m}$ với $m \mid 12$.

::: figure fig:aclo-fpbar {fig=a5-aclo-fpbar width=0.95}
Trái: xích $\mathbb{F}_p \subset \mathbb{F}_{p^2} \subset \mathbb{F}_{p^6} \subset \mathbb{F}_{p^{24}} \subset \mathbb{F}_{p^{120}}$ của các trường $\mathbb{F}_{p^{n!}}$, có hợp là $\overline{\mathbb{F}}_p$. Phải: các trường con $\mathbb{F}_{p^m}$ với $m \mid 12$, sắp theo quan hệ chia hết. Mỗi trường đó nằm trong $\mathbb{F}_{p^{24}}$, và do đó nằm trong xích.
:::

Mệnh đề cũng giúp đếm phần tử. Một phần tử của $\Omega$ có bậc đúng bằng 6 trên $\mathbb{F}_2$ khi nó nằm trong $\mathbb{F}_{64}$ nhưng không nằm trong trường con thực sự nào trong các trường $\mathbb{F}_8$, $\mathbb{F}_4$ và $\mathbb{F}_2$. Vì $\mathbb{F}_8 \cap \mathbb{F}_4 = \mathbb{F}_2$, có $64 - 8 - 4 + 2 = 54$ phần tử như vậy. Mỗi đa thức bậc sáu bất khả quy trên $\mathbb{F}_2$ có 6 phần tử trong số đó làm nghiệm, nên có $54/6 = 9$ đa thức bậc sáu bất khả quy.

Trường $\Omega$ vô hạn, như mọi trường đóng đại số. Nó đếm được, vì là một hợp đếm được của các tập hữu hạn (@prop:card-countable-union). Mọi phần tử khác không của nó đều là căn của đơn vị, vì mỗi $a \in \mathbb{F}_{p^m}$ khác không có $a^{p^m - 1} = 1$.

## Hướng tới lý thuyết Galois vô hạn

Chương 12 nghiên cứu các tự đẳng cấu của một bao đóng đại số. Với $\Omega = \overline{\mathbb{F}}_p$, ánh xạ Frobenius $\operatorname{Fr}(a) = a^p$ là một tự đẳng cấu của $\Omega$ trên $\mathbb{F}_p$. Hạn chế của nó lên mỗi $\mathbb{F}_{p^n}$ sinh ra nhóm cyclic $\operatorname{Gal}(\mathbb{F}_{p^n}/\mathbb{F}_p)$ cấp $n$ (@thm:ffld-galois-cyclic). Nhưng các lũy thừa của $\operatorname{Fr}$ không phải là tất cả các tự đẳng cấu của $\Omega$. Chương 12 tìm phần còn lại, và hóa ra nhóm đó là nhóm các số nguyên profinite $\widehat{\mathbb{Z}}$.

Với $\overline{\mathbb{Q}}$, nhóm các tự đẳng cấu trên $\mathbb{Q}$ hạn chế toàn ánh lên $\operatorname{Gal}(L/\mathbb{Q})$ với mọi mở rộng Galois hữu hạn $L/\mathbb{Q}$ trong $\overline{\mathbb{Q}}$, theo @thm:aclo-uniqueness. Phép liên hợp phức là một phần tử của nó. Vậy mọi nhóm Galois hữu hạn trên $\mathbb{Q}$ là một nhóm thương của nó. Nhóm này là đối tượng chính của lý thuyết số đại số, và nó còn rất xa mới được hiểu rõ.

::: check chk:aclo-closure
1. $\mathbb{C}$ có phải là một bao đóng đại số của $\mathbb{Q}(i)$ không? $\overline{\mathbb{Q}}$ thì sao?
2. Trong phép dựng của Artin với $K = \mathbb{F}_2$, hãy gọi tên các biến cho các đa thức monic bậc 1 và bậc 2. Những lớp $\bar x_f$ nào nằm trong $\mathbb{F}_2$?
3. Tìm $n$ nhỏ nhất sao cho $\mathbb{F}_{p^{n!}}$ chứa $\mathbb{F}_{p^{5}}$, $\mathbb{F}_{p^8}$ và $\mathbb{F}_{p^9}$.
:::
