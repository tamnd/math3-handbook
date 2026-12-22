---
title: "Lời giải"
source: content/D5-coding-theory/07-reed-solomon-bch/solutions.md
source_hash: "0f119f71"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rsb-opening
1. Đa thức là $6 - 2x$, nên giá trị là $-2 = 3$.
2. Với $e$ giá trị sai, $f$ khớp với $12 - e$ giá trị, còn một đa thức bậc ba khác khớp với nhiều nhất $3 + e$ giá trị. Vậy $e \le 4$.
3. Mã lặp độ dài $n$.
:::

::: answer chk:rsb-rs
1. Ta có $d = 9$, nên mã sửa được 4 lỗi hoặc 8 lỗi xóa.
2. Mã đó là $\mathbb{F}_q^n$ với $d = 1$, và mã đối ngẫu của nó là $\{0\}$.
3. Các hiệu $\alpha_i - \alpha_j$ với $j \ne i$ chạy qua mọi phần tử khác không, nên $u_i = -1$ với mọi $i$. Mã đối ngẫu là $\operatorname{RS}_q[q, q - k]$.
:::

::: answer chk:rsb-cyclic
1. $(x - 2)(x - 4) = x^2 - 6x + 8 = x^2 + 4x + 3$.
2. Đó là $C_{11}$, vì $-4 \equiv 11 \pmod{15}$.
3. Độ dài của nó là $q$, và 0 không phải là một lũy thừa của $\alpha$. Định lý cần $q - 1$ lũy thừa của $\alpha$ làm các điểm.
:::

::: answer chk:rsb-bch
1. Dãy $0, 1, 2$ cho $d \ge 4$.
2. Tập $T = K_1 \cup K_3$ có 12 phần tử, nên $k = 51$.
3. Mã $\{0\}$ không có khoảng cách tối thiểu, và chứng minh bắt đầu từ một từ mã khác không. Một dãy $n$ số mũ là toàn bộ $\mathbb{Z}/n\mathbb{Z}$, và điều này cho $C = \{0\}$.
:::

::: answer chk:rsb-subfield
1. Cả hai đều là mã lặp trên $\mathbb{F}_q$. Với vết, hãy dùng sự kiện vết là toàn ánh (@prop:ffc-trace-onto).
2. Cận là $15 - 4 \cdot 2 = 7$. Mã con là mã BCH với $\delta = 3$, nên số chiều là 11.
3. Ở bước đi từ $\operatorname{Tr}(\lambda (x \cdot y)) = 0$ với mọi $\lambda$ tới $x \cdot y = 0$.
:::

::: answer chk:rsb-concatenation
1. Mã $[12, 4]$ với $d \ge 2 \cdot 3 = 6$.
2. Khi đó mã là tuyến tính trên $\mathbb{F}_q$. Với một song ánh bất kỳ, mã vẫn có $q^{mK}$ từ và khoảng cách ít nhất là $dD$. Lý do là các chữ cái khác nhau đi tới các từ trong có khoảng cách ít nhất là $d$.
3. $(1 - 1/2) \cdot 0.110 = 0.055$.
:::

::: answer chk:rsb-practice
1. Các cụm lỗi có độ dài nhiều nhất là 30, và độ dài của mã là 150.
2. Nhiều nhất $\lceil \ell/I \rceil$ chữ cái trong mỗi từ mã, với $\ell \le In$.
3. Ta có $d = 5$, nên mã sửa được 2 byte sai hoặc 4 byte bị xóa.
:::

## Bài tập

::: solution exr:rsb-list25
Từ của $m_0 + m_1 x$ là $(m_0 + m_1, m_0 + 2m_1, m_0 + 3m_1, m_0 + 4m_1)$. Với $m_0 = 0, \dots, 4$, các từ là

| $m_1$ | các từ |
| --- | --- |
| 0 | 0000, 1111, 2222, 3333, 4444 |
| 1 | 1234, 2340, 3401, 4012, 0123 |
| 2 | 2413, 3024, 4130, 0241, 1302 |
| 3 | 3142, 4203, 0314, 1420, 2031 |
| 4 | 4321, 0432, 1043, 2104, 3210 |

Có 16 từ trọng số 3, 8 từ trọng số 4, và từ 0.
:::

