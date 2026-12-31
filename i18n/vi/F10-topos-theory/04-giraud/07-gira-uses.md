---
title: "Những ứng dụng đầu tiên"
source: content/F10-topos-theory/04-giraud/07-gira-uses.md
source_hash: "99b67cf6"
translator: agent
reviewed_by: ""
---

Định lý Giraud cho hai kiểu kết quả. Một số kết quả chỉ dùng năm điều kiện, không cần site. Các kết quả khác dùng một site và dựng một site mới từ nó. Mục này cho một kết quả của mỗi kiểu, và một kết quả thứ ba kết hợp cả hai.

## Các liên hợp từ các đối giới hạn

Năm điều kiện cho các giả thiết của định lý hàm tử liên hợp đặc biệt (@thm:aft-special) đối với phạm trù đối. Trong mục này $\mathcal{E}$ là một topos Grothendieck.

::: corollary cor:gira-representable (Các hàm tử biểu diễn được trên một topos) {lean="none: chương này không có liên kết với Lean"}
Một hàm tử $H \colon \mathcal{E}^{\mathrm{op}} \to \mathsf{Set}$ là biểu diễn được khi và chỉ khi nó gửi các đối giới hạn nhỏ của $\mathcal{E}$ đến các giới hạn của $\mathsf{Set}$.
:::

::: proof
Nếu $H \cong \mathcal{E}(-, Y)$, thì $H$ gửi một đối giới hạn đến một giới hạn, theo định nghĩa của đối giới hạn. Ngược lại, cho $\mathcal{D} = \mathcal{E}^{\mathrm{op}}$. Nó là đầy đủ, vì $\mathcal{E}$ có các đối giới hạn nhỏ (@prop:shfs-limits-colimits). Nó là lũy thừa tốt, vì các thương của mỗi vật của $\mathcal{E}$ tạo thành một tập (phần 2 của @prop:gira-well-powered). Một tập sinh $\mathcal{G}$ của $\mathcal{E}$ là một tập đối tách của $\mathcal{D}$ (@def:aft-coseparating), vì một tập tách trong $\mathcal{E}$ cũng chính là một tập đối tách trong phạm trù đối. Hàm tử $H \colon \mathcal{D} \to \mathsf{Set}$ bảo toàn các giới hạn. Theo @thm:aft-special nó có một liên hợp trái $K \colon \mathsf{Set} \to \mathcal{D}$. Khi đó
$$ H(X) \cong \mathsf{Set}(1, H X) \cong \mathcal{D}(K 1, X) = \mathcal{E}(X, K 1) , $$
tự nhiên theo $X$. Vậy $H$ được biểu diễn bởi vật $K 1$ của $\mathcal{E}$.
:::

::: corollary cor:gira-adjoint (Các liên hợp phải tồn tại) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{D}$ là một phạm trù nhỏ địa phương, và cho $F \colon \mathcal{E} \to \mathcal{D}$ là một hàm tử. Khi đó $F$ có một liên hợp phải khi và chỉ khi $F$ bảo toàn các đối giới hạn nhỏ.
:::

::: proof
Một liên hợp trái bảo toàn các đối giới hạn, theo đối ngẫu của @thm:adj-preserves-limits. Ngược lại, cho $F$ bảo toàn các đối giới hạn nhỏ. Khi đó $F^{\mathrm{op}} \colon \mathcal{E}^{\mathrm{op}} \to \mathcal{D}^{\mathrm{op}}$ bảo toàn các giới hạn nhỏ. Như trong chứng minh vừa rồi, $\mathcal{E}^{\mathrm{op}}$ là đầy đủ, lũy thừa tốt và có một tập đối tách. Theo @thm:aft-special, $F^{\mathrm{op}}$ có một liên hợp trái $G^{\mathrm{op}}$. Khi đó $G \colon \mathcal{D} \to \mathcal{E}$ là một liên hợp phải của $F$.
:::

