---
title: Phạm trù các phạm trù
source: content/F6-category-theory/02-functors/07-fnt-cat.md
source_hash: "4d018146"
translator: agent
reviewed_by: ""
---

Các hàm tử hợp thành được với nhau, và mỗi phạm trù có một hàm tử đồng nhất. Vậy đến lượt mình, các phạm trù là các vật của một phạm trù. Mục này cũng xét các hàm tử hai biến, chẳng hạn $\operatorname{Hom}$, hàm tử phản biến ở một vị trí và hiệp biến ở vị trí kia.

## Cat

**Phạm trù các phạm trù nhỏ** $\mathsf{Cat}$ có các vật là các phạm trù nhỏ và các cấu xạ là các hàm tử giữa chúng. Hợp thành của các hàm tử là hợp thành của @sec:fnt-functors, và cấu xạ đồng nhất của $\mathcal{C}$ là hàm tử đồng nhất $1_{\mathcal{C}}$. Phép hợp thành có tính kết hợp, vì $H(G(F(f)))$ không phụ thuộc vào cách đọc nó. Các phạm trù phải nhỏ thì $\mathsf{Cat}$ mới nhỏ địa phương: các hàm tử giữa hai phạm trù nhỏ tạo thành một tập.

$\mathsf{Cat}$ là lớn, nên nó không phải là một vật của chính nó. Trong phạm trù đó, một đẳng cấu là một hàm tử $F$ có một hàm tử $G$ sao cho $G \circ F$ và $F \circ G$ là các hàm tử đồng nhất. Hàm tử $\mathrm{Mat}_K \to \mathsf{Vect}_K$ của @prop:fnt-mat-vect không phải là một đẳng cấu phạm trù, kể cả khi ta thu hẹp nó trên các không gian hữu hạn chiều. Chương 3 thay các đẳng thức $G \circ F = 1$ và $F \circ G = 1$ bằng các đẳng cấu tự nhiên.

Một số cách dựng của Chương 1 là các hàm tử trên $\mathsf{Cat}$. Phạm trù đối cho một hàm tử $\mathsf{Cat} \to \mathsf{Cat}$, vì một hàm tử $F \colon \mathcal{C} \to \mathcal{D}$ cũng là một hàm tử $\mathcal{C}^{\mathrm{op}} \to \mathcal{D}^{\mathrm{op}}$. Quy tắc $\mathcal{C} \mapsto \operatorname{ob} \mathcal{C}$ là một hàm tử quên $\mathsf{Cat} \to \mathsf{Set}$. Quy tắc $M \mapsto \mathsf{B}M$ là một hàm tử $\mathsf{Mon} \to \mathsf{Cat}$, và nó đầy đủ và trung thành theo ý 4 của @ex:fnt-functors.

## Hàm tử hai biến

Một hàm tử hai biến là một hàm tử $F \colon \mathcal{C} \times \mathcal{D} \to \mathcal{E}$ đi ra từ một phạm trù tích, còn gọi là một song hàm tử. Nó gửi một cặp cấu xạ $(f, g)$ đến $F(f, g)$. Cố định một biến thì được một hàm tử theo biến còn lại: $F(X, -) \colon \mathcal{D} \to \mathcal{E}$ gửi $g$ đến $F(1_X, g)$. Ví dụ chính là $\operatorname{Hom}$.

::: example ex:fnt-hom-bifunctor (Song hàm tử Hom)
Cho $\mathcal{C}$ là phạm trù nhỏ địa phương. Quy tắc
$$ (X, Y) \mapsto \operatorname{Hom}(X, Y) , \qquad (f, g) \mapsto \bigl(h \mapsto g \circ h \circ f\bigr) $$
là một hàm tử $\operatorname{Hom} \colon \mathcal{C}^{\mathrm{op}} \times \mathcal{C} \to \mathsf{Set}$. Ở đây $f \colon X' \to X$ và $g \colon Y \to Y'$, nên $g \circ h \circ f$ đi từ $X'$ đến $Y'$. Cố định $X$ thì được hàm tử Hom $\operatorname{Hom}(X, -)$ của @def:fnt-hom-functors, và cố định $Y$ thì được $\operatorname{Hom}(-, Y)$.
:::

@fig:fnt-hom-bifunctor vẽ $\operatorname{Hom}(f, g)$ như phép hợp thành ở phía trước và ở phía sau.

::: figure fig:fnt-hom-bifunctor {fig=f6-fnt-hom-bifunctor width=0.75}
Ánh xạ $\operatorname{Hom}(f, g)$ gửi $h \colon X \to Y$ đến $g \circ h \circ f \colon X' \to Y'$: $f$ được hợp thành trước $h$, và $g$ sau nó. Chương trình kiểm tra các luật hàm tử của $\operatorname{Hom} \colon \mathsf{Set}^{\mathrm{op}} \times \mathsf{Set} \to \mathsf{Set}$ cho mọi ánh xạ giữa các tập có nhiều nhất hai phần tử.
:::

