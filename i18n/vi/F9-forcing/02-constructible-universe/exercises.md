---
title: "Bài tập"
source: content/F9-forcing/02-constructible-universe/exercises.md
source_hash: "48f30ea6"
translator: agent
reviewed_by: ""
---

::: exercise exr:cstr-one-element {level=1}
Tìm một công thức không có tham số chọn ra tập con $\{1, \{1\}\}$ của $V_3$. Đó là hàng không có công thức trong @fig:cstr-opening. Hai tập này có điểm gì chung?
:::

::: exercise exr:cstr-l-five {level=1}
Chỉ ra rằng $L_5$ có 65536 phần tử. Bao nhiêu phần tử trong số đó không thuộc $L_4$?
:::

::: exercise exr:cstr-omega-singleton {level=1}
Tìm $\beta$ nhỏ nhất với $\{\omega\} \in L_\beta$.
:::

::: exercise exr:cstr-finite-subsets {level=1}
Chỉ ra rằng mỗi tập con hữu hạn của $L_\alpha$ là một phần tử của $L_{\alpha + 1}$. Cho $\lambda$ là một số thứ tự giới hạn. Chỉ ra rằng mỗi tập con hữu hạn của $L_\lambda$ là một phần tử của $L_\lambda$.
:::

::: exercise exr:cstr-stage-element {level=2}
1. Chỉ ra rằng $L_\alpha \in L_{\alpha + 1}$ và $L_\alpha \notin L_\alpha$, và rằng hạng của $L_\alpha$ là $\alpha$.
2. Cho $\alpha$ vô hạn và $b \in L_\alpha$. Chỉ ra rằng $L_\alpha \setminus \{b\}$ thuộc $L_{\alpha + 1}$ và không thuộc $L_\alpha$. Tầng $\alpha + 1$ nhận bao nhiêu tập mới?
:::

::: exercise exr:cstr-rank {level=2}
1. Chỉ ra rằng hạng của một tập $x \in \mathbf{L}$ không quá bậc xây dựng của nó.
2. Tìm một tập mà với nó hai số này khác nhau.
3. Giả sử $\mathbf{V} = \mathbf{L}$. Chỉ ra rằng với mỗi $\gamma$ đếm được, có một tập hạng $\omega$ có bậc xây dựng lớn hơn $\gamma$.
:::

::: exercise exr:cstr-h-omega-one {level=2}
Chứng minh rằng nếu $\mathbf{V} = \mathbf{L}$ thì $L_{\omega_1} = H(\omega_1)$. Với một tập $x \in H(\omega_1)$, hãy lấy một tầng $L_\delta$ chứa $x$ trong đó $\sigma$ đúng, và một $X \preccurlyeq L_\delta$ đếm được chứa $x$ và mọi phần tử của $\operatorname{TC}(x)$. Sau đó áp dụng phép co cho $X$.
:::

::: exercise exr:cstr-l-of-a-cap {level=2}
Cho $A$ là một tập và $B = A \cap \mathbf{L}[A]$. Chứng minh bằng quy nạp rằng $L_\alpha[A] = L_\alpha[B]$ với mỗi $\alpha$, mà không dùng @thm:cstr-l-of-a. Sau đó tìm $\mathbf{L}[A]$ với $A = \{x\}$, trong đó $x \notin \mathbf{L}$.
:::

::: exercise exr:cstr-l-singleton {level=2}
Cho $x \subseteq \omega$. Chỉ ra rằng $\mathbf{L}(\{x\}) = \mathbf{L}[x]$. Tiên đề chọn có đúng trong $\mathbf{L}(\{x\})$ không?
:::

::: exercise exr:cstr-v-l-hod {level=2}
Chỉ ra rằng $\mathbf{V} = \mathbf{L}$ kéo theo $\mathbf{HOD} = \mathbf{V}$. Viết một chứng minh dùng @thm:cstr-minimal. Viết một chứng minh thứ hai chỉ ra bằng quy nạp theo $\alpha$ rằng mỗi phần tử của $L_\alpha$ định nghĩa được từ số thứ tự.
:::