Chứng minh không dùng site nào, và liên hợp phải không có công thức nào. SGA 4 chứng minh cả hai hệ quả theo một con đường khác, với tôpô chính tắc trên chính $\mathcal{E}$ [@artingrothendieckverdier1972, Exposé IV, 1.4 và 1.5]. Đây là một ứng dụng. Cho $f \colon X \to Y$ là một ánh xạ trong $\mathcal{E}$. Phép kéo lùi theo $f$ là một hàm tử $f^* \colon \mathcal{E}/Y \to \mathcal{E}/X$. Một đối giới hạn trong một phạm trù lát cắt là đối giới hạn trong $\mathcal{E}$, với ánh xạ cảm sinh đến vật đáy. Vậy $f^*$ bảo toàn các đối giới hạn nhỏ, vì các đối giới hạn trong $\mathcal{E}$ ổn định qua kéo lùi (phần 3 của @prop:shfs-limits-colimits). Phạm trù lát cắt $\mathcal{E}/X$ là một topos Grothendieck theo @thm:gira-slice dưới đây. Vậy @cor:gira-adjoint cho một liên hợp phải $\Pi_f$ của $f^*$, gọi là *tích phụ thuộc* theo $f$. Với $Y = 1$, giá trị của $\Pi_f$ tại phép chiếu $B \times X \to X$ là vật lũy thừa $B^X$ của @prop:shfs-exponential.

## Các phạm trù lát cắt

Một phạm trù lát cắt của một phạm trù tiền bó là một phạm trù tiền bó (@thm:pshf-slice). Điều tương tự đúng cho các bó, với một site các phần tử.

Cho $(\mathcal{C}, J)$ là một site nhỏ, và cho $F$ là một bó. Một mũi tên $(d, y) \to (c, x)$ của $\operatorname{el} F$ là một mũi tên $f \colon d \to c$ sao cho $y = x \cdot f$. Vậy các sàng trên $(c, x)$ trong $\operatorname{el} F$ tương ứng với các sàng trên $c$ trong $\mathcal{C}$, và sự tương ứng này tôn trọng phép kéo lùi. Cho $J_F(c, x)$ là các sàng trên $(c, x)$ tương ứng với các sàng trong $J(c)$. Ba quy tắc của @def:gtop-topology đúng cho $J_F$, vì chúng đúng cho $J$.

::: theorem thm:gira-slice (Các phạm trù lát cắt của một topos) {lean="none: Mathlib có phép tương đương cho các tiền bó dưới tên CategoryTheory.overEquivPresheafCostructuredArrow, và chương này không có liên kết với Lean"}
Cho $F$ là một bó trên một site nhỏ $(\mathcal{C}, J)$. Phép tương đương của @thm:pshf-slice hạn chế thành một phép tương đương
$$ \mathsf{Sh}(\mathcal{C}, J)/F \simeq \mathsf{Sh}(\operatorname{el} F, J_F) . $$
Vậy mỗi phạm trù lát cắt của một topos Grothendieck là một topos Grothendieck.
:::

::: proof
Cho $p \colon X \to F$ là một ánh xạ giữa các tiền bó, và cho $X'(c, x) = p^{-1}(x) \subseteq X(c)$ là các thớ của nó, tức là tiền bó trên $\operatorname{el} F$ của @thm:pshf-slice. Một họ tương thích cho một sàng trên $(c, x)$ trong $X'$ là một họ tương thích $(z_f)$ cho sàng tương ứng $S$ trong $X$, sao cho $p(z_f) = x \cdot f$ với mỗi $f$. Ta chỉ ra rằng $X$ là một bó khi và chỉ khi $X'$ là một bó.

Cho $X$ là một bó, và cho $S \in J(c)$. Một họ tương thích $(z_f)$ trong $X'$ có một phần tử dán $z \in X(c)$. Khi đó $p(z)$ và $x$ đều là phần tử dán của họ $(x \cdot f)$ trong $F$, nên $p(z) = x$, vì $F$ là tách. Vậy $z \in X'(c, x)$, và nó là duy nhất, vì $X$ là tách.

