---
title: Đa thức tổng quát
source: content/A5-galois-theory/09-quintic/01-quin-general.md
source_hash: "8f558783"
translator: agent
reviewed_by: ""
---

Một công thức như công thức Cardano lấy các hệ số của một đa thức làm các chữ cái. Nó đúng với mọi đa thức bậc ba vì nó đúng với đa thức bậc ba có các hệ số là những biến. Mục này biến đa thức bậc ba đó, và đa thức tương tự của nó ở mọi bậc, thành một mở rộng trường, rồi tính nhóm Galois của nó.

## Các nghiệm là những biến

Cho $K$ là một trường và $t_1, \dots, t_n$ là các biến. Viết $F = K(t_1, \dots, t_n)$ cho trường các hàm hữu tỉ theo chúng. Nhắc lại các đa thức đối xứng sơ cấp của @def:splf-symmetric:
$$ e_1 = \sum_i t_i , \quad e_2 = \sum_{i < j} t_it_j , \quad \dots , \quad e_n = t_1t_2 \cdots t_n . $$
Cho $E = K(e_1, \dots, e_n)$, một trường con của $F$. Đa thức
$$ f = (x - t_1)(x - t_2) \cdots (x - t_n) = x^n - e_1x^{n-1} + e_2x^{n-2} - \dots + (-1)^ne_n $$
có các hệ số trong $E$ và các nghiệm $t_1, \dots, t_n$ trong $F$. @fig:quin-general cho thấy hai trường này với $n = 3$.

::: figure fig:quin-general {fig=a5-quin-general width=0.9}
Đa thức bậc ba tổng quát. Trái: trường $F = K(t_1, t_2, t_3)$ trên $E = K(e_1, e_2, e_3)$, có bậc $3! = 6$. Phải: sáu phần tử của $S_3$ tác động lên $F$ bằng cách hoán vị $t_1, t_2, t_3$, các đỉnh của tam giác. Mỗi phần tử cố định $e_1 = t_1 + t_2 + t_3$, $e_2 = t_1t_2 + t_1t_3 + t_2t_3$ và $e_3 = t_1t_2t_3$.
:::

Mỗi $\pi \in S_n$ hoán vị các biến, nên cho một tự đẳng cấu vành của $K[t_1, \dots, t_n]$ trên $K$. Nó mở rộng lên trường các thương bằng $\pi(p/q) = \pi(p)/\pi(q)$. Vậy $S_n$ tác động lên $F$ bằng các tự đẳng cấu trên $K$, và mỗi tự đẳng cấu đó cố định mọi $e_i$. Tự đẳng cấu của $\pi \neq 1$ di chuyển một $t_i$ nào đó, nên tác động này trung thành.

::: theorem thm:quin-general-group (Nhóm của đa thức tổng quát) {lean="none: Mathlib không tính nhóm Galois của đa thức tổng quát trên trường các hàm đối xứng, và phép tính này được để lại cho một lượt sau"}
Cho $K$ là một trường, $F = K(t_1, \dots, t_n)$ và $E = K(e_1, \dots, e_n)$. Khi đó:

1. $F$ là một trường phân rã của $f = \prod_i (x - t_i)$ trên $E$;
2. $E$ là trường cố định $F^{S_n}$, $[F : E] = n!$ và $\operatorname{Gal}(F/E) = S_n$, tác động lên các nghiệm $t_1, \dots, t_n$ bằng mọi hoán vị;
3. các $e_i$ độc lập đại số trên $K$: nếu $q \in K[y_1, \dots, y_n]$ và $q(e_1, \dots, e_n) = 0$, thì $q = 0$.
:::

::: proof
1. Các nghiệm của $f$ là $t_1, \dots, t_n$, và chúng sinh ra $F$ trên $K$, nên trên $E$ cũng vậy. Vậy $F$ là một trường phân rã của $f$ trên $E$, và $[F : E] \leq n!$ theo @prop:splf-degree-bound. Phần 2 cho thấy đẳng thức xảy ra.

