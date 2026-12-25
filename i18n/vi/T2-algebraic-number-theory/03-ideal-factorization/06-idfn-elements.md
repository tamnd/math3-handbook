---
title: "Những gì còn đúng với các phần tử"
source: content/T2-algebraic-number-theory/03-ideal-factorization/06-idfn-elements.md
source_hash: "cfa5dd1d"
translator: agent
reviewed_by: ""
---

Bây giờ ta đi từ các iđêan trở về các số. Hai cách phân tích của một số nguyên $\alpha$ của $K$ có thể khác nhau đến mức nào? Iđêan $(\alpha)$ có một cách phân tích thành các nguyên tố, và nhóm lớp quyết định các nguyên tố đó kết hợp thành các số như thế nào.

## Cách phân tích là cách gom nhóm

Mọi phần tử khác không $\alpha \in \mathcal{O}_K$ không khả nghịch là một tích của các [[irreducible-element|phần tử bất khả quy]]. Nếu $\alpha$ không bất khả quy, thì $\alpha = \beta\gamma$ với $\lvert\operatorname{N}(\beta)\rvert$ và $\lvert\operatorname{N}(\gamma)\rvert$ nhỏ hơn $\lvert\operatorname{N}(\alpha)\rvert$ và lớn hơn $1$, và phép quy nạp theo chuẩn kết thúc chứng minh. Cho
$$ (\alpha) = \mathfrak{p}_1\mathfrak{p}_2 \cdots \mathfrak{p}_r . $$ {#eq:idfn-element}
Một ước của $\alpha$ sinh ra một tích của một số $\mathfrak{p}_i$. Vậy một cách phân tích của $\alpha$ là một cách xếp $\mathfrak{p}_1, \dots, \mathfrak{p}_r$ vào các nhóm có tích là iđêan chính, sao cho không phần nhỏ hơn nào của một nhóm có tích là iđêan chính. Điều này có ba hệ quả.

- $\alpha$ bất khả quy khi và chỉ khi $r \geq 1$ và không tích nào của một số nhưng không phải tất cả các $\mathfrak{p}_i$, với ít nhất một nhân tử, là iđêan chính.
- $\alpha$ chỉ có hữu hạn cách phân tích thành các phần tử bất khả quy, sai khác các phần tử khả nghịch và thứ tự.
- $\alpha$ là một phần tử nguyên tố khi và chỉ khi $(\alpha)$ là một iđêan nguyên tố, tức là $r = 1$.

Theo A7, @prop:dede-class-trivial, $\mathcal{O}_K$ là một [[unique-factorization-domain|miền phân tích duy nhất]] khi và chỉ khi mọi iđêan là iđêan chính, tức là khi $\operatorname{Cl}(K)$ tầm thường.

::: example ex:idfn-no-gcd (Không có ước chung lớn nhất)
Trong $\mathbb{Z}[\sqrt{-5}]$ các số $6$ và $2\alpha = 2 + 2\sqrt{-5}$ có các ước chung $2$ và $\alpha = 1 + \sqrt{-5}$. Một ước chung lớn nhất sẽ chia hết cho cả hai, nên chuẩn của nó sẽ là một bội của $\operatorname{N}(2) = 4$ và của $\operatorname{N}(\alpha) = 6$. Chuẩn đó cũng sẽ chia hết $\operatorname{N}(6) = 36$ và $\operatorname{N}(2\alpha) = 24$. Vậy chuẩn sẽ là $12$, nhưng $a^2 + 5b^2 = 12$ không có nghiệm. Các iđêan có ước chung lớn nhất $(6, 2\alpha) = \mathfrak{p}_2(\alpha) = \mathfrak{p}_2^2\mathfrak{p}_3$, có chuẩn $12$.
:::

## Hai lớp: độ dài còn giữ nguyên

::: definition def:idfn-half-factorial (Miền nửa giai thừa)
Ta gọi một miền nguyên là **miền nửa giai thừa** nếu nó có hai tính chất. Mọi phần tử khác không và không khả nghịch là một tích của các phần tử bất khả quy. Hai cách phân tích bất kỳ như vậy của cùng một phần tử có cùng số nhân tử.
:::

::: lean def:idfn-half-factorial
:::

Các phần tử khả nghịch không được đếm là nhân tử. Mọi miền phân tích duy nhất đều là nửa giai thừa. Số các nhân tử là độ dài của cách phân tích.

::: theorem thm:idfn-carlitz (Nhiều nhất hai lớp) {lean="none: định lý Carlitz cần một phép đếm đầy đủ các nhân tử bất khả quy qua nhóm lớp, mà Mathlib không có"}
Nếu $\operatorname{Cl}(K)$ có nhiều nhất hai phần tử, thì $\mathcal{O}_K$ là một miền nửa giai thừa. Nếu nhóm lớp có cấp $2$, và nếu cách phân tích @eq:idfn-element có $a$ nguyên tố là iđêan chính và $b$ nguyên tố không phải là iđêan chính, đếm cả số mũ, thì mọi cách phân tích của $\alpha$ có độ dài $a + b/2$.
:::

::: proof
Nếu $\operatorname{Cl}(K)$ tầm thường, thì $\mathcal{O}_K$ là một miền phân tích duy nhất. Cho $\operatorname{Cl}(K)$ có cấp $2$. Khi đó mọi tích của hai nguyên tố không chính là iđêan chính.

Cho $\pi$ bất khả quy và cho $(\pi)$ là tích của các nguyên tố $\mathfrak{p}_1, \dots, \mathfrak{p}_r$. Ở đây $r \geq 1$. Nếu một trong chúng là iđêan chính, chẳng hạn $\mathfrak{p}_i = (\gamma)$, thì $\gamma$ chia hết $\pi$ và không khả nghịch. Vậy $(\pi) = (\gamma)$ và $r = 1$. Nếu không nguyên tố nào là iđêan chính, thì $r \geq 2$, vì $(\pi)$ là iđêan chính. Tích $\mathfrak{p}_1\mathfrak{p}_2$ là iđêan chính, nên $r = 2$. Vậy $(\pi)$ là một nguyên tố chính hoặc là tích của hai nguyên tố không chính.

Bây giờ cho $\alpha = \pi_1 \cdots \pi_k$ với các $\pi_i$ bất khả quy. Mỗi nguyên tố chính trong @eq:idfn-element dùng một nhân tử $\pi_i$, và các nguyên tố không chính được dùng theo từng cặp. Vậy $k = a + b/2$, và số này chỉ phụ thuộc vào $\alpha$.
:::

@fig:idfn-lengths vẽ các cách phân tích của $6$ và của $21$ trong $\mathbb{Z}[\sqrt{-5}]$.

::: figure fig:idfn-lengths {fig=t2-idfn-lengths width=0.9}
Bên trái: bốn nhân tử nguyên tố của $(6)$ trong $\mathbb{Z}[\sqrt{-5}]$. Bên phải: bốn nhân tử nguyên tố của $(21)$, trong đó $\mathfrak{p}_7 = (7, 3 + \sqrt{-5})$. Không nguyên tố nào ở đây là iđêan chính, và mỗi cạnh là một số bất khả quy, phần tử sinh của tích hai đầu của nó. Một cách phân tích là một cặp cạnh cùng nhau chạm vào cả bốn nhân tử, vẽ bằng cùng một kiểu nét. Mọi cách phân tích có độ dài $2$.
:::

Bên phải cho thấy ba cách phân tích
$$ 21 = 3 \cdot 7 = (1 + 2\sqrt{-5})(1 - 2\sqrt{-5}) = (4 + \sqrt{-5})(4 - \sqrt{-5}) . $$ {#eq:idfn-21}
Trong $\mathbb{Z}[\sqrt{-26}]$ số $27$ có các cách phân tích có độ dài $3$ và $2$. Vậy định lý lại cho thấy rằng $\mathbb{Q}(\sqrt{-26})$ có nhiều hơn hai lớp.

Điều ngược lại của định lý cũng đúng. Carlitz đã chứng minh năm 1960 rằng $\mathcal{O}_K$ là nửa giai thừa khi và chỉ khi $\operatorname{Cl}(K)$ có nhiều nhất hai phần tử [@carlitz1960]. @exr:idfn-carlitz-converse chứng minh điều này từ hai sự kiện: nhóm $\operatorname{Cl}(K)$ hữu hạn, như Chương 6 chỉ ra, và mỗi lớp chứa một nguyên tố của $K$. Sự kiện thứ hai đúng với mọi trường số, nhưng ta không chứng minh nó ở đây.

## Các môđun còn giữ được, sai khác một iđêan

Một nhóm abel hữu hạn sinh không xoắn là tự do. Trên $\mathcal{O}_K$ điều này đúng sai khác một iđêan. Cho $M \neq 0$ là một $\mathcal{O}_K$-môđun hữu hạn sinh không xoắn. Nó là xạ ảnh theo A7, @prop:dede-torsion-free. Theo định lý Steinitz, mà A6, @thm:proj-steinitz, đã phát biểu và A7, @thm:dede-steinitz, đã chứng minh,
$$ M \cong \mathcal{O}_K^{r-1} \oplus \mathfrak{a} $$ {#eq:idfn-steinitz}
với một $r \geq 1$ và một iđêan khác không $\mathfrak{a}$. Số $r$ và lớp $[\mathfrak{a}]$ được xác định bởi $M$, và chúng xác định $M$ sai khác đẳng cấu. Vậy $M$ tự do khi và chỉ khi $[\mathfrak{a}] = 1$, và mọi môđun như vậy đều tự do khi và chỉ khi $\operatorname{Cl}(K)$ tầm thường.

::: example ex:idfn-modules (Các số nguyên của một trường lớn hơn)
Cho $K \subseteq L$ là các trường số và $r = [L : K]$. Vành $\mathcal{O}_L$ là một $\mathcal{O}_K$-môđun hữu hạn sinh không xoắn, nên $\mathcal{O}_L \cong \mathcal{O}_K^{r-1} \oplus \mathfrak{a}$. Nếu mọi iđêan của $\mathcal{O}_K$ là iđêan chính, thì $\mathcal{O}_L$ có một cơ sở trên $\mathcal{O}_K$, như nó có trên $\mathbb{Z}$. Trong trường hợp tổng quát lớp $[\mathfrak{a}]$ quyết định điều này.

Một tổng có thể tự do khi các phần của nó không tự do. Theo phần đầu của định lý Steinitz, $\mathfrak{p}_2 \oplus \mathfrak{p}_2 \cong \mathcal{O}_K \oplus \mathfrak{p}_2^2 = \mathcal{O}_K \oplus (2) \cong \mathcal{O}_K^2$ trong $\mathbb{Z}[\sqrt{-5}]$, mặc dù $\mathfrak{p}_2$ không phải là iđêan chính.
:::

::: check chk:idfn-elements
1. Mọi cách phân tích của $30$ trong $\mathbb{Z}[\sqrt{-5}]$ thành các phần tử bất khả quy có độ dài bao nhiêu?
2. $2$ có phải là một phần tử nguyên tố của $\mathbb{Z}[\sqrt{-26}]$ không? Nó có bất khả quy không?
3. Môđun nào trong các $\mathbb{Z}[\sqrt{-5}]$-môđun $\mathfrak{p}_2 \oplus \mathfrak{p}_3$ và $\mathbb{Z}[\sqrt{-5}] \oplus \mathfrak{p}_2$ là tự do?
:::
