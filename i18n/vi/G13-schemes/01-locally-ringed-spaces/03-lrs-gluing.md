---
title: "Dán các bó"
source: content/G13-schemes/01-locally-ringed-spaces/03-lrs-gluing.md
source_hash: "bc98dbbd"
translator: agent
reviewed_by: ""
---

## Các cấu xạ dán được với nhau

Với một tập mở $U \subseteq X$, thu hẹp $\mathcal{F}|_U$ là bó trên $U$ có cùng các lát cắt, $\mathcal{F}|_U(W) = \mathcal{F}(W)$ với $W \subseteq U$ (@ex:shv-images).

::: lemma lem:lrs-glue-maps (Các cấu xạ giữa các bó dán được với nhau) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X = \bigcup_i U_i$ là một phủ mở, và cho $\mathcal{F}$ và $\mathcal{G}$ là các bó trên $X$. Cho $\varphi_i : \mathcal{F}|_{U_i} \to \mathcal{G}|_{U_i}$ là các cấu xạ trùng nhau trên mọi $U_i \cap U_j$. Khi đó có đúng một cấu xạ $\varphi : \mathcal{F} \to \mathcal{G}$ sao cho $\varphi|_{U_i} = \varphi_i$ với mọi $i$. Nếu mọi $\varphi_i$ là đẳng cấu thì $\varphi$ cũng là đẳng cấu.
:::

::: proof
Cho $s \in \mathcal{F}(W)$. Các lát cắt $\varphi_i(s|_{W \cap U_i})$ trùng nhau trên các phần giao. Vậy có đúng một lát cắt $\varphi_W(s) \in \mathcal{G}(W)$ thu hẹp thành tất cả chúng, và không có cách chọn nào khác. Các lát cắt có các thu hẹp bằng nhau lên các tập của một phủ thì bằng nhau, nên các ánh xạ $\varphi_W$ giao hoán với các phép thu hẹp. Với nhóm và vành, chúng là các đồng cấu. Nếu các $\varphi_i$ là các đẳng cấu thì các nghịch đảo của chúng dán thành một nghịch đảo của $\varphi$.
:::

## Dữ liệu dán

Cho $X = \bigcup_{i \in I} U_i$ là một phủ mở. Ta viết $U_{ij} = U_i \cap U_j$ và $U_{ijl} = U_i \cap U_j \cap U_l$.

