---
title: "Các tiên đề"
source: content/F10-topos-theory/05-elementary-toposes/02-etop-axioms.md
source_hash: "db6f0136"
translator: agent
reviewed_by: ""
---

Mục này phát biểu các tiên đề của một topos: các giới hạn hữu hạn và các vật tập lũy thừa. Khi đó bộ phân loại vật con của Chương 1 là vật tập lũy thừa của $1$. Ta kiểm tra các tiên đề cho một số phạm trù hữu hạn và cho mỗi topos Grothendieck.

## Các ánh xạ phân loại

Cho $\mathcal{E}$ là một phạm trù có các giới hạn hữu hạn, và cho $X$ là một vật. Theo @def:aft-subobject, một vật con của $X$ là một lớp các đơn cấu $A \to X$ xét sai khác một đẳng cấu trên $X$. $\operatorname{Sub}(X)$ là thứ tự bộ phận của các lớp này. Ta viết $A \rightarrowtail X$ cho một đơn cấu, và ta thường gọi tên một vật con bằng miền $A$ của nó.

Cho $f \colon Y \to X$ là một ánh xạ, và cho $m \colon A \rightarrowtail X$ là một đơn cấu. Kéo lùi của một đơn cấu là một đơn cấu (@prop:lim-mono-pullback). Vậy kéo lùi của $m$ theo $f$ là một vật con $f^{-1}(A)$ của $Y$, gọi là *ảnh ngược* của $A$. Các cách chọn tích thớ khác nhau cho cùng một vật con, và các đơn cấu đẳng cấu với nhau cho cùng một ảnh ngược. Theo @prop:lim-pasting, $g^{-1}(f^{-1}(A)) = (fg)^{-1}(A)$ với $g \colon Z \to Y$, và $1_X^{-1}(A) = A$. Vậy $\operatorname{Sub}$ là một hàm tử $\mathcal{E}^{\mathrm{op}} \to$ (các tập sắp thứ tự bộ phận), khi mỗi $\operatorname{Sub}(X)$ là một tập. Ánh xạ $f^{-1}$ bảo toàn thứ tự, vì kéo lùi của một phân tích $m = m' u$ là một phân tích.

