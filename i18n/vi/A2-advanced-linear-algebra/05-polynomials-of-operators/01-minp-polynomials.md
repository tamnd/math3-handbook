---
title: Đa thức trên một trường
source: content/A2-advanced-linear-algebra/05-polynomials-of-operators/01-minp-polynomials.md
source_hash: "cfe4d2d1"
translator: agent
reviewed_by: ""
---

Cho $F$ là một trường. Một đa thức trên $F$ là một biểu thức $p(x) = a_0 + a_1 x + \dots + a_m x^m$ với các hệ số $a_i$ thuộc $F$. Hai đa thức bằng nhau khi các hệ số của chúng bằng nhau. Các đa thức trên $F$ tạo thành tập $F[x]$, với phép cộng và phép nhân thông thường. Nếu $a_m \neq 0$ thì bậc của $p$ là $m$ và $a_m$ là hệ số cao nhất của nó. Đa thức không không có bậc, và ta gán cho nó bậc $-\infty$. Một đa thức là chuẩn hóa khi hệ số cao nhất của nó bằng $1$.

Trên một trường hữu hạn, một đa thức không giống với hàm số mà nó cho. Trên $\mathbb{F}_2$, đa thức $x^2 + x$ khác không, nhưng giá trị của nó tại $0$ và tại $1$ đều bằng $0$. Đó là lý do ta so sánh các hệ số, chứ không so sánh các giá trị.

Hệ số cao nhất của $pq$ là tích các hệ số cao nhất của $p$ và $q$. Tích của các phần tử khác không của một trường thì khác không, nên
$$ \deg(pq) = \deg p + \deg q. $$
Nói riêng $pq \neq 0$ khi $p \neq 0$ và $q \neq 0$, và ta có thể giản ước: nếu $pq = pr$ và $p \neq 0$ thì $q = r$.

## Phép chia có dư

::: proposition prop:minp-division (Phép chia có dư)
Cho $a$ và $b$ là các đa thức trên $F$, với $b \neq 0$. Có duy nhất các đa thức $q$ và $r$ với
$$ a = qb + r, \qquad \deg r < \deg b. $$
:::

::: proof
Sự tồn tại, bằng quy nạp theo bậc của $a$. Nếu $\deg a < \deg b$, lấy $q = 0$ và $r = a$. Nếu không, cho $a$ có bậc $m$ và hệ số cao nhất $\alpha$, và cho $b$ có bậc $n \leq m$ và hệ số cao nhất $\beta$. Đa thức $a_1 = a - (\alpha / \beta) x^{m - n} b$ có bậc nhỏ hơn $m$, vì các số hạng bậc $m$ triệt tiêu nhau. Theo giả thiết quy nạp, $a_1 = q_1 b + r$ với $\deg r < \deg b$. Khi đó $a = (q_1 + (\alpha / \beta) x^{m-n}) b + r$.

