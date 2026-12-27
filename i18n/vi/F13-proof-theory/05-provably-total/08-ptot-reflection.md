---
title: "Một chứng minh có phải là một bảo đảm không?"
source: content/F13-proof-theory/05-provably-total/08-ptot-reflection.md
source_hash: "5889e38c"
translator: agent
reviewed_by: ""
---

Giả sử $\mathsf{PA}$ chứng minh rằng một chương trình nào đó dừng. Chương trình ấy có dừng không? Ta đã trả lời câu hỏi này ở cuối mục trước: có, vì các tiên đề của $\mathsf{PA}$ đều đúng. Nhưng câu trả lời ấy được đưa ra từ bên ngoài, khi ta có sẵn tập $\mathbb{N}$ trong tay. Một lý thuyết về số học có tự nói được điều này không? Và nó được thêm gì nếu ta cho phép nó nói điều này?

## Nguyên lý

Câu “chương trình $e$ dừng trên đầu vào $x$” là $\exists s \, \mathrm{Run}(e, x, s)$. Mọi câu $\Sigma_1$ đều viết được dưới dạng này, vì một chương trình có thể tìm một nhân chứng (@lem:ptot-search). Vậy chỉ cần nói về các chương trình là đủ.

::: definition def:ptot-reflection (Nguyên lý phản xạ) {lean="none: Mathlib không có phép số học hóa các chứng minh"}
Cho $T$ là một lý thuyết chứa $\mathsf{PRA}$, với một danh sách đệ quy nguyên thủy các tiên đề. **Nguyên lý phản xạ của một lý thuyết** $T$, ở đây dành cho các câu $\Sigma_1$, là câu
$$ \mathrm{Rfn}_T \; = \; \forall e \, \forall x \, \forall p \; \Bigl( \mathrm{Prf}_T \bigl( p, \ulcorner \exists s \, \mathrm{Run}^\circ(\dot{e}, \dot{x}, s) \urcorner \bigr) \rightarrow \exists s \, \mathrm{Run}(e, x, s) \Bigr) . $$ {#eq:ptot-reflection}
Nói bằng lời: nếu $T$ chứng minh rằng một chương trình dừng trên một đầu vào thì chương trình ấy dừng trên đầu vào này.
:::

Các dấu chấm có nghĩa là các số hạng số của $e$ và $x$ đứng trong câu này, như trong Chương 1. Vòng tròn nhỏ là phép dịch sang ngôn ngữ của $T$.

Nếu $e$ dừng trên $x$ thì phép kéo theo này không nói điều gì mới, vì $\mathsf{PRA}$ chứng minh bằng một phép tính rằng $e$ dừng. Nó nói một điều gì đó khi $e$ không dừng: khi ấy $T$ không có chứng minh nào rằng $e$ dừng. Chỉ một đầu vào và một chương trình chạy mãi mãi trong một vòng lặp đơn giản đã cho ta tính phi mâu thuẫn của $T$, như ta sẽ thấy. Câu $\mathrm{Rfn}_T$ nói điều này cho mọi chương trình, mọi đầu vào và mọi chứng minh cùng một lúc. Trong @exr:ptot-one-program, bạn sẽ chỉ ra rằng $\mathsf{PA}$ chứng minh phép kéo theo cho một chương trình và một đầu vào cho trước chỉ khi chương trình ấy dừng trên đầu vào này.

::: example ex:ptot-bad-reflection (Một lý thuyết không được tin chính mình)
Cho $T$ là $\mathsf{PA}$ với tiên đề $\neg \mathrm{Con}_{\mathsf{PA}}$, như trong @ex:ptot-unsound. Lý thuyết $T$ phi mâu thuẫn, nên $\mathrm{Con}_T$ đúng. Nhưng $T$ chứng minh rằng phép tìm kiếm một mâu thuẫn trong $\mathsf{PA}$ dừng, mà phép tìm kiếm ấy không dừng. Vậy $\mathrm{Rfn}_T$ sai. Một lý thuyết có thể phi mâu thuẫn mà vẫn đưa ra những bảo đảm sai về các chương trình.
:::

Với $\mathsf{PA}$, nguyên lý này đúng. Nhưng nó nói nhiều hơn tính phi mâu thuẫn, và ví dụ trên cho thấy lý do. Sau đây là một chứng minh.

::: proposition prop:ptot-beyond-consistency (Nhiều hơn tính phi mâu thuẫn) {lean="none: Mathlib không có phép số học hóa các chứng minh"}

1. Lý thuyết $\mathsf{PRA}$ với tiên đề $\mathrm{Rfn}_{\mathsf{PA}}$ chứng minh $\mathrm{Con}_{\mathsf{PA}}$. Nó cũng chứng minh $\mathrm{Con}_S$, trong đó $S$ là $\mathsf{PA}$ với tiên đề $\mathrm{Con}_{\mathsf{PA}}$.
2. Lý thuyết $\mathsf{PRA}$ với tiên đề $\mathrm{Con}_{\mathsf{PA}}$ không chứng minh $\mathrm{Rfn}_{\mathsf{PA}}$.
3. Lý thuyết $\mathsf{PA}$ không chứng minh $\mathrm{Rfn}_{\mathsf{PA}}$.
:::

::: proof

1. Ta làm việc trong $\mathsf{PRA}$ cùng với nguyên lý này. Cho $e$ là một chương trình chạy mãi mãi trong một vòng lặp trên mỗi đầu vào. Lý thuyết $\mathsf{PRA}$ chứng minh rằng chương trình này không có lần chạy nào dừng, bằng quy nạp theo vị trí trong lần chạy. Giả sử $\mathsf{PA}$ chứng minh $0 = 1$. Khi đó nó chứng minh mọi câu, trong đó có câu nói rằng $e$ dừng trên đầu vào 0. Theo nguyên lý phản xạ, $e$ dừng, và điều này sai. Vậy $\mathrm{Con}_{\mathsf{PA}}$ đúng. Bây giờ giả sử $S$ chứng minh $0 = 1$. Khi đó $\mathsf{PA}$ chứng minh $\neg \mathrm{Con}_{\mathsf{PA}}$, câu nói rằng phép tìm kiếm một chứng minh của $0 = 1$ trong $\mathsf{PA}$ dừng. Theo nguyên lý phản xạ, phép tìm kiếm này dừng. Vậy $\mathsf{PA}$ chứng minh $0 = 1$, và ta đã loại trừ điều này rồi.
2. Các tiên đề của $S$ đều đúng, nên $S$ phi mâu thuẫn. Giả sử $\mathsf{PRA}$ với $\mathrm{Con}_{\mathsf{PA}}$ chứng minh $\mathrm{Rfn}_{\mathsf{PA}}$. Theo phần 1, nó chứng minh $\mathrm{Con}_S$. Mọi điều mà nó chứng minh đều chứng minh được trong $S$, nên $S$ chứng minh $\mathrm{Con}_S$. Điều này mâu thuẫn với @thm:hilp-second.
3. Nếu $\mathsf{PA}$ chứng minh nguyên lý này thì theo phần 1, nó sẽ chứng minh $\mathrm{Con}_{\mathsf{PA}}$. Điều này lại mâu thuẫn với @thm:hilp-second.
:::

## Nguyên lý này cho ta điều gì

@thm:ptot-fast-total có một chứng minh cho mỗi $\alpha$, và không chứng minh nào trong $\mathsf{PA}$ bao quát tất cả các $\alpha$. Nhưng *ta* biết các chứng minh này trông như thế nào. Một chương trình có thể viết chúng ra, mỗi $\alpha$ một chứng minh. Một lý thuyết biết điều này và tin các chứng minh của $\mathsf{PA}$ thì rút ra được kết luận mà $\mathsf{PA}$ không rút ra được. Phép phản xạ hoạt động như vậy.

::: proposition prop:ptot-reflection (Phản xạ và nguyên lý giảm) {lean="none: Mathlib không có lý thuyết PRA"}

1. Lý thuyết $\mathsf{PRA}$ với tiên đề $\mathrm{Rfn}_{\mathsf{PA}}$ chứng minh rằng $F_{\varepsilon_0}$ là toàn phần, dưới dạng $\forall n \, \exists i \; \operatorname{cd}(\hat{\omega}^{e_n}, n, i) = 0$.
2. Lý thuyết $\mathsf{PRA}$ với tiên đề $\mathrm{Rfn}_{\mathsf{PA}}$ chứng minh nguyên lý giảm cho mỗi ký hiệu hàm $f$ (@def:onot-descent).
3. Có một ký hiệu hàm $f$ sao cho $\mathsf{PRA}$ với nguyên lý giảm cho $f$ chứng minh $\mathrm{Rfn}_{\mathsf{PA}}$.
:::

::: proof

1. *Các chứng minh là giá trị của một hàm.* Gọi $e$ là chương trình của @lem:ptot-search đi từ $(\hat{\omega}^{e_n}, n)$ cho đến khi mã là 0. Ta tìm một ký hiệu hàm $\pi$ sao cho $\mathsf{PRA}$ chứng minh
$$ \mathrm{Prf}_{\mathsf{PA}} \bigl( \pi(n), \ulcorner \exists s \, \mathrm{Run}^\circ(\bar{e}, \dot{n}, s) \urcorner \bigr) . $$ {#eq:ptot-proof-writer}
Khi đó nguyên lý này cho ta $\exists s \, \mathrm{Run}(\bar{e}, n, s)$ với mọi $n$, và @lem:ptot-search cho ta khẳng định.

   Gọi $A_0 = D$ là công thức của @eq:ptot-ends, và gọi $A_{j + 1}$ là bước nhảy $A_j'$ của @eq:gent-jump. Mã của $A_j$ là một hàm đệ quy nguyên thủy của $j$. Chứng minh của @lem:gent-jump là một văn bản duy nhất có một chỗ dành cho công thức $A$. Vậy có một hàm đệ quy nguyên thủy nhận mã của $A$ và cho ra một chứng minh trong $\mathsf{PA}$ của
$$ \forall a \; \bigl( \mathrm{TI}(a, A') \rightarrow \mathrm{TI}(\hat{\omega}^a, A) \bigr) . $$
   Một hàm khác cho ra một chứng minh của $\mathrm{TI}(\omega, A)$. Lý thuyết $\mathsf{PRA}$ chứng minh rằng các giá trị của những hàm này là các chứng minh, vì ta chỉ điền vào một mẫu hữu hạn.

   Bây giờ cố định $n$ và đi xuống từ $A_{n + 2}$ đến $A_0$. Ta bắt đầu với chứng minh của $\mathrm{TI}(e_0, A_{n + 2})$. Từ một chứng minh của $\mathrm{TI}(e_j, A_{n + 2 - j})$ và bước nhảy, ta được một chứng minh của $\mathrm{TI}(e_{j + 1}, A_{n + 1 - j})$. Ở đây $e_j$ và $e_{j + 1}$ thay cho các số hạng số của chúng, và chứng minh của $\hat{\omega}^{e_j} = e_{j + 1}$ có được từ @thm:hilp-provable-completeness. Sau $n + 2$ lượt, ta có một chứng minh của $\mathrm{TI}(e_{n + 2}, D)$. Đây là một phép đệ quy nguyên thủy, và $\mathsf{PRA}$ kiểm tra nó bằng quy nạp theo $j$, cho một công thức không có lượng từ. Ta thêm chứng minh của $\mathrm{Prog}(D)$ từ @thm:ptot-fast-total và phép tính cho $e_{n + 1} \prec e_{n + 2}$. Ta được một chứng minh của $D(e_{n + 1})$, trong đó $e_{n + 1} = \hat{\omega}^{e_n}$. Với số hạng số của $n$ và @lem:ptot-search, ta được chứng minh $\pi(n)$ của @eq:ptot-proof-writer.

2. Với các số $\vec{z}$ cho trước, đặt $b = f(\vec{z}, 0)$. Nếu $b$ không phải là một mã thì $i = 0$ là một nhân chứng. Cho $b$ là một mã. Mã này ở dưới một $e_j$ nào đó, và $j$ tính được từ $b$. Như trong phần 1, một hàm đệ quy nguyên thủy viết ra một chứng minh trong $\mathsf{PA}$ của quy nạp siêu hạn đến $e_j$, lần này cho công thức của @lem:onot-ti-descent. Bổ đề ấy (chứng minh của nó chỉ cần $f(\vec{z}, 0) \prec e_j$) biến chứng minh vừa viết thành một chứng minh trong $\mathsf{PA}$ của nguyên lý giảm cho $f$ và các số hạng số của $\vec{z}$. Điều được chứng minh nói rằng một phép tìm kiếm cụ thể dừng, nên nguyên lý phản xạ áp dụng được cho nó.

3. Ta dùng đường đi sai trong $\mathsf{PRA}$. Công thức $\mathrm{Run}$ là cố định. Vậy như trong chứng minh của @thm:ptot-classification, có một công thức bị chặn $\theta(e, x, y)$ dùng chung cho mọi chương trình, và $\exists y \, \theta(e, x, y)$ là $\exists s \, \mathrm{Run}^\circ(e, x, s)$, sai khác một phép tương đương trong $\mathsf{PA}$. Cho $p$ là một chứng minh trong $\mathsf{PA}$ rằng $e$ dừng trên $x$. Từ $p, e, x$, một hàm đệ quy nguyên thủy tìm được một tên $h_0$ có $c(h_0) = 0$ và có dãy suy diễn cuối là $\exists y \, \theta(e, x, y)$, như trong @thm:gent-consistency. Đặt $h_{i + 1} = \operatorname{next}(h_i)$ chừng nào đường đi sai còn đi tiếp, và $h_{i + 1} = h_i$ sau khi nó đã kết thúc. Đặt $f(p, e, x, i) = o(h_i)$, và đặt $f = 0$ nếu $p$ không phải là một chứng minh như vậy.

   Theo @thm:gent-names, $\mathsf{PRA}$ thực hiện được chứng minh phần 1 của @lem:ptot-false-path, ngoài khẳng định rằng đường đi hữu hạn. Phép quy nạp là theo $i$, và nó chỉ ra rằng $h_i$ là một tên tốt và số thứ tự giảm chừng nào đường đi còn đi tiếp. Nguyên lý giảm cho $f$ cho ta một $i$ mà tại đó số thứ tự không giảm. Vậy đường đi đã kết thúc với một công thức đúng $\theta(e, x, k)$. Khi đó có một lần chạy của $e$ trên $x$.
:::

Vậy trên $\mathsf{PRA}$, tin các chứng minh của $\mathsf{PA}$ cũng là tin một dãy giảm các mã. Hãy so sánh điều này với Chương 4. Ở đó $\mathsf{PRA}$ với nguyên lý giảm cho một hàm $d$ đã chứng minh $\mathrm{Con}_{\mathsf{PA}}$, và dãy suy diễn cuối ở đó chỉ có một literal sai. Ở đây dãy suy diễn cuối có một công thức với $\exists$, và đường đi qua cái tên có thể tìm ra một trường hợp riêng đúng. Làm thêm một chút với cùng phương pháp ấy, ta được một kết quả mạnh hơn.

Tính toàn phần của $F_{\varepsilon_0}$ có mạnh bằng nguyên lý này không? Có. Chiều thứ nhất là phần 1. Với chiều kia, nói rằng các số thứ tự giảm thì chưa đủ. Ta phải chỉ ra rằng một dãy giảm kết thúc *vì* giá trị $F_{\varepsilon_0}(m)$ tồn tại với một $m$ thích hợp. Chứng minh của @thm:ptot-controlled làm điều này: giá trị của một hàm Hardy trả cho mỗi bước. Nhưng bây giờ phải thực hiện chứng minh ấy trong một lý thuyết yếu.

::: theorem thm:ptot-reflection-equivalent (Phản xạ và tính toàn phần) {lean="none: Mathlib không có lý thuyết PRA"}
Cho $T$ là $\mathsf{PRA}$ với quy nạp cho các công thức $\Sigma_1$. Lý thuyết $T$ chứng minh rằng ba điều sau tương đương:

1. câu $\mathrm{Rfn}_{\mathsf{PA}}$;
2. hàm $F_{\varepsilon_0}$ là toàn phần;
3. nguyên lý giảm cho hàm $f$ trong phần 3 của @prop:ptot-reflection.
:::

Ta không chứng minh rằng điều 2 kéo theo điều 1 trong $T$. Phần còn lại là @prop:ptot-reflection. A. Freund đã viết ra đầy đủ một chứng minh của chiều còn thiếu cho các lý thuyết có quy nạp cho các công thức $\Sigma_n$, với mọi $n \ge 2$ cùng một lúc [@freund2021]. Ông nêu tên những chứng minh có trước cho từng $n$ riêng lẻ, của J. Paris bằng các mô hình và của R. Sommer. Vì mỗi chứng minh trong $\mathsf{PA}$ dùng quy nạp cho các công thức $\Sigma_n$ với một $n$ nào đó, chỉ cần chứng minh được trong $T$ rằng mọi $F_{e_k}$ là toàn phần. Điều này suy ra từ tính toàn phần của $F_{\varepsilon_0}$, nhờ việc so sánh các đường đi trong phần 2 của @exr:ptot-totality-consistency. Như vậy ta được kết quả cho $\mathsf{PA}$. Các bài báo này định nghĩa các hàm tăng nhanh với những khác biệt nhỏ, và chúng làm thay đổi các chỉ số chứ không làm thay đổi định lý. Trong @exr:ptot-totality-consistency, bạn tự chứng minh chiều từ 2 đến 1, với $\mathsf{PA}$ ở chỗ của $T$. @fig:ptot-reflection gom các kết quả lại.

::: figure fig:ptot-reflection {fig=f13-ptot-reflection width=0.95}
Bốn câu mà $\mathsf{PA}$ không chứng minh. Ba khung bên trái tương đương trên lý thuyết $T$ của @thm:ptot-reflection-equivalent. Các khung này chứa nguyên lý phản xạ, nguyên lý giảm cho một dãy mã, và tính toàn phần của hàm có chỉ số epsilon không. Một mũi tên dẫn từ ba khung ấy đến khung bên phải, tính phi mâu thuẫn của $\mathsf{PA}$. Mũi tên ngược lại bị gạch chéo.
:::

Khung về tính phi mâu thuẫn khác với các khung kia. Nó chứa một câu $\Pi_1$: câu này nói rằng một điều gì đó không bao giờ xảy ra. Ba câu kia là các câu $\Pi_2$, và chúng nói rằng một điều gì đó cuối cùng luôn xảy ra. Khi các tiên đề mới là những câu $\Pi_1$ đúng, chúng không cho thêm hàm toàn phần chứng minh được nào (@exr:ptot-pi-one). Muốn có sự tăng trưởng, ta cần một lời hứa rằng các chương trình dừng.

::: check chk:ptot-reflection

1. Vì sao lý thuyết tập hợp chứng minh $\mathrm{Rfn}_{\mathsf{PA}}$?
2. Giả sử $\mathrm{Rfn}_T$ sai. Chỉ ra rằng $T$ chứng minh một câu sai. Lý thuyết $T$ có mâu thuẫn không?
3. Trong chứng minh phần 1 của @prop:ptot-reflection, chứng minh có mã $\pi(3)$ dùng bao nhiêu bước nhảy?
4. Trong phần 3 của @prop:ptot-reflection, vì sao công thức $\theta(e, x, y)$ phải là một công thức chung cho mọi chương trình?
:::
