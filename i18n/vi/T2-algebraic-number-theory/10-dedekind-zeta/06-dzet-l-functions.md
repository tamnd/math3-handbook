---
title: "Các trường chia đường tròn và các hàm L"
source: content/T2-algebraic-number-theory/10-dedekind-zeta/06-dzet-l-functions.md
source_hash: "1fac9773"
translator: agent
reviewed_by: ""
---

Có vô hạn số nguyên tố tận cùng bằng $7$ không? T1 phát biểu câu trả lời tổng quát mà không chứng minh (@thm:cheb-dirichlet). Công thức số lớp của một trường chia đường tròn chứng minh nó. Để làm điều này, ta phân tích hàm zeta của $\mathbb{Q}(\zeta_m)$ thành một tích các chuỗi, mỗi chuỗi cho một đặc trưng modulo $m$.

## Các đặc trưng modulo m

A5 nghiên cứu các [[character-of-group|đặc trưng của một nhóm]]. Với một nhóm abel hữu hạn $G$, cho $\hat G$ là nhóm mọi đồng cấu $\chi \colon G \to \mathbb{C}^{\times}$. Ta viết $1$ cho đặc trưng có giá trị hằng $1$.

::: lemma lem:dzet-characters (Các đặc trưng của một nhóm abel hữu hạn)
Cho $G$ là một nhóm abel hữu hạn có cấp $N$.

1. Nhóm $\hat G$ có cấp $N$.
2. Với mỗi $g \neq 1$ trong $G$, có một $\chi \in \hat G$ với $\chi(g) \neq 1$.
3. Với $\chi \in \hat G$, tổng $\sum_{g \in G}\chi(g)$ là $N$ nếu $\chi = 1$, và $0$ nếu không. Với $g \in G$, tổng $\sum_{\chi \in \hat G}\chi(g)$ là $N$ nếu $g = 1$, và $0$ nếu không.
4. Nếu $g \in G$ có cấp $f$ thì $\displaystyle\prod_{\chi \in \hat G}(1 - \chi(g)T) = (1 - T^f)^{N/f}$.
:::

::: proof
*Phần 1 và 2.* Theo @thm:fab-structure, ta có thể lấy $G = \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$. Một đặc trưng được xác định bởi các giá trị của nó tại $t$ phần tử sinh chuẩn, và giá trị tại phần tử thứ $i$ có thể là một căn bậc $d_i$ bất kỳ của đơn vị. Điều này cho $d_1 \cdots d_t = N$ đặc trưng. Nếu $g = (g_1, \dots, g_t)$ có $g_i \not\equiv 0 \pmod{d_i}$ thì đặc trưng $\chi(x) = e^{2\pi ix_i/d_i}$ có $\chi(g) \neq 1$.

*Phần 3.* Nếu $\chi(h) \neq 1$ với một $h$ nào đó thì $\chi(h)\sum_g\chi(g) = \sum_g\chi(hg) = \sum_g\chi(g)$, nên tổng là $0$. Nếu $g \neq 1$, lấy $\psi$ với $\psi(g) \neq 1$ theo phần 2. Khi đó $\psi(g)\sum_\chi\chi(g) = \sum_\chi(\psi\chi)(g) = \sum_\chi\chi(g)$, nên tổng này cũng là $0$.

*Phần 4.* Ánh xạ $\chi \mapsto \chi(g)$ là một đồng cấu từ $\hat G$ tới nhóm các căn bậc $f$ của đơn vị. Ảnh của nó là nhóm các căn bậc $f'$ của đơn vị với một $f' \mid f$ nào đó. Khi đó $\chi(g^{f'}) = 1$ với mọi $\chi$, nên $g^{f'} = 1$ theo phần 2, và $f' = f$. Mỗi giá trị được nhận bởi $N/f$ đặc trưng. Tích của $1 - \eta T$ theo mọi căn bậc $f$ của đơn vị $\eta$ là $1 - T^f$.
:::

::: lean lem:dzet-characters
:::

Một *đặc trưng modulo $m$* là một đặc trưng $\chi$ của nhóm $(\mathbb{Z}/m\mathbb{Z})^{\times}$. Ta mở rộng nó ra mọi số nguyên: $\chi(a)$ là giá trị tại lớp của $a$ nếu $\gcd(a, m) = 1$, và $\chi(a) = 0$ nếu không. Theo phần 1, có $\varphi(m)$ đặc trưng như vậy. Chẳng hạn, $\chi_d$ là một đặc trưng modulo $\lvert d\rvert$ theo @thm:qfld-character.

Cho $m' \mid m$ và cho $\psi$ là một đặc trưng modulo $m'$. Khi đó $\chi(a) = \psi(a)$ với $\gcd(a, m) = 1$ xác định một đặc trưng modulo $m$. Ta nói rằng $\chi$ *đến từ* $\psi$, và từ môđun $m'$. Vì $(\mathbb{Z}/m\mathbb{Z})^{\times}$ ánh xạ lên $(\mathbb{Z}/m'\mathbb{Z})^{\times}$ nên các $\psi$ khác nhau cho các $\chi$ khác nhau. Một đặc trưng $\chi$ đến từ $m'$ khi và chỉ khi $\chi(a) = 1$ với mọi $a \equiv 1 \pmod{m'}$ nguyên tố cùng nhau với $m$.

