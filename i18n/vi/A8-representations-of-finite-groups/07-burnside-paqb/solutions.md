---
title: "Lời giải"
source: content/A8-representations-of-finite-groups/07-burnside-paqb/solutions.md
source_hash: "d1fa38e5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bpq-opening
1. Các cấp $30 = 2 \cdot 3 \cdot 5$ và $42 = 2 \cdot 3 \cdot 7$. Cấp tiếp theo là $60$.
2. Trên lớp của $g = (1\ 2)(3\ 4)$ các đặc trưng $1, \operatorname{sgn}, \chi_2, \chi_3, \chi_3'$ nhận các giá trị $1, 1, 2, -1, -1$. Vậy $\sum_\chi \chi(1)\chi(g) = 1 + 1 + 4 - 3 - 3 = 0$. Các đặc trưng với $3 \nmid \chi(1)$ là $1$, $\operatorname{sgn}$ và $\chi_2$, và cả ba đều có $|\chi(g)| = \chi(1)$.
3. Theo A3, @prop:act-p-group-center, $Z(G) \ne 1$. Nếu $Z(G) \ne G$, thì nó là một nhóm con chuẩn tắc khác $1$ và $G$. Nếu $Z(G) = G$, thì $G$ là nhóm abel, và một nhóm con cấp $p$ là chuẩn tắc và không bằng $1$ hay $G$, vì $a \ge 2$.
:::

::: answer chk:bpq-integers
1. Đặt $x = \sqrt 2 + i$. Khi đó $(x - \sqrt 2)^2 = -1$, nên $x^2 + 3 = 2\sqrt 2\,x$. Bình phương hai vế cho $x^4 + 6x^2 + 9 = 8x^2$, nên $x^4 - 2x^2 + 9 = 0$.
2. Có: $\frac{3 + \sqrt 5}{2}$ là một nghiệm của $x^2 - 3x + 1$. Không: $\frac{1 + \sqrt 3}{2}$ có đa thức tối tiểu $x^2 - x - \frac12$, đa thức này không có hệ số nguyên, nên nó không phải là số nguyên đại số theo @prop:bpq-rational, phần 1.
3. Khi đó $\chi(g) = \frac32$ là một số nguyên đại số hữu tỉ theo @prop:bpq-character-values, nên nó là một số nguyên theo @prop:bpq-rational. Nhưng $\frac32$ không phải là số nguyên.
:::

::: answer chk:bpq-degrees
1. $\omega_{\chi_4} = 1, 0, 5, -3, -3$, vì $15 \cdot 0/4 = 0$, $20 \cdot 1/4 = 5$ và $12 \cdot (-1)/4 = -3$.
2. Bậc $3$ là có thể: $3 \mid 12$ và $9 < 12$, và $A_4$ có bậc này. Bậc $4$ thì không, vì $4^2 > 12$, trái với @cor:chor-sum-squares.
3. Mỗi bậc chia hết $4$ theo @cor:bpq-center-degree. Mỗi $z \in Z(G)$ tác động như một vô hướng có giá trị tuyệt đối $1$ (@cor:rgal-center-scalar), nên $|\chi(z)| = \chi(1)$ và $1 = \langle \chi, \chi \rangle \ge |Z(G)|\chi(1)^2/|G|$. Vậy $\chi(1)^2 \le 4$, và các bậc bằng $1$ hoặc $2$.
:::

::: answer chk:bpq-class-lemma
1. Các số đồng hành là $(1 + i)/2$ và $(1 - i)/2$, và đa thức của chúng là $x^2 - x + \frac12$. Nếu $\alpha$ là một số nguyên đại số, thì $\alpha^8 = (i/2)^4 = \frac1{16}$ cũng vậy, theo @thm:bpq-ring. Điều này mâu thuẫn với @prop:bpq-rational. Vậy $\alpha$ không phải là số nguyên đại số.
2. Bậc $2$ tại lớp của $(1\ 2)(3\ 4)$, có cỡ $3$, chứa $2$. Hai đặc trưng bậc $3$ tại lớp của $(1\ 2\ 3)$, có cỡ $8$, chứa $0$.
3. Không. Vì $\gcd(12, 5) = 1$, @thm:bpq-class-lemma cho $\chi(g) = 0$ hoặc $|\chi(g)| = 5$.
:::

