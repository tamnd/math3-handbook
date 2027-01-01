---
title: "Phép elation và các ma trận có định thức 1"
source: content/G25-incidence-geometry-and-buildings/04-projective-fundamental-theorem/05-fprj-elations.md
source_hash: "01229a93"
translator: agent
reviewed_by: ""
---

Trong mục này, $F$ là một trường, nên ta có định thức. Một phép elation của một không gian có một tâm $C$ và một trục $H$ với $C \in H$ (@def:vebl-central). Bây giờ ta viết các phép elation dưới dạng ma trận. Cho $u \ne 0$ là một cột và $\varphi \ne 0$ là một hàng có độ dài $n + 1$ với $\varphi u = 0$. Khi đó $u\varphi$ là một ma trận vuông, và $(I + u\varphi)x = x + u(\varphi x)$. Một điểm $x$ với $\varphi x = 0$ là bất động, và mỗi điểm khác di chuyển dọc theo đường thẳng qua $[u]$, như @fig:fprj-elation cho thấy trong một mặt phẳng thực.

::: figure fig:fprj-elation {fig=g25-fprj-elation width=0.8}
Phép elation $x \mapsto x + u(\varphi x)$ của $\mathbf{P}^2(\mathbb{R})$, với tâm $C = [u]$ và trục $H$ gồm các điểm với $\varphi x = 0$. Điểm $A$ được biến thành $A'$ trên đường thẳng $CA$. Với một điểm khác $X$, đường thẳng $AX$ cắt $H$ tại $W$, và $X'$ là giao điểm của $CX$ và $A'W$.
:::

Trên một đường thẳng, một tâm và một trục không cho thông tin nào (@pit:vebl-line). Vậy với $n = 1$, ta gọi $\mathbf{P}(I + u\varphi)$ là một phép elation của $\mathbf{P}^1(F)$. Ta viết $E_{ij}$ cho ma trận có $1$ ở vị trí $(i, j)$ và $0$ ở mọi vị trí khác.

::: lemma lem:fprj-sl-generated (Các ma trận sơ cấp sinh ra SL) {lean="none: Mathlib writes each invertible matrix over a field as a product of transvections and a diagonal matrix; the tie waits for Math3/G25/Ch04ProjectiveFundamentalTheorem.lean"}
Cho $F$ là một trường và $m \ge 1$. Nhóm $\mathrm{SL}_m(F)$ gồm các ma trận $m \times m$ có định thức $1$ được sinh bởi các ma trận $I + tE_{ij}$ với $i \ne j$ và $t \in F$.
:::

::: proof
Ma trận $(I + tE_{ij})A$ là $A$ sau khi cộng $t$ lần hàng $j$ vào hàng $i$, và $A(I + tE_{ij})$ là $A$ sau khi cộng $t$ lần cột $i$ vào cột $j$. Các ma trận này có định thức $1$, và $(I + tE_{ij})^{-1} = I - tE_{ij}$. Ta dùng quy nạp theo $m$. Với $m = 1$, nhóm này là $\{I\}$. Cho $m \ge 2$ và $A \in \mathrm{SL}_m(F)$.

Trước hết ta làm cho $a_{11} = 1$. Nếu $a_{i1} = 0$ với mọi $i \ge 2$, thì $a_{11} \ne 0$, và ta cộng hàng $1$ vào hàng $2$. Bây giờ có một $a_{i1}$ với $i \ge 2$ khác $0$. Ta cộng $(1 - a_{11})a_{i1}^{-1}$ lần hàng $i$ vào hàng $1$, và khi đó $a_{11} = 1$. Tiếp theo, ta trừ $a_{i1}$ lần hàng $1$ khỏi hàng $i$ với mỗi $i \ge 2$, và trừ $a_{1j}$ lần cột $1$ khỏi cột $j$ với mỗi $j \ge 2$. Vậy $EAE' = M$, trong đó $E$ và $E'$ là các tích của các ma trận $I + tE_{ij}$, và $M$ có các khối $1$ và $A'$, với $A'$ có cỡ $m - 1$ và định thức $1$. Theo giả thiết quy nạp, $A'$ là một tích của các ma trận $I + tE_{ij}$ cỡ $m - 1$, nên $M$ là một tích của các ma trận $I + tE_{ij}$ với $i, j \ge 2$. Vậy $A = E^{-1}ME'^{-1}$ là một tích của các ma trận như vậy.
:::

Không bước nào chia cho $2$, nên bổ đề này đúng cho $\mathbb{F}_2$ và $\mathbb{F}_3$.

::: theorem thm:fprj-elations (Phép elation và nhóm tuyến tính đặc biệt) {lean="none: this library has not stated it yet"}
Cho $F$ là một trường và $n \ge 1$. Cho $u \ne 0$ là một cột và $\varphi \ne 0$ là một hàng với $\varphi u = 0$, và cho $T = I + u\varphi$.

1. $T$ khả nghịch với $T^{-1} = I - u\varphi$, và $\det T = 1$.
2. Nếu $n \ge 2$, thì $\mathbf{P}(T)$ là một phép elation với tâm $[u]$ và trục $\{[x] : \varphi x = 0\}$. Nếu $n = 1$, thì $[u]$ là điểm bất động duy nhất của $\mathbf{P}(T)$.
3. Nếu $n \ge 2$, thì mỗi phép elation của $\mathbf{P}^n(F)$ là $\mathbf{P}(I + u\varphi)$ với một $u$ và một $\varphi$ như vậy.
4. Các phép elation của $\mathbf{P}^n(F)$ sinh ra ảnh của $\mathrm{SL}_{n+1}(F)$ trong $\mathrm{PGL}_{n+1}(F)$.
:::

