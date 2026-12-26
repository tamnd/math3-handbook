---
title: Tương đương liên hợp
source: content/F6-category-theory/06-adjunctions/07-adj-equivalence.md
source_hash: "5fbf4536"
translator: agent
reviewed_by: ""
---

Một tương đương phạm trù (@def:eqv-equivalence) có hai đẳng cấu tự nhiên $\eta \colon 1 \Rightarrow G \circ F$ và $\varepsilon \colon F \circ G \Rightarrow 1$, không có điều kiện nào ràng buộc chúng với nhau. Chúng có dạng của đơn vị và đối đơn vị của một phép liên hợp. Mục này chứng minh rằng ta luôn có thể thay đổi $\varepsilon$ để các đẳng thức tam giác được thỏa mãn, và rằng mỗi phép liên hợp chứa một tương đương.

::: definition def:adj-adjoint-equivalence (Tương đương liên hợp)
Một **tương đương liên hợp** giữa $\mathcal{C}$ và $\mathcal{D}$ là một phép liên hợp $F \dashv G$, với $F \colon \mathcal{C} \to \mathcal{D}$, có đơn vị $\eta$ và đối đơn vị $\varepsilon$ là các đẳng cấu tự nhiên.
:::

::: lean def:adj-adjoint-equivalence
:::

Một tương đương liên hợp là một tương đương phạm trù, với các đẳng thức tam giác là điều kiện thêm vào. Lấy nghịch đảo các đẳng thức tam giác cho $F(\eta_X)^{-1} \circ \varepsilon_{F(X)}^{-1} = 1$ và $\eta_{G(Y)}^{-1} \circ G(\varepsilon_Y)^{-1} = 1$. Đây là các đẳng thức tam giác cho đơn vị $\varepsilon^{-1} \colon 1 \Rightarrow F \circ G$ và đối đơn vị $\eta^{-1} \colon G \circ F \Rightarrow 1$, nên trong một tương đương liên hợp ta cũng có $G \dashv F$.

::: theorem thm:adj-adjoint-equivalence (Mọi tương đương đều là một tương đương liên hợp)
Cho $F \colon \mathcal{C} \to \mathcal{D}$ và $G \colon \mathcal{D} \to \mathcal{C}$ là một tương đương phạm trù, với các đẳng cấu tự nhiên $\eta \colon 1 \Rightarrow G \circ F$ và $\varepsilon \colon F \circ G \Rightarrow 1$. Khi đó có đúng một phép biến đổi tự nhiên $\varepsilon' \colon F \circ G \Rightarrow 1$ sao cho $\eta$ và $\varepsilon'$ là đơn vị và đối đơn vị của một phép liên hợp $F \dashv G$. Phép biến đổi $\varepsilon'$ này là một đẳng cấu tự nhiên, nên $F \dashv G$ là một tương đương liên hợp, và $G \dashv F$ cũng vậy.
:::

::: proof
Hàm tử $G$ là một phần của một tương đương, với tương đương nghịch đảo $F$ và các đẳng cấu tự nhiên $\varepsilon^{-1}$ và $\eta^{-1}$. Vậy $G$ đầy đủ và trung thành theo @thm:eqv-criterion.

Cho $X$ là một vật của $\mathcal{C}$. Ta chứng minh rằng $(F(X), \eta_X)$ là một mũi tên phổ dụng từ $X$ đến $G$. Cho $f \colon X \to G(Y)$. Một cấu xạ $h \colon F(X) \to Y$ thỏa mãn $G(h) \circ \eta_X = f$ khi và chỉ khi $G(h) = f \circ \eta_X^{-1}$. Vì $G$ đầy đủ và trung thành, có đúng một $h$ có tính chất này.

Theo @thm:adj-universal-arrows, các mũi tên phổ dụng $\eta_X$ cho một liên hợp trái của $G$ với đơn vị $\eta$, và hàm tử của nó là hàm tử duy nhất làm cho $\eta$ tự nhiên. Hàm tử $F$ đã cho làm cho $\eta$ tự nhiên, nên liên hợp trái đó là $F$. Cho $\varepsilon'$ là đối đơn vị của phép liên hợp này. Theo @thm:adj-unit-counit, đối đơn vị được xác định bởi song ánh $\varphi(h) = G(h) \circ \eta_X$, nên nó là duy nhất. Vì $G$ đầy đủ và trung thành, $\varepsilon'$ là một đẳng cấu tự nhiên theo @thm:adj-reflective. Theo nhận xét trước định lý, $G \dashv F$.
:::

::: lean thm:adj-adjoint-equivalence
:::

Đặc biệt, một tương đương nghịch đảo của $F$ vừa là một liên hợp trái vừa là một liên hợp phải của $F$. Theo @thm:adj-unique, nó là duy nhất sai khác một đẳng cấu tự nhiên. Sau đây là ba trường hợp cụ thể.

