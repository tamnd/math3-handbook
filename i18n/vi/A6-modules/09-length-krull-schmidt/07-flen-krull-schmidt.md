---
title: Định lý Krull-Schmidt
source: content/A6-modules/09-length-krull-schmidt/07-flen-krull-schmidt.md
source_hash: "c187be14"
translator: agent
reviewed_by: ""
---

## Định lý

Một môđun có độ dài hữu hạn phân tích được thành tổng trực tiếp của các môđun không phân tích được: nếu $M$ không phải là môđun không phân tích được, thì $M = N \oplus K$ với $N, K \neq 0$, và cả hai có độ dài nhỏ hơn theo @cor:flen-length-rules. Câu hỏi là các mảnh này có duy nhất hay không. Xét như các môđun con thì không: $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ là tổng của hai trong ba đường thẳng của nó theo ba cách. Nhưng các mảnh là duy nhất sai khác một đẳng cấu. Đây là **định lý Krull-Schmidt**.

::: theorem thm:flen-krull-schmidt (Krull-Schmidt) {lean="none: định lý Krull-Schmidt không có trong Mathlib"}
Cho $M$ có độ dài hữu hạn.

1. Môđun $M$ là một tổng trực tiếp $M_1 \oplus \dots \oplus M_m$ của các môđun không phân tích được, với $m \geq 0$.
2. Nếu cũng có $M = N_1 \oplus \dots \oplus N_n$ với các $N_j$ không phân tích được, thì $m = n$, và sau khi đổi thứ tự các $N_j$, ta có $M_i \cong N_i$ với mọi $i$.
:::

Chứng minh trao đổi từng hạng tử một (@fig:flen-exchange).

::: lemma lem:flen-exchange (Bổ đề trao đổi) {lean="none: bổ đề trao đổi cần một phép quy nạp dài theo các hạng tử có vành tự đồng cấu địa phương, mà Lean chưa có"}
Cho $M = M_1 \oplus M' = N_1 \oplus \dots \oplus N_n$, trong đó $\operatorname{End}_R(M_1)$ là vành địa phương và mỗi $N_j$ không phân tích được. Khi đó có một $j$ với $M_1 \cong N_j$ và $M = N_j \oplus M'$.
:::

::: proof
Gọi $\pi : M \to M_1$ là phép chiếu dọc theo $M'$, và $q_j : M \to N_j$ là phép chiếu dọc theo các $N_i$ còn lại. Với $x \in M_1$, ta có $x = \pi(x) = \sum_j \pi q_j(x)$. Vậy ánh xạ đồng nhất của $M_1$ là tổng của các ánh xạ $\pi q_j|_{M_1}$, và đây là các tự đồng cấu của $M_1$. Trong một vành địa phương, tổng của các phần tử không khả nghịch là một phần tử không khả nghịch, nên có một $\alpha = \pi q_j |_{M_1}$ là một tự đẳng cấu của $M_1$.

Đặt $\varphi = q_j|_{M_1} : M_1 \to N_j$ và $\psi = \pi|_{N_j} : N_j \to M_1$, nên $\psi\varphi = \alpha$. Khi đó $e = \varphi\alpha^{-1}\psi$ là một lũy đẳng của $\operatorname{End}_R(N_j)$, vì $e^2 = \varphi\alpha^{-1}(\psi\varphi)\alpha^{-1}\psi = e$. Ngoài ra $e\varphi = \varphi \neq 0$, vì $\alpha$ là đơn ánh và $M_1 \neq 0$. Vì $N_j$ không phân tích được, $e = 1$. Vậy $\psi$ là đơn ánh, và nó là toàn ánh vì $\psi(\varphi\alpha^{-1}) = 1$. Vậy $\psi : N_j \to M_1$ là một đẳng cấu.

Nếu $y \in N_j \cap M'$, thì $\psi(y) = \pi(y) = 0$, nên $y = 0$. Nếu $x \in M_1$, thì $x = \psi(y) = \pi(y)$ với một $y \in N_j$ nào đó, và $x = y - (y - \pi(y))$ với $y - \pi(y) \in M'$. Vậy $N_j + M'$ chứa $M_1 + M' = M$, và $M = N_j \oplus M'$.
:::

