---
title: Lời giải
source: content/A5-galois-theory/12-infinite-galois/solutions.md
source_hash: "fa15f393"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:igal-closure-fp
1. $\mathbb{F}_{p^4}$ và $\mathbb{F}_{p^6}$ nằm trong $\mathbb{F}_{p^{12}}$, vì 4 và 6 chia hết 12. $\mathbb{F}_{p^9}$ thì không, vì $9 \nmid 12$. Trường nhỏ nhất chứa $\mathbb{F}_{p^4}$ và $\mathbb{F}_{p^6}$ là $\mathbb{F}_{p^{12}}$, vì $\operatorname{lcm}(4, 6) = 12$.
2. $20 = 4 \cdot 5$, và $e_{20} = 16$ vì $16 \equiv 0 \pmod 4$ và $16 \equiv 1 \pmod 5$. $24 = 8 \cdot 3$, và $e_{24} = 16$ vì $16 \equiv 0 \pmod 8$ và $16 \equiv 1 \pmod 3$. Cả hai đều rút gọn thành $16 \bmod 4 = 0 = e_4$.
3. $\operatorname{Fr}^{-1}$ có họ của số nguyên $-1$, tức là $a_n = n - 1$. Với $n = 1, \dots, 6$, các số hạng là $0, 1, 2, 3, 4, 5$.
:::

::: answer chk:igal-limits
1. $-1 = (2, 8, 26)$, vì $-1 \equiv 3^k - 1 \pmod{3^k}$.
2. $5 \cdot 1 \equiv 1$ modulo 2 và 4, $5 \cdot 5 = 25 \equiv 1 \pmod 8$, và $5 \cdot 13 = 65 \equiv 1 \pmod{16}$. Vậy $1/5 = (1, 1, 5, 13, \dots)$.
3. Số nguyên 6 trong mọi nhân tử: $(6, 6, 6, \dots)$. Trong $\mathbb{Z}_2$, nó là dãy $(0, 2, 6, 6, \dots)$, trong $\mathbb{Z}_3$, nó là $(0, 6, 6, \dots)$, và trong $\mathbb{Z}_5$, nó là $(1, 6, 6, \dots)$.
:::

::: answer chk:igal-krull
1. Các phần tử $a$ với $a_6 = 1$, tức là các tự đẳng cấu trùng với $\operatorname{Fr}$ trên $\mathbb{F}_{p^6}$. Khi đó $a_2 = 1$ và $a_3 = 1$ theo tính tương thích, nên tại các tầng 2, 3 và 6, họ là $1, 1, 1$.
2. Nó không mở: một nhóm con mở có chỉ số hữu hạn theo @prop:igal-closed-open, còn $\widehat{\mathbb{Z}}$ vô hạn. Nó đóng: một phần tử trong bao đóng của nó bằng 0 tại mọi tầng $n$, nên nó bằng 0.
3. Ảnh của $\operatorname{Fr}$ sinh ra $\operatorname{Gal}(\mathbb{F}_{p^n}/\mathbb{F}_p)$, một nhóm cấp $n$, nên phép thu hẹp là toàn ánh. Thương theo hạt nhân là nhóm cấp $n$ này.
:::

::: answer chk:igal-fundamental
1. $6\widehat{\mathbb{Z}}$, tập các họ có $a_6 = 0$. Chỉ số của nó là $[\mathbb{F}_{p^6} : \mathbb{F}_p] = 6$, theo phần 3.
2. Cả hai đều có. Nhóm $\widehat{\mathbb{Z}}$ là abel, nên mọi nhóm con đều chuẩn tắc, và phần 4 áp dụng được. Trên $\mathbb{F}_p$, nhóm là $\mathbb{Z}_2$, và trên $\mathbb{F}_{p^2}$, nhóm là $2\mathbb{Z}_2$, cũng đẳng cấu với $\mathbb{Z}_2$.
3. Phần 1: trường cố định của $H$ có nhóm $\overline{H}$. Bao đóng của $\langle\operatorname{Fr}\rangle$ là $\widehat{\mathbb{Z}}$, nên cả hai nhóm con đều cố định trường cố định của $\widehat{\mathbb{Z}}$, tức là $\mathbb{F}_p$.
:::

