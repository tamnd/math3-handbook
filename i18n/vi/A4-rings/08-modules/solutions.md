---
title: Lời giải
source: content/A4-rings/08-modules/solutions.md
source_hash: "64f58e4c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:modh-modules
1. $\mathbb{Z}$ không phải là một môđun trên $\mathbb{Q}$: tích $\tfrac12 \cdot 1 = \tfrac12$ không nằm trong $\mathbb{Z}$. $\mathbb{Q}$ là một môđun trên $\mathbb{Z}$, như mọi nhóm abel (@prop:modh-abelian-z).
2. $4 \cdot 5 = 20 = 2$ và $(-2) \cdot 3 = -6 = 0$ trong $\mathbb{Z}/6$.
3. $T(1, 2) = (2, 0)$ và $T^2(1, 2) = T(2, 0) = (0, 0)$. Vậy $(x^2 + 3x + 1) \cdot (1, 2) = (0, 0) + (6, 0) + (1, 2) = (7, 2)$.
4. $n \mapsto n + 1$ không phải là một đồng cấu, vì nó gửi $0$ đến $1$. $n \mapsto 3n$ là một đồng cấu.
:::

::: answer chk:modh-submodules
1. Tập thứ nhất là một môđun con: nếu $a + b$ và $c + d$ chẵn, thì $r(a + b) + (c + d)$ cũng chẵn. Tập thứ hai thì không: $(1, 0)$ và $(0, 1)$ nằm trong nó, nhưng tổng $(1, 1)$ của chúng thì không.
2. Các môđun con là các không gian con bất biến dưới $T$. Một đường thẳng bất biến được sinh ra bởi một vectơ riêng, và các vectơ riêng của $\operatorname{diag}(1, 2)$ là các bội khác không của $e_1$ và của $e_2$. Vậy các môđun con là $0$, $\mathbb{R}e_1$, $\mathbb{R}e_2$ và $\mathbb{R}^2$.
3. $\varphi(5, 7) = 15 - 7 = 8 = 2$ trong $\mathbb{Z}/6$, và $\varphi(0, j) = -j$. Vậy $(5, 7)$ nằm trong lớp của $(0, 4)$.
:::

::: answer chk:modh-homomorphisms
1. Có $\gcd(12, 18) = 6$ đồng cấu, theo @prop:modh-hom-cyclic. Các giá trị của chúng tại $1$ là các bội của $18/6 = 3$: $0, 3, 6, 9, 12, 15$.
2. $6x = 0$ trong $\mathbb{Z}/9$ khi và chỉ khi $3 \mid x$, nên hạt nhân là $\{0, 3, 6\}$. Ảnh là $\{0, 6, 3\}$, cùng một tập. Đối hạt nhân là $(\mathbb{Z}/9)/\{0, 3, 6\} \cong \mathbb{Z}/3$.
3. $x \mapsto 2x$ là một đồng cấu: giá trị của nó tại $1$ là $2$, và $3 \cdot 2 = 6 = 0$ trong $\mathbb{Z}/6$. Ánh xạ $x \mapsto x$ không được xác định tốt: $3 = 0$ trong $\mathbb{Z}/3$, nhưng $3 \neq 0$ trong $\mathbb{Z}/6$.
:::

::: answer chk:modh-direct-sums
1. $\mathbb{Z}/10 = \{0, 5\} \oplus \{0, 2, 4, 6, 8\}$. Hai môđun con giao nhau tại $0$, và tổng có $2 \cdot 5 = 10$ phần tử.
2. Có. Môđun con $D = \mathbb{Z}(1, 1)$ có phần bù $K = \mathbb{Z}(1, 0)$: $D \cap K = 0$, và $D + K$ chứa $(1, 0)$ và $(1, 1) - (1, 0) = (0, 1)$.
3. Không. Trong $\mathbb{Z}/4$ phần tử $1$ có cấp $4$. Trong $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ mọi phần tử $y$ đều có $2y = 0$.
:::

