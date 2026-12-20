---
title: Tự đồng cấu Frobenius
source: content/T4-elliptic-curves/06-curves-finite-fields/02-ecff-frobenius.md
source_hash: "e89b2688"
translator: agent
reviewed_by: ""
---

Khó tách riêng các điểm trên $\mathbb{F}_q$ chỉ bằng cách đếm. Một ý tưởng tốt hơn là đặt mọi trường hữu hạn đặc số $p$ vào một trường duy nhất, rồi tìm $E(\mathbb{F}_q)$ trong đó như tập điểm bất động của một ánh xạ.

## Các điểm trên bao đóng

Cố định một bao đóng đại số $\overline{\mathbb{F}}_q$ của $\mathbb{F}_q$ (@def:aclo-closure). Nó cũng là một bao đóng đại số của $\mathbb{F}_p$. Theo @prop:aclo-fpbar, với mỗi $n \ge 1$ nó chứa đúng một trường có $q^n$ phần tử, cụ thể là tập các nghiệm của $x^{q^n} - x$. Ta gọi trường đó là $\mathbb{F}_{q^n}$, và $\mathbb{F}_{q^m} \subseteq \mathbb{F}_{q^n}$ khi $m \mid n$. Mọi phần tử của $\overline{\mathbb{F}}_q$ đều nằm trong một $\mathbb{F}_{q^n}$ nào đó. Vậy $E(\overline{\mathbb{F}}_q)$ là hợp của các nhóm hữu hạn $E(\mathbb{F}_{q^n})$, và mọi điểm của nó đều có cấp hữu hạn.

::: definition def:ecff-frobenius (Tự đồng cấu Frobenius)
Cho $E$ là một đường cong eliptic trên $\mathbb{F}_q$. **Tự đồng cấu Frobenius** của $E$ là ánh xạ $\varphi : E(\overline{\mathbb{F}}_q) \to E(\overline{\mathbb{F}}_q)$ cho bởi
$$ \varphi(x, y) = (x^q, y^q) , \qquad \varphi(O) = O . $$
:::

Với $q = p$, ánh xạ này nâng mỗi tọa độ lên lũy thừa $p$, đó là tự đẳng cấu Frobenius $\operatorname{Fr}$ của @def:ffld-frobenius. Với $q = p^k$, nó là $\operatorname{Fr}^k$ trên mỗi tọa độ.

::: proposition prop:ecff-frobenius-hom (Frobenius là một đồng cấu)
Cho $E$ là một đường cong eliptic trên $\mathbb{F}_q$.

(a) $\varphi$ biến $E(\overline{\mathbb{F}}_q)$ vào chính nó, và là một song ánh.

(b) $\varphi(P + Q) = \varphi(P) + \varphi(Q)$ với mọi điểm $P$ và $Q$.

(c) Với mọi $n \ge 1$, một điểm $P$ nằm trong $E(\mathbb{F}_{q^n})$ khi và chỉ khi $\varphi^n(P) = P$. Vậy $E(\mathbb{F}_{q^n})$ là hạt nhân của đồng cấu $\varphi^n - 1 : P \mapsto \varphi^n(P) - P$.
:::

::: proof
Đặt $\sigma(a) = a^q$ trên $\overline{\mathbb{F}}_q$. Nó là một đồng cấu vành, vì là một lũy thừa của ánh xạ Frobenius (@prop:idom-frobenius-hom), và nó là đơn ánh vì miền xác định của nó là một trường. Nó biến mỗi trường hữu hạn $\mathbb{F}_{q^n}$ vào chính trường đó một cách đơn ánh, nên cũng toàn ánh. Vì mọi phần tử đều nằm trong một $\mathbb{F}_{q^n}$ nào đó, $\sigma$ là một tự đẳng cấu của $\overline{\mathbb{F}}_q$. Theo @prop:ffld-roots-xq, $\sigma(a) = a$ với mỗi $a \in \mathbb{F}_q$, nên $\sigma$ giữ cố định các hệ số $a_i$ của $E$.

*Phần (a).* Áp dụng $\sigma$ vào phương trình $y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6$. Vì $\sigma$ bảo toàn tổng và tích và giữ cố định mỗi $a_i$, cặp $(\sigma(x), \sigma(y))$ thỏa mãn cùng phương trình đó. Vậy $\varphi(P)$ nằm trên $E$. Ánh xạ ngược áp dụng $\sigma^{-1}$ vào cả hai tọa độ, nên $\varphi$ là một song ánh.

