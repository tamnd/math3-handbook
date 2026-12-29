---
title: "Topos lát cắt, cấu xạ étale và torsor"
source: content/F10-topos-theory/07-geometric-morphisms/09-gmor-torsors.md
source_hash: "47c857bd"
translator: agent
reviewed_by: ""
---

Hai họ cấu xạ hình học nữa có một mô tả đơn giản. Các ánh xạ vào một topos lát cắt $\mathcal{E}/X$ là các phần tử toàn cục của một vật. Các ánh xạ vào topos các $G$-tập là các torsor của $G$. Như trong Mục 7.3, $\mathcal{E}$ và $\mathcal{F}$ là các topos Grothendieck.

## Ánh xạ vào một topos lát cắt

Cho $X$ là một vật của $\mathcal{E}$, và cho $\pi_X \colon \mathcal{E}/X \to \mathcal{E}$ là cấu xạ hình học với $\pi_X^\ast = X^\ast$, $Y \mapsto (X \times Y \to X)$ (@ex:gmor-examples). Cho $f \colon \mathcal{F} \to \mathcal{E}$ là một cấu xạ hình học. Một *ánh xạ trên* $\mathcal{E}$ từ $f$ đến $\pi_X$ là một cặp $(g, \gamma)$ gồm một cấu xạ hình học $g \colon \mathcal{F} \to \mathcal{E}/X$ và một đẳng cấu $\gamma \colon g^\ast X^\ast \Rightarrow f^\ast$. Một mũi tên $(g, \gamma) \to (g', \gamma')$ là một phép biến đổi $\alpha \colon g^\ast \Rightarrow g'^\ast$ với $\gamma' \circ \alpha X^\ast = \gamma$. Các ánh xạ và các mũi tên này tạo thành phạm trù $\mathsf{Geom}_{\mathcal{E}}(\mathcal{F}, \mathcal{E}/X)$.

::: proposition prop:gmor-slice-maps (Ánh xạ vào một topos lát cắt) {lean="none: chương này không có liên kết với Lean"}
Phạm trù $\mathsf{Geom}_{\mathcal{E}}(\mathcal{F}, \mathcal{E}/X)$ tương đương với tập $\mathcal{F}(1, f^\ast X)$, xem như một phạm trù chỉ có các mũi tên đồng nhất.
:::

