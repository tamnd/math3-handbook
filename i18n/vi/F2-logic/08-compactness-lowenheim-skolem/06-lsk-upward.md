---
title: Định lý Löwenheim-Skolem đi lên
source: content/F2-logic/08-compactness-lowenheim-skolem/06-lsk-upward.md
source_hash: "b35d960e"
translator: agent
reviewed_by: ""
---

Định lý đi xuống làm cấu trúc nhỏ đi. Mục này làm chúng lớn lên. Tính compact cho một mô hình có nhiều phần tử khác nhau, và một tập câu có tên cho mỗi phần tử của $\mathfrak{A}$ làm $\mathfrak{A}$ thành một cấu trúc con sơ cấp của mô hình đó. Gộp lại, hai định lý cho thấy một lý thuyết bậc nhất có một mô hình vô hạn thì không cố định được cỡ của các mô hình của nó.

## Giản đồ sơ cấp

Cho $\mathfrak{A}$ là một $\mathcal{L}$-cấu trúc. Gọi $\mathcal{L}_A$ là $\mathcal{L}$ thêm một ký hiệu hằng mới $c_a$ cho mỗi $a \in A$, và gọi $\mathfrak{A}_A$ là $\mathcal{L}_A$-cấu trúc chính là $\mathfrak{A}$ với $c_a$ được diễn giải là $a$. *Giản đồ sơ cấp* của $\mathfrak{A}$ là lý thuyết $\operatorname{Th}(\mathfrak{A}_A)$. Nó liệt kê mọi sự kiện về các phần tử của $\mathfrak{A}$ mà công thức có thể phát biểu. Với một công thức $\varphi(x_1, \dots, x_n)$ của $\mathcal{L}$ và $a_1, \dots, a_n \in A$, ta viết $\varphi(c_{a_1}, \dots, c_{a_n})$ cho câu của $\mathcal{L}_A$ có $c_{a_i}$ thay vào các lần xuất hiện tự do của $x_i$.

::: lemma lem:lsk-diagram (Mô hình của giản đồ sơ cấp)
Cho $\mathfrak{B}'$ là một mô hình của $\operatorname{Th}(\mathfrak{A}_A)$, và cho $\mathfrak{B}$ là $\mathcal{L}$-cấu trúc chính là $\mathfrak{B}'$ bỏ đi các hằng $c_a$. Khi đó ánh xạ $h(a) = c_a^{\mathfrak{B}'}$ là một phép nhúng sơ cấp của $\mathfrak{A}$ vào $\mathfrak{B}$.
:::

::: proof
Cho $\varphi(x_1, \dots, x_n)$ là một công thức của $\mathcal{L}$ và $a_1, \dots, a_n \in A$, và cho $\sigma$ là câu $\varphi(c_{a_1}, \dots, c_{a_n})$. Theo bổ đề thế (@thm:fol-substitution), áp dụng một lần cho mỗi biến, $\mathfrak{A} \models \varphi[a_1, \dots, a_n]$ khi và chỉ khi $\mathfrak{A}_A \models \sigma$, và $\mathfrak{B}' \models \sigma$ khi và chỉ khi $\mathfrak{B} \models \varphi[h(a_1), \dots, h(a_n)]$. Nếu $\mathfrak{A}_A \models \sigma$, thì $\sigma \in \operatorname{Th}(\mathfrak{A}_A)$, nên $\mathfrak{B}' \models \sigma$. Nếu $\mathfrak{A}_A \models \sigma$ sai, thì $\neg \sigma \in \operatorname{Th}(\mathfrak{A}_A)$, nên $\mathfrak{B}' \models \neg \sigma$. Vậy $\mathfrak{A}_A \models \sigma$ khi và chỉ khi $\mathfrak{B}' \models \sigma$, và hai phép tương đương trên cho khẳng định.
:::

Một phép nhúng sơ cấp $h$ của $\mathfrak{A}$ vào $\mathfrak{B}$ làm $\mathfrak{A}$ đẳng cấu với cấu trúc con sơ cấp trên $h[A]$. Đổi tên các phần tử của $h[A]$ thành các phần tử của $A$, và dùng các đối tượng mới cho các phần tử còn lại của $B$. Ta được một bản sao đẳng cấu của $\mathfrak{B}$ là một mở rộng sơ cấp của $\mathfrak{A}$. Vậy một phép nhúng sơ cấp vào một cấu trúc có cỡ cho trước cho một mở rộng sơ cấp có cùng cỡ đó.

## Định lý

Trong định lý tiếp theo, “$K$ lớn ít nhất bằng $A$” nghĩa là có một đơn ánh từ $A$ vào $K$ (@def:card-at-most).

::: theorem thm:lsk-upward (Định lý Löwenheim-Skolem đi lên)
Cho $\mathfrak{A}$ là một $\mathcal{L}$-cấu trúc vô hạn, và cho $K$ là một tập lớn ít nhất bằng $A$ và bằng tập các công thức của $\mathcal{L}$. Khi đó có một $\mathcal{L}$-cấu trúc $\mathfrak{B}$ với một song ánh từ $K$ lên $B$ và một phép nhúng sơ cấp của $\mathfrak{A}$ vào $\mathfrak{B}$.
:::

::: proof
Thêm vào $\mathcal{L}_A$ một ký hiệu hằng mới $d_k$ cho mỗi $k \in K$, và đặt
$$ \Sigma = \operatorname{Th}(\mathfrak{A}_A) \cup \{ \neg \, d_k = d_l : k, l \in K, \ k \neq l \} . $$
Một tập con hữu hạn $\Sigma_0$ của $\Sigma$ nhắc tới hữu hạn hằng $d_k$. Vì $A$ vô hạn, ta có thể diễn giải chúng là các phần tử khác nhau của $A$ trong $\mathfrak{A}_A$, và các $d_k$ còn lại là một phần tử bất kỳ. Cấu trúc này là một mô hình của $\Sigma_0$. Theo @thm:lsk-compactness, $\Sigma$ có một mô hình $\mathfrak{C}'$. Giá trị của các hằng $d_k$ khác nhau, nên $D = \{ d_k^{\mathfrak{C}'} : k \in K \}$ là một tập con của $C$ song ánh với $K$.

