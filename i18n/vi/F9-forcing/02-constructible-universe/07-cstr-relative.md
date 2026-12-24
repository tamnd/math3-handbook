---
title: "Thêm một tập"
source: content/F9-forcing/02-constructible-universe/07-cstr-relative.md
source_hash: "fc4f873c"
translator: agent
reviewed_by: ""
---

Cho $x$ là một tập các số tự nhiên không thuộc $\mathbf{L}$. Ta muốn có một mô hình trong chứa $x$, và muốn nó nhỏ nhất có thể. Vậy ta thực hiện lại phép dựng $\mathbf{L}$ và để $x$ tham gia vào đó. Có hai cách làm. Trong cách thứ nhất, $x$ là một câu hỏi mà mỗi công thức có thể đặt ra: “số $n$ có thuộc $x$ không?” Trong cách thứ hai, $x$ là một đối tượng có mặt ngay từ đầu. Với một tập số, cả hai cách cho cùng một lớp. Với các tập khác, hai lớp có thể khác nhau.

Với các tập $A$ và $X$, đặt $\operatorname{Def}_A(X)$ là tập các tập con của $X$ định nghĩa được với tham số trên cấu trúc $(X, \in, A \cap X)$. Các công thức có thêm một ký hiệu quan hệ, và ký hiệu này đúng với $b \in X$ nếu $b \in A$. Với $A = \emptyset$, ta lại được $\operatorname{Def}(X)$.

::: definition def:cstr-relative (Tính xây dựng được tương đối)
Cho $A$ là một tập. Các lớp $\mathbf{L}[A]$ và $\mathbf{L}(A)$ của **tính xây dựng được tương đối** là các hợp của những tầng sau, với phép lấy hợp tại các số thứ tự giới hạn $\lambda$:
$$ \begin{aligned} L_0[A] &= \emptyset, & L_{\alpha + 1}[A] &= \operatorname{Def}_A(L_\alpha[A]), & L_\lambda[A] &= \bigcup_{\alpha < \lambda} L_\alpha[A] ; \\ L_0(A) &= \{A\} \cup \operatorname{TC}(A), & L_{\alpha + 1}(A) &= \operatorname{Def}(L_\alpha(A)), & L_\lambda(A) &= \bigcup_{\alpha < \lambda} L_\alpha(A) . \end{aligned} $$
:::

Ngoặc vuông nghĩa là $A$ là một câu hỏi, và ngoặc tròn nghĩa là $A$ là một phần tử. Tầng bắt đầu $L_0(A)$ là tập bắc cầu nhỏ nhất chứa $A$ như một phần tử. Nếu $A \in \mathbf{L}$ thì không có gì mới xuất hiện, và cả hai lớp đều là $\mathbf{L}$.

::: theorem thm:cstr-l-of-a (Hai lớp này nhỏ nhất trong số những lớp nào)
Cho $A$ là một tập. Lý thuyết ZF chứng minh các điều sau, dưới dạng một sơ đồ.

1. Lớp $\mathbf{L}[A]$ là một mô hình trong, $A \cap \mathbf{L}[A] \in \mathbf{L}[A]$, và tiên đề chọn đúng trong $\mathbf{L}[A]$. Nếu $N$ là một mô hình trong với $A \cap N \in N$ thì $\mathbf{L}[A] \subseteq N$.
2. Lớp $\mathbf{L}(A)$ là một mô hình trong và $A \in \mathbf{L}(A)$. Nếu $N$ là một mô hình trong với $A \in N$ thì $\mathbf{L}(A) \subseteq N$.
:::

::: proof
*Cả hai lớp là mô hình trong.* Các tầng bắc cầu và lớn dần, như trong @prop:cstr-levels. Với $L_\alpha[A]$, cùng chứng minh đó còn cho $L_\alpha[A] \cap \mathbf{Ord} = \alpha$, và $|L_\alpha[A]| = |\alpha|$ với $\alpha$ vô hạn. Trong $L_\alpha(A)$, các số thứ tự tạo thành một số thứ tự $o_\alpha$, vì tầng này bắc cầu. Số thứ tự này định nghĩa được trên $L_\alpha(A)$, nên $o_\alpha \in L_{\alpha + 1}(A)$, và $o_{\alpha + 1} > o_\alpha$. Vậy $\mathbf{L}(A)$ chứa mọi số thứ tự. Các chứng minh của @lem:cstr-reflection với $\theta = \mathbf{Ord}$ và của @thm:cstr-zf chỉ dùng bốn điều. Một tầng là một tập bắc cầu, các tầng lớn dần, các tầng giới hạn là các hợp, và một tầng mới chứa các tập con định nghĩa được của tầng trước. Vậy các chứng minh này cho các tiên đề của ZF trong cả hai lớp.

*Tập $B = A \cap \mathbf{L}[A]$ thuộc $\mathbf{L}[A]$.* Lớp $B$ là một tập con của tập $A$. Theo tiên đề thay thế có $\alpha$ với $B \subseteq L_\alpha[A]$. Khi đó $B = \{x \in L_\alpha[A] : x \in A\}$, và tập này thuộc $\operatorname{Def}_A(L_\alpha[A])$.

*Ta có $\mathbf{L}[A] \subseteq N$ nếu $C = A \cap N \in N$.* Với một tham số $C \in N$, hàm $\alpha \mapsto L_\alpha[C]$ tuyệt đối đối với $N$. Chứng minh giống chứng minh của @prop:cstr-l-absolute, chỉ thêm một công thức nguyên tử trong quan hệ thỏa mãn. Vậy $L_\alpha[C] \in N$ với mỗi $\alpha$. Bây giờ ta có $L_\alpha[A] = L_\alpha[C]$ bằng quy nạp theo $\alpha$: nếu $X = L_\alpha[A] = L_\alpha[C]$ thì $X \subseteq N$, nên $A \cap X = C \cap X$, và hai tầng tiếp theo bằng nhau. Vậy $\mathbf{L}[A] \subseteq N$.

