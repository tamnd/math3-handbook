---
title: Ánh xạ trơn
source: content/G4-manifolds/02-tangent-spaces/01-tgt-smooth-maps.md
source_hash: "c85edc78"
translator: agent
reviewed_by: ""
---

Chương 1 trang bị cho một đa tạp các bản đồ của nó để ta có thể làm giải tích trên đó. Ứng dụng đầu tiên là nói khi nào một hàm trên một đa tạp là trơn, và khi nào một ánh xạ giữa hai đa tạp là trơn. Quy tắc giống nhau trong cả hai trường hợp: nhìn ánh xạ qua các bản đồ, và hỏi xem kết quả có trơn theo nghĩa của N2 hay không.

## Ánh xạ trơn trong bản đồ

Cho $M$ là một $m$-đa tạp trơn và $N$ là một $n$-đa tạp trơn. Một ánh xạ $F \colon M \to N$ là một ánh xạ giữa các tập điểm, không có công thức. Một cặp bản đồ $(U, \varphi)$ của $M$ và $(V, \psi)$ của $N$ biến nó thành một ánh xạ giữa các tập mở của $\mathbb{R}^m$ và $\mathbb{R}^n$, mà ta có thể lấy đạo hàm.

::: definition def:tgt-smooth-map (Ánh xạ trơn)
Cho $M$ và $N$ là các đa tạp trơn, có số chiều $m$ và $n$. Một ánh xạ $F \colon M \to N$ là một **ánh xạ trơn** khi mỗi điểm $p \in M$ có một bản đồ trơn $(U, \varphi)$ tại $p$ và một bản đồ trơn $(V, \psi)$ tại $F(p)$ với $F(U) \subseteq V$ sao cho biểu diễn địa phương
$$ \hat{F} = \psi \circ F \circ \varphi^{-1} \colon \varphi(U) \to \psi(V) $$ {#eq:tgt-local-rep}
là trơn như một ánh xạ giữa các tập mở của $\mathbb{R}^m$ và $\mathbb{R}^n$. Một ánh xạ trơn $f \colon M \to \mathbb{R}$, trong đó $\mathbb{R}$ có bản đồ $\mathrm{id}$, là một **hàm trơn trên đa tạp**. Các hàm trơn trên $M$ tạo thành tập $C^\infty(M)$.
:::

::: lean def:tgt-smooth-map
:::

@fig:tgt-smooth-in-charts vẽ hình vuông các ánh xạ trong @eq:tgt-local-rep. Ánh xạ $F$ đi ngang ở trên, các bản đồ đi xuống, và $\hat{F}$ đi ngang ở dưới. Với một hàm $f$, bản đồ của $\mathbb{R}$ là ánh xạ đồng nhất, và biểu diễn địa phương là $\hat{f} = f \circ \varphi^{-1}$.

::: figure fig:tgt-smooth-in-charts {fig=g4-tgt-smooth-in-charts width=1.0}
Một ánh xạ trơn trong bản đồ. (a) Một mảnh $U$ quanh một điểm $p$ của $S^2$, với một lưới các đường cong. (b) Ảnh $\varphi(U)$ của nó trong bản đồ chiếu nổi $\varphi_N$. (c) Ảnh của lưới qua biểu diễn địa phương $\hat{F} = \psi \circ F \circ \varphi^{-1}$, với $F$ là phép quay $S^2$ một góc $\pi/3$ quanh trục $x$ và $\psi = \varphi_N$. (d) Ảnh $F(U)$ trên mặt cầu. Ánh xạ $F$ trơn vì ánh xạ từ (b) sang (c) trơn.
:::

Định nghĩa đòi hỏi một cặp bản đồ tại mỗi điểm. Câu trả lời có phụ thuộc vào cặp bản đồ không? Không, và lý do là tính tương thích của các bản đồ. Cho $(U', \varphi')$ và $(V', \psi')$ là hai bản đồ trơn khác tại $p$ và $F(p)$ với $F(U') \subseteq V'$. Gần $\varphi'(p)$,
$$ \psi' \circ F \circ \varphi'^{-1} = (\psi' \circ \psi^{-1}) \circ (\psi \circ F \circ \varphi^{-1}) \circ (\varphi \circ \varphi'^{-1}) . $$
Hai ánh xạ ở ngoài là các ánh xạ chuyển của các bản đồ trơn, và chúng trơn. Hợp của các ánh xạ trơn giữa các tập mở của không gian Euclid là trơn, theo [[chain-rule|quy tắc dây chuyền]] của N2. Vậy biểu diễn địa phương trơn trong một cặp bản đồ tại $p$ khi và chỉ khi nó trơn trong mọi cặp. Đây là lý do Chương 1 đòi hỏi các bản đồ tương thích trơn.

Điều kiện $F(U) \subseteq V$ cần được chú ý một chút. Nếu $F$ liên tục, ta có thể thu nhỏ $U$ thành $U \cap F^{-1}(V)$, một tập mở, và điều kiện được thỏa. Một ánh xạ trơn thì liên tục: gần $p$, nó là $\psi^{-1} \circ \hat{F} \circ \varphi$, một hợp của các ánh xạ liên tục. Trong thực hành, ta kiểm tra $F$ liên tục trước, rồi thử các biểu diễn địa phương.

::: proposition prop:tgt-composition (Hợp của các ánh xạ trơn)
Cho $F \colon M \to N$ và $G \colon N \to P$ là các ánh xạ trơn. Khi đó $G \circ F$ trơn. Ánh xạ đồng nhất của $M$ trơn, và mỗi bản đồ trơn $\varphi \colon U \to \varphi(U)$ là một ánh xạ trơn có nghịch đảo trơn.
:::

::: proof
Cho $p \in M$. Lấy một bản đồ $(W, \chi)$ tại $G(F(p))$, một bản đồ $(V, \psi)$ tại $F(p)$ với $G(V) \subseteq W$, và một bản đồ $(U, \varphi)$ tại $p$ với $F(U) \subseteq V$. Các bản đồ này tồn tại nhờ tính liên tục, như trên. Khi đó
$$ \chi \circ (G \circ F) \circ \varphi^{-1} = (\chi \circ G \circ \psi^{-1}) \circ (\psi \circ F \circ \varphi^{-1}) $$
là một hợp của các ánh xạ trơn giữa các tập mở của không gian Euclid, nên nó trơn. Với ánh xạ đồng nhất, biểu diễn địa phương trong các bản đồ $\varphi$ và $\varphi$ là ánh xạ đồng nhất của $\varphi(U)$. Với một bản đồ $\varphi$, cho $U$ bản đồ $\varphi$ và cho $\varphi(U)$ bản đồ $\mathrm{id}$. Khi đó cả hai biểu diễn địa phương của $\varphi$ và $\varphi^{-1}$ đều là ánh xạ đồng nhất của $\varphi(U)$.
:::

::: lean prop:tgt-composition
:::

Khẳng định cuối nói rằng, trong ngôn ngữ mới, một bản đồ trơn là một ánh xạ trơn có nghịch đảo trơn. Bây giờ ta thử định nghĩa trên các không gian của Chương 1.

## Bốn ví dụ

::: example ex:tgt-height (Hàm độ cao trên mặt cầu)
Hàm độ cao $h(x, y, z) = z$ trên $S^2$ là trơn. Trong bản đồ chiếu nổi $\varphi_N$, với $\varphi_N^{-1}(\mathbf{u}) = \big( 2\mathbf{u}, s - 1 \big)/(s + 1)$ và $s = \lVert \mathbf{u} \rVert^2$ (@ex:smf-stereographic), biểu diễn địa phương là
$$ \hat{h}(\mathbf{u}) = h \circ \varphi_N^{-1}(\mathbf{u}) = \frac{s - 1}{s + 1} . $$ {#eq:tgt-height-north}
Đây là thương của hai đa thức với mẫu số ít nhất bằng $1$, nên nó trơn trên $\mathbb{R}^2$. Bản đồ $\varphi_N$ bỏ sót cực bắc $N$. Trong $\varphi_S$, với $\varphi_S^{-1}(\mathbf{u}) = (2\mathbf{u}, 1 - s)/(1 + s)$, ta được $\hat{h}(\mathbf{u}) = (1 - s)/(1 + s)$, trơn gần $\mathbf{0} = \varphi_S(N)$.
:::

Các tập mức của $\hat{h}$ trong @eq:tgt-height-north là các đường tròn $s = \text{hằng số}$: các vĩ tuyến nhìn trong mặt phẳng. Cùng lập luận đó đúng với mọi đa thức $f(x, y, z)$, hay tổng quát hơn, với mọi hàm trơn $f$ trên một tập mở của $\mathbb{R}^3$ chứa $S^2$. Biểu diễn địa phương $f \circ \varphi^{-1}$ là hợp của $f$ với ánh xạ trơn $\varphi^{-1}$ vào $\mathbb{R}^3$. Vậy thu hẹp của một hàm trơn trên $\mathbb{R}^3$ lên $S^2$ là trơn. Điều tương tự đúng với $S^n$, với $SO(3)$ trong không gian các ma trận, và với mỗi đa tạp mà các bản đồ có nghịch đảo trơn vào không gian bao quanh nó.

::: example ex:tgt-inclusion (Ánh xạ bao hàm của mặt cầu)
Ánh xạ bao hàm $\iota \colon S^2 \to \mathbb{R}^3$ là trơn. Với bản đồ $\mathrm{id}$ của $\mathbb{R}^3$, biểu diễn địa phương của nó trong $\varphi_N$ chính là $\varphi_N^{-1}$, vốn trơn. Ảnh của nó không mở, nên $\iota$ không phải là một vi phôi lên một tập mở nào. Chương 3 gọi một ánh xạ như vậy là một phép nhúng.
:::

::: example ex:tgt-quotient (Ánh xạ thương của mặt phẳng xạ ảnh)
Cho $\pi \colon S^2 \to \mathbb{R}P^2$, $\pi(\mathbf{x}) = [\mathbf{x}]$, là ánh xạ thương của @def:smf-real-projective-space. Nó trơn. Lấy bản đồ afin $\varphi_3[x : y : z] = (x/z, y/z)$ trên $U_3 = \{ z \ne 0 \}$ (@eq:smf-affine-chart), và bản đồ $\varphi_N$ của $S^2$. Trên tập mở $\{ s \ne 1 \}$, nơi $z \ne 0$,
$$ \hat{\pi}(\mathbf{u}) = \varphi_3 \circ \pi \circ \varphi_N^{-1}(\mathbf{u}) = \frac{2\mathbf{u}}{s - 1} . $$ {#eq:tgt-quotient-local}
Ánh xạ này trơn ở nơi $s \ne 1$. Tổng quát, $\varphi_i \circ \pi$ là thu hẹp lên $S^2$ của ánh xạ trơn $\mathbf{x} \mapsto (x^j/x^i)_{j \ne i}$ trên $\{ x^i \ne 0 \}$, nên mỗi biểu diễn địa phương của $\pi$ đều trơn.
:::

::: example ex:tgt-column (Nhóm các phép quay tác động lên cực bắc)
Cho $F \colon SO(3) \to S^2$, $F(A) = A\mathbf{e}_3$, ảnh của cực bắc. Cột thứ ba của ma trận là một vectơ đơn vị, nên $F$ nhận giá trị trong $S^2$. Nó là thu hẹp của một ánh xạ tuyến tính trên các ma trận. Trong một bản đồ Cayley $c$ của $SO(3)$ (@prop:smf-cayley), $F \circ c^{-1}(\mathbf{w}) = (I - \hat{\mathbf{w}})(I + \hat{\mathbf{w}})^{-1}\mathbf{e}_3$ trơn vào $\mathbb{R}^3$, vì nghịch đảo của một ma trận là một hàm trơn theo các phần tử của nó. Hợp tiếp với một bản đồ chiếu nổi cho một biểu diễn địa phương trơn. Vậy $F$ trơn. @sec:tgt-differential tính vi phân của nó tại $I$.
:::

## Vi phôi

::: definition def:tgt-diffeomorphism (Vi phôi)
Một **vi phôi giữa các đa tạp** là một ánh xạ trơn $F \colon M \to N$ là song ánh và có nghịch đảo $F^{-1} \colon N \to M$ trơn. Hai đa tạp là **vi phôi** với nhau khi có một vi phôi giữa chúng.
:::

::: lean def:tgt-diffeomorphism
:::

Với các tập mở của $\mathbb{R}^n$ cùng các bản đồ đồng nhất của chúng, đây là [[diffeomorphism|vi phôi]] của N2. Các đa tạp vi phôi với nhau là như nhau đối với giải tích. Một vi phôi là một phép đồng phôi, và @prop:tgt-composition cho thấy hợp của hai vi phôi và nghịch đảo của một vi phôi là các vi phôi. Mỗi bản đồ trơn $\varphi \colon U \to \varphi(U)$ là một vi phôi, theo @prop:tgt-composition.

Sau đây là vài ví dụ đầu tiên. Các phép quay của $S^2$ là các vi phôi của $S^2$, vì một phép quay $A$ và nghịch đảo $A^{\mathsf T}$ của nó là các ánh xạ tuyến tính của $\mathbb{R}^3$. Ánh xạ xuyên tâm đối $\mathbf{x} \mapsto -\mathbf{x}$ là một vi phôi của $S^2$ vì cùng lý do. Trong các bản đồ chiếu nổi, nó có dạng $\varphi_S \circ (-\mathrm{id}) \circ \varphi_N^{-1}(\mathbf{u}) = -\mathbf{u}$. Mặt xuyến $S^1 \times S^1 \subseteq \mathbb{R}^4$ và mặt xuyến tròn xoay trong $\mathbb{R}^3$ vi phôi với nhau, qua ánh xạ đưa hai góc của mặt này tới hai góc của mặt kia.

Chương 1 để lại một câu hỏi về đường thẳng. Các bản đồ $\varphi(t) = t$ và $\psi(t) = t^3$ cho hai tập bản đồ tối đại khác nhau trên tập $\mathbb{R}$ (@prop:smf-cube-root). Gọi $\mathbb{R}_\psi$ là đường thẳng với tập bản đồ của $\psi$, và $\mathbb{R}$ là đường thẳng với tập bản đồ thông thường.

::: proposition prop:tgt-cube-root (Hai đường thẳng vi phôi với nhau) {lean="none: thư viện này chưa phát biểu kết quả này"}
Ánh xạ $F \colon \mathbb{R}_\psi \to \mathbb{R}$, $F(t) = t^3$, là một vi phôi. Vậy hai cấu trúc trơn khác nhau trên cùng một tập có thể cho các đa tạp vi phôi với nhau.
:::

::: proof
Ánh xạ $F$ là một song ánh với nghịch đảo $F^{-1}(t) = t^{1/3}$. Trong các bản đồ $\psi$ và $\mathrm{id}$, biểu diễn địa phương của nó là $\mathrm{id} \circ F \circ \psi^{-1}(s) = (s^{1/3})^3 = s$. Biểu diễn địa phương của $F^{-1}$ trong các bản đồ $\mathrm{id}$ và $\psi$ là $\psi \circ F^{-1}(t) = (t^{1/3})^3 = t$. Cả hai đều là ánh xạ đồng nhất của $\mathbb{R}$, vốn trơn.
:::

Lưu ý rằng $F$ không phải là ánh xạ đồng nhất của tập $\mathbb{R}$. Ánh xạ đồng nhất $\mathbb{R}_\psi \to \mathbb{R}$ có biểu diễn địa phương $s \mapsto s^{1/3}$, không trơn tại $0$. Vậy ánh xạ đồng nhất là một phép đồng phôi nhưng không phải là một vi phôi, trong khi ánh xạ $t \mapsto t^3$ là một vi phôi. Hai tập bản đồ khác nhau, nhưng các đa tạp có cùng các tính chất.

Có phải mọi cặp cấu trúc trơn trên cùng một không gian đều vi phôi với nhau theo cách này? Trong các số chiều thấp, câu trả lời thường là có. Năm 1956, Milnor chứng minh rằng nói chung câu trả lời là không [@milnor1956]. Ông dựng các $7$-đa tạp trơn đồng phôi với $S^7$ nhưng không vi phôi với nó, những mặt cầu lạ đầu tiên. Năm 1960, Kervaire tìm ra một đa tạp tôpô có số chiều $10$ không có cấu trúc trơn nào [@kervaire1960]. Vậy một đa tạp tôpô có thể không mang cấu trúc trơn nào, mang một, hoặc mang nhiều cấu trúc không vi phôi với nhau. Các kết quả này cần những công cụ vượt xa cuốn sách này, và ta chỉ phát biểu chúng.

::: check chk:tgt-smooth-maps
1. Viết hàm độ cao $h(x, y, z) = z$ trong bản đồ chiếu nổi $\varphi_S$, và tìm các điểm tại đó gradient của nó bằng không.
2. Ánh xạ $\mathbb{R}_\psi \to \mathbb{R}_\psi$, $t \mapsto 2t$, có trơn không? Dùng bản đồ $\psi(t) = t^3$ ở cả hai phía.
3. Vì sao ánh xạ $S^2 \to \mathbb{R}P^2$ liên tục? Dùng tôpô của @def:smf-real-projective-space.
:::