::: answer chk:modh-free
1. Các vectơ $(1, 1)$ và $(1, -1)$ tạo thành một cơ sở. Mỗi $(a, b)$ với $a + b$ chẵn bằng $s(1, 1) + t(1, -1)$ với $s = (a + b)/2$ và $t = (a - b)/2$, là các số nguyên, và chỉ theo cách này.
2. Ma trận thứ nhất có định thức $4 - 3 = 1$, nên nó là một tự đẳng cấu của $\mathbb{Z}^2$ (@prop:modh-free-matrices). Ma trận thứ hai có định thức $2$, không phải phần tử khả nghịch của $\mathbb{Z}$, nên nó không phải: $(1, 0)$ không nằm trong ảnh của nó.
3. $\mathbb{Z}[x]$ tự do, với cơ sở $1, x, x^2, \dots$. $\mathbb{Z}[\tfrac12]$ không tự do, theo chứng minh của @prop:modh-q-not-free: hai phần tử của nó luôn phụ thuộc tuyến tính, và với $q \neq 0$ trong nó, $q/2$ nằm trong nó nhưng không nằm trong $\mathbb{Z}q$ (@exr:modh-q-not-free).
:::

::: answer chk:modh-exact
1. Khớp: $f$ được xác định tốt vì $3 \cdot 3 = 0$ trong $\mathbb{Z}/9$, và đơn ánh vì $3x = 0$ trong $\mathbb{Z}/9$ chỉ khi $x = 0$ trong $\mathbb{Z}/3$. Ánh xạ $g$ là toàn ánh, và $\ker g = \{0, 3, 6\} = \operatorname{im} f$. Dãy không chẻ ra: $\mathbb{Z}/9$ có một phần tử cấp $9$, còn $\mathbb{Z}/3 \oplus \mathbb{Z}/3$ thì không có.
2. Khớp: $\operatorname{im} f = \{0, 3\} = \ker g$, $f$ đơn ánh và $g$ toàn ánh. Dãy chẻ ra: $s(x) = 4x$ là một đồng cấu $\mathbb{Z}/3 \to \mathbb{Z}/6$, vì $3 \cdot 4 = 12 = 0$ trong $\mathbb{Z}/6$, và $g(s(1)) = 4 = 1$ trong $\mathbb{Z}/3$.
3. $s(t) = (t, 0, 0)$ có $\varphi(s(t)) = t$. Hạt nhân có cơ sở $(1, -1, 0)$ và $(0, 1, -1)$: nếu $a + b + c = 0$, thì $(a, b, c) = a(1, -1, 0) + (a + b)(0, 1, -1)$, và hai vectơ này độc lập tuyến tính.
:::

::: answer chk:modh-torsion
1. Một phần tử $(x, a, b)$ là phần tử xoắn khi và chỉ khi $a = b = 0$. Vậy môđun con xoắn là $\mathbb{Z}/6 \oplus 0 \oplus 0$.
2. Một số nguyên triệt tiêu $\mathbb{Z}/4 \oplus \mathbb{Z}/6$ khi và chỉ khi nó là bội của $4$ và của $6$. Vậy linh hóa tử là $12\mathbb{Z}$.
3. $T(1, 0) = (0, 0)$, nên $x \in \operatorname{Ann}((1, 0))$, và không hằng số khác không nào triệt tiêu $(1, 0)$. Vậy $\operatorname{Ann}((1, 0)) = (x)$. Với $(0, 1)$: $T(0, 1) = (1, 0)$ và $T^2(0, 1) = 0$. Một đa thức $c_0 + c_1 x + \dots$ triệt tiêu $(0, 1)$ khi và chỉ khi $c_0 (0, 1) + c_1 (1, 0) = 0$, tức là $c_0 = c_1 = 0$. Vậy $\operatorname{Ann}((0, 1)) = (x^2)$.
:::

::: answer chk:modh-presentations
1. Ma trận cỡ $3 \times 2$ với các cột $(4, 0, 0)$ và $(0, 6, 0)$: ba phần tử sinh, với $4e_1 = 0$ và $6e_2 = 0$, và không có quan hệ nào cho $e_3$.
2. $\det A = 16 - 36 = -20$, nên môđun có $20$ phần tử.
3. Hàng duy nhất là $(4 \ \ 6)$. Bước 3 và 4 đổi nó thành $(6 \ \ 4)$, rồi $(4 \ \ 2)$, rồi $(2 \ \ 0)$. Phần tử trụ là $2$, và môđun là $\mathbb{Z}/(4\mathbb{Z} + 6\mathbb{Z}) = \mathbb{Z}/2$.
:::