Cho $X'$ là một bó, và cho $(z_f)$ là một họ tương thích trong $X$ cho $S \in J(c)$. Họ $(p(z_f))$ là tương thích trong $F$, nên nó có một phần tử dán $x \in F(c)$. Khi đó $(z_f)$ là một họ tương thích trong $X'$ tại $(c, x)$, và nó có một phần tử dán duy nhất $z \in X'(c, x)$. Mỗi phần tử dán $z'$ trong $X$ thỏa mãn $p(z') = x$, theo cùng lập luận, nên $z' = z$.

Vậy phép tương đương $\mathsf{PSh}(\mathcal{C})/F \simeq \mathsf{PSh}(\operatorname{el} F)$ hạn chế về các phạm trù con đầy của các bó. Phạm trù $\operatorname{el} F$ là nhỏ, vì $\mathcal{C}$ là nhỏ và mỗi $F(c)$ là một tập. Với một topos Grothendieck $\mathcal{E} \simeq \mathsf{Sh}(\mathcal{C}, J)$, một phép tương đương mang phạm trù lát cắt trên một vật đến phạm trù lát cắt trên ảnh của vật ấy.
:::

Định lý Giraud cho một chứng minh thứ hai. Phạm trù lát cắt $\mathcal{E}/X$ thỏa mãn (G1) đến (G5), và các vật $c \to X$ với $c \in \mathcal{G}$ sinh ra nó. @exr:gira-slice-epi làm bước cho các toàn cấu. Site của chứng minh thứ hai là phạm trù con đầy của $\mathcal{E}/X$ trên các vật này, và đó là $\operatorname{el} \Phi(X)$.

::: example ex:gira-double-cover-slice (Phạm trù lát cắt trên một phủ kép)
Cho $X = S^1$, và cho $F$ là bó các lát cắt của phủ kép $p \colon E \to S^1$, $p(w) = w^2$, với $E = S^1$. Một vật của $\operatorname{el} F$ là một cặp $(U, s)$ gồm một tập mở $U$ và một ánh xạ liên tục $s \colon U \to E$ sao cho $p s = 1_U$. Vì $p$ là một đồng phôi địa phương, ảnh $s(U)$ là mở trong $E$, và $s$ là một phép đồng phôi lên ảnh ấy. Cặp $(U, s)$ được xác định bởi $s(U)$, và $(V, t) \to (U, s)$ tồn tại khi và chỉ khi $t(V) \subseteq s(U)$. Vậy $\operatorname{el} F$ là tập sắp thứ tự bộ phận các tập mở $s(U)$, một tập sắp thứ tự bộ phận con đầy của $\mathsf{Open}(E)$.

Các tập mở này tạo thành một cơ sở của $E$, vì mỗi điểm có một lân cận mở mà trên đó $p$ là đơn ánh. Một sàng trên $(U, s)$ phủ đối với $J_F$ khi và chỉ khi các ảnh phủ $s(U)$. Theo @thm:shfs-comparison cho một cơ sở của $E$, ta được
$$ \mathsf{Sh}(S^1)/F \simeq \mathsf{Sh}(\operatorname{el} F, J_F) \simeq \mathsf{Sh}(E) . $$
Vậy một bó trên $F$ cũng chính là một bó trên đường tròn $E$, không gian chạy hai vòng quanh $S^1$. @fig:gira-slice cho thấy hai vật của $\operatorname{el} F$.
:::

::: figure fig:gira-slice {fig=f10-gira-slice width=0.95}
Phạm trù lát cắt trên phủ kép $p(w) = w^2$ của đường tròn. Bên trái: một cung $U$ của $S^1$ và hai cung nâng $s(U)$ và $s'(U)$ của nó trong phủ $E$. Phủ được vẽ như một đường cong chạy hai vòng quanh đường tròn đáy và tự cắt một lần. Bên phải: hai vật $(U, s)$ và $(U, s')$ của $\operatorname{el} F$ dưới dạng các tập mở của $E$. Chương trình lấy mẫu $U$ tại $60$ điểm và kiểm tra rằng hai cung nâng rời nhau và rằng $p$ ánh xạ mỗi cung nâng một cách song ánh lên $U$.
:::

::: check chk:gira-uses
1. Dùng @cor:gira-representable để chỉ ra rằng một topos Grothendieck có một vật cuối, với hàm tử $H$ gửi mỗi vật đến một tập có một phần tử.
2. Hàm tử $X \mapsto X \times X$ từ $\mathsf{Set}$ đến $\mathsf{Set}$ có liên hợp phải không?
3. Với phủ kép tầm thường $E = S^1 \sqcup S^1$, $\mathsf{Sh}(S^1)/F$ là gì?
:::