::: definition def:lrs-gluing-data (Dữ liệu dán các bó) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Một **dữ liệu dán các bó** trên phủ $(U_i)$ gồm một bó $\mathcal{F}_i$ trên $U_i$ với mỗi $i$, và một đẳng cấu $\varphi_{ij} : \mathcal{F}_i|_{U_{ij}} \to \mathcal{F}_j|_{U_{ij}}$ với mỗi cặp $(i, j)$, sao cho
$$ \varphi_{il} = \varphi_{jl} \circ \varphi_{ij} \quad \text{trên } U_{ijl} $$ {#eq:lrs-cocycle}
với mọi $i, j, l \in I$, kể cả khi một số chỉ số bằng nhau. Đây là *điều kiện đối chu trình* (@fig:lrs-cocycle).
:::

Với $i = j = l$, điều kiện trở thành $\varphi_{ii} = \varphi_{ii} \circ \varphi_{ii}$. Vì $\varphi_{ii}$ là một đẳng cấu nên nó là cấu xạ đồng nhất. Với $l = i$, điều kiện khi đó nói rằng $\varphi_{ji} = \varphi_{ij}^{-1}$. Vậy với một phủ gồm hai tập, dữ liệu là một đẳng cấu $\varphi_{12}$, không kèm điều kiện nào. Điều kiện luôn đúng khi $U_{ijl}$ rỗng.

::: figure fig:lrs-cocycle {fig=g13-lrs-cocycle width=0.95}
Điều kiện đối chu trình. Trái: ba tập mở có phần giao chung $U_{123}$. Phải: trên $U_{123}$, đường đi từ $\mathcal{F}_1$ đến $\mathcal{F}_3$ qua $\mathcal{F}_2$ phải cho cùng kết quả với đường đi thẳng.
:::

::: theorem thm:lrs-glue-sheaves (Phép dán các bó) {lean="none: phát biểu dùng phép dán các bó, mà thư viện này chưa phát biểu"}
Cho $(\mathcal{F}_i, \varphi_{ij})$ là một dữ liệu dán các bó tập hợp, bó nhóm abel hay bó vành trên phủ $X = \bigcup_i U_i$.

1. Có một bó $\mathcal{F}$ trên $X$ và các đẳng cấu $\psi_i : \mathcal{F}|_{U_i} \to \mathcal{F}_i$ sao cho $\psi_j = \varphi_{ij} \circ \psi_i$ trên $U_{ij}$ với mọi $i, j$.
2. Nếu $(\mathcal{F}', \psi_i')$ là một cặp khác như vậy thì có đúng một đẳng cấu $\theta : \mathcal{F} \to \mathcal{F}'$ sao cho $\psi_i' \circ \theta = \psi_i$ trên $U_i$ với mọi $i$.
:::

::: proof
*Cách dựng.* Với một tập mở $W$, đặt
$$ \mathcal{F}(W) = \Bigl\{ (s_i) \in \prod_i \mathcal{F}_i(W \cap U_i) : \varphi_{ij}(s_i|_{W \cap U_{ij}}) = s_j|_{W \cap U_{ij}} \text{ với mọi } i, j \Bigr\} , $$ {#eq:lrs-glued}
với phép thu hẹp trong từng thành phần. Đối với nhóm hay vành, đây là một nhóm con hay một vành con của tích.

*Đó là một bó.* Cho $W = \bigcup_a W_a$, và cho các $s^a = (s^a_i)_i \in \mathcal{F}(W_a)$ trùng nhau trên mọi $W_a \cap W_b$. Với một $i$ cố định, có đúng một $s_i \in \mathcal{F}_i(W \cap U_i)$ thu hẹp thành mọi $s^a_i$, vì $\mathcal{F}_i$ là một bó. Hai lát cắt $\varphi_{ij}(s_i)$ và $s_j$ trên $W \cap U_{ij}$ có cùng các thu hẹp lên các tập $W_a \cap U_{ij}$, nên chúng bằng nhau. Do đó $(s_i)$ thuộc $\mathcal{F}(W)$, và nó là phần tử duy nhất có các thu hẹp $s^a$.

*Các đẳng cấu $\psi_i$.* Cố định $i$, cho $W \subseteq U_i$, và cho $\psi_i$ gửi $(s_j)_j$ đến $s_i$. Ánh xạ này là đơn ánh, vì $W \cap U_j = W \cap U_{ij}$ và do đó $s_j = \varphi_{ij}(s_i|_{W \cap U_j})$ với mỗi $j$. Để thấy nó là toàn ánh, lấy $t \in \mathcal{F}_i(W)$ và đặt $s_j = \varphi_{ij}(t|_{W \cap U_j})$ với mỗi $j$. Khi đó $s_i = t$, vì $\varphi_{ii}$ là cấu xạ đồng nhất. Trên $W \cap U_{jl}$, một tập nằm trong $U_{ijl}$, theo @eq:lrs-cocycle ta có
$$ \varphi_{jl}(s_j) = \varphi_{jl}(\varphi_{ij}(t)) = \varphi_{il}(t) = s_l . $$
Vậy $(s_j)$ thuộc $\mathcal{F}(W)$, và $\psi_i$ là một đẳng cấu. Đẳng thức $\psi_j = \varphi_{ij} \circ \psi_i$ chính là điều kiện trong @eq:lrs-glued.

*Tính duy nhất.* Trên $U_i$, cấu xạ $\theta$ phải là $\theta_i = (\psi_i')^{-1} \circ \psi_i$. Trên $U_{ij}$ ta có $\theta_j = (\varphi_{ij} \circ \psi_i')^{-1} \circ (\varphi_{ij} \circ \psi_i) = \theta_i$. Theo @lem:lrs-glue-maps, các $\theta_i$ dán thành đúng một $\theta$, và nó là một đẳng cấu.
:::

Khi không có điều kiện đối chu trình, tập trong @eq:lrs-glued vẫn là một bó, nhưng các ánh xạ $\psi_i$ có thể không phải là toàn ánh. Xét trường hợp nhỏ nhất: cho $X$ là một điểm, $U_1 = U_2 = U_3 = X$ và $\mathcal{F}_i = \mathbb{Z}$, với $\varphi_{12} = \varphi_{23} = 1$ và $\varphi_{13} = -1$. Một họ phải có $s_1 = s_2 = s_3$ và $s_3 = -s_1$, nên chỉ còn lại $0$.

## Hai bó trên một đường tròn

::: example ex:lrs-twisted (Bó hằng và dạng xoắn của nó)
Phủ một đường tròn $X$ bằng hai cung mở $U_1$ và $U_2$. Giao của chúng có hai thành phần $P$ và $Q$. Trên mỗi cung, lấy bó hằng $\underline{\mathbb{Z}}$. Một đẳng cấu $\varphi_{12}$ trên $P \cup Q$ là một dấu trên $P$ và một dấu trên $Q$, vì $P$ và $Q$ liên thông, còn $1$ và $-1$ là các tự đẳng cấu của nhóm $\mathbb{Z}$. Hai trường hợp được vẽ trong @fig:lrs-twisted.

1. Các dấu $+1$ và $+1$ cho bó hằng $\underline{\mathbb{Z}}$ trên đường tròn. Một lát cắt toàn cục là một cặp số nguyên $(m, n)$, với $m$ trên $U_1$ và $n$ trên $U_2$, sao cho $n = m$. Vậy $\Gamma(X, \underline{\mathbb{Z}}) \cong \mathbb{Z}$.
2. Các dấu $+1$ trên $P$ và $-1$ trên $Q$ cho một bó $\mathcal{T}$. Một lát cắt toàn cục là một cặp $(m, n)$ với $n = m$ trên $P$ và $n = -m$ trên $Q$. Vậy $2m = 0$, và lát cắt toàn cục duy nhất của $\mathcal{T}$ là $0$.

Hai bó này đẳng cấu với nhau trên $U_1$ và trên $U_2$, và mọi thớ của chúng là $\mathbb{Z}$. Nhưng chúng không đẳng cấu với nhau, vì các lát cắt toàn cục của chúng khác nhau. Điều này không mâu thuẫn với @thm:shv-stalks-iso: không có cấu xạ $\underline{\mathbb{Z}} \to \mathcal{T}$ nào là song ánh trên mọi thớ.
:::

::: figure fig:lrs-twisted {fig=g13-lrs-twisted width=0.95}
Các tờ $-1$, $0$ và $1$ của hai bó trên một đường tròn. Trái: trong $\underline{\mathbb{Z}}$, mỗi tờ khép kín sau một vòng và là một lát cắt toàn cục. Phải: trong $\mathcal{T}$, tờ $1$ nối tiếp sang tờ $-1$, và hai tờ này khép kín sau hai vòng. Chỉ có tờ $0$ là một lát cắt toàn cục. Đường cong màu lục không bao giờ gặp tờ $0$. Các chỗ cắt nhau là do ta vẽ nó trong mặt phẳng.
:::

## Giá của một lát cắt

::: definition def:lrs-support (Giá của một lát cắt) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $\mathcal{F}$ là một bó nhóm abel và $s \in \mathcal{F}(U)$. Ta gọi **giá của một lát cắt** $s$ là tập $\operatorname{supp} s = \{ x \in U : s_x \ne 0 \}$.
:::

::: proposition prop:lrs-support (Giá là một tập đóng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\mathcal{F}$ là một bó nhóm abel trên $X$ và $s \in \mathcal{F}(U)$. Khi đó $\operatorname{supp} s$ đóng trong $U$, và $U \setminus \operatorname{supp} s$ là tập con mở lớn nhất của $U$ mà trên đó $s$ bằng $0$. Nói riêng, $s = 0$ khi và chỉ khi $\operatorname{supp} s = \varnothing$.
:::

::: proof
Nếu $s_x = 0$ thì $s|_W = 0$ với một tập mở $W$ nào đó có $x \in W \subseteq U$, theo định nghĩa của mầm. Khi đó $s_y = 0$ với mọi $y \in W$, nên $U \setminus \operatorname{supp} s$ là mở. Mọi mầm của $s$ trên tập này bằng $0$, nên $s$ bằng $0$ ở đó theo @prop:shv-germs-equal. Nếu $s$ bằng $0$ trên một tập mở $V \subseteq U$ thì các mầm của nó tại các điểm của $V$ bằng $0$, nên $V$ không giao với giá.
:::

Giá không phải là tập mà trên đó một hàm có các giá trị khác không. Hàm $x$ trên $\mathbb{R}$ bằng $0$ tại gốc tọa độ, nhưng nó không bằng $0$ trên bất kỳ khoảng nào quanh đó. Vậy $\operatorname{supp} x = \mathbb{R}$.

::: check chk:lrs-gluing
1. Phủ đường tròn bằng ba cung sao cho hai cung bất kỳ giao nhau theo một cung và không có điểm nào nằm trong cả ba. Với ba chỉ số khác nhau, @eq:lrs-cocycle cho bao nhiêu điều kiện? Khi nào một cách chọn ba dấu cho một bó đẳng cấu với $\underline{\mathbb{Z}}$?
2. Trong @ex:lrs-twisted, thay $\mathbb{Z}$ bằng một trường $k$ với $1 + 1 \ne 0$. Các lát cắt toàn cục của bó xoắn là gì?
3. Cho $\mathcal{F}$ là bó chọc trời tại điểm $0$ của $\mathbb{R}$ với giá trị $\mathbb{Z}$, và cho $s \in \mathcal{F}(\mathbb{R})$ là $1$. Tập $\operatorname{supp} s$ là gì?
:::
