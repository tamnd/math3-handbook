---
title: Hai định lý, một chứng minh
source: content/A4-rings/10-canonical-forms/07-canf-dictionary.md
source_hash: "bbf7a3de"
translator: agent
reviewed_by: ""
---

A3 đã chứng minh định lý cấu trúc cho các nhóm abel hữu hạn sinh (@thm:fab-structure), và A2 đã chứng minh dạng hữu tỉ và dạng Jordan. Chương 9 đã chứng minh một định lý trên mọi miền iđêan chính. Trên $\mathbb{Z}$, nó là định lý của A3, và trên $F[x]$, áp dụng cho $V_T$, nó là định lý của A2. Vậy mỗi khái niệm ở bên này có một bạn đồng hành ở bên kia.

| Nhóm abel, trên $\mathbb{Z}$ | Toán tử, trên $F[x]$ |
| --- | --- |
| một số nguyên $n > 0$ | một đa thức đơn khởi $f$ |
| một số nguyên tố $p$ | một đa thức bất khả quy đơn khởi $q$ |
| một nhóm abel hữu hạn $G$ | môđun $V_T$ của một toán tử |
| nhóm cyclic $\mathbb{Z}/n$ | $F[x]/(f)$, với $x$ tác động bởi ma trận đồng hành $C(f)$ |
| cấp $\lvert G \rvert$ | đa thức đặc trưng $\chi_T$ |
| số mũ của $G$ | đa thức tối tiểu $m_T$ |
| cấp của một phần tử | đa thức tối tiểu $m_{T,v}$ của một vectơ |
| $G$ cyclic: số mũ bằng cấp | $T$ cyclic: $m_T = \chi_T$ |
| phần $p$ của $G$ | thành phần nguyên sơ $\ker q(T)^k$ với $k$ lớn |
| $\mathbb{Z}/p^k$ | $C(q^k)$, hoặc $J_k(\lambda)$ khi $q = x - \lambda$ |
| các nhân tử bất biến của $G$ | các bất biến đồng dạng của $T$ |
| các ước sơ cấp của $G$ | các ước sơ cấp của $T$ |
| các nhóm cấp $p^n$ | các ma trận lũy linh cỡ $n \times n$, với $q = x$ |

Mỗi hàng đến từ một chứng minh. Cấp của $G = \bigoplus \mathbb{Z}/(d_i)$ là $d_1 \cdots d_t$, và $\chi_T = d_1 \cdots d_s$ theo @thm:canf-cayley-hamilton. Số mũ của $G$ là $d_t$ (@prop:fab-exponent-element), và $m_T = d_s$. Cả hai phát biểu đều là @prop:snf-annihilator. Các thành phần nguyên sơ của A2 (@thm:minp-primary-decomposition) là các phần $p$, vì cả hai đều là các hạng tử ứng với một phần tử bất khả quy trong @prop:snf-crt-split. @fig:canf-dictionary đặt hai cột cạnh nhau.

::: figure fig:canf-dictionary {fig=a4-canf-dictionary width=0.95}
Từ điển giữa các nhóm abel hữu hạn và các toán tử. Bên trái: các khái niệm cho $\mathbb{Z}$. Bên phải: các bạn đồng hành của chúng cho $F[x]$. Cột giữa ghi tên kết quả của Chương 9 chứng minh cả hai vế của hàng.
:::

Hàng cuối cho một phép đếm. Một nhóm abel cấp $p^n$ là một tổng trực tiếp của các nhóm $\mathbb{Z}/p^{e_i}$ với $e_1 \geq e_2 \geq \dots$ và $\sum e_i = n$. Một ma trận lũy linh cỡ $n \times n$ có $\chi = x^n$, và các ước sơ cấp của nó là các lũy thừa $x^{e_i}$ với $\sum e_i = n$. Ở cả hai bên, các lớp tương ứng với các phân hoạch của $n$.

::: example ex:canf-dictionary (Cấp p mũ bốn, cỡ bốn)
Các phân hoạch của $4$ là $4$, $3 + 1$, $2 + 2$, $2 + 1 + 1$ và $1 + 1 + 1 + 1$. Vậy có $5$ nhóm abel cấp $p^4$, sai khác đẳng cấu (@prop:fab-count-p-power):
$$ \mathbb{Z}/p^4, \quad \mathbb{Z}/p^3 \oplus \mathbb{Z}/p, \quad \mathbb{Z}/p^2 \oplus \mathbb{Z}/p^2, \quad \mathbb{Z}/p^2 \oplus (\mathbb{Z}/p)^2, \quad (\mathbb{Z}/p)^4 . $$
Có $5$ ma trận lũy linh cỡ $4 \times 4$, sai khác đồng dạng, trên mỗi trường:
$$ J_4(0), \quad J_3(0) \oplus J_1(0), \quad J_2(0) \oplus J_2(0), \quad J_2(0) \oplus J_1(0)^{\oplus 2}, \quad 0 . $$
Phân hoạch $2 + 2$ cho $\mathbb{Z}/p^2 \oplus \mathbb{Z}/p^2$ và ma trận $N_1$ của @ex:canf-similar-pair. Phân hoạch $2 + 1 + 1$ cho $N_2$. Số phần tử bị $p$ triệt tiêu trong nhóm, $p^{\,\text{số phần}}$, khớp với số chiều của hạt nhân của ma trận, tức là số phần.
:::

Từ điển có giới hạn. Vành $\mathbb{Z}/p$ là một trường có $p$ phần tử, nhưng $F[x]/(q)$ là một trường có số chiều $\deg q$ trên $F$, và nó vô hạn khi $F$ vô hạn. Vậy cấp của một nhóm là một số, còn bạn đồng hành của nó là một đa thức có bậc là một số chiều. Các phần tử khả nghịch của $\mathbb{Z}$ là $\pm 1$, còn các phần tử khả nghịch của $F[x]$ là mọi hằng số khác không. Mỗi điều là lý do cho một lựa chọn: phần tử sinh dương ở một bên, phần tử sinh đơn khởi ở bên kia.

::: pitfall
Từ điển đối chiếu các môđun, chứ không đối chiếu từng phần tử của chúng. Nhóm $\mathbb{Z}/4$ có $4$ phần tử, còn bạn đồng hành $F[x]/(x^2)$ của nó với $F = \mathbb{Q}$ có vô hạn phần tử. Cái tương ứng là cấu trúc các môđun con và các bất biến của định lý cấu trúc.
:::

::: check chk:canf-dictionary
1. Toán tử nào tương ứng với nhóm $\mathbb{Z}/2 \oplus \mathbb{Z}/4$, với $p = 2$ và $q = x$?
2. Chuyển sự kiện “một nhóm abel hữu hạn có một phần tử có cấp bằng số mũ” sang ngôn ngữ toán tử.
3. Có bao nhiêu nhóm abel cấp $p^3$, và bao nhiêu ma trận lũy linh cỡ $3 \times 3$, sai khác đồng dạng?
:::
