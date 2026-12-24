---
title: "Một đối tượng generic làm được gì"
source: content/F9-forcing/04-forcing-posets/04-fpos-what-it-does.md
source_hash: "65fd32f6"
translator: agent
reviewed_by: ""
---

Mục này chỉ ra ba đối tượng mới mà một bộ lọc generic có thể cho ta. Sau đó mục này nêu bốn dạng của định nghĩa.

Trong mục này, $M$ là một mô hình bắc cầu đếm được của ZFC. Ở đây một *số thực* là một hàm từ $\omega$ đến $2$, hoặc là tập $\{n : g(n) = 1\}$ ứng với một hàm $g$ như vậy.

## Hàm của một bộ lọc generic

Lấy $\mathbb{P} = \operatorname{Fn}(\omega, 2)$ và bộ lọc $G$ chứa các điều kiện $\{(0, 1)\}$, $\{(0, 1), (1, 0)\}$, $\{(0, 1), (1, 0), (2, 0)\}$ và cứ thế tiếp tục. Hợp của chúng là hàm $g$ với $g(0) = 1$, $g(1) = 0$, $g(2) = 0, \dots$. Vậy thay cho bộ lọc, ta có thể nói về hàm $\bigcup G$.

::: proposition prop:fpos-generic-function (Hàm của một bộ lọc generic)
Cho $I, J \in M$ với $J \ne \emptyset$, và cho $\kappa$ là một bản số vô hạn của $M$. Đặt $\mathbb{P} = \operatorname{Fn}(I, J, \kappa)^M$, cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$, và đặt $g = \bigcup G$.

1. Hợp $g$ là một hàm từ $I$ đến $J$, và $G = \{p \in \mathbb{P} : p \subseteq g\}$.
2. Nếu $|I| \ge \kappa$ trong $M$ thì $g$ nhận mỗi giá trị $j \in J$.
3. Nếu $|I| \ge \kappa$ trong $M$ và $J$ có ít nhất hai phần tử thì $g \notin M$.
:::

::: proof
*Phần 1.* Hai phần tử bất kỳ của $G$ là tương thích, nên chúng trùng nhau tại mỗi vị trí chung, và $g$ là một hàm. Với mỗi $i \in I$, tập $D_i = \{p \in \mathbb{P} : i \in \operatorname{dom}(p)\}$ thuộc $M$. Tập này trù mật, vì ta có thể thêm một giá trị tại $i$. Vậy $G \cap D_i \ne \emptyset$, và $i \in \operatorname{dom}(g)$.

Nếu $p \in G$ thì $p \subseteq g$. Bây giờ cho $p \in \mathbb{P}$ với $p \subseteq g$. Tập $\{q \in \mathbb{P} : q \le p \text{ hoặc } q \perp p\}$ thuộc $M$, và tập này trù mật: một điều kiện tương thích với $p$ có một mở rộng nằm dưới $p$. Lấy một $q \in G$ thuộc tập này. Các hàm $q$ và $p$ đều là các phần của $g$, nên chúng tương thích. Do đó $q \le p$, và $p \in G$.

*Phần 2.* Cho $j \in J$. Tập $\{p \in \mathbb{P} : p(i) = j \text{ với một } i \in \operatorname{dom}(p)\}$ thuộc $M$. Tập này trù mật, vì mỗi điều kiện còn để tự do một $i \in I$ nào đó. Vậy $G$ gặp tập này.

*Phần 3.* Poset này không có nguyên tử, nên $G \notin M$ theo @prop:fpos-not-in-model. Theo phần 1, nếu $g$ thuộc $M$ thì $M$ định nghĩa được $G$ từ $g$. Vậy $g \notin M$.
:::

## Ba đối tượng

*Một số thực mới.* Với $I = \omega$ và $J = 2$, ta nhận được một hàm $g: \omega \to 2$ không thuộc $M$. Hàm này đáp ứng mỗi yêu cầu của $M$. Vậy $\{n : g(n) = 1\}$ là tập $b$ của Mục 4.1.

*Một ánh xạ từ $\omega$ lên một số thứ tự lớn.* Cho $\lambda \in M$ là một số thứ tự vô hạn, và lấy $\operatorname{Fn}(\omega, \lambda)$. Một điều kiện là một danh sách hữu hạn các giá trị, chẳng hạn $\{(0, \omega + 1), (3, 7)\}$. Phần 2 nói rằng $g$ là một ánh xạ từ $\omega$ *lên* $\lambda$. Giả sử $\lambda$ không đếm được trong $M$, ví dụ $\lambda = \omega_1^M$. Trong $M$ không có ánh xạ nào từ $\omega$ lên $\lambda$. Nhưng trong mỗi mô hình bắc cầu của ZF chứa $G$ và các phần tử của $M$, có một ánh xạ như vậy, và $\lambda$ đếm được trong mô hình đó. Vậy số thứ tự mà $M$ gọi là $\omega_1$ không phải là một bản số trong mô hình lớn hơn. Ta nói rằng $\operatorname{Fn}(\omega, \lambda)$ *làm sụp* $\lambda$.

