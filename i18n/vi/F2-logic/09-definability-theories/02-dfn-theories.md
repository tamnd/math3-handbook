---
title: Lý thuyết
source: content/F2-logic/09-definability-theories/02-dfn-theories.md
source_hash: "904e02b5"
translator: agent
reviewed_by: ""
---

Trong Chương 6, một lý thuyết là một tập câu bất kỳ (@def:fnd-consistent-theory). Hai tập khác nhau có thể có cùng các mô hình, và khi đó chúng nói cùng một điều. Mục này làm cho khái niệm lý thuyết không phụ thuộc vào các tiên đề được chọn, và hỏi khi nào một lý thuyết quyết định được mỗi câu.

## Lý thuyết đóng suy diễn

Với một tập $\Sigma$ gồm các câu của $\mathcal{L}$, gọi $\operatorname{Cn}(\Sigma)$ là tập các câu $\sigma$ của $\mathcal{L}$ với $\Sigma \models \sigma$, và gọi $\operatorname{Mod}(\Sigma)$ là lớp các mô hình của $\Sigma$. Theo tính đúng đắn và tính đầy đủ, $\Sigma \models \sigma$ đúng khi $\Sigma \vdash \sigma$ (@thm:henk-completeness). Vậy $\operatorname{Cn}(\Sigma)$ cũng là tập các câu mà $\Sigma$ suy dẫn ra được.

::: definition def:dfn-theory (Lý thuyết đóng suy diễn)
Một lý thuyết $T$ là một **lý thuyết đóng suy diễn** khi mỗi câu $\sigma$ với $T \models \sigma$ nằm trong $T$, tức là khi $\operatorname{Cn}(T) = T$. Một tập $\Sigma$ là một tập *tiên đề* cho một lý thuyết $T$ khi $\operatorname{Cn}(\Sigma) = \operatorname{Cn}(T)$.
:::

Với mỗi $\Sigma$, tập $\operatorname{Cn}(\Sigma)$ là đóng suy diễn. Một mô hình của $\Sigma$ thỏa mỗi câu của $\operatorname{Cn}(\Sigma)$, nên $\Sigma$ và $\operatorname{Cn}(\Sigma)$ có cùng các mô hình, do đó có cùng các hệ quả. Hai tập tiên đề cho cùng một lý thuyết có cùng các mô hình. Vậy một lý thuyết đóng suy diễn được xác định bởi lớp các mô hình của nó, và câu hỏi ngược lại là những lớp cấu trúc nào xuất hiện theo cách này.

::: definition def:dfn-axiomatizable (Lớp tiên đề hóa được)
Một lớp $\mathcal{K}$ gồm các $\mathcal{L}$-cấu trúc là một **lớp tiên đề hóa được** khi $\mathcal{K} = \operatorname{Mod}(\Sigma)$ với một tập câu $\Sigma$ nào đó. Nó là *tiên đề hóa được hữu hạn* khi một tập $\Sigma$ hữu hạn là đủ.
:::

Một tập tiên đề hữu hạn có thể thay bằng hội các phần tử của nó, một câu duy nhất. Các thứ tự tuyến tính tiên đề hóa được hữu hạn trong $\{<\}$, bằng ba câu
$$
\forall x \, \neg (x < x) , \qquad \forall x \, \forall y \, \forall z \, ((x < y \wedge y < z) \to x < z) , \qquad \forall x \, \forall y \, (x < y \vee (x = y \vee y < x)) .
$$
Các trường tiên đề hóa được hữu hạn bằng tập $F$ của Chương 8. Các trường đặc số $0$ tạo thành lớp $\operatorname{Mod}(F \cup \{\neg \chi_n : n \geq 1\})$, lớp này tiên đề hóa được nhưng không tiên đề hóa được hữu hạn (@exr:lsk-char-zero). Lớp các cấu trúc hữu hạn không tiên đề hóa được (@prop:lsk-finite-not-axiomatizable).

