---
title: "Trường địa phương"
source: content/T5-local-fields/02-completions/06-lcmp-local-fields.md
source_hash: "e5da428e"
translator: agent
reviewed_by: ""
---

## Hữu hạn chữ số

$\mathbb{Z}_p$ là compact. T2 đã chứng minh điều này bằng cách chọn các chữ số: có vô hạn số có cùng chữ số đầu tiên, trong đó lại có vô hạn số có cùng chữ số thứ hai, và cứ như thế. Chứng minh cần điều kiện là chỉ có hữu hạn chữ số. Trong $\mathbb{C}[[t]]$, nó dừng ngay ở bước đầu tiên, và các hằng số $1, 2, 3, \ldots$ không có dãy con hội tụ nào. Khoảng cách giữa hai số bất kỳ trong đó đều bằng 1. @fig:lcmp-compact cho thấy hai trường hợp.

::: figure fig:lcmp-compact {fig=t5-lcmp-compact width=0.95}
(a) Trường thặng dư có $q = 3$ phần tử. Ba đĩa bán kính $\lvert \pi \rvert$ phủ $\mathcal{O}_K$, và chín đĩa bán kính $\lvert \pi \rvert^2$ cũng vậy. (b) Trường thặng dư là vô hạn. Các đĩa bán kính $\lvert \pi \rvert$ là một phủ vô hạn gồm các tập mở rời nhau, và không thể bỏ đi đĩa nào.
:::

Định lý sau đây nói rằng ta có tính compact khi ba điều kiện được thỏa mãn, và cả ba đều cần thiết.

::: theorem thm:lcmp-locally-compact (Các trường compact địa phương)
Cho $K$ là một trường với một giá trị tuyệt đối phi Archimedes không tầm thường. Các khẳng định sau tương đương.

1. $K$ là compact địa phương.
2. $\mathcal{O}_K$ là compact.
3. $K$ là đầy đủ, định giá của nó rời rạc, và trường thặng dư của nó hữu hạn.
:::

::: proof
Kế hoạch: từ 1 tới 2, ta phóng to một đĩa compact nhỏ bằng một phép nhân. Từ 2 tới 3, ta kiểm tra $\mathcal{O}_K$ bằng một dãy, một phủ và một hàm liên tục. Từ 3 tới 1, ta đếm các chữ số.

*Từ 1 tới 2.* Điểm 0 có một tập compact $C$ và một tập mở $U$ với $0 \in U \subseteq C$. Vậy $C$ chứa đĩa gồm các $x$ có $\lvert x \rvert \leq r$ với một $r > 0$ nào đó. Giá trị tuyệt đối không tầm thường, nên có $a \neq 0$ với $\lvert a \rvert \leq r$. Khi đó $a\mathcal{O}_K$ là một tập con đóng của tập compact $C$, nên nó compact. Phép nhân với $a^{-1}$ là một phép đồng phôi của $K$ và chuyển $a\mathcal{O}_K$ thành $\mathcal{O}_K$.

*Từ 2 tới 3, tính đầy đủ.* Một dãy Cauchy trong $K$ bị chặn. Vì giá trị tuyệt đối không tầm thường, có $b \in K^\times$ với $\lvert b \rvert$ lớn hơn cận của dãy. Vậy dãy nằm trong tập compact $b\mathcal{O}_K$ và có một dãy con hội tụ. Một dãy Cauchy có một dãy con hội tụ thì hội tụ.

*Trường thặng dư.* Các lớp $a + \mathfrak{m}_K$ trong $\mathcal{O}_K$ là mở và rời nhau, và chúng phủ $\mathcal{O}_K$. Một tập compact chỉ có hữu hạn lớp như vậy, nên $k$ hữu hạn.