::: answer chk:igal-cyclotomic
1. Phép liên hợp phức gửi $\zeta$ tới $\zeta^{-1}$, nên nó là $-1 \in \mathbb{Z}_5^\times$. Đến tầng $5^3$, nó là $(4, 24, 124)$.
2. Modulo 9, các lũy thừa của 2 là $2, 4, 8, 7, 5, 1$, nên cấp là 6. Modulo 27, cấp là $18 = 2 \cdot 3^2$, như trong @sec:igal-cyclotomic.
3. $\varphi(81)/2 = 54/2 = 27$.
:::

::: answer chk:igal-square-roots
1. Dãy này đổi dấu $\sqrt 2$ và $\sqrt 3$. Nó cố định $\sqrt 6$, vì $(-1)(-1) = 1$, và $\sqrt{30}$, vì $(-1)(-1)(+1) = 1$. Nó đổi dấu $\sqrt{10}$ và $\sqrt{15}$.
2. Theo phần 3 của @prop:igal-square-roots, các trường con bậc hai là các $\mathbb{Q}(\sqrt d)$ với $1 < d \mid 2 \cdot 3 \cdot 5 \cdot 7$. Có $2^4 - 1 = 15$ trường như vậy.
3. $W$ trù mật, nên bao đóng của nó là $G$. Nhưng $W$ đếm được còn $G$ thì không, nên $W \neq G$.
:::

::: answer chk:igal-absolute
1. $G_{\mathbb{F}_9} \cong \widehat{\mathbb{Z}}$, được sinh theo nghĩa tôpô bởi $x \mapsto x^9$.
2. $E = \mathbb{Q}(\sqrt 2, \sqrt 3)$ là một mở rộng Galois hữu hạn nằm trong $\overline{\mathbb{Q}}$. Thương của $G_{\mathbb{Q}}$ theo nhóm con chuẩn tắc mở $\operatorname{Gal}(\overline{\mathbb{Q}}/E)$ là $\operatorname{Gal}(E/\mathbb{Q})$, theo phần 4 của @thm:igal-fundamental.
3. $G_{\mathbb{R}}$ hữu hạn, nên mỗi nhóm con đều mở. Nhóm con $\{1\}$ cố định $\mathbb{C}$, và $G_{\mathbb{R}}$ cố định $\mathbb{R}$.
:::

## Bài tập

::: solution exr:igal-family-values
$14 = 2 \cdot 7$, và $e_{14} = 8$, vì $8 \equiv 0 \pmod 2$ và $8 \equiv 1 \pmod 7$. $18 = 2 \cdot 9$, và $e_{18} = 10$. $36 = 4 \cdot 9$, và $e_{36} = 28$, vì $28 = 4 \cdot 7$ và $28 = 3 \cdot 9 + 1$. Khi đó $28 \bmod 18 = 10 = e_{18}$, $28 \bmod 12 = 4 = e_{12}$ và $28 \bmod 9 = 1 = e_9$.
:::

::: solution exr:igal-three-adic
$-1 = (2, 8, 26, 80)$. Với $1/2$: $2 \cdot 2 = 4$, $2 \cdot 5 = 10$, $2 \cdot 14 = 28$ và $2 \cdot 41 = 82$ đồng dư với 1 modulo 3, 9, 27 và 81. Vậy $1/2 = (2, 5, 14, 41)$, và các tầng tương thích: $41 \equiv 14 \pmod{27}$, $14 \equiv 5 \pmod 9$ và $5 \equiv 2 \pmod 3$. Một nghịch đảo $x$ của 3 sẽ thỏa mãn $3x_1 \equiv 1 \pmod 3$, mà phương trình này không có nghiệm.
:::