Một trường $K$ là *đóng đại số* khi mỗi đa thức bậc ít nhất $1$ với hệ số trong $K$ có một nghiệm trong $K$. Với mỗi $n \geq 1$, đây là một câu:
$$
\alpha_n = \forall y_0 \, \cdots \, \forall y_{n - 1} \, \exists x \, (x^n + y_{n - 1} \cdot x^{n - 1} + \cdots + y_1 \cdot x + y_0 = 0) ,
$$
trong đó $x^k$ là cách viết tắt của tích $k$ thừa số $x$. Chỉ cần xét đa thức có hệ số cao nhất bằng $1$, vì ta có thể chia cho hệ số cao nhất. Đặt $\mathrm{ACF}$ là $\operatorname{Cn}(F \cup \{\alpha_n : n \geq 1\})$, lý thuyết của các trường đóng đại số. Với một số nguyên tố $p$, đặt $\mathrm{ACF}_p = \operatorname{Cn}(\mathrm{ACF} \cup \{\chi_p\})$, và đặt $\mathrm{ACF}_0 = \operatorname{Cn}(\mathrm{ACF} \cup \{\neg \chi_n : n \geq 1\})$. Trường $\mathbb{C}$ là một mô hình của $\mathrm{ACF}_0$, theo định lý cơ bản của đại số.

## Lý thuyết của một cấu trúc

::: definition def:dfn-theory-of-structure (Lý thuyết của một cấu trúc)
**Lý thuyết của một cấu trúc** $\mathfrak{A}$ là tập $\operatorname{Th}(\mathfrak{A})$ gồm mọi câu $\sigma$ của $\mathcal{L}$ với $\mathfrak{A} \models \sigma$. Với một lớp cấu trúc $\mathcal{K}$, $\operatorname{Th}(\mathcal{K})$ là tập các câu đúng trong mỗi phần tử của $\mathcal{K}$.
:::

::: lean def:dfn-theory-of-structure
:::

Chương 8 đã dùng $\operatorname{Th}(\mathfrak{A})$. Nó đóng suy diễn: nếu $\operatorname{Th}(\mathfrak{A}) \models \sigma$, thì $\mathfrak{A}$, một mô hình của $\operatorname{Th}(\mathfrak{A})$, thỏa $\sigma$, nên $\sigma \in \operatorname{Th}(\mathfrak{A})$. Theo cùng cách đó, $\operatorname{Th}(\mathcal{K})$ đóng suy diễn. Nếu $\mathcal{K} = \operatorname{Mod}(\Sigma)$, thì $\operatorname{Th}(\mathcal{K}) = \operatorname{Cn}(\Sigma)$.

## Lý thuyết đầy đủ

::: definition def:dfn-complete-theory (Lý thuyết đầy đủ)
Một lý thuyết $T$ là một **lý thuyết đầy đủ** khi nó có một mô hình và, với mỗi câu $\sigma$ của $\mathcal{L}$, $T \models \sigma$ hoặc $T \models \neg \sigma$.
:::

::: lean def:dfn-complete-theory
:::

Một lý thuyết đầy đủ không để ngỏ câu hỏi nào về các mô hình của nó mà một câu có thể hỏi. Một lý thuyết đóng suy diễn và đầy đủ chứa, với mỗi câu $\sigma$, đúng một trong hai câu $\sigma$ và $\neg \sigma$.

::: proposition prop:dfn-th-complete (Lý thuyết của một cấu trúc là đầy đủ)
Với mỗi cấu trúc $\mathfrak{A}$, lý thuyết $\operatorname{Th}(\mathfrak{A})$ là đầy đủ.
:::

::: proof
Cấu trúc $\mathfrak{A}$ là một mô hình của $\operatorname{Th}(\mathfrak{A})$. Với mỗi câu $\sigma$, hoặc $\mathfrak{A} \models \sigma$ hoặc $\mathfrak{A} \models \neg \sigma$, theo @def:fol-satisfaction. Vậy $\sigma$ hoặc $\neg \sigma$ nằm trong $\operatorname{Th}(\mathfrak{A})$, và $\operatorname{Th}(\mathfrak{A})$ kéo theo câu đó.
:::

::: lean prop:dfn-th-complete
:::

::: proposition prop:dfn-complete-iff-equivalent (Lý thuyết đầy đủ và tương đương sơ cấp)
Cho $T$ có một mô hình. Khi đó $T$ đầy đủ khi và chỉ khi hai mô hình bất kỳ của $T$ tương đương sơ cấp. Trong trường hợp đó $\operatorname{Cn}(T) = \operatorname{Th}(\mathfrak{A})$ với mỗi mô hình $\mathfrak{A}$ của $T$.
:::

