---
title: Các tính chất địa phương
source: content/A6-modules/07-injective-flat/06-injf-local.md
source_hash: "c048b419"
translator: agent
reviewed_by: ""
---

## Từng số nguyên tố một

Một nhóm abel hữu hạn $A$ là tổng trực tiếp của các địa phương hóa $A_{(p)}$ của nó, nên $A = 0$ khi và chỉ khi mỗi $A_{(p)}$ bằng $0$. Với $A = \mathbb{Z}/60$, các địa phương hóa là $\mathbb{Z}/4$, $\mathbb{Z}/3$ và $\mathbb{Z}/5$ tại $2$, $3$ và $5$, và bằng $0$ tại các số nguyên tố khác. Với $\mathbb{Q}/\mathbb{Z}$, địa phương hóa tại $p$ là $\mathbb{Z}(p^\infty)$ (@exr:injf-local-groups). @fig:injf-local cho thấy cả hai.

Các ánh xạ cũng có thể được kiểm tra theo cách này. Cho $f: \mathbb{Z} \to \mathbb{Z}$ là $x \mapsto 2x$. Tại một số nguyên tố $p \neq 2$, $f_{(p)}$ là phép nhân với $2$ trên $\mathbb{Z}_{(p)}$, và nó là song ánh, vì ở đó $2$ là phần tử khả nghịch. Tại $p = 2$, $f_{(2)}$ là đơn ánh nhưng không là toàn ánh, vì $1 \notin 2\mathbb{Z}_{(2)}$. Vậy $f$ là đơn ánh và không là toàn ánh, và số nguyên tố $2$ là nơi nó không là toàn ánh.

::: figure fig:injf-local {fig=a6-injf-local width=0.95}
Hai nhóm abel được nhìn theo từng số nguyên tố một. Các số nguyên tố $2, 3, 5, 7, 11$ được đánh dấu trên một đường thẳng. Phía trên mỗi số nguyên tố là địa phương hóa của $\mathbb{Z}/60$ tại đó: $\mathbb{Z}/4$, $\mathbb{Z}/3$, $\mathbb{Z}/5$, và $0$ tại $7$ và $11$. Phía dưới mỗi số nguyên tố là địa phương hóa của $\mathbb{Q}/\mathbb{Z}$, nhóm Prüfer $\mathbb{Z}(p^\infty)$.
:::

Với một iđêan tối đại $\mathfrak{m}$ và một ánh xạ $f: M \to N$, ta viết $f_{\mathfrak{m}}: M_{\mathfrak{m}} \to N_{\mathfrak{m}}$ cho $(R \setminus \mathfrak{m})^{-1} f$, tức là $f_{\mathfrak{m}}(x/s) = f(x)/s$.

::: theorem thm:injf-local-global (Từ địa phương đến toàn cục)
Cho $R$ là một vành giao hoán và $M$ là một $R$-môđun.

1. Nếu $M_{\mathfrak{m}} = 0$ với mỗi iđêan tối đại $\mathfrak{m}$ của $R$, thì $M = 0$.
2. Một ánh xạ tuyến tính $f: M \to N$ là đơn ánh khi và chỉ khi $f_{\mathfrak{m}}$ là đơn ánh với mỗi iđêan tối đại $\mathfrak{m}$. Nó là toàn ánh khi và chỉ khi $f_{\mathfrak{m}}$ là toàn ánh với mỗi $\mathfrak{m}$.
:::

::: proof
1. Cho $x \in M$ với $x \neq 0$. Tập $I = \{r \in R : rx = 0\}$ là một iđêan, và $1 \notin I$. Theo @prop:rquo-maximal-exists, $I$ nằm trong một iđêan tối đại $\mathfrak{m}$. Nếu $x/1 = 0$ trong $M_{\mathfrak{m}}$, thì $ux = 0$ với một $u \notin \mathfrak{m}$ nào đó. Nhưng khi đó $u \in I \subseteq \mathfrak{m}$, điều không thể xảy ra. Vậy $x/1 \neq 0$, và $M_{\mathfrak{m}} \neq 0$.

2. Đặt $K = \ker f$. Dãy $0 \to K \to M \xrightarrow{f} N$ là khớp, nên theo @prop:injf-localization-exact, $0 \to K_{\mathfrak{m}} \to M_{\mathfrak{m}} \to N_{\mathfrak{m}}$ là khớp, và $\ker f_{\mathfrak{m}} \cong K_{\mathfrak{m}}$. Nếu $f$ là đơn ánh, thì $K = 0$ và mỗi $K_{\mathfrak{m}} = 0$. Nếu mỗi $f_{\mathfrak{m}}$ là đơn ánh, thì mỗi $K_{\mathfrak{m}} = 0$, và $K = 0$ theo phần 1. Với toàn ánh, đặt $C = N/f(M)$. Dãy khớp $M \to N \to C \to 0$ cho dãy khớp $M_{\mathfrak{m}} \to N_{\mathfrak{m}} \to C_{\mathfrak{m}} \to 0$, nên $f_{\mathfrak{m}}$ là toàn ánh khi và chỉ khi $C_{\mathfrak{m}} = 0$. Phần 1 kết thúc chứng minh như trước.
:::

::: lean thm:injf-local-global
:::

Các iđêan tối đại của $\mathbb{Z}$ là các iđêan $p\mathbb{Z}$. Vậy một nhóm abel bằng $0$ khi mỗi $A_{(p)}$ bằng $0$, và một đồng cấu nhóm abel là đơn ánh hay toàn ánh khi nó như vậy tại mỗi số nguyên tố. Một số nguyên tố là không đủ: $\mathbb{Z}/3$ có $(\mathbb{Z}/3)_{(2)} = 0$.

Một tính chất của môđun hay của ánh xạ là địa phương khi nó đúng khi và chỉ khi nó đúng tại mỗi iđêan tối đại. Định lý nói rằng việc bằng $0$, việc là đơn ánh và việc là toàn ánh đều là các tính chất địa phương. Tính phẳng cũng là tính chất địa phương, và @exr:injf-flat-local chứng minh điều này cho các nhóm abel. Vành $R_{\mathfrak{m}}$ có đúng một iđêan tối đại, giống như $\mathbb{Z}_{(p)}$ (@prop:idom-local). Các phần tử không khả nghịch của nó là các phân số $a/s$ với $a \in \mathfrak{m}$, và chúng lập thành một iđêan. Chương 9 gọi các vành như vậy là vành địa phương, và nghiên cứu các môđun trên chúng. Một tính chất địa phương có thể được kiểm tra trên các vành địa phương, nơi các môđun dễ xử lý hơn.

::: check chk:injf-local
1. Với $f: \mathbb{Z}/12 \to \mathbb{Z}/12$, $x \mapsto 2x$, tìm các số nguyên tố $p$ sao cho $f_{(p)}$ không là đơn ánh.
2. Cho $M = \bigoplus_p \mathbb{Z}/p$, tổng lấy trên mọi số nguyên tố. Tìm $M_{(q)}$ với một số nguyên tố $q$.
3. Chứng minh rằng $x \mapsto 6x$ trên $\mathbb{Z}$ không là toàn ánh, bằng cách tìm các số nguyên tố mà tại đó địa phương hóa của nó không là toàn ánh.
:::