Một hàm tử hai biến được xác định bởi hai họ hàm tử một biến của nó. Định lý sau cho biết những họ nào đến từ một hàm tử.

::: theorem thm:fnt-bifunctor (Hàm tử hai biến)
Cho $\mathcal{C}$, $\mathcal{D}$ và $\mathcal{E}$ là các phạm trù. Giả sử với mỗi vật $X$ của $\mathcal{C}$ có một hàm tử $L_X \colon \mathcal{D} \to \mathcal{E}$, và với mỗi vật $Y$ của $\mathcal{D}$ có một hàm tử $M_Y \colon \mathcal{C} \to \mathcal{E}$, với $L_X(Y) = M_Y(X)$. Giả sử với mọi $f \colon X \to X'$ và $g \colon Y \to Y'$
$$ L_{X'}(g) \circ M_Y(f) = M_{Y'}(f) \circ L_X(g) . $$
Khi đó có đúng một hàm tử $F \colon \mathcal{C} \times \mathcal{D} \to \mathcal{E}$ với $F(X, -) = L_X$ và $F(-, Y) = M_Y$ với mọi $X$ và $Y$. Nó được cho bởi $F(f, g) = L_{X'}(g) \circ M_Y(f)$.
:::

::: proof
Trong $\mathcal{C} \times \mathcal{D}$, $(f, g) = (f, 1_{Y'}) \circ (1_X, g) = (1_{X'}, g) \circ (f, 1_Y)$. Vậy một hàm tử $F$ có các thu hẹp đã cho phải có $F(X, Y) = L_X(Y)$ và $F(f, g) = L_{X'}(g) \circ M_Y(f)$, nên $F$ là duy nhất. Định nghĩa $F$ theo cách này. Khi đó $F(1_X, g) = L_X(g) \circ M_Y(1_X) = L_X(g)$ và $F(f, 1_Y) = L_{X'}(1_Y) \circ M_Y(f) = M_Y(f)$, nên $F$ có các thu hẹp đã cho, và $F(1_X, 1_Y) = 1$. Với $(f_2, g_2) \circ (f_1, g_1)$, trong đó $f_1 \colon X \to X'$, $f_2 \colon X' \to X''$, $g_1 \colon Y \to Y'$ và $g_2 \colon Y' \to Y''$,
$$ F(f_2, g_2) \circ F(f_1, g_1) = L_{X''}(g_2) \circ M_{Y'}(f_2) \circ L_{X'}(g_1) \circ M_Y(f_1) . $$
Giả thiết cho $f_2$ và $g_1$ thay cặp ở giữa bằng $L_{X''}(g_1) \circ M_Y(f_2)$. Sau đó các luật của $L_{X''}$ và $M_Y$ cho $L_{X''}(g_2 \circ g_1) \circ M_Y(f_2 \circ f_1) = F(f_2 \circ f_1, g_2 \circ g_1)$.
:::

::: lean thm:fnt-bifunctor
:::

Với $\operatorname{Hom}$, giả thiết chính là tính kết hợp: hợp thành với $g$ ở phía sau và với $f$ ở phía trước có thể làm theo thứ tự nào cũng được. Định lý có một bản đồng hành cho các phép biến đổi tự nhiên. Cho $F, G \colon \mathcal{C} \times \mathcal{D} \to \mathcal{E}$ là các hàm tử và $\alpha_{X, Y} \colon F(X, Y) \to G(X, Y)$ là một họ cấu xạ. Nếu $\alpha$ tự nhiên theo $X$ với mỗi $Y$ cố định, và tự nhiên theo $Y$ với mỗi $X$ cố định, thì nó là tự nhiên như một phép biến đổi $F \Rightarrow G$. Hình vuông ứng với $(f, g)$ tách thành hình vuông ứng với $(f, 1)$ đặt cạnh hình vuông ứng với $(1, g)$, theo phép phân tích trong chứng minh. Vậy “tự nhiên theo từng biến” và “tự nhiên” có cùng một nghĩa.

::: check chk:fnt-cat
1. Có bao nhiêu hàm tử từ $\mathsf{2}$ đến $\mathsf{2}$? Những hàm tử nào trong số đó là đẳng cấu của $\mathsf{Cat}$?
2. Với $\mathcal{C} = \mathsf{Set}$, tính $\operatorname{Hom}(f, g)(h)$ với $f \colon \{0\} \to \{0, 1\}$, $f(0) = 1$, $g = 1_{\mathbb{N}}$, và $h \colon \{0, 1\} \to \mathbb{N}$, $h(x) = x + 5$.
3. Tích $(X, Y) \mapsto X \times Y$ có phải là một hàm tử $\mathsf{Set} \times \mathsf{Set} \to \mathsf{Set}$ không? Nó làm gì với một cặp ánh xạ?
:::