Sự duy nhất. Nếu $qb + r = q'b + r'$ thì $(q - q')b = r' - r$. Vế phải có bậc nhỏ hơn $\deg b$. Nếu $q \neq q'$ thì vế trái có bậc ít nhất là $\deg b$. Vậy $q = q'$, và khi đó $r = r'$.
:::

::: lean prop:minp-division
:::

Chứng minh này chính là phép chia đa thức theo cột, và nó đúng trên mọi trường vì nó chỉ chia cho hệ số cao nhất $\beta \neq 0$ của $b$. Ta gọi $q$ là [thương]{.idx} và $r$ là [số dư]{.idx}. Ta nói $b$ chia hết $a$, và viết $b \mid a$, khi số dư bằng $0$.

::: algorithm alg:minp-divmod (Phép chia có dư)
1. đặt $q = 0$ và $r = a$
2. khi $\deg r \geq \deg b$
3. | đặt $k = \deg r - \deg b$ và $c = (\text{hệ số cao nhất của } r) / (\text{hệ số cao nhất của } b)$
4. | cộng $c x^k$ vào $q$, và trừ $c x^k b$ khỏi $r$
5. trả về $q$ và $r$
:::

```go file=examples/A2/poly/poly.go region=divmod
r = FromRats(a)
n := b.Degree()
q = make(Poly, max(r.Degree()-n+1, 0))
for i := range q {
    q[i] = new(big.Rat)
}
inv := new(big.Rat).Inv(b[n])
for r.Degree() >= n {
    k := r.Degree() - n                  // the next term of q is c x^k
    c := new(big.Rat).Mul(r.Lead(), inv) // it cancels the leading term of r
    q[k] = c
    for i := 0; i <= n; i++ {
        r[i+k].Sub(r[i+k], new(big.Rat).Mul(c, b[i]))
    }
    r = r.trim()
}
return q.trim(), r
```

Gói `examples/A2/poly` lưu một đa thức dưới dạng danh sách các hệ số hữu tỉ của nó, nên các phép tính là chính xác. Chẳng hạn, nó chia $x^4 + 1$ cho $x^2 + x + 1$ và được
$$ x^4 + 1 = (x^2 - x)(x^2 + x + 1) + (x + 1). $$
Với $b = x - c$, số dư là một hằng số, và thay $x = c$ cho thấy nó bằng $a(c)$. Vậy $x - c$ chia hết $a$ đúng khi $a(c) = 0$: đây là định lý về nghiệm và nhân tử, nay trên một trường bất kỳ. Một đa thức khác không bậc $m$ có nhiều nhất $m$ nghiệm trong $F$, vì mỗi nghiệm tách ra một nhân tử bậc $1$.

## Ước chung lớn nhất

::: definition def:minp-gcd (Ước chung lớn nhất)
Cho $a$ và $b$ là các đa thức trên $F$, không đồng thời bằng không. Một [ước chung lớn nhất]{.idx} của $a$ và $b$ là một đa thức chuẩn hóa $g$ chia hết $a$ và $b$ và chia hết cho mọi ước chung của $a$ và $b$. Ta viết $g = \gcd(a, b)$. Khi $\gcd(a, b) = 1$, các đa thức $a$ và $b$ nguyên tố cùng nhau.
:::

::: lean def:minp-gcd
:::

Hai đa thức chuẩn hóa chia hết lẫn nhau thì bằng nhau. Vậy có nhiều nhất một ước chung lớn nhất. Mệnh đề tiếp theo chỉ ra rằng có một ước chung lớn nhất, và nó là một tổ hợp của $a$ và $b$.

::: proposition prop:minp-bezout (Bézout)
Cho $a$ và $b$ là các đa thức trên $F$, không đồng thời bằng không. Khi đó $\gcd(a, b)$ tồn tại, và có các đa thức $s$ và $t$ với
$$ sa + tb = \gcd(a, b). $$
Nó là đa thức chuẩn hóa có bậc nhỏ nhất có dạng $sa + tb$.
:::

::: proof
Tập $I = \{sa + tb : s, t \in F[x]\}$ chứa một đa thức khác không. Gọi $g$ là một đa thức có bậc nhỏ nhất trong $I \setminus \{0\}$, và chia nó cho hệ số cao nhất của nó, để $g$ là chuẩn hóa và vẫn thuộc $I$. Chia $a$ cho $g$: $a = qg + r$ với $\deg r < \deg g$. Khi đó $r = a - qg$ thuộc $I$, và bậc của nó nhỏ hơn bậc của $g$, nên $r = 0$. Do đó $g \mid a$, và tương tự $g \mid b$. Nếu $d$ chia hết $a$ và $b$ thì $d$ chia hết $sa + tb = g$. Vậy $g$ là ước chung lớn nhất.
:::

::: lean prop:minp-bezout
:::

Chứng minh không cho cách tìm $s$ và $t$. [[euclidean-algorithm|Thuật toán Euclid]] thì cho. Chia $a$ cho $b$, rồi chia $b$ cho số dư, và tiếp tục cho đến khi số dư bằng $0$:
$$ r_0 = a, \quad r_1 = b, \quad r_{i-1} = q_i r_i + r_{i+1}. $$
Một ước chung của $r_{i-1}$ và $r_i$ chia hết $r_{i+1}$, và một ước chung của $r_i$ và $r_{i+1}$ chia hết $r_{i-1}$. Vậy mọi cặp $(r_{i-1}, r_i)$ có cùng các ước chung, và số dư khác không cuối cùng, sau khi chuẩn hóa, là ước chung lớn nhất. Bậc giảm sau mỗi bước, nên thuật toán dừng sau nhiều nhất $\deg b + 1$ phép chia (@fig:minp-euclid-steps). Nếu ta giữ $r_i = s_i a + t_i b$ cho mỗi số dư, ta được $s$ và $t$ ở cuối.

::: algorithm alg:minp-gcd (Thuật toán Euclid mở rộng)
1. đặt $(r_0, s_0, t_0) = (a, 1, 0)$ và $(r_1, s_1, t_1) = (b, 0, 1)$
2. khi $r_1 \neq 0$
3. | chia: $r_0 = q r_1 + r$
4. | thay $(r_0, r_1)$ bằng $(r_1, r)$, $(s_0, s_1)$ bằng $(s_1, s_0 - q s_1)$ và $(t_0, t_1)$ bằng $(t_1, t_0 - q t_1)$
5. gọi $c$ là hệ số cao nhất của $r_0$
6. trả về $g = r_0 / c$, $s = s_0 / c$ và $t = t_0 / c$
:::

```go file=examples/A2/poly/poly.go region=gcd
r0, r1 := FromRats(a), FromRats(b)
s0, s1 := New(1), Poly{} // invariant: r0 = s0 a + t0 b
t0, t1 := Poly{}, New(1) // and r1 = s1 a + t1 b
for !r1.IsZero() {
    q, r := DivMod(r0, r1)
    r0, r1 = r1, r
    s0, s1 = s1, Sub(s0, Mul(q, s1))
    t0, t1 = t1, Sub(t0, Mul(q, t1))
}
if r0.IsZero() {
    return Poly{}, Poly{}, Poly{}
}
c := new(big.Rat).Inv(r0.Lead()) // make the gcd monic
return Scale(c, r0), Scale(c, s0), Scale(c, t0)
```

::: figure fig:minp-euclid-steps {fig=a2-minp-euclid-steps width=0.85}
Bậc của các số dư trong thuật toán Euclid. Với $x^6 + 1$ và $x^5 + 2x^3 + x + 1$ trên $\mathbb{Q}$, mỗi bước hạ bậc đi một, và ước chung lớn nhất là $1$. Với $x^3 - 1$ và $x^2 - 1$, số dư thứ hai bằng $0$, và ước chung lớn nhất là $x - 1$.
:::

::: example ex:minp-gcd (Một ước chung lớn nhất và các hệ số Bézout của nó)
Cho $a = x^3 - 1$ và $b = x^2 - 1$ trên $\mathbb{Q}$. Phép chia thứ nhất cho $x^3 - 1 = x(x^2 - 1) + (x - 1)$. Phép chia thứ hai cho $x^2 - 1 = (x + 1)(x - 1) + 0$. Vậy $\gcd(a, b) = x - 1$, và dòng thứ nhất cho $x - 1 = 1 \cdot a - x \cdot b$: ở đây $s = 1$ và $t = -x$.
:::

## Đa thức bất khả quy và sự phân tích

::: definition def:minp-irreducible (Đa thức bất khả quy)
Một đa thức $p$ trên $F$ có bậc ít nhất $1$ là một **đa thức bất khả quy** trên $F$ khi nó không phải là tích của hai đa thức trên $F$ có bậc nhỏ hơn.
:::

::: lean def:minp-irreducible
:::

Tính bất khả quy phụ thuộc vào trường. Mọi đa thức bậc $1$ đều bất khả quy. Một đa thức bậc $2$ hoặc $3$ không bất khả quy thì có một nhân tử bậc $1$, nên nó bất khả quy trên $F$ đúng khi nó không có nghiệm trong $F$.

::: example ex:minp-irreducible (Cùng một đa thức trên bốn trường)
1. Trên $\mathbb{Q}$, $x^2 - 2$ bất khả quy, vì $\sqrt{2}$ không hữu tỉ. Trên $\mathbb{R}$ nó bằng $(x - \sqrt{2})(x + \sqrt{2})$.
2. Trên $\mathbb{R}$, $x^2 + 1$ bất khả quy, vì nó không có nghiệm thực. Trên $\mathbb{C}$ nó bằng $(x - i)(x + i)$.
3. Trên $\mathbb{F}_2$, $x^2 + 1 = (x + 1)^2$, vì $2x = 0$. Và $x^2 + x + 1$ bất khả quy trên $\mathbb{F}_2$: giá trị của nó tại $0$ và $1$ đều bằng $1$.
4. Trên $\mathbb{C}$, các đa thức bất khả quy là các đa thức bậc $1$, theo định lý cơ bản của đại số. Trên $\mathbb{R}$ chúng là các đa thức bậc $1$ và các đa thức bậc $2$ không có nghiệm thực (@exr:minp-irreducible).
:::

Các đa thức bất khả quy đóng vai trò của các số nguyên tố trong F1. Bước then chốt giống như với số nguyên.

::: lemma lem:minp-euclid (Bổ đề Euclid)
Cho $p$ bất khả quy. Nếu $p$ chia hết $ab$ thì $p$ chia hết $a$ hoặc $p$ chia hết $b$.
:::

::: proof
Các ước chuẩn hóa của $p$ là $1$ và $p$ chia cho hệ số cao nhất của nó. Nếu $p$ không chia hết $a$ thì $\gcd(p, a) = 1$, nên $sp + ta = 1$ với $s$ và $t$ nào đó. Nhân với $b$: $b = spb + tab$. Đa thức $p$ chia hết cả hai số hạng, nên nó chia hết $b$.
:::

::: lean lem:minp-euclid
:::

::: proposition prop:minp-unique-factorization (Sự phân tích duy nhất)
Mỗi đa thức chuẩn hóa $a$ trên $F$ có bậc ít nhất $1$ là một tích $a = p_1 p_2 \cdots p_k$ của các đa thức bất khả quy chuẩn hóa. Các nhân tử là duy nhất nếu không kể thứ tự.
:::

::: proof
Sự tồn tại, bằng quy nạp theo bậc. Nếu $a$ bất khả quy, lấy $k = 1$. Nếu không, $a = bc$ với $b$ và $c$ có bậc nhỏ hơn, và ta có thể lấy chúng chuẩn hóa. Phân tích $b$ và $c$, rồi ghép hai danh sách.

Sự duy nhất, bằng quy nạp theo $k$. Cho $p_1 \cdots p_k = p'_1 \cdots p'_l$. Theo @lem:minp-euclid, áp dụng nhiều lần, $p_1$ chia hết một $p'_j$ nào đó. Cả hai đều chuẩn hóa và bất khả quy, nên $p_1 = p'_j$. Giản ước nó, và áp dụng giả thiết quy nạp cho hai tích ngắn hơn.
:::

::: lean prop:minp-unique-factorization
:::

Ta gộp các nhân tử bằng nhau và viết $a = p_1^{e_1} \cdots p_k^{e_k}$ với các $p_i$ bất khả quy chuẩn hóa phân biệt. Khi đó các ước chuẩn hóa của $a$ là các tích $p_1^{d_1} \cdots p_k^{d_k}$ với $0 \leq d_i \leq e_i$, và $\gcd(a, b)$ lấy số mũ nhỏ hơn cho mỗi $p_i$. Khi một đa thức là tích của các nhân tử bậc $1$, ta nói nó [tách thành các nhân tử bậc nhất]{.idx} trên $F$. Mọi đa thức đều tách thành các nhân tử bậc nhất trên $\mathbb{C}$.

::: check chk:minp-polynomials
Tìm $\gcd(x^4 - 1, x^3 + x^2 + x + 1)$ trên $\mathbb{Q}$ bằng thuật toán Euclid. Đa thức $x^3 + x + 1$ có bất khả quy trên $\mathbb{F}_2$ không?
:::