## Bài tập

::: solution exr:modh-modules-or-not
1. Có. $\mathbb{R}$ là một không gian vectơ trên trường con $\mathbb{Q}$, như ở phần 4 của @ex:modh-examples.
2. Không. Tích $\tfrac12 \cdot 1$ không nằm trong $\mathbb{Z}$.
3. Có. Phép nhân được xác định tốt: nếu $a \equiv a'$ modulo $4$, thì $ab \equiv a'b$ modulo $2$; nếu $b \equiv b'$ modulo $2$, thì $ab \equiv ab'$ modulo $2$. Các tiên đề đúng vì chúng đúng trong $\mathbb{Z}$. Đây là môđun cho bởi đồng cấu vành $\mathbb{Z}/4 \to \mathbb{Z}/2$.
4. Không. Phép nhân không được xác định tốt: $0 = 2$ trong $\mathbb{Z}/2$, nhưng $0 \cdot 1 = 0$ và $2 \cdot 1 = 2$ khác nhau trong $\mathbb{Z}/4$.
:::

::: solution exr:modh-submodules-z12
1. Theo @ex:modh-correspondence có sáu môđun con, mỗi môđun con ứng với một ước $d$ của $12$: các nhóm con $d\mathbb{Z}/12\mathbb{Z}$ sinh bởi $d$, với $12/d$ phần tử. Chúng là $\{0\}$, $\{0, 6\}$, $\{0, 4, 8\}$, $\{0, 3, 6, 9\}$, $\{0, 2, 4, 6, 8, 10\}$ và $\mathbb{Z}/12$. Môđun con sinh bởi $d$ nằm trong môđun con sinh bởi $d'$ khi và chỉ khi $d' \mid d$, nên hình vẽ là dàn các ước của $12$, lộn ngược.
2. Vẫn là sáu môđun con đó. Phép nhân với $r + 12\mathbb{Z}$ là phép nhân với số nguyên $r$, nên một nhóm con đóng với các vô hướng của $\mathbb{Z}/12$ khi và chỉ khi nó đóng với các vô hướng của $\mathbb{Z}$.
3. Cả sáu đều cyclic: mỗi môđun con được sinh bởi $d$.
:::

::: solution exr:modh-is-hom
1. Có: $2(a + a') - (b + b') = (2a - b) + (2a' - b')$ và $2(ra) - rb = r(2a - b)$.
2. Không: $2 \cdot 1 = 2$ được ánh xạ đến $4$, nhưng $2 \cdot 1^2 = 2$.
3. Có: nó được xác định tốt, vì $3 \mid 6$, và nó bảo toàn tổng và bội.
4. Ánh xạ $v \mapsto -v$ là một đồng cấu, vì $T(-v) = -Tv$. Phép chiếu $P(a, b) = (a, 0)$ thì không: $PT(1, 0) = P(0, 1) = (0, 0)$, nhưng $TP(1, 0) = T(1, 0) = (0, 1)$. Vậy $P(x \cdot v) \neq x \cdot P(v)$ với $v = (1, 0)$.
:::

::: solution exr:modh-presentation-z2-z
1. $\mathbb{Z}/2 \oplus \mathbb{Z}$: cột $\binom{2}{0}$. $\mathbb{Z}/4 \oplus \mathbb{Z}/6$: ma trận $\operatorname{diag}(4, 6)$. $\mathbb{Z}^3$: cột không có độ dài $3$, một quan hệ không nói gì.
2. Định thức là $4 - 6 = -2$, nên môđun có hai phần tử, theo @prop:modh-quotient-order. Nó là $\mathbb{Z}/2$, nhóm duy nhất có hai phần tử.
:::