::: proof
Trong $\mathcal{E}/X$, vật cuối là $1_X \colon X \to X$, và đường chéo cho một phần tử toàn cục $\delta \colon 1_X \to X^\ast X$. Mỗi vật $(Y, p)$ là một tích thớ trong $\mathcal{E}/X$:
$$ (Y, p) \cong 1_X \times_{X^\ast X} X^\ast Y , $$ {#eq:gmor-slice-pullback}
theo $\delta$ và $1 \times p \colon X \times Y \to X \times X$. Thật vậy, các cặp $(x, y)$ với $x = p(y)$ tạo thành một bản sao của $Y$.

*Từ ánh xạ đến phần tử.* Gửi $(g, \gamma)$ đến $s = \gamma_X \circ g^\ast(\delta) \colon 1 \to f^\ast X$. Ở đây $g^\ast 1_X = 1$, vì $g^\ast$ là khớp trái.

*Từ phần tử đến ánh xạ.* Với $s \colon 1 \to f^\ast X$, cho $g^\ast(Y, p) = 1 \times_{f^\ast X} f^\ast Y$, kéo lùi của $f^\ast p$ theo $s$. Nó bảo toàn các giới hạn hữu hạn, vì $f^\ast$ bảo toàn chúng và các giới hạn giao hoán với các giới hạn. Các đối giới hạn trong $\mathcal{E}/X$ được lập trong $\mathcal{E}$, $f^\ast$ bảo toàn chúng, và phép kéo lùi theo $s$ bảo toàn chúng, vì nó có một liên hợp phải (@thm:etop-pullback-functor). Topos lát cắt $\mathcal{E}/X$ là một topos Grothendieck (@thm:gira-slice), nên $g^\ast$ có một liên hợp phải (@cor:gira-adjoint). Hơn nữa, $g^\ast X^\ast Z = 1 \times_{f^\ast X} (f^\ast X \times f^\ast Z) \cong f^\ast Z$, tự nhiên theo $Z$, và điều này cho $\gamma$.

*Các hợp thành.* Bắt đầu từ $s$, ánh xạ $g^\ast(\delta)$ là ánh xạ $1 \to 1 \times_{f^\ast X} (f^\ast X \times f^\ast X) \cong f^\ast X$ có thành phần $s$, nên ta nhận lại $s$. Bắt đầu từ $(g, \gamma)$, áp dụng hàm tử khớp trái $g^\ast$ cho @eq:gmor-slice-pullback và dùng $\gamma$. Điều này cho $g^\ast(Y, p) \cong 1 \times_{f^\ast X} f^\ast Y$, tự nhiên theo $(Y, p)$ và tương thích với $\gamma$.

*Các mũi tên.* Cho $\alpha \colon (g, \gamma) \to (g', \gamma')$. Khi đó $\alpha_{1_X}$ là ánh xạ đồng nhất của $1$, và tính tự nhiên tại $\delta$ cho $\gamma'_X g'^\ast(\delta) = \gamma'_X \alpha_{X^\ast X} g^\ast(\delta) = \gamma_X g^\ast(\delta)$. Vậy mũi tên chỉ có giữa các vật có cùng $s$. Trên các vật $X^\ast Y$, $\alpha$ được xác định bởi $\gamma$ và $\gamma'$. Theo @eq:gmor-slice-pullback và tính tự nhiên, $\alpha$ được xác định trên mọi vật. Vậy có nhiều nhất một mũi tên. Hai vật có cùng $s$ đều đẳng cấu với vật dựng từ $s$, nên đúng một mũi tên nối chúng.
:::

Một cấu xạ hình học $h \colon \mathcal{F} \to \mathcal{E}$ là một **cấu xạ hình học étale** nếu có một vật $X$ và một tương đương $e \colon \mathcal{F} \to \mathcal{E}/X$ với $\pi_X e \cong h$. Với một đồng phôi địa phương $q \colon Y \to Z$ giữa các không gian, $\mathsf{Sh}(Y) \to \mathsf{Sh}(Z)$ là étale, với vật là bó các lát cắt của $q$. @ex:gira-double-cover-slice chứng minh điều này cho phủ kép của đường tròn. Ta không chứng minh trường hợp tổng quát [@maclanemoerdijk1992], và không có gì ở phần sau dựa vào nó. Với $\mathcal{F} = \mathsf{Set}$ và một điểm $p$ của $\mathcal{E}$, mệnh đề nói rằng các điểm của $\mathcal{E}/X$ trên $p$ là các phần tử của thớ $X_p$.

## Torsor

Cho $G$ là một nhóm. Như trong Mục 7.6, $\mathsf{PSh}(G)$ là topos các $G$-tập phải. Một hàm tử $G \to \mathcal{E}$ là một vật $T$ với một *tác động trái*: các ánh xạ $g \cdot - \colon T \to T$ với $(g h) \cdot t = g \cdot (h \cdot t)$ và $1 \cdot t = t$. Cho $\Delta G = \coprod_{g \in G} 1$, bó hằng. Vì $\coprod_g T \cong \Delta G \times T$ (@lem:gira-sum-pullback), một tác động trái là một ánh xạ $\Delta G \times T \to T$ thỏa mãn các luật thông thường.

::: definition def:gmor-torsor (Torsor trong topos) {lean="none: chương này không có liên kết với Lean"}
Một **torsor trong topos** $\mathcal{E}$ cho $G$, hay một $G$-torsor trái, là một vật $T$ với một tác động trái của $G$ sao cho $T \to 1$ là một toàn cấu và ánh xạ
$$ m \colon \coprod_{g \in G} T \to T \times T , \qquad m \text{ trên hạng tử } g = (1, g \cdot -) , $$
là một đẳng cấu. Với các ánh xạ tôn trọng tác động, các torsor tạo thành một phạm trù $\mathsf{Tors}_G(\mathcal{E})$.
:::

Vậy $T$ khác rỗng một cách địa phương, và một cách địa phương, hai phần tử sai khác nhau bởi đúng một $g$. Trong $\mathsf{Set}$, một torsor là một tập khác rỗng với một tác động tự do và bắc cầu. *Torsor tầm thường* là $\Delta G$, với $G$ tác động lên chỉ số. Một torsor là tầm thường khi và chỉ khi nó có một phần tử toàn cục (@exr:gmor-torsor-section).

::: theorem thm:gmor-torsors (Torsor phân loại các ánh xạ vào G-tập) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{E} = \mathsf{Sh}(\mathcal{D}, K)$ với một site nhỏ. Khi đó $\mathsf{Geom}(\mathcal{E}, \mathsf{PSh}(G)) \simeq \mathsf{Tors}_G(\mathcal{E})$.
:::

::: proof
Theo @thm:gmor-diaconescu và @thm:gmor-filtering, vế trái tương đương với các hàm tử lọc $G \to \mathcal{E}$ và các phép biến đổi giữa chúng. Một phép biến đổi giữa các hàm tử $G \to \mathcal{E}$ là một ánh xạ tôn trọng tác động. Ta chỉ ra rằng hàm tử $A$ với $A(\ast) = T$ là hàm tử lọc khi và chỉ khi $T$ là một torsor.

(F1) nói rằng $T \to 1$ là một toàn cấu.

(F2) đòi hỏi các ánh xạ $(u \cdot -, u' \cdot -) \colon T \to T \times T$ là toàn cấu đồng thời. Mỗi ánh xạ đó là $(1, u' u^{-1} \cdot -)$ hợp thành với đẳng cấu $u \cdot -$. Vậy (F2) nói rằng các ánh xạ $(1, g \cdot -)$ là toàn cấu đồng thời, tức là $m$ là một toàn cấu.

(F3) đúng với $g = g'$, vì $h = 1$ được phép và $A(1)$ là ánh xạ đồng nhất của bộ cân bằng $T$. Với $g \neq g'$, không có $h$ nào với $g h = g' h$, nên (F3) đòi hỏi họ rỗng là toàn cấu đồng thời lên $\operatorname{Eq}(g \cdot -, g' \cdot -)$. Vậy bộ cân bằng này là $0$. Các tổng trong $\mathcal{E}$ là rời nhau và các tích thớ phân phối với chúng (@lem:gira-sum-pullback). Vậy cặp hạt nhân của $m$ là tổng, lấy trên các cặp $(g, g')$, của các tích thớ của các hạng tử. Tích thớ ứng với $(g, g')$ là $\operatorname{Eq}(g \cdot -, g' \cdot -)$, và nó là $T$ khi $g = g'$. Vậy $m$ là một đơn cấu khi và chỉ khi các bộ cân bằng này là $0$ với $g \neq g'$, tức là khi và chỉ khi (F3) đúng. Một ánh xạ bó vừa là đơn cấu vừa là toàn cấu thì là một đẳng cấu (@cor:shfs-balanced).
:::

Với $\mathcal{E} = \mathsf{Set}$, ta tìm lại điểm duy nhất của $\mathsf{PSh}(G)$ ở Mục 7.6. Với nhóm tầm thường, $\mathsf{PSh}(1) \simeq \mathsf{Set}$, và một torsor là một vật $T$ với $T \to 1$ là một toàn cấu và $T \to T \times T$ là một đẳng cấu, tức là $T \cong 1$. Vậy mỗi topos có đúng một ánh xạ đến $\mathsf{Set}$, như @prop:gmor-to-sets nói.

::: example ex:gmor-circle-torsors (Torsor trên đường tròn)
Cho $G = \mathbb{Z}/2$ và $\mathcal{E} = \mathsf{Sh}(S^1)$. Cho $F$ là bó các lát cắt của phủ kép $p(w) = w^2$ của @ex:gira-double-cover-slice, với tác động $s \mapsto -s$. Trên một cung mở $U \neq S^1$, phủ này là tầm thường, nên hạn chế của $F$ trên $U$ là torsor tầm thường, và với mỗi tập mở $V \subseteq U$, $m$ là một song ánh giữa các lát cắt trên $V$. Các cung phủ $S^1$. Với mỗi tập mở $V$, các lát cắt của cả hai vế của $m$ trên $V$ là các họ tương thích trên các tập $V \cap U$, nên $m$ là một song ánh trên $V$. Do đó $m$ là một đẳng cấu, và $F \to 1$ là một toàn cấu. Do đó $F$ là một torsor. Nó không có phần tử toàn cục nào, vì không có căn bậc hai liên tục nào của $w$ trên toàn bộ đường tròn. Vậy $F$ không tầm thường, và $\mathsf{Sh}(S^1)$ có ít nhất hai ánh xạ đến $\mathsf{PSh}(\mathbb{Z}/2)$ không đẳng cấu với nhau. @fig:gmor-torsor vẽ torsor này. Với một nhóm $G$ tổng quát, các torsor trên đường tròn tương ứng với các lớp liên hợp của $G$ (@exr:gmor-circle-conjugacy).
:::

::: figure fig:gmor-torsor {fig=f10-gmor-torsor width=0.9}
Torsor không tầm thường cho $\mathbb{Z}/2$ trên đường tròn. Phủ kép $w \mapsto w^2$ được vẽ như một đường cong đóng chạy hai vòng quanh đường tròn. Trên mỗi cung ngắn có hai lát cắt, bị tác động đổi chỗ cho nhau. Đi một vòng quanh đường tròn thì hai lát cắt đổi chỗ, nên không có lát cắt toàn cục nào. Chương trình đi theo một căn bậc hai của $e^{i\theta}$ trong khi $\theta$ chạy một vòng quanh đường tròn, và kiểm tra rằng nó kết thúc ở căn bậc hai kia.
:::

::: check chk:gmor-torsors
Cho $G = \mathbb{Z}/2$ và $\mathcal{E} = \mathsf{Set}/\{a, b\}$. Mô tả một torsor như một cặp tập có tác động. Sai khác đẳng cấu, có bao nhiêu ánh xạ $\mathcal{E} \to \mathsf{PSh}(G)$?
:::
