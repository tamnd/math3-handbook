---
title: "R-ma trận"
source: content/F14-monoidal-categories/09-representation-categories/07-rphf-r-matrices.md
source_hash: "05f34445"
translator: agent
reviewed_by: ""
---

Phép đổi chỗ $V \otimes W \to W \otimes V$ là một ánh xạ môđun trên một song đại số $A$ với mọi $V$ và $W$ chỉ khi $\Delta$ là đối giao hoán. Nếu $\Delta$ không đối giao hoán, ta có thể tác động bằng một phần tử của $A \otimes A$ trước khi đổi chỗ. Những phần tử nào cho một phép bện?

## Từ các phần tử đến các phép bện

Gọi $\tau$ là phép đổi chỗ của các không gian vectơ. Với $R = \sum_i a_i \otimes b_i \in A \otimes A$, đặt
$$ R_{12} = R \otimes 1 , \qquad R_{23} = 1 \otimes R , \qquad R_{13} = \sum_i a_i \otimes 1 \otimes b_i , \qquad R_{21} = \sum_i b_i \otimes a_i . $$
Gọi $\Delta^{\mathrm{op}} = \tau \circ \Delta$ là *phép đối nhân ngược*.

::: definition def:rphf-quasitriangular (Song đại số tựa tam giác)
Cho $A$ là một song đại số trên $K$. Một **R-ma trận phổ dụng** cho $A$ là một phần tử khả nghịch $R$ của đại số $A \otimes A$ thỏa mãn
$$ R \, \Delta(a) = \Delta^{\mathrm{op}}(a) \, R \qquad (a \in A) , $$ {#eq:rphf-r-intertwiner}
$$ (\Delta \otimes 1)(R) = R_{13} R_{23} , \qquad (1 \otimes \Delta)(R) = R_{13} R_{12} . $$ {#eq:rphf-r-hexagons}
Một **đại số Hopf tựa tam giác** là một đại số Hopf cùng với một R-ma trận phổ dụng. Nếu thêm vào đó $R_{21} R = 1$ thì đại số Hopf này được gọi là *tam giác*.
:::

Nếu $A$ đối giao hoán thì $R = 1 \otimes 1$ là một R-ma trận phổ dụng. Đẳng thức thứ nhất nói rằng $v \otimes w \mapsto \tau(R(v \otimes w))$ là một ánh xạ môđun. Hai đẳng thức còn lại là các lục giác (@fig:rphf-r-matrix).

::: theorem thm:rphf-braidings (Phép bện là R-ma trận)
Cho $A$ là một song đại số trên $K$. Công thức
$$ c_{V, W}(v \otimes w) = \tau(R (v \otimes w)) $$ {#eq:rphf-r-braiding}
cho một tương ứng một-một giữa các R-ma trận phổ dụng cho $A$ và các phép bện của phạm trù monoidal $\mathsf{Mod}_A$ gồm tất cả các $A$-môđun trái. Phép bện là một phép đối xứng khi và chỉ khi $R_{21} R = 1$.
:::

::: proof
*Từ một phép bện đến $R$.* Cho $c$ là một phép bện và đặt $R = \tau(c_{A, A}(1 \otimes 1)) \in A \otimes A$. Với $v \in V$ và $w \in W$, các ánh xạ $r_v \colon A \to V$, $b \mapsto bv$, và $r_w$ là các ánh xạ môđun. Theo tính tự nhiên,
$$ c_{V, W}(v \otimes w) = (r_w \otimes r_v)(c_{A, A}(1 \otimes 1)) = (r_w \otimes r_v)(\tau(R)) = \tau(R (v \otimes w)) . $$
Vậy $c$ được cho bởi @eq:rphf-r-braiding, và $R$ được xác định bởi $c$.

*Các đẳng thức.* Cho $R$ là một phần tử bất kỳ của $A \otimes A$, và định nghĩa $c$ bởi @eq:rphf-r-braiding. Ánh xạ $c$ là tự nhiên, vì các ánh xạ môđun giao hoán với tác động của $A \otimes A$. Ta so sánh hai vế của mỗi tiên đề.

1. Ánh xạ $c_{V, W}$ là một ánh xạ môđun khi và chỉ khi $\tau(R \, \Delta(a) (v \otimes w)) = \Delta(a) \, \tau(R (v \otimes w))$. Vế phải là $\tau(\Delta^{\mathrm{op}}(a) R (v \otimes w))$. Với $V = W = A$ và $v = w = 1$, ta được @eq:rphf-r-intertwiner, và đẳng thức này là đủ cho mọi $V$ và $W$.
2. Nếu $R$ khả nghịch thì $c_{V, W}$ có ánh xạ ngược $w \otimes v \mapsto R^{-1} (v \otimes w)$. Ngược lại, giả sử tất cả các $c_{V, W}$ là các đẳng cấu môđun. Các ánh xạ ngược là tự nhiên. Vậy với $R' = c_{A, A}^{-1}(1 \otimes 1)$, ta được $c_{V, W}^{-1}(w \otimes v) = R' (v \otimes w)$, như trong bước thứ nhất. Hai hợp thành tại $1 \otimes 1$ cho $R' R = 1$ và $R R' = 1$.
3. Lục giác thứ nhất của @eq:brcr-hexagons là $c_{U, V \otimes W} = (1 \otimes c_{U, W}) (c_{U, V} \otimes 1)$. Lấy $u \otimes v \otimes w$. Vế trái tác động bằng $(1 \otimes \Delta)(R)$ rồi chuyển $u$ đến vị trí cuối cùng. Vế phải tác động bằng $R_{12}$, chuyển $u$ qua $v$, tác động bằng $R$ lên các nhân tử $u$ và $w$, rồi chuyển $u$ qua $w$. Nếu ta thực hiện tất cả các phép chuyển ở cuối thì đây là tác động của $R_{13} R_{12}$ và sau đó là cùng một phép chuyển. Với $u = v = w = 1$ trong $A$, ta thấy lục giác tương đương với $(1 \otimes \Delta)(R) = R_{13} R_{12}$.
4. Lục giác thứ hai là $c_{U \otimes V, W} = (c_{U, W} \otimes 1) (1 \otimes c_{V, W})$. Ở đây $R_{23}$ tác động trước rồi đến $R_{13}$. Vậy lục giác này tương đương với $(\Delta \otimes 1)(R) = R_{13} R_{23}$.

Vậy các phần tử $R$ sao cho $c$ là một phép bện chính là các R-ma trận phổ dụng.

*Tính đối xứng.* Ta có $c_{W, V}(c_{V, W}(v \otimes w)) = \tau(R \, \tau(R (v \otimes w))) = R_{21} R (v \otimes w)$. Kết quả này bằng $v \otimes w$ với mọi $V$, $W$, $v$, $w$ khi và chỉ khi $R_{21} R = 1$.
:::

::: figure fig:rphf-r-matrix {fig=f14-rphf-r-matrix width=0.95}
Bên trái: phép bện là tác động của $R$ theo sau là phép đổi chỗ của các không gian vectơ. Bên phải: lục giác $(1 \otimes \Delta)(R) = R_{13} R_{12}$. Sợi của $U$ gặp $V \otimes W$ qua một hộp, hoặc gặp $V$ trước rồi đến $W$.
:::

::: corollary cor:rphf-yang-baxter (Phương trình Yang-Baxter)
Cho $R$ là một R-ma trận phổ dụng cho một song đại số $A$. Khi đó
$$ R_{12} R_{13} R_{23} = R_{23} R_{13} R_{12} . $$ {#eq:rphf-yang-baxter}
Với mỗi $A$-môđun $V$, nhóm $B_n$ tác động lên $V^{\otimes n}$ bằng các ánh xạ môđun, trong đó $s_i$ tác động như $c_{V, V}$ lên các nhân tử $i$ và $i + 1$.
:::

::: proof
Theo @eq:rphf-r-intertwiner và @eq:rphf-r-hexagons, $R_{12} R_{13} R_{23} = R_{12} (\Delta \otimes 1)(R) = (\Delta^{\mathrm{op}} \otimes 1)(R) R_{12}$. Nếu đổi chỗ hai nhân tử đầu tiên trong $(\Delta \otimes 1)(R) = R_{13} R_{23}$, ta được $(\Delta^{\mathrm{op}} \otimes 1)(R) = R_{23} R_{13}$. Với khẳng định thứ hai, cho $c$ là phép bện của @thm:rphf-braidings. Ta kiểm tra các hệ thức @eq:brcr-braid-relations. Hệ thức thứ nhất là @thm:brcr-yang-baxter cho ba bản sao của $V$. Nếu $|i - j| \geq 2$ thì $s_i$ và $s_j$ tác động lên các nhân tử khác nhau, nên chúng giao hoán.
:::

Vậy mỗi đại số Hopf tựa tam giác cho một biểu diễn của [[braid-group|nhóm bện]] trên mỗi $V^{\otimes n}$. Nếu $R_{21} R = 1$ thì đây là một biểu diễn của nhóm đối xứng. Drinfeld đưa ra các đại số Hopf tựa tam giác trong công trình của ông về nhóm lượng tử [@etingof2015].

## Ví dụ

::: proposition prop:rphf-super (Siêu không gian vectơ từ đại số nhóm)
Giả sử đặc số của $K$ khác 2. Đại số $K[\mathbb{Z}/2]$ với phần tử sinh $g$ có R-ma trận phổ dụng
$$ R = \tfrac{1}{2} (1 \otimes 1 + 1 \otimes g + g \otimes 1 - g \otimes g) , $$ {#eq:rphf-super}
và $R_{21} R = 1$. Phạm trù $\mathsf{Mod}_{K[\mathbb{Z}/2]}$ với phép bện của nó là phạm trù $\mathsf{sVect}_K$ các [[super-vector-space|siêu không gian vectơ]].
:::

::: proof
Một môđun $V$ là tổng của các không gian $V_0$ và $V_1$, trên đó $g$ tác động lần lượt bởi $1$ và $-1$. Đây là sự phân bậc của một siêu không gian vectơ, và tích tensor cộng các bậc. Trên $V_i \otimes W_j$, phần tử $R$ tác động bởi số
$$ \tfrac{1}{2} (1 + (-1)^j + (-1)^i - (-1)^{i + j}) = (-1)^{ij} . $$
Vậy @eq:rphf-r-braiding là $v \otimes w \mapsto (-1)^{ij} w \otimes v$, phép đối xứng của @def:brcr-super. Theo @thm:rphf-braidings, $R$ là một R-ma trận phổ dụng với $R_{21} R = 1$.
:::

Với hai đường thẳng lẻ, phép bện là phép đổi chỗ nhân với $-1$. Chính đại số Hopf này cũng có $R = 1 \otimes 1$, ứng với phép đổi chỗ. Vậy phép bện là một cấu trúc thêm vào, và đại số không xác định nó. @exr:rphf-z2-matrices cho thấy không còn R-ma trận phổ dụng nào khác.

Một R-ma trận không nhất thiết tồn tại. Nếu $K^G$ có một R-ma trận phổ dụng với một nhóm hữu hạn $G$ thì $V \otimes W \cong W \otimes V$ với mọi không gian phân bậc theo $G$, nên $G$ là nhóm abel. Đối với đại số Sweedler, phần tử @eq:rphf-super vẫn là một R-ma trận phổ dụng, nhưng nó không phải là R-ma trận phổ dụng duy nhất. @exr:rphf-sweedler-r tìm ra một họ với một tham số.

::: check chk:rphf-r-matrices
1. Áp dụng $\varepsilon$ vào nhân tử thứ nhất của $(\Delta \otimes 1)(R) = R_{13} R_{23}$. Bạn được kết quả gì về $(\varepsilon \otimes 1)(R)$?
2. Cho $A$ là một song đại số giao hoán có một R-ma trận phổ dụng. Từ đó suy ra điều gì về $\Delta$?
3. Với R-ma trận nào trong hai R-ma trận của $K[\mathbb{Z}/2]$ thì phép chuyển vị của $S_2$ tác động lên $K_- \otimes K_-$ bởi $1$? Ở đây $g$ tác động lên đường thẳng $K_-$ bởi $-1$.
:::