*Một danh sách dài các số thực khác nhau.* Đặt $\lambda = \omega_2^M$, số thứ tự mà $M$ gọi là $\omega_2$, và lấy $\operatorname{Fn}(\lambda \times \omega, 2)$. Một điều kiện quyết định hữu hạn ô trong một bảng các số không và số một, với một hàng cho mỗi $\alpha < \lambda$ và một cột cho mỗi $n \in \omega$. Hàm generic $g: \lambda \times \omega \to 2$ điền đầy bảng. Hàng thứ $\alpha$ là số thực $g_\alpha$ với $g_\alpha(n) = g(\alpha, n)$.

Hai hàng bất kỳ là khác nhau. Với $\alpha \ne \beta$, xét
$$ D_{\alpha, \beta} = \{p : p(\alpha, n) \ne p(\beta, n) \text{ với một } n \text{ mà } (\alpha, n), (\beta, n) \in \operatorname{dom}(p)\} . $$
Tập này thuộc $M$. Tập này trù mật: một điều kiện $p$ là hữu hạn, nên có một cột $n$ mà $p$ không quyết định gì. Ta thêm các giá trị $p(\alpha, n) = 0$ và $p(\beta, n) = 1$. Vậy $G$ gặp $D_{\alpha, \beta}$, và $g_\alpha \ne g_\beta$. Ánh xạ $\alpha \mapsto g_\alpha$ từ $\omega_2^M$ đến tập các số thực là một đơn ánh.

::: pitfall
Từ đó chưa suy ra rằng [[continuum-hypothesis|giả thuyết continuum]] sai trong một mô hình lớn hơn. Tập $\omega_2^M$ là một số thứ tự đếm được trong $\mathbf{V}$. Trong mô hình lớn hơn, số các số thực ít nhất là $\omega_2^M$, nhưng $\omega_2^M$ có còn là bản số không đếm được thứ hai trong mô hình đó không? Ví dụ $\operatorname{Fn}(\omega, \lambda)$ ở trên cho thấy một bộ lọc generic có thể phá hủy các bản số. Chương 6 trả lời câu hỏi này cho $\operatorname{Fn}(\lambda \times \omega, 2)$.
:::

## Bốn dạng của định nghĩa

::: proposition prop:fpos-equivalent (Một bộ lọc generic phải gặp những tập nào?)
Cho $\mathbb{P} \in M$ là một poset forcing, và cho $G$ là một bộ lọc trên $\mathbb{P}$. Các phát biểu sau là tương đương.

1. Bộ lọc $G$ gặp mỗi tập trù mật $D \in M$, tức là $G$ generic trên $M$.
2. Bộ lọc $G$ gặp mỗi tập mở trù mật $D \in M$.
3. Bộ lọc $G$ gặp mỗi tập tiền trù mật $D \in M$.
4. Bộ lọc $G$ gặp mỗi phản xích tối đại $A \in M$.
:::

::: proof
*Từ 1 suy ra 2.* Một tập mở trù mật là trù mật.

*Từ 2 suy ra 3.* Cho $D \in M$ là một tập tiền trù mật. Bao đóng xuống dưới $\mathord{\downarrow} D$ của nó thuộc $M$ và là mở trù mật (Mục 4.2). Lấy $q \in G \cap \mathord{\downarrow} D$. Khi đó $q \le d$ với một $d \in D$, và $d \in G$ vì $G$ đóng lên trên.

*Từ 3 suy ra 4.* Một phản xích tối đại là tiền trù mật theo phần 2 của @lem:fpos-maximal-antichain.

*Từ 4 suy ra 1.* Cho $D \in M$ là một tập trù mật. Tiên đề chọn đúng trong $M$, nên @lem:fpos-maximal-antichain đúng trong $M$. Phần 3 của bổ đề này cho một tập $A \in M$ với $A \subseteq D$, và $A$ là một phản xích tối đại trong $M$. Khái niệm này là tuyệt đối, nên $A$ là một phản xích tối đại. Lấy $p \in G \cap A$. Khi đó $p \in G \cap D$.
:::