1. *Ma trận.* Trong @thm:eqv-mat-vect, $G(V) = \dim V$, và $\varepsilon_V \colon K^n \to V$ gửi cơ sở chính tắc đến cơ sở đã chọn của $V$. Ở đây $G \circ M = 1$, và với $\eta = 1$ các đẳng thức tam giác được thỏa mãn. Cơ sở đã chọn của $K^n$ là cơ sở chính tắc, nên $\varepsilon_{K^n} = 1$, và đó là đẳng thức thứ nhất. Với đẳng thức thứ hai, $G(\varepsilon_V)$ là ma trận của $\varepsilon_V$ trong cơ sở chính tắc và cơ sở đã chọn, và đó là ma trận đơn vị. Vậy tương đương này đã là một tương đương liên hợp.
2. *Tiền thứ tự.* Trong @ex:eqv-preorder, các phạm trù là các tiền thứ tự, mọi biểu đồ đều giao hoán, và các đẳng thức tam giác đúng với mọi lựa chọn. Vậy mỗi tương đương giữa các tiền thứ tự là một tương đương liên hợp, như với các liên thông Galois trong @sec:adj-galois.
3. *Tập hữu hạn.* Cho $\mathsf{FinOrd}$ là phạm trù con đầy của $\mathsf{FinSet}$ gồm các tập $\{1, \dots, n\}$. Phép bao hàm $I$ là một tương đương. Với mỗi tập hữu hạn $X$ có $n$ phần tử, chọn một song ánh $\beta_X \colon X \to \{1, \dots, n\}$, với $\beta_X = 1$ khi $X$ thuộc $\mathsf{FinOrd}$. Khi đó $R(X) = \{1, \dots, n\}$, với $R(f) = \beta_Y \circ f \circ \beta_X^{-1}$, là một tương đương nghịch đảo, và $\beta$ là đơn vị của một tương đương liên hợp $R \dashv I$ với đối đơn vị là cấu xạ đồng nhất.

## Mỗi phép liên hợp chứa một tương đương

Một phép liên hợp có đơn vị và đối đơn vị không phải là đẳng cấu vẫn chứa một tương đương. Các vật mà tại đó đơn vị và đối đơn vị là đẳng cấu tạo thành hai phạm trù tương đương.

::: proposition prop:adj-fixed (Các vật cố định của một phép liên hợp) {lean="none: thư viện này chỉ có một bước của chứng minh, chưa có tương đương giữa hai phạm trù con đầy đủ"}
Cho $F \dashv G$ là một phép liên hợp với $F \colon \mathcal{C} \to \mathcal{D}$, đơn vị $\eta$ và đối đơn vị $\varepsilon$. Cho $\mathcal{C}_1$ là phạm trù con đầy của $\mathcal{C}$ gồm các vật $X$ với $\eta_X$ là một đẳng cấu, và cho $\mathcal{D}_1$ là phạm trù con đầy của $\mathcal{D}$ gồm các vật $Y$ với $\varepsilon_Y$ là một đẳng cấu. Khi đó $F$ gửi $\mathcal{C}_1$ vào $\mathcal{D}_1$, $G$ gửi $\mathcal{D}_1$ vào $\mathcal{C}_1$, và các thu hẹp của $F$ và $G$ tạo thành một tương đương liên hợp $\mathcal{C}_1 \simeq \mathcal{D}_1$.
:::

::: proof
Cho $X$ thuộc $\mathcal{C}_1$. Đẳng thức tam giác thứ nhất nói rằng $\varepsilon_{F(X)} \circ F(\eta_X) = 1_{F(X)}$. Vì $F(\eta_X)$ là một đẳng cấu, $\varepsilon_{F(X)} = F(\eta_X)^{-1}$ cũng là một đẳng cấu, nên $F(X)$ thuộc $\mathcal{D}_1$. Tương tự, đẳng thức tam giác thứ hai cho $\eta_{G(Y)} = G(\varepsilon_Y)^{-1}$ với $Y$ thuộc $\mathcal{D}_1$, nên $G(Y)$ thuộc $\mathcal{C}_1$. Các thu hẹp của $\eta$ và $\varepsilon$ là các đẳng cấu tự nhiên giữa các hàm tử đã thu hẹp, và chúng thỏa mãn các đẳng thức tam giác, vì các đẳng thức này đúng trong $\mathcal{C}$ và $\mathcal{D}$. Vậy chúng tạo thành một tương đương liên hợp.
:::