::: answer chk:bpq-milestone
1. Nó bao gồm $72 = 2^3 \cdot 3^2$, $100 = 2^2 \cdot 5^2$ và $200 = 2^3 \cdot 5^2$. Nó không bao gồm $120 = 2^3 \cdot 3 \cdot 5$ hay $360 = 2^3 \cdot 3^2 \cdot 5$, và $A_6$ có cấp $360$ và là nhóm đơn.
2. Các cỡ $3$ và $8 = 2^3$ là lũy thừa của số nguyên tố. Lớp có cỡ $3$ cùng với $1$ tạo thành $V_4$. Lớp có cỡ $8$ gồm các $3$-chu trình, và chúng sinh ra $A_4$.
3. Với $g \in Z(Q)$, toàn bộ $Q$ tâm hóa $g$, nên $|C|$ chia hết $[G : Q] = p^a$. Với một phần tử tùy ý cấp $q$, cỡ của lớp có thể chia hết cho $q$, và khi đó nó không nhất thiết là lũy thừa của một số nguyên tố.
:::

::: answer chk:bpq-frobenius
1. $D_5$ tác động lên năm đỉnh của một ngũ giác. Một phép phản xạ giữ cố định một đỉnh, và một phép quay khác $1$ không giữ cố định đỉnh nào. Vậy không có phần tử nào khác $1$ giữ cố định hai điểm, và $D_5$ là một nhóm Frobenius với $H$ là nhóm con ổn định $\langle s \rangle$ của một đỉnh. Hạt nhân là nhóm các phép quay $C_5$.
2. Không. Với $H = S_3$ là nhóm con ổn định của $4$ và $g = (3\ 4) \notin H$, nhóm $gHg^{-1}$ là nhóm con ổn định của $3$, và $(1\ 2)$ nằm trong cả hai.
3. Trên các lớp của $1$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$ và $(1\ 3\ 2)$, $\theta_\psi = 1, 1, \omega, \omega^2$. Nó là một đặc trưng tuyến tính với hạt nhân $V_4$.
:::

## Bài tập

::: solution exr:bpq-golden
Số $\varphi = (1 + \sqrt 5)/2$ là một nghiệm của $x^2 - x - 1$. Số $\frac12$ hữu tỉ và không phải là số nguyên, nên nó không phải là số nguyên đại số theo @prop:bpq-rational. Với $\beta = (1 + \sqrt 5)/4$, ta có $(4\beta - 1)^2 = 5$, nên $\beta$ là một nghiệm của $x^2 - \frac12x - \frac14$. Đa thức này bất khả quy trên $\mathbb{Q}$, vì $\beta$ vô tỉ, nên nó là đa thức tối tiểu của $\beta$. Nó không có hệ số nguyên, nên $\beta$ không phải là số nguyên đại số theo @prop:bpq-rational, phần 1.
:::

::: solution exr:bpq-order-15
Mỗi bậc chia hết $15$ theo @thm:bpq-degree-divides, và bình phương của nó không quá $15$ theo @cor:chor-sum-squares. Vậy các bậc là $1$ và $3$. Gọi $\ell$ là số đặc trưng tuyến tính và $k$ là số đặc trưng bậc $3$. Khi đó $15 = \ell + 9k$. Theo @prop:rgal-linear-abelianization, $\ell$ là số đặc trưng tuyến tính của nhóm abel $G/G'$, bằng $[G : G']$ theo @thm:rgal-abelian-degree-one. Vậy $\ell$ chia hết $15$. Ở đây $k = 1$ cho $\ell = 6$, không chia hết $15$. Vậy $k = 0$, $\ell = 15$, và $G' = 1$.
:::