::: solution exr:rsb-defining-157
Tập xác định là $T = K_1 \cup K_3 = \{1, 2, 3, 4, 6, 8, 9, 12\}$. Đa thức kiểm tra có các không điểm $\alpha^i$ với $i \in K_0 \cup K_5 \cup K_7$, nên nó là $(1 + x)(1 + x + x^2)(1 + x^3 + x^4) = 1 + x^4 + x^6 + x^7$.

Các từ có trọng số chẵn thỏa $c(1) = 0$, nên tập xác định là $T \cup \{0\}$. Dãy $0, 1, 2, 3, 4$ cho $d \ge 6$.
:::

::: solution exr:rsb-bytes
Mã nhị phân là $[2040, 1784]$ với $d \ge 1 \cdot 33$. Bộ giải mã ngoài sửa được 16 byte sai. Trong trường hợp tốt nhất, cả 8 bit trong mỗi byte đó đều sai, tức là 128 bit. Trong trường hợp xấu nhất, 17 bit sai nằm trong 17 byte đã là quá nhiều đối với bộ giải mã này.
:::

::: solution exr:rsb-depth
Mã sửa được 16 lỗi, nên ta cần $16 I \ge 100$, tức là $I \ge 7$. Độ sâu 8 cho phép các cụm lỗi gồm 128 byte.
:::

::: solution exr:rsb-shorten
Ta giữ lại các từ mã có chữ cái cuối bằng 0, rồi xóa chữ cái này. Các từ thỏa $v_n f(\alpha_n) = 0$ là các từ với $f = (x - \alpha_n) h$ và $\deg h < k - 1$. Vậy các từ mới là $(v_i (\alpha_i - \alpha_n) h(\alpha_i))_{i < n}$. Đây là mã GRS số chiều $k - 1$ với các điểm $\alpha_1, \dots, \alpha_{n-1}$ và các hệ số nhân khác không $v_i (\alpha_i - \alpha_n)$.

Mỗi bước không làm thay đổi $n - k$, và $d = n - k + 1$. Từ $[255, 251]$, ta đến $[32, 28]$ sau 223 bước và đến $[28, 24]$ sau 227 bước, cả hai đều có $d = 5$.
:::

::: solution exr:rsb-other-run
Với một từ $c$, đặt $c'_i = \alpha^{i(b-1)} c_i$. Khi đó $c'(\alpha^j) = c(\alpha^{j+b-1})$. Vậy $c$ thuộc mã đã cho đúng khi $c'(\alpha^j) = 0$ với $1 \le j \le n - k$. Theo @thm:rsb-cyclic-rs, điều này nói rằng $c'_i = f(\alpha^i)$ với một $f$ nào đó thỏa $\deg f < k$. Vậy $c_i = \alpha^{-i(b-1)} f(\alpha^i)$.
:::

::: solution exr:rsb-ternary
Ta có $K_{qi} = K_i$, nên các số mũ $i \le \delta - 1$ là bội của $q$ không thêm gì vào $T$. Có $\lfloor (\delta - 1)/q \rfloor$ số mũ như vậy. Mỗi số mũ còn lại cho nhiều nhất $m$ phần tử.

Với các số đã cho, $m = 3$, và $T = \{1, 3, 9\} \cup \{2, 6, 18\} \cup \{4, 12, 10\}$. Vậy $k = 17$, và cận cũng là $26 - 3(4 - 1) = 17$.
:::

::: solution exr:rsb-simplex-concat
1. Một từ ngoài có trọng số $D$ cho một từ có trọng số đúng bằng $dD$. Với mã đơn hình, các tham số là $[49, 3k, 4(8 - k)]$.
2. Với $a \ne 0$, ba chữ cái là ba phần tử khác không, và các bit của chúng là $10$, $01$ và $11$ theo một thứ tự nào đó. Vậy mọi từ khác không có trọng số 4, nhưng $dD = 3$.
:::