::: solution exr:modh-hom-zm-zn
1. $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/12, \mathbb{Z}/18) \cong \mathbb{Z}/6$, với các giá trị $0, 3, 6, 9, 12, 15$ tại $1$, theo @prop:modh-hom-cyclic. $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/5, \mathbb{Z}/7) = 0$, vì $\gcd(5, 7) = 1$: giá trị duy nhất tại $1$ là $0$.
2. Khẳng định thứ nhất là @prop:modh-hom-from-r với $R = \mathbb{Z}$. Với khẳng định thứ hai, một đồng cấu $\varphi: \mathbb{Z}/n \to \mathbb{Z}$ có $n\varphi(1) = \varphi(n \cdot 1) = \varphi(0) = 0$ trong $\mathbb{Z}$, nên $\varphi(1) = 0$ và $\varphi = 0$.
3. Cho $\varphi: \mathbb{Q} \to \mathbb{Z}$ là một đồng cấu và $q \in \mathbb{Q}$. Với mọi $n \geq 1$, $\varphi(q) = \varphi(n \cdot \tfrac{q}{n}) = n\varphi(\tfrac{q}{n})$, nên $n$ chia hết $\varphi(q)$. Số nguyên duy nhất chia hết cho mọi $n \geq 1$ là $0$.
:::

::: solution exr:modh-ideal-free
1. Với $a, b \in I$, $b \cdot a - a \cdot b = 0$. Nếu $a$ và $b$ khác $0$, đây là một quan hệ với các hệ số khác không. Nếu một trong hai bằng $0$, chẳng hạn $a$, thì $1 \cdot a = 0$ là một quan hệ như vậy.
2. Nếu $I$ tự do, một cơ sở có nhiều nhất một phần tử theo phần 1, và nó không rỗng, vì $I \neq 0$. Vậy $I = Ra$ với phần tử cơ sở $a$, và $I$ là iđêan chính. Ngược lại, nếu $I = Ra$ với $a \neq 0$, thì $ra = 0$ cho $r = 0$, vì $R$ là một miền nguyên. Vậy $\{a\}$ là một cơ sở.
3. Theo phần 2, chỉ cần chứng minh $(2, x)$ không phải iđêan chính. Nếu $(2, x) = (f)$, thì $f$ chia hết $2$, nên $f = \pm 1$ hoặc $\pm 2$. Nhưng $\pm 2$ không chia hết $x$, và $1 \notin (2, x)$, vì mọi phần tử $2g + xh$ đều có hệ số tự do chẵn.
:::

::: solution exr:modh-q-not-free
1. Giả sử $\mathbb{Q} = \mathbb{Z}q_1 + \dots + \mathbb{Z}q_k$ với $q_i = a_i / b_i$. Đặt $b = b_1 \cdots b_k$. Khi đó mọi phần tử của $\mathbb{Q}$ là một bội nguyên của $1/b$. Nhưng $1/(2b)$ thì không, vì $1/(2b) = n/b$ cho $n = 1/2$.
2. $\mathbb{Z}[\tfrac12]$ là một môđun con của $\mathbb{Q}$, và $\mathbb{Q}$ không xoắn: $nq = 0$ với $n \neq 0$ cho $q = 0$. Hai phần tử bất kỳ của nó phụ thuộc tuyến tính, như trong chứng minh của @prop:modh-q-not-free, nên một cơ sở sẽ là một phần tử duy nhất $q = a/2^k \neq 0$. Nhưng $q/2 = a/2^{k+1}$ nằm trong $\mathbb{Z}[\tfrac12]$ và không nằm trong $\mathbb{Z}q$.
:::

::: solution exr:modh-torsion-quotient
Viết $f_1 = (1, 2)$ và $f_2 = (0, 1)$. Chúng tạo thành một cơ sở của $\mathbb{Z}^2$, vì $(a, b) = af_1 + (b - 2a)f_2$, và $(2, 4) = 2f_1$.

1. $2(1, 2) = (2, 4)$ nằm trong $\mathbb{Z}(2, 4)$, nên lớp của $f_1$ bị $2$ triệt tiêu. Nó khác $0$, vì $(1, 2)$ không phải một bội nguyên của $(2, 4)$.
2. Cho $n(a, b) \in \mathbb{Z}(2, 4)$ với $n \neq 0$. Trong cơ sở $f_1, f_2$, vế phải không có thành phần $f_2$, nên $n(b - 2a) = 0$, và $b = 2a$. Vậy các lớp xoắn là các lớp của $af_1$, tức là $0$ và lớp của $f_1$. Khi đó $M_{\mathrm{tors}} \cong \mathbb{Z}/2$, và $M/M_{\mathrm{tors}} = \mathbb{Z}^2 / \mathbb{Z}f_1 \cong \mathbb{Z}$, qua $(a, b) \mapsto b - 2a$.
3. Tự đẳng cấu $(a, b) \mapsto (a, b - 2a)$ của $\mathbb{Z}^2$ gửi $f_1$ đến $e_1$ và $(2, 4)$ đến $(2, 0)$. Vậy $M \cong \mathbb{Z}^2/\mathbb{Z}(2, 0) \cong \mathbb{Z}/2 \oplus \mathbb{Z}$.
:::

