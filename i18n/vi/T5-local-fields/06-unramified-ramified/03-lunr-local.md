---
title: "Mở rộng không phân nhánh của trường địa phương"
source: content/T5-local-fields/06-unramified-ramified/03-lunr-local.md
source_hash: "5c76f817"
translator: agent
reviewed_by: ""
---

Trong mục này, $K$ là một trường địa phương và $k = \mathbb{F}_q$. Một trường hữu hạn có đúng một mở rộng với mỗi bậc, và mở rộng này được sinh bởi các căn của đơn vị. Định lý của mục trước chuyển điều này sang $K$.

::: corollary cor:lunr-each-degree (Với mỗi bậc có đúng một mở rộng không phân nhánh) {lean="none: chứng minh cần tương ứng giữa các mở rộng không phân nhánh và các mở rộng thặng dư, mà Mathlib không có"}
Cho $n \geq 1$.

1. Trong $\bar K$ có đúng một mở rộng không phân nhánh $K_n$ của $K$ có bậc $n$. Ta có $K_n = K(\zeta)$ với mọi căn của đơn vị $\zeta$ có cấp $q^n - 1$.
2. Mở rộng $K_n/K$ là mở rộng Galois và cyclic. Nhóm của nó được sinh bởi tự đẳng cấu $\varphi$ thỏa mãn
$$ \varphi(x) \equiv x^q \pmod{\mathfrak{m}_{K_n}} \quad \text{với mọi } x \in \mathcal{O}_{K_n} . $$ {#eq:lunr-frobenius}
Với mọi căn của đơn vị $\zeta \in K_n$ có cấp nguyên tố cùng nhau với $q$, ta có $\varphi(\zeta) = \zeta^q$.
3. Ta có $K_m \subseteq K_n$ khi và chỉ khi $m$ là ước của $n$.
4. Cho $\zeta \in \bar K$ là một căn của đơn vị có cấp $m$, với $m$ nguyên tố cùng nhau với $q$. Khi đó $K(\zeta) = K_r$, trong đó $r$ là cấp của $q$ trong $(\mathbb{Z}/m)^\times$.
:::

::: proof
*Phần 1.* Có một mở rộng $\mathbb{F}_{q^n}$ của $\mathbb{F}_q$, và đó là mở rộng Galois (@thm:ffld-existence, @thm:ffld-galois-cyclic). Định lý cho một mở rộng không phân nhánh $L$ có bậc $n$, và $L/K$ là mở rộng Galois. Gọi $L'$ là một mở rộng khác như vậy trong $\bar K$. Theo @thm:ffld-uniqueness, các trường thặng dư đẳng cấu với $\mathbb{F}_{q^n}$. Hai bản sao của $\mathbb{F}_{q^n}$ trong trường thặng dư của $\bar K$ thì bằng nhau, vì cả hai đều là tập nghiệm của $x^{q^n} - x$. Do đó $L$ và $L'$ đẳng cấu trên $K$. Một mở rộng Galois bằng mọi mở rộng đẳng cấu với nó trong $\bar K$, nên $L = L'$.

Trường $K_n$ chứa $q^n - 1$ căn của đơn vị có cấp là ước của $q^n - 1$, và mỗi lớp khác không có đúng một căn (@prop:lhen-roots-of-unity). Do đó mọi $\zeta \in \bar K$ có cấp $q^n - 1$ đều nằm trong $K_n$. Lớp của $\zeta$ sinh ra nhóm $\mathbb{F}_{q^n}^\times$, nên nó sinh ra $\mathbb{F}_{q^n}$ trên $\mathbb{F}_q$. Theo phần 2 của @thm:lunr-unramified, $K_n = K(\zeta)$.

*Phần 2.* Theo @cor:lunr-galois, nhóm này đẳng cấu với $\operatorname{Gal}(\mathbb{F}_{q^n}/\mathbb{F}_q)$, một nhóm cyclic với phần tử sinh $\alpha \mapsto \alpha^q$. Tự đẳng cấu $\varphi$ là phần tử có rút gọn này. Cả $\varphi(\zeta)$ và $\zeta^q$ đều là căn của đơn vị có cấp nguyên tố cùng nhau với $q$ và thuộc cùng một lớp, nên chúng bằng nhau.

*Phần 3.* Nếu $K_m \subseteq K_n$ thì bậc $m$ là ước của $n$. Nếu $m$ là ước của $n$ thì $q^m - 1$ là ước của $q^n - 1$, và phần 1 cho bao hàm thức.

*Phần 4.* Số $m$ là ước của $q^r - 1$, nên $K(\zeta) \subseteq K_r$. Theo phần 1 và @cor:lunr-galois, mở rộng $K_r/K$ là cyclic. Các lũy thừa $\varphi^i(\zeta) = \zeta^{q^i}$ với $0 \leq i < r$ đôi một khác nhau. Do đó $\zeta$ có $r$ phần tử liên hợp, và $[K(\zeta) : K] = r$.
:::

Tự đẳng cấu $\varphi$ được gọi là *tự đẳng cấu Frobenius* của $K_n/K$. Nó nâng [[frobenius-automorphism|tự đẳng cấu Frobenius]] $\alpha \mapsto \alpha^q$ của các trường thặng dư, nhưng nó không phải là ánh xạ $x \mapsto x^q$. Nó giữ cố định mọi phần tử của $K$.

::: figure fig:lunr-residue {fig=t5-lunr-residue width=0.9}
Bên trái là các trường nằm giữa $K$ và $K_{12}$, bên phải là các trường nằm giữa $\mathbb{F}_q$ và $\mathbb{F}_{q^{12}}$. Cả hai đều là dàn các ước của $12$. Phép rút gọn ánh xạ dàn này thành dàn kia. Hình vẽ như nhau đối với $K = \mathbb{F}_q((t))$ và đối với một mở rộng của $\mathbb{Q}_p$.
:::

@fig:lunr-residue cho thấy sự tương ứng này khi $n = 12$.

::: example ex:lunr-q3 (Mở rộng bậc hai không phân nhánh của $\mathbb{Q}_3$)
Ở đây $q = 3$ và $K_2 = \mathbb{Q}_3(\zeta_8)$. Cấp của $3$ modulo $4$ là $2$, nên ta cũng có $K_2 = \mathbb{Q}_3(i)$. Số $-2 \equiv 1 \pmod 3$ là một bình phương trong $\mathbb{Z}_3$. Ta viết $-2 = c^2$, và khi đó $\sqrt2 = \pm ci$. Do đó $\sqrt2 \in K_2$, và $\zeta_8 = \frac{1 + i}{\sqrt2}$ là một công thức cho căn của đơn vị. Tự đẳng cấu Frobenius thỏa mãn $\varphi(i) = i^3 = -i$ và $\varphi(\zeta_8) = \zeta_8^3$. Vành các số nguyên là $\mathbb{Z}_3[i]$, vì các lớp của $1, i$ là một cơ sở của $\mathbb{F}_9$.
:::

::: example ex:lunr-q2-cubic (Mở rộng bậc ba không phân nhánh của $\mathbb{Q}_2$)
Ở đây $q^3 - 1 = 7$, nên $K_3 = \mathbb{Q}_2(\zeta)$ với một căn của đơn vị $\zeta$ có cấp $7$. Các phần tử liên hợp của $\zeta$ là $\zeta$, $\varphi(\zeta) = \zeta^2$ và $\varphi^2(\zeta) = \zeta^4$. Gọi $\eta = \zeta + \zeta^2 + \zeta^4$ là vết của $\zeta$, một số thuộc $\mathbb{Z}_2$. Ba lũy thừa còn lại có tổng $\eta' = \zeta^3 + \zeta^5 + \zeta^6 = -1 - \eta$. Trong tích $\eta\eta'$, mỗi lũy thừa trong sáu lũy thừa xuất hiện một lần và $1$ xuất hiện ba lần, nên $\eta\eta' = 3 - 1 = 2$. Do đó
$$ \eta^2 + \eta + 2 = 0 . $$
Đa thức này có hai nghiệm trong $\mathbb{Z}_2$, mỗi lớp modulo $2$ có một nghiệm. Ta chọn $\zeta$ sao cho $\eta$ chẵn. Bước lặp $\eta \mapsto -2 - \eta^2$ cho $0, -2, -6, -38$, và $\eta \equiv -38 \equiv 26 \pmod{64}$.

Ba tích $\zeta^{1 + 2}$, $\zeta^{1 + 4}$, $\zeta^{2 + 4}$ có tổng $\eta'$, và $\zeta^{1 + 2 + 4} = 1$. Do đó đa thức tối tiểu của $\zeta$ trên $\mathbb{Q}_2$ là
$$ x^3 - \eta x^2 - (1 + \eta)x - 1 , $$
và rút gọn của nó là $x^3 + x + 1$. Bản thân đa thức $x^3 + x + 1$ cũng có các nghiệm sinh ra trường này, nhưng chúng không phải là căn của đơn vị. Theo phần 2 của @thm:lunr-unramified, nghiệm của mỗi đa thức trong hai đa thức này đều sinh ra vành $\mathcal{O}_{K_3}$.
:::

## Chuẩn của các phần tử khả nghịch

Đặt $L = K_n$. Chuẩn của một phần tử khả nghịch của $L$ là một phần tử khả nghịch của $K$. Có phải mọi phần tử khả nghịch của $K$ đều là chuẩn không? Trong một mở rộng phân nhánh, điều này sai: trường $\mathbb{Q}_3(\sqrt3)$ có các chuẩn $a^2 - 3b^2$, và một phần tử khả nghịch có dạng này đồng dư với $1$ modulo $3$. Trong một mở rộng không phân nhánh, điều này đúng, trên từng mức của lọc.

::: proposition prop:lunr-norm-units (Chuẩn của các phần tử khả nghịch trong trường hợp không phân nhánh) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $K$ là một trường địa phương và đặt $L = K_n$. Khi đó
$$ N_{L/K}(U_L^{(i)}) = U_K^{(i)} \quad \text{với mọi } i \geq 0 . $$ {#eq:lunr-norm-units}
Một phần tử $x \in K^\times$ là chuẩn của một phần tử của $L^\times$ khi và chỉ khi $n$ là ước của $v_K(x)$. Do đó nhóm chuẩn có chỉ số $n$ trong $K^\times$.
:::

::: proof
Ta xét chuẩn trên các nhóm thương của lọc. Phần tử $\pi$ là phần tử đơn trị hóa của cả hai trường. Chuẩn là tích của các phần tử liên hợp $\varphi^j(y)$ với $0 \leq j < n$, và nó ánh xạ $U_L^{(i)}$ vào $U_K^{(i)}$.

*Mức 0.* Với $y \in U_L$ thuộc lớp $\alpha$, lớp của $N_{L/K}(y)$ là $\alpha^{1 + q + \dots + q^{n - 1}} = \alpha^{(q^n - 1)/(q - 1)}$. Nhóm $\mathbb{F}_{q^n}^\times$ là nhóm cyclic cấp $q^n - 1$. Do đó ảnh của ánh xạ lũy thừa này có $q - 1$ phần tử, và ảnh đó là $\mathbb{F}_q^\times$.

*Mức $i \geq 1$.* Với $y = 1 + \pi^iz$, trong đó $z$ thuộc lớp $\alpha$, ta được
$$ N_{L/K}(y) = \prod_{j = 0}^{n - 1}(1 + \pi^i\varphi^j(z)) \equiv 1 + \pi^i\sum_{j = 0}^{n - 1}\varphi^j(z) \pmod{\pi^{i + 1}} . $$
Lớp của tổng là $\alpha + \alpha^q + \dots + \alpha^{q^{n - 1}}$. Đa thức này theo $\alpha$ có bậc $q^{n - 1}$, nên nó không đồng nhất bằng 0 trên $\mathbb{F}_{q^n}$. Nó là một ánh xạ $\mathbb{F}_q$-tuyến tính vào $\mathbb{F}_q$, nên nó là toàn ánh.

*Ghép các mức lại.* Cho $u \in U_K^{(i)}$. Ta tìm $y_i \in U_L^{(i)}$ sao cho $u/N_{L/K}(y_i) \in U_K^{(i + 1)}$, sau đó tìm $y_{i + 1} \in U_L^{(i + 1)}$ cho thương này, và cứ thế tiếp tục. Tích $y = y_iy_{i + 1}y_{i + 2} \cdots$ hội tụ và nằm trong $U_L^{(i)}$. Chuẩn là một ánh xạ liên tục, nên $N_{L/K}(y) = u$.

*Mọi phần tử.* Mỗi phần tử của $L^\times$ có dạng $\pi^jy$ với $y$ khả nghịch trong $\mathcal{O}_L$, và chuẩn của nó là $\pi^{nj}N_{L/K}(y)$. Do đó các chuẩn là các phần tử $\pi^{nj}u$ với $j \in \mathbb{Z}$ và $u \in U_K$.
:::

@fig:lunr-norm-units cho thấy các ánh xạ trên các mức. Trong Chương 7, cũng phương pháp này cho chỉ số của nhóm chuẩn đối với các mở rộng phân nhánh. Ở đó, trên một mức, ánh xạ không phải là toàn ánh.

::: figure fig:lunr-norm-units {fig=t5-lunr-norm-units width=0.85}
Chuẩn của một mở rộng không phân nhánh bậc $n$ trên các mức của các nhóm khả nghịch. Trên nhóm thương $\mathbb{F}_{q^n}^\times$ ở mức $0$, đó là chuẩn của các trường hữu hạn. Trên mỗi mức cao hơn, đó là vết $\mathbb{F}_{q^n} \to \mathbb{F}_q$. Mọi ánh xạ này đều là toàn ánh.
:::

::: example ex:lunr-norm-three (Số 3 là một chuẩn)
Trong $\mathbb{Q}_2(\sqrt5)$, đặt $\omega = \frac{1 + \sqrt5}2$. Chuẩn của $a + b\omega$ là $a^2 + ab - b^2$. Theo mệnh đề, mọi phần tử khả nghịch của $\mathbb{Z}_2$ đều có dạng này với $a, b \in \mathbb{Z}_2$. Với số $3$, ta tìm modulo $8$: khi $a = 3$ và $b = 1$, ta được $11 \equiv 3$. Thương $\frac3{11} \equiv 1 \pmod 8$ là một bình phương $c^2$ trong $\mathbb{Z}_2$, nên $3$ là chuẩn của $c(3 + \omega)$. Số $2$ không phải là một chuẩn, vì định giá của nó lẻ.
:::

::: check chk:lunr-local
1. Đặt $K = \mathbb{Q}_2$. Với mỗi cấp $7$, $11$ và $15$, hãy tìm số $n$ nhỏ nhất sao cho $K_n$ chứa một căn của đơn vị có cấp đó.
2. Nhóm con của $\mathbb{Q}_5^\times$ gồm các chuẩn của các phần tử khác không của $\mathbb{Q}_5(\sqrt2)$ có lớn hơn nhóm các bình phương không?
3. Hãy chứng tỏ rằng $\varphi(x) = x^q$ không đúng với $x = 1 + \pi$.
:::
