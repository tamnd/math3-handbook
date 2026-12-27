---
title: "Phạm trù ở một cỡ không đếm được"
source: content/F8-model-theory/11-morley-theorem/03-mcat-omega-stable.md
source_hash: "aff0e779"
translator: agent
reviewed_by: ""
---

Bước thứ nhất của kế hoạch so sánh hai mô hình có cùng một cỡ không đếm được. Theo mục trước, một trong hai mô hình có ít kiểu. Nếu $T$ không ω-ổn định, thì mô hình kia có nhiều kiểu.

::: theorem thm:mcat-omega-stable (Phạm trù kéo theo ω-ổn định)
Cho $T$ là một lý thuyết đầy đủ có mô hình vô hạn trong một ngôn ngữ đếm được. Nếu $T$ là $\kappa$-phạm trù với một bản số không đếm được $\kappa$ nào đó, thì $T$ là ω-ổn định.
:::

::: proof
Giả sử $T$ không ω-ổn định. Theo @def:morr-omega-stable, có một mô hình $\mathfrak{M}$ của $T$ và một tập đếm được $A \subseteq M$ sao cho $S_1(A)$ không đếm được. Chọn $\aleph_1$ kiểu khác nhau $p_\xi \in S_1(A)$ với $\xi < \omega_1$.

*Một mô hình có nhiều kiểu.* Theo phần 2 của @prop:mtyp-realize, một mở rộng sơ cấp nào đó của $\mathfrak{M}$ chứa một phần tử $c_\xi$ thực hiện $p_\xi$, với mọi $\xi < \omega_1$. Mở rộng này có một mở rộng sơ cấp có cỡ ít nhất là $\kappa$ (@thm:lsk-upward). Trong mở rộng sau, tập $A \cup \{c_\xi : \xi < \omega_1\}$ có cỡ $\aleph_1 \leq \kappa$. Theo @thm:mstr-downward, tập ấy được chứa trong một cấu trúc con sơ cấp $\mathfrak{N}_1$ có cỡ đúng bằng $\kappa$. Các kiểu không thay đổi (@rem:mtyp-extension-types), nên các phần tử của $N_1$ có ít nhất $\aleph_1$ kiểu khác nhau trên tập đếm được $A$.

*Một mô hình có ít kiểu.* Bản số $\kappa$ là một thứ tự tốt. Theo @thm:mcat-ehrenfeucht-mostowski, $T$ có một mô hình Ehrenfeucht-Mostowski $\mathfrak{N}_2$ trên $\kappa$, và $\lvert N_2 \rvert = \kappa$. Theo @thm:mcat-few-types, số các kiểu khác nhau của các phần tử của $N_2$ trên mỗi tập con đếm được của $N_2$ chỉ là đếm được.

*Hai mô hình này không đẳng cấu.* Một đẳng cấu $h \colon \mathfrak{N}_1 \to \mathfrak{N}_2$ đưa $A$ tới một tập đếm được $h(A)$. Các phần tử có kiểu khác nhau trên $A$ được đưa tới các phần tử có kiểu khác nhau trên $h(A)$. Khi đó các phần tử của $N_2$ sẽ có ít nhất $\aleph_1$ kiểu khác nhau trên $h(A)$. Điều này sai, nên $T$ có hai mô hình cỡ $\kappa$ không đẳng cấu với nhau.
:::

Chứng minh dùng giả thiết $\kappa$ không đếm được ở một chỗ: tập các phần tử $c_\xi$ phải vừa trong một mô hình cỡ $\kappa$. Với $\kappa = \aleph_0$, khẳng định là sai. Lý thuyết các thứ tự trù mật là $\aleph_0$-phạm trù mà không ω-ổn định.

::: example ex:mcat-not-stable (Hai lý thuyết có quá nhiều kiểu)

1. *Các thứ tự trù mật.* Có $2^{\aleph_0}$ kiểu trên $\mathbb{Q}$ (@ex:morr-stable-examples). Vậy $\operatorname{DLO}$ không là $\kappa$-phạm trù với bất kỳ $\kappa$ không đếm được nào. Điều này phù hợp với hàng cuối của @fig:mcat-opening, và lần này ta không phải tự tay dựng hai thứ tự nào.
2. *Nhóm $(\mathbb{Z}, +)$.* Với một tập $P$ các số nguyên tố, xét các công thức $\exists y \, (x = p y)$ với $p \in P$ và $\neg \exists y \, (x = p y)$ với các số nguyên tố $p \notin P$. Ở đây $p y$ là tổng $y + \dots + y$ có $p$ số hạng. Hữu hạn công thức bất kỳ trong số đó có một nghiệm chung trong $\mathbb{Z}$, đó là tích của hữu hạn số $p \in P$ có mặt trong chúng. Vậy với mỗi $P$ có một kiểu trong $S_1(\emptyset)$ chứa các công thức này, và $\lvert S_1(\emptyset) \rvert = 2^{\aleph_0}$. Do đó $\operatorname{Th}(\mathbb{Z}, +)$ không là $\kappa$-phạm trù với bất kỳ $\kappa$ không đếm được nào.
:::

Chiều ngược lại của định lý là sai. Lý thuyết tiếp theo ω-ổn định, và trong bảng, các ô của nó ứng với cỡ không đếm được đều lớn hơn $1$.

::: example ex:mcat-two-classes (Hai lớp vô hạn)
Cho $T$ là lý thuyết của một quan hệ tương đương $E$ có đúng hai lớp, và cả hai lớp đều vô hạn. Cho $A$ là một tập con đếm được của một mô hình, và cho $\mathfrak{N}$ là một mở rộng sơ cấp thực hiện mọi kiểu trong $S_1(A)$ (@prop:mtyp-realize). Cho $c, c' \in N \setminus A$ thuộc cùng một lớp. Ánh xạ đổi chỗ $c$ và $c'$ là một tự đẳng cấu của $\mathfrak{N}$ giữ cố định mỗi phần tử của $A$, nên $c$ và $c'$ có cùng kiểu trên $A$. Do đó $\lvert S_1(A) \rvert \leq \lvert A \rvert + 2$, và $T$ là ω-ổn định. Nhưng $T$ có hai mô hình cỡ $\aleph_1$ mà @ex:mcat-size-table đã mô tả.
:::

Trong ví dụ này, một lớp có thể vẫn đếm được trong khi lớp kia lớn lên. Mục 11.5 và 11.6 nghiên cứu hiện tượng này trong trường hợp tổng quát. Trước hết, ta gom lại những gì một lý thuyết ω-ổn định cho ta.

**Những gì ta có lúc này.** Cho $T$ là một lý thuyết ω-ổn định. Theo @thm:morr-totally-transcendental, hạng Morley của mỗi công thức có tham số là một số thứ tự, và $T$ là $\kappa$-ổn định với mỗi $\kappa$ vô hạn. Vậy trên một tập cỡ $\kappa$ có nhiều nhất $\kappa$ kiểu.

::: check chk:mcat-omega-stable

1. Vì sao chứng minh lấy đúng $\aleph_1$ kiểu trong $S_1(A)$, chứ không lấy tất cả?
2. Lý thuyết của $(\mathbb{N}, +, \cdot)$ có phạm trù ở một cỡ không đếm được nào đó không?
3. Lý thuyết của hai lớp vô hạn là ω-ổn định. Với lý thuyết này, bước nào của kế hoạch phải thất bại?
:::