::: solution exr:modh-invariant-subspaces
1. Một môđun con $W$ của $V_T$ đóng với phép cộng và với phép nhân hằng số, nên nó là một không gian con. Nó đóng với $x$, nên $T(W) \subseteq W$. Ngược lại, một không gian con bất biến đóng với mỗi lũy thừa $T^i$, và do đó với mỗi $f(T) = \sum c_i T^i$.
2. Với $\operatorname{diag}(1, 2)$: $0$, $\mathbb{R}e_1$, $\mathbb{R}e_2$ và $\mathbb{R}^2$, như trong @chk:modh-submodules. Với $T(a, b) = (b, 0)$: một đường thẳng bất biến được sinh ra bởi một vectơ riêng. Từ $(b, 0) = \lambda(a, b)$ ta có $\lambda b = 0$ và $b = \lambda a$, nên $b = 0$. Các môđun con là $0$, $\mathbb{R}e_1$ và $\mathbb{R}^2$.
3. Với $v \neq 0$, các vectơ $v$ và $Tv$ độc lập tuyến tính, vì $Tv$ là $v$ quay một góc vuông. Vậy $\mathbb{R}[x]v \supseteq \mathbb{R}v + \mathbb{R}Tv = \mathbb{R}^2$, và $v$ là một phần tử sinh. Linh hóa tử của $v$ chứa $x^2 + 1$. Không có đa thức khác không nào có bậc không quá $1$ triệt tiêu $v$, vì $c_0 v + c_1 Tv = 0$ buộc $c_0 = c_1 = 0$. Vậy $\operatorname{Ann}(v) = (x^2 + 1)$: nó là $(g)$ với $g$ là đa thức monic có bậc nhỏ nhất trong nó, và $g = x^2 + 1$. Theo @prop:modh-cyclic, $V_T \cong \mathbb{R}[x]/(x^2 + 1)$.
:::

::: solution exr:modh-cokernel
Với $A$: $A(u, v) = (u + 2v)(2, 1)$. Hạt nhân là $\mathbb{Z}(2, -1)$, ảnh là $\mathbb{Z}(2, 1)$. Ánh xạ $\psi(a, b) = a - 2b$ từ $\mathbb{Z}^2$ lên $\mathbb{Z}$ có hạt nhân $\mathbb{Z}(2, 1)$, nên đối hạt nhân $\cong \mathbb{Z}$.

Với $B$: hạt nhân là $0$, ảnh là $2\mathbb{Z} \oplus 4\mathbb{Z}$, và đối hạt nhân là $\mathbb{Z}/2 \oplus \mathbb{Z}/4$.
:::

::: solution exr:modh-isomorphism-proof
1. Cho $K = \ker\varphi$. Nếu $m + K = m' + K$, thì $m - m' \in K$, nên $\varphi(m) = \varphi(m')$, và $\bar\varphi$ được xác định tốt. Nó là một đồng cấu: $\bar\varphi(r(m + K) + (m' + K)) = \varphi(rm + m') = r\varphi(m) + \varphi(m')$. Nếu $\bar\varphi(m + K) = 0$, thì $m \in K$, và $m + K$ là phần tử không của $M/K$. Vậy $\bar\varphi$ đơn ánh. Ảnh của nó là $\operatorname{im}\varphi$.
2. Với $A = 4\mathbb{Z}$ và $B = 6\mathbb{Z}$: $A + B = 2\mathbb{Z}$ và $A \cap B = 12\mathbb{Z}$. Vậy $(4\mathbb{Z} + 6\mathbb{Z})/6\mathbb{Z} \cong 4\mathbb{Z}/12\mathbb{Z}$, là nhóm cyclic cấp $3$, sinh bởi $4$.
3. Cho $p: M \to N$ là một đồng cấu với $p(n) = n$ trên $N$ (@prop:modh-summand). Thu hẹp của nó lên $L$ là một đồng cấu $L \to N$ giữ cố định $N$, nên $N$ là một hạng tử trực tiếp của $L$. Chiều ngược lại sai: $N = L = 2\mathbb{Z}$ là một hạng tử trực tiếp của $L$, nhưng không phải của $M = \mathbb{Z}$ (@ex:modh-not-summand).
:::

