---
title: "Không gian vành"
source: content/G13-schemes/01-locally-ringed-spaces/05-lrs-ringed.md
source_hash: "69ffb2ad"
translator: agent
reviewed_by: ""
---

## Định nghĩa

::: definition def:lrs-ringed (Không gian vành)
Một **không gian vành** là một cặp $(X, \mathcal{O}_X)$ gồm một không gian tôpô $X$ và một bó vành $\mathcal{O}_X$ trên $X$. Bó $\mathcal{O}_X$ là **bó cấu trúc** của $X$. Các lát cắt của nó trên $U$ được gọi là các *hàm* trên $U$, và thớ của nó tại $x$ được viết là $\mathcal{O}_{X,x}$.

Một *cấu xạ giữa các không gian vành* $(X, \mathcal{O}_X) \to (Y, \mathcal{O}_Y)$ là một cặp $(f, f^\flat)$ gồm một ánh xạ liên tục $f : X \to Y$ và một cấu xạ giữa các bó vành trên $Y$
$$ f^\flat : \mathcal{O}_Y \to f_\ast\mathcal{O}_X . $$
:::

::: lean def:lrs-ringed
:::

Vậy với mỗi tập mở $V \subseteq Y$ có một đồng cấu vành $f^\flat_V : \mathcal{O}_Y(V) \to \mathcal{O}_X(f^{-1}(V))$, và các đồng cấu này giao hoán với các phép thu hẹp. Ta nghĩ về $f^\flat(h)$ như kéo lùi của $h$ dọc theo $f$. Khi các hàm là các ánh xạ, nó thường là $h \circ f$. Nói chung $f$ không xác định $f^\flat$.

