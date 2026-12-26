---
title: "L trở nên nhỏ đến mức nào"
source: content/F9-forcing/10-measurable-cardinals/07-msbl-reals-of-l.md
source_hash: "ecbfd5ef"
translator: agent
reviewed_by: ""
---

Định lý Scott nói rằng $\mathbf{L}$ không phải là tất cả nếu có một bản số đo được. Định lý không nói tập đầu tiên bị thiếu nằm ở đâu. Tập đó có thể có hạng lớn. Trong mục này, ta tìm thấy nó ở ngay dưới đáy: hầu hết các số thực đều bị thiếu. Như trước, một *số thực* là một tập con của $\omega$, hoặc hàm đặc trưng của tập con đó trong $2^\omega$.

## Các mô hình con lớn có những phần nhỏ

Phương pháp này đến từ lý thuyết mô hình. Lấy một cấu trúc có lực lượng $\kappa$ với một phần nhỏ $P$. Theo định lý Löwenheim-Skolem đi xuống, ta tìm được các cấu trúc con sơ cấp nhỏ. Ở đây ta muốn một cấu trúc con *lớn*, có $\kappa$ phần tử, mà vẫn chỉ chứa ít phần tử của $P$. Với một bản số đo được, định lý phân hoạch của Mục 10.3 cho ta cấu trúc con đó.

::: lemma lem:msbl-rowbottom-model (Một mô hình con lớn có một phần đếm được)
Cho $\kappa$ là một bản số đo được. Cho $\mathfrak{A}$ là một cấu trúc cho một ngôn ngữ đếm được, có miền $A$ với lực lượng $\kappa$, và cho $P \subseteq A$ với $|P| < \kappa$. Khi đó có một cấu trúc con sơ cấp $\mathfrak{B} \preccurlyeq \mathfrak{A}$ có miền $B$ với lực lượng $\kappa$ sao cho $B \cap P$ đếm được.
:::

::: proof
Đây là chứng minh khó nhất của mục này. Khi đọc lần đầu, bạn có thể bỏ qua nó.

*Các hàm Skolem.* Với mỗi công thức $\varphi(y, x_1, \dots, x_n)$ của ngôn ngữ, chọn một hàm $h_\varphi : A^n \to A$ sao cho $h_\varphi(\bar{a})$ là một $b$ nào đó với $\mathfrak{A} \models \varphi[b, \bar{a}]$ nếu có một $b$ như vậy. Một công thức không có biến $x_i$ nào thì được thêm một biến không xuất hiện trong nó, nên $n \ge 1$. Cho $T$ là tập nhỏ nhất các hàm $t : A^n \to A$ với $n \ge 1$ sao cho $T$ chứa các phép chiếu $t(a_1, \dots, a_n) = a_i$ và mọi $h_\varphi$, và $T$ đóng với phép hợp thành. Tập $T$ đếm được. Nếu $X \subseteq A$ khác rỗng, thì tập mọi giá trị $t(\bar{a})$ với $t \in T$ và $\bar{a}$ lấy từ $X$ là miền của một cấu trúc con sơ cấp, theo tiêu chuẩn Tarski-Vaught (@thm:lsk-tarski-vaught).