::: solution exr:modh-rank-proof
1. Cho $\varphi: R^m \to R^n$ là toàn ánh, và $\mathfrak{m}$ là một iđêan cực đại, với $k = R/\mathfrak{m}$. Như trong chứng minh của @thm:modh-rank, $\varphi$ cảm sinh một ánh xạ $k$-tuyến tính $k^m \cong R^m/\mathfrak{m}R^m \to R^n/\mathfrak{m}R^n \cong k^n$. Nó là toàn ánh, vì $\varphi$ là toàn ánh. Một ánh xạ tuyến tính lên $k^n$ có hạng $n$, và hạng của nó không quá $m$. Vậy $m \geq n$.
2. Nếu một môđun tự do hạng $n$ được sinh ra bởi $m$ phần tử, thì @prop:modh-quotient-of-free cho một ánh xạ toàn ánh $R^m \to R^n$. Vậy $m \geq n$.
3. Chứng minh cần một iđêan cực đại, và vành không không có iđêan cực đại nào: iđêan duy nhất của nó là toàn bộ vành. Trên vành không mọi môđun đều bằng $0$, nên $R^m \cong R^n$ với mọi $m$ và $n$.
:::

::: solution exr:modh-splitting-lemma
Đặt $k(m) = (r(m), g(m))$. Nó là một đồng cấu $M \to N \oplus P$.

Nó là đơn ánh. Nếu $r(m) = 0$ và $g(m) = 0$, thì $m = f(n)$ với một $n$ nào đó, theo tính khớp tại $M$. Khi đó $n = rf(n) = r(m) = 0$, nên $m = 0$.

Nó là toàn ánh. Cho $(n, p)$, chọn $m_0$ với $g(m_0) = p$, và đặt $m = m_0 + f(n - r(m_0))$. Khi đó $g(m) = p$, vì $gf = 0$, và $r(m) = r(m_0) + n - r(m_0) = n$.

Đặt $h = k^{-1}$. Vì $k(f(n)) = (rf(n), gf(n)) = (n, 0)$, ta có $h(n, 0) = f(n)$. Thành phần thứ hai của $k(h(n, p)) = (n, p)$ là $g(h(n, p))$, nên $g(h(n, p)) = p$.
:::

::: solution exr:modh-not-finitely-generated
1. Giả sử $I = (f_1, \dots, f_k)$. Các $f_i$ chỉ dùng hữu hạn biến, chẳng hạn trong số $x_1, \dots, x_N$. Khi đó $x_{N+1} = \sum_i g_i f_i$ với các $g_i \in R$ nào đó. Áp dụng đồng cấu vành $R \to R$ gửi $x_1, \dots, x_N$ đến $0$ và giữ cố định các biến khác. Mỗi $f_i$ nằm trong $I$, nên hệ số tự do của nó bằng $0$, và nó được gửi đến $0$. Vế trái $x_{N+1}$ được giữ cố định. Vậy $x_{N+1} = 0$, điều này sai.
2. Môđun $R$ được sinh bởi $1$, và môđun con $I$ của nó không hữu hạn sinh.
3. Hạt nhân của $R \to R/I$, $r \mapsto r(1 + I)$, là $I$. Một ma trận biểu diễn cho phần tử sinh này sẽ có hữu hạn cột sinh ra $I$, điều mà phần 1 loại trừ.
:::

::: solution exr:modh-noether
Một lời giải nêu tên mục của [@noether1927] nơi các định lý đẳng cấu xuất hiện, và liệt kê những gì chúng giả thiết ở đó. Danh sách gồm một môđun, một tập các toán tử tác động lên nó, các môđun con mà các toán tử ánh xạ vào chính chúng, và các ánh xạ tôn trọng phép cộng và các toán tử. Sau đó lời giải đặt các điều này cạnh các giả thiết của @thm:modh-isomorphism-theorems, và nói giả thiết nào trong số đó bài báo không cần, chẳng hạn một vành vô hướng giao hoán. Bằng lời của chúng ta, định lý thứ nhất phát biểu như sau. Nếu $\varphi$ là một đồng cấu từ $M$ lên $N$, thì $N$ đẳng cấu với thương của $M$ cho môđun con gồm các phần tử mà $\varphi$ gửi đến $0$. Ý chính của bài tập là bài báo chứng minh các định lý một lần, cho môđun, rồi dùng chúng cho iđêan.
:::