::: exercise exr:cstr-v-omega {level=2}
1. Chỉ ra rằng $V_\omega = L_\omega$ và $V_{\omega + 1} \ne L_{\omega + 1}$. Bạn có thể nêu một phần tử của hiệu hai tập này không?
2. Giả sử $V_\alpha = L_\alpha$ với một $\alpha > \omega$ nào đó. Chỉ ra rằng $|\alpha| \ge 2^{\aleph_0}$.
3. Giả sử $\mathbf{V} = \mathbf{L}$. Chỉ ra rằng với mỗi $\gamma$ có $\alpha > \gamma$ sao cho $V_\alpha = L_\alpha$.
:::

::: exercise exr:cstr-new-reals {level=2}
Ta làm việc trong ZFC. Cho $Z$ là tập các số thứ tự đếm được $\alpha$ mà $L_{\alpha + 1} \setminus L_\alpha$ chứa một tập con của $\omega$.

1. Tìm hai phần tử của $Z$.
2. Giả sử $\omega_1^{\mathbf{L}} = \omega_1$. Chỉ ra rằng $Z$ không đếm được. Dùng @exr:cstr-h-omega-one trong $\mathbf{L}$, và định lý Cantor trong $\mathbf{L}$.
:::

::: exercise exr:cstr-quantifiers {level=2 compute=true}
Với mỗi tập trong 16 tập con của $V_3$, tìm số nhỏ nhất các lượng từ trong một công thức không có tham số định nghĩa tập đó. Có bao nhiêu tập con không cần lượng từ nào, cần một, và cần hai?
:::

::: exercise exr:cstr-lean {level=2 lean=true}
Trong Mathlib, `A.Definable₁ L s` nói rằng tập `s` định nghĩa được trong một cấu trúc cho ngôn ngữ `L` với tham số từ tập `A`. Chứng minh trong Lean rằng mỗi tập con của một cấu trúc hữu hạn định nghĩa được với tham số, như trong @prop:cstr-def-finite.
:::

::: exercise exr:cstr-inner-model-test {level=3}
Ta gọi một lớp $N$ là *hầu như phổ dụng* (almost universal) nếu mỗi tập $x \subseteq N$ là một tập con của một $y \in N$ nào đó. Ta làm việc trong ZF. Cho $N$ là một lớp bắc cầu chứa mọi số thứ tự.

1. Giả sử $N$ hầu như phổ dụng, và mỗi tiên đề tách đúng trong $N$. Chỉ ra rằng $N$ là một mô hình trong.
2. Chỉ ra rằng mỗi mô hình trong là hầu như phổ dụng.
:::

::: exercise exr:cstr-dc {level=3}
Giả sử tiên đề chọn phụ thuộc (@def:cho-dependent-choice) đúng trong $\mathbf{V}$. Ta chỉ ra rằng nó đúng trong $\mathbf{L}(\mathbb{R})$, với $\mathbb{R} = \mathcal{P}(\omega)$.

1. Tìm một hàm lớp $F$ từ $\mathbf{Ord} \times \mathbb{R}$ lên $\mathbf{L}(\mathbb{R})$ định nghĩa được trong $\mathbf{L}(\mathbb{R})$. Hãy đặt tên cho các phần tử của $\mathbf{L}(\mathbb{R})$ như trong Mục 2.8, nhưng cho phép một số thực làm tham số.
2. Cho $X \ne \emptyset$ và $R \subseteq X \times X$ thuộc $\mathbf{L}(\mathbb{R})$, và giả sử với mỗi $x \in X$ có $y \in X$ với $x \mathrel{R} y$. Dùng tiên đề chọn phụ thuộc trong $\mathbf{V}$ để tìm một dãy số thực $r_0, r_1, \dots$ dẫn đến một dãy $x_0 \mathrel{R} x_1 \mathrel{R} x_2 \cdots$. Mã hóa các số thực này thành một số thực.
:::