*Định giá.* Tập $\mathfrak{m}_K$ đóng trong $\mathcal{O}_K$, nên nó compact. Hàm $\lvert x \rvert$ liên tục và có giá trị lớn nhất trên $\mathfrak{m}_K$, đạt được tại một phần tử $\pi$. Khi đó $\lvert \pi \rvert < 1$, và $\pi \neq 0$ vì giá trị tuyệt đối không tầm thường. Lấy $y \in K^\times$ và chọn $n \in \mathbb{Z}$ với $\lvert \pi \rvert^{n + 1} < \lvert y \rvert \leq \lvert \pi \rvert^n$. Khi đó $\lvert \pi \rvert < \lvert y\pi^{-n} \rvert \leq 1$. Theo cách chọn $\pi$, phần tử $y\pi^{-n}$ không thuộc $\mathfrak{m}_K$, nên giá trị tuyệt đối của nó bằng 1. Do đó $\lvert y \rvert = \lvert \pi \rvert^n$, và định giá là rời rạc.

*Từ 3 tới 1.* Cho $S$ là một hệ đại diện hữu hạn với $0 \in S$. Theo @thm:lcmp-expansion, mỗi phần tử của $\mathcal{O}_K$ đồng dư modulo $\pi^n$ với một trong hữu hạn tổng $s_0 + s_1\pi + \cdots + s_{n - 1}\pi^{n - 1}$ với $s_i \in S$. Vậy với mỗi $n$, hữu hạn đĩa bán kính $\lvert \pi \rvert^n$ phủ $\mathcal{O}_K$, và $\mathcal{O}_K$ là [[totally-bounded|hoàn toàn bị chặn]]. Nó đóng trong không gian đầy đủ $K$, nên nó compact (@cor:cpt-closed-totally-bounded). Mỗi $x \in K$ nằm trong tập $x + \mathcal{O}_K$, và tập này mở và compact.
:::

::: lean thm:lcmp-locally-compact
:::

::: definition def:lcmp-local-field (Trường địa phương)
Một **trường địa phương** là một trường $K$ với một giá trị tuyệt đối phi Archimedes không tầm thường thỏa mãn các điều kiện của @thm:lcmp-locally-compact. Vậy $K$ là đầy đủ, có định giá rời rạc và trường thặng dư hữu hạn. Các giá trị tuyệt đối tương đương cho cùng một trường địa phương.
:::

::: lean def:lcmp-local-field
:::

$\mathbb{Q}_p$ là một trường địa phương, và theo @prop:lcmp-laurent-field, $\mathbb{F}_q((t))$ cũng vậy với mỗi trường hữu hạn $\mathbb{F}_q$. Bổ sung đầy đủ của $\mathbb{F}_3(t)$ trong @ex:lcmp-f9 là một trường địa phương mà trường thặng dư có chín phần tử. Trường $\mathbb{C}((t))$ không phải là trường địa phương, mặc dù nó đầy đủ và có định giá rời rạc.

Bước từ 1 tới 2 và chứng minh tính đầy đủ cũng dùng được cho một giá trị tuyệt đối Archimedes, với đĩa $\lvert x \rvert \leq 1$ thay cho $\mathcal{O}_K$. Theo @thm:labs-archimedean, một trường compact địa phương với một giá trị tuyệt đối như vậy là $\mathbb{R}$ hoặc $\mathbb{C}$. Ta gọi hai trường này là các *trường địa phương Archimedes*.

::: example ex:lcmp-not-local ($\mathbb{Q}$ với hai giá trị tuyệt đối)
Với giá trị tuyệt đối 5-adic, $\mathbb{Q}$ có định giá rời rạc và trường thặng dư hữu hạn $\mathbb{F}_5$, nhưng nó không đầy đủ. Vậy nó không compact địa phương. Sau đây là một dãy cho thấy điều đó: gọi $x_n$ là số nguyên với $0 \leq x_n < 5^n$, $x_n \equiv 2 \pmod 5$ và $x_n^2 \equiv -1 \pmod{5^n}$. Nếu một dãy con có giới hạn trong $\mathbb{Q}$ thì giới hạn đó là một căn bậc hai hữu tỉ của $-1$.

