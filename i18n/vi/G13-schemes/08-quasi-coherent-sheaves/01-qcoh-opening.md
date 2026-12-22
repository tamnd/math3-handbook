---
title: "Một hạng có bước nhảy"
source: content/G13-schemes/08-quasi-coherent-sheaves/01-qcoh-opening.md
source_hash: "9308f676"
translator: agent
reviewed_by: ""
---

## Iđêan của một điểm

Cho $k$ là một trường, $A = k[x, y]$ và $\mathfrak{a} = (x, y)$. Ta xét môđun $\mathfrak{a}$ gần một điểm $P \in \operatorname{Spec} A$. “Gần $P$” có nghĩa là: sau khi ta nghịch đảo các hàm $f$ với $f(P) \ne 0$. Khi lấy giới hạn, ta được môđun $\mathfrak{a}_{\mathfrak{p}}$ trên vành địa phương $A_{\mathfrak{p}}$, trong đó $\mathfrak{p}$ là iđêan nguyên tố của $P$.

Theo bổ đề Nakayama (@prop:lclz-generators), số phần tử sinh ít nhất của $\mathfrak{a}_{\mathfrak{p}}$ là số chiều của một không gian vectơ:
$$ \dim_{\kappa(P)} \mathfrak{a} \otimes_A \kappa(P) = \dim_{\kappa(P)} \mathfrak{a}_{\mathfrak{p}} / \mathfrak{p}\mathfrak{a}_{\mathfrak{p}} . $$ {#eq:qcoh-opening-fibre}
Ta hãy tính số chiều này. Hai phần tử sinh cho một toàn ánh $A^2 \to \mathfrak{a}$ với $(a, b) \mapsto ax + by$. Nếu $ax + by = 0$ thì $y$ là ước của $a$, vì $x$ và $y$ nguyên tố cùng nhau. Vậy $(a, b) = c\,(y, -x)$ với một $c \in A$. Ta đã tìm được một dãy khớp
$$ A \xrightarrow{\ \binom{y}{-x}\ } A^2 \longrightarrow \mathfrak{a} \longrightarrow 0 . $$ {#eq:qcoh-opening-presentation}
Tích tensor với $\kappa(P)$ là khớp phải (@thm:tnsm-right-exact). Vậy $\mathfrak{a} \otimes \kappa(P)$ là đối hạt nhân của ma trận $\binom{y(P)}{-x(P)}$. Ma trận này có hạng $1$ nếu một trong các phần tử của nó khác $0$. Nó có hạng $0$ đúng tại gốc tọa độ. Vậy số chiều trong @eq:qcoh-opening-fibre là $1$ ở ngoài gốc tọa độ và là $2$ tại gốc tọa độ, như trong @fig:qcoh-opening.

Điều gì xảy ra quanh gốc tọa độ? Ở ngoài gốc tọa độ, $\mathfrak{a}$ trông giống như vành: trên $D(x)$ ta có $\mathfrak{a}_x = A_x$, với phần tử sinh $x$, và trên $D(y)$ phần tử $y$ sinh ra môđun. Nhưng không lân cận nào của gốc tọa độ có một phần tử sinh duy nhất. Một phần tử sinh của $\mathfrak{a}_f$, với một $f$ nào đó mà $f(0, 0) \ne 0$, sẽ cho một thớ thặng dư có số chiều nhiều nhất là $1$ tại gốc tọa độ.

::: pitfall pit:qcoh-restriction
Không gian vectơ $\mathfrak{a} \otimes \kappa(P)$ không phải là ảnh của $\mathfrak{a}$ trong $\kappa(P)$. Mọi phần tử của $\mathfrak{a}$ đều triệt tiêu tại gốc tọa độ, nên ảnh này là $0$. Nhưng $\mathfrak{a} \otimes \kappa(0) = \mathfrak{a}/\mathfrak{a}^2$ có cơ sở $x, y$. Thớ thặng dư thuộc về môđun $\mathfrak{a}$, và nó không biết gì về phép bao hàm $\mathfrak{a} \subset A$.
:::

Tương tự, mỗi môđun $M$ trên một vành có một thớ thặng dư $M \otimes \kappa(\mathfrak{p})$ tại mỗi iđêan nguyên tố $\mathfrak{p}$. Nếu số chiều không nhảy, ta chờ đợi một họ các không gian vectơ trông giống như một tích ở gần mỗi điểm. Trên các lược đồ rút gọn, điều này đúng với các môđun hữu hạn sinh (@thm:qcoh-constant-rank). Để nói được điều này cho một lược đồ không afin, trước hết ta cần có bó.

::: check chk:qcoh-opening
1. Tìm số chiều các thớ thặng dư của iđêan $(x, y^2)$ của $k[x, y]$ tại mọi điểm của mặt phẳng.
2. Tìm số chiều các thớ thặng dư của iđêan $(x, xy)$ của $k[x, y]$.
3. Hãy đưa ra một $\mathbb{Z}$-môđun hữu hạn sinh mà thớ thặng dư có số chiều $3$ tại $(2)$, số chiều $1$ tại $(5)$ và số chiều $1$ tại mọi điểm khác.
4. Cho $\mathfrak{a} \ne 0$ là một iđêan của một miền nguyên. Số chiều thớ thặng dư của nó tại điểm tổng quát là bao nhiêu?
:::