::: solution exr:bpq-order-8
Với $p = 2$, @cor:bpq-order-p2 cho $p^2 = 4$ đặc trưng tuyến tính và $p - 1 = 1$ đặc trưng bậc $p = 2$. Vậy các bậc là $1, 1, 1, 1, 2$, với $4 \cdot 1 + 4 = 8$. Các bảng của $D_4$ và $Q_8$ trong Chương 4 có các bậc này.
:::

::: solution exr:bpq-determinant
Gọi $m$ là vectơ cột gồm các $m_i$ và $A = (a_{ij})$. Khi đó $(\alpha I - A)m = 0$. Vì $1 \in M$ là một tổ hợp nguyên của các $m_i$, có một $m_i \ne 0$, nên $m \ne 0$. Một ma trận vuông có một vectơ khác không trong hạt nhân thì có định thức $0$, nên $\det(\alpha I - A) = 0$. Khai triển $f(x) = \det(xI - A)$ theo công thức Leibniz. Mỗi số hạng là một tích của các phần tử $x\delta_{ij} - a_{ij}$, nên $f \in \mathbb{Z}[x]$. Chỉ có tích của các phần tử trên đường chéo có bậc $r$, nên $f$ là đa thức monic bậc $r$. Vậy $\alpha$ là một nghiệm của đa thức monic $f$.
:::

::: solution exr:bpq-rational-root
Cho $\alpha = a/b$ với $\gcd(a, b) = 1$ và $b \ge 1$ là một nghiệm của $x^n + c_{n-1}x^{n-1} + \dots + c_0$ với $c_i \in \mathbb{Z}$. Nhân với $b^n$:
$$ a^n = -b\bigl(c_{n-1}a^{n-1} + c_{n-2}a^{n-2}b + \dots + c_0b^{n-1}\bigr) . $$
Vậy $b \mid a^n$. Nếu một số nguyên tố $r$ chia hết $b$, thì $r \mid a^n$ và $r \mid a$, trái với $\gcd(a, b) = 1$. Vậy $b = 1$, và $\alpha = a$ là một số nguyên.
:::

::: solution exr:bpq-order-p3
Theo A3, @prop:act-p-group-center, $Z(G) \ne 1$, và $Z(G) \ne G$. Giả sử $|Z(G)| = p^2$. Khi đó $G/Z(G)$ có cấp $p$ và được sinh bởi một $xZ(G)$ nào đó. Mỗi phần tử của $G$ có dạng $x^iz$ với $z \in Z(G)$, và hai phần tử như vậy giao hoán với nhau. Vậy $G$ là nhóm abel, điều này sai. Vậy $|Z(G)| = p$ và $[G : Z(G)] = p^2$.

Mỗi $z \in Z(G)$ tác động như một vô hướng $c$ theo @cor:rgal-center-scalar, và $|c| = 1$ vì $z$ có cấp hữu hạn. Vậy $|\chi(z)| = \chi(1)$, và
$$ 1 = \langle \chi, \chi \rangle \ge \frac{1}{|G|}\sum_{z \in Z(G)} |\chi(z)|^2 = \frac{|Z(G)|\,\chi(1)^2}{|G|} . $$
Vậy $\chi(1)^2 \le [G : Z(G)] = p^2$. Theo @cor:bpq-center-degree, $\chi(1)$ chia hết $p^2$, nên $\chi(1) \in \{1, p\}$.
:::

::: solution exr:bpq-mobius
Cho $\gcd(a, b) = 1$, và cho $\varepsilon$ và $\eta$ là một căn nguyên thủy bậc $a$ và một căn nguyên thủy bậc $b$ của đơn vị. Nếu $(\varepsilon\eta)^k = 1$, thì $\varepsilon^k = \eta^{-k}$ vừa là căn bậc $a$ vừa là căn bậc $b$ của đơn vị, nên cấp của nó chia hết $\gcd(a, b) = 1$. Vậy $a \mid k$ và $b \mid k$, và $\varepsilon\eta$ là một căn nguyên thủy bậc $ab$. Cùng lập luận đó chỉ ra rằng $\varepsilon\eta = \varepsilon'\eta'$ buộc $\varepsilon = \varepsilon'$ và $\eta = \eta'$. Cho $\omega$ là một căn nguyên thủy bậc $ab$, và chọn $u, v$ với $ua + vb = 1$. Khi đó $\omega = \omega^{vb}\omega^{ua}$. Ở đây $\omega^b$ có cấp $a$ và $v$ nguyên tố cùng nhau với $a$, nên $\omega^{vb}$ là một căn nguyên thủy bậc $a$. Tương tự, $\omega^{ua}$ là một căn nguyên thủy bậc $b$. Vậy $(\varepsilon, \eta) \mapsto \varepsilon\eta$ là một song ánh, và $r_{ab}(1) = r_a(1)r_b(1)$.

