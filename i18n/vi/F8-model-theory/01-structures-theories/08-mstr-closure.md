---
title: "Các phần tử do một tập xác định"
source: content/F8-model-theory/01-structures-theories/08-mstr-closure.md
source_hash: "5b3fc765"
translator: agent
reviewed_by: ""
---

Trong một không gian vectơ, các vectơ $a$ và $b$ xác định $a + b$. Trong trường số phức, số 2 xác định cặp $\{\sqrt{2}, -\sqrt{2}\}$, nhưng nó không phân biệt được hai căn. Mục này biến các ví dụ ấy thành hai khái niệm.

## Hai loại bao đóng

::: definition def:mstr-closure (Bao đóng định nghĩa được và bao đóng đại số)
Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc và $A \subseteq M$.

1. Một phần tử $b \in M$ *định nghĩa được trên* $A$ nếu tập $\{b\}$ định nghĩa được trên $A$. Tập $\operatorname{dcl}(A)$ gồm các phần tử này là **bao đóng định nghĩa được** của $A$.
2. Một phần tử $b \in M$ *đại số trên* $A$ nếu nó nằm trong một tập hữu hạn định nghĩa được trên $A$. Tập $\operatorname{acl}(A)$ gồm các phần tử này là bao đóng đại số của $A$ trong $\mathfrak{M}$. Tên đầy đủ của khái niệm này là **bao đóng đại số trong một cấu trúc**, vì các trường có một loại bao đóng đại số khác.
:::

::: lean def:mstr-closure
:::

Vậy $b \in \operatorname{acl}(A)$ khi và chỉ khi có một công thức $\varphi(x, a)$ trên $A$ và một số $k$ sao cho $\varphi(x, a)$ có đúng $k$ nghiệm trong $\mathfrak{M}$ và $b$ là một trong các nghiệm đó. Với $k = 1$ ta được $\operatorname{dcl}(A)$. Khi cần nêu tên cấu trúc, ta viết $\operatorname{dcl}^{\mathfrak{M}}$ và $\operatorname{acl}^{\mathfrak{M}}$.

::: example ex:mstr-closure-z (Hàm kế tiếp trên các số nguyên)
Cho $S(n) = n + 1$ và $\mathfrak{M} = (\mathbb{Z}, S)$. Số $n \geq 0$ là $S(S(\cdots S(0) \cdots))$ với $n$ chữ $S$, và $-n$ là số $x$ duy nhất với $S(S(\cdots S(x) \cdots)) = 0$. Vậy $\operatorname{dcl}(\{0\}) = \operatorname{acl}(\{0\}) = \mathbb{Z}$. Nhưng $\operatorname{acl}(\emptyset) = \emptyset$. Thật vậy, phép tịnh tiến thêm 1 là một tự đẳng cấu, nên một tập định nghĩa được không cần tham số đóng với cả hai phép tịnh tiến, thêm 1 và bớt 1. Một tập như vậy là tập rỗng hoặc là toàn bộ $\mathbb{Z}$, nên nó không phải là một tập hữu hạn có phần tử.
:::

::: example ex:mstr-closure-field (Một chỗ khác nhau giữa hai bao đóng)
Trong $(\mathbb{C}, +, \cdot)$, số $i$ là một nghiệm của $x^2 + 1 = 0$, và phương trình này có hai nghiệm. Vậy $i \in \operatorname{acl}(\emptyset)$. Phép liên hợp phức là một tự đẳng cấu làm $i$ thay đổi. Vậy tập $\{i\}$ không định nghĩa được nếu không dùng tham số, và $i \notin \operatorname{dcl}(\emptyset)$. Chương 5 chỉ ra rằng trong một trường đóng đại số, $\operatorname{acl}(A)$ là bao đóng đại số, theo nghĩa của các trường, của trường sinh bởi $A$.
:::

::: pitfall pit:mstr-finite-acl (Các cấu trúc hữu hạn)
Trong một cấu trúc hữu hạn, $\operatorname{acl}(\emptyset) = M$, vì $M$ là một tập hữu hạn được định nghĩa bởi $x = x$. Vậy bao đóng đại số chỉ có ích trong các cấu trúc vô hạn.
:::

## Các quy tắc

::: proposition prop:mstr-closure-rules (Các quy tắc cho bao đóng)
Cho $A, B \subseteq M$, và cho $\operatorname{cl}$ là một trong hai bao đóng $\operatorname{dcl}$ và $\operatorname{acl}$ trong $\mathfrak{M}$.

1. Ta có $A \subseteq \operatorname{dcl}(A) \subseteq \operatorname{acl}(A)$.
2. Nếu $A \subseteq B$, thì $\operatorname{cl}(A) \subseteq \operatorname{cl}(B)$.
3. Nếu $b \in \operatorname{cl}(A)$, thì $b \in \operatorname{cl}(A_0)$ với một tập hữu hạn $A_0 \subseteq A$ nào đó.
4. Ta có $\operatorname{cl}(\operatorname{cl}(A)) = \operatorname{cl}(A)$.
5. Ta có $\lvert \operatorname{acl}(A) \rvert \leq \lvert A \rvert + \lvert \mathcal{L} \rvert$.
:::

