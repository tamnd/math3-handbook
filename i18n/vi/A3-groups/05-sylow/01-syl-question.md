---
title: Câu hỏi
source: content/A3-groups/05-sylow/01-syl-question.md
source_hash: "c5e592af"
translator: agent
reviewed_by: ""
---

Định lý Lagrange nói rằng cấp của một nhóm con chia hết cấp của nhóm. Điều ngược lại sai. Nhóm $A_4$ có cấp 12, và 6 chia hết 12, nhưng $A_4$ không có nhóm con cấp 6 (@prop:cos-a4-no-six). Định lý Cauchy cho một phần của điều ngược lại: với mỗi số nguyên tố $p$ chia hết $|G|$, có một nhóm con cấp $p$ (@thm:act-cauchy). Chương này chứng tỏ rằng điều ngược lại đúng với mọi lũy thừa của một số nguyên tố, và nói riêng với lũy thừa lớn nhất.

## Nhóm con Sylow

Cho $G$ là một nhóm hữu hạn và $p$ là một số nguyên tố. Viết
$$ |G| = p^k m \qquad \text{với } p \nmid m . $$ {#eq:syl-order}
Vậy $p^k$ là lũy thừa lớn nhất của $p$ chia hết $|G|$. Một nhóm con của $G$ có cấp là một lũy thừa của $p$ là một $p$-nhóm con. Theo định lý Lagrange, cấp của nó nhiều nhất là $p^k$.

::: definition def:syl-sylow-subgroup (Nhóm con Sylow)
Cho $|G| = p^k m$ với $p \nmid m$. Một **p-nhóm con Sylow** của $G$ là một nhóm con cấp $p^k$. Ta viết $\operatorname{Syl}_p(G)$ cho tập các $p$-nhóm con Sylow của $G$.
:::

::: lean def:syl-sylow-subgroup
:::

::: definition def:syl-number (Số nhóm con Sylow)
**Số p-nhóm con Sylow** của $G$ là $n_p = |\operatorname{Syl}_p(G)|$. Khi nhóm không rõ từ ngữ cảnh, ta viết $n_p(G)$.
:::

::: lean def:syl-number
:::

Nếu $p$ không chia hết $|G|$ thì $k = 0$, $p$-nhóm con Sylow duy nhất là $\{e\}$ và $n_p = 1$. Các số nguyên tố đáng quan tâm là các số nguyên tố chia hết $|G|$. Mỗi số đó cho một nhóm con Sylow, nên $|G|$ được cắt thành các lũy thừa nguyên tố của nó, với một nhóm con cho mỗi phần (@fig:syl-order-bars).

::: figure fig:syl-order-bars {fig=a3-syl-order-bars width=0.9}
Cấp $60 = 4 \cdot 3 \cdot 5$ của $A_5$ và cấp $24 = 8 \cdot 3$ của $S_4$, được cắt thành các lũy thừa nguyên tố. Dưới mỗi phần là một nhóm con Sylow có cấp đó. Trong $A_5$, đó là $V_4$ và các nhóm con sinh bởi một chu trình độ dài 3 và bởi một chu trình độ dài 5. Trong $S_4$, đó là $D_4$ và nhóm con sinh bởi một chu trình độ dài 3.
:::

## Ví dụ

::: example ex:syl-examples (Nhóm con Sylow của các nhóm nhỏ)
1. $S_3$ có cấp $6 = 2 \cdot 3$. Các 2-nhóm con Sylow của nó là $\{e, (1\ 2)\}$, $\{e, (1\ 3)\}$ và $\{e, (2\ 3)\}$, nên $n_2 = 3$. 3-nhóm con Sylow duy nhất của nó là $A_3 = \{e, r, r^2\}$, nên $n_3 = 1$.
2. $A_4$ có cấp $12 = 4 \cdot 3$. Các phần tử cấp 2 của nó là ba tích của hai phép chuyển vị, và cùng với $e$ chúng tạo thành $V_4$. Một nhóm con cấp 4 chỉ chứa các phần tử cấp 1, 2 hoặc 4, nên $V_4$ là 2-nhóm con Sylow duy nhất, và $n_2 = 1$. Tám chu trình độ dài 3 cho bốn nhóm con cấp 3, nên $n_3 = 4$. Đây là các nhóm con của @fig:syl-opening.
3. $S_4$ có cấp $24 = 8 \cdot 3$. Các 3-nhóm con Sylow là bốn nhóm con cấp 3 của $A_4$, nên $n_3 = 4$. Một 2-nhóm con Sylow có cấp 8. Các phép đối xứng của một hình vuông với các đỉnh $1, 2, 3, 4$ tạo thành một nhóm con như vậy, một bản sao của $D_4$. @sec:syl-conjugacy chứng tỏ rằng $n_2 = 3$.
4. Cho $n$ lẻ. Nhóm nhị diện $D_n$ có cấp $2n$, và các 2-nhóm con Sylow của nó có cấp 2. Mỗi phép phản xạ trong $n$ phép phản xạ cho một nhóm như vậy, nên $n_2 = n$. Với một số nguyên tố lẻ $p$ chia hết $n$, một $p$-nhóm con Sylow gồm các phép quay, vì một phép phản xạ có cấp 2. Các phép quay tạo thành nhóm cyclic $\langle r \rangle$ cấp $n$, nhóm này có đúng một nhóm con cho mỗi cấp chia hết $n$ (@thm:cos-cyclic-subgroups). Vậy $n_p = 1$.
5. Nhóm các phần tử khả nghịch $U(21)$ có cấp $\varphi(21) = 12$. 2-nhóm con Sylow của nó là $\{1, 8, 13, 20\}$, và mỗi phần tử khác 1 của nhóm này có bình phương bằng 1 modulo 21. 3-nhóm con Sylow của nó là $\{1, 4, 16\}$, sinh bởi 4, vì $4^3 = 64 \equiv 1 \pmod{21}$. Trong một nhóm abel, mọi nhóm con đều chuẩn tắc, và ta sẽ thấy ở @cor:syl-normal-iff-unique rằng điều này cho $n_p = 1$ với mọi $p$.
:::

Trong mỗi ví dụ, $n_p$ chia hết $m$ và có số dư 1 khi chia cho $p$. Với $S_3$: $n_2 = 3$ chia hết 3 và $n_3 = 1$ chia hết 2. Với $A_4$: $n_3 = 4$ chia hết 4 và $4 \equiv 1 \pmod 3$. Với $D_n$, $n$ lẻ: $n_2 = n$ chia hết $n$ và là số lẻ.

## Ba định lý

Đây là những gì hai mục tiếp theo chứng minh. Cho $G$ là một nhóm hữu hạn với $|G| = p^k m$ và $p \nmid m$.

1. Sự tồn tại: $G$ có một $p$-nhóm con Sylow (@thm:syl-first).
2. Tính liên hợp: hai $p$-nhóm con Sylow bất kỳ đều liên hợp với nhau, và mọi $p$-nhóm con đều nằm trong một $p$-nhóm con Sylow (@thm:syl-second).
3. Số lượng: $n_p$ chia hết $m$, và $n_p \equiv 1 \pmod p$ (@thm:syl-third).

Định lý thứ ba là một hạn chế mạnh. Với một nhóm cấp 12, nó chỉ cho phép $n_2 \in \{1, 3\}$ và $n_3 \in \{1, 4\}$. Với một nhóm cấp 15, nó chỉ cho phép $n_3 = 1$ và $n_5 = 1$, và @sec:syl-not-simple dùng điều này để chứng tỏ rằng một nhóm như vậy là cyclic.

::: check chk:syl-question
1. Một 2-nhóm con Sylow của một nhóm cấp 40 có cấp bao nhiêu? Một 5-nhóm con Sylow thì sao?
2. Tìm các 3-nhóm con Sylow của $\mathbb{Z}/12$ và của $\mathbb{Z}/9$.
3. Tìm $n_2$ và $n_5$ cho $D_5$.
4. Định lý thứ ba cho phép những giá trị nào của $n_3$ đối với một nhóm cấp 12? Đối với một nhóm cấp 15?
:::
