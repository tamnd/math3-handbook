---
title: "Khử lượng từ"
source: content/F8-model-theory/05-algebraically-closed-fields/02-acfm-elimination.md
source_hash: "4fe7d52e"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng lý thuyết $\operatorname{ACF}$ có tính chất khử lượng từ. Một chứng minh dùng chung cho mọi đặc số. Công cụ là tiêu chuẩn của Chương 4, và phần đại số là tính duy nhất của bao đóng đại số.

## Định lý

::: theorem thm:acfm-elimination (Khử lượng từ cho các trường đóng đại số)
Lý thuyết $\operatorname{ACF}$ có tính chất khử lượng từ. Vậy với mỗi $\mathcal{L}_{\mathrm{ring}}$-công thức $\varphi(x)$, có một công thức không có lượng từ $\theta(x)$ sao cho $\operatorname{ACF} \models \forall x \, (\varphi(x) \leftrightarrow \theta(x))$.
:::

Ta dùng điều kiện 2 của @thm:qelm-test. Cho $\mathfrak{M}$ và $\mathfrak{N}$ là các trường đóng đại số có một cấu trúc con chung $\mathfrak{A}$. Cho $\varphi(x, a)$ là một hội các literal theo một biến $x$, với một bộ $a$ trong $A$. Ta phải chỉ ra rằng nếu có một nghiệm trong $M$ thì có một nghiệm trong $N$. Ngôn ngữ có các hằng $0$ và $1$, nên $A$ không rỗng, và $A$ là một miền nguyên.

Miền nguyên $A$ đã xác định đặc số. Câu $\chi_n$ không có lượng từ, nên có cùng chân trị trong $\mathfrak{A}$, trong $\mathfrak{M}$ và trong $\mathfrak{N}$ (@prop:fol-substructure-qf). Vậy $M$ và $N$ có cùng đặc số, mặc dù $\operatorname{ACF}$ không quyết định đặc số.

Như Chương 4 nhận xét sau @thm:qelm-test, ta có thể làm cho $\mathfrak{A}$ lớn hơn nếu $M$ và $N$ chứa các bản sao của cấu trúc lớn hơn ấy trên $A$. Ta làm việc này hai lần, như @fig:acfm-test cho thấy.

::: figure fig:acfm-test {fig=f8-acfm-test width=0.95}
Hai trường của tiêu chuẩn. Mỗi trường chứa miền nguyên $A$, trường các thương $k$ của miền nguyên này và bao đóng đại số $C$ của $k$, và hai bản sao của $C$ được đồng nhất với nhau. Một nghiệm $b$ của một phương trình không tầm thường nằm trong $C$. Một nghiệm của một hệ không có phương trình nào có thể nằm ngoài $C$, và khi đó $N$ có một nghiệm khác. Hình vẽ bỏ qua các cỡ: $M$ và $N$ có thể có cỡ vô hạn tùy ý.
:::

::: lemma lem:acfm-common-closure (Một trường con đóng đại số chung)
Cho $M$ và $N$ là các trường đóng đại số có một vành con chung $A$. Khi đó có một trường con $C$ của $M$ và một phép nhúng $\tau \colon C \to N$ thỏa mãn $\tau(c) = c$ với mọi $c \in A$, sao cho $C$ đóng đại số và mỗi phần tử của $M$ đại số trên $A$ đều nằm trong $C$.
:::

::: proof
Gọi $k_M$ là tập các thương $u / v$ trong $M$ với $u, v \in A$ và $v \neq 0$, và gọi $k_N$ là tập tương tự trong $N$. Theo @cor:idom-smallest-field, cả hai là trường con, và các ánh xạ $\operatorname{Frac} A \to k_M$ và $\operatorname{Frac} A \to k_N$ của @thm:idom-universal là các đẳng cấu. Vậy có một đẳng cấu $\sigma \colon k_M \to k_N$ thỏa mãn $\sigma(u / v) = u / v$.

