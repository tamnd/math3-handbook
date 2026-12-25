---
title: "Các thớ của một ánh xạ giữa các phổ"
source: content/G13-schemes/02-spectrum-of-a-ring/07-aff-fibres.md
source_hash: "0f92d738"
translator: agent
reviewed_by: ""
---

## Thớ có một vành

Cho $\varphi : A \to B$ là một đồng cấu vành, và cho $f : \operatorname{Spec} B \to \operatorname{Spec} A$ là cấu xạ của nó. Những điểm nào nằm trên một điểm $y$ của $\operatorname{Spec} A$, và những hàm nào sống ở đó? Với $\mathbb{C}[t] \to \mathbb{C}[x]$, $t \mapsto x^2$, các điểm trên $t = c$ là các nghiệm của $x^2 = c$. Vành ứng với phương trình này là $\mathbb{C}[x]/(x^2 - c)$. Ta được nó từ $\mathbb{C}[x]$ khi đặt $t = c$. Nói cách khác, nó là tích tensor trên $\mathbb{C}[t]$ của $\mathbb{C}[x]$ với trường thặng dư tại $t = c$.

::: proposition prop:aff-fibre (Thớ trên một điểm)
Cho $\varphi : A \to B$ là một đồng cấu vành, cho $f : \operatorname{Spec} B \to \operatorname{Spec} A$ là cấu xạ của nó, và cho $y \in \operatorname{Spec} A$ là một điểm với iđêan nguyên tố $\mathfrak{p}$. Đồng cấu $B \to B \otimes_A \kappa(y)$, $b \mapsto b \otimes 1$, cho một cấu xạ
$$ i : \operatorname{Spec}(B \otimes_A \kappa(y)) \to \operatorname{Spec} B , $$ {#eq:aff-fibre}
và $i$ là một phép đồng phôi lên tập $f^{-1}(y)$ với tôpô con. Nếu $\mathfrak{p}$ là tối đại thì $B \otimes_A \kappa(y) = B/\mathfrak{p}B$, và thớ là một lược đồ con đóng.
:::

::: proof
Theo @thm:lclz-fibre, ánh xạ $i$ là một song ánh lên $f^{-1}(y)$. Ta phải so sánh các tôpô. Vành $F = B \otimes_A \kappa(y)$ có được từ $B$ qua hai bước. Trường $\kappa(y)$ là địa phương hóa của $A/\mathfrak{p}$ tại các phần tử khác không. Vậy $F$ là địa phương hóa của $C = B/\mathfrak{p}B$ tại ảnh của $A \setminus \mathfrak{p}$. Theo @prop:prsp-functorial, $\operatorname{Spec} C \to \operatorname{Spec} B$ là một phép đồng phôi lên một tập con đóng. Với bước thứ hai, cho $j : \operatorname{Spec} F \to \operatorname{Spec} C$. Tập mở cơ bản $D(c/s)$ của $\operatorname{Spec} F$ là $D(c/1) = j^{-1}(D(c))$. Vậy mỗi tập mở của $\operatorname{Spec} F$ là nghịch ảnh của một tập mở, và ánh xạ liên tục đơn ánh $j$ là một phép đồng phôi lên ảnh của nó. Nếu $\mathfrak{p}$ là tối đại thì $\kappa(y) = A/\mathfrak{p}$ và $F = B/\mathfrak{p}B$.
:::

::: lean prop:aff-fibre
:::

Trong chương này, *thớ* của $f$ trên $y$ là lược đồ afin $\operatorname{Spec}(B \otimes_A \kappa(y))$. Một điểm $x$ trong thớ có cùng một trường thặng dư trong thớ và trong $\operatorname{Spec} B$. Lý do là phép lấy thương theo một iđêan nằm trong $\mathfrak{p}_x$ và phép địa phương hóa tại các phần tử nằm ngoài $\mathfrak{p}_x$ không làm thay đổi $\kappa(x)$. Nhưng vành của thớ có thể có các phần tử lũy linh khác không ngay cả khi $B$ không có.

Với $A = \mathbb{Z}$ và $B = \mathbb{Z}[x]$, thớ trên $(p)$ là $\operatorname{Spec}\mathbb{F}_p[x]$, và trên $(0)$ nó là $\operatorname{Spec}\mathbb{Q}[x]$. Với $B = \mathbb{Z}[x]/(F)$, thớ trên $(p)$ là $\operatorname{Spec}\mathbb{F}_p[x]/(\bar F)$.

## Các số nguyên Gauss

::: example ex:aff-gaussian (Ba loại thớ)
Với $B = \mathbb{Z}[i] = \mathbb{Z}[x]/(x^2 + 1)$, thớ trên $(p)$ có vành $\mathbb{F}_p[x]/(x^2 + 1)$.

1. Trên $2$ vành là $\mathbb{F}_2[x]/(x + 1)^2$. Với $\varepsilon = x + 1$, đây là $\mathbb{F}_2[\varepsilon]$. Thớ là một điểm kép. Trong $\mathbb{Z}[i]$ điều này nói rằng $2 = -i(1 + i)^2$.
2. Trên $3$ vành là trường $\mathbb{F}_9$. Thớ là một điểm với trường thặng dư bậc $2$. Số $3$ là một số nguyên tố của $\mathbb{Z}[i]$.
3. Trên $5$ vành là $\mathbb{F}_5[x]/(x - 2) \times \mathbb{F}_5[x]/(x - 3)$, hai bản sao của $\mathbb{F}_5$. Thớ có hai điểm. Trong $\mathbb{Z}[i]$ ta có $5 = (2 + i)(2 - i)$.
4. Trên $(0)$ vành là $\mathbb{Q}(i)$, một điểm với trường thặng dư bậc $2$ trên $\mathbb{Q}$.
:::

Các vành khác nhau, nhưng cả bốn đều có số chiều $2$ trên trường thặng dư của điểm nằm dưới. Trong @fig:aff-gaussian ta thấy các thớ đến $29$. Bây giờ ta chứng minh rằng không có điều gì khác xảy ra.

::: figure fig:aff-gaussian {fig=g13-aff-gaussian width=0.95}
Phổ của $\mathbb{Z}[i]$ trên phổ của $\mathbb{Z}$, với các số nguyên tố đến $29$. Chương trình tìm các nhân tử của $x^2 + 1$ modulo $p$. Hai chấm: $p$ là tích của hai số nguyên tố Gauss không liên kết với nhau, và một trong hai số đó được ghi ra. Một chấm rỗng: $p$ là một số nguyên tố Gauss, với trường thặng dư có $p^2$ phần tử. Chấm có vòng tròn trên $2$ là một điểm kép.
:::

::: proposition prop:aff-fibre-degree (Các điểm được đếm theo bậc của chúng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $B$ là một $A$-đại số và là một $A$-môđun tự do hạng $n$, và cho $y \in \operatorname{Spec} A$. Thớ trên $y$ có hữu hạn điểm $x_1, \dots, x_r$. Vành của nó là tích của các vành địa phương $F_1, \dots, F_r$ của nó tại các điểm này, và
$$ \sum_{i = 1}^r e_i \, [\kappa(x_i) : \kappa(y)] = n , $$ {#eq:aff-degree}
trong đó $e_i \ge 1$ là độ dài của vành $F_i$ như một môđun trên chính nó.
:::

::: proof
Vành $F = B \otimes_A \kappa(y)$ là một không gian vectơ có số chiều $n$ trên $\kappa(y)$, vì $B \cong A^n$. Vậy nó là một vành Artin (@prop:nart-finite-algebra), và nó là tích của hữu hạn vành địa phương Artin $F_1, \dots, F_r$ (@thm:nart-structure). Phổ của một tích hữu hạn là hợp rời của các phổ (@exr:aff-product), và mỗi $F_i$ có một iđêan nguyên tố. Vậy các điểm là $x_1, \dots, x_r$, và $F_i$ là vành địa phương tại $x_i$. Một dãy hợp thành của $F_i$ có $e_i$ bước, và mỗi thương đẳng cấu với trường thặng dư $\kappa(x_i)$. Vậy $F_i$ có số chiều $e_i[\kappa(x_i) : \kappa(y)]$ trên $\kappa(y)$. Tổng của các số chiều này là $n$.
:::

Với $\mathbb{Z}[i]$ ta có $n = 2$. Vậy một thớ thuộc một trong ba loại: hai điểm với $e = 1$ và bậc $1$, một điểm với $e = 1$ và bậc $2$, hoặc một điểm với $e = 2$ và bậc $1$. Theo @prop:ufd-gaussian-mod-p và @thm:ufd-gaussian-primes, loại thứ nhất xảy ra với $p \equiv 1$ modulo $4$, loại thứ hai với $p \equiv 3$ modulo $4$, và loại thứ ba chỉ với $p = 2$.

## Khi một thớ là rỗng

Mệnh đề trên cần giả thiết $B$ tự do. Nếu không, số trong @eq:aff-degree có thể thay đổi từ thớ này sang thớ khác. Chương 11 nghiên cứu điều kiện về tính phẳng, điều kiện này cấm một số bước nhảy như vậy.

::: example ex:aff-half-fibres (Một đường cong bỏ lỡ một điểm)
Cho $B = \mathbb{Z}[x]/(2x - 1)$. Vì $x$ là nghịch đảo của $2$, vành này là $\mathbb{Z}[1/2]$ (@prop:lclz-away-quotient), và $\operatorname{Spec} B \to \operatorname{Spec}\mathbb{Z}$ là phép bao hàm của tập mở $D(2)$. Trên một số nguyên tố lẻ $p$, thớ có vành $\mathbb{F}_p$, tức là một điểm. Trên $2$ vành là $\mathbb{F}_2[x]/(-1) = 0$, nên thớ là lược đồ rỗng. Vậy $\operatorname{Spec} B$ là một tập con đóng của đường thẳng afin trên $\mathbb{Z}$, còn ảnh của nó trong $\operatorname{Spec}\mathbb{Z}$ thì không đóng.
:::

::: check chk:aff-fibres
1. Tìm các thớ của $\operatorname{Spec}\mathbb{Z}[\sqrt{2}] \to \operatorname{Spec}\mathbb{Z}$ trên $2$, $3$ và $7$, cùng với các vành của chúng.
2. Cho $k[t] \to k[x, y]/(xy - t)$ là phép bao hàm. Với những $c \in k$ nào thì vành của thớ trên $t = c$ là một miền nguyên?
3. Tìm thớ của $\operatorname{Spec}\mathbb{Z}/12 \to \operatorname{Spec}\mathbb{Z}$ trên $2$, $3$, $5$ và trên $(0)$. Môđun $\mathbb{Z}/12$ có tự do trên $\mathbb{Z}$ không?
4. Với những đồng cấu vành $A \to B$ nào thì mọi thớ của $\operatorname{Spec} B \to \operatorname{Spec} A$ đều rỗng?
:::
