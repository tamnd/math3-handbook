---
title: "Các vật acyclic"
source: content/A10-homological-algebra/04-derived-functors/04-drvf-acyclic.md
source_hash: "9a8a53b7"
translator: agent
reviewed_by: ""
---

## Dịch chuyển bậc

Các giải thức nội xạ thuận tiện cho chứng minh và bất tiện cho tính toán. Một nhóm abel nội xạ như $\mathbb{Q}$ hay $\mathbb{Q}/\mathbb{Z}$ còn nhỏ, nhưng trên một vành nhóm hoặc với các bó, các vật nội xạ là lớn. Ta cần ít hơn tính nội xạ.

::: definition def:drvf-acyclic (Vật acyclic) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $\mathcal{A}$ có đủ vật nội xạ, và cho $F\colon \mathcal{A} \to \mathcal{B}$ khớp trái. Một vật $Q$ của $\mathcal{A}$ là một **vật acyclic đối với một hàm tử** $F$, hay $F$-acyclic, khi $R^iF(Q) = 0$ với mọi $i > 0$.
:::

Các vật nội xạ là acyclic đối với mọi $F$. Nếu $0 \to A \to Q \to C \to 0$ là khớp và $Q$ là $F$-acyclic, thì cứ ba số hạng của @eq:drvf-long có một số hạng là $0$ ở các bậc dương. Vậy $R^iF(C) \cong R^{i+1}F(A)$ với $i \geq 1$, và $R^1F(A)$ là đối hạt nhân của $F(Q) \to F(C)$. Ta lặp lại điều này và hạ bậc từng bước. Phương pháp này gọi là **dịch chuyển số chiều**.

::: proposition prop:drvf-shifting (Dịch chuyển số chiều) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $n \geq 1$, và cho $0 \to A \to Q^0 \to \cdots \to Q^{n-1} \to C \to 0$ là khớp với các vật $F$-acyclic $Q^0, \dots, Q^{n-1}$. Khi đó $R^iF(C) \cong R^{i+n}F(A)$ với mọi $i \geq 1$, và $R^nF(A)$ đẳng cấu với đối hạt nhân của $F(Q^{n-1}) \to F(C)$.
:::

@exr:drvf-shifting yêu cầu chứng minh. @fig:drvf-shifting cho thấy cách cắt thành các dãy khớp ngắn mà chứng minh dựa vào.

::: figure fig:drvf-shifting {fig=a10-drvf-shifting width=0.95}
Một dãy khớp dài với các số hạng acyclic $Q^j$, được cắt thành các dãy khớp ngắn. Mỗi nhát cắt nâng hoặc hạ bậc đi một: $R^3F(A)$ là $R^2F(C^1)$, và nhóm này là $R^1F(C^2)$.
:::

## Mọi giải thức acyclic đều dùng được

::: lemma lem:drvf-acyclic-complex (Phức acyclic gồm các vật acyclic) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $C$ là một phức acyclic bị chặn dưới, với các số hạng $C^i$ là $F$-acyclic. Khi đó $F(C)$ là acyclic.
:::

::: proof
Các dãy $0 \to Z^i(C) \to C^i \to Z^{i+1}(C) \to 0$ là khớp. Với $i$ nhỏ, $Z^i(C) = 0$. Nếu $Z^i(C)$ là $F$-acyclic, thì $Z^{i+1}(C)$ cũng vậy, vì $R^jF(Z^{i+1}(C))$ nằm giữa $R^jF(C^i) = 0$ và $R^{j+1}F(Z^i(C)) = 0$ trong @eq:drvf-long. Vậy mọi $Z^i(C)$ là $F$-acyclic, và $0 \to F(Z^i(C)) \to F(C^i) \to F(Z^{i+1}(C)) \to 0$ là khớp với mọi $i$. Vậy hạt nhân của $F(C^i) \to F(C^{i+1})$ là $F(Z^i(C))$, và nó là ảnh của $F(C^{i-1})$.
:::

::: theorem thm:drvf-acyclic (Các giải thức acyclic tính hàm tử dẫn xuất) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $F$ khớp trái và cho $\mathcal{A}$ có đủ vật nội xạ. Cho $A \to Q$ là một giải thức của $A$ gồm các vật $F$-acyclic, tức là một tựa đẳng cấu với $Q^i = 0$ với $i < 0$ và mọi $Q^i$ là $F$-acyclic. Cho $A \to I$ là một giải thức nội xạ. Mỗi cấu xạ nâng $\varphi\colon Q \to I$ của $1_A$ cảm sinh các đẳng cấu $H^i(F(Q)) \cong H^i(F(I)) = R^iF(A)$ với mọi $i$, và các đẳng cấu này không phụ thuộc vào $\varphi$.
:::

