---
title: Mở rộng vô hướng
source: content/A6-modules/05-tensor-modules/05-tnsm-scalars.md
source_hash: "9a99423d"
translator: agent
reviewed_by: ""
---

## Một môđun trên một vành lớn hơn

Để đọc một ma trận số nguyên modulo $p$, hay một ma trận thực trên $\mathbb{C}$, ta áp dụng một ánh xạ vành $R \to S$ cho các phần tử của ma trận. Tích tensor làm việc này cho mọi môđun.

Cho $\varphi : R \to S$ là một đồng cấu giữa các vành giao hoán. Khi đó $S$ là một $R$-môđun với $r \cdot s = \varphi(r)s$. Với một $R$-môđun $M$ và $s' \in S$, ánh xạ song tuyến tính $(s, m) \mapsto s's \otimes m$ cho một ánh xạ cộng tính $t \mapsto s't$ trên $S \otimes_R M$ (@thm:tnsm-universal). Các tiên đề môđun đúng trên các tensor thuần, và các tensor thuần sinh ra $S \otimes_R M$ (@sec:tnsm-construction), nên chúng đúng ở mọi nơi.

::: definition def:tnsm-extension-of-scalars (Mở rộng vô hướng)
Cho $\varphi : R \to S$ là một đồng cấu giữa các vành giao hoán, và cho $M$ là một $R$-môđun. $S$-môđun $S \otimes_R M$, với $s'(s \otimes m) = s's \otimes m$, là **mở rộng vô hướng** của $M$ dọc theo $\varphi$. Nó cũng được gọi là **đổi vành cơ sở** của $M$ sang $S$. Với một ánh xạ $R$-tuyến tính $f : M \to N$, phép đổi vành cơ sở của $f$ là ánh xạ
$$ \mathrm{id}_S \otimes f : S \otimes_R M \to S \otimes_R N, \qquad s \otimes m \mapsto s \otimes f(m) . $$
:::

::: lean def:tnsm-extension-of-scalars
:::

Ánh xạ $\mathrm{id}_S \otimes f$ là $S$-tuyến tính, vì nó biến $s's \otimes m$ thành $s's \otimes f(m)$. Ánh xạ $m \mapsto 1 \otimes m$ không nhất thiết là đơn ánh: với một nhóm abel hữu hạn $M$, @prop:tnsm-q-torsion cho $\mathbb{Q} \otimes_{\mathbb{Z}} M = 0$.

## Môđun tự do và ma trận

Theo @thm:tnsm-free, phép đổi vành cơ sở biến các môđun tự do thành các môđun tự do cùng hạng:
$$ S \otimes_R R^n \cong S^n, \qquad s \otimes (r_1, \dots, r_n) \mapsto (s\varphi(r_1), \dots, s\varphi(r_n)) . $$ {#eq:tnsm-base-change-free}
Ánh xạ $S$-tuyến tính này biến $1 \otimes e_j$ thành $e_j$, nên các $1 \otimes e_j$ lập thành một cơ sở trên $S$.

Cho $f : R^n \to R^m$ có ma trận $A = [a_{ij}]$. Khi đó
$$ (\mathrm{id}_S \otimes f)(1 \otimes e_j) = 1 \otimes \sum_i a_{ij} e_i = \sum_i \varphi(a_{ij}) (1 \otimes e_i) . $$
Vậy phép đổi vành cơ sở của $f$ có ma trận $\varphi(A) = [\varphi(a_{ij})]$: phép đổi vành cơ sở áp dụng $\varphi$ cho từng phần tử của ma trận. Vì $\varphi$ là một đồng cấu vành nên $\varphi(AB) = \varphi(A)\varphi(B)$ và $\det \varphi(A) = \varphi(\det A)$.

::: example ex:tnsm-base-change-matrix (Một ma trận số nguyên modulo p)
Cho $A = \begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix}$ trên $\mathbb{Z}$. Dạng chuẩn Smith của nó là $\operatorname{diag}(1, 5)$, nên đối hạt nhân của nó là $\mathbb{Z}^2/A\mathbb{Z}^2 \cong \mathbb{Z}/5$. Vì $\det A = 5$ nên phép đổi vành cơ sở của $A$ sang $\mathbb{Q}$, hoặc sang $\mathbb{F}_p$ với $p \neq 5$, là khả nghịch. Trên $\mathbb{F}_5$, hạt nhân được sinh bởi $(1, 3)$, vì $2 + 3$ và $1 + 9$ đều bằng $0$ modulo $5$.

Phép đổi vành cơ sở giữ đối hạt nhân (@thm:tnsm-right-exact): đối hạt nhân của $\varphi(A)$ là $\mathbb{F}_p \otimes \mathbb{Z}/5 \cong \mathbb{Z}/\gcd(p, 5)$ theo @prop:tnsm-cyclic-groups. Nó bằng $\mathbb{F}_5$ khi $p = 5$ và bằng $0$ trong các trường hợp còn lại. Phép đổi vành cơ sở không giữ hạt nhân: $A$ là đơn ánh trên $\mathbb{Z}$, nhưng không là đơn ánh trên $\mathbb{F}_5$.
:::