::: solution exr:rsb-interleaved-cyclic
Với $c^{(i)}(x) = a_i(x) g(x)$ và $\deg a_i < k$, từ xen kẽ là
$$ \sum_{i=0}^{I-1} x^i c^{(i)}(x^I) = \Bigl( \sum_{i=0}^{I-1} x^i a_i(x^I) \Bigr) g(x^I) . $$
Tổng trong ngoặc chạy qua mọi đa thức bậc nhỏ hơn $Ik$, vì ta có thể sắp các số mũ theo số dư của chúng modulo $I$. Hơn nữa $g(x^I)$ là monic, có bậc $I(n - k)$ và chia hết $x^{In} - 1$. Vậy theo @thm:cycc-generator, các từ tạo thành mã cyclic với đa thức sinh này.
:::

::: solution exr:rsb-lean
```lean
import Mathlib.Algebra.Polynomial.Roots

open Polynomial

/-- A polynomial of degree less than n with n distinct zeros is 0. -/
example {F : Type*} [Field F] {n : ℕ} (a : Fin n → F) (ha : Function.Injective a) (p : F[X])
    (hp : p.natDegree < n) (h : ∀ i, p.eval (a i) = 0) : p = 0 :=
  eq_zero_of_natDegree_lt_card_of_eval_eq_zero p ha h (by simpa using hp)
```

Cho $f \ne 0$ có bậc nhỏ hơn $k$, và cho từ mã của nó có $z$ chữ cái bằng 0. Khẳng định áp dụng cho $z$ điểm này cho $z \le \deg f \le k - 1$. Vậy trọng số ít nhất là $n - k + 1$.
:::

::: solution exr:rsb-self-dual
Đặt $P_i = \prod_{j \ne i} (\alpha_i - \alpha_j) \ne 0$. Điều kiện $v_i = (v_i P_i)^{-1}$ nói rằng $v_i^2 = P_i^{-1}$. Trong đặc số 2, ánh xạ $x \mapsto x^2$ là một tự đẳng cấu của $\mathbb{F}_q$, nên có đúng một $v_i$ như vậy, và nó khác 0. Với $n - k = k$, mã đối ngẫu chính là mã đó.

Với $n = q$, ta có $P_i = -1 = 1$, nên $v_i = 1$. Mã đó là $\operatorname{RS}_q[q, q/2]$.
:::

::: solution exr:rsb-bch-step
1. Phần tử $\beta = \alpha^a$ cũng có cấp $n$. Cho $aa' \equiv 1 \pmod n$. Khi đó $\alpha^i = \beta^{a' i}$, nên tập xác định đối với $\beta$ là $a'T$. Tập này chứa $a'b, a'b + 1, \dots, a'b + \delta - 2$. Bây giờ hãy dùng @thm:rsb-bch-bound cho $\beta$.
2. Các dãy dài nhất với bước nhảy 1 có hai số mũ, chẳng hạn $1, 2$, nên $d \ge 3$. Với bước nhảy 3, ta có $15, 1, 4$, nên $d \ge 4$.
3. Các từ có trọng số chẵn tạo thành mã cyclic với tập xác định $T \cup \{0\}$. Mã này có dãy $15, 16, 0, 1, 2$, nên các từ khác không của nó có trọng số ít nhất là 6. Theo phần 2, một từ có trọng số lẻ có trọng số ít nhất là 4, nên ít nhất là 5.
:::