Với giá trị tuyệt đối tầm thường, $\mathbb{Q}$ là một không gian rời rạc: đĩa bán kính $\frac12$ quanh $x$ là $\{x\}$. Tập này mở và compact. Vậy $\mathbb{Q}$ là compact địa phương, nhưng trường thặng dư là $\mathbb{Q}$, một trường vô hạn, và định giá không rời rạc theo nghĩa của ta, vì nhóm giá trị là $\{1\}$. Định lý cần từ "không tầm thường".
:::

Tính compact biến vô hạn phương trình đồng dư thành một phương trình.

::: corollary cor:lcmp-congruences (Nghiệm modulo mọi lũy thừa) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $K$ là một trường địa phương và cho $g_1, \ldots, g_r$ là các đa thức $m$ biến có các hệ số trong $\mathcal{O}_K$. Chúng có một nghiệm chung trong $\mathcal{O}_K^m$ khi và chỉ khi với mỗi $n \geq 1$, chúng có một nghiệm chung trong $(\mathcal{O}_K/\pi^n\mathcal{O}_K)^m$.
:::

::: proof
Một nghiệm trong $\mathcal{O}_K^m$ cho các nghiệm modulo mỗi $\pi^n$. Ngược lại, cho $x_n \in \mathcal{O}_K^m$ là một nghiệm modulo $\pi^n$. Tích $\mathcal{O}_K^m$ là compact (@thm:tcpt-finite-product), nên có một dãy con hội tụ tới một điểm $x$. Các đa thức liên tục và $\lvert g_i(x_n) \rvert \leq \lvert \pi \rvert^n$, nên $g_i(x) = 0$ với mọi $i$.
:::

## Giá trị tuyệt đối chuẩn hóa

Các giá trị tuyệt đối tương đương cùng thuộc về một trường địa phương, và ta muốn chọn một trong số đó. Trường thặng dư cho ta cách chọn.

::: definition def:lcmp-normalized (Giá trị tuyệt đối chuẩn hóa)
Cho $K$ là một trường địa phương mà trường thặng dư có $q$ phần tử. **Giá trị tuyệt đối chuẩn hóa** của $K$ là
$$ \lvert x \rvert_K = q^{-v_K(x)} \quad (x \neq 0) , \qquad \lvert 0 \rvert_K = 0 . $$ {#eq:lcmp-normalized}
:::

::: lean def:lcmp-normalized
:::

Với $\mathbb{Q}_p$, đó là giá trị tuyệt đối thông thường $\lvert x \rvert_p$, với $\lvert p \rvert_p = \frac1p$. Trong $\mathbb{F}_q((t))$, ta có $\lvert t \rvert_K = \frac1q$. Trong bổ sung đầy đủ của $\mathbb{F}_3(t)$ tại $P = t^2 + 1$, ta có $\lvert P \rvert_K = \frac19$. Với cách chọn này, công thức tích của $\mathbb{F}_q(t)$ đúng mà không cần số mũ (@prop:labs-product-formula). Giá trị tuyệt đối chuẩn hóa còn đếm các lớp: với $x \in \mathcal{O}_K$ khác 0, số $\lvert x \rvert_K^{-1}$ là chỉ số của $x\mathcal{O}_K$ trong $\mathcal{O}_K$ (@exr:lcmp-index).

::: check chk:lcmp-local-fields
1. Trường nào trong các trường sau là compact địa phương: bổ sung đầy đủ của $\mathbb{F}_5(t)$ tại vô cực, bổ sung đầy đủ của $\mathbb{Q}(t)$ tại $t$, trường $\mathbb{F}_5(t)$ với giá trị tuyệt đối của chỗ $t$?
2. Trong chứng minh, bước từ 1 tới 2 dùng ở đâu điều kiện giá trị tuyệt đối không tầm thường?
3. Tìm $\lvert 50 \rvert_K$ với $K = \mathbb{Q}_5$ và $\lvert t^3 - t \rvert_K$ với $K = \mathbb{F}_3((t))$.
:::
