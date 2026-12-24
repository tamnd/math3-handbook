---
title: "Môđun Carlitz"
source: content/T5-local-fields/10-positive-characteristic/06-lpos-carlitz.md
source_hash: "ab383899"
translator: agent
reviewed_by: ""
---

Trường $\mathbb{Q}(\zeta_p)$ có một nhóm mà ta biết hoàn toàn. Đó là $(\mathbb{Z}/p)^\times$, và $b$ tác động bởi $\zeta \mapsto \zeta^b$. Đằng sau điều này là một tác động của vành $\mathbb{Z}$ lên nhóm $\bar{\mathbb{Q}}^\times$, trong đó $n$ tác động bởi $x \mapsto x^n$. Các căn của đơn vị cấp $p$ là các phần tử mà $p$ biến thành $1$. Trong đặc số $p$, tác động này không giúp gì cho ta, vì $x^p = 1$ chỉ có nghiệm $1$. Liệu vành $A$ có thể tác động theo cách tương tự không?

Carlitz đã tìm ra một tác động như vậy năm 1935. Bây giờ nhóm là nhóm cộng của $\bar F$, bao đóng đại số của $F = \mathbb{F}_q(t)$. Mỗi hằng số tác động bằng phép nhân, và chỉ còn phải nói $t$ làm gì.

## Các đa thức