::: solution exr:rsb-delsarte-bch
1. Theo @prop:rsb-bch-subfield, $C$ là mã con trên trường con của $\operatorname{RS}_{2^m}[n, n - 2t]$. Mã đối ngẫu của mã này được sinh bởi các từ $(\alpha^{ij})_i$ với $1 \le j \le 2t$. Theo @thm:rsb-delsarte, các từ của $C^{\perp}$ là $(\operatorname{Tr} F(\alpha^i))_i$ với $F = \sum_{j=1}^{2t} b_j x^j$. Viết $j = 2^s j'$ với $j'$ lẻ, và $b_j = c^{2^s}$. Khi đó $\operatorname{Tr}(b_j x^j) = \operatorname{Tr}(c x^{j'})$ tại mỗi điểm, nên chỉ còn lại các số mũ lẻ.
2. Với $a \ne 0$, các phần tử $a \alpha^i$ chạy qua $\mathbb{F}_{2^m}^\times$. Vết là tuyến tính và là toàn ánh lên $\mathbb{F}_2$, nên nó bằng 1 tại đúng $2^{m-1}$ phần tử.
3. Từ của $f$ bằng 0 khi $f = a x^5$ với $a \in \mathbb{F}_4$. Với $z = \alpha^{5i} \in \mathbb{F}_4$, ta có $\operatorname{Tr}(az) = az + (az)^2 + (az)^4 + (az)^8$, và $(az)^4 = az$, nên tổng bằng 0. Đó là 4 đa thức. Ánh xạ từ $f$ tới từ là tuyến tính với $2^{12}/2^{10} = 4$ phần tử trong hạt nhân, nên không có đa thức nào khác.
:::

::: solution exr:rsb-wozencraft
1. Một từ khác không $(x, \alpha^i x)$ có $x \ne 0$ và xác định $\alpha^i$, nên nó chỉ nằm trong một mã. Theo @thm:chan-ball-entropy với $r = \lfloor 2m\omega \rfloor$, có nhiều nhất $2^{2m h(r/2m)} \le 2^{2m h(\omega)}$ từ có trọng số nhiều nhất là $2m\omega$.
2. Các ánh xạ $x \mapsto (x, \alpha^i x)$ là tuyến tính và đơn ánh. Vậy mã là tuyến tính với độ dài $2mN$ và tốc độ $mK/(2mN)$, tốc độ này tiến tới $R$. Một từ ngoài khác không có ít nhất $N - K + 1 > (1 - 2R)N$ chữ cái khác không. Nhiều nhất $B = 2^{2m h(\omega)}$ từ trong của các chữ cái đó có trọng số nhiều nhất là $2m\omega$. Vậy khoảng cách tương đối ít nhất là
$$ \frac{((1 - 2R)N - B) \, 2m\omega}{2mN} = \Bigl( 1 - 2R - \frac{B}{N} \Bigr) \omega . $$
Với $\omega < h^{-1}(1/2)$, ta có $2h(\omega) < 1$, nên $B/N \to 0$ khi $m \to \infty$. Chọn $\omega$ đủ gần $h^{-1}(1/2)$ để $(1 - 2R)\omega$ cách khẳng định không quá $\varepsilon/2$, rồi chọn $m$ đủ lớn.
:::

::: solution exr:rsb-compute-bch
Các số cho độ dài 31 có trong bảng của Mục 7.4. Với độ dài 15:

| $\delta$ | $k$ | $d$ |
| --- | --- | --- |
| 3 | 11 | 3 |
| 5 | 7 | 5 |
| 7 | 5 | 7 |
| 9 đến 15 | 1 | 15 |

Một $\delta$ chẵn cho mã của $\delta + 1$. Vậy $d = \delta$ đúng với $\delta = 3, 5, 7, 15$ ở độ dài 15, và với $\delta = 3, 5, 7, 11, 15, 31$ ở độ dài 31.

`TestShortRun` duyệt qua các hợp của các lớp kề với độ dài 15. Mã với $T = K_3 \cup K_5 = \{3, 5, 6, 9, 10, 12\}$ có $k = 9$. Dãy dài nhất của nó là $5, 6$, dãy này cho $d \ge 3$, nhưng $d = 4$. Mã con gồm các từ trọng số chẵn của nó, ứng với việc thêm 0 vào $T$, cũng có $d = 4$. Với mọi mã khác độ dài 15, dãy dài nhất cho đúng $d$.
:::

::: hint exr:rsb-paper
1. Một tập $k$ vị trí bỏ phiếu cho $g \ne f$ chỉ khi $y$ khớp với $g$ ở đó. Trong $n - e$ vị trí đúng, nhiều nhất $k - 1$ vị trí khớp với $g$, và trong các vị trí sai, nhiều nhất $e$ vị trí khớp.
2. Điều kiện $e \le (n - k)/2$ cho $n - e > e + k - 1$, và $\binom{x}{k}$ tăng khi $x \ge k$. Nếu $e + k - 1 < k$, các đa thức khác không nhận được phiếu nào.
3. $\binom{15}{5} = 3003$, và $\binom{255}{223} = \binom{255}{32}$ vào khoảng $5 \cdot 10^{40}$. Với mã thứ nhất và $e = 5$, số phiếu là ít nhất 252 so với nhiều nhất 126.
4. Hãy xem mục đầu tiên. Số điểm bằng số phần tử của trường.
:::
