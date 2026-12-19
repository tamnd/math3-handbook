---
title: Số học Presburger
source: content/F2-logic/10-peano-arithmetic/06-pa-presburger.md
source_hash: "68f9906d"
translator: agent
reviewed_by: ""
---

Bỏ phép nhân đi, và bức tranh thay đổi. Lý thuyết của các số tự nhiên với phép cộng có một tập tiên đề đơn giản quyết định được mọi câu. Chương 9 đã phát biểu tính khử lượng từ của nó và mô tả các tập định nghĩa được của nó (@prop:dfn-presburger-periodic). Mục này đưa ra các tiên đề và rút ra các hệ quả.

::: definition def:pa-presburger (Số học Presburger)
Cho $\mathcal{L}_+ = \{0, S, +, <\}$. **Số học Presburger** $\mathsf{Pr}$ là tập các $\mathcal{L}_+$-câu gồm các tiên đề Q1 đến Q5 và Q8 của @def:pa-robinson, và các tiên đề quy nạp $\mathrm{I}_\varphi$ cho mọi công thức $\varphi$ của $\mathcal{L}_+$.
:::

Cấu trúc $\mathfrak{N}_+ = (\mathbb{N}, 0, S, +, <)$ là một mô hình của $\mathsf{Pr}$. Các chứng minh của phần 1 đến 3 của @prop:pa-add-commutative và phần 1 đến 4 của @prop:pa-order chỉ dùng các tiên đề này. Vậy $\mathsf{Pr}$ chứng minh các luật này, và cùng với chúng là phép chia cho mỗi số chuẩn $\bar{m}$, theo chứng minh của @prop:pa-division với $y \cdot q$ được thay bằng tổng của $m$ bản sao của $q$.

::: theorem thm:pa-presburger-complete (Định lý Presburger, phát biểu)
$\mathsf{Pr}$ là đầy đủ, nên $\operatorname{Cn}(\mathsf{Pr}) = \operatorname{Th}(\mathfrak{N}_+)$. Có một chương trình quyết định, với mỗi câu $\sigma$ của $\mathcal{L}_+$, liệu $\mathfrak{N}_+ \models \sigma$ hay không.
:::

Định lý này có từ M. Presburger, người đã chứng minh nó bằng phép khử lượng từ [@presburger1929]. Phương pháp là phương pháp của @sec:dfn-quantifier-elimination. Ta thêm các quan hệ đồng dư $x \equiv_m y$ với $m \geq 2$, mỗi quan hệ được định nghĩa trong $\mathsf{Pr}$ bởi $\exists z \, (x = y + m z \vee y = x + m z)$, trong đó $m z$ là tổng của $m$ hạng thức $z$. Khi đó mỗi công thức tương đương trong $\mathsf{Pr}$ với một công thức không có lượng từ. Một câu không có lượng từ so sánh các số hạng số, và $\mathsf{Pr}$ quyết định nó như trong @prop:pa-numerals. Phép khử là một chương trình, nên nó cho phương pháp quyết định. Tính đầy đủ cũng cho một phương pháp: các tiên đề của $\mathsf{Pr}$ có thể liệt kê được, nên @rem:dfn-complete-decidable áp dụng được.

Chẳng hạn, câu $\forall x \, \exists y \, (x = y + y \vee x = S(y + y))$ đúng trong $\mathfrak{N}_+$. Vậy $\mathsf{Pr}$ chứng minh nó, và mỗi mô hình của $\mathsf{Pr}$ thỏa nó. Trong mỗi mô hình không chuẩn của $\mathsf{Pr}$, mỗi phần tử là chẵn hoặc lẻ.

Chứng minh của @thm:pa-order-type chỉ dùng các luật của phép cộng, thứ tự và phép chia cho $\bar{2}$. Vậy nó áp dụng được cho $\mathsf{Pr}$: một mô hình không chuẩn đếm được của $\mathsf{Pr}$ cũng có kiểu thứ tự $\mathbb{N} + \mathbb{Q} \times \mathbb{Z}$.

## Phép nhân không định nghĩa được

Các tập con định nghĩa được của $\mathbb{N}$ trong $\mathfrak{N}_+$ là các tập tuần hoàn từ một điểm nào đó trở đi (@prop:dfn-presburger-periodic). @fig:pa-presburger-sets cho thấy một vài tập như vậy. Đây là một hạn chế mạnh, và nó loại trừ phép nhân.

::: figure fig:pa-presburger-sets {fig=f2-pa-presburger-sets width=0.95}
Các tập con của $\{0, 1, \dots, 29\}$, mỗi hàng một tập, với các phần tử vẽ thành các ô vuông tô đặc. Ba hàng đầu là các số chẵn, các số chia cho $5$ dư $1$ hoặc $2$, và một tập hữu hạn cùng với mọi số từ $20$ trở đi. Mỗi tập tuần hoàn từ một điểm nào đó trở đi, nên định nghĩa được trong $\mathfrak{N}_+$. Các số chính phương thì không: khoảng cách giữa chúng tăng dần.
:::

::: proposition prop:pa-mul-not-definable (Phép nhân không định nghĩa được từ phép cộng)
Không có công thức $\varphi(x, y, z)$ nào của $\mathcal{L}_+$ định nghĩa tập $\{ (x, y, z) \in \mathbb{N}^3 : x \cdot y = z \}$ trong $\mathfrak{N}_+$.
:::

::: proof
Giả sử $\varphi$ định nghĩa được. Khi đó $\exists x \, \varphi(x, x, z)$ định nghĩa tập các số chính phương $\{0, 1, 4, 9, \dots\}$. Giả sử nó tuần hoàn từ $N$ với chu kỳ $p$. Lấy $n \geq \max(N, p)$. Khi đó $n^2 \geq N$ và $n^2$ là số chính phương, nên $n^2 + p$ là số chính phương. Nhưng $n^2 < n^2 + p < n^2 + 2n + 1 = (n + 1)^2$, nên nó không phải. Điều này mâu thuẫn với @prop:dfn-presburger-periodic.
:::

::: lean prop:pa-mul-not-definable
:::

Vậy $\mathfrak{N}_+$ là một cấu trúc yếu hơn $\mathfrak{N}$. Khi thêm phép nhân, các tập định nghĩa được bao gồm các số nguyên tố, các lũy thừa của $2$, và, như Chương 11 chỉ ra, mỗi tập mà một chương trình có thể liệt kê. Cái giá phải trả là tính đầy đủ. $\operatorname{Th}(\mathfrak{N})$ không quyết định được, và không tập tiên đề nào mà một chương trình có thể liệt kê lại quyết định được mọi câu của $\mathcal{L}_A$. Chương 11 phát biểu các định lý này.

::: check chk:pa-presburger
1. Tập $\{ x : x \equiv_3 1 \}$ có định nghĩa được trong $\mathfrak{N}_+$ không? Cho một công thức của $\mathcal{L}_+$.
2. Tập các số nguyên tố có định nghĩa được trong $\mathfrak{N}_+$ không? Dùng @prop:dfn-presburger-periodic.
3. Tại sao chứng minh của @prop:pa-mul-not-definable cần $n \geq p$?
:::