Theo @eq:lrs-stalk-map, cấu xạ $f^\flat$ cho một đồng cấu vành trên các thớ với mỗi $x \in X$,
$$ f^\flat_x : \mathcal{O}_{Y,f(x)} \to \mathcal{O}_{X,x} , \qquad h_{f(x)} \mapsto f^\flat(h)_x . $$ {#eq:lrs-stalk-ring}

Hợp thành của $f : X \to Y$ và $g : Y \to Z$ gồm ánh xạ $g \circ f$ và các đồng cấu $\mathcal{O}_Z(V) \to \mathcal{O}_Y(g^{-1}(V)) \to \mathcal{O}_X(f^{-1}(g^{-1}(V)))$. Trên các thớ, đó là $(g \circ f)^\flat_x = f^\flat_x \circ g^\flat_{f(x)}$. Vậy các không gian vành lập thành một phạm trù. Một cấu xạ là đẳng cấu khi và chỉ khi $f$ là một phép đồng phôi và $f^\flat$ là một đẳng cấu giữa các bó. Ta thường viết $X$ thay cho $(X, \mathcal{O}_X)$ và $f$ thay cho $(f, f^\flat)$.

## Ví dụ

::: example ex:lrs-ringed (Năm không gian vành)
1. *Các hàm liên tục.* Cho $\mathcal{C}_X(U)$ là vành các hàm liên tục $U \to \mathbb{R}$ trên một không gian tôpô $X$. Khi đó $(X, \mathcal{C}_X)$ là một không gian vành. Một ánh xạ liên tục $f : X \to Y$ cho một cấu xạ với $f^\flat(h) = h \circ f$.
2. *Các hàm chính quy.* Mỗi không gian với các hàm của G7 (@def:vspc-space), và do đó mỗi tiền đa tạp, là một không gian vành với bó các hàm chính quy của nó.
3. *Một tập hữu hạn.* Cho $X$ có $n$ điểm, mỗi điểm là mở, và cho $\mathcal{O}_X(U)$ là vành mọi hàm $U \to k$. Các hàm này là hằng địa phương, nên $\mathcal{O}_X = \underline{k}$, và $\Gamma(X, \mathcal{O}_X) = k^n$. Với $n = 2$ và $1 + 1 \ne 0$, đây là giao của parabol với $y = 1$.
4. *Một điểm.* Một bó vành trên một điểm là một vành $A$. Ta được một không gian vành $(\{\ast\}, A)$ với mỗi vành $A$. Với $A = k[\varepsilon]$, đó là điểm kép.
5. *Hai điểm.* Không gian của @ex:lrs-two-point với một đồng cấu vành $R \to K$.
:::

Vành $k \times k$ thuộc về hai điểm trong ví dụ thứ ba, nhưng nó cũng cho một không gian vành có một điểm. Mục tiếp theo loại trừ không gian thứ hai.

::: example ex:lrs-map-from-point (Các cấu xạ từ một điểm)
Cho $P = (\{\ast\}, A)$ và cho $Y$ là một không gian vành. Một cấu xạ $P \to Y$ gồm một điểm $y \in Y$, là ảnh, và các đồng cấu vành tương thích $\mathcal{O}_Y(V) \to A$ với mọi tập mở $V$ chứa $y$. (Với $V$ không chứa $y$, đích là vành không.) Cho các đồng cấu này cũng chính là cho một đồng cấu từ đối giới hạn. Vậy một cấu xạ $P \to Y$ là một điểm $y$ cùng với một đồng cấu vành $\mathcal{O}_{Y,y} \to A$. Với một điểm $Y = (\{\ast\}, B)$, các cấu xạ $P \to Y$ là các đồng cấu vành $B \to A$, theo chiều ngược lại.
:::

## Không gian với các hàm

Trong một không gian với các hàm $X$ trên $k$, một mầm $h_x$ có giá trị $h(x) \in k$, và điều này cho một đồng cấu vành $\mathcal{O}_{X,x} \to k$. Nó là toàn ánh, nhờ có các hàm hằng. Nếu $h(x) \ne 0$ thì theo điều kiện thứ ba của @def:vspc-space, $1/h$ là một hàm chính quy trên tập mở $D(h)$ quanh $x$, nên $h_x$ khả nghịch. Nếu $h(x) = 0$ thì $h_x$ không khả nghịch, vì $h_x g_x = 1$ sẽ cho $0 \cdot g(x) = 1$. Vậy các mầm có giá trị $0$ chính là các phần tử không khả nghịch.

Trong G7, một cấu xạ là một ánh xạ có một tính chất: các hợp thành $h \circ \varphi$ là chính quy. Với các không gian vành, đồng cấu $f^\flat$ là một dữ liệu thêm vào. Hai khái niệm này trùng nhau nếu $f^\flat$ là tuyến tính trên $k$.

::: proposition prop:lrs-functions (Các không gian với các hàm là không gian vành) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $k$ là một trường đóng đại số, và cho $X$ và $Y$ là các không gian với các hàm trên $k$ theo nghĩa của G7.

1. Không gian $X$ cùng với các hàm chính quy của nó là một không gian vành. Một lát cắt của $\mathcal{O}_X$ trên $U$ là một hàm $U \to k$, và nó được xác định bởi các giá trị của nó.
2. Quy tắc $\varphi \mapsto (\varphi, \varphi^*)$, với $\varphi^*(h) = h \circ \varphi$, là một song ánh. Nó đi từ các cấu xạ $X \to Y$ của các không gian với các hàm đến các cấu xạ $(f, f^\flat) : X \to Y$ của các không gian vành mà mọi đồng cấu $f^\flat_V$ là $k$-tuyến tính.
:::

Phần chứng minh là @exr:lrs-functions.

::: remark rem:lrs-linear (Vì sao cần tính tuyến tính)
Phép liên hợp phức là một tự đẳng cấu của trường $\mathbb{C}$. Cùng với ánh xạ đồng nhất, nó là một cấu xạ giữa các không gian vành từ điểm $(\{\ast\}, \mathbb{C})$ đến chính điểm đó. Nó không có dạng $(\varphi, \varphi^*)$, và nó không phải là $\mathbb{C}$-tuyến tính. Trong Chương 4, trường $k$ là một cơ sở, và tính tuyến tính trở thành điều kiện rằng cấu xạ tôn trọng cơ sở đó.
:::

::: check chk:lrs-ringed
1. Các cấu xạ từ $(\{\ast\}, \mathbb{Z})$ đến $(\{\ast\}, \mathbb{Q})$ là gì, và các cấu xạ theo chiều kia là gì?
2. Cho $X$ là một tập hữu hạn với tôpô rời rạc và $\mathcal{O}_X = \underline{k}$. Vành $\mathcal{O}_{X,x}$ là gì?
3. Hãy nêu hai cấu xạ khác nhau giữa các không gian vành có cùng ánh xạ liên tục.
:::
