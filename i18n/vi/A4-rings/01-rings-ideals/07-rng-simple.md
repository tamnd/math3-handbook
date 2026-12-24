---
title: Iđêan và trường
source: content/A4-rings/01-rings-ideals/07-rng-simple.md
source_hash: "be8caba0"
translator: agent
reviewed_by: ""
---

Một trường có ít iđêan nhất mà một vành có thể có. Nhận xét ngắn này là mối liên hệ đầu tiên giữa các iđêan của một vành và số học của nó, và các chương sau xây dựng trên nó.

## Trường có hai iđêan

::: theorem thm:rng-field-ideals (Nhận biết trường qua các iđêan)
Cho $R$ là một vành giao hoán với $1 \neq 0$. Khi đó $R$ là một trường đúng khi các iđêan duy nhất của nó là $0$ và $R$.
:::

::: proof
Cho $R$ là một trường, và cho $I$ là một iđêan khác không. Khi đó $I$ chứa một $a \neq 0$ nào đó, và phần tử này khả nghịch, nên $I = R$ theo @prop:rng-ideal-test.

Ngược lại, giả sử $0$ và $R$ là các iđêan duy nhất, và cho $a \neq 0$. Iđêan chính $(a)$ chứa $a$, nên nó khác $0$, và do đó $(a) = R$. Vậy $1 \in (a)$, tức là $1 = ba$ với một $b$ nào đó. Vì $R$ giao hoán, $a$ khả nghịch. Vậy mọi phần tử khác không đều khả nghịch, và $R$ là một trường.
:::

::: lean thm:rng-field-ideals
:::

Với $\mathbb{Z}/n$ và $n \geq 2$, định lý khớp với @sec:rng-ideals. Các iđêan của $\mathbb{Z}/n$ tương ứng với các ước của $n$, nên có đúng hai iđêan khi $n$ nguyên tố. Vậy $\mathbb{Z}/n$ là một trường đúng khi $n$ nguyên tố, cũng là điều mà @prop:rng-zn-unit-or-zero-divisor cho.

Cùng chứng minh đó dùng được cho một vành chia $D$ không giao hoán: một iđêan trái, iđêan phải hay iđêan hai phía khác không chứa một phần tử khả nghịch, nên nó là $D$. Chiều ngược lại của chứng minh cần tính giao hoán, như tiểu mục về vành ma trận ở dưới cho thấy.

## Đồng cấu đi ra từ một trường

::: proposition prop:rng-hom-from-field (Đồng cấu từ một trường)
Cho $F$ là một trường và cho $S$ là một vành với $1 \neq 0$. Mọi đồng cấu vành $\varphi : F \to S$ đều đơn ánh.
:::

::: proof
Theo @thm:rng-kernel-ideal, hạt nhân của $\varphi$ là một iđêan của $F$, nên nó là $0$ hoặc $F$ theo @thm:rng-field-ideals. Nó không là $F$, vì $\varphi(1) = 1 \neq 0$ trong $S$. Vậy hạt nhân là $0$, và $\varphi$ đơn ánh theo @prop:hom-injective-kernel.
:::

::: lean prop:rng-hom-from-field
:::

Vậy một đồng cấu từ một trường đặt một bản sao của trường đó bên trong vành đích. Ví dụ, ảnh của một đồng cấu vành $\mathbb{Q} \to S$ là một bản sao của $\mathbb{Q}$. Suy ra không có đồng cấu vành nào từ $\mathbb{Q}$ tới $\mathbb{Z}/n$ với $n \geq 2$: ảnh sẽ có vô hạn phần tử. Một chứng minh trực tiếp cũng ngắn: $n \cdot 1 = 0$ trong $\mathbb{Z}/n$, nhưng $n \cdot 1$ là một phần tử khả nghịch của $\mathbb{Q}$, và một đồng cấu gửi phần tử khả nghịch tới phần tử khả nghịch, trong khi $0$ không khả nghịch. Mệnh đề này là lý do vì sao lý thuyết trường trong A5 nói về các mở rộng $F \subseteq K$ chứ không nói về các ánh xạ $F \to K$.