::: solution exr:igal-fixed-fields
$\operatorname{Fr}^6$ cố định $x$ khi và chỉ khi $x^{p^6} = x$, nên trường cố định của nó là $\mathbb{F}_{p^6}$. Vì $\operatorname{Fr}^2 = \operatorname{Fr}^6\operatorname{Fr}^{-4}$ và $2$ chia hết 4 và 6, nhóm con thứ hai là $\langle\operatorname{Fr}^2\rangle$, với trường cố định $\mathbb{F}_{p^2}$. Theo phần 1 của @thm:igal-fundamental, các bao đóng là nhóm của các trường này, $6\widehat{\mathbb{Z}}$ và $2\widehat{\mathbb{Z}}$.
:::

::: solution exr:igal-count-3
Từ $\sum_{d \mid n} d\,N_d = 3^n$: $N_1 = 3$, $2N_2 = 9 - 3$, nên $N_2 = 3$, và $3N_3 = 27 - 3$, nên $N_3 = 8$. Cuối cùng, $4N_4 = 81 - 3 - 6 = 72$, nên $N_4 = 18$. Phép kiểm tra với $n = 4$ là $3 + 2 \cdot 3 + 4 \cdot 18 = 81$.
:::

::: solution exr:igal-sign-vector
$\varepsilon$ gửi $\sqrt d$ tới $\chi_d(\varepsilon)\sqrt d$. Vậy $\sqrt 6 \mapsto -\sqrt 6$, $\sqrt{10} \mapsto \sqrt{10}$, $\sqrt{15} \mapsto -\sqrt{15}$ và $\sqrt{30} \mapsto \sqrt{30}$. Vậy $\varepsilon$ nằm trong $H_{10}$ và $H_{30}$, và không nằm trong $H_6$ hay $H_{15}$.
:::

::: solution exr:igal-compute
`Compatible(Odd, 1000)` trả về true. Với $n = 1, \dots, 15$, `Match` trên các tầng $1, \dots, n$ cho
$$ k = 0, 0, 4, 4, 16, 16, 316, 736, 1576, 1576, 24256, 24256, 135136, 135136, 135136 , $$
duy nhất modulo bội chung nhỏ nhất của các tầng, mà giá trị cuối cùng là 360360. Số $k$ nhỏ nhất chỉ có thể thay đổi khi bội chung nhỏ nhất thay đổi, tại $n = 2, 3, 4, 5, 7, 8, 9, 11, 13$. Nó thay đổi tại mỗi giá trị này trừ $n = 2$ và $n = 4$, nơi $k$ cũ vẫn dùng được.

`CountIrreducible(2, n)` với $n = 1, \dots, 12$ cho $2, 1, 2, 3, 6, 9, 18, 30, 56, 99, 186, 335$, và `BruteIrreducible` cho cùng kết quả với $n \leq 8$. Với $n = 12$: $2 + 2 \cdot 1 + 3 \cdot 2 + 4 \cdot 3 + 6 \cdot 9 + 12 \cdot 335 = 4096 = 2^{12}$.

`FrobOrder` cho 4 với $x^4 + x + 1$, một đa thức bất khả quy bậc 4. Với $m = x^5 + x^4 + 1$, nó cho 6. Theo định lý phần dư Trung Hoa, $\mathbb{F}_2[x]/(m) \cong \mathbb{F}_4 \times \mathbb{F}_8$. Frobenius có cấp 2 trên nhân tử thứ nhất và cấp 3 trên nhân tử thứ hai, nên có cấp $\operatorname{lcm}(2, 3) = 6$ trên tích.
:::

::: solution exr:igal-lean
Viết lại $L$ thành trường cố định của nhóm của nó, thay nhóm đó bằng nhóm của $M$, rồi viết ngược lại.

```lean
import Mathlib.FieldTheory.Galois.Infinite

example {k K : Type*} [Field k] [Field K] [Algebra k K] [IsGalois k K]
    (L M : IntermediateField k K) (h : L.fixingSubgroup = M.fixingSubgroup) : L = M := by
  rw [← InfiniteGalois.fixedField_fixingSubgroup L, h,
    InfiniteGalois.fixedField_fixingSubgroup M]
```

Bổ đề này không cần tính hữu hạn, vì Mathlib chứng minh @prop:igal-extend cho mọi mở rộng đại số.
:::