Với một liên thông Galois, @prop:adj-galois-closure nói nhiều hơn: mọi phần tử $f(x)$ đều thuộc $\mathcal{D}_1$ và mọi $g(y)$ đều thuộc $\mathcal{C}_1$. Với các ảnh qua một ánh xạ, $\mathcal{C}_1$ là tập các hợp của các thớ và $\mathcal{D}_1$ là tập các tập con của ảnh, như trong @fig:adj-galois. Với các tập không điểm và các iđêan triệt tiêu của các đa thức trên một trường đóng đại số, $\mathcal{C}_1$ gồm các tập không điểm của các tập đa thức. Định lý Nullstellensatz của Hilbert nói rằng $\mathcal{D}_1$ gồm các iđêan căn. Với một phạm trù con phản xạ, $\varepsilon$ là một đẳng cấu ở mọi nơi, và $\mathcal{C}_1$ là phạm trù con đầy gồm các vật đẳng cấu với các vật của $\mathcal{A}$. Với abel hóa, $\mathcal{C}_1$ chứa các nhóm abel.

## Mở rộng và thu hẹp vô hướng {#sec:adj-link-a6 link=A6}

Mục này nối chương với A6, và phần còn lại của cuốn sách không phụ thuộc vào nó. Cho $\varphi \colon R \to S$ là một đồng cấu giữa các vành giao hoán. Một $S$-môđun $N$ là một $R$-môđun với $r n = \varphi(r) n$, đó là [[restriction-of-scalars|thu hẹp vô hướng]] $\varphi^\ast N$ của nó, và một ánh xạ $S$-tuyến tính là $R$-tuyến tính. Vậy $\varphi^\ast$ là một hàm tử từ các $S$-môđun đến các $R$-môđun. Liên hợp trái của nó là [[extension-of-scalars|mở rộng vô hướng]] $M \mapsto S \otimes_R M$ của A6, @def:tnsm-extension-of-scalars.

Với một $R$-môđun $M$ và một $S$-môđun $N$, song ánh là
$$ \operatorname{Hom}_S(S \otimes_R M, N) \to \operatorname{Hom}_R(M, \varphi^\ast N) , \qquad h \mapsto (m \mapsto h(1 \otimes m)) . $$
Song ánh ngược của nó gửi một ánh xạ $R$-tuyến tính $g$ đến ánh xạ $s \otimes m \mapsto s g(m)$. Ánh xạ này tồn tại theo @thm:tnsm-universal, vì $(s, m) \mapsto s g(m)$ là $R$-song tuyến tính, và nó $S$-tuyến tính. Hai ánh xạ là nghịch đảo của nhau, vì các tensor thuần $s \otimes m = s (1 \otimes m)$ sinh ra $S \otimes_R M$ (@sec:tnsm-construction). Đơn vị là $m \mapsto 1 \otimes m$, và đối đơn vị $S \otimes_R N \to N$ là $s \otimes n \mapsto s n$. Với $R = S$ và $\varphi = 1$, đối đơn vị là đẳng cấu $R \otimes_R N \cong N$ của @prop:tnsm-unit.

Với $\varphi \colon \mathbb{Z} \to \mathbb{Q}$, đơn vị $M \to \mathbb{Q} \otimes_{\mathbb{Z}} M$ triệt tiêu phần xoắn của $M$. Một $\mathbb{Q}$-không gian vectơ không có xoắn, nên điều này khớp với phản xạ vào các nhóm không xoắn của @sec:adj-reflective, theo sau là một bước thứ hai làm cho phép nhân với mỗi $n \ne 0$ khả nghịch. Đối đơn vị $\mathbb{Q} \otimes_{\mathbb{Z}} N \to N$ là một đẳng cấu với mỗi $\mathbb{Q}$-không gian vectơ $N$, nên thu hẹp vô hướng dọc theo $\mathbb{Z} \to \mathbb{Q}$ là đầy đủ và trung thành theo @thm:adj-reflective. Các $\mathbb{Q}$-không gian vectơ tạo thành một phạm trù con phản xạ của $\mathsf{Ab}$. Phép đổi cơ sở là một liên hợp trái, nên nó bảo toàn đối giới hạn theo @thm:adj-preserves-limits, chẳng hạn tổng trực tiếp và đối hạt nhân. Điều này cho một chứng minh thứ hai rằng phép đổi cơ sở bảo toàn đối hạt nhân (A6, @thm:tnsm-right-exact).

::: check chk:adj-equivalence
1. Cho $F \dashv G$ là phép liên hợp $f_\ast \dashv f^\ast$ với $f \colon \{1, 2, 3\} \to \{a, b, c\}$ như trong @fig:adj-galois. Liệt kê các vật của $\mathcal{C}_1$ và $\mathcal{D}_1$ của @prop:adj-fixed.
2. Với phép liên hợp $D \dashv U$ giữa tập và không gian, $\mathcal{C}_1$ và $\mathcal{D}_1$ là gì?
3. Cho $X$ là một tập có $2$ phần tử và không thuộc $\mathsf{FinOrd}$. Trong trường hợp 3 ở trên, có bao nhiêu cách chọn $\beta_X$, và mỗi cách chọn có cho một tương đương liên hợp không?
:::