::: proof
Cho $T$ đầy đủ, và cho $\mathfrak{A}$ và $\mathfrak{B}$ là các mô hình của $T$. Với một câu $\sigma$, nếu $T \models \sigma$ thì cả hai cấu trúc thỏa $\sigma$, còn nếu $T \models \neg \sigma$ thì không cấu trúc nào thỏa. Vậy chúng thỏa cùng các câu, và $\mathfrak{A} \equiv \mathfrak{B}$.

Ngược lại, cho hai mô hình bất kỳ của $T$ tương đương sơ cấp, và cố định một mô hình $\mathfrak{A}$. Mỗi câu của $\operatorname{Cn}(T)$ đúng trong $\mathfrak{A}$, nên $\operatorname{Cn}(T) \subseteq \operatorname{Th}(\mathfrak{A})$. Cho $\mathfrak{A} \models \sigma$. Mỗi mô hình $\mathfrak{B}$ của $T$ có $\mathfrak{B} \equiv \mathfrak{A}$, nên $\mathfrak{B} \models \sigma$. Vậy $T \models \sigma$, và $\operatorname{Th}(\mathfrak{A}) \subseteq \operatorname{Cn}(T)$. Giờ $\operatorname{Cn}(T) = \operatorname{Th}(\mathfrak{A})$, lý thuyết này đầy đủ theo @prop:dfn-th-complete.
:::

::: lean prop:dfn-complete-iff-equivalent
:::

Lý thuyết của các thứ tự tuyến tính không đầy đủ. Câu $\exists x \, \forall y \, (x = y \vee x < y)$, nói rằng có một phần tử nhỏ nhất, đúng trong $(\mathbb{N}, <)$ và sai trong $(\mathbb{Z}, <)$. Lý thuyết của các trường cũng không đầy đủ: $\chi_2$ đúng trong $\mathbb{F}_2$ và sai trong $\mathbb{Q}$. @fig:dfn-theory-models cho thấy hai tình huống này.

::: figure fig:dfn-theory-models {fig=f2-dfn-theory-models width=0.95}
Trái: các mô hình của một lý thuyết đầy đủ $T$. Chúng không nhất thiết đẳng cấu với nhau, nhưng chúng đều thỏa cùng các câu, nên chúng tạo thành một lớp các cấu trúc tương đương sơ cấp. Phải: các mô hình của lý thuyết các thứ tự tuyến tính. Câu $\sigma$ nói rằng có một phần tử nhỏ nhất chia chúng thành hai lớp, nên cả $\sigma$ lẫn $\neg \sigma$ đều không suy ra từ các tiên đề.
:::

Một lý thuyết đầy đủ có một tính chất thứ hai, mà F5 sẽ làm cho chính xác. Ta nói một tập câu là *liệt kê được* khi có một chương trình in ra các phần tử của nó lần lượt từng cái một. Cho $T$ đầy đủ với một tập tiên đề liệt kê được. Một chương trình có thể liệt kê mọi phép suy dẫn từ các tiên đề, vì mỗi phép suy dẫn là một đối tượng hữu hạn. Với một $\sigma$ cho trước, nó chờ cho tới khi một phép suy dẫn ra $\sigma$ hoặc ra $\neg \sigma$ xuất hiện, và một trong hai thật sự xuất hiện, theo tính đầy đủ của $T$ và @thm:henk-completeness. Vậy một chương trình quyết định được, với mỗi $\sigma$, liệu $T \models \sigma$ hay không.

::: remark rem:dfn-complete-decidable (Lý thuyết đầy đủ thì quyết định được)
Một lý thuyết đầy đủ với một tập tiên đề liệt kê được trong một ngôn ngữ đếm được thì quyết định được: một chương trình quyết định được với mỗi câu liệu nó có phải là một hệ quả hay không. F5 chứng minh điều này cho các ngôn ngữ hữu hạn, với một định nghĩa chính xác về chương trình.
:::

::: check chk:dfn-theories
1. Cho $\mathcal{L} = \{<\}$. Tập câu rỗng có đóng suy diễn không? $\operatorname{Cn}(\emptyset)$ là gì?
2. $\operatorname{Th}(\mathbb{Z}, <)$ có đầy đủ không? Lý thuyết của các thứ tự tuyến tính có đầy đủ không?
3. Cho $T \subseteq T'$, trong đó $T$ đầy đủ và $T'$ có một mô hình. Chứng minh rằng $\operatorname{Cn}(T') = \operatorname{Cn}(T)$.
:::