::: proof
*Phần 1.* $(I + u\varphi)(I - u\varphi) = I - u(\varphi u)\varphi = I$. Hạt nhân của $\varphi$ có số chiều $n$ và chứa $u$. Lấy một cơ sở $b_1 = u, b_2, \dots, b_n$ của hạt nhân này và một vectơ $b_{n+1}$ với $\varphi b_{n+1} = 1$. Khi đó $Tb_i = b_i$ với $i \le n$ và $Tb_{n+1} = b_{n+1} + u$. Trong cơ sở này, $T$ có ma trận $I + E_{1, n+1}$, nên $\det T = 1$.

*Phần 2.* Các điểm $[x]$ của $H = \{[x] : \varphi x = 0\}$ là bất động, và $[u] \in H$. Mỗi $Tx$ nằm trong không gian sinh bởi $x$ và $u$, nên $\mathbf{P}(T)$ biến mỗi đường thẳng qua $[u]$ lên chính nó. Nếu $\varphi x \ne 0$, thì $x$ và $u$ độc lập, nên $Tx = x + u(\varphi x) \notin [x]$, và $\mathbf{P}(T) \ne 1$. Với $n \ge 2$, điều này chứng tỏ $\mathbf{P}(T)$ thuộc $\Gamma([u], H)$, nên nó là một phép elation. Với $n = 1$, tập $H$ là điểm $[u]$, và mỗi điểm khác di chuyển.

*Phần 3.* Cho $\alpha$ là một phép elation với tâm $C = [u]$ và trục $H = \{[x] : \varphi x = 0\}$, với $\varphi u = 0$ vì $C \in H$. Lấy $A = [x]$ ở ngoài $H$. Theo @lem:vebl-determined, $\alpha(A) \ne A$, vì $\alpha \ne 1$, và $\alpha(A) \ne C$ nằm trên đường thẳng $CA$. Vậy $\alpha(A) = [x + u\lambda]$ với $\lambda \ne 0$. Đặt $\varphi' = \lambda(\varphi x)^{-1}\varphi$. Khi đó $(I + u\varphi')x = x + u\lambda$, và theo phần 2, $\mathbf{P}(I + u\varphi')$ thuộc $\Gamma(C, H)$. Theo @lem:vebl-determined, ánh xạ này là $\alpha$.

*Phần 4.* Theo phần 1, mỗi $I + u\varphi$ thuộc $\mathrm{SL}_{n+1}(F)$. Ngược lại, $I + tE_{ij}$ với $i \ne j$ và $t \ne 0$ là $I + u\varphi$ với $u = te_i$ và $\varphi$ là hàng $e_j^{\mathsf{T}}$, và $\varphi u = 0$. Theo @lem:fprj-sl-generated, các ma trận này sinh ra $\mathrm{SL}_{n+1}(F)$. Với $n \ge 2$, theo các phần 2 và 3, các ánh xạ $\mathbf{P}(I + u\varphi)$ là mọi phép elation, và với $n = 1$, chúng là các phép elation theo định nghĩa.
:::

::: example ex:fprj-elations-three (Các phép elation của đường thẳng trên $\mathbb{F}_3$)
Đường thẳng $\mathbf{P}^1(\mathbb{F}_3)$ có bốn điểm, $\infty = [1 : 0]$ và $[t : 1]$ với $t = 0, 1, 2$. Lấy $u = e_1$ và $\varphi = (0, 1)$. Khi đó $T = I + E_{12}$ biến $[t : 1]$ thành $[t + 1 : 1]$, nên nó cố định $\infty$ và di chuyển $0 \to 1 \to 2 \to 0$. Tổng quát, $(I + u\varphi)^3 = I + 3u\varphi = I$, vì $(u\varphi)^2 = u(\varphi u)\varphi = 0$. Vậy mỗi phép elation cố định một điểm và hoán vị ba điểm còn lại theo một chu trình độ dài $3$. Có bốn cách chọn tâm $[u]$. Với một $u$ cố định, hàng $\varphi$ được xác định sai khác một thừa số, và hai thừa số $1$ và $2$ cho hai phép elation. Vậy có $8$ phép elation, và đây là tám chu trình độ dài $3$ của bốn điểm.

Các chu trình độ dài $3$ sinh ra nhóm thay phiên $A_4$, có $12$ phần tử. Nhóm $\mathrm{PGL}_2(\mathbb{F}_3)$ có $3 \cdot 8 = 24$ phần tử, và chỉ ánh xạ đồng nhất cố định cả bốn điểm, nên nhóm này là nhóm đối xứng $S_4$. Ảnh của $\mathrm{SL}_2(\mathbb{F}_3)$ có $24/2 = 12$ phần tử, vì $-I$ là ma trận vô hướng $\ne I$ duy nhất có định thức $1$. Chương trình xác nhận các số này.
:::

Chương trình cũng đếm các phép elation của một số không gian nhỏ, và kiểm tra phần 4 ở đó.

::: check chk:fprj-elations
1. Hãy viết phép elation của $\mathbf{P}^2(\mathbb{F}_2)$ với tâm $[e_1]$ và trục $x_3 = 0$ biến $[e_3]$ thành $[e_1 + e_3]$ dưới dạng một ma trận $I + u\varphi$.
2. Vì sao $(u\varphi)^2 = 0$?
3. Hãy đếm các phép elation của $\mathbf{P}^2(\mathbb{F}_q)$: có bao nhiêu cặp gồm một tâm và một trục, và mỗi cặp có bao nhiêu phép elation?
:::
