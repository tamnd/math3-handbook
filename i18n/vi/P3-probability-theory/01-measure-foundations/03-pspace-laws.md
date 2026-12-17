---
title: Phần tử ngẫu nhiên và phân phối của chúng
source: content/P3-probability-theory/01-measure-foundations/03-pspace-laws.md
source_hash: "1cfc90b1"
translator: agent
reviewed_by: ""
---

Trong @sec:pspace-three-models, cả dãy các lần tung là một đối tượng duy nhất, một điểm của $\{0, 1\}^{\mathbb{N}}$. Cuốn sách cần những đối tượng khác thuộc loại này. Lấy một bước ngẫu nhiên đơn giản $S_0 = 0$, $S_k = \xi'_1 + \cdots + \xi'_k$ với các bước nhảy $\xi'_i = 2 \xi_i - 1 = \pm 1$, và nối các điểm $(k/n, S_k/\sqrt{n})$ với $k = 0, \ldots, n$ bằng các đoạn thẳng. Kết quả là một hàm liên tục ngẫu nhiên trên $[0, 1]$. Chương 13 hỏi phân phối của hàm này khi $n \to \infty$, và câu trả lời là chuyển động Brown. Một câu hỏi như “xác suất để đường đi luôn nằm dưới mức $1$ là bao nhiêu?” là một câu hỏi về một đối tượng ngẫu nhiên duy nhất nhận giá trị trong không gian $C[0, 1]$ các hàm liên tục. Mục này đặt tên và gán phân phối cho những đối tượng như vậy.

## Phần tử ngẫu nhiên

::: definition def:pspace-random-element (Phần tử ngẫu nhiên)
Cho $(\Omega, \mathcal{F}, \mathbb{P})$ là một không gian xác suất và $(E, \mathcal{E})$ là một không gian đo được. Một **phần tử ngẫu nhiên** của $E$ là một ánh xạ $X \colon \Omega \to E$ sao cho $X^{-1}(B) \in \mathcal{F}$ với mọi $B \in \mathcal{E}$.
:::

Một biến ngẫu nhiên là một phần tử ngẫu nhiên của $\mathbb{R}$ với các tập Borel của nó (P1, @def:random-variable). Một vectơ ngẫu nhiên là một phần tử ngẫu nhiên của $\mathbb{R}^n$ với các tập Borel của nó. Một dãy ngẫu nhiên là một phần tử ngẫu nhiên của $\mathbb{R}^{\mathbb{N}}$ với σ-đại số tích, tức là σ-đại số sinh bởi các tập $\{ x : x_k \in B \}$ với $k \ge 1$ và $B$ là tập Borel. Một hàm ngẫu nhiên là một phần tử ngẫu nhiên của $C[0, 1]$, với các tập Borel của [[uniform-norm|chuẩn đều]] $\| x \|_\infty = \sup_t |x(t)|$. Định nghĩa đòi hỏi một điều kiện trên mọi tập của $\mathcal{E}$, nhưng chỉ cần kiểm tra điều kiện đó trên một họ sinh.

::: proposition prop:pspace-measurable-generator (Kiểm tra tính đo được trên một họ sinh)
Cho $\mathcal{E} = \sigma(\mathcal{C})$ với một họ $\mathcal{C}$ các tập con của $E$. Một ánh xạ $X \colon \Omega \to E$ là một phần tử ngẫu nhiên của $E$ khi và chỉ khi $X^{-1}(C) \in \mathcal{F}$ với mọi $C \in \mathcal{C}$.
:::

::: proof
Một chiều là hiển nhiên. Với chiều kia, đặt $\mathcal{G} = \{ B \subseteq E : X^{-1}(B) \in \mathcal{F} \}$. Nghịch ảnh bảo toàn phần bù và hợp đếm được, $X^{-1}(B^c) = X^{-1}(B)^c$ và $X^{-1}(\bigcup B_k) = \bigcup X^{-1}(B_k)$. Vậy $\mathcal{G}$ là một σ-đại số. Theo giả thiết, nó chứa $\mathcal{C}$, nên nó chứa $\sigma(\mathcal{C}) = \mathcal{E}$.
:::

