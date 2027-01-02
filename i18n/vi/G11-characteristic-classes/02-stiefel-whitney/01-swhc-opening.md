---
title: "Dải Möbius có thể là một tổng không?"
source: content/G11-characteristic-classes/02-stiefel-whitney/01-swhc-opening.md
source_hash: "9aecb7d6"
translator: agent
reviewed_by: ""
---

Lấy một phân thớ đường thực $L$ trên một không gian $X$, với một mêtric, và một vòng $\omega \colon S^1 \to X$. Chọn một vectơ đơn vị trong thớ trên điểm đầu của vòng, và mang nó dọc theo vòng một cách liên tục. Ở cuối vòng, vectơ trở về thớ ban đầu, nên nó hoặc là vectơ lúc đầu, hoặc là vectơ đối của vectơ đó. Trong trường hợp thứ hai, đường thẳng *bị lật* dọc theo vòng. @fig:swhc-turning vẽ điều này với dải Möbius.

::: figure fig:swhc-turning {fig=g11-swhc-turning width=0.9}
Một vòng $\omega$ trong một mặt và một phân thớ đường dọc theo nó. Một vectơ đơn vị $v$ tại điểm đầu được mang đi một vòng. Nó trở về thành $-v$, nên đường thẳng bị lật dọc theo $\omega$. Dọc theo vòng, phân thớ là một dải Möbius.
:::

Câu trả lời không phụ thuộc vào các lựa chọn. Một phép đồng luân của các vòng không làm thay đổi nó, và với tích của các vòng thì các câu trả lời cộng lại. Vậy với $X$ liên thông đường, nó là một đồng cấu $\pi_1(X, x_0) \to \mathbb{Z}/2$, và theo @prop:coh-h1-hom nó là một lớp trong $H^1(X; \mathbb{Z}/2)$. Lớp này là *lớp Stiefel-Whitney* thứ nhất của $L$. Mục 2.7 chứng minh rằng nó xác định phân thớ đường.

Bây giờ hãy đặt một câu hỏi trông có vẻ đơn giản. Dải Möbius $M$ trên $S^1$ có một lớp khác không. Vậy $M$ có phải là một hạng tử trực tiếp của một phân thớ tầm thường không? Câu trả lời là có, vì $M \oplus M$ là tầm thường. Mục 2.5 chứng tỏ điều này: $T\mathbb{R}P^1 \oplus \varepsilon^1 \cong \gamma \oplus \gamma$, và $T\mathbb{R}P^1$ là tầm thường. Vậy lớp của một tổng phải là một tổng hoặc một tích của các lớp theo một cách nào đó, và hai lớp khác không có thể triệt tiêu nhau.

Một phân thớ hạng $2$ trên $\mathbb{R}P^2$ có thể có nhiều hơn. Lớp thứ nhất của nó nằm trong $H^1(\mathbb{R}P^2; \mathbb{Z}/2) = \mathbb{Z}/2$, và một lớp thứ hai có thể nằm trong $H^2(\mathbb{R}P^2; \mathbb{Z}/2) = \mathbb{Z}/2$. Phân thớ tiếp xúc có một lớp thứ hai khác $0$, và đây là lý do mỗi trường vectơ trên $\mathbb{R}P^2$ có một không điểm. Chương này dựng cho mỗi phân thớ thực $E$ một lớp $w_i(E) \in H^i(X; \mathbb{Z}/2)$ ở mỗi bậc. Đó là các *lớp Stiefel-Whitney*. Tổng của chúng $w(E) = 1 + w_1(E) + w_2(E) + \cdots$ tuân theo quy tắc $w(E \oplus F) = w(E) \, w(F)$.

Quy tắc này trả lời các câu hỏi về đa tạp. Với $\mathbb{R}P^n$, các lớp là các đa thức theo một lớp $a$ bậc $1$, và Mục 2.5 chứng minh rằng $w(T\mathbb{R}P^n) = (1 + a)^{n+1}$. Khi đó các hệ số nhị thức modulo $2$ quyết định $\mathbb{R}P^n$ có khả song không, nó có dìm được vào một $\mathbb{R}^{N}$ cho trước không, và nó có là biên của một đa tạp compact không. Các câu trả lời như sau. Nó khả song chỉ khi $n + 1$ là một lũy thừa của $2$. Nó không dìm được vào $\mathbb{R}^{2n-2}$ khi $n$ là một lũy thừa của $2$. Nó không phải là một biên khi $n$ chẵn.

Trong chương này, $H^*(X)$ là đối đồng điều kỳ dị $H^*(X; \mathbb{Z}/2)$, trừ khi văn bản nêu tên một vành khác. Mọi phân thớ đều là phân thớ thực. Ta viết $\operatorname{Gr}_k$ cho $\operatorname{Gr}_k(\mathbb{R}^\infty)$ với phân thớ phổ dụng $\gamma_k$, và $\gamma = \gamma_1$ cho phân thớ đường tự nhiên trên $\mathbb{R}P^\infty = \operatorname{Gr}_1$. Mục 2.3 chứng minh rằng $H^*(\mathbb{R}P^\infty) = \mathbb{Z}/2[a]$ với $a$ có bậc $1$.

::: check chk:swhc-opening

1. Cho $L$ là phân thớ đường tầm thường trên $X$. Dọc theo những vòng nào thì $L$ bị lật?
2. Vòng $\omega$ đi hai lần quanh đường tròn của dải Möbius. Dải có bị lật dọc theo $\omega$ không?
3. Trên $S^1$, đặt $u = w_1(M) \neq 0$. Hãy dùng quy tắc $w(E \oplus F) = w(E) \, w(F)$ và $H^2(S^1) = 0$ để tính $w(M \oplus M)$. Câu trả lời có phù hợp với sự kiện $M \oplus M$ là tầm thường không?
:::