Giả sử $\chi$ đến từ $m_1$ và từ $m_2$. Khi đó nó đến từ $m_0 = \gcd(m_1, m_2)$. Để thấy điều này, cho $a \equiv 1 \pmod{m_0}$ nguyên tố cùng nhau với $m$. Có một số nguyên $b$ với $b \equiv 1 \pmod{m_1}$ và $b \equiv a \pmod{m_2}$, và nó nguyên tố cùng nhau với $m_1$ và $m_2$. Một lớp nguyên tố cùng nhau với $m' = \operatorname{lcm}(m_1, m_2)$ chứa những số nguyên nguyên tố cùng nhau với $m$, nên ta có thể chọn $b$ nguyên tố cùng nhau với $m$. Khi đó $\chi(b) = 1$, và $\chi(a) = \chi(b)$ vì $a/b \equiv 1 \pmod{m_2}$. Vậy có một môđun nhỏ nhất $m_\chi$ mà $\chi$ đến từ đó, và nó chia hết mọi môđun khác như vậy. Nó là *dẫn tử* của $\chi$. Đặc trưng modulo $m_\chi$ đứng sau $\chi$ được viết là $\chi^*$, và một đặc trưng với $\chi = \chi^*$ được gọi là *nguyên thủy*. Ta có $\chi^*(a) = \chi(a)$ với $\gcd(a, m) = 1$. Với các $a$ khác, giá trị $\chi(a)$ là $0$, nhưng $\chi^*(a)$ có thể khác $0$. Với $\chi = 1$, dẫn tử là $1$, và $\chi^*(a) = 1$ với mọi $a$.

## Các hàm L

::: definition def:dzet-l-function (Hàm L Dirichlet)
Ta gọi **hàm L Dirichlet** của một đặc trưng $\chi$ modulo $m$ là
$$ L(s, \chi) = \sum_{a=1}^{\infty} \frac{\chi(a)}{a^s} . $$
:::

::: lean def:dzet-l-function
:::

Chuỗi hội tụ tuyệt đối với $\operatorname{Re} s > 1$. Vì $\chi(ab) = \chi(a)\chi(b)$ với mọi $a, b$ nên chứng minh của tích Euler cho $\zeta(s)$ cho ở đó
$$ L(s, \chi) = \prod_p \frac{1}{1 - \chi(p)p^{-s}} . $$ {#eq:dzet-l-euler}
Với đặc trưng modulo $1$, đây là $\zeta(s)$. Cho $\chi \neq 1$. Theo phần 3 của @lem:dzet-characters, tổng của $\chi(a)$ trên $m$ số nguyên liên tiếp là $0$. Vậy các tổng $\chi(1) + \dots + \chi(N)$ có giá trị tuyệt đối nhiều nhất là $m$. Theo @prop:dzet-half-plane với $b = 0$, chuỗi hội tụ với $\operatorname{Re} s > 0$, và $L(s, \chi)$ chỉnh hình ở đó. Nói riêng, $L(1, \chi)$ là một số.

::: theorem thm:dzet-factorization (Hàm zeta của một trường chia đường tròn) {lean="none: hàm zeta của một trường chia đường tròn như một tích các hàm L cần tích Euler trên các iđêan nguyên tố và luật phân rã, mà Mathlib không có"}
Cho $m \geq 1$ và $K = \mathbb{Q}(\zeta_m)$. Khi đó với $\operatorname{Re} s > 1$
$$ \zeta_K(s) = \prod_{\chi} L(s, \chi^*) , $$
trong đó $\chi$ chạy qua $\varphi(m)$ đặc trưng modulo $m$.
:::

::: proof
Mọi tích Euler hội tụ tuyệt đối. Vậy chỉ cần so sánh các nhân tử tại mỗi số nguyên tố $p$. Cho $m = p^km'$ với $p \nmid m'$, và cho $f$ là cấp của $p$ modulo $m'$.

Theo @prop:cyfd-splitting, có $\varphi(m')/f$ iđêan nguyên tố trên $p$ trong $K$, và mỗi iđêan có bậc thặng dư $f$. Vậy nhân tử của $\zeta_K(s)$ tại $p$ là $(1 - p^{-fs})^{-\varphi(m')/f}$.