*Tiên đề chọn trong $\mathbf{L}[A]$.* Ta dùng bước vừa rồi với $N = \mathbf{L}[A]$ và $C = B$. Bước này chỉ ra rằng $\mathbf{L}[A] = \mathbf{L}[B]$, và rằng câu “mỗi tập thuộc một $L_\alpha[B]$ nào đó” đúng trong $\mathbf{L}[A]$. Bây giờ, trong $\mathbf{L}[A]$, ta có thể lập luận như trong phần 2 của @cor:cstr-v-equals-l. Mỗi tập là một tập con của một $L_\alpha[B]$ nào đó với $\alpha$ vô hạn, và tập $L_\alpha[B]$ này có một song ánh lên một số thứ tự. Vậy mỗi tập có một thứ tự tốt.

*Ta có $\mathbf{L}(A) \subseteq N$ nếu $A \in N$.* Tập $L_0(A)$ thuộc $N$ theo phần 1 của @prop:absm-recursive-notions. Phép đệ quy bắt đầu từ tập này tuyệt đối đối với $N$. Vậy mọi tầng thuộc $N$, và $N$ bắc cầu.
:::

Lớp $\mathbf{L}[A]$ không nhất thiết chứa $A$. Nó chỉ chứa phần $A \cap \mathbf{L}[A]$, và đó là tất cả những gì mà các công thức của nó có thể hỏi đến. Với một tập $x \subseteq \omega$, điều này không tạo ra khác biệt: $\omega \subseteq \mathbf{L}[x]$, nên $x \cap \mathbf{L}[x] = x$.

::: example ex:cstr-real (Thêm một số thực)
Cho $x \subseteq \omega$ với $x \notin \mathbf{L}$. Các tầng đầu tiên của $\mathbf{L}[x]$ là $L_n[x] = V_n$ với $n \le \omega$. Tập $x$ thuộc $L_{\omega + 1}[x]$, theo công thức “$b \in x$”. Vậy tầng $\omega + 1$ của $\mathbf{L}[x]$ có một tập không thuộc $\mathbf{L}$. Lớp $\mathbf{L}[x]$ là một mô hình của ZFC, và theo định lý, đó là mô hình trong nhỏ nhất chứa $x$.

Nếu ta thêm một tập vô hạn $x$ các số chẵn, và xét tập $y = \{n : 2n \in x\}$, thì $\mathbf{L}[x] = \mathbf{L}[y]$. Mỗi tập trong hai tập này thuộc mô hình của tập kia, vì có thể tính nó từ tập kia.
:::

## Nơi có thể mất tiên đề chọn

Vì sao chứng minh của tiên đề chọn không dùng được cho $\mathbf{L}(A)$? Trong $\mathbf{L}[A]$, mỗi tầng có một danh sách có kiểu thứ tự là một số thứ tự, và từ đó ta được danh sách tiếp theo. Trong $\mathbf{L}(A)$, ta bắt đầu với tập $\{A\} \cup \operatorname{TC}(A)$, và không ai cho ta một danh sách của tập này. Nếu nó có một thứ tự tốt trong $\mathbf{L}(A)$ thì ta được các danh sách cho mọi tầng, và tiên đề chọn đúng trong $\mathbf{L}(A)$. Nếu nó không có thứ tự tốt nào như vậy thì tiên đề chọn sai.

Trường hợp quan trọng nhất là $A = \mathbb{R}$. Trong ngữ cảnh này, ta lấy $\mathbb{R} = \mathcal{P}(\omega)$. Vậy $\mathbf{L}(\mathbb{R})$ là mô hình trong nhỏ nhất chứa mọi số thực. Tiên đề chọn đúng trong $\mathbf{L}(\mathbb{R})$ khi và chỉ khi $\mathbb{R}$ có một thứ tự tốt trong $\mathbf{L}(\mathbb{R})$. Nếu $\mathbf{V} = \mathbf{L}$ thì điều này xảy ra, và khi đó $\mathbf{L}(\mathbb{R}) = \mathbf{L}$. Nói chung điều này có thể sai, và [@jech2003] trình bày các mô hình như vậy. Một nguyên lý yếu hơn vẫn được bảo đảm: nếu tiên đề chọn phụ thuộc đúng trong $\mathbf{V}$ thì nó đúng trong $\mathbf{L}(\mathbb{R})$ (@exr:cstr-dc). Vì lý do này, $\mathbf{L}(\mathbb{R})$ là một nơi tốt để làm giải tích với một lý thuyết thuận tiện về các tập số thực. Chương 11 tìm ở đó một thế giới mà trong đó, với mỗi trò chơi vô hạn trên các số tự nhiên, một trong hai người chơi có một chiến lược thắng.

::: check chk:cstr-relative
1. Lớp $\mathbf{L}[\omega]$ là gì? Lớp $\mathbf{L}(\{\omega, 5\})$ là gì?
2. Cho $x, y \subseteq \omega$ và $y \in \mathbf{L}[x]$. Chỉ ra rằng $\mathbf{L}[y] \subseteq \mathbf{L}[x]$.
3. Tìm một tập $z \subseteq \omega$ sao cho $\mathbf{L}[z]$ chứa hai tập cho trước $x, y \subseteq \omega$.
4. Những mô hình trong nào chứa mọi tập con của $\omega$? Nêu mô hình nhỏ nhất.
:::