## Phức hóa

Trên một trường, @def:tnsm-tensor-product trùng với tích tensor của các không gian vectơ (@thm:tp-universal, @thm:tnsm-universal). Vì vậy phức hóa $V_{\mathbb{C}} = \mathbb{C} \otimes_{\mathbb{R}} V$ của A2 (@def:tp-complexification) là phép đổi vành cơ sở dọc theo $\mathbb{R} \to \mathbb{C}$, với quy tắc ma trận của @prop:tp-complex-basis. Chẳng hạn, phép quay $J = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ không có trị riêng thực, nhưng trên $\mathbb{C}$ nó có các vectơ riêng $(1, -i)$ ứng với $i$ và $(1, i)$ ứng với $-i$.

## Số nguyên Gauss modulo p

Các số nguyên Gauss $\mathbb{Z}[i]$ lập thành một $\mathbb{Z}$-môđun tự do với cơ sở $1, i$. Theo @thm:tnsm-quotient,
$$ \mathbb{Z}[i] \otimes_{\mathbb{Z}} \mathbb{Z}/p \cong \mathbb{Z}[i]/p\mathbb{Z}[i] . $$
Theo @eq:tnsm-base-change-free, đây là $\mathbb{F}_p^2$ với mọi số nguyên tố $p$. Với tư cách một vành, nó phụ thuộc vào $p$. Vì $\mathbb{Z}[i] \cong \mathbb{Z}[x]/(x^2 + 1)$ (@ex:rquo-integer-adjoin), lập luận của @ex:rquo-two-steps cho
$$ \mathbb{Z}[i]/(p) \cong \mathbb{F}_p[x]/(x^2 + 1) . $$
Vậy vành này phụ thuộc vào cách $x^2 + 1$ phân tích trên $\mathbb{F}_p$, như @fig:tnsm-scalars cho thấy.

::: example ex:tnsm-gaussian-mod-p (Ba vành trên cùng một không gian vectơ)
1. Với $p = 2$, $x^2 + 1 = (x + 1)^2$. Vậy $1 + i \neq 0$ là một [[nilpotent-element|phần tử lũy linh]]: $(1 + i)^2 = 2i = 0$ (@ex:rquo-f2-not-field).
2. Với $p = 3$, $x^2 + 1$ không có nghiệm trong $\mathbb{F}_3$, nên $\mathbb{Z}[i]/(3) \cong \mathbb{F}_9$ là một trường (@ex:rquo-f9).
3. Với $p = 5$, $x^2 + 1 = (x - 2)(x + 2)$. Theo định lý phần dư Trung Hoa (@thm:rcrt-crt),
$$ \mathbb{Z}[i]/(5) \cong \mathbb{F}_5 \times \mathbb{F}_5, \qquad a + bi \mapsto (a + 2b, \ a - 2b) , $$
trong đó $i$ đi tới các căn bậc hai $2$ và $-2$ của $-1$. Các [[idempotent-element|phần tử lũy đẳng]] $e = 3 + 4i$ và $1 - e = 3 + i$ đi tới $(1, 0)$ và $(0, 1)$.
:::

::: figure fig:tnsm-scalars {fig=a6-tnsm-scalars width=0.9}
Các phần tử $a + bi$ của $\mathbb{Z}[i]/(p)$ với $p = 2, 3, 5$, với $a$ theo chiều ngang và $b$ theo chiều dọc; chấm $0$ là chấm rỗng và các phần tử khả nghịch có màu đen. (a) Phần tử lũy linh $1 + i$. (b) Cả tám phần tử khác không đều khả nghịch, vì $\mathbb{Z}[i]/(3)$ là một trường. (c) Các phần tử khác không không khả nghịch nằm trên các đường thẳng $a + 2b = 0$ và $a - 2b = 0$, là các bội của $1 - e$ và của $e$; $16 = 4 \cdot 4$ chấm còn lại là các phần tử khả nghịch của $\mathbb{F}_5 \times \mathbb{F}_5$.
:::

@sec:tnsm-algebras giải thích tích này, và @sec:tnsm-fields thay $\mathbb{F}_p$ bằng một trường $L$.

::: check chk:tnsm-scalars
1. Hãy tìm phép đổi vành cơ sở của $\mathbb{Z}$-môđun $\mathbb{Z}/6 \oplus \mathbb{Z}$ sang $\mathbb{Q}$ và sang $\mathbb{F}_3$.
2. Với những số nguyên tố $p$ nào thì phép đổi vành cơ sở của $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ sang $\mathbb{F}_p$ là khả nghịch?
3. Trong $\mathbb{Z}[i]/(5)$, hãy tìm ảnh của $2 + i$ và $2 - i$ trong $\mathbb{F}_5 \times \mathbb{F}_5$, và giải thích vì sao tích của chúng bằng $0$.
:::