Lập luận của chứng minh là “nguyên lý tập tốt”: gom các tập có tính chất cần xét, chứng tỏ rằng chúng tạo thành một σ-đại số, và chứng tỏ rằng một họ sinh có tính chất đó. P1, @prop:rv-halflines là trường hợp của các nửa đường thẳng. Mệnh đề này có ba ứng dụng sẽ còn gặp lại nhiều lần.

::: example ex:pspace-coordinates (Dãy và vectơ qua các tọa độ)
Một ánh xạ $X = (X_1, X_2, \ldots)$ từ $\Omega$ vào $\mathbb{R}^{\mathbb{N}}$ là một dãy ngẫu nhiên khi và chỉ khi mỗi $X_k$ là một biến ngẫu nhiên. Các tập $\{ x : x_k \in B \}$ sinh ra σ-đại số tích, và nghịch ảnh của một tập như vậy là $\{ X_k \in B \}$. Tương tự, $X = (X_1, \ldots, X_n)$ là một vectơ ngẫu nhiên khi và chỉ khi mỗi $X_k$ là một biến ngẫu nhiên, vì các tập Borel của $\mathbb{R}^n$ được sinh bởi các tích $B_1 \times \cdots \times B_n$ (N6, Mục 7.1). Trong @sec:pspace-three-models, ánh xạ chữ số $D$ là một phần tử ngẫu nhiên của $\{0, 1\}^{\mathbb{N}}$ vì mỗi chữ số $d_k$ là một biến ngẫu nhiên.
:::

::: example ex:pspace-random-function (Hàm ngẫu nhiên qua các giá trị của nó)
Cho $X \colon \Omega \to C[0, 1]$, và viết $X_t(\omega) = X(\omega)(t)$ cho giá trị tại thời điểm $t$. Khi đó $X$ là một hàm ngẫu nhiên khi và chỉ khi mỗi $X_t$ là một biến ngẫu nhiên.

Nếu $X$ là một hàm ngẫu nhiên thì $X_t$ là hợp của $X$ với ánh xạ $x \mapsto x(t)$, ánh xạ này liên tục trên $C[0, 1]$, nên là ánh xạ Borel. Ngược lại, giả sử mỗi $X_t$ là một biến ngẫu nhiên. Một hình cầu đóng của $C[0, 1]$ là
$$ \{ x : \| x - y \|_\infty \le r \} = \bigcap_{t \in \mathbb{Q} \cap [0, 1]} \{ x : |x(t) - y(t)| \le r \} , $$
vì một hàm liên tục được xác định bởi các giá trị của nó tại các điểm hữu tỉ. Vậy nghịch ảnh của hình cầu là một giao đếm được các biến cố $\{ |X_t - y(t)| \le r \}$, nên nó là một biến cố. Một hình cầu mở là hợp của các hình cầu đóng cùng tâm với các bán kính $r - \frac1k$. Không gian $C[0, 1]$ là [[separable-space|khả li]], vì các đường gấp khúc có đỉnh hữu tỉ trù mật trong nó. Vậy mỗi tập mở là một hợp đếm được các hình cầu mở, và các hình cầu mở sinh ra các tập Borel. @prop:pspace-measurable-generator hoàn tất chứng minh.

Vậy đường đi của bước ngẫu nhiên trong đoạn mở đầu là một hàm ngẫu nhiên. Giá trị của nó tại thời điểm $t$ là một hàm tuyến tính của hai trong các $S_k$, nên là một biến ngẫu nhiên. Cùng lập luận đó áp dụng được cho mọi quá trình có đường đi liên tục trong Chương 13.
:::

::: example ex:pspace-limits (Giới hạn của các biến ngẫu nhiên)
Cho $X_1, X_2, \ldots$ là các biến ngẫu nhiên. Khi đó $\sup_n X_n$, $\inf_n X_n$, $\limsup_n X_n$ và $\liminf_n X_n$ là các phần tử ngẫu nhiên của $[-\infty, \infty]$, và tập mà tại đó $X_n$ hội tụ là một biến cố.