Ngôn ngữ của $\Sigma$ có các ký hiệu của $\mathcal{L}$ và một ký hiệu cho mỗi phần tử của $A$ và của $K$. Tập $K$ vô hạn và lớn ít nhất bằng $A$ và bằng tập các công thức của $\mathcal{L}$. Vậy theo số học bản số của F3, tập các công thức của ngôn ngữ này không lớn hơn $K$. Theo @rem:lsk-downward-general, $\mathfrak{C}'$ có một cấu trúc con sơ cấp $\mathfrak{B}'$ với $D \subseteq B$ và một song ánh từ $K$ lên $B$. Khi đó $\mathfrak{B}' \equiv \mathfrak{C}'$, nên $\mathfrak{B}'$ là một mô hình của $\Sigma$. Theo @lem:lsk-diagram, $\mathcal{L}$-cấu trúc $\mathfrak{B}$ chính là $\mathfrak{B}'$ bỏ đi các hằng mới có một phép nhúng sơ cấp của $\mathfrak{A}$.
:::

::: lean thm:lsk-upward
:::

@fig:lsk-sizes cho thấy hai định lý di chuyển giữa các cỡ như thế nào. Gộp lại, chúng cho hệ quả tiếp theo. Ta phát biểu nó cho một ngôn ngữ đếm được, khi đó giả thiết về tập các công thức đúng với mỗi $K$ vô hạn.

::: corollary cor:lsk-no-fixed-size (Mô hình ở mỗi cỡ vô hạn)
Cho $\mathcal{L}$ đếm được và cho $T$ là một lý thuyết trong $\mathcal{L}$ có một mô hình vô hạn. Khi đó với mỗi tập vô hạn $K$, $T$ có một mô hình mà miền của nó song ánh với $K$.
:::

::: proof
Cho $\mathfrak{A}$ là một mô hình vô hạn của $T$. Theo @thm:lsk-downward, $\mathfrak{A}$ có một cấu trúc con sơ cấp đếm được $\mathfrak{A}_0$, và nó vô hạn, vì nó thỏa các câu $\lambda_n$ mà $\mathfrak{A}$ thỏa. Nếu $K$ đếm được, $\mathfrak{A}_0$ là mô hình cần tìm. Nếu không, $K$ lớn ít nhất bằng $A_0$ và bằng tập đếm được các công thức, và @thm:lsk-upward cho $\mathfrak{B}$ mà $\mathfrak{A}_0$ nhúng sơ cấp vào. Khi đó $\mathfrak{B} \equiv \mathfrak{A}_0 \equiv \mathfrak{A}$, nên $\mathfrak{B}$ là một mô hình của $T$.
:::

::: lean cor:lsk-no-fixed-size
:::

::: figure fig:lsk-sizes {fig=f2-lsk-sizes width=0.95}
Cỡ của các mô hình của một lý thuyết có một mô hình vô hạn, trong một ngôn ngữ đếm được. Tính compact cho mô hình vô hạn từ các mô hình hữu hạn lớn. Định lý đi xuống chuyển từ một mô hình bất kỳ tới một cấu trúc con sơ cấp đếm được. Định lý đi lên chuyển từ một mô hình đếm được tới các mở rộng sơ cấp ở mỗi cỡ lớn hơn. Mọi mô hình này thỏa cùng các câu.
:::

Vậy không lý thuyết bậc nhất nào có một mô hình vô hạn lại cố định được mô hình của nó sai khác một đẳng cấu: các mô hình có cỡ khác nhau thì không đẳng cấu. Chẳng hạn, $\operatorname{Th}(\mathfrak{N})$ có các mô hình không đếm được, và $\operatorname{Th}(\mathfrak{R})$ có các mô hình đếm được (@ex:lsk-countable-reals). Một số lý thuyết cố định được mô hình của chúng ở một cỡ cho trước. Lý thuyết các thứ tự tuyến tính trù mật không có phần tử nhỏ nhất và không có phần tử lớn nhất có, sai khác một đẳng cấu, đúng một mô hình đếm được, là $(\mathbb{Q}, <)$. Chương 9 chứng minh điều này bằng phương pháp tiến lùi của Cantor.

::: check chk:lsk-upward
1. Trong chứng minh của @thm:lsk-upward, tại sao tập con hữu hạn $\Sigma_0$ cần $A$ vô hạn? Điều gì hỏng khi $\mathfrak{A}$ hữu hạn?
2. Cho $\mathfrak{A}$ là một cấu trúc hữu hạn và $\mathfrak{A} \preccurlyeq \mathfrak{B}$. Chỉ ra rằng $\mathfrak{A} = \mathfrak{B}$.
3. $\operatorname{Th}(\mathbb{Z}, <)$ có mô hình không đếm được không? Nó có mô hình đếm được nào không đẳng cấu với $(\mathbb{Z}, <)$ không?
:::