::: solution exr:igal-finite-closed
Cho $\sigma \notin H$. Với mỗi $h \in H$, $h^{-1}\sigma \neq 1$, nên nó làm di chuyển một $\alpha_h \in L$ nào đó. Theo các phần 1 và 2 của @prop:igal-finite-pieces, có một $E \in \mathcal{E}$ chứa hữu hạn phần tử $\alpha_h$. Nếu có $h \in H$ nằm trong $\sigma N_E$ thì $h$ và $\sigma$ trùng nhau trên $E$, và $h^{-1}\sigma$ sẽ cố định $\alpha_h$. Vậy $\sigma N_E$ không giao với $H$, và $\sigma \notin \overline{H}$.

Nhóm tầm thường là hữu hạn, nên nó đóng. Với tập $\{\sigma\}$, cho $\tau \neq \sigma$. Khi đó $\sigma^{-1}\tau$ làm di chuyển một $\alpha$ nào đó, và với $E \ni \alpha$, tập $\tau N_E$ không chứa $\sigma$. Vậy $\overline{\{\sigma\}} = \{\sigma\}$.
:::

::: solution exr:igal-orders-two
Các cấp là $2, 6, 18, 54$, bằng $\varphi(3^k)$. Vậy 2 sinh ra $(\mathbb{Z}/3^k)^\times$ với $k \leq 4$. Với mọi $k$, viết $2 = (-1)(-2)$ với $-2 = 1 - 3$. Phép quy nạp của @exr:igal-units-3, với $1 - 3$ thay cho $1 + 3$, cho $-2$ có cấp $3^{k-1}$. Hai nhân tử giao hoán và có cấp nguyên tố cùng nhau, nên 2 có cấp $2 \cdot 3^{k-1} = \varphi(3^k)$. Cho $\tau \in \operatorname{Gal}(\mathbb{Q}(\zeta_{3^\infty})/\mathbb{Q})$ và $E \in \mathcal{E}$. Khi đó $E \subseteq \mathbb{Q}(\zeta_{3^k})$ với một $k$ nào đó, và có một lũy thừa $\sigma_2^m$ trùng với $\tau$ trên $\mathbb{Q}(\zeta_{3^k})$. Vậy $\sigma_2^m \in \tau N_E$, và $\langle\sigma_2\rangle$ trù mật. Nó không phải là cả nhóm. Nó đếm được, trong khi $\mathbb{Z}_3^\times$ không đếm được, vì nó chứa $1 + 3\mathbb{Z}_3 \cong \mathbb{Z}_3$ (@exr:igal-units-3).
:::

::: solution exr:igal-sign-subgroup
$H$ là tập nơi $\varepsilon_1\varepsilon_2 = 1$ và $\varepsilon_1\varepsilon_3 = 1$, nên $H = H_6 \cap H_{10}$. Nó chứa $\operatorname{Gal}(L/L_3)$, tập các dãy với $\varepsilon_1 = \varepsilon_2 = \varepsilon_3 = 1$, nên nó mở. Ảnh của nó trong $\operatorname{Gal}(L_3/\mathbb{Q}) \cong (\mathbb{Z}/2)^3$ là $\{(+,+,+), (-,-,-)\}$, có chỉ số 4, nên $H$ có chỉ số 4. Các phần tử của nó cố định $\sqrt 6$ và $\sqrt{10}$. Trường $\mathbb{Q}(\sqrt 6, \sqrt{10})$ có bậc 4, vì $\mathbb{Q}(\sqrt 6) \neq \mathbb{Q}(\sqrt{10})$ theo phần 3 của @prop:igal-square-roots. Theo phần 3 của @thm:igal-fundamental, trường cố định có bậc 4, nên nó là $\mathbb{Q}(\sqrt 6, \sqrt{10})$. Trường này cũng chứa $\sqrt{15} = \sqrt 6\sqrt{10}/2$.
:::