Gọi $C$ là tập các phần tử của $M$ đại số trên $k_M$, và gọi $C'$ là tập tương tự trong $N$ trên $k_N$. Theo @prop:aclo-qbar-closed, cả hai là trường đóng đại số. Vậy $C$ là một bao đóng đại số của $k_M$, và $C'$ là một bao đóng đại số của $k_N$. Theo @thm:aclo-uniqueness, ánh xạ $\sigma$ mở rộng được thành một đẳng cấu $\tau \colon C \to C'$. Một phần tử của $M$ đại số trên $A$ thì đại số trên $k_M$, nên nằm trong $C$.
:::

::: proof (Chứng minh của @thm:acfm-elimination)
Theo bổ đề, ta có thể đổi tên các phần tử của $C'$ và giả sử rằng $C$ là một trường con của cả $M$ và $N$, và chứa $A$. Mỗi literal của $\varphi(x, a)$ tương đương với $g(x) = 0$ hoặc với $g(x) \neq 0$, trong đó $g \in A[x]$. Ta bỏ các phương trình mà $g$ là đa thức không, vì các phương trình ấy đúng với mọi $x$. Cho $b \in M$ là một nghiệm.

*Trường hợp 1: còn lại một phương trình $g(x) = 0$ nào đó.* Khi đó $g$ là một đa thức khác đa thức không với hệ số trong $A$, và $g(b) = 0$. Vậy $b$ đại số trên $A$, và $b \in C$. Một hội các literal có tham số trong $C$ có cùng chân trị trong $C$, trong $M$ và trong $N$. Vậy $b$ là một nghiệm trong $N$.

*Trường hợp 2: chỉ còn lại các điều kiện khác không $g_1(x) \neq 0, \dots, g_s(x) \neq 0$.* Không $g_j$ nào là đa thức không, vì $g_j(b) \neq 0$. Một đa thức khác đa thức không có hữu hạn nghiệm trong miền nguyên $N$ (@prop:idom-roots). Trường $N$ vô hạn, vì một trường hữu hạn $\{c_1, \dots, c_n\}$ không đóng đại số: đa thức $(x - c_1) \cdots (x - c_n) + 1$ không có nghiệm. Vậy có một phần tử của $N$ không là nghiệm của $g_j$ nào, và phần tử này là một nghiệm trong $N$.

Vậy điều kiện 2 của @thm:qelm-test đúng, và $\operatorname{ACF}$ có tính chất khử lượng từ.
:::

Chứng minh này không cần mở rộng sơ cấp nào của $N$. Nếu hoàn toàn không có literal nào, ta áp dụng Trường hợp 2 với $s = 0$.

::: example ex:acfm-small-eliminations (Ba phép khử)
Trong mỗi trường đóng đại số, các sự tương đương sau đúng với mọi $a, b, c, d$.

1. Công thức $\exists x \, (a x = 1)$ tương đương với $a \neq 0$.
2. Công thức $\exists x \, (x^2 = a)$ tương đương với $0 = 0$.
3. Công thức $\exists x \, (x^2 + ax + b = 0 \wedge x^2 + cx + d = 0)$ tương đương với $R(a, b, c, d) = 0$, theo @prop:acfm-common-root.

Sự tương đương thứ nhất đúng trong mỗi trường. Sự tương đương thứ hai sai trong $\mathbb{R}$ khi $a = -1$, và sai trong $\mathbb{F}_3$ khi $a = 2$.
:::

## Các hệ quả

::: corollary cor:acfm-complete (Tính đầy đủ và tính đầy đủ theo mô hình)
1. Với $p = 0$ và với mỗi số nguyên tố $p$, lý thuyết $\operatorname{ACF}_p$ có tính chất khử lượng từ và đầy đủ.
2. Lý thuyết $\operatorname{ACF}$ đầy đủ theo mô hình. Nếu $K \subseteq L$ là các trường đóng đại số, thì $K \preccurlyeq L$.
3. Lý thuyết $\operatorname{ACF}$ là một bạn mô hình của lý thuyết các trường. Một trường là đóng tồn tại đối với lý thuyết các trường khi và chỉ khi trường ấy đóng đại số.
:::

