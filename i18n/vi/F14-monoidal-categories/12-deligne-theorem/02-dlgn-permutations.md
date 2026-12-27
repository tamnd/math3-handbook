---
title: "Hoán vị trên các lũy thừa tensor"
source: content/F14-monoidal-categories/12-deligne-theorem/02-dlgn-permutations.md
source_hash: "1bf8e0a7"
translator: agent
reviewed_by: ""
---

Hãy đổi chỗ hai nhân tử của $K^d \otimes K^d$. Vectơ cơ sở $e_i \otimes e_j$ được giữ nguyên khi và chỉ khi $i = j$. Vậy vết của phép đổi chỗ là $d$, và vết của ánh xạ đồng nhất là $d^2$. Tổng quát, một hoán vị $w$ của $n$ nhân tử giữ nguyên vectơ cơ sở $e_{i_1} \otimes \dots \otimes e_{i_n}$ khi và chỉ khi chỉ số không đổi trên mỗi chu trình của $w$. Vết là lũy thừa của $d$ với số mũ là số chu trình. Điều này có đúng cho một vật không có cơ sở không?

Cho $X$ là một vật của một phạm trù monoidal đối xứng. Các phép đối xứng $\sigma_{X, X}$ ở các vị trí $i$ và $i + 1$ thỏa mãn các hệ thức của các phần tử sinh $s_i$ của $S_n$ (@thm:brcr-symmetric-presentation). Vậy có đúng một đồng cấu từ $S_n$ đến nhóm các tự đẳng cấu của $X^{\otimes n}$ gửi $s_i$ tới phép đối xứng ở các vị trí này. Ta viết đồng cấu ấy là $w \mapsto P_w$. Cấu xạ $P_w$ chuyển nhân tử ở vị trí $i$ đến vị trí $w(i)$, và $P_v \circ P_w = P_{v w}$. Với đường thẳng lẻ, $P_w = \operatorname{sgn}(w)$.

## Khép một sợi lại