::: solution exr:igal-three-part
Viết $n = 3^j m$ với $3 \nmid m$. Khi đó $f_n \equiv 1 \pmod{3^j}$ và $f_n \equiv 0 \pmod m$. Với $n = 1, \dots, 9$, điều này cho $0, 0, 1, 0, 0, 4, 0, 0, 1$. Trên $\mathbb{F}_{p^n}$, ánh xạ $\sigma_f$ là $\operatorname{Fr}^{f_n}$, cố định $\mathbb{F}_{p^d}$ với $d = \gcd(f_n, n) = m$. Vậy trường cố định là hợp của các $\mathbb{F}_{p^m}$ với $3 \nmid m$. Theo phần 1 của @thm:igal-fundamental, bao đóng của $\langle\sigma_f\rangle$ là nhóm của trường này. Trong $\prod_\ell \mathbb{Z}_\ell$, nó là $\mathbb{Z}_3$ trong nhân tử $\ell = 3$ và bằng 0 trong mọi nhân tử khác.
:::

::: solution exr:igal-factorial-limit
Với $k \geq n$, $n$ chia hết $k!$, nên $\operatorname{Fr}^{k!}$ là ánh xạ đồng nhất trên $\mathbb{F}_{p^n}$. Một tập mở $U$ chứa ánh xạ đồng nhất thì chứa một $N_{\mathbb{F}_{p^n}}$ nào đó. Khi đó $\operatorname{Fr}^{k!} \in U$ với mọi $k \geq n$. Trong $\widehat{\mathbb{Z}}$, điều này nói rằng $k! \in n\widehat{\mathbb{Z}}$ khi $k \geq n$: tại mỗi tầng, $k!$ cuối cùng bằng 0. Theo cùng cách đó, $k! - 1 \equiv -1 \pmod n$ với $k \geq n$, nên $\operatorname{Fr}^{k! - 1}$ tiến tới $\operatorname{Fr}^{-1}$.
:::

::: solution exr:igal-chain
Liệt kê $L$ thành $\alpha_1, \alpha_2, \dots$, và gọi $E_n$ là trường sinh bởi các nghiệm của $m_{\alpha_1}\cdots m_{\alpha_n}$ trên $K$, như trong chứng minh của @prop:igal-extend. Các nghiệm này nằm trong $L$ vì $L/K$ chuẩn tắc, và mỗi $E_n$ là một trường phân rã của một đa thức tách được. Vậy $E_n$ là Galois hữu hạn, và hợp của chúng là $L$.

Mỗi $E \in \mathcal{E}$ được sinh bởi hữu hạn phần tử, nên nó nằm trong một $E_n$ nào đó. Cho một họ tương thích $(\sigma_n)$ trên xích, đặt $\sigma_E = \sigma_n|_E$ với một $n$ bất kỳ có $E \subseteq E_n$. Giá trị này không phụ thuộc vào $n$, theo tính tương thích. Vậy phép thu hẹp từ $\mathcal{E}$ xuống xích là một song ánh giữa các họ tương thích, và @thm:igal-galois-limit cho đẳng cấu. Với $\overline{\mathbb{F}}_p$, xích $K_n = \mathbb{F}_{p^{n!}}$ của @sec:igal-closure-fp dùng được. Với $\mathbb{Q}^{\mathrm{ab}}$, lấy $E_n = \mathbb{Q}(\zeta_{n!})$.
:::

