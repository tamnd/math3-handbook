---
title: "Các mảnh mở và phép dán các không gian"
source: content/G13-schemes/01-locally-ringed-spaces/07-lrs-open.md
source_hash: "0125a56b"
translator: agent
reviewed_by: ""
---

## Không gian con mở

Cho $X$ là một không gian vành địa phương và $U \subseteq X$ là một tập mở. Khi đó $(U, \mathcal{O}_X|_U)$ là một không gian vành địa phương có cùng các thớ tại các điểm của $U$. Ta gọi nó là một *không gian con mở* của $X$. Phép bao hàm $j : U \to X$ là một cấu xạ: $j^\flat$ là phép thu hẹp $\mathcal{O}_X(V) \to \mathcal{O}_X(V \cap U)$, và trên các thớ nó là ánh xạ đồng nhất. Ta viết $f|_U$ cho cấu xạ hợp thành $f \circ j$ với một cấu xạ $f : X \to Y$.

Một cấu xạ $f : X \to Y$ với $f(X)$ nằm trong một tập mở $V \subseteq Y$ cũng chính là một cấu xạ $X \to V$. Thật vậy, $f^{-1}(W) = f^{-1}(W \cap V)$ với mỗi tập mở $W \subseteq Y$, nên $f^\flat_W$ là phép thu hẹp lên $W \cap V$ rồi tiếp theo là $f^\flat_{W \cap V}$.

::: proposition prop:lrs-glue-morphisms (Các cấu xạ giữa các không gian dán được với nhau) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X = \bigcup_i U_i$ là một phủ mở của một không gian vành địa phương, và cho $Y$ là một không gian vành địa phương. Cho $f_i : U_i \to Y$ là các cấu xạ sao cho $f_i = f_j$ trên $U_i \cap U_j$ với mọi $i, j$. Khi đó có đúng một cấu xạ $f : X \to Y$ sao cho $f|_{U_i} = f_i$ với mọi $i$.
:::

::: proof
Các ánh xạ $f_i$ cho một ánh xạ $f : X \to Y$. Nó liên tục, vì $f^{-1}(V)$ là hợp của các tập mở $f_i^{-1}(V)$. Cho $h \in \mathcal{O}_Y(V)$. Các hàm $f_i^\flat(h)$ trên các tập $f^{-1}(V) \cap U_i$ trùng nhau trên các phần giao. Vậy có đúng một hàm $f^\flat(h)$ trên $f^{-1}(V)$ thu hẹp thành tất cả chúng. Đây là cách chọn duy nhất có thể, và nó cho các đồng cấu vành giao hoán với các phép thu hẹp. Tại $x \in U_i$ ta có $f^\flat_x = (f_i^\flat)_x$, và đây là một đồng cấu địa phương.
:::

Vậy với $Y$ cố định, quy tắc $U \mapsto \{\text{các cấu xạ } U \to Y\}$ là một bó tập hợp trên $X$.

## Dán các không gian

Một *dữ liệu dán các không gian vành địa phương* gồm

- một không gian vành địa phương $X_i$ với mỗi $i$ trong một tập chỉ số $I$,
- một tập con mở $U_{ij} \subseteq X_i$ với mỗi cặp $(i, j)$, trong đó $U_{ii} = X_i$,
- một đẳng cấu $\varphi_{ij} : U_{ij} \to U_{ji}$ giữa các không gian vành địa phương với mỗi cặp,