Ta đặt $C_t(x) = tx + x^q$. Với $a = a_0 + a_1t + \dots + a_nt^n$ trong $A$, đặt
$$ C_a(x) = a_0x + a_1C_t(x) + a_2C_t(C_t(x)) + \dots + a_n\underbrace{C_t(\cdots C_t}_{n}(x)\cdots) . $$ {#eq:lpos-carlitz-definition}

::: lemma lem:lpos-carlitz (Các quy tắc cho $C_a$) {lean="none: Mathlib không có môđun Carlitz"}
Cho $a, b \in A$ và $c \in \mathbb{F}_q$.

1. Ta có $C_{a + b} = C_a + C_b$, $C_{ab}(x) = C_a(C_b(x))$ và $C_c(x) = cx$.
2. Cho $a$ có bậc $n \geq 1$ và hệ số cao nhất $a_n$. Khi đó $C_a(x) = ax + g_1x^q + \dots + g_{n - 1}x^{q^{n - 1}} + a_nx^{q^n}$ với $g_1, \dots, g_{n - 1} \in A$.
3. Cho $P$ là một đa thức bất khả quy monic bậc $d$. Khi đó $C_P(x) \equiv x^{q^d} \pmod P$.
:::

::: proof
*Phần 1.* Ánh xạ $x \mapsto x^q$ trên $\bar F$ có tính cộng, và $(cx)^q = cx^q$ với $c \in \mathbb{F}_q$. Vậy $C_t$ là một ánh xạ tuyến tính trên $\mathbb{F}_q$. Các ánh xạ tuyến tính trên $\mathbb{F}_q$ từ $\bar F$ vào chính nó lập thành một vành với phép hợp thành làm phép nhân, và các hằng số giao hoán với $C_t$. Vậy ta có thể thay $t$ bằng $C_t$ trong các đa thức trên $\mathbb{F}_q$. Từ đó ta có một đồng cấu vành, và ảnh của $a$ là $C_a$. Trường $\bar F$ là vô hạn. Vậy hai đa thức cho cùng một ánh xạ thì bằng nhau.

*Phần 2.* Với $a = t^n$, ta dùng quy nạp theo $n$. Nếu $C_{t^n}(x)$ có dạng như trong phần 2 thì $C_{t^{n + 1}}(x) = t\,C_{t^n}(x) + C_{t^n}(x)^q$ cũng vậy. Hệ số của $x$ là $t \cdot t^n$, và số hạng cuối là $(x^{q^n})^q$. Trường hợp tổng quát là một tổng các số hạng như vậy.

*Phần 3.* Cho $k = A/(P)$, một trường có $q^d$ phần tử, và cho $\bar C_a(x) \in k[x]$ là $C_a(x)$ modulo $P$. Các quy tắc trong phần 1 cũng đúng với $\bar C_a$. Gọi $W$ là tập các nghiệm của $\bar C_P(x)$ trong một bao đóng đại số của $k$. Theo phần 1, nó là một môđun trên $A$ với $a \cdot x = \bar C_a(x)$, vì $\bar C_P(\bar C_a(x)) = \bar C_a(\bar C_P(x)) = 0$. Phần tử $P$ tác động như $0$. Vậy $W$ là một không gian vectơ trên $A/(P)$, và số phần tử của nó là $1$ hoặc ít nhất là $q^d$.

Theo phần 2, hệ số của $x$ trong $\bar C_P(x)$ là lớp của $P$, nên nó bằng $0$. Mọi số mũ khác đều chia hết cho $q$. Vậy đạo hàm của $\bar C_P(x)$ là $0$, và mỗi nghiệm đều là nghiệm bội. Bậc của đa thức là $q^d$. Do đó $W$ có ít hơn $q^d$ phần tử, và $W = \{0\}$. Đa thức $\bar C_P(x)$ là monic và chỉ có nghiệm $0$, nên nó là $x^{q^d}$.
:::

Trường $\bar F$ cùng với tác động $a \cdot x = C_a(x)$ của $A$ được gọi là **môđun Carlitz**. Phần 3 tương tự với $(x - 1)^p \equiv x^p - 1 \pmod p$. Nó nói rằng modulo $P$, phần tử $P$ tác động giống như ánh xạ $x \mapsto x^{\lvert P \rvert}$.

::: example ex:lpos-carlitz (Một đa thức với $q = 2$)
Cho $q = 2$ và $P = t^2 + t + 1$. Khi đó $C_t(x) = tx + x^2$ và
$$ C_{t^2}(x) = t(tx + x^2) + (tx + x^2)^2 = t^2x + (t^2 + t)x^2 + x^4 . $$
Vậy $C_P(x) = C_{t^2}(x) + C_t(x) + x = Px + Px^2 + x^4$. Hai hệ số ở giữa chia hết cho $P$, đúng như phần 3 nói. Các nghiệm khác $0$ là các nghiệm của
$$ x^3 + Px + P = 0 . $$ {#eq:lpos-carlitz-cubic}
Nếu $\lambda$ là một trong số đó thì $C_t(\lambda) = t\lambda + \lambda^2$ và $C_{t + 1}(\lambda) = (t + 1)\lambda + \lambda^2$ là hai nghiệm còn lại. Tổng của ba nghiệm là $0$, vì $1 + t + (t + 1) = 0$. Trong @fig:lpos-carlitz, ta thấy bốn nghiệm và tác động.
:::

::: figure fig:lpos-carlitz {fig=t5-lpos-carlitz width=0.85}
Các nghiệm của $C_P(x)$ với $q = 2$ và $P = t^2 + t + 1$. Phần tử $t$ cố định $0$ và chuyển ba nghiệm còn lại theo một vòng tròn. Các điểm lập thành một đường thẳng trên trường $A/(P)$ có bốn phần tử.
:::

## Trường sinh bởi các nghiệm

::: theorem thm:lpos-carlitz (Các mở rộng Carlitz) {lean="none: Mathlib không có môđun Carlitz"}
Cho $P$ là một đa thức bất khả quy monic bậc $d$, và cho $\Lambda_P \subseteq \bar F$ là tập các nghiệm của $C_P(x)$.

1. Tập $\Lambda_P$ là một không gian vectơ có số chiều $1$ trên trường $A/(P)$.
2. Cho $\lambda \in \Lambda_P$ với $\lambda \neq 0$. Khi đó $F(\lambda)$ chứa $\Lambda_P$ và là một mở rộng Galois của $F$ có bậc $q^d - 1$. Với mỗi $b \in (A/P)^\times$, có đúng một tự đẳng cấu $\sigma_b$ thỏa mãn
$$ \sigma_b(\lambda) = C_b(\lambda) , $$ {#eq:lpos-carlitz-group}
và $b \mapsto \sigma_b$ là một đẳng cấu $(A/P)^\times \to \operatorname{Gal}(F(\lambda)/F)$.
3. Chỗ $P$ phân nhánh hoàn toàn trong $F(\lambda)$. Mỗi đa thức bất khả quy monic $Q$ khác đều không phân nhánh.
:::

::: proof
*Phần 1.* Đạo hàm của $C_P(x)$ là hằng số $P \neq 0$. Vậy $C_P(x)$ có $q^d$ nghiệm khác nhau. Như trong chứng minh của bổ đề, chúng lập thành một không gian vectơ trên $A/(P)$. Trường này có $q^d$ phần tử, nên số chiều là $1$.

*Phần 2.* Theo phần 1, các phần tử của $\Lambda_P$ là các $C_b(\lambda)$ với $b \in A$. Chúng thuộc $F(\lambda)$. Vậy trường này là trường phân rã của một đa thức tách được, và nó là mở rộng Galois của $F$. Theo bổ đề, ta có
$$ \frac{C_P(x)}x = P + g_1x^{q - 1} + \dots + g_{d - 1}x^{q^{d - 1} - 1} + x^{q^d - 1} \qquad \text{với } P \mid g_i . $$ {#eq:lpos-carlitz-eisenstein}
Đây là một đa thức Eisenstein trên bổ sung đầy đủ $F_P$. Theo @thm:lunr-eisenstein, nó bất khả quy trên $F_P$, nên cũng bất khả quy trên $F$, và bậc của mở rộng là $q^d - 1$.

Cho $\sigma$ là một tự đẳng cấu. Khi đó $\sigma(\lambda) \in \Lambda_P$ khác $0$, nên $\sigma(\lambda) = C_b(\lambda)$ với đúng một $b \in (A/P)^\times$. Nếu $\tau(\lambda) = C_{b'}(\lambda)$ thì
$$ \tau(\sigma(\lambda)) = \tau(C_b(\lambda)) = C_b(\tau(\lambda)) = C_{bb'}(\lambda) , $$
vì $C_b(x)$ có các hệ số trong $F$. Vậy $\sigma \mapsto b$ là một đồng cấu. Nó là đơn ánh, vì $\sigma(\lambda)$ xác định $\sigma$. Cả hai nhóm đều có $q^d - 1$ phần tử. Vậy nó là một đẳng cấu, và $b \mapsto \sigma_b$ là ánh xạ ngược.

*Phần 3.* Ta đã thấy rằng $F_P(\lambda)/F_P$ phân nhánh hoàn toàn và có bậc $q^d - 1$. Vậy có đúng một chỗ nằm trên $P$, và $e = q^d - 1$. Cho $Q \neq P$. Modulo $Q$, đạo hàm của $C_P(x)$ là lớp của $P$, và lớp này khác $0$. Vậy $C_P(x)$ modulo $Q$ có $q^d$ nghiệm khác nhau trong một mở rộng hữu hạn $\ell$ của $A/(Q)$. Cho $L$ là mở rộng không phân nhánh của $F_Q$ có trường thặng dư $\ell$ (@thm:lunr-unramified). Theo bổ đề Hensel, mỗi nghiệm này nâng lên được thành một nghiệm của $C_P(x)$ trong $L$. Vậy $L$ chứa $q^d$ nghiệm, và đó là tất cả các nghiệm. Do đó, sai khác một đẳng cấu, các bổ sung đầy đủ của $F(\lambda)$ trên $Q$ nằm trong $L$, nên chúng không phân nhánh.
:::

Định lý này và chứng minh của nó rất giống với trường hợp trường chia đường tròn. Bảng sau đặt hai trường hợp cạnh nhau.

| Tính chất | Trường $\mathbb{Q}(\zeta_p)$ | Trường $F(\Lambda_P)$ |
| --- | --- | --- |
| tác động | $n$ biến $x$ thành $x^n$ | $a$ biến $x$ thành $C_a(x)$ |
| đa thức Eisenstein | $\frac{(x + 1)^p - 1}x$ | $\frac{C_P(x)}x$ |
| nhóm | $(\mathbb{Z}/p)^\times$, cấp $p - 1$ | $(A/P)^\times$, cấp $\lvert P \rvert - 1$ |
| phần tử Frobenius tại một phần tử nguyên tố khác | $\zeta \mapsto \zeta^\ell$ | $\lambda \mapsto C_Q(\lambda)$ (@exr:lpos-frobenius) |
| vô cùng | nhóm $\{\pm1\}$ | nhóm $\mathbb{F}_q^\times$ (@exr:lpos-carlitz-infinity với $P = t$) |
| trường con bậc hai | $\mathbb{Q}(\sqrt{\pm p})$ | $F(\sqrt{\pm P})$ với $q$ lẻ (@exr:lpos-reciprocity-again) |

Trong hàng cuối, dấu là $(-1)^{\frac{p - 1}2}$ ở bên trái và $(-1)^{\deg P}$ ở bên phải.

Mỗi mở rộng abel của $\mathbb{Q}$ đều nằm trong một trường sinh bởi các căn của đơn vị. Đó là định lý Kronecker-Weber. Các trường Carlitz có đủ cho $F$ không? Trong các trường này, $\infty$ phân nhánh hiền với bậc thặng dư $1$, điều mà ta không chứng minh. Vậy câu trả lời là không: các mở rộng $\mathbb{F}_{q^n}(t)$ không phân nhánh tại mọi chỗ, còn mở rộng cho bởi $y^p - y = t$ phân nhánh hoang dã tại $\infty$. Năm 1974, Hayes đã chứng tỏ rằng có thể thu được mọi mở rộng abel khi kết hợp ba loại trường [@hayes1974]. Đó là các trường sinh bởi các nghiệm của mọi $C_a(x)$, các mở rộng hằng số, và các trường có được từ cùng cách xây dựng đó với $\frac1t$ thay cho $t$. Cuốn [@rosen2002, Chương 12] trình bày chi tiết về các trường sinh bởi các nghiệm.

::: check chk:lpos-carlitz
1. Cho $q = 3$. Hãy tính $C_{t^2 + 1}(x)$, và kiểm tra phần 3 của @lem:lpos-carlitz.
2. Cho $P = t - c$ với $c \in \mathbb{F}_q$. Hãy tìm $\Lambda_P$ và $F(\Lambda_P)$. Đây là loại mở rộng nào trong A5?
3. Hãy nhân ba nghiệm $\lambda$, $t\lambda + \lambda^2$ và $(t + 1)\lambda + \lambda^2$ của @eq:lpos-carlitz-cubic, và chứng tỏ rằng tích bằng $P$.
:::