Ở vế phải, $\chi^*(p) \neq 0$ nghĩa là $p$ không chia hết dẫn tử của $\chi$. Dẫn tử chia hết $m$, nên điều này nghĩa là nó chia hết $m'$, tức là $\chi$ đến từ một đặc trưng $\psi$ modulo $m'$. Khi đó $\chi^*(p) = \psi(p)$. Vậy nhân tử ở vế phải là tích của $(1 - \psi(p)p^{-s})^{-1}$ theo $\varphi(m')$ đặc trưng $\psi$ modulo $m'$. Theo phần 4 của @lem:dzet-characters, với $G = (\mathbb{Z}/m'\mathbb{Z})^{\times}$, $g$ là lớp của $p$ và $T = p^{-s}$, nó là $(1 - p^{-fs})^{-\varphi(m')/f}$.
:::

Với $\chi$ thay cho $\chi^*$, công thức sẽ sai tại các số nguyên tố chia hết $m$. Hai vế của định lý là phân hình với $\operatorname{Re} s > 1 - 1/\varphi(m)$, nên chúng bằng nhau ở đó theo định lý đồng nhất.

::: example ex:dzet-zeta-12 (Bốn đặc trưng cho $\mathbb{Q}(\zeta_{12})$)
Nhóm $(\mathbb{Z}/12\mathbb{Z})^{\times} = \{1, 5, 7, 11\}$ có bốn đặc trưng. Các đặc trưng nguyên thủy đứng sau chúng là $1$, $\chi_{-4}$, $\chi_{-3}$ và $\chi_{12}$, một cho $\mathbb{Q}$ và một cho mỗi trường con bậc hai $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt{-3})$, $\mathbb{Q}(\sqrt3)$. Vậy $\zeta_K(s) = \zeta(s)L(s, \chi_{-4})L(s, \chi_{-3})L(s, \chi_{12})$. Tại $p = 2$, các đặc trưng $\chi_{-4}$ và $\chi_{12}$ là $0$, và $\chi_{-3}(2) = -1$. Tích của hai nhân tử kia là $(1 - 2^{-s})^{-1}(1 + 2^{-s})^{-1} = (1 - 4^{-s})^{-1}$. Nó ứng với một iđêan nguyên tố có chuẩn $4$, và quả thật $m' = 3$ và $f = 2$.
:::

## Không hàm L nào bằng không tại 1

::: corollary cor:dzet-nonvanishing (Các hàm L không triệt tiêu tại 1)
Cho $\chi \neq 1$ là một đặc trưng modulo $m$. Khi đó $L(1, \chi) \neq 0$.
:::

::: proof
Trong @thm:dzet-factorization, đặc trưng $1$ cho nhân tử $\zeta(s)$, có một cực điểm đơn tại $s = 1$. Mọi nhân tử khác chỉnh hình tại $s = 1$. Nếu một trong chúng là $0$ tại $s = 1$ thì không điểm này sẽ khử cực điểm, và tích sẽ chỉnh hình tại $s = 1$. Nhưng $\zeta_K$ có một cực điểm ở đó theo @thm:dzet-class-number-formula. Vậy $L(1, \chi^*) \neq 0$. Theo @eq:dzet-l-euler
$$ L(s, \chi) = L(s, \chi^*)\prod_{p \mid m}(1 - \chi^*(p)p^{-s}) $$
với $\operatorname{Re} s > 1$, và theo định lý đồng nhất thì cả với $\operatorname{Re} s > 0$. Tại $s = 1$, không nhân tử nào của tích hữu hạn là $0$, vì $\lvert\chi^*(p)p^{-1}\rvert < 1$.
:::

::: lean cor:dzet-nonvanishing
:::

::: theorem thm:dzet-dirichlet (Định lý Dirichlet về các số nguyên tố trong cấp số cộng)
Cho $m \geq 1$ và $\gcd(a, m) = 1$. Khi đó có một hằng số $C$ với
$$ \left\lvert \sum_{p \equiv a \, (m)} \frac{1}{p^s} - \frac{1}{\varphi(m)}\log\frac{1}{s - 1} \right\rvert \leq C \qquad \text{với } 1 < s < 2 . $$
Vậy có vô hạn số nguyên tố $p \equiv a \pmod m$.
:::