sao cho với mọi $i, j, l \in I$
$$ \varphi_{ij}(U_{ij} \cap U_{il}) = U_{ji} \cap U_{jl} \quad \text{và} \quad \varphi_{il} = \varphi_{jl} \circ \varphi_{ij} \ \text{ trên } U_{ij} \cap U_{il} . $$ {#eq:lrs-space-cocycle}
Cũng như đối với các bó, điều kiện thứ hai cho $\varphi_{ii} = \mathrm{id}$ và $\varphi_{ji} = \varphi_{ij}^{-1}$. Điều kiện thứ nhất làm cho cấu xạ hợp thành ở vế phải được xác định.

::: theorem thm:lrs-glue-spaces (Phép dán các không gian vành địa phương) {lean="none: phát biểu dùng phép dán các không gian vành địa phương, mà thư viện này chưa phát biểu"}
Cho $(X_i, U_{ij}, \varphi_{ij})$ là một dữ liệu dán, trong đó @eq:lrs-space-cocycle đúng.

1. Có một không gian vành địa phương $X$ và các cấu xạ $\psi_i : X_i \to X$ với các tính chất sau. Mỗi $\psi_i$ là một đẳng cấu từ $X_i$ đến một không gian con mở của $X$, các tập $\psi_i(X_i)$ phủ $X$, $\psi_i(U_{ij}) = \psi_i(X_i) \cap \psi_j(X_j)$, và $\psi_i = \psi_j \circ \varphi_{ij}$ trên $U_{ij}$.
2. Cho $Y$ là một không gian vành địa phương, và cho $f_i : X_i \to Y$ là các cấu xạ sao cho $f_i = f_j \circ \varphi_{ij}$ trên $U_{ij}$ với mọi $i, j$. Có đúng một cấu xạ $f : X \to Y$ sao cho $f \circ \psi_i = f_i$ với mọi $i$.
3. Không gian $X$ cùng với các $\psi_i$ là duy nhất, sai khác một đẳng cấu duy nhất tôn trọng các $\psi_i$.
:::

::: proof
*Tập hợp.* Trên hợp rời của các $X_i$, cho $x \in X_i$ tương đương với $y \in X_j$ nếu $x \in U_{ij}$ và $y = \varphi_{ij}(x)$. Quan hệ này có tính phản xạ và đối xứng, vì $\varphi_{ii} = \mathrm{id}$ và $\varphi_{ji} = \varphi_{ij}^{-1}$. Để có tính bắc cầu, cho $y = \varphi_{ij}(x)$ và $z = \varphi_{jl}(y)$. Khi đó $y \in U_{ji} \cap U_{jl} = \varphi_{ij}(U_{ij} \cap U_{il})$. Vì $\varphi_{ij}$ là đơn ánh nên $x \in U_{il}$, và $\varphi_{il}(x) = \varphi_{jl}(\varphi_{ij}(x)) = z$. Cho $X$ là tập các lớp, và cho $\psi_i : X_i \to X$ gửi $x$ đến lớp của nó.

Ánh xạ $\psi_i$ là đơn ánh, vì $\varphi_{ii}$ là ánh xạ đồng nhất. Các ảnh phủ $X$. Một lớp thuộc cả $\psi_i(X_i)$ và $\psi_j(X_j)$ khi và chỉ khi nó có một đại diện trong $U_{ij}$, và $\psi_i = \psi_j \circ \varphi_{ij}$ trên $U_{ij}$.

*Tôpô.* Gọi $W \subseteq X$ là mở nếu $\psi_i^{-1}(W)$ là mở trong $X_i$ với mọi $i$. Đây là một tôpô, và các $\psi_i$ liên tục. Với một tập mở $V \subseteq X_i$, tập $\psi_j^{-1}(\psi_i(V)) = \varphi_{ij}(V \cap U_{ij})$ là mở trong $U_{ji}$, và do đó mở trong $X_j$, với mỗi $j$. Vậy $\psi_i(V)$ là mở trong $X$. Do đó $\psi_i$ là một phép đồng phôi từ $X_i$ đến tập mở $X_i' = \psi_i(X_i)$.

*Bó.* Trên $X_i'$ ta có bó vành $\mathcal{O}_i = (\psi_i)_\ast \mathcal{O}_{X_i}$. Trên $X_i' \cap X_j'$, phép kéo lùi các hàm dọc theo $\varphi_{ij}$ là một đẳng cấu bó vành $\theta_{ji} : \mathcal{O}_j \to \mathcal{O}_i$. Phép kéo lùi đảo ngược thứ tự của một phép hợp thành. Vậy $\varphi_{il} = \varphi_{jl} \circ \varphi_{ij}$ cho $\theta_{li} = \theta_{ji} \circ \theta_{lj}$ trên $X_i' \cap X_j' \cap X_l'$. Đây là điều kiện đối chu trình @eq:lrs-cocycle cho các bó $\mathcal{O}_i$. Theo @thm:lrs-glue-sheaves, có một bó vành $\mathcal{O}_X$ trên $X$ với các đẳng cấu $\mathcal{O}_X|_{X_i'} \cong \mathcal{O}_i$ tương thích với các $\theta_{ji}$. Vậy $\psi_i$ là một đẳng cấu không gian vành từ $X_i$ đến $X_i'$, và $\psi_i = \psi_j \circ \varphi_{ij}$ đúng như một đẳng thức giữa các cấu xạ. Mỗi thớ của $\mathcal{O}_X$ đẳng cấu với một thớ của một $\mathcal{O}_{X_i}$ nào đó, nên nó là một vành địa phương.

*Các cấu xạ.* Trong phần 2, các cấu xạ $f_i \circ \psi_i^{-1} : X_i' \to Y$ trùng nhau trên các phần giao, vì $f_i = f_j \circ \varphi_{ij}$. Theo @prop:lrs-glue-morphisms, chúng dán thành đúng một cấu xạ $f$. Lập luận này chỉ dùng các tính chất trong phần 1. Vậy với một không gian khác $X'$ có các tính chất này, có các cấu xạ duy nhất $X \to X'$ và $X' \to X$ tôn trọng các ánh xạ từ các $X_i$. Các cấu xạ hợp thành cũng tôn trọng các ánh xạ này, nên chúng là các cấu xạ đồng nhất.
:::

@fig:lrs-glue cho thấy trường hợp có hai mảnh. Ở đó @eq:lrs-space-cocycle suy ra từ $\varphi_{21} = \varphi_{12}^{-1}$.

::: figure fig:lrs-glue {fig=g13-lrs-glue width=0.95}
Hai không gian vành địa phương với các mảnh mở đẳng cấu, và không gian $X$ thu được khi dán. Một hàm trên $X$ là một cặp hàm $a$ trên $X_1$ và $b$ trên $X_2$ với $a = \varphi_{12}^\flat(b)$ trên $U_{12}$.
:::

## Hai cách dán dọc theo một điểm mở

::: example ex:lrs-disjoint-union (Hợp rời)
Nếu mọi $U_{ij}$ với $i \ne j$ là rỗng thì $X$ là *hợp rời* của các $X_i$, với $\Gamma(X, \mathcal{O}_X) = \prod_i \Gamma(X_i, \mathcal{O}_{X_i})$. Hai bản sao của điểm $(\{\ast\}, k)$ cho tập hữu hạn có hai điểm và vành $k \times k$.
:::

::: example ex:lrs-two-gluings (Ba điểm, hai không gian)
Cho $X_1 = \{s_1, \eta_1\}$ là không gian của @ex:lrs-two-point ứng với vành $R_1 \subseteq k(t)$ gồm các hàm hữu tỉ xác định tại $t = 0$. Cho $X_2 = \{s_2, \eta_2\}$ là một bản sao thứ hai với $R_2 \subseteq k(u)$ và $u = 0$. Các mảnh mở là $U_{12} = \{\eta_1\}$ và $U_{21} = \{\eta_2\}$. Một đẳng cấu giữa chúng là một đẳng cấu trường $k(u) \to k(t)$. Trong cả hai trường hợp dưới đây, không gian thu được khi dán có hai điểm đóng $s_1$, $s_2$ và một điểm mở $\eta$.

1. *Lấy $u \mapsto t$.* Một hàm toàn cục là một cặp $(a, b)$ với $a = b$ trong $k(t)$. Vậy $\Gamma(X, \mathcal{O}_X) = R_1$, và mọi hàm có cùng một giá trị tại $s_1$ và tại $s_2$.
2. *Lấy $u \mapsto 1/t$.* Một hàm toàn cục là một hàm hữu tỉ $a(t)$ xác định tại $t = 0$ sao cho $a(1/u)$ xác định tại $u = 0$. Chẳng hạn, $1/(1 + t)$ có giá trị $1$ tại $s_1$ và $0$ tại $s_2$.

Hai không gian này có các không gian tôpô đồng phôi và các thớ đẳng cấu. Nhưng chúng không đẳng cấu với nhau, vì chỉ trong không gian thứ hai một hàm toàn cục mới có thể nhận các giá trị $1$ và $0$ tại hai điểm đóng. Chương 3 dán các đường thẳng theo cùng hai cách này, để được đường thẳng có hai gốc và đường thẳng xạ ảnh.
:::

::: check chk:lrs-open
1. Trong chứng minh của @thm:lrs-glue-spaces, ta dùng ở đâu việc mỗi $U_{ij}$ là mở trong $X_i$?
2. Cho $X$ được dán từ $X_1$ và $X_2$ dọc theo $U_{12} \cong U_{21}$. Viết $\Gamma(X, \mathcal{O}_X)$ như hạt nhân của một đồng cấu nhóm abel.
3. Lấy ba mảnh $X_1 = X_2 = X_3$, mỗi mảnh là một điểm với vành $\mathbb{C}$, và $U_{ij} = X_i$ với mọi $i, j$. Cho $\varphi_{12}^\flat$ và $\varphi_{23}^\flat$ là phép liên hợp phức. Khi đó $\varphi_{13}^\flat$ phải là gì?
:::