::: proof
Cấu xạ nâng tồn tại, và nó là duy nhất sai khác đồng luân, theo @thm:resl-comparison. Cả hai phức có đối đồng điều là $A$ ở bậc $0$ và $0$ ở các bậc khác, nên $\varphi$ là một tựa đẳng cấu. Theo @cor:lexh-cone-qis, nón của nó là acyclic. Nón này bị chặn dưới, và các số hạng $Q^{i+1} \oplus I^i$ của nó là $F$-acyclic. Theo @lem:drvf-acyclic-complex, $F(\operatorname{cone}(\varphi))$ là acyclic. Phức này là $\operatorname{cone}(F(\varphi))$, vì $F$ là cộng tính. Vậy $F(\varphi)$ là một tựa đẳng cấu.
:::

Các đẳng cấu này là tự nhiên. Một cấu xạ $A \to A'$ nâng lên một cấu xạ $Q \to Q'$ của các giải thức acyclic cho một hình vuông giao hoán, vì cả hai đường đi đến $H^i(F(I'))$ đến từ các cấu xạ $Q \to I'$ đồng luân với nhau.

::: example ex:drvf-acyclic (Một giải thức cho nhóm cấp hai)
Các môđun $E(M)$ của @ex:drvf-c2 là acyclic đối với hàm tử lấy phần tử bất biến. Đơn cấu $A \to E(A)$, $a \mapsto (a, sa)$, có đối hạt nhân $A'$, là nhóm $A$ với $s$ được thay bằng $-s$: gửi $(x, y)$ đến $y - sx$. Vậy $A \to E(A) \to E(A') \to E(A) \to \cdots$ là một giải thức acyclic. Các phần tử bất biến của $E(M)$ là các cặp $(z, z)$, một bản sao của $M$. Vậy phức tính $R^i$ có nhóm $A$ ở mỗi bậc, như trong @eq:drvf-c2-complex.
:::

## Hợp thành với một hàm tử khớp

::: proposition prop:drvf-exact-composite (Hợp thành với một hàm tử khớp) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $F\colon \mathcal{A} \to \mathcal{B}$ khớp trái, và cho $\mathcal{A}$ có đủ vật nội xạ.

1. Nếu $E\colon \mathcal{B} \to \mathcal{C}$ là khớp, thì $R^i(EF) \cong E(R^iF)$ với mọi $i$.
2. Cho $\mathcal{A}'$ có đủ vật nội xạ, và cho $E\colon \mathcal{A}' \to \mathcal{A}$ là khớp và gửi các vật nội xạ đến các vật $F$-acyclic. Khi đó $R^i(FE) \cong (R^iF)E$ với mọi $i$.

Cả hai là đẳng cấu của các $\delta$-hàm tử, và chúng là đồng nhất ở bậc $0$.
:::

::: proof
Một hàm tử khớp giữ các dãy khớp dài và các dãy khớp ngắn. Vậy $E(R^iF)$ và $(R^iF)E$ là các $\delta$-hàm tử, với $EF$ và $FE$ ở bậc $0$. Với $i > 0$, chúng là $0$ trên các vật nội xạ, trong trường hợp thứ hai là theo giả thiết. Vậy chúng là xóa được, và @cor:drvf-universal áp dụng được.
:::

Với phần 2, @prop:resl-adjoint là công cụ thường dùng: một hàm tử $E$ có một liên hợp trái khớp giữ các vật nội xạ. Nếu không hàm tử nào là khớp, các hàm tử dẫn xuất của $F$, $E$ và $FE$ liên hệ với nhau qua một dãy phổ, và đây là chủ đề của Chương 10.

::: check chk:drvf-acyclic
1. Các nhóm abel nào là acyclic đối với $F(M) = \{m : 2m = 0\}$? Cho một nhóm như vậy mà không nội xạ.
2. Dùng $0 \to \mathbb{Z} \to \mathbb{Z}[1/2] \to \mathbb{Z}[1/2]/\mathbb{Z} \to 0$ để tính $R^iF(\mathbb{Z})$ với cùng $F$ đó.
3. Trong @lem:drvf-acyclic-complex, vì sao $C$ phải bị chặn dưới? (Xem @prop:chcx-not-contractible.)
:::