Tổng của mọi căn bậc $m$ của đơn vị bằng $1$ khi $m = 1$ và bằng $0$ khi $m > 1$. Các căn nguyên thủy bậc $p^e$ là các căn bậc $p^e$ không phải là căn bậc $p^{e-1}$. Vậy $r_p(1) = 0 - 1 = -1$, và $r_{p^e}(1) = 0 - 0 = 0$ với $e \ge 2$. Bây giờ viết $n$ thành tích của các lũy thừa của số nguyên tố và dùng phần đầu.
:::

::: solution exr:bpq-pq
Mỗi bậc chia hết $pq$ theo @thm:bpq-degree-divides, và bình phương của nó không quá $pq < q^2$. Vậy các bậc là $1$ và $p$. Gọi $\ell$ là số đặc trưng tuyến tính và $k$ là số đặc trưng bậc $p$. Khi đó $pq = \ell + kp^2$, và $\ell = [G : G']$ chia hết $pq$, như trong @exr:bpq-order-15. Vì $\ell = p(q - kp)$, ta có $p \mid \ell$, nên $\ell = p$ hoặc $\ell = pq$. Nếu $\ell = p$, thì $q - kp = 1$ và $p \mid q - 1$, điều này bị loại trừ. Vậy $\ell = pq$ và $G' = 1$. Theo định lý Cauchy trong A3, $G$ có các phần tử $x$ cấp $p$ và $y$ cấp $q$. Chúng giao hoán với nhau, nên $xy$ có cấp $pq$, và $G$ là nhóm cyclic.
:::

::: solution exr:bpq-half-sums
Nếu $\eta = \varepsilon$, trung bình bằng $\varepsilon$. Nếu $\eta = -\varepsilon$, nó bằng $0$. Cả hai đều là số nguyên đại số.

Ngược lại, đặt $\xi = \varepsilon\eta^{-1}$ và $\beta = (1 + \xi)/2$, sao cho $(\varepsilon + \eta)/2 = \eta\beta$. Nếu $\eta\beta$ là một số nguyên đại số, thì $\beta = \eta^{-1}(\eta\beta)$ cũng vậy, theo @thm:bpq-ring. Số $\beta$ là trung bình của các căn bậc $n$ là $1$ và $\xi$, với các số đồng hành $\beta_j = (1 + \xi^j)/2$. Vì $\xi = 2\beta - 1$,
$$ \beta_j = \frac{1 + (2\beta - 1)^j}{2} = \frac{1 + (-1)^j}{2} + \sum_{i=1}^j \binom{j}{i}2^{i-1}(-1)^{j-i}\beta^i . $$
Số hạng đầu bằng $0$ hoặc $1$, nên $\beta_j \in \mathbb{Z}[\beta]$. Mỗi phần tử của $\mathbb{Z}[\beta]$ là một số nguyên đại số theo @thm:bpq-ring. Theo @lem:bpq-average, $\beta = 0$ hoặc $|\beta| = 1$. Nếu $\beta = 0$, thì $\xi = -1$. Nếu $|1 + \xi| = 2$, thì $\xi = 1$. Vậy $\eta = \pm\varepsilon$.
:::

::: solution exr:bpq-frobenius-count
Cho $h \in H$ và $x \in N$, cả hai đều khác $1$, với $hx = xh$. Khi đó $h = xhx^{-1} \in H \cap xHx^{-1}$. Vì $N \cap H = 1$, ta có $x \notin H$, nên $H \cap xHx^{-1} = 1$, điều này sai. Theo @thm:bpq-frobenius-kernel, $N$ chuẩn tắc, nên $H$ tác động lên $N \setminus \{1\}$ bằng phép liên hợp. Nhóm con ổn định của mỗi điểm là $1$, nên mỗi quỹ đạo có $|H|$ phần tử, và $|H|$ chia hết $|N| - 1$. Với $S_3$, $A_4$ và $F_{20}$, các cặp $(|H|, |N| - 1)$ là $(2, 2)$, $(3, 3)$ và $(4, 4)$.
:::

::: solution exr:bpq-compute
Các phép kiểm thử `TestS5` và `TestGL2F3` trong `examples/A8/algint/algint_test.go` làm việc này với `Central` và `ClassLemma`. Với $S_5$, trên các lớp có kiểu $1^5$, $2\,1^3$, $3\,1^2$, $2^2\,1$, $4\,1$, $3\,2$ và $5$, với các cỡ $1, 10, 20, 15, 30, 20, 24$, các hàng của $\omega$ ứng với các bậc $1, 1, 4, 4, 5, 5, 6$ là
$$ \begin{gathered} 1, 10, 20, 15, 30, 20, 24; \quad 1, -10, 20, 15, -30, -20, 24; \\ 1, 5, 5, 0, 0, -5, -6; \quad 1, -5, 5, 0, 0, 5, -6; \quad 1, 2, -4, 3, -6, 4, 0; \\ 1, -2, -4, 3, 6, -4, 0; \quad 1, 0, 0, -5, 0, 0, 4 . \end{gathered} $$
Tất cả đều là số nguyên. Các ô là bậc $4$ tại lớp $2^2\,1$ có cỡ $15$, hai lần, và bậc $5$ tại lớp $5$ có cỡ $24$, hai lần, và mỗi ô chứa $0$. Hàng cuối cho $\omega = 24 \cdot 1/6 = 4$ trên các $5$-chu trình.

Với $\mathrm{GL}_2(\mathbb{F}_3)$, với các lớp có cỡ $1, 1, 6, 8, 8, 12, 6, 6$ gồm các phần tử cấp $1, 2, 4, 3, 6, 2, 8, 8$, các đặc trưng trung thành bậc $2$ cho $\omega = 1, -1, 0, -4, 4, 0, \pm 3i\sqrt 2, \mp 3i\sqrt 2$, và các giá trị khác là số nguyên. Bốn ô là hai đặc trưng bậc $3$ tại hai lớp có cỡ $8$, và mỗi ô chứa $0$.
:::

::: solution exr:bpq-lean
```lean
import Mathlib.RepresentationTheory.Character

example {k G V : Type*} [Field k] [Group G] [Finite G] [AddCommGroup V] [Module k V]
    [FiniteDimensional k V] (ρ : Representation k G V) (g h : G) :
    IsIntegral ℤ (ρ.character g * ρ.character h + ρ.character (g * h)) :=
  ((ρ.isIntegral_character g).mul (ρ.isIntegral_character h)).add
    (ρ.isIntegral_character (g * h))
```
Bổ đề `Representation.isIntegral_character` cho biết mỗi giá trị nguyên trên $\mathbb{Z}$, với mọi trường $k$ và mọi nhóm hữu hạn. Sau đó `IsIntegral.mul` và `IsIntegral.add` cho biết tập các phần tử nguyên đóng với tích và tổng.
:::

::: solution exr:bpq-kronecker
Gọi $s$ là số các $j$ nguyên tố cùng nhau với $n$, và đặt $\alpha_j = c(\zeta^j)$. Với $m \ge 1$, số $\alpha^m = c(\zeta)^m$ có các số đồng hành $\alpha_j^m$ ứng với đa thức $c(x)^m$. Như trong chứng minh của @lem:bpq-average, đa thức $P_m(x) = \prod_j (x - \alpha_j^m)$ có hệ số hữu tỉ theo @lem:bpq-galois-average. Các hệ số này là số nguyên đại số theo @thm:bpq-ring, nên chúng là số nguyên. Hệ số của $x^{s-k}$ là tổng của $\binom{s}{k}$ tích của các số có giá trị tuyệt đối không quá $1$, nên giá trị tuyệt đối của nó không quá $\binom{s}{k}$. Vậy chỉ có hữu hạn đa thức $P_m$ xuất hiện, và các nghiệm của chúng tạo thành một tập hữu hạn $R$. Mỗi $\alpha^m$ nằm trong $R$, nên $\alpha^m = \alpha^{m'}$ với một cặp $m < m'$ nào đó. Vì $\alpha \ne 0$, $\alpha^{m' - m} = 1$.
:::

::: solution exr:bpq-class-center
Cho $\rho$ có đặc trưng $\chi$. Theo @thm:bpq-class-lemma, $|\chi(g)| = \chi(1)$, nên $\rho(g) = cI$ theo @prop:chor-basic, phần 4. Với mỗi $h \in G$, $\rho(ghg^{-1}h^{-1}) = cI\rho(h)c^{-1}I\rho(h)^{-1} = I$. Vậy $ghg^{-1}h^{-1} \in K$, và $gK$ giao hoán với mỗi $hK$.

Cho $G$ là nhóm đơn không abel, với $\chi \ne 1$. Khi đó $K$ là một nhóm con chuẩn tắc khác $G$, nên $K = 1$. Nếu $\chi(g) \ne 0$, thì $g$ nằm trong $Z(G)$, một nhóm con chuẩn tắc khác $G$, nên $g = 1$. Trong $A_5$ năm ô của @fig:bpq-a5-check chứa $0$, đúng như điều này dự đoán.
:::

::: solution exr:bpq-minimal-normal
Theo @thm:bpq-burnside, $G$ giải được, và $N$ cũng vậy theo A3, @thm:solv-closure. Phép liên hợp bởi $x \in G$ biến $N$ lên $N$ và biến hoán tử thành hoán tử, nên nó biến $N'$ lên $N'$, và $N'$ chuẩn tắc trong $G$. Vì $N \ne 1$ giải được, $N' \ne N$. Theo tính tối tiểu, $N' = 1$, nên $N$ là nhóm abel.

Cho $r \in \{p, q\}$ chia hết $|N|$. Các phần tử của $N$ có cấp là lũy thừa của $r$ tạo thành một nhóm con, vì $N$ là nhóm abel. Phép liên hợp bởi $G$ biến nhóm con này vào chính nó, và nó khác $1$ theo định lý Cauchy. Vậy nó bằng $N$, và $N$ là một $r$-nhóm. Tương tự, các phần tử $x \in N$ với $x^r = 1$ tạo thành một nhóm con chuẩn tắc của $G$ khác $1$, nên chúng lấp đầy $N$, và mỗi phần tử khác $1$ có cấp $r$.
:::

::: solution exr:bpq-frobenius-abelian
Vì $H$ là nhóm abel, mỗi $\psi \in \operatorname{Irr}(H)$ là tuyến tính (@thm:rgal-abelian-degree-one), nên $\theta_\psi(1) = 1$. Với $\psi, \psi'$, cả $\theta_\psi\theta_{\psi'}$ và $\theta_{\psi\psi'}$ đều bằng $1$ trên $N$ và nhận giá trị $\psi(h)\psi'(h)$ tại mỗi liên hợp của $h \in H$, $h \ne 1$. Mỗi phần tử nằm trong $N$ hoặc trong một liên hợp của $H$, nên hai hàm này trùng nhau. Thu hẹp của $\theta_\psi$ về $H$ là $\psi$, nên $\psi \mapsto \theta_\psi$ là đơn ánh. Vì $G = NH$ và $N \cap H = 1$, ánh xạ $h \mapsto hN$ từ $H$ vào $G/N$ là toàn ánh với hạt nhân $1$, nên $G/N \cong H$. Với $F_{20}$ và $\psi_k(x \mapsto 2x) = i^k$, trên các lớp của $1$, $x + 1$, $4x$, $2x$ và $3x$,
$$ \theta_{\psi_k} = 1, 1, (-1)^k, i^k, (-i)^k \qquad (k = 0, 1, 2, 3), $$
là bốn đặc trưng tuyến tính của Chương 5.
:::

::: solution exr:bpq-tate
Đặt $\rho_m(g_1, \dots, g_m) = \rho(g_1) \otimes \dots \otimes \rho(g_m)$. Đặc trưng của nó là $\chi(g_1)\cdots\chi(g_m)$, đặc trưng này bất khả quy theo @prop:ctab-direct-product và quy nạp theo $m$. Theo @cor:rgal-center-scalar, mỗi $z \in Z$ tác động như $\lambda(z)I$, với $\lambda(zz') = \lambda(z)\lambda(z')$. Với $(z_1, \dots, z_m)$ thuộc nhóm con $D$ gồm các phần tử với $z_1 \cdots z_m = 1$,
$$ \rho_m(z_1, \dots, z_m) = \lambda(z_1)\cdots\lambda(z_m)I = \lambda(z_1 \cdots z_m)I = I . $$
Nhóm con $D$ nằm trong tâm, nên nó chuẩn tắc, và $\rho_m$ xác định một biểu diễn của $G^m/D$ với cùng ảnh. Biểu diễn này bất khả quy, vì nó có cùng các không gian con bất biến. Bậc của nó là $d^m$, và $|G^m/D| = |G|^m/|Z|^{m-1} = [G : Z]^m|Z|$. Theo @thm:bpq-degree-divides, $d^m$ chia hết $[G : Z]^m|Z|$.

Đặt $t = [G : Z]$ và viết $t/d = u/v$ ở dạng tối giản. Khi đó $[G : Z]^m|Z|/d^m = (u/v)^m|Z|$ là một số nguyên với mỗi $m$, nên $v^m$ chia hết $|Z|$ với mỗi $m$. Vậy $v = 1$, và $d$ chia hết $t$.
:::

::: solution exr:bpq-matsuyama
1. Một nhóm con thực sự có cấp $p^{a'}q^{b'} < |G|$, nên nó giải được. Nếu $1 \ne N \ne G$ chuẩn tắc, thì $N$ và $G/N$ giải được vì cùng lý do đó, và khi đó $G$ cũng giải được theo A3, @thm:solv-closure. Vậy $G$ là nhóm đơn, và $G \ne 1$. Một nhóm abel thì giải được, nên $G$ không abel. Nếu $a = 0$, thì $Z(G) \ne 1$ theo A3, @prop:act-p-group-center, nên $Z(G) = G$ và $G$ là nhóm abel, điều này sai. Vậy $a \ge 1$, và tương tự $b \ge 1$.
2. Theo định lý Lagrange $P \cap Q = 1$. Nếu $xy = x'y'$ với $x, x' \in P$ và $y, y' \in Q$, thì $x'^{-1}x = y'y^{-1} \in P \cap Q$, nên $x = x'$ và $y = y'$. Vậy $PQ$ có $|P||Q| = |G|$ phần tử.
3. Vì $Q \le C_G(g)$, $|C| = [G : C_G(g)]$ chia hết $p^a$. Nếu $|C| = 1$, thì $Z(G) \ne 1$, nên $Z(G) = G$, điều này sai. Vậy $|C| = p^k$ với $k \ge 1$. Mỗi $y \in G$ có dạng $xq$ với $x \in P$ và $q \in Q$ theo phần 2, và $ygy^{-1} = xqgq^{-1}x^{-1} = xgx^{-1}$. Vậy $C = \{xgx^{-1} : x \in P\}$.
4. Nhóm con sinh bởi $C$ chuẩn tắc và khác $1$, nên nó bằng $G$. Theo phần 3, các phần tử sinh của nó là các $xgx^{-1}$ với $x \in P$. Vì $|C| > 1$, $C_G(g) \ne G$, nên nó giải được theo phần 1, và nó chứa $Q$.
:::
