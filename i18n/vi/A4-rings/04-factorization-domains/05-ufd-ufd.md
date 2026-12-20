---
title: Miền phân tích duy nhất
source: content/A4-rings/04-factorization-domains/05-ufd-ufd.md
source_hash: "c2794991"
translator: agent
reviewed_by: ""
---

Định lý cơ bản của số học (@thm:fundamental-theorem-arithmetic) có hai phần: mọi số nguyên $n \geq 2$ là một tích các số nguyên tố, và tích này là duy nhất sai khác thứ tự. Trong một miền nguyên, “sai khác thứ tự” trở thành “sai khác thứ tự và các phần tử liên kết”, vì $6 = 2 \cdot 3 = (-2)(-3)$.

## Định nghĩa

::: definition def:ufd-ufd (Miền phân tích duy nhất)
Một **miền phân tích duy nhất**, viết tắt là UFD, là một miền nguyên $R$ có hai tính chất.

1. Mọi phần tử khác không $a$ của $R$ không khả nghịch là một tích $a = p_1 p_2 \cdots p_n$ các phần tử bất khả quy.
2. Nếu đồng thời $a = q_1 q_2 \cdots q_m$ với các $q_j$ bất khả quy, thì $m = n$, và sau khi đổi thứ tự các $q_j$, ta có $q_i \sim p_i$ với mỗi $i$.
:::

::: lean def:ufd-ufd
:::

$\mathbb{Z}$ là một UFD theo F1, và $F[x]$ là một UFD theo @prop:minp-unique-factorization. Vành $\mathbb{Z}[\sqrt{-5}]$ thỏa mãn phần 1, vì chuẩn của một nhân tử nhỏ hơn chuẩn của tích (@exr:ufd-factor-length). Nó không thỏa mãn phần 2, theo @prop:ufd-sqrt-minus-five.

Trong một UFD, hãy gom các nhân tử liên kết lại. Chọn một phần tử bất khả quy từ mỗi lớp các phần tử liên kết, như trong @ex:ufd-associates. Khi đó mỗi $a$ khác không có dạng
$$ a = u \, p_1^{e_1} p_2^{e_2} \cdots p_k^{e_k} $$
với một phần tử khả nghịch $u$, các phần tử bất khả quy đã chọn $p_j$ phân biệt và các số mũ $e_j \geq 1$, và dạng này là duy nhất sai khác thứ tự của các nhân tử.

## Phần tử bất khả quy là nguyên tố

Khi các phân tích đã tồn tại, phân tích duy nhất cũng chính là bổ đề Euclid.

::: proposition prop:ufd-ufd-irreducible-prime (Các phần tử bất khả quy của một UFD là nguyên tố)
Trong một UFD mọi phần tử bất khả quy đều nguyên tố.
:::

::: proof
Cho $p$ bất khả quy và $p \mid ab$, tức là $ab = pc$. Nếu $a = 0$ hoặc $b = 0$, thì $p$ chia hết phần tử đó. Nếu $a$ khả nghịch, thì $p \mid b = a^{-1}pc$, và trường hợp $b$ khả nghịch tương tự. Trong trường hợp còn lại, phân tích $a$, $b$ và $c$ thành các phần tử bất khả quy (không có nhân tử nào khi $c$ khả nghịch). Khi đó
$$ (a_1 \cdots a_r)(b_1 \cdots b_s) = p \, (c_1 \cdots c_t) , $$
sai khác một nhân tử khả nghịch, mà ta gộp vào một trong các phần tử bất khả quy. Cả hai vế là các phân tích của $ab$, nên $p$ liên kết với một $a_i$ hoặc một $b_j$ nào đó. Khi đó $p$ chia hết $a$ hoặc $b$.
:::

::: lean prop:ufd-ufd-irreducible-prime
:::