*Các màu.* Cố định một song ánh $e : \kappa \to A$ và một siêu lọc chuẩn tắc $U$ trên $\kappa$. Với mỗi $t \in T$ có $n$ biến, ta tô màu các tập trong $[\kappa]^n$. Với $\xi_1 < \dots < \xi_n$, đặt
$$ F_t(\{\xi_1, \dots, \xi_n\}) = \begin{cases} t(e(\xi_1), \dots, e(\xi_n)) & \text{nếu phần tử này thuộc } P, \\ * & \text{nếu không,} \end{cases} $$ {#eq:msbl-term-color}
trong đó $*$ là một màu nữa. Số màu không vượt quá $|P| + 1 < \kappa$. Theo @thm:msbl-rowbottom, có một tập $H_t \in U$ thuần nhất đối với $F_t$. Đặt $H = \bigcap_{t \in T} H_t$. Vì $T$ đếm được, $H \in U$, và do đó $|H| = \kappa$.

*Mô hình con.* Cho $B$ là tập mọi giá trị $t(e(\xi_1), \dots, e(\xi_n))$ với $t \in T$ và $\xi_1, \dots, \xi_n \in H$. Khi đó $B$ là miền của một cấu trúc con sơ cấp $\mathfrak{B}$, và $e(\xi) \in B$ với mỗi $\xi \in H$. Vậy $|B| = \kappa$.

*Phần đếm được.* Cho $b \in B \cap P$, tức là $b = t(e(\xi_1), \dots, e(\xi_n))$. Các số thứ tự $\xi_1, \dots, \xi_n$ có thể đứng theo thứ tự bất kỳ, và một số trong chúng có thể bằng nhau. Viết các số khác nhau trong chúng theo thứ tự tăng dần là $\eta_1 < \dots < \eta_m$. Khi đó $b = t'(e(\eta_1), \dots, e(\eta_m))$, trong đó $t'$ là $t$ sau khi thay một số phép chiếu vào. Hàm $t'$ này thuộc $T$. Vậy $b = F_{t'}(\{\eta_1, \dots, \eta_m\})$, và đây là màu mà $F_{t'}$ nhận trên cả $[H]^m$. Do đó $b$ được xác định bởi $t'$, và $B \cap P$ có không quá $|T| = \aleph_0$ phần tử.
:::

## Các số thực của L

Bây giờ ta áp dụng bổ đề cho cấu trúc $(L_\kappa, \in)$ và cho phần $P = \mathcal{P}(\omega) \cap \mathbf{L}$. Bổ đề cô đặc làm phần việc còn lại. Bổ đề này ép mô hình con lại mà không dời các số thực.

::: theorem thm:msbl-reals-of-l (Chỉ có đếm được số thực xây dựng được)
Nếu có một bản số đo được, thì tập các số thực thuộc $\mathbf{L}$ đếm được.
:::

::: proof
Cho $\kappa$ là một bản số đo được và $P = \mathcal{P}(\omega) \cap \mathbf{L}$. Theo @lem:gchl-subsets, áp dụng trong $\mathbf{L}$, mỗi phần tử của $P$ thuộc $L_\delta$ với $\delta = \omega_1^{\mathbf{L}} \le \omega_1 < \kappa$. Vậy $P \subseteq L_\kappa$. Ta có $|L_\kappa| = \kappa$ và $|P| \le 2^{\aleph_0} < \kappa$, vì $\kappa$ là giới hạn mạnh. Theo @lem:msbl-rowbottom-model, có một $X$ với $(X, \in) \preccurlyeq (L_\kappa, \in)$ sao cho $|X| = \kappa$ và $X \cap P$ đếm được.

Theo phần 2 của @prop:cstr-l-kappa, câu $\sigma$ của bổ đề cô đặc đúng trong $L_\kappa$. Vậy theo @thm:gchl-condensation, phép co $\pi$ của $X$ là một đẳng cấu từ $X$ đến một $L_\beta$ nào đó, với $\beta \le \kappa$. Vì $|L_\beta| = |X| = \kappa$, ta có $\beta = \kappa$. Vậy $\pi$ là một đẳng cấu từ $(X, \in)$ lên toàn bộ $(L_\kappa, \in)$.

Các số $0, 1, 2, \dots$ và tập $\omega$ định nghĩa được trong $L_\kappa$. Vậy chúng thuộc $X$, và $\omega \cup \{\omega\}$ là một tập con bắc cầu của $X$. Theo phần 2 của bổ đề cô đặc, $\pi$ giữ nguyên mỗi phần tử của tập con này.

Bây giờ cho $x \in P$. Khi đó $x \in L_\kappa$, nên $x = \pi(y)$ với một $y \in X$ nào đó. Vì $x \subseteq \omega = \pi(\omega)$ và $\pi$ là một đẳng cấu, câu “$y \subseteq \omega$” đúng trong $X$, và do đó đúng trong $L_\kappa$. Vậy $y \subseteq \omega \subseteq X$, và $x = \pi(y) = \{\pi(n) : n \in y\} = y$. Do đó $x \in X \cap P$. Vậy $P \subseteq X \cap P$, và do đó $P$ đếm được.
:::

@fig:msbl-small-l cho thấy tình huống này. Bên trong $\mathbf{L}$, tập $P$ là cả đường thẳng thực, và ở đó nó không đếm được. Trong $\mathbf{V}$, đó là một tập điểm đếm được. Nói riêng, tập này có độ đo Lebesgue bằng $0$, và có một số thực không thuộc $\mathbf{L}$.

::: figure fig:msbl-small-l {fig=f9-msbl-small-l width=0.85}
Tập các số thực của $\mathbf{L}$ là một tập điểm đếm được trên đường thẳng thực của $\mathbf{V}$. Bên phải là các độ cao: $\omega_1^{\mathbf{L}}$ là một số thứ tự đếm được, và $\omega_1$ thật là một bản số không đạt tới được của $\mathbf{L}$.
:::

Cùng chứng minh đó cho nhiều hơn, và hóa ra các tên $\omega_1^{\mathbf{L}}, \omega_2^{\mathbf{L}}, \dots$ là tên của các số thứ tự đếm được.

::: corollary cor:msbl-omega-one ($\omega_1$ không đạt tới được trong L)
Giả sử có một bản số đo được. Khi đó $\mathcal{P}(\alpha) \cap \mathbf{L}$ đếm được với mỗi số thứ tự đếm được $\alpha$, và câu “$\omega_1^{\mathbf{V}}$ là một bản số không đạt tới được” đúng trong $\mathbf{L}$.
:::

::: proof
Với $\alpha$ hữu hạn, tập $\mathcal{P}(\alpha)$ hữu hạn. Cho $\omega \le \alpha < \omega_1$. Ta lặp lại chứng minh trước với $P = \mathcal{P}(\alpha) \cap \mathbf{L}$, và thêm vào ngôn ngữ một hằng cho mỗi $\xi \le \alpha$. Ngôn ngữ này vẫn đếm được. Số thứ tự $\omega_1$ là một bản số trong $\mathbf{L}$, và $\alpha \subseteq \omega_1$. Vậy theo @lem:gchl-subsets trong $\mathbf{L}$, ta được $P \subseteq L_{\omega_2} \subseteq L_\kappa$. Ta có $|P| \le 2^{\aleph_0} < \kappa$. Tập $X$ của bổ đề có $\alpha + 1$ là tập con, nhờ các hằng. Vậy $\pi$ giữ nguyên mỗi phần tử của $\alpha \cup \{\alpha\}$, và như trước, mỗi $x \in P$ đều thuộc $X$. Vậy $P$ đếm được.

Đặt $\theta = \omega_1^{\mathbf{V}}$. Đây là một bản số chính quy không đếm được trong $\mathbf{V}$, và do đó cũng như vậy trong $\mathbf{L}$. Cho $\mu < \theta$ là một bản số của $\mathbf{L}$. Trong $\mathbf{L}$ có một song ánh từ $\mathcal{P}(\mu) \cap \mathbf{L}$ đến số thứ tự $(2^\mu)^{\mathbf{L}}$. Theo phần đầu, số thứ tự này đếm được trong $\mathbf{V}$, nên $(2^\mu)^{\mathbf{L}} < \theta$. Vậy $\theta$ là giới hạn mạnh trong $\mathbf{L}$.
:::

Hãy so sánh điều này với Chương 6. Bằng forcing, ta có thể thêm các số thực vào $\mathbf{L}$, nhưng $\omega_1^{\mathbf{L}}$ vẫn là một bản số nếu ta dùng poset của Cohen. Một bản số đo được, nằm xa phía trên continuum, làm cho $\omega_1^{\mathbf{L}}$ đếm được. Một phát biểu về một tập nằm xa phía trên các số thực quyết định một điều về các số thực.

## Không thăng

Có một dạng mạnh hơn của các kết quả này, và dạng đó chỉ cần một tập số tự nhiên. Ta phát biểu mà không chứng minh; lý thuyết đầy đủ nằm trong F16. Cho $\lambda$ là một số thứ tự giới hạn. Một tập $I \subseteq \lambda$ là một tập *các phần tử không phân biệt được* đối với $L_\lambda$ nếu với mỗi công thức $\varphi(x_1, \dots, x_n)$ và mọi $\xi_1 < \dots < \xi_n$ và $\eta_1 < \dots < \eta_n$ trong $I$,
$$ (L_\lambda, \in) \models \varphi[\xi_1, \dots, \xi_n] \iff (L_\lambda, \in) \models \varphi[\eta_1, \dots, \eta_n] . $$ {#eq:msbl-indiscernible}

::: definition def:msbl-zero-sharp (Không thăng)
Ta nói rằng $0^\#$ *tồn tại* nếu có một số thứ tự giới hạn $\lambda$ sao cho $L_\lambda$ có một tập không đếm được các phần tử không phân biệt được. Trong trường hợp này, **không thăng** (zero sharp) là tập $0^\#$ gồm số của các công thức $\varphi(x_1, \dots, x_n)$, với mọi $n$, đúng trong $(L_{\omega_\omega}, \in)$ khi $x_1 = \omega_1, \dots, x_n = \omega_n$.
:::

Ở đây mỗi công thức có một số theo một phép mã hóa cố định, nên $0^\#$ là một số thực. Một bản số đo được $\kappa$ cho ngay các phần tử không phân biệt được như vậy. Tô mỗi tập hữu hạn $\{\xi_1 < \dots < \xi_n\} \subseteq \kappa$ bằng màu là tập các công thức đúng trong $L_\kappa$ với $\xi_1, \dots, \xi_n$. Số màu không vượt quá $2^{\aleph_0} < \kappa$. Theo phần 2 của @thm:msbl-rowbottom, có một tập thuần nhất $H$ có lực lượng $\kappa$, và $H$ là một tập các phần tử không phân biệt được.

::: theorem thm:msbl-silver (Silver)
Giả sử $0^\#$ tồn tại. Khi đó có một lớp $I$ gồm các số thứ tự, đóng và không bị chặn, với các tính chất sau. Lớp $I$ chứa mỗi bản số không đếm được của $\mathbf{V}$, và với mỗi bản số không đếm được $\kappa$, tập $I \cap \kappa$ là một tập các phần tử không phân biệt được đối với $L_\kappa$. Với mọi bản số không đếm được $\kappa < \lambda$, ta có $(L_\kappa, \in) \preccurlyeq (L_\lambda, \in)$, đồng thời cả $\kappa$ lẫn $\lambda$ đều không đạt tới được trong $\mathbf{L}$.
:::

Jack Silver chứng minh điều này trong luận án của ông [@silver1971]. Các cuốn sách [@jech2003, Chapter 18] và [@kanamori2003, Section 9] có chứng minh, và có cả chiều ngược lại. Vậy nếu $0^\#$ tồn tại, thì $\mathbf{L}$ không thể phân biệt các bản số $\aleph_1, \aleph_2, \dots$ của $\mathbf{V}$ với nhau. Số thực $0^\#$ không thuộc $\mathbf{L}$. Nếu $0^\#$ không tồn tại, thì một định lý của Ronald Jensen nói rằng $\mathbf{L}$ gần với $\mathbf{V}$ theo một nghĩa chính xác [@jech2003, Chapter 18]. Không chứng minh nào trong cuốn sách này dùng định lý đó.

::: check chk:msbl-reals-of-l
1. Trong chứng minh của @thm:msbl-reals-of-l, vì sao định lý Löwenheim-Skolem đi xuống thông thường không giúp được? Định lý này cho một $X$ sao cho $X \cap P$ đếm được.
2. Cho $\mathfrak{A} = (L_\kappa, \in)$, và cho $P$ là tập mọi số thứ tự nhỏ hơn $\kappa$. Có một $\mathfrak{B}$ như trong bổ đề cho $P$ này không? Chứng minh không còn đúng ở chỗ nào?
3. Nếu $0^\#$ tồn tại, thì bản số $\aleph_\omega^{\mathbf{V}}$ có chính quy trong $\mathbf{L}$ không? Làm sao có thể như vậy, khi nó là bản số kỳ dị trong $\mathbf{V}$?
:::