::: definition def:etop-classifier (Ánh xạ phân loại) {lean="none: Mathlib có ánh xạ này dưới tên CategoryTheory.HasSubobjectClassifier.χ, và chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ có các giới hạn hữu hạn và một bộ phân loại vật con $\top \colon 1 \to \Omega$ (@def:pshf-classifier). Với một đơn cấu $m \colon A \rightarrowtail X$, **ánh xạ phân loại** của $m$ là ánh xạ duy nhất $\chi_m \colon X \to \Omega$ sao cho hình vuông sau là một hình vuông tích thớ:
$$ \begin{array}{ccc} A & \longrightarrow & 1 \\ {\scriptstyle m} \downarrow & & \downarrow {\scriptstyle \top} \\ X & \xrightarrow{\ \chi_m\ } & \Omega \end{array} $$
Ta cũng viết $\chi_A$. Với một ánh xạ $\phi \colon X \to \Omega$, ta viết $\phi^{-1}(\top)$ cho vật con của $X$ mà $\phi$ phân loại.
:::

Các đơn cấu đẳng cấu với nhau có cùng ánh xạ phân loại, nên $\chi_A$ chỉ phụ thuộc vào vật con. Ánh xạ $A \mapsto \chi_A$ là một song ánh $\operatorname{Sub}(X) \to \mathcal{E}(X, \Omega)$ với nghịch đảo $\phi \mapsto \phi^{-1}(\top)$. Nó tự nhiên theo $X$. Cho $f \colon Y \to X$, và dán hình vuông tích thớ của $f^{-1}(A)$ vào bên trái hình vuông trên. Theo @prop:lim-pasting hình chữ nhật ngoài là một hình vuông tích thớ, nên
$$ \chi_A f = \chi_{f^{-1}(A)} . $$
Vậy $\Omega$ biểu diễn hàm tử $\operatorname{Sub}$, và vật con $\top$ của $\Omega$ là phần tử phổ dụng (@thm:yon-lemma). @fig:etop-classifier cho thấy hình vuông và một ví dụ trong các tập hợp.

::: figure fig:etop-classifier {fig=f10-etop-classifier width=0.9}
Bên trái: hình vuông tích thớ định nghĩa ánh xạ phân loại $\chi_m$ của một đơn cấu $m \colon A \rightarrowtail X$. Bên phải: trong các tập hợp, $X = \{1, 2, 3, 4\}$ và $A = \{1, 3\}$. Ánh xạ $\chi_A$ gửi các điểm của $A$ đến $\top$ và các điểm khác đến $\bot$, và $A$ là ảnh ngược của $\top$. Chương trình kiểm tra rằng ảnh ngược của $\top$ là $A$ và rằng không có ánh xạ $X \to \{\top, \bot\}$ nào khác có ảnh ngược này.
:::

Hệ quả đầu tiên đúng trong mỗi phạm trù có một bộ phân loại vật con. Một phạm trù là *cân bằng* nếu mỗi ánh xạ vừa là đơn cấu vừa là toàn cấu đều là một đẳng cấu.

::: proposition prop:etop-balanced (Đơn cấu là bộ cân bằng) {lean="none: Mathlib có phần thứ nhất dưới dạng thể hiện CategoryTheory.HasSubobjectClassifier.isRegularMonoCategory, và chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ có các giới hạn hữu hạn và một bộ phân loại vật con. Khi đó mỗi đơn cấu $m \colon A \rightarrowtail X$ là một bộ cân bằng của $\chi_m$ và $\top \,!_X$, với $!_X \colon X \to 1$. Vậy $\mathcal{E}$ là cân bằng.
:::

::: proof
Trước hết, $\chi_m m = \top \,!_A = \top \,!_X m$ theo hình vuông của @def:etop-classifier. Cho $x \colon T \to X$ thỏa mãn $\chi_m x = \top \,!_X x = \top \,!_T$. Hình vuông là một hình vuông tích thớ, nên có đúng một $a \colon T \to A$ với $m a = x$ (và $!_A a = !_T$, điều luôn đúng). Vậy $m$ là một bộ cân bằng của hai ánh xạ.

Bây giờ cho $m$ cũng là một toàn cấu. Từ $\chi_m m = \top \,!_X m$ ta được $\chi_m = \top \,!_X$. Ánh xạ đồng nhất $1_X$ là một bộ cân bằng của một ánh xạ với chính nó. Hai bộ cân bằng của cùng một cặp thì đẳng cấu trên $X$, nên $m$ là một đẳng cấu.
:::

## Các vật tập lũy thừa và định nghĩa

Trong các tập hợp, một hàm $\rho \colon Y \to PX$ cũng chính là một quan hệ $R \subseteq Y \times X$: đặt $R = \{ (y, x) : x \in \rho(y) \}$. Tiên đề về các vật tập lũy thừa đòi hỏi điều này trong một phạm trù bất kỳ.

::: definition def:etop-topos (Topos sơ cấp) {lean="none: Mathlib không có các topos sơ cấp, và chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một phạm trù có các giới hạn hữu hạn. Một *vật tập lũy thừa* của một vật $X$ là một vật $PX$ cùng một đơn cấu $\in_X \, \rightarrowtail PX \times X$ có tính chất sau. Với mỗi vật $Y$ và mỗi vật con $R \rightarrowtail Y \times X$ có đúng một ánh xạ $\rho \colon Y \to PX$ với
$$ R = (\rho \times 1_X)^{-1}(\in_X) . $$
Ánh xạ $\rho$ là *tên* của $R$. Một **topos sơ cấp** là một phạm trù có các giới hạn hữu hạn trong đó mỗi vật có một vật tập lũy thừa.
:::

Đây là dạng của @prop:pshf-power, và vì thế $\mathsf{PSh}(\mathcal{C})$ là một topos với mỗi phạm trù nhỏ $\mathcal{C}$. Bằng cùng lập luận dán hình như cho $\chi$, song ánh $\mathcal{E}(Y, PX) \cong \operatorname{Sub}(Y \times X)$ tự nhiên theo $Y$: tên của $(g \times 1_X)^{-1}(R)$ là $\rho g$. Từ đây trở đi, *topos* nghĩa là topos sơ cấp.

::: proposition prop:etop-p1 (Bộ phân loại là vật tập lũy thừa của 1) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một topos, và đặt $\Omega = P1$. Vật con $\in_1$ của $P1 \times 1 \cong \Omega$ có miền là vật cuối, nên nó là một ánh xạ $\top \colon 1 \to \Omega$. Ánh xạ này là một bộ phân loại vật con của $\mathcal{E}$.
:::

::: proof
Phép chiếu $Y \times 1 \to Y$ là một đẳng cấu, và nó cho một song ánh $\operatorname{Sub}(Y \times 1) \cong \operatorname{Sub}(Y)$. Vậy ta có thể đọc $\in_1$ như một đơn cấu $t \colon T \rightarrowtail \Omega$, và tiên đề nói điều sau. Với mỗi vật con $A$ của $Y$ có đúng một $\rho \colon Y \to \Omega$ với $A = \rho^{-1}(T)$. Còn phải chứng minh rằng $T$ là vật cuối.

Cho $Y$ là một vật. Vật con lớn nhất $1_Y$ của $Y$ có một tên $\rho$ với $\rho^{-1}(T) = Y$, nên $\rho$ phân tích qua $t$, và có một ánh xạ $Y \to T$. Cho $g, g' \colon Y \to T$ là hai ánh xạ. Ảnh ngược của $t$ theo $t g$ là toàn bộ $Y$, vì $t$ là một đơn cấu và $tg$ phân tích qua $t$. Điều đó cũng đúng cho $t g'$. Vậy $tg$ và $tg'$ là tên của cùng một vật con, và $tg = tg'$. Vì $t$ là một đơn cấu, $g = g'$. Do đó có đúng một ánh xạ $Y \to T$, và $T$ là vật cuối. Bây giờ kéo lùi của $t$ theo $\rho$ là kéo lùi của $\top \colon 1 \to \Omega$, và đó là @def:pshf-classifier.
:::

Vậy trong một topos $\Omega = P1$ và $\top$ là vật con phổ dụng. Theo @prop:etop-balanced, mỗi topos là cân bằng.

## Các ví dụ

::: proposition prop:etop-examples (Ba họ topos) {lean="none: chương này không có liên kết với Lean"}
Mỗi phạm trù sau là một topos.

1. Phạm trù $\mathsf{Set}$, và với mỗi bản số giới hạn mạnh $\kappa$ (@def:cof-strong-limit), phạm trù con đầy $\mathsf{Set}_{<\kappa}$ của các tập có lực lượng nhỏ hơn $\kappa$. Với $\kappa = \aleph_0$ đây là $\mathsf{FinSet}$.
2. Với một phạm trù hữu hạn $\mathcal{C}$, phạm trù con đầy của $\mathsf{PSh}(\mathcal{C})$ gồm các tiền bó $X$ có mỗi $X(c)$ hữu hạn. Một ví dụ là phạm trù các đồ thị hữu hạn.
3. Với một nhóm $G$, phạm trù các tập hữu hạn có một tác động của $G$, với các ánh xạ tôn trọng tác động. Một ví dụ, với $G = \mathbb{Z}$, là phạm trù các tập hữu hạn có một hoán vị.
:::

::: proof
*1.* Trong $\mathsf{Set}$ một vật con của $X$ là một tập con. Cho $PX$ là tập các tập con của $X$ và $\in_X = \{ (S, x) : x \in S \}$. Với $R \subseteq Y \times X$, ánh xạ $\rho(y) = \{ x : (y, x) \in R \}$ là ánh xạ duy nhất có $(\rho \times 1_X)^{-1}(\in_X) = R$.

Cho $\kappa$ là một bản số giới hạn mạnh. Nó là vô hạn. Nếu $|X|, |Y| < \kappa$ thì $|X \times Y| < \kappa$: điều này rõ khi một trong hai tập là rỗng hoặc cả hai là hữu hạn, và trong trường hợp còn lại $|X \times Y|$ là số lớn hơn trong hai số theo @prop:crd-max. Một bộ cân bằng là một tập con của $X$. Vậy $\mathsf{Set}_{<\kappa}$ đóng trong $\mathsf{Set}$ đối với các giới hạn hữu hạn, và các giới hạn hữu hạn của nó là các giới hạn hữu hạn của $\mathsf{Set}$. Các đơn cấu là các đơn ánh: kiểm tra chúng bằng các ánh xạ từ $1$. Cuối cùng $|PX| = 2^{|X|} < \kappa$ theo @def:cof-strong-limit, và vật tập lũy thừa của $\mathsf{Set}$ nằm trong $\mathsf{Set}_{<\kappa}$. Vì $2^n$ hữu hạn với mỗi $n$ hữu hạn, bản số $\aleph_0$ là một bản số giới hạn mạnh.

*2.* Cho $\mathcal{F}$ là phạm trù con ấy. Các giới hạn của tiền bó được lấy tại từng giai đoạn (@thm:lim-pointwise), và một giới hạn hữu hạn của các tập hữu hạn là hữu hạn. Vậy $\mathcal{F}$ đóng đối với các giới hạn hữu hạn trong $\mathsf{PSh}(\mathcal{C})$. Một ánh xạ $m$ là một đơn cấu khi và chỉ khi hai phép chiếu của cặp hạt nhân của nó bằng nhau. Cặp hạt nhân trong $\mathcal{F}$ là cặp hạt nhân trong $\mathsf{PSh}(\mathcal{C})$, nên hai phạm trù có cùng các đơn cấu và cùng các vật con. Theo @prop:pshf-power vật tập lũy thừa của $X$ trong $\mathsf{PSh}(\mathcal{C})$ có $PX(c) \cong \operatorname{Sub}(\mathsf{y}(c) \times X)$. Tiền bó $\mathsf{y}(c) \times X$ hữu hạn tại mỗi giai đoạn trong số hữu hạn giai đoạn, nên nó có hữu hạn tiền bó con. Do đó $PX$ nằm trong $\mathcal{F}$, và nó là một vật tập lũy thừa ở đó.

*3.* Các tích, các bộ cân bằng và $1$ của các $G$-tập là các tích, các bộ cân bằng và $1$ của các tập hợp, với tác động trên từng tọa độ. Vậy các $G$-tập hữu hạn có các giới hạn hữu hạn, và như trong phần 2, một đơn cấu là một đơn ánh. Một vật con của $X$ là một tập con $S$ với $gS = S$ cho mỗi $g$. Cho $PX$ là tập mọi tập con của $X$, với $g \cdot S = gS$, và cho $\in_X = \{ (S, x) : x \in S \}$. Đây là một $G$-tập con, vì $x \in S$ cho $gx \in gS$. Cho $R \subseteq Y \times X$ là một $G$-tập con, và cho $\rho(y) = \{ x : (y, x) \in R \}$. Ánh xạ $\rho$ tôn trọng tác động. Thật vậy, $(gy, x) \in R$ khi và chỉ khi $(y, g^{-1} x) \in R$, nên $\rho(gy) = g \rho(y)$. Như trong phần 1, $\rho$ là ánh xạ duy nhất có $(\rho \times 1_X)^{-1}(\in_X) = R$. Một hoán vị $\sigma$ là một tác động của $\mathbb{Z}$, với $n$ tác động bởi $\sigma^n$.
:::

Phần 3 không đòi hỏi $G$ hữu hạn, và vì thế nó không phải là một trường hợp của phần 2.

::: example ex:etop-power-graph (Vật tập lũy thừa của một cạnh)
Trong các đồ thị hữu hạn, cho $X = \mathsf{y}(E)$ là đồ thị có hai đỉnh $s, t$ và một cạnh từ $s$ đến $t$. Một đỉnh của $PX$ là một đồ thị con của $\mathsf{y}(V) \times X$. Đồ thị này có hai đỉnh của $X$ và không có cạnh, nên $PX$ có $2^2 = 4$ đỉnh. Một cạnh của $PX$ là một đồ thị con của $\mathsf{y}(E) \times X$. Đồ thị này có $4$ đỉnh và một cạnh, từ $(s, s)$ đến $(t, t)$. Nó có $2^4 = 16$ đồ thị con không chứa cạnh ấy, và $2^2 = 4$ đồ thị con chứa cạnh ấy, vì khi đó $(s, s)$ và $(t, t)$ phải có mặt. Vậy $PX$ có $4$ đỉnh và $20$ cạnh.

Các phần tử toàn cục của $PX$ là các đồ thị con của $X$. Có năm phần tử như vậy: đồ thị rỗng, $\{s\}$, $\{t\}$, $\{s, t\}$, và $X$. Với $X = 1$, đồ thị có một đỉnh và một khuyên, cùng cách đếm cho $2$ đỉnh và $5$ cạnh, đó là đồ thị $\Omega$ của @ex:pshf-omega-graph. Hàm `PowerSizes` của `examples/F10/finitetopos` liệt kê mọi tiền bó con và in ra `[4 20]` và `[2 5]`.
:::

## Các topos Grothendieck

Bổ đề sau là một nửa của @thm:etop-ccc.

::: lemma lem:etop-ccc-power (Các vật lũy thừa và một bộ phân loại cho các vật tập lũy thừa) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ có các giới hạn hữu hạn, một bộ phân loại vật con $\top \colon 1 \to \Omega$, và một vật lũy thừa $\Omega^X$ cho mỗi $X$ (@def:mcc-cartesian-closed). Cho $\in_X$ là vật con của $\Omega^X \times X$ được phân loại bởi $\operatorname{ev} \colon \Omega^X \times X \to \Omega$. Khi đó $(\Omega^X, \in_X)$ là một vật tập lũy thừa của $X$, và $\mathcal{E}$ là một topos.
:::

::: proof
Cho $R \rightarrowtail Y \times X$. Cho $\rho \colon Y \to \Omega^X$ là chuyển vị của $\chi_R$, nên $\operatorname{ev}(\rho \times 1_X) = \chi_R$ theo @eq:mcc-transpose. Theo tính tự nhiên của các ánh xạ phân loại, $(\rho \times 1_X)^{-1}(\in_X)$ được phân loại bởi $\operatorname{ev}(\rho \times 1_X) = \chi_R$, nên nó là $R$. Cho $\rho'$ là một ánh xạ thứ hai với $(\rho' \times 1_X)^{-1}(\in_X) = R$. Khi đó $\operatorname{ev}(\rho' \times 1_X)$ phân loại $R$, nên nó là $\chi_R$. Một ánh xạ được xác định bởi chuyển vị của nó, nên $\rho' = \rho$.
:::

::: theorem thm:etop-grothendieck (Mỗi topos Grothendieck là một topos) {lean="none: Mathlib chỉ có bộ phân loại của các bó cho một số site, và chương này không có liên kết với Lean"}
Mỗi topos Grothendieck (@def:shfs-grothendieck-topos) là một topos sơ cấp.
:::

::: proof
Cho $(\mathcal{C}, J)$ là một site nhỏ. Phạm trù $\mathsf{Sh}(\mathcal{C}, J)$ có mọi giới hạn nhỏ theo phần 1 của @prop:shfs-limits-colimits. Nó có bộ phân loại vật con $\Omega_J$ theo @thm:shfs-classifier và có các vật lũy thừa theo @prop:shfs-exponential. Theo @lem:etop-ccc-power nó là một topos.

Cho $\Phi \colon \mathcal{E} \to \mathsf{Sh}(\mathcal{C}, J)$ là một tương đương, với một nghịch đảo $\Psi$ (@thm:adj-adjoint-equivalence). Cả hai bảo toàn các giới hạn hữu hạn và các đơn cấu (@thm:adj-preserves-limits), và cả hai là song ánh trên các tập ánh xạ. Một biểu đồ hữu hạn $D$ trong $\mathcal{E}$ đẳng cấu với $\Psi \Phi D$. Vậy $\Psi$ đưa một giới hạn của $\Phi D$ tới một giới hạn của $D$, và $\mathcal{E}$ có các giới hạn hữu hạn. Vậy $\Psi(P \Phi X)$, với đơn cấu $\Psi(\in_{\Phi X})$ được đọc trong $\Psi(P\Phi X) \times X$ qua $\Psi \Phi X \cong X$, là một vật tập lũy thừa của $X$.
:::

Vậy mỗi ví dụ của Chương 1 đến 4 là một topos, và các ví dụ hữu hạn của @prop:etop-examples cũng vậy, dù chúng không phải là các topos Grothendieck.

::: check chk:etop-axioms
1. Trong $\mathsf{Set}$, viết ánh xạ phân loại của tập con $\{2, 4\}$ của $\{1, 2, 3, 4\}$, và tên $\rho \colon \{a, b\} \to P\{1, 2\}$ của quan hệ $\{(a, 1), (a, 2)\}$.
2. Vì sao $\mathsf{Set}_{<\aleph_1}$, phạm trù các tập đếm được, không nằm trong phần 1 của @prop:etop-examples? Tiên đề nào không thỏa mãn?
3. Trong các đồ thị hữu hạn, $P(\mathsf{y}(V))$, vật tập lũy thừa của một đỉnh đơn, có bao nhiêu đỉnh và bao nhiêu cạnh?
:::