::: figure fig:flen-exchange {fig=a6-flen-exchange width=0.9}
Bước trao đổi. Phía trên: $M = M_1 \oplus M'$. Phía dưới: $M = N_1 \oplus N_2 \oplus N_3$. Các ánh xạ $\varphi = q_j|_{M_1}$ và $\psi = \pi|_{N_j}$ là các đẳng cấu ngược nhau sai khác tự đẳng cấu $\alpha = \psi\varphi$, ở đây với $j = 2$. Khi đó $N_2$ thế chỗ của $M_1$: $M = N_2 \oplus M'$.
:::

::: proof (Chứng minh @thm:flen-krull-schmidt)
Phần 1 là lập luận ở đầu mục, bằng quy nạp theo $\ell(M)$. Với phần 2, ta dùng quy nạp theo $m$. Nếu $m = 0$, thì $M = 0$, nên $n = 0$. Cho $m \geq 1$, và đặt $M' = M_2 \oplus \dots \oplus M_m$. Môđun $M_1$ có độ dài hữu hạn, nên $\operatorname{End}_R(M_1)$ là vành địa phương theo @thm:flen-local-endomorphisms. Theo @lem:flen-exchange, có một $j$ với $M_1 \cong N_j$ và $M = N_j \oplus M'$. Đánh số lại các $N_i$ sao cho $j = 1$. Khi đó
$$ M' \cong M/N_1 \cong N_2 \oplus \dots \oplus N_n . $$
Gọi $\theta$ là một đẳng cấu như vậy. Khi đó $M' = M_2 \oplus \dots \oplus M_m = \theta(N_2) \oplus \dots \oplus \theta(N_n)$, là hai cách phân tích thành các môđun không phân tích được. Theo giả thiết quy nạp, $m - 1 = n - 1$, và sau khi đổi thứ tự, $M_i \cong \theta(N_i) \cong N_i$ với $i \geq 2$.
:::

Chứng minh của phần 2 chỉ dùng điều kiện mỗi $\operatorname{End}_R(M_i)$ là vành địa phương. Azumaya đã chứng minh định lý ở dạng này, cho cả các tổng trực tiếp vô hạn [@azumaya1950].

::: example ex:flen-t2-columns (Các cột của $T_2(k)$)
Cho $R = T_2(k)$ là vành các ma trận tam giác trên cỡ $2 \times 2$ trên một trường $k$. Phép nhân bên trái tác động lên mỗi cột một cách độc lập. Vậy $R = C_1 \oplus C_2$ như một môđun trái, với $C_1 = kE_{11}$ và $C_2 = kE_{12} + kE_{22}$.

Môđun $C_1$ có số chiều $1$, nên nó là môđun đơn. Trong $C_2$, tích của $\begin{bmatrix} p & q \\ 0 & r \end{bmatrix}$ và $bE_{12} + dE_{22}$ là $(pb + qd)E_{12} + rdE_{22}$. Một đường thẳng $k(bE_{12} + dE_{22})$ là một môđun con chỉ khi $d = 0$, vì $E_{12}$ biến $E_{22}$ thành $E_{12}$. Vậy $kE_{12}$ là môđun con đơn duy nhất của $C_2$. Nếu $C_2 = N \oplus K$ với $N, K \neq 0$, thì $N$ và $K$ có độ dài hữu hạn, nên mỗi môđun chứa một môđun con đơn, và hai môđun con đơn này khác nhau. Vậy $C_2$ không phân tích được, nhưng không phải môđun đơn.

Dãy $R \supset C_2 \supset kE_{12} \supset 0$ cho $\ell(R) = 3$. Trên $kE_{12}$ và trên $C_1$, ma trận tác động qua $p$, còn trên $C_2/kE_{12}$ nó tác động qua $r$. Hai môđun đơn này không đẳng cấu, vì $E_{11}$ tác động lên chúng lần lượt như $1$ và như $0$. Theo @thm:flen-krull-schmidt, mỗi cách tách $R$ thành hai iđêan trái không phân tích được có một hạng tử đẳng cấu với $C_1$ và một hạng tử đẳng cấu với $C_2$. Chẳng hạn $R = k(E_{11} + E_{12}) \oplus C_2$ là một cách tách khác như vậy.
:::