::: proposition prop:ufd-prime-criterion (Một phép thử cho phân tích duy nhất)
Cho $R$ là một miền nguyên trong đó mọi phần tử khác không và không khả nghịch là một tích các phần tử bất khả quy, và mọi phần tử bất khả quy đều nguyên tố. Khi đó $R$ là một UFD.
:::

::: proof
Ta chứng minh phần 2 của @def:ufd-ufd bằng quy nạp theo $n$. Cho $p_1 \cdots p_n = q_1 \cdots q_m$ với mọi nhân tử đều bất khả quy. Khi đó $p_n$ nguyên tố và chia hết tích các $q_j$. Vậy nó chia hết một trong số chúng, và sau khi đổi thứ tự, $p_n \mid q_m$. Vì $q_m$ bất khả quy và $p_n$ không khả nghịch, nên $q_m = u p_n$ với một phần tử khả nghịch $u$. Giản ước $p_n$:
$$ p_1 \cdots p_{n-1} = (u q_1) q_2 \cdots q_{m-1} . $$
Nếu $n = 1$, vế trái bằng $1$, nên $m = 1$, vì một tích các phần tử bất khả quy không khả nghịch. Trong trường hợp còn lại, giả thiết quy nạp áp dụng được, vì $uq_1$ bất khả quy.
:::

::: lean prop:ufd-prime-criterion
:::

Trong một UFD, ước chung lớn nhất tồn tại (@exr:ufd-lcm). Nếu $a = u \prod p_j^{e_j}$ và $b = v \prod p_j^{f_j}$, cho phép số mũ $0$, thì $\gcd(a, b) = \prod p_j^{\min(e_j, f_j)}$, như với các số nguyên trong F1.

## Xích các iđêan chính

Để chứng minh một PID là một UFD, ta cần các phân tích tồn tại. Việc tách một phần tử lặp đi lặp lại phải dừng. Với các iđêan, mỗi nhân tử thực sự cho một iđêan chính lớn hơn, nên câu hỏi là một xích các iđêan ngày càng lớn có thể kéo dài mãi hay không.

::: lemma lem:ufd-ascending-principal (Xích tăng trong một PID)
Cho $R$ là một PID, và cho $I_1 \subseteq I_2 \subseteq I_3 \subseteq \cdots$ là các iđêan của $R$. Khi đó có một $n$ với $I_m = I_n$ với mọi $m \geq n$.
:::

::: proof
Gọi $I$ là hợp của mọi $I_k$. Nó là một iđêan: nếu $a \in I_k$ và $b \in I_l$, thì cả hai đều thuộc $I_{\max(k, l)}$, nên $a - b$ và $ra$ thuộc $I$. Vì $R$ là một PID, $I = (d)$. Phần tử sinh $d$ thuộc một $I_n$ nào đó. Khi đó với $m \geq n$,
$$ I = (d) \subseteq I_n \subseteq I_m \subseteq I , $$
nên $I_m = I_n$.
:::

::: lean lem:ufd-ascending-principal
:::

Trong $\mathbb{Z}$ một xích các iđêan chính dừng lại vì mỗi bước thực sự chia phần tử sinh cho một số lớn hơn 1. @fig:ufd-chain cho thấy một xích như vậy.

::: figure fig:ufd-chain {fig=a4-ufd-chain width=0.9}
Xích các iđêan chính $(360) \subset (120) \subset (40) \subset (20) \subset (10) \subset (5) \subset (1)$ của $\mathbb{Z}$. Mỗi bước chia phần tử sinh cho một số nguyên tố, ghi ở bên phải. Mỗi hàng đánh dấu các phần tử dương của iđêan cho tới 360, nên mỗi hàng có nhiều dấu hơn hàng phía trên. Xích dừng ở $(1) = \mathbb{Z}$ sau sáu bước, mỗi bước ứng với một thừa số nguyên tố của $360 = 2^3 \cdot 3^2 \cdot 5$.
:::

## Một PID là một UFD