Dạng thứ tư giải thích từ “quyết định”. Một phản xích tối đại $A \in M$ là một câu hỏi, với một câu trả lời cho mỗi $a \in A$. Một bộ lọc generic chứa *đúng một* phần tử của $A$: ít nhất một theo mệnh đề trên, và nhiều nhất một vì hai phần tử của $A$ không tương thích. Ví dụ, các điều kiện $\{(5, 0)\}$ và $\{(5, 1)\}$ là hai câu trả lời cho câu hỏi “$g(5)$ bằng bao nhiêu?”.

## Trù mật dưới một điều kiện

Thường thì một tập chỉ trù mật dưới một điều kiện nào đó mà ta biết là thuộc $G$. Như vậy là đủ.

::: proposition prop:fpos-dense-below (Trù mật dưới một phần tử)
Cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$, và cho $E \in M$ với $E \subseteq \mathbb{P}$.

1. Nếu $E$ trù mật dưới một $p \in G$ nào đó thì $G \cap E \ne \emptyset$.
2. Hoặc $G \cap E \ne \emptyset$, hoặc có một $q \in G$ không tương thích với bất kỳ $e \in E$ nào.
3. Nếu $G'$ là một bộ lọc trên $\mathbb{P}$ với $G \subseteq G'$ thì $G' = G$.
:::

::: proof
*Phần 1.* Đặt $D = E \cup \{q \in \mathbb{P} : q \perp p\}$. Tập này thuộc $M$. Tập này trù mật: cho $q \in \mathbb{P}$. Nếu $q \perp p$ thì $q \in D$. Trong trường hợp còn lại, lấy $r \le p$ với $r \le q$, rồi lấy $e \in E$ với $e \le r$. Vậy $G$ gặp $D$. Không có phần tử nào của $G$ không tương thích với $p$, nên $G$ gặp $E$.

*Phần 2.* Đặt $D$ là tập các điều kiện $q$ sao cho $q \le e$ với một $e \in E$, hoặc $q \perp e$ với mọi $e \in E$. Tập này thuộc $M$ và trù mật: một điều kiện không thuộc loại thứ hai thì tương thích với một $e \in E$, nên nó có một mở rộng thuộc loại thứ nhất. Lấy $q \in G \cap D$. Nếu $q \le e$ với $e \in E$ thì $e \in G \cap E$. Trong trường hợp còn lại, $q$ là điều kiện cần tìm.

*Phần 3.* Cho $p \in G'$. Nếu $p \notin G$ thì phần 2 với $E = \{p\}$ cho một $q \in G$ thỏa mãn $q \perp p$. Nhưng $q$ và $p$ cùng thuộc bộ lọc $G'$. Đây là một mâu thuẫn.
:::

::: example ex:fpos-generic-ultrafilter (Một bộ lọc generic chọn bên nào)
Đặt $\mathbb{P}$ là poset gồm các tập con vô hạn của $\omega$ thuộc $M$, với thứ tự là quan hệ bao hàm, và cho $G$ là một bộ lọc generic trên $M$. Giả sử tập $a$ các số chẵn thuộc $G$. Đặt $E$ là tập mọi $x \in \mathbb{P}$ với $x \subseteq a$ sao cho $x$ chỉ chứa các bội của 4 hoặc không chứa bội nào của 4. Tập này trù mật dưới $a$, vì một trong hai phần của một tập vô hạn các số chẵn là vô hạn. Vậy $G$ chứa tập các bội của 4 hoặc tập các số chẵn còn lại. Theo cùng cách đó, với mỗi $X \in M$ thỏa mãn $X \subseteq \omega$, bộ lọc $G$ chứa đúng một trong hai tập $X$ và $\omega \setminus X$.
:::

::: check chk:fpos-what-it-does
1. Cho $g: \omega \to 2$ là hàm của một bộ lọc generic trên $\operatorname{Fn}(\omega, 2)$. Chỉ ra rằng $g(n) = g(n + 1) = g(n + 2)$ với vô hạn số $n$.
2. Đặt $\lambda = \omega_1^M$, và cho $g: \omega \to \lambda$ là hàm của một bộ lọc generic trên $\operatorname{Fn}(\omega, \lambda)$. Chỉ ra rằng với mỗi $\alpha < \lambda$ có một $n$ với $g(n) = \alpha$ và $g(n + 1) = \alpha + 1$.
3. Trong bảng với các hàng $g_\alpha$, cho $\alpha \ne \beta$. Chỉ ra rằng $g_\alpha(n) = g_\beta(n)$ với vô hạn số $n$.
4. Cho $E \in M$ là một tập con của $\mathbb{P}$ sao cho $G \cap E = \emptyset$. Tập $E$ có thể tiền trù mật không?
:::