*Phần (b).* Theo @prop:glaw-formulas, $P + Q$ được tính từ các tọa độ của $P$ và $Q$ bằng các biểu thức hữu tỉ với hệ số trong $\mathbb{F}_q$. Việc chọn giữa các trường hợp $P = O$, $Q = -P$, $P = Q$ và trường hợp tổng quát phụ thuộc vào các đẳng thức giữa những biểu thức như vậy, chẳng hạn $x_1 = x_2$ hay $y_1 + y_2 + a_1x_2 + a_3 = 0$. Tự đẳng cấu $\sigma$ giữ nguyên mọi đẳng thức và giao hoán với mọi biểu thức hữu tỉ có hệ số được nó giữ cố định. Vậy áp dụng $\sigma$ vào các tọa độ của $P + Q$ cho ta các tọa độ của $\varphi(P) + \varphi(Q)$. Trong các trường hợp có $O$, đẳng thức đúng vì $\varphi(O) = O$.

*Phần (c).* Ta có $\varphi^n(x, y) = (x^{q^n}, y^{q^n})$. Một phần tử $a \in \overline{\mathbb{F}}_q$ thỏa mãn $a^{q^n} = a$ khi và chỉ khi nó là một nghiệm của $x^{q^n} - x$, tức là khi $a \in \mathbb{F}_{q^n}$. Vậy $\varphi^n(P) = P$ khi và chỉ khi cả hai tọa độ nằm trong $\mathbb{F}_{q^n}$, và $\varphi^n(O) = O$. Ánh xạ $\varphi^n - 1$ là một đồng cấu, vì nó là hiệu của hai đồng cấu vào một nhóm abel.
:::

Vậy $E(\mathbb{F}_q)$ là tập điểm bất động của $\varphi$, và các điểm trên $\mathbb{F}_{q^2}$ là các điểm được $\varphi^2$ giữ cố định. Xét $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$. Đếm trực tiếp trên $\mathbb{F}_{25}$ ta được 27 điểm. Chín điểm trong số đó được $\varphi$ giữ cố định, còn 18 điểm kia bị hoán đổi theo từng cặp, vì $\varphi^2$ là ánh xạ đồng nhất trên $E(\mathbb{F}_{25})$ (@fig:ecff-frobenius).

::: figure fig:ecff-frobenius {fig=t4-ecff-frobenius width=0.85}
27 điểm của $y^2 = x^3 + x + 1$ trên $\mathbb{F}_{25}$, với $\mathbb{F}_{25} = \mathbb{F}_5(t)$ và $t^2 = 2$. Hàng trên: 9 điểm của $E(\mathbb{F}_5)$, kể cả $O$, được $\varphi$ giữ cố định. Bên dưới: 18 điểm còn lại xếp thành 9 cặp, và các mũi tên cho thấy $\varphi$ hoán đổi hai điểm của mỗi cặp.
:::

## Vết

::: definition def:ecff-trace (Vết Frobenius)
Cho $E$ là một đường cong eliptic trên $\mathbb{F}_q$. **Vết Frobenius** của $E$ là số nguyên
$$ a = q + 1 - \#E(\mathbb{F}_q) . $$
Với $q = p$ nguyên tố, ta cũng viết $a_p$.
:::

Tên gọi này đến từ @lem:ecff-char-poly: $\varphi$ thỏa mãn $\varphi^2 - a\varphi + q = 0$. Trên $E[n]$ với $p \nmid n$, vốn là một $\mathbb{Z}/n$-môđun tự do hạng 2 (@prop:ecff-degree (d)), $\varphi$ tác động bằng một ma trận $2 \times 2$ có vết bằng $a$ modulo $n$ [@silverman2009, Section V.2]. Đường cong $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$ có $a_5 = 6 - 9 = -3$.

## Các tự đồng cấu

Ánh xạ $\varphi$ là một thành viên của cả một họ. Trong chương này, một *tự đồng cấu* của $E$ là một đồng cấu $\psi : E(\overline{\mathbb{F}}_q) \to E(\overline{\mathbb{F}}_q)$ mà các tọa độ được cho bởi các hàm hữu tỉ theo $x$ và $y$ với hệ số trong $\overline{\mathbb{F}}_q$. Các ví dụ là $\varphi$, ánh xạ không, và phép nhân $[m] : P \mapsto mP$ với $m \in \mathbb{Z}$. Các công thức của @prop:glaw-formulas cho thấy tổng và hợp thành của các tự đồng cấu lại là tự đồng cấu. Vậy các tự đồng cấu lập thành một vành, với phép cộng theo giá trị và phép nhân là phép hợp thành. Chương 9 nghiên cứu vành này. Ta viết $m$ thay cho $[m]$ và $\psi\chi$ cho hợp thành $\psi \circ \chi$. Khi đó $\varphi^n - 1$ là một tự đồng cấu, và hạt nhân của nó là $E(\mathbb{F}_{q^n})$.

::: check chk:ecff-frobenius
1. Chứng minh rằng $\varphi$ và $[m]$ giao hoán với mọi số nguyên $m$.
2. Ánh xạ $(x, y) \mapsto (x^2, y^2)$ có biến $y^2 = x^3 + x + 1$ vào chính nó trên $\mathbb{F}_5$ không?
3. Đường cong $y^2 = x^3 - x$ có 8 điểm trên $\mathbb{F}_7$. Tìm vết Frobenius của nó.
:::