## Vành ma trận có hai iđêan hai phía

Vành $M_n(F)$ không là một trường với $n \geq 2$, vì nó có ước của không. Nhưng nó không có iđêan hai phía nào ngoài hai iđêan hiển nhiên.

::: proposition prop:rng-matrix-ideals (Các iđêan của một vành ma trận)
Cho $F$ là một trường và cho $n \geq 1$. Các iđêan hai phía duy nhất của $M_n(F)$ là $0$ và $M_n(F)$.
:::

Ý tưởng của chứng minh là di chuyển một phần tử khác không quanh ma trận bằng các ma trận $E_{ij}$ của @eq:rng-matrix-units. Ta trình bày nó với $n = 2$, và @exr:rng-matrix-ideals yêu cầu trường hợp tổng quát.

::: proof
Ta lấy $n = 2$. Cho $I$ là một iđêan khác không của $M_2(F)$, và cho $A \in I$ có một phần tử khác không $A_{kl} = c$. Theo @eq:rng-matrix-units, $E_{ik} A E_{lj} = A_{kl} E_{ij} = cE_{ij}$ với mọi $i$ và $j$. Tích này nằm trong $I$, vì $I$ đóng với phép nhân ở cả hai phía. Nhân với ma trận vô hướng $c^{-1}I_2$, nằm trong $M_2(F)$, để được $E_{ij} \in I$. Khi đó $I_2 = E_{11} + E_{22} \in I$, nên $I = M_2(F)$ theo @prop:rng-ideal-test.
:::

::: lean prop:rng-matrix-ideals
:::

Chứng minh dùng cả hai phía: nhân tử trái $E_{ik}$ chuyển hàng $k$ tới hàng $i$, và nhân tử phải $E_{lj}$ chuyển cột $l$ tới cột $j$. Một iđêan trái chỉ dùng được nhân tử trái, và quả thật $M_2(F)$ có iđêan trái $L$ của @sec:rng-ideals, mà các ma trận của nó có cột thứ hai bằng $0$. Vậy @thm:rng-field-ideals không đúng với các vành không giao hoán: $M_2(F)$ chỉ có hai iđêan hai phía, nhưng nó không là một vành chia. Một vành có đúng hai iđêan hai phía được gọi là vành đơn.

::: example ex:rng-ideals-compared (Ba vành và các iđêan của chúng)
Các vành $\mathbb{Z}$, $\mathbb{Z}/12$ và $\mathbb{Q}$ cho thấy phạm vi của chương. Vành $\mathbb{Z}$ có vô hạn iđêan $n\mathbb{Z}$, mỗi iđêan ứng với một $n \geq 0$, và chỉ có hai phần tử khả nghịch. Vành $\mathbb{Z}/12$ có sáu iđêan, mỗi iđêan ứng với một ước của $12$, bốn phần tử khả nghịch và bảy ước của không. Trường $\mathbb{Q}$ có hai iđêan, và mọi phần tử khác không của nó đều khả nghịch. Ít iđêan hơn thì nhiều phần tử khả nghịch hơn.
:::

::: check chk:rng-simple
1. Vành nào trong các vành $\mathbb{Z}/7$, $\mathbb{Z}/8$, $\mathbb{Z}[i]$ và $\mathbb{R}$ có đúng hai iđêan?
2. Có đồng cấu vành nào $\mathbb{R} \to \mathbb{Z}$ không? Có đồng cấu vành nào $\mathbb{Z}/5 \to \mathbb{Z}/10$ không?
3. Trong $M_2(\mathbb{R})$, chứng tỏ rằng iđêan hai phía sinh bởi $E_{11}$, tập mọi tổng hữu hạn $\sum A_i E_{11} B_i$, chứa $I_2$.
:::