Với cận trên đúng, $\{ \sup_n X_n \le x \} = \bigcap_n \{ X_n \le x \}$ là một biến cố với mỗi $x$, và các nửa đường thẳng $[-\infty, x]$ sinh ra các tập Borel của $[-\infty, \infty]$. Cận dưới đúng là $-\sup_n (-X_n)$, và $\limsup_n X_n = \inf_m \sup_{n \ge m} X_n$. Dãy hội tụ trong $\mathbb{R}$ đúng tại những chỗ mà $\liminf_n X_n = \limsup_n X_n$ và cả hai đều hữu hạn, và tập này là nghịch ảnh của đường chéo qua một vectơ ngẫu nhiên của $[-\infty, \infty]^2$. Chương 4 dùng ví dụ này cho biến cố $\{ S_n / n \to \mu \}$ của luật mạnh số lớn.
:::

## Phân phối của một phần tử ngẫu nhiên

::: definition def:pspace-law (Phân phối)
*Phân phối* của một phần tử ngẫu nhiên $X$ của $(E, \mathcal{E})$ là xác suất $\mu_X$ trên $\mathcal{E}$ cho bởi
$$ \mu_X(B) = \mathbb{P}(X \in B) = \mathbb{P}\big( X^{-1}(B) \big) , \qquad B \in \mathcal{E} . $$ {#eq:pspace-law}
Hai phần tử ngẫu nhiên $X$ và $Y$ của $E$, có thể trên những không gian xác suất khác nhau, *bằng nhau theo phân phối* nếu $\mu_X = \mu_Y$, và khi đó ta viết $X \stackrel{d}{=} Y$.
:::

Theo ngôn ngữ của N6, phân phối là độ đo ảnh $\mathbb{P} \circ X^{-1}$ (@prop:mfn-image-measure). Việc $\mu_X$ là một xác suất được suy ra như trong chứng minh của @prop:pspace-three-models: nghịch ảnh bảo toàn hợp rời nhau. Với một biến ngẫu nhiên, phân phối chính là phân phối của P1, @def:distribution, và theo @thm:pspace-law-unique nó được xác định bởi hàm phân phối. Với một vectơ ngẫu nhiên, đó là phân phối đồng thời, được xác định bởi hàm phân phối đồng thời.

Phân phối của một dãy ngẫu nhiên được xác định bởi phân phối của $n$ số hạng đầu tiên của nó với mọi $n$. Các tập $\{ x : x_1 \in B_1, \ldots, x_n \in B_n \}$ tạo thành một π-hệ sinh ra σ-đại số tích, và xác suất của chúng được cho bởi các phân phối đồng thời của $(X_1, \ldots, X_n)$. Theo @thm:pspace-law-unique, hai dãy ngẫu nhiên có cùng phân phối khi và chỉ khi chúng có cùng các phân phối hữu hạn chiều. Tương tự, nhờ @ex:pspace-random-function và một π-hệ gồm các tập $\{ x : x(t_1) \in B_1, \ldots, x(t_n) \in B_n \}$, phân phối của một hàm ngẫu nhiên được xác định bởi các phân phối đồng thời của các giá trị của nó tại hữu hạn thời điểm. @exr:pspace-cylinder-sigma yêu cầu bạn làm chi tiết điều này trong $\{0, 1\}^{\mathbb{N}}$. Các phân phối hữu hạn chiều này là dữ liệu của một quá trình, và định lý mở rộng Kolmogorov, được phát biểu trong Chương 3 và chứng minh trong P4, dựng một dãy ngẫu nhiên từ các phân phối hữu hạn chiều tương thích.

::: example ex:pspace-law-first-head (Phân phối của vị trí mặt ngửa đầu tiên)
Trong mỗi mô hình của @sec:pspace-three-models, gọi $T$ là vị trí của mặt ngửa đầu tiên, với $T = \infty$ nếu không có mặt ngửa nào. Khi đó $T$ là một phần tử ngẫu nhiên của $\{1, 2, \ldots\} \cup \{\infty\}$ với mọi tập con là biến cố: $\{T = k\}$ là một tập trụ, và $\{T = \infty\}$ là giao của các tập trụ $C(0, \ldots, 0)$. Phân phối của nó là phân phối hình học, $\mu_T(\{k\}) = 2^{-k}$, với $\mu_T(\{\infty\}) = 0$. Trong mô hình chữ số nhị phân, $T(x) = k$ đúng khi $2^{-k} \le x < 2^{-k+1}$. Hai biến $T$ là các ánh xạ trên những không gian khác nhau, và chúng bằng nhau theo phân phối. Biến cố của @ex:pspace-first-head-even là $\{ T \in B \}$ với $B$ là tập các số chẵn, và xác suất $\mu_T(B) = \frac13$ của nó chỉ là một tính chất của phân phối.
:::

Phân phối quên đi không gian xác suất. Mọi điều ta hỏi về riêng $X$, như xác suất của các biến cố $\{ X \in B \}$, kỳ vọng hay phương sai, chỉ phụ thuộc vào $\mu_X$. Đó là lý do một mô hình có thể được thay bằng một mô hình khác có cùng phân phối, như trong @sec:pspace-three-models, và cũng là lý do một định lý về một biến ngẫu nhiên thường là một định lý về phân phối của nó. Với nhiều biến ngẫu nhiên, điều quan trọng là phân phối đồng thời. Hai phân phối của $X$ và của $Y$ không xác định phân phối của $X + Y$, như P1, @pit:jd-marginals-not-enough đã cho thấy.

Mỗi phân phối đều có một mô hình. Nếu $\mu$ là một xác suất trên $(E, \mathcal{E})$, lấy $\Omega = E$, $\mathcal{F} = \mathcal{E}$, $\mathbb{P} = \mu$ và $X(\omega) = \omega$. Khi đó $X$ là một phần tử ngẫu nhiên có phân phối $\mu$, đó là mô hình chính tắc của P1, @prop:rv-canonical. Mô hình chính tắc của một dãy các lần tung là mô hình tích của @sec:pspace-three-models, và Chương 12 dựng các xích Markov trong mô hình chính tắc của chúng.

::: pitfall pit:pspace-measurable-target (σ-đại số của không gian đích là quan trọng)
Một phần tử ngẫu nhiên là đo được đối với một σ-đại số cho trước trên không gian đích. Nếu không gian đích $\{0, 1\}^{\mathbb{N}}$ lấy mọi tập con làm biến cố thì ánh xạ chữ số $D$ sẽ không phải là một phần tử ngẫu nhiên. Lấy một tập con $V$ của $[0, 1)$ không phải là tập Borel, chẳng hạn tập Vitali của P1, Mục 1.8. Ánh xạ $D$ là đơn ánh, nên $D^{-1}(D(V)) = V$, và nghịch ảnh của tập $D(V)$ không phải là một biến cố. Một σ-đại số lớn hơn trên không gian đích làm cho tính đo được khó đạt hơn, còn một σ-đại số nhỏ hơn làm cho nó dễ đạt hơn. Vì vậy hãy luôn nói rõ không gian đích mang σ-đại số nào.
:::

::: check chk:pspace-laws
1. Cho $X$ là một biến ngẫu nhiên. Dùng @prop:pspace-measurable-generator để chứng tỏ rằng $X^2$ và $|X|$ là các biến ngẫu nhiên.
2. Cho $U$ có phân phối đều trên $[0, 1)$, cho $T(x) = k$ với $2^{-k} \le x < 2^{-k+1}$, và xét biến ngẫu nhiên $T(U)$. Tìm $\mathbb{P}(T(U) \ge 3)$.
3. Hai biến ngẫu nhiên có cùng phân phối. Chúng có nhất thiết bằng nhau trên một tập có xác suất $1$ không?
:::