::: proof
1. Công thức $x = a$ định nghĩa $\{a\}$. Một tập có một phần tử là hữu hạn.

2. Một công thức trên $A$ là một công thức trên $B$.

3. Một công thức chỉ chứa hữu hạn tham số. Lấy $A_0$ là tập các tham số này.

4. Cho $b \in \operatorname{cl}(\operatorname{cl}(A))$. Có một công thức $\varphi(x, c)$ với $c = (c_1, \dots, c_m)$ trong $\operatorname{cl}(A)$ và một số $k$ sao cho $\varphi(x, c)$ có đúng $k$ nghiệm, và $b$ là một trong các nghiệm đó. Với mỗi $i$, chọn một công thức $\psi_i(y_i)$ trên $A$ chỉ có hữu hạn nghiệm, trong đó có $c_i$. Nếu $\operatorname{cl} = \operatorname{dcl}$, ta lấy $k = 1$ và chọn $\psi_i$ sao cho $c_i$ là nghiệm duy nhất của nó. Cho $\delta(y)$ là một $\mathcal{L}$-công thức nói rằng $\varphi(z, y)$ có đúng $k$ nghiệm $z$, và cho $\chi(x)$ là công thức
   $$ \exists y_1 \cdots \exists y_m \, \bigl( \psi_1(y_1) \wedge \dots \wedge \psi_m(y_m) \wedge \delta(y) \wedge \varphi(x, y) \bigr) . $$
   Đây là một công thức trên $A$, và $b$ là một nghiệm của nó, với $y = c$. Chỉ có hữu hạn bộ $y$ thỏa mãn mọi $\psi_i$, và mỗi bộ trong số đó cho nhiều nhất $k$ nghiệm $x$. Vậy $\chi$ có hữu hạn nghiệm, và $b \in \operatorname{acl}(A)$. Trong trường hợp của $\operatorname{dcl}$, bộ $y$ duy nhất có thể có là $c$, và $b$ là nghiệm duy nhất. Bao hàm thức còn lại là quy tắc 1.

5. Có nhiều nhất $\lvert A \rvert + \lvert \mathcal{L} \rvert$ công thức trên $A$. Trong các tập mà chúng định nghĩa, ta lấy những tập hữu hạn. Hợp của tất cả các tập hữu hạn này có nhiều nhất $(\lvert A \rvert + \lvert \mathcal{L} \rvert) \cdot \aleph_0 = \lvert A \rvert + \lvert \mathcal{L} \rvert$ phần tử.
:::

::: lean prop:mstr-closure-rules
:::

Trong chứng minh của quy tắc 4, phần $\delta(y)$ là cần thiết. Với một bộ $y$ khác thay cho $c$, công thức $\varphi(x, y)$ có thể có vô hạn nghiệm.

Quy tắc 3 được gọi là *tính hữu hạn* của bao đóng: mỗi phần tử của bao đóng chỉ cần hữu hạn tham số. Nhờ quy tắc này ta có thể tính các bao đóng bằng các tự đẳng cấu: nếu một tự đẳng cấu của $\mathfrak{M}$ giữ cố định mỗi phần tử của $A$, thì nó ánh xạ mỗi tập định nghĩa được trên $A$ lên chính tập đó (@thm:dfn-automorphism). Khi $A$ vô hạn, có thể có quá ít tự đẳng cấu như vậy, và khi đó trước hết ta chuyển sang một phần hữu hạn của $A$.

::: example ex:mstr-closure-geometry (Các tập và các không gian vectơ)
*Một tập vô hạn.* Ở đây $\operatorname{acl}(A) = \operatorname{dcl}(A) = A$ với mỗi $A$. Cho $b \notin A$ và cho $A_0 \subseteq A$ hữu hạn. Với mỗi $c \in M \setminus A_0$, ánh xạ đổi chỗ $b$ và $c$ là một tự đẳng cấu giữ cố định các phần tử của $A_0$. Vậy một tập định nghĩa được trên $A_0$ và chứa $b$ thì chứa toàn bộ tập vô hạn $M \setminus A_0$. Do đó $b \notin \operatorname{acl}(A_0)$. Theo tính hữu hạn, $b \notin \operatorname{acl}(A)$.

*Một không gian vectơ vô hạn $V$ trên một trường $K$.* Ở đây $\operatorname{acl}(A) = \operatorname{dcl}(A) = \operatorname{span}(A)$. Một tổ hợp tuyến tính của các phần tử của $A$ là giá trị của một hạng thức, nên $\operatorname{span}(A) \subseteq \operatorname{dcl}(A)$. Cho $b \notin \operatorname{span}(A)$, cho $A_0 \subseteq A$ hữu hạn và đặt $W = \operatorname{span}(A_0)$. Cho $v \in V \setminus W$. Mở rộng một cơ sở của $W$ cùng với vectơ $b$ thành một cơ sở của $V$, và mở rộng chính cơ sở ấy của $W$ cùng với $v$ thành một cơ sở của $V$. Vì $W$ có số chiều hữu hạn, số vectơ được thêm vào trong hai trường hợp bằng nhau. Vậy có một tự đẳng cấu của $V$ giữ cố định mỗi phần tử của $W$ và đưa $b$ tới $v$. Do đó một tập định nghĩa được trên $A_0$ và chứa $b$ thì chứa $V \setminus W$. Tập $V \setminus W$ vô hạn: nếu $K$ vô hạn, nó chứa $\lambda b$ với mọi $\lambda \neq 0$, còn nếu $K$ hữu hạn, thì $W$ hữu hạn và $V$ vô hạn. Vậy $b \notin \operatorname{acl}(A_0)$, và $b \notin \operatorname{acl}(A)$ theo tính hữu hạn.
:::