::: solution exr:modh-projective
1. Đây là @prop:modh-free-splits.
2. Cho $P$ là xạ ảnh. Theo @prop:modh-quotient-of-free có một ánh xạ toàn ánh $\pi: F \to P$ với $F$ tự do. Dãy $0 \to \ker\pi \to F \to P \to 0$ chẻ ra, nên $F \cong \ker\pi \oplus P$ theo @thm:modh-split, và $P$ là một hạng tử trực tiếp của $F$. Ngược lại, cho $F = P \oplus Q$ là tự do, và cho $0 \to N \to M \xrightarrow{g} P \to 0$ là khớp. Ánh xạ $g'(m, q) = (g(m), q)$ từ $M \oplus Q$ lên $P \oplus Q = F$ chẻ ra theo phần 1: có $s'$ với $g's' = \mathrm{id}$. Viết $s'(p, 0) = (m, q)$. Khi đó $(g(m), q) = (p, 0)$, nên $s(p) = m$ xác định một đồng cấu $s: P \to M$ với $gs = \mathrm{id}_P$.
3. Trên $\mathbb{Z}$, dãy $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$ không chẻ ra (@ex:modh-split), nên $\mathbb{Z}/n$ không xạ ảnh. Trên $\mathbb{Z}/n$, môđun $\mathbb{Z}/n$ tự do, với cơ sở $1$, nên nó xạ ảnh. Trong $\mathbb{Z}/6 = \{0, 3\} \oplus \{0, 2, 4\}$ (@ex:modh-z6) cả hai phần đều là $\mathbb{Z}/6$-môđun con. Vậy $\{0, 2, 4\}$ là một hạng tử trực tiếp của $\mathbb{Z}/6$-môđun tự do $\mathbb{Z}/6$, và nó xạ ảnh theo phần 2. Nó không tự do, theo phần 4 của @ex:modh-free.
:::

::: solution exr:modh-zmodule-compute
1. `Order` trả về $20$ cho ma trận thứ nhất, vì định thức của nó là $-20$. Ma trận thứ hai có hạng $1$: hàng thứ hai của nó bằng $\tfrac32$ lần hàng thứ nhất, nên hàng thứ hai của dạng bậc thang không có phần tử trụ và môđun là vô hạn. Ma trận thứ ba có định thức $-3$, và cấp là $3$.
2. Dạng bậc thang là $H = \begin{pmatrix} 2 & 0 \\ -2 & 10 \end{pmatrix}$, nên `Elements` liệt kê $20$ vectơ $(v_1, v_2)$ với $0 \leq v_1 \leq 1$ và $0 \leq v_2 \leq 9$. Lớp của $e_1$ có cấp $10$. Một bội $te_1$ nằm trong bao tuyến tính chỉ khi $t = 2s$ chẵn. Khi đó $(2s, 0) - s(2, -2) = (0, 2s)$ phải nằm trong $\mathbb{Z}(0, 10)$, nên $5 \mid s$. Vậy không phần tử nào có cấp $20$, và môđun không cyclic. Chương 9 chỉ ra rằng nó là $\mathbb{Z}/2 \oplus \mathbb{Z}/10$.
3. Một lần chạy với $10^5$ ma trận cho mỗi $N$ cho các tỉ lệ sau. Với $N = 5$: $0.0408$ số môđun bằng $0$ và $0.0559$ số môđun vô hạn. Với $N = 20$: $0.0029$ và $0.0059$. Với $N = 100$: $0.0001$ và $0.0005$. Cả hai tỉ lệ giảm nhanh khi $N$ tăng, vì định thức trải ra trên nhiều giá trị hơn. Vậy một ma trận nguyên ngẫu nhiên hầu như luôn biểu diễn một môđun hữu hạn có nhiều hơn một phần tử.
:::