## Môđun trên một miền iđêan chính

::: proposition prop:flen-kx-indecomposable (Các môđun không phân tích được trên một miền iđêan chính) {lean="none: chứng minh cần phân tích nguyên sơ cùng tính duy nhất cho các môđun có độ dài hữu hạn trên một miền iđêan chính, mà Lean chưa có"}
Cho $R$ là một miền iđêan chính không phải là trường. Một môđun $M$ có độ dài hữu hạn là không phân tích được khi và chỉ khi $M \cong R/(p^e)$ với một phần tử nguyên tố $p$ và một $e \geq 1$.
:::

::: proof
Các môđun con của $R/(p^e)$ là các $(p^i)/(p^e)$ với $0 \leq i \leq e$, theo phép tương ứng, vì các iđêan chứa $p^e$ là các $(p^i)$. Chúng tạo thành một dây chuyền, nên hai môđun con khác không giao nhau tại một môđun con khác không, và $R/(p^e)$ không phân tích được.

Ngược lại, $M$ là môđun Noether, nên nó hữu hạn sinh theo @thm:noeth-equivalent. Với một phần tử nguyên tố $p$, dây chuyền $R \supset (p) \supset (p^2) \supset \cdots$ không dừng, nên $R$ có độ dài vô hạn, và $M$ không có hạng tử $R$. Theo @thm:snf-elementary, $M \cong R/(q_1) \oplus \dots \oplus R/(q_l)$ với mỗi $q_i$ là một lũy thừa của một phần tử nguyên tố. Nếu $M$ không phân tích được, thì $l = 1$.
:::

Với $R = \mathbb{Z}$, @thm:flen-krull-schmidt nói rằng các ước sơ cấp của một nhóm abel hữu hạn là duy nhất. Với $R = k[x]$, nó cho tính duy nhất của dạng Jordan. Cho $A$ là một ma trận $n \times n$ trên $k$, và giả sử $\chi_A$ tách thành các nhân tử tuyến tính. Môđun $V_A$ là $k^n$ với $x$ tác động như $A$, và nó có độ dài hữu hạn, vì các môđun con của nó là các không gian con. Các hạng tử không phân tích được của nó là các $k[x]/((x - \lambda)^e)$, và trên mỗi hạng tử đó $x$ tác động bằng một khối Jordan $J_e(\lambda)$ (@thm:canf-jordan). Vậy các khối của $A$ là duy nhất sai khác thứ tự.

::: example ex:flen-jordan-blocks (Hai khối)
Cho $A = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$. Khi đó $V_A \cong k[x]/(x^2) \oplus k[x]/(x - 1)$: hạng tử thứ nhất là bao tuyến tính của $e_2$ và $Ae_2 = e_1$, còn hạng tử thứ hai là bao tuyến tính của $e_3$ (@fig:flen-jordan-blocks). Các vành tự đồng cấu của các hạng tử là $k[x]/(x^2)$ và $k$, cả hai đều là vành địa phương.
:::

::: figure fig:flen-jordan-blocks {fig=a6-flen-jordan-blocks width=0.85}
Ma trận $A$ của @ex:flen-jordan-blocks dưới dạng hai khối Jordan. Khối $J_2(0)$ tác động trên bao tuyến tính của $e_1$ và $e_2$, tức là hạng tử $k[x]/(x^2)$, với $e_2 \mapsto e_1 \mapsto 0$. Khối $J_1(1)$ tác động trên đường thẳng sinh bởi $e_3$, tức là hạng tử $k[x]/(x - 1)$, với $e_3 \mapsto e_3$.
:::

## Khi độ dài không hữu hạn

Khi không có độ dài hữu hạn, các hạng tử có thể không duy nhất. Cho $R = \mathbb{Z}[\sqrt{-5}]$, cho $I = (2, 1 + \sqrt{-5})$ là iđêan của @sec:proj-ideal, và đặt $J = (3, 1 + \sqrt{-5})$.