::: proof
1. Một mô hình của $\operatorname{ACF}_p$ là một mô hình của $\operatorname{ACF}$. Vậy mỗi sự tương đương của @thm:acfm-elimination đúng modulo $\operatorname{ACF}_p$, và $\operatorname{ACF}_p$ có tính chất khử lượng từ. Lý thuyết này có một mô hình, là một bao đóng đại số của $\mathbb{F}_p$ hoặc của $\mathbb{Q}$ (@thm:aclo-existence). Với một số nguyên tố $p$, trường $\mathbb{F}_p$ nhúng được vào mỗi trường đặc số $p$. Với $p = 0$, vành $\mathbb{Z}$, xem như một $\mathcal{L}_{\mathrm{ring}}$-cấu trúc, nhúng được vào mỗi trường đặc số $0$. Vậy $\operatorname{ACF}_p$ đầy đủ, theo phần 1 của @prop:qelm-complete.

2. Đây là phần 2 của @prop:qelm-elementary cùng với @def:qelm-model-complete.

3. Ta kiểm tra @def:qelm-model-companion. Lý thuyết $\operatorname{ACF}$ đầy đủ theo mô hình, theo phần 2. Mỗi trường là một trường con của một trường đóng đại số (@thm:aclo-existence). Mỗi trường đóng đại số là một trường. Lý thuyết các trường là một lý thuyết quy nạp (@def:cpct-inductive-theory), vì các tiên đề của lý thuyết này là các câu $\forall\exists$. Vậy theo phần 2 của @thm:qelm-companion, các mô hình của $\operatorname{ACF}$ đúng là các trường đóng tồn tại.
:::

Phần 1 là một chứng minh thứ hai của @prop:dfn-acf-complete. Chứng minh trước đếm các mô hình: chứng minh ấy lấy từ đại số kết quả rằng hai trường đóng đại số có cùng đặc số và cùng cỡ không đếm được thì đẳng cấu với nhau, rồi dùng tiêu chuẩn Vaught. Chứng minh ở đây dùng ít hơn. Nó cần tính duy nhất của bao đóng đại số, và không cần cơ sở siêu việt.

Phần 3 hoàn tất @exr:qelm-fields của Chương 4, là bài tập chứng minh chiều từ đóng tồn tại đến đóng đại số. Nói bằng lời: nếu một hệ gồm các phương trình đa thức và các điều kiện khác không, có hệ số trong một trường đóng đại số $K$, có nghiệm trong một trường lớn hơn nào đó, thì hệ ấy có nghiệm trong $K$. Mục 5.4 dùng điều này.

::: pitfall pit:acfm-not-complete (Khử được lượng từ nhưng không đầy đủ)
Một lý thuyết có tính chất khử lượng từ không nhất thiết đầy đủ. Đối với $\operatorname{ACF}$, một câu $\sigma$ tương đương với một câu không có lượng từ. Một câu như vậy được dựng từ các phương trình giữa các hạng thức đóng, và các phương trình này nói rằng $n \cdot 1 = m \cdot 1$ với các số nguyên $n$ và $m$. Vậy $\sigma$ tương đương với một tổ hợp Boole của các câu $\chi_n$. Chân trị của $\sigma$ phụ thuộc vào đặc số, và chỉ phụ thuộc vào đặc số.
:::

::: check chk:acfm-elimination
1. Trong chứng minh, vì sao $b \in C$ ở Trường hợp 1? Bạn dùng tính chất nào của $C$?
2. Tìm một công thức không có lượng từ tương đương trong $\operatorname{ACF}$ với $\exists x \, (x^2 = a \wedge x \neq 0)$.
3. Trường $\overline{\mathbb{Q}}$ có phải là một cấu trúc con sơ cấp của $\mathbb{C}$ không? Còn $\mathbb{Q}$ thì sao?
:::