Để tính vết trên $X^{\otimes n}$, ta khép lần lượt từng sợi lại. Cho $\mathcal{C}$ là một phạm trù pivotal. *Vết riêng phần* của một cấu xạ $h \colon Z \otimes X \to Y \otimes X$ là
$$ \operatorname{ptr}_X(h) = (1_Y \otimes \widetilde{\operatorname{ev}}_X) \circ (h \otimes 1_{X^*}) \circ (1_Z \otimes \operatorname{coev}_X) \colon Z \to Y . $$ {#eq:dlgn-partial-trace}

::: lemma lem:dlgn-partial-trace (Quy tắc cho vết riêng phần)
Cho $h \colon Z \otimes X \to Y \otimes X$ là một cấu xạ của một phạm trù pivotal.

1. Ta có $\operatorname{ptr}_X(h \circ (f \otimes 1_X)) = \operatorname{ptr}_X(h) \circ f$ với $f \colon Z' \to Z$, và $\operatorname{ptr}_X((g \otimes 1_X) \circ h) = g \circ \operatorname{ptr}_X(h)$ với $g \colon Y \to Y'$.
2. Nếu $Y = Z$ thì $\operatorname{tr}_r(h) = \operatorname{tr}_r(\operatorname{ptr}_X(h))$.
3. Trong một phạm trù đóng compact, $\operatorname{ptr}_X(\sigma_{X, X}) = 1_X$.
:::

::: proof
*Phần 1.* Cấu xạ $f$ chỉ tác động lên nhân tử thứ nhất, nên theo luật hoán đổi, $f$ đi qua được $1 \otimes \operatorname{coev}_X$. Điều tương tự đúng cho $g$ và $1 \otimes \widetilde{\operatorname{ev}}_X$.

*Phần 2.* Các chỗ quay của $Z \otimes X$ lồng vào nhau: theo @eq:rgpv-dual-tensor và @eq:rgpv-pivotal, ta có $\operatorname{coev}_{Z \otimes X} = (1_Z \otimes \operatorname{coev}_X \otimes 1_{Z^*}) \circ \operatorname{coev}_Z$ và $\widetilde{\operatorname{ev}}_{Z \otimes X} = \widetilde{\operatorname{ev}}_Z \circ (1_Z \otimes \widetilde{\operatorname{ev}}_X \otimes 1_{Z^*})$. Ta thay chúng vào $\operatorname{tr}_r(h)$ của @eq:rgpv-trace, và ta thấy @eq:dlgn-partial-trace ở giữa.

*Phần 3.* Lục giác nói rằng $\sigma_{X, X \otimes X^*} = (1_X \otimes \sigma_{X, X^*}) \circ (\sigma_{X, X} \otimes 1_{X^*})$, và theo @eq:rgpv-symmetric-turns, $\widetilde{\operatorname{ev}}_X = \operatorname{ev}_X \circ \sigma_{X, X^*}$. Vậy
$$ \operatorname{ptr}_X(\sigma_{X, X}) = (1_X \otimes \operatorname{ev}_X) \circ \sigma_{X, X \otimes X^*} \circ (1_X \otimes \operatorname{coev}_X) = (1_X \otimes \operatorname{ev}_X) \circ (\operatorname{coev}_X \otimes 1_X) = 1_X . $$
Bước thứ hai là tính tự nhiên của $\sigma$, và bước cuối là @eq:rgpv-zigzag.
:::

Nếu một sợi tự cắt chính nó và tạo thành một vòng thì ta có thể kéo thẳng sợi ấy.

::: proposition prop:dlgn-cycles (Vết của một hoán vị đếm các chu trình)
Cho $\mathcal{C}$ là một phạm trù đóng compact, $X$ là một vật và $t = \dim X \in \operatorname{End}(I)$. Với $w \in S_n$, gọi $\operatorname{cyc}(w)$ là số chu trình của $w$, trong đó các điểm bất động cũng được tính là chu trình. Khi đó
$$ \operatorname{tr}(P_w) = t^{\operatorname{cyc}(w)} . $$ {#eq:dlgn-cycles}
:::

::: proof
*Bước 1: một chu trình.* Cho $w = s_1 s_2 \cdots s_{n - 1}$, một chu trình có độ dài $n$. Đặt $v = s_1 \cdots s_{n - 2} \in S_{n - 1}$. Khi đó $P_w = (P_v \otimes 1_X) \circ (1 \otimes \sigma_{X, X})$. Ta khép sợi cuối lại. Việc này không động đến các sợi khác của $1 \otimes \sigma_{X, X}$ nằm bên trái. Theo các phần 1 và 3 của @lem:dlgn-partial-trace,
$$ \operatorname{ptr}_X(P_w) = P_v \circ (1 \otimes \operatorname{ptr}_X(\sigma_{X, X})) = P_v . $$
Theo phần 2, $\operatorname{tr}(P_w) = \operatorname{tr}(P_v)$. Ta lặp lại việc này cho đến khi còn một sợi, và được $\operatorname{tr}(P_w) = \operatorname{tr}(1_X) = t$.

*Bước 2: mọi hoán vị.* Giả sử $w$ có các chu trình với độ dài $n_1, \dots, n_r$. Hoán vị này liên hợp với hoán vị $w'$ sau đây: trên $n_1$ vị trí đầu, $w'$ là chu trình của bước 1, trên $n_2$ vị trí tiếp theo, $w'$ cũng là chu trình của bước 1, và cứ thế tiếp tục. Nếu $w = v w' v^{-1}$ thì theo phần 1 của @prop:rgpv-trace-rules, $\operatorname{tr}(P_w) = \operatorname{tr}(P_v P_{w'} P_v^{-1}) = \operatorname{tr}(P_{w'})$. Phạm trù này là phạm trù cầu theo @thm:rgpv-symmetric-pivotal, nên theo phần 2 của cùng mệnh đề, vết của một tích tensor là tích của các vết. Theo bước 1, mỗi nhân tử trong $r$ nhân tử là $t$.
:::

::: example ex:dlgn-four-factors (24 hoán vị của bốn nhân tử)
Trong $S_4$ có một hoán vị với 4 chu trình, 6 phép chuyển vị với 3 chu trình, 11 hoán vị với 2 chu trình (8 hoán vị kiểu $(3, 1)$ và 3 hoán vị kiểu $(2, 2)$), và 6 hoán vị với một chu trình. Tổng các vết là
$$ t^4 + 6 t^3 + 11 t^2 + 6 t = t(t + 1)(t + 2)(t + 3) . $$
Trong đặc số 0, toán tử đối xứng hóa $\frac{1}{24} \sum_w P_w$ là một lũy đẳng, và vết của nó là $\binom{t + 3}{4}$. Với $t = d$, đây là số chiều của lũy thừa đối xứng thứ tư của $K^d$.
:::

## Tổng của mọi hoán vị là một tích

Vì sao tổng các vết tách thành các nhân tử tuyến tính? Lý do là một đồng nhất thức trong đại số nhóm, có trước khi ta lấy vết. Các *phần tử Jucys-Murphy* là
$$ J_i = \sum_{j < i} (j \ \ i) \in K[S_n] , \qquad 1 \leq i \leq n , $$ {#eq:dlgn-jucys-murphy}
nên $J_1 = 0$, $J_2 = (1 \ 2)$ và $J_3 = (1 \ 3) + (2 \ 3)$.

::: lemma lem:dlgn-product (Một tích các phần tử Jucys-Murphy)
Với mỗi $t \in K$, trong $K[S_n]$ ta có
$$ \sum_{w \in S_n} t^{\operatorname{cyc}(w)} \, w = (t + J_1)(t + J_2) \cdots (t + J_n) . $$ {#eq:dlgn-product}
:::

::: proof
Ta chứng minh bằng quy nạp theo $n$. Với $n = 1$, cả hai vế đều là $t$. Cho $n > 1$, và gọi $S_{n - 1} \subset S_n$ là nhóm các hoán vị giữ cố định $n$. Một hoán vị $w$ với $w(n) = n$ là một phần tử của $S_{n - 1}$ và có thêm một chu trình, đó là điểm bất động $n$. Một hoán vị $w$ với $w(n) \neq n$ viết được theo đúng một cách dưới dạng $w = v \, (j \ \ n)$ với $j < n$ và $v \in S_{n - 1}$: ở đây $j = w^{-1}(n)$. Chu trình của $v$ đi qua $j \mapsto v(j)$ trở thành $j \mapsto n \mapsto v(j)$ trong $w$. Vậy $w$ và $v$ có cùng số chu trình. Kết hợp lại, ta được
$$ \sum_{w \in S_n} t^{\operatorname{cyc}(w)} \, w = \sum_{v \in S_{n - 1}} t^{\operatorname{cyc}(v)} \, v \, \Bigl( t + \sum_{j < n} (j \ \ n) \Bigr) = \Bigl( \sum_{v \in S_{n - 1}} t^{\operatorname{cyc}(v)} \, v \Bigr) (t + J_n) . $$
:::

Hai đồng cấu $w \mapsto 1$ và $w \mapsto \operatorname{sgn}(w) = (-1)^{n - \operatorname{cyc}(w)}$ từ $K[S_n]$ đến $K$ gửi $J_i$ lần lượt tới $i - 1$ và $1 - i$. Vậy @eq:dlgn-product cho ta
$$ \sum_w t^{\operatorname{cyc}(w)} = \prod_{i = 1}^{n} (t + i - 1) , \qquad \sum_w \operatorname{sgn}(w) \, t^{\operatorname{cyc}(w)} = \prod_{i = 1}^{n} (t - i + 1) . $$ {#eq:dlgn-two-characters}
Chia cho $n!$, ta được số chiều của lũy thừa đối xứng thứ $n$ và của lũy thừa ngoài thứ $n$, như trong @eq:dlgn-half-powers.

::: check chk:dlgn-permutations
1. Tìm $\operatorname{tr}(P_w)$ với $w = (1 \ 3)(2 \ 5 \ 4)$ trong $S_6$.
2. Khai triển $(t + J_1)(t + J_2)(t + J_3)$ và tìm hệ số của $(1 \ 2 \ 3)$.
3. Trong chứng minh của @prop:dlgn-cycles, ta dùng ở đâu việc phạm trù là phạm trù cầu?
:::