2. Nhóm $S_n$ tác động trung thành lên $F$, nên nó là một nhóm hữu hạn các tự đẳng cấu của $F$. Cho $F^{S_n}$ là trường cố định của nó. Theo định lý Artin (@thm:ftgt-artin), $[F : F^{S_n}] = n!$ và $\operatorname{Gal}(F/F^{S_n}) = S_n$. Mỗi $e_i$ được $S_n$ cố định, nên $E \subseteq F^{S_n}$. Theo công thức tháp,
$$ n! \geq [F : E] = [F : F^{S_n}]\,[F^{S_n} : E] = n!\,[F^{S_n} : E] . $$
Vậy $[F^{S_n} : E] = 1$, tức là $E = F^{S_n}$, và $[F : E] = n!$. Khi đó $\operatorname{Gal}(F/E) = S_n$.

3. Đây là tính duy nhất trong @thm:splf-symmetric-fundamental. Đa thức $0 \in K[t_1, \dots, t_n]$ là đối xứng, và nó bằng cả $0(e_1, \dots, e_n)$ lẫn $q(e_1, \dots, e_n)$, nên $q = 0$.
:::

Phần 2 chứa một mệnh đề về các hàm hữu tỉ. Một hàm hữu tỉ theo $t_1, \dots, t_n$ không đổi dưới mọi hoán vị là một hàm hữu tỉ theo $e_1, \dots, e_n$. Định lý cơ bản về các đa thức đối xứng nói điều tương tự cho các đa thức, và nó là nguồn gốc của phần 3.

## Đa thức tổng quát

Phần 3 nói rằng các hệ số của $f$ hành xử như những chữ cái độc lập. Vậy đa thức có các hệ số là những chữ cái có cùng nhóm Galois.

::: definition def:quin-general-polynomial (Đa thức tổng quát)
Cho $K$ là một trường và $s_1, \dots, s_n$ là các biến. **Đa thức tổng quát** bậc $n$ trên $K$ là
$$ g = x^n - s_1x^{n-1} + s_2x^{n-2} - \dots + (-1)^ns_n $$
trong $K(s_1, \dots, s_n)[x]$.
:::

::: lean def:quin-general-polynomial
:::

Theo phần 3 của @thm:quin-general-group, ánh xạ vành $K[s_1, \dots, s_n] \to K[e_1, \dots, e_n]$ với $s_i \mapsto e_i$ là toàn ánh và có hạt nhân 0. Nó là một đẳng cấu, nên mở rộng thành một đẳng cấu trường $K(s_1, \dots, s_n) \to E$ gửi $g$ thành $f$. Theo tính duy nhất của trường phân rã (@thm:splf-uniqueness), đa thức tổng quát $g$ có nhóm Galois $S_n$ trên $K(s_1, \dots, s_n)$. Các nghiệm của nó là $n$ phần tử mới $t_1, \dots, t_n$, và mọi hoán vị của chúng là một tự đẳng cấu.

Với $n = 2$, đây là công thức nghiệm bậc hai. Trường $E(\sqrt{\Delta})$ với $\Delta = (t_1 - t_2)^2 = e_1^2 - 4e_2$ là toàn bộ $F$, vì $t_1 = (e_1 + \sqrt\Delta)/2$. Với $n = 3$, nhóm $S_3$ giải được với dây chuyền $S_3 \supset A_3 \supset 1$, và @thm:kumm-cubic đi theo dây chuyền này.

::: pitfall pit:quin-specialize (Một phép đặc biệt hóa có thể có nhóm nhỏ hơn)
Thay các chữ cái $s_i$ bằng các số có thể làm nhóm nhỏ đi. Đa thức bậc hai tổng quát có nhóm $S_2$, nhưng $x^2 - 3x + 2 = (x - 1)(x - 2)$ có nhóm tầm thường trên $\mathbb{Q}$. Một định lý về đa thức tổng quát nói về các công thức theo các chữ cái $s_i$, không nói về từng đa thức có hệ số bằng số.
:::

::: check chk:quin-general
1. Với $n = 3$, viết $t_1^2 + t_2^2 + t_3^2$ thành một đa thức theo $e_1, e_2, e_3$.
2. Nhóm con nào của $S_3$ cố định $\delta = (t_1 - t_2)(t_1 - t_3)(t_2 - t_3)$? Bậc của $E(\delta)$ trên $E$ là bao nhiêu?
3. Vì sao chứng minh của @thm:quin-general-group cần định lý Artin thay vì định lý cơ bản của lý thuyết Galois?
:::