::: proposition prop:flen-ks-fails (Phân tích duy nhất không đúng trên $\mathbb{Z}[\sqrt{-5}]$) {lean="none: chứng minh cần các phép tính trong vành ℤ[√-5] và một chứng minh rằng một iđêan không chính, một phép tính dài mà Lean chưa có"}
1. Mỗi iđêan khác không của một miền nguyên là một môđun không phân tích được.
2. Ta có $IJ = (1 + \sqrt{-5})$, nên $I \oplus J \cong R \oplus IJ \cong R \oplus R$.
3. Iđêan $I$ không đẳng cấu với $R$. Vậy môđun $R^2$ có hai cách phân tích thành các môđun không phân tích được, $R \oplus R$ và $I \oplus J$, không tương ứng với nhau.
:::

::: proof
Với phần 1, cho $A$ và $B$ là các iđêan khác không, với $a \in A$ và $b \in B$ khác không. Khi đó $ab \neq 0$, và $ab \in A \cap B$. Vậy $A \cap B \neq 0$, và một iđêan không bao giờ là tổng trực tiếp của hai iđêan khác không. Với phần 2, $IJ$ được sinh bởi $6$, $2(1 + \sqrt{-5})$, $3(1 + \sqrt{-5})$ và $(1 + \sqrt{-5})^2 = -4 + 2\sqrt{-5}$. Mỗi phần tử này là một bội của $1 + \sqrt{-5}$, vì $6 = (1 + \sqrt{-5})(1 - \sqrt{-5})$. Ngược lại, $1 + \sqrt{-5} = 3(1 + \sqrt{-5}) - 2(1 + \sqrt{-5}) \in IJ$. Tiếp theo, $3 - 2 = 1$ với $3 \in J$ và $2 \in I$, nên $I + J = R$. Ánh xạ $(a, b) \mapsto a + b$ biến $I \oplus J$ toàn ánh lên $R$, với hạt nhân $\{(x, -x) : x \in I \cap J\} \cong I \cap J$. Vì $I + J = R$, ta có $I \cap J = (I \cap J)(I + J) \subseteq IJ$, và $IJ \subseteq I \cap J$, nên $I \cap J = IJ$. Ánh xạ $r \mapsto (-2r, 3r)$ chẻ dãy này, nên $I \oplus J \cong R \oplus IJ$. Cuối cùng, $IJ \cong R$ qua $r \mapsto r(1 + \sqrt{-5})$. Phần 3 là phần 2 của @thm:proj-ideal-not-free.
:::

@fig:flen-ks-fails cho thấy hai cách phân tích. Môđun $R$ không phân tích được và là môđun Noether, nhưng không phải môđun Artin: $R \supset 2R \supset 4R \supset \cdots$. Vành tự đồng cấu của nó là $R$, không phải vành địa phương, vì $3$ và $-2$ là các phần tử không khả nghịch có tổng bằng $1$. Vậy @lem:flen-exchange không áp dụng được.

::: figure fig:flen-ks-fails {fig=a6-flen-ks-fails width=0.9}
Hai cách phân tích môđun $R^2$ với $R = \mathbb{Z}[\sqrt{-5}]$. Bên trái: $R \oplus R$. Bên phải: $I \oplus J$, với $I = (2, 1 + \sqrt{-5})$ và $J = (3, 1 + \sqrt{-5})$, là các iđêan không chính. Phần giữa cho thấy $I \oplus J \cong R \oplus IJ$ với $IJ = (1 + \sqrt{-5}) \cong R$. Cả bốn hạng tử đều không phân tích được, và $I$ không đẳng cấu với $R$.
:::

::: check chk:flen-krull-schmidt
1. Viết $\mathbb{Z}/12 \oplus \mathbb{Z}/18$ thành tổng của các môđun không phân tích được.
2. Cho $A = \operatorname{diag}(2, 2, 3)$ trên $\mathbb{Q}$. Viết $V_A$ thành tổng của các $\mathbb{Q}[x]$-môđun không phân tích được. Các hạng tử có duy nhất khi xét như các không gian con không?
3. $\mathbb{Z}$-môđun $\mathbb{Z}$ có phải là tổng trực tiếp của hai nhóm con khác không của nó không?
:::