::: exercise exr:cstr-goedel-operations {level=3}
Gödel cũng định nghĩa $\mathbf{L}$ mà không dùng mã của các công thức. Ta quy ước một bộ là $(x_1, \dots, x_n) = ((x_1, \dots, x_{n-1}), x_n)$, với $(x_1) = x_1$. Ta dùng các phép toán $\{X, Y\}$, $X \setminus Y$, $X \times Y$, $\operatorname{dom}(X) = \{u : \exists v\ (u, v) \in X\}$, và
$$ \begin{aligned} E(X) &= \{(u, v) \in X : u \in v\}, & X^{-1} &= \{(v, u) : (u, v) \in X\}, \\ Q(X) &= \{((u, v), w) : ((u, w), v) \in X\}, & R(X) &= \{((u, v), w) : (u, (v, w)) \in X\} . \end{aligned} $$

1. Tìm $E(A \times A)$ với $A = \{0, 1, 2\}$.
2. Cho $i \ne j$ và $i, j \le n$. Chỉ ra rằng $\{(x_1, \dots, x_n) \in A^n : x_i \in x_j\}$ thu được từ $A$ bằng hữu hạn phép toán trong số này.
3. Cho $A$ bắc cầu. Chỉ ra rằng $\{(x_1, \dots, x_n) \in A^n : (A, \in) \models \varphi[x_1, \dots, x_n]\}$ thu được từ $A$ bằng các phép toán này, với mỗi công thức $\varphi$.
4. Suy ra rằng mỗi phần tử của $\operatorname{Def}(A)$ thu được từ $A$ và hữu hạn phần tử của $A$ bằng tám phép toán này.
:::

::: exercise exr:cstr-hod-hod {level=4 source=mcaloon1974}
Câu $\mathbf{V} = \mathbf{HOD}$ không nhất thiết đúng trong mô hình $\mathbf{HOD}$. McAloon nghiên cứu dãy các mô hình mà ta thu được nếu ta lập $\mathbf{HOD}$ lặp đi lặp lại.

1. Đi theo chứng minh phần 1 của @thm:cstr-minimal với $\mathbf{HOD}$ thay cho $\mathbf{L}$. Chứng minh hỏng ở bước nào?
2. Chỉ ra trong ZF rằng $\mathbf{L} \subseteq \mathbf{HOD}^{\mathbf{HOD}} \subseteq \mathbf{HOD}$, trong đó $\mathbf{HOD}^{\mathbf{HOD}}$ là lớp các tập mà $\mathbf{HOD}$ gọi là định nghĩa được di truyền từ số thứ tự.
3. Giả sử $\mathbf{HOD} = \mathbf{L}$. Câu $\mathbf{V} = \mathbf{HOD}$ có đúng trong $\mathbf{HOD}$ không?
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao một công thức có thể chỉ ra mỗi tập con của $V_4$, nhưng không phải mọi tập con của $V_\omega$.
- Lớp $\mathbf{L}$ của Gödel chỉ có những tập bắt buộc phải tồn tại. Câu $\mathbf{V} = \mathbf{L}$ có phải là một tiên đề tốt cho toàn bộ toán học không? Tìm một lý do ủng hộ và một lý do phản đối.
- *Dạy lại.* Xét một người sống trong một mô hình trong $N$ và thực hiện phép dựng $\mathbf{L}$ ở đó. Giải thích vì sao người ấy tìm được cùng một lớp $\mathbf{L}$ như chúng ta.
- Dự án: Làm một tấm áp phích về 16 tập con của $V_3$ với một công thức cho mỗi tập. Nhờ người xem tìm các công thức ngắn hơn, và kiểm tra các công thức đó bằng tay hoặc bằng chương trình của Mục 2.9.
