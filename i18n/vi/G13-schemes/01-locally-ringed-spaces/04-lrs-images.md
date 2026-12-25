---
title: "Chuyển các bó dọc theo một ánh xạ"
source: content/G13-schemes/01-locally-ringed-spaces/04-lrs-images.md
source_hash: "9cad64f0"
translator: agent
reviewed_by: ""
---

## Ảnh trực tiếp và ảnh ngược

Cho ánh xạ liên tục $f : X \to Y$. Ảnh trực tiếp (@def:shv-images) của một bó $\mathcal{F}$ trên $X$ là bó $f_\ast \mathcal{F}$ trên $Y$ với
$$ (f_\ast \mathcal{F})(V) = \mathcal{F}(f^{-1}(V)) . $$
Ảnh ngược $f^{-1}\mathcal{G}$ của một bó $\mathcal{G}$ trên $Y$ là bó hóa của tiền bó $U \mapsto \operatorname{colim}_{V \supseteq f(U)} \mathcal{G}(V)$. Ảnh trực tiếp giữ được cấu trúc nhóm abel hay cấu trúc vành. Ảnh ngược cũng giữ được cấu trúc này, vì các đối giới hạn lọc và phép bó hóa giữ được nó.

Ảnh trực tiếp thì dễ mô tả trên các lát cắt, còn ảnh ngược thì dễ mô tả trên các thớ: theo @eq:shv-inverse-stalk có một đẳng cấu, tự nhiên theo $\mathcal{G}$,
$$ (f^{-1}\mathcal{G})_x \cong \mathcal{G}_{f(x)} \quad \text{với } x \in X . $$ {#eq:lrs-pullback-stalk}
Ảnh ngược mang tại mỗi điểm một bản sao của thớ tại điểm ảnh (@fig:lrs-stalks).

::: figure fig:lrs-stalks {fig=g13-lrs-stalks width=0.9}
Ánh xạ $f(x) = x^2$ từ đường thẳng $X$ đến đường thẳng $Y$. Thớ của $f^{-1}\mathcal{G}$ tại $x$ và tại $-x$ là thớ của $\mathcal{G}$ tại $x^2$. Theo chiều ngược lại, một lát cắt của $f_\ast\mathcal{F}$ trên khoảng $V$ là một lát cắt của $\mathcal{F}$ trên hai khoảng của $f^{-1}(V)$.
:::

Hai hàm tử này là liên hợp (@thm:shv-image-adjunction): một cấu xạ $\beta : \mathcal{G} \to f_\ast\mathcal{F}$ trên $Y$ cũng chính là một cấu xạ $f^{-1}\mathcal{G} \to \mathcal{F}$ trên $X$. Trên các thớ, ta được ánh xạ sau. Cho $x \in X$, và cho $t \in \mathcal{G}(V)$ với $f(x) \in V$. Lát cắt $\beta(t)$ thuộc $\mathcal{F}(f^{-1}(V))$, và $x \in f^{-1}(V)$. Đặt
$$ \beta_x : \mathcal{G}_{f(x)} \to \mathcal{F}_x , \qquad \beta_x(t_{f(x)}) = \beta(t)_x . $$ {#eq:lrs-stalk-map}
Nếu hai lát cắt trùng nhau trên một tập mở $V'$ quanh $f(x)$ thì các ảnh của chúng trùng nhau trên $f^{-1}(V')$, nên $\beta_x$ xác định tốt. Các ánh xạ $\beta_x$ xác định mọi mầm của các lát cắt $\beta(t)$, nên chúng xác định $\beta$.

## Ví dụ về ảnh trực tiếp

::: example ex:lrs-skyscraper (Bó chọc trời như một ảnh trực tiếp)
Cho $i : \{x\} \to X$ là phép bao hàm của một điểm. Một nhóm abel $A$ là một bó trên $\{x\}$, và $(i_\ast A)(U)$ là $A$ nếu $x \in U$ và là $0$ nếu $x \notin U$. Đây là bó chọc trời của @def:shv-skyscraper. Thớ của nó tại $y$ là $A$ nếu mỗi tập mở quanh $y$ chứa $x$, tức là nếu $y$ thuộc bao đóng của $\{x\}$. Trong trường hợp còn lại, thớ là $0$. Nếu $\{x\}$ là đóng thì thớ là $A$ tại $x$ và là $0$ ở mọi điểm khác. Nếu $x$ không đóng thì cái tên này gây hiểu lầm: trên không gian $\{s, \eta\}$ của @ex:lrs-two-point, bó chọc trời tại $\eta$ có thớ $A$ tại cả hai điểm.
:::

::: example ex:lrs-square-map (Hai tờ, một tờ, không tờ nào)
Cho $f : \mathbb{R} \to \mathbb{R}$, $f(x) = x^2$. Ta tìm các thớ của $f_\ast\underline{\mathbb{Z}}$ tại $y$ bằng các khoảng nhỏ $V$ quanh $y$.

- Với $y > 0$, nghịch ảnh của $V$ là hai khoảng, nên thớ là $\mathbb{Z}^2$.
- Với $y = 0$, nghịch ảnh của $(-r^2, r^2)$ chỉ là một khoảng $(-r, r)$, nên thớ là $\mathbb{Z}$.
- Với $y < 0$, nghịch ảnh là rỗng, nên thớ là $0$.

Số bản sao của $\mathbb{Z}$ có bước nhảy tại $y = 0$, nơi hai điểm nhập làm một. Trong @ex:lrs-parabola, một vành đã giữ được số $2$ ở chỗ này.
:::

## Tính khớp

::: proposition prop:lrs-exact (Các ảnh và các dãy khớp) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho ánh xạ liên tục $f : X \to Y$.

1. Hàm tử $f^{-1}$ là khớp trên các bó nhóm abel: nó gửi một dãy khớp các bó trên $Y$ đến một dãy khớp trên $X$.
2. Hàm tử $f_\ast$ là khớp trái: nếu $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}''$ là khớp trên $X$ thì $0 \to f_\ast\mathcal{F}' \to f_\ast\mathcal{F} \to f_\ast\mathcal{F}''$ là khớp trên $Y$. Nói riêng, $\Gamma(X, -)$ là khớp trái.
3. Nếu $f$ là một phép đồng phôi từ $X$ đến một tập con đóng của $Y$ thì $f_\ast$ là khớp. Thớ của $f_\ast\mathcal{F}$ là $\mathcal{F}_x$ tại $f(x)$, và là $0$ tại các điểm nằm ngoài $f(X)$.
:::