::: proof
Cho $1 < s < 2$. Trong chứng minh này, $O(1)$ là một hàm của $s$ với một cận không phụ thuộc vào $s$. Với một đặc trưng $\chi$ modulo $m$, cho
$$ \ell_\chi(s) = \sum_p\sum_{k=1}^{\infty}\frac{\chi(p)^k}{k\,p^{ks}} . $$
Chuỗi kép hội tụ tuyệt đối, và $e^{\ell_\chi(s)} = L(s, \chi)$ theo @eq:dzet-l-euler và chuỗi của lôgarit. Các số hạng với $k \geq 2$ cùng nhau có giá trị tuyệt đối nhiều nhất là $\sum_p\sum_{k \geq 2}p^{-k} = \sum_p\frac{1}{p(p-1)} \leq 1$. Vậy
$$ \sum_p\frac{\chi(p)}{p^s} = \ell_\chi(s) + O(1) . $$ {#eq:dzet-log-l}

*Đặc trưng $1$.* Ở đây $L(s, 1) = \zeta(s)\prod_{p \mid m}(1 - p^{-s})$. Hàm $(s-1)\zeta(s)$ liên tục và dương trên $[1, 2]$ với giá trị $1$ tại $s = 1$. Vậy số thực $\ell_1(s) = \log L(s, 1)$ là $\log\frac{1}{s-1} + O(1)$.

*Một đặc trưng $\chi \neq 1$.* Ta có $L(1, \chi) \neq 0$ theo @cor:dzet-nonvanishing. Vậy với $s$ trong một khoảng $(1, 1 + \delta)$ nào đó, số $L(s, \chi)$ nằm trong đĩa quanh $L(1, \chi)$ có bán kính $\frac12\lvert L(1, \chi)\rvert$. Trên đĩa này, có một lôgarit liên tục và bị chặn $\lambda$. Chuỗi $\ell_\chi$ hội tụ đều với $s \geq s_0 > 1$. Vậy $\ell_\chi(s) - \lambda(L(s, \chi))$ liên tục, và các giá trị của nó là các bội nguyên của $2\pi i$. Vậy nó là hằng số, và $\ell_\chi$ bị chặn trên $(1, 1 + \delta)$. Với $1 + \delta \leq s < 2$ ta có $\lvert\ell_\chi(s)\rvert \leq \sum_p\sum_k p^{-k(1+\delta)}$. Vậy $\ell_\chi(s) = O(1)$.

*Lớp của $a$.* Theo phần 3 của @lem:dzet-characters cho phần tử $pa^{-1}$, tổng $\sum_\chi\chi(a)^{-1}\chi(p)$ là $\varphi(m)$ với $p \equiv a \pmod m$, và nó là $0$ với mọi số nguyên tố khác. Vậy
$$ \sum_{p \equiv a \, (m)}\frac{1}{p^s} = \frac{1}{\varphi(m)}\sum_\chi\chi(a)^{-1}\sum_p\frac{\chi(p)}{p^s} = \frac{1}{\varphi(m)}\log\frac{1}{s-1} + O(1) . $$
Vế phải không bị chặn khi $s \to 1$. Một tổng hữu hạn thì sẽ bị chặn.
:::

::: lean thm:dzet-dirichlet
:::

Số hạng chính như nhau với mọi lớp $a$. Vậy không lớp nào được ưu tiên, và @fig:dzet-progressions cho thấy điều này với $m = 20$. Việc tỉ số của số các số nguyên tố tới $x$ trong hai lớp dần tới $1$ là một định lý sâu hơn, do de la Vallée Poussin chứng minh [@vallee1896].

::: figure fig:dzet-progressions {fig=t2-dzet-progressions width=0.85}
$1227$ số nguyên tố nhỏ hơn $10000$ khác $2$ và $5$, trong tám lớp modulo $20$ nguyên tố cùng nhau với $20$. Đường nét đứt là trung bình $1227/8$. Các số nguyên tố tận cùng bằng $7$ là các số của các lớp $7$ và $17$.
:::

::: check chk:dzet-l-functions
1. Liệt kê các đặc trưng modulo $5$ theo giá trị của chúng tại $2$. Các dẫn tử của chúng là gì?
2. Những đặc trưng nào modulo $15$ đến từ môđun $3$, và những đặc trưng nào đến từ môđun $5$?
3. Viết $\zeta_K(s)$ với $K = \mathbb{Q}(\zeta_8)$ thành một tích của bốn chuỗi, và tìm nhân tử của nó tại $p = 3$ và tại $p = 17$.
:::