::: solution exr:igal-finite-index
Nếu $a = nb$ thì $a_n = n b_n = 0$ trong $\mathbb{Z}/n$. Ngược lại, cho $a_n = 0$. Với mỗi $m$, $a_{mn} \equiv a_n = 0 \pmod n$, nên $a_{mn} = nc$ với $c$ xác định modulo $m$. Đặt $b_m = c$. Nếu $m' \mid m$ thì $nb_m \equiv nb_{m'} \pmod{m'n}$, nên $b_m \equiv b_{m'} \pmod{m'}$. Ngoài ra $a_m \equiv a_{mn} = nb_m \pmod m$. Vậy $b$ tương thích và $a = nb$.

Cho $H$ có chỉ số $n$. Thương $\widehat{\mathbb{Z}}/H$ có cấp $n$, nên $nx \in H$ với mọi $x$, và $n\widehat{\mathbb{Z}} \subseteq H$. Vì $n\widehat{\mathbb{Z}} = N_{\mathbb{F}_{p^n}}$ mở, $H$ mở theo @prop:igal-closed-open. Trong $(\mathbb{Z}/2)^{\mathbb{N}}$, mọi phần tử đều có $2x = 0$, nên lập luận này không cho gì cả, và @prop:igal-index-two tìm ra các nhóm con chỉ số 2 không mở.
:::

::: solution exr:igal-units-2
Ta chỉ ra $5^{2^{k-3}} \equiv 1 + 2^{k-1} \pmod{2^k}$ với $k \geq 3$. Với $k = 3$, điều này là $5 \equiv 5 \pmod 8$. Nếu $5^{2^{k-3}} = 1 + 2^{k-1} + t2^k$ thì bình phương lên cho $1 + 2^k$ cộng với các bội của $2^{k+1}$, vì $2(k - 1) \geq k + 1$. Vậy cấp của 5 modulo $2^k$ chia hết $2^{k-2}$ và không chia hết $2^{k-3}$. Cấp đó là $2^{k-2}$.

Các lũy thừa của 5 đồng dư với $1 \bmod 4$, còn $-1$ thì không. Vậy $\{\pm 1\} \cap \langle 5\rangle = \{1\}$, và tích $\{\pm 1\} \times \langle 5\rangle$ có $2^{k-1} = \lvert(\mathbb{Z}/2^k)^\times\rvert$ phần tử. Ngoài ra $\langle 5\rangle$ là tập $2^{k-2}$ lớp đồng dư với $1 \bmod 4$. Các ánh xạ $\mathbb{Z}/2^{k-2} \to (1 + 4\mathbb{Z})/2^k$, $a \mapsto 5^a$, là các đẳng cấu và tương thích với phép rút gọn. Qua giới hạn, chúng cho $\mathbb{Z}_2 \cong 1 + 4\mathbb{Z}_2$. Mỗi phần tử khả nghịch của $\mathbb{Z}_2$ bằng $\pm 1$ nhân với một phần tử duy nhất của $1 + 4\mathbb{Z}_2$, nên $\mathbb{Z}_2^\times \cong \{\pm 1\} \times \mathbb{Z}_2$.
:::

::: solution exr:igal-units-3
Ta chỉ ra $4^{3^{k-1}} = 1 + 3^k u$ với $u \equiv 1 \pmod 3$. Với $k = 1$, $4 = 1 + 3$. Lập phương $1 + 3^k u$ cho $1 + 3^{k+1}u + 3^{2k+1}u^2 + 3^{3k}u^3$, và hai số hạng cuối là bội của $3^{k+2}$. Vậy cấp của 4 modulo $3^k$ là $3^{k-1}$. Có $3^{k-1}$ lớp đồng dư với $1 \bmod 3$, nên chúng là các lũy thừa của 4. Các ánh xạ $\mathbb{Z}/3^{k-1} \to (1 + 3\mathbb{Z})/3^k$, $a \mapsto 4^a$, là các đẳng cấu tương thích, và giới hạn là $\mathbb{Z}_3 \cong 1 + 3\mathbb{Z}_3$.

Các nhóm con $3^k\mathbb{Z}_3$ là hạt nhân của $\mathbb{Z}_3 \to \mathbb{Z}/3^k$, nên chúng mở, và do đó đóng. Nhóm con $\{0\}$ đóng theo @exr:igal-finite-closed. Cho $H \neq \{0\}$ đóng. Chọn $x \in H$ với $v$ nhỏ nhất sao cho $x \in 3^v\mathbb{Z}_3$ và $x \notin 3^{v+1}\mathbb{Z}_3$. Khi đó $x = 3^v u$ với $u$ khả nghịch. Với $y \in \mathbb{Z}_3$ và mỗi tầng $k$, một số nguyên $m \equiv y \pmod{3^k}$ cho $mx \equiv yx \pmod{3^k}$. Vậy $yx \in \overline{H} = H$, và $H \supseteq x\mathbb{Z}_3 = 3^v\mathbb{Z}_3$. Theo cách chọn $v$, $H \subseteq 3^v\mathbb{Z}_3$.
:::

::: solution exr:igal-two-power-field
Một trường con $F'$ của $F$ là hợp của các trường $\mathbb{F}_{p^{2^j}}$ mà nó chứa, vì mỗi $x \in F'$ sinh ra một $\mathbb{F}_{p^{2^j}}$ nào đó. Các số $j$ này tạo thành một đoạn đầu của $0, 1, 2, \dots$. Nếu đó là tất cả các số thì $F' = F$. Nếu không, đoạn đó dừng tại một $J$ nào đó, và $F' = \mathbb{F}_{p^{2^J}}$.

Một phần tử bậc 3 sẽ sinh ra $\mathbb{F}_{p^3}$, mà trường này chỉ nằm trong một $\mathbb{F}_{p^{2^j}}$ khi $3 \mid 2^j$. Với $p \equiv 1 \pmod 3$, nhóm cyclic $\mathbb{F}_p^\times$ có cấp chia hết cho 3, nên phép lập phương trên nó không phải là toàn ánh. Lấy $a$ không phải là một lập phương. Khi đó $x^3 - a$ không có nghiệm trong $\mathbb{F}_p$, nên nó bất khả quy. Các nghiệm của nó có bậc 3, và không nghiệm nào nằm trong $F$.
:::

::: solution exr:igal-krull1928
Các lân cận của phần tử đơn vị theo Krull là các nhóm $\operatorname{Gal}(L/E)$ với $E/K$ hữu hạn. Chúng cho cùng tôpô với các $N_E$ của ta với $E \in \mathcal{E}$, vì mỗi $E$ hữu hạn nằm trong một mở rộng Galois hữu hạn, và $\operatorname{Gal}(L/E)$ chứa $N_{E'}$ khi $E \subseteq E'$. Krull chứng minh rằng các trường trung gian tương ứng với các nhóm con đóng, như trong @thm:igal-fundamental.

Chứng minh của ta chỉ liệt kê các phần tử của $L$ một lần, trong @prop:igal-extend, để mở rộng một tự đẳng cấu của một mảnh hữu hạn lên toàn bộ $L$. Mọi bước khác đều làm việc với hữu hạn mảnh hữu hạn mỗi lúc. Với $L$ không đếm được, phép mở rộng cần một lập luận siêu hạn: một phép sắp thứ tự tốt trên $L$, như trong phép dựng bao đóng đại số của Steinitz [@steinitz1910], hoặc bổ đề Zorn (@thm:fld-zorn), như trong chứng minh của @thm:aclo-uniqueness.
:::

::: solution exr:igal-steinitz
Với một trường con $F$, gọi $S$ là tập các $n$ với $\mathbb{F}_{p^n} \subseteq F$. Tập này đóng với phép lấy ước, và với phép lấy bội chung nhỏ nhất vì $\mathbb{F}_{p^m}\mathbb{F}_{p^n} = \mathbb{F}_{p^{\operatorname{lcm}(m,n)}}$. Gọi $k_\ell$ là $k$ lớn nhất với $\ell^k \in S$, hoặc $\infty$. Khi đó $n \in S$ khi và chỉ khi mỗi lũy thừa nguyên tố chia hết đúng $n$ đều nằm trong $S$, nên $S$ là tập các $n$ có số mũ của $\ell$ không vượt quá $k_\ell$. Vì $F$ là hợp của các $\mathbb{F}_{p^n}$ mà nó chứa, $F$ được xác định bởi số Steinitz $\prod_\ell \ell^{k_\ell}$ của nó. Ngược lại, với mọi số Steinitz, hợp của các $\mathbb{F}_{p^n}$ với các $n$ này là một trường, vì tập các $n$ như vậy đóng với phép lấy bội chung nhỏ nhất. Quan hệ bao hàm giữa các trường là thứ tự trên các số mũ.

Với $2^\infty \cdot 3$, nhóm là $\{0\} \times 3\mathbb{Z}_3 \times \prod_{\ell \geq 5}\mathbb{Z}_\ell$: một phần tử cố định trường đó khi và chỉ khi nó bằng 0 modulo mọi $2^j$ và modulo 3. Các số Steinitz có mỗi $k_\ell \in \{0, \infty\}$ tương ứng với các tập số nguyên tố, và có không đếm được các tập như vậy theo @thm:cantor-power-set.
:::