::: theorem thm:ufd-pid-ufd (Một PID là một UFD)
Mọi miền iđêan chính đều là một miền phân tích duy nhất.
:::

::: proof
Trước hết, mọi phần tử khác không và không khả nghịch $a$ là một tích các phần tử bất khả quy. Giả sử $a_0$ là một phần tử khác không và không khả nghịch không phải là một tích như vậy. Khi đó $a_0$ không bất khả quy, nên $a_0 = bc$ với $b$ và $c$ không khả nghịch. Nếu cả $b$ và $c$ đều là tích các phần tử bất khả quy, thì $a_0$ cũng vậy. Vậy một trong hai, gọi là $a_1$, không phải. Khi đó $(a_0) \subseteq (a_1)$, và bao hàm này là thực sự: nếu $(a_0) = (a_1)$, thì $a_0 \sim a_1$ theo @prop:ufd-associates-ideal, và nhân tử kia sẽ khả nghịch. Lặp lại với $a_1$ thay cho $a_0$, và cứ thế. Điều này cho một xích $(a_0) \subsetneq (a_1) \subsetneq (a_2) \subsetneq \cdots$ không bao giờ dừng, trái với @lem:ufd-ascending-principal.

Thứ hai, mọi phần tử bất khả quy đều nguyên tố, theo @prop:ufd-pid-irreducible-maximal. Vậy $R$ là một UFD theo @prop:ufd-prime-criterion.
:::

::: lean thm:ufd-pid-ufd
:::

Cùng với @thm:ufd-euclidean-pid, điều này cho xích các lớp miền nguyên trong @fig:ufd-hierarchy:
$$ \text{trường} \subset \text{miền Euclid} \subset \text{PID} \subset \text{UFD} \subset \text{miền nguyên} . $$
Mỗi bao hàm là thực sự. Vành $\mathbb{Z}$ là miền Euclid và không phải trường. Vành $\mathbb{Z}[\tfrac{1 + \sqrt{-19}}{2}]$ là một PID và không phải miền Euclid. Vành $\mathbb{Z}[x]$ là một UFD và không phải PID: Chương 5 chứng minh rằng $R[x]$ là một UFD khi $R$ là một UFD, và $(2, x)$ không phải iđêan chính. Vành $\mathbb{Z}[\sqrt{-5}]$ là một miền nguyên và không phải UFD.

::: figure fig:ufd-hierarchy {fig=a4-ufd-hierarchy width=0.9}
Các lớp miền nguyên dưới dạng các hộp lồng nhau, từ các trường ở trong cùng tới mọi miền nguyên ở ngoài cùng. Mỗi dải ghi tên các ví dụ nằm trong nó và không nằm trong lớp nhỏ hơn nào. Các trường chứa $\mathbb{Q}$ và $\mathbb{F}_p$, và các miền Euclid chứa $\mathbb{Z}$, $F[x]$ và $\mathbb{Z}[i]$. Các PID chứa $\mathbb{Z}[\tfrac{1 + \sqrt{-19}}{2}]$, các UFD chứa $\mathbb{Z}[x]$ và $F[x, y]$, và các miền nguyên chứa $\mathbb{Z}[\sqrt{-5}]$.
:::

::: check chk:ufd-ufd
1. Viết phân tích của $-360$ trong $\mathbb{Z}$ dưới dạng $u \, p_1^{e_1} \cdots p_k^{e_k}$.
2. Phân tích $x^4 - 1$ thành các phần tử bất khả quy trong $\mathbb{Q}[x]$, trong $\mathbb{R}[x]$ và trong $\mathbb{C}[x]$.
3. Trong $\mathbb{Z}$, tìm một xích các iđêan chính bắt đầu ở $(72)$, kết thúc ở $\mathbb{Z}$ và có nhiều bước nhất có thể.
4. Dùng các số mũ để tìm $\gcd(x^3 - x, x^3 + x^2)$ trong $\mathbb{Q}[x]$.
:::