@fig:mstr-closure cho thấy bao đóng của hai điểm trong ba cấu trúc.

::: figure fig:mstr-closure {fig=f8-mstr-closure width=0.95}
Bao đóng đại số của hai điểm tô đặc $a$ và $b$. Trái: trong một tập vô hạn, nó không có điểm nào khác. Giữa: trong một không gian vectơ trên $\mathbb{F}_3$, với $a$ và $b$ độc lập tuyến tính, nó là mặt phẳng gồm 9 vectơ $\lambda a + \mu b$. Phải: trong $(\mathbb{Z}, S)$, nó là toàn bộ xích. Hai cấu trúc đầu là vô hạn, và chỉ một số điểm được vẽ.
:::

## Các mô hình lớn hơn

Các điểm mới của một mở rộng sơ cấp không bao giờ thuộc bao đóng của một tập cũ.

::: proposition prop:mstr-closure-extension (Bao đóng trong một mở rộng sơ cấp)
Cho $\mathfrak{M} \preccurlyeq \mathfrak{N}$ và $A \subseteq M$. Khi đó
$$ \operatorname{dcl}^{\mathfrak{N}}(A) = \operatorname{dcl}^{\mathfrak{M}}(A) \qquad \text{và} \qquad \operatorname{acl}^{\mathfrak{N}}(A) = \operatorname{acl}^{\mathfrak{M}}(A) . $$
Nói riêng, mỗi cấu trúc con sơ cấp của $\mathfrak{N}$ chứa $A$ thì chứa $\operatorname{acl}^{\mathfrak{N}}(A)$.
:::

::: proof
Cho $\varphi(x, a)$ là một công thức trên $A$, và cho $k \in \mathbb{N}$. “Công thức $\varphi(x, a)$ có đúng $k$ nghiệm” là một câu với tham số trong $M$, nên câu này đúng trong $\mathfrak{M}$ khi và chỉ khi nó đúng trong $\mathfrak{N}$. Giả sử câu này đúng. Mỗi nghiệm trong $\mathfrak{M}$ là một nghiệm trong $\mathfrak{N}$, vì $\mathfrak{M} \preccurlyeq \mathfrak{N}$. Cả hai tập nghiệm đều có $k$ phần tử, nên chúng bằng nhau. Do đó các tập hữu hạn định nghĩa được trên $A$ là như nhau trong $\mathfrak{M}$ và trong $\mathfrak{N}$. Hợp của tất cả các tập này là bao đóng đại số, và hợp của những tập có một phần tử là bao đóng định nghĩa được.
:::

::: lean prop:mstr-closure-extension
:::

Vậy các số thực đại số nằm trong mỗi cấu trúc con sơ cấp của trường số thực, đúng như @ex:mstr-countable-reals: chúng nằm trong $\operatorname{dcl}(\emptyset)$.

::: remark rem:mstr-extend-dcl (Ánh xạ bộ phận và bao đóng định nghĩa được)
Một ánh xạ sơ cấp bộ phận $f \colon A \to N$ từ $\mathfrak{M}$ tới $\mathfrak{N}$ mở rộng được theo đúng một cách thành một ánh xạ sơ cấp bộ phận $\operatorname{dcl}(A) \to N$. Nếu $b$ là nghiệm duy nhất của $\varphi(x, a)$, thì $\varphi(x, f(a))$ có đúng một nghiệm trong $\mathfrak{N}$, và $b$ phải được đưa tới nghiệm đó. Ánh xạ này là sơ cấp bộ phận: một công thức $\theta(b, a')$ đúng khi và chỉ khi $\exists x \, (\varphi(x, a) \wedge \theta(x, a'))$ đúng, và $f$ giữ nguyên chân trị của công thức thứ hai này. Trường hợp có nhiều phần tử $b$ được xét theo cùng cách.
:::

::: check chk:mstr-closure
1. Trong trường $(\mathbb{Q}, +, \cdot)$, tập $\operatorname{dcl}(\{2\})$ là gì?
2. Tìm $\operatorname{acl}(\{0, 5\})$ trong thứ tự $(\mathbb{Z}, <)$.
3. Một tự đẳng cấu của một tập vô hạn giữ cố định mọi điểm, có thể trừ $b$. Nó đưa $b$ tới đâu? Vì sao ví dụ không dùng các ánh xạ như vậy?
:::
