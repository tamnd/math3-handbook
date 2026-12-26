---
title: Định lý Cauchy
source: content/A3-groups/04-group-actions/07-act-cauchy.md
source_hash: "a0d50252"
translator: agent
reviewed_by: ""
---

Định lý Lagrange nói rằng cấp của một phần tử chia hết $|G|$. Chiều ngược lại sai: $A_4$ có cấp 12 và không có phần tử cấp 6, vì các phần tử của nó có cấp 1, 2 và 3. Nhưng chiều ngược lại đúng với các số nguyên tố. Nếu một số nguyên tố $p$ chia hết $|G|$ thì $G$ có một phần tử cấp $p$. Chứng minh dưới đây cho $\mathbb{Z}/p$ tác động lên một tập dựng từ $G$ và đếm các điểm bất động modulo $p$.

## Chứng minh bằng cách xoay các bộ

Gọi $X$ là tập các bộ $p$ phần tử $(a_1, \dots, a_p)$ của $G$ với $a_1 a_2 \cdots a_p = e$. Bạn có thể chọn $a_1, \dots, a_{p-1}$ tùy ý, và khi đó $a_p = (a_1 \cdots a_{p-1})^{-1}$ là bắt buộc, nên $|X| = |G|^{p - 1}$.

Xoay một bộ thì bộ đó vẫn nằm trong $X$. Nếu $a_1 a_2 \cdots a_p = e$ thì
$$ a_2 \cdots a_p a_1 = a_1^{-1} (a_1 a_2 \cdots a_p) a_1 = a_1^{-1} e a_1 = e . $$
Vậy $\mathbb{Z}/p$ tác động lên $X$, với $1$ đưa $(a_1, a_2, \dots, a_p)$ thành $(a_2, \dots, a_p, a_1)$ (@fig:act-cauchy-tuples).

::: figure fig:act-cauchy-tuples {fig=a3-act-cauchy-tuples width=0.85}
Một bộ có tích $e$, đặt trên các vị trí của một ngũ giác, và bộ xoay của nó, cũng có tích $e$. Nhóm $\mathbb{Z}/5$ tác động lên các bộ như vậy. Một bộ được phép xoay giữ cố định khi và chỉ khi mọi thành phần của nó bằng nhau.
:::

::: theorem thm:act-cauchy (Định lý Cauchy)
Cho $G$ là một nhóm hữu hạn và $p$ là một số nguyên tố chia hết $|G|$. Khi đó $G$ có một phần tử cấp $p$.
:::

::: proof
Cho $\mathbb{Z}/p$ tác động lên $X$ bằng cách xoay, như trên. Nó là một $p$-nhóm, nên theo @prop:act-fixed-points-mod-p,
$$ |X^{\mathbb{Z}/p}| \equiv |X| = |G|^{p - 1} \equiv 0 \pmod p , $$
vì $p$ chia hết $|G|$ và $p - 1 \geq 1$. Một bộ được phép xoay giữ cố định khi và chỉ khi $a_1 = a_2 = \dots = a_p$, nên các điểm bất động là các bộ $(a, \dots, a)$ với $a^p = e$. Bộ $(e, \dots, e)$ là một trong số đó. Vì số các bộ này là một bội của $p$, có ít nhất $p - 1 \geq 1$ bộ khác, và mỗi bộ cho một phần tử $a \neq e$ với $a^p = e$. Cấp của nó chia hết $p$ và khác 1, nên bằng $p$.
:::

::: lean thm:act-cauchy
:::

::: example ex:act-cauchy-s3 (Phép đếm trong S3)
Cho $G = S_3$, có cấp 6.

1. Với $p = 3$: $|X| = 6^2 = 36$. Các bộ bất động là $(a, a, a)$ với $a^3 = e$: phần tử đơn vị và hai chu trình độ dài 3, nên có 3 bộ. Và $36 \equiv 3 \equiv 0 \pmod 3$. 33 bộ còn lại chia thành 11 quỹ đạo cỡ 3.
2. Với $p = 2$: $|X| = 6$, gồm các cặp $(a, a^{-1})$. Các cặp bất động là $(a, a)$ với $a^2 = e$: phần tử đơn vị và ba phép chuyển vị, nên có 4 cặp. 2 cặp còn lại, $(r, r^2)$ và $(r^2, r)$, tạo thành một quỹ đạo.
3. Với $p = 5$, số không chia hết 6: $|X| = 6^4 = 1296 \equiv 1 \pmod 5$, và bộ bất động duy nhất là $(e, \dots, e)$, như chương trình cho @fig:act-cauchy-tuples kiểm tra.
:::

Phép đếm cho thấy nhiều hơn thế. Số phần tử cấp $p$ bằng số bộ bất động trừ 1, nên nó đồng dư với $-1$ modulo $p$. Trong $S_3$ có $2 \equiv -1 \pmod 3$ phần tử cấp 3 và $3 \equiv -1 \pmod 2$ phần tử cấp 2. @exr:act-cauchy-count yêu cầu chứng minh điều này.

## Hệ quả

::: corollary cor:act-p-group-orders (Nhận biết p-nhóm qua cấp của các phần tử)
Một nhóm hữu hạn $G$ là một $p$-nhóm khi và chỉ khi cấp của mọi phần tử là một lũy thừa của $p$.
:::

::: proof
Nếu $|G| = p^k$ thì cấp của mọi phần tử chia hết $p^k$ theo @cor:cos-order-divides, nên nó là một lũy thừa của $p$. Ngược lại, nếu một số nguyên tố $q \neq p$ chia hết $|G|$ thì theo @thm:act-cauchy sẽ có một phần tử cấp $q$, mà cấp đó không phải là lũy thừa của $p$.
:::

::: lean cor:act-p-group-orders
:::

Định lý Cauchy cho các nhóm con cyclic cấp $p$. Chương 5 đi xa hơn nhiều. Khi $p^k$ là lũy thừa lớn nhất của $p$ chia hết $|G|$, các định lý Sylow cho các nhóm con cấp $p^k$. Chúng đếm các nhóm con này bằng cùng một công cụ, các điểm bất động của một $p$-nhóm modulo $p$.

[Augustin-Louis Cauchy]{.idx} chứng minh định lý này năm 1845. Chứng minh ở đây, với các bộ và phép xoay, là của [James McKay]{.idx} [@mckay1959].

::: check chk:act-cauchy
1. Một nhóm cấp 35 có phần tử cấp 7 không? Cấp 35 thì sao?
2. Trong chứng minh với $p = 2$, nói bằng lời, các quỹ đạo cỡ 2 là gì?
3. Theo phép đếm modulo 2, một nhóm cấp 10 có thể có bao nhiêu phần tử cấp 2?
:::
