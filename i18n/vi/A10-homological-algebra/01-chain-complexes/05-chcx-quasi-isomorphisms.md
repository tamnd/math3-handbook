---
title: "Tựa đẳng cấu"
source: content/A10-homological-algebra/01-chain-complexes/05-chcx-quasi-isomorphisms.md
source_hash: "d3da5d0a"
translator: agent
reviewed_by: ""
---

## Định nghĩa

::: definition def:chcx-quasi-isomorphism (Tựa đẳng cấu)
Cho $\mathcal{A}$ là abel. Một cấu xạ phức $f\colon A \to B$ là một **tựa đẳng cấu** khi $H^i(f)$ là một đẳng cấu với mọi $i$.
:::

::: lean def:chcx-quasi-isomorphism
:::

Vậy $C$ là acyclic đúng khi $0 \to C$ là một tựa đẳng cấu. Hai cấu xạ hợp thành được và hợp thành của chúng có tính chất *hai trong ba*: nếu hai trong số đó là tựa đẳng cấu thì cấu xạ thứ ba cũng vậy. Một tương đương đồng luân là một tựa đẳng cấu, vì $H^i$ là một hàm tử trên $\mathsf{K}(\mathcal{A})$. Điều ngược lại không đúng.

::: example ex:chcx-no-inverse (Một tựa đẳng cấu không có nghịch đảo)
Cho $P$ là $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ ở các bậc $-1$ và $0$, và cho $f\colon P \to \mathbb{Z}/2$ là ánh xạ thương ở bậc $0$. Khi đó $H^{-1}(P) = 0$ và $H^0(P) = \mathbb{Z}/2$, nên $f$ là một tựa đẳng cấu. Mỗi đồng cấu $\mathbb{Z}/2 \to \mathbb{Z}$ đều là $0$. Vậy cấu xạ duy nhất $\mathbb{Z}/2 \to P$ là $0$, và $f$ không có nghịch đảo trong $\mathsf{K}(\mathsf{Ab})$. Một tựa đẳng cấu không cho một tựa đẳng cấu theo chiều ngược lại. Hàm tử $- \otimes \mathbb{Z}/2$ gửi $f$ đến một cấu xạ từ $\mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2$ đến $\mathbb{Z}/2$, và cấu xạ này không phải là tựa đẳng cấu.
:::

Phức $P$ là môđun $\mathbb{Z}/2$ ở một dạng khác, với các số hạng tự do. Chương 3 dựng một $P$ như vậy cho mọi môđun.

::: proposition prop:chcx-not-contractible (Một phức acyclic không co rút được) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Phức $C$ của @eq:chcx-periodic, với $C^i = \mathbb{Z}/4$ và $d^i = 2$ với mọi $i \in \mathbb{Z}$, là acyclic và không co rút được.
:::

::: proof
Nó là acyclic theo @sec:chcx-opening. Một đồng luân $s$ gồm các phép nhân với các phần tử $s^i \in \mathbb{Z}/4$. Phương trình $1 = ds + sd$ nói rằng $1 = 2s^i + 2s^{i+1}$ trong $\mathbb{Z}/4$. Vế phải là $0$ hoặc $2$, nên không có nghiệm.
:::

Có một chứng minh thứ hai. Nếu $C$ co rút được thì $C \otimes \mathbb{Z}/2$ cũng vậy, theo @prop:chcx-additive-homotopy. Nhưng đối đồng điều của nó là $\mathbb{Z}/2$ ở mọi bậc. @fig:chcx-periodic cho thấy cả hai phức.

::: figure fig:chcx-periodic {fig=a10-chcx-periodic width=0.95}
Phức $\mathbb{Z}/4$ với mọi ánh xạ là $2$, và ảnh của nó qua $- \otimes \mathbb{Z}/2$. Trên: mỗi ánh xạ gửi $1$ và $3$ đến $2$, và gửi $0$ và $2$ đến $0$, nên hạt nhân $\{0, 2\}$ chính là ảnh. Dưới: mọi ánh xạ đều là $0$, và đối đồng điều là $\mathbb{Z}/2$ ở mỗi bậc.
:::

## Những hàm tử nào giữ các tựa đẳng cấu

::: proposition prop:chcx-exact-functors (Hàm tử khớp) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $F\colon \mathcal{A} \to \mathcal{B}$ là một hàm tử khớp giữa các phạm trù abel. Khi đó $H^i(F(C)) \cong F(H^i(C))$, tự nhiên theo phức $C$, và $F$ giữ các tựa đẳng cấu và các phức acyclic.
:::

::: proof
Một hàm tử khớp giữ các hạt nhân, các đối hạt nhân và các ảnh. Vậy nó gửi $Z^i(C)$, $B^i(C)$ và thương của chúng đến các vật tương ứng của $F(C)$. Các khẳng định về tựa đẳng cấu suy ra từ đó.
:::

Điều ngược lại cũng đúng (@exr:chcx-keeps-qis). Vậy một hàm tử như $- \otimes \mathbb{Z}/2$ hay $\operatorname{Hom}(\mathbb{Z}/2, -)$ phải phá hủy một số tựa đẳng cấu.

Trên hai lớp phức, sự khác biệt này biến mất. Một phức acyclic các không gian vectơ là co rút được (@exr:chcx-vector-spaces), và một phức acyclic bị chặn trên các môđun xạ ảnh cũng vậy (@exr:chcx-bounded-projective). Phức của @prop:chcx-not-contractible có các số hạng tự do trên $\mathbb{Z}/4$, và nó không bị chặn trên. Chương 3 chứng minh rằng một tựa đẳng cấu giữa các phức bị chặn trên các vật xạ ảnh là một tương đương đồng luân. Chương 12 làm cho mọi tựa đẳng cấu đều khả nghịch, trong phạm trù dẫn xuất.

::: check chk:chcx-quasi-isomorphisms
1. Cho $f\colon A \to B$ và $g\colon B \to C$ là các cấu xạ phức sao cho $gf$ và $g$ là tựa đẳng cấu. Vì sao $f$ cũng là tựa đẳng cấu?
2. Cấu xạ từ $\mathbb{Z} \xrightarrow{1} \mathbb{Z}$ đến $0$ có phải là một tương đương đồng luân không?
3. Áp dụng $\operatorname{Hom}(\mathbb{Z}/2, -)$ cho $f$ của @ex:chcx-no-inverse. Kết quả có phải là một tựa đẳng cấu không?
:::