::: proof
Một dãy các bó nhóm abel là khớp khi và chỉ khi nó khớp trên mỗi thớ (@thm:shv-abelian).

1. Theo @eq:lrs-pullback-stalk, dãy các thớ của $f^{-1}\mathcal{G}' \to f^{-1}\mathcal{G} \to f^{-1}\mathcal{G}''$ tại $x$ là $\mathcal{G}'_{f(x)} \to \mathcal{G}_{f(x)} \to \mathcal{G}''_{f(x)}$, và dãy này là khớp.
2. Hạt nhân của một cấu xạ các bó có các lát cắt là các hạt nhân trên từng tập mở (@thm:shv-abelian). Vậy tính khớp của $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}''$ nói rằng $0 \to \mathcal{F}'(U) \to \mathcal{F}(U) \to \mathcal{F}''(U)$ là khớp với mỗi tập mở $U \subseteq X$. Các tập $U = f^{-1}(V)$ cho khẳng định về $f_\ast$. Với $\Gamma(X, -)$, ta lấy $Y$ là một điểm.
3. Ta có thể giả sử $X$ là một tập con đóng của $Y$. Nếu $y \notin X$ thì $V = Y \setminus X$ là một tập mở quanh $y$ với $f_\ast\mathcal{F}(V) = \mathcal{F}(\varnothing) = 0$. Vậy thớ tại $y$ là $0$. Nếu $y \in X$ thì các tập mở quanh $y$ trong $X$ là các tập $V \cap X$ với $V$ là một tập mở quanh $y$ trong $Y$, và $f_\ast\mathcal{F}(V) = \mathcal{F}(V \cap X)$. Vậy thớ là $\mathcal{F}_y$. Do đó một dãy khớp vẫn là khớp trên mỗi thớ.
:::

::: example ex:lrs-not-exact (Một ảnh trực tiếp không khớp)
Cho $X = \mathbb{C} \setminus \{0\}$, và cho $f$ là ánh xạ từ $X$ đến một điểm. Khi đó $f_\ast\mathcal{F}$ là nhóm $\Gamma(X, \mathcal{F})$. Theo @prop:shv-exponential, dãy
$$ 0 \to \underline{2 \pi i \mathbb{Z}} \to C(-, \mathbb{C}) \to C(-, \mathbb{C}^\times) \to 0 $$
với ánh xạ $g \mapsto \exp \circ g$ là khớp trên $X$. Sau khi lấy $f_\ast$, ánh xạ cuối không phải là toàn ánh, vì hàm $z$ không có lôgarit liên tục trên $X$.
:::

@exr:lrs-flasque cho một điều kiện đối với $\mathcal{F}'$ để ánh xạ cuối vẫn là toàn ánh.

::: check chk:lrs-images
1. Cho $j : U \to X$ là phép bao hàm của một tập mở. Các thớ của $j^{-1}\mathcal{F}$ là gì? Thớ của $j_\ast\underline{\mathbb{Z}}$ tại $0$ với $U = \mathbb{R} \setminus \{0\}$ trong $X = \mathbb{R}$ là gì?
2. Cho $f$ là một ánh xạ hằng đến điểm đóng $y \in Y$. Mô tả $f_\ast\mathcal{F}$.
3. Vì sao phần 3 của @prop:lrs-exact cần một tập con đóng? Hãy xét phép bao hàm của $\{\eta\}$ trong $\{s, \eta\}$ và thớ tại $s$.
:::
