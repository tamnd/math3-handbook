---
title: "Công thức Hurwitz khi có phân nhánh hoang dã"
source: content/G14-cohomology-of-schemes/06-riemann-roch-curves/06-rrcv-hurwitz.md
source_hash: "f7a58160"
translator: agent
reviewed_by: ""
---

Trong mục này $k$ là một trường hoàn chỉnh, và mọi đường cong đều trơn và liên thông hình học trên $k$. Gọi $p$ là đặc số của $k$; số này có thể bằng $0$.

## Công thức

Cho $f : C \to D$ là một cấu xạ hữu hạn bậc $n$. Cấu xạ này là *tách được* nếu mở rộng $K(C)/K(D)$ là tách được. G7 so sánh các giống của $C$ và $D$ trong đặc số $0$ (@thm:cdiv-hurwitz).

::: theorem thm:rrcv-hurwitz (Công thức Hurwitz) {lean="none: Mathlib không có giống của một đường cong"}
Cho $k$ là một trường hoàn chỉnh, cho $C$ và $D$ là các đường cong trơn liên thông hình học trên $k$ có giống $g_C$ và $g_D$, và cho $f : C \to D$ là một cấu xạ hữu hạn và tách được, có bậc $n$.

1. Dãy
$$ 0 \to f^\ast\Omega_D \to \Omega_C \to \Omega_{C/D} \to 0 $$ {#eq:rrcv-hurwitz-sequence}
   là khớp, và $\Omega_{C/D}$ có giá hữu hạn.
2. Gọi $d_P$ là độ dài của $(\Omega_{C/D})_P$ trên $\mathcal{O}_{C, P}$, và đặt $R = \sum_P d_PP$. Khi đó $\Omega_C \cong f^\ast\Omega_D \otimes \mathcal{O}_C(R)$ và
$$ 2g_C - 2 = n(2g_D - 2) + \sum_{P \in C} d_P\deg P . $$ {#eq:rrcv-hurwitz}
:::

::: proof

1. Dãy này khớp bên phải với mọi cấu xạ (@thm:smo-sequences). Tại điểm tổng quát của $C$, ánh xạ đầu tiên là $K(C) \otimes_{K(D)} \Omega_{K(D)/k} \to \Omega_{K(C)/k}$. Ánh xạ này là một đẳng cấu, vì $K(C)/K(D)$ là hữu hạn và tách được (@prop:smo-fields). Vậy hạt nhân bằng $0$ tại điểm tổng quát. Hạt nhân là một bó con của một bó khả nghịch trên một lược đồ nguyên, nên nó bằng $0$. Đối hạt nhân bằng $0$ tại điểm tổng quát, nên nó có giá hữu hạn.
2. Ánh xạ đầu tiên là một lát cắt chính quy của bó khả nghịch $\Omega_C \otimes (f^\ast\Omega_D)^\vee$. Ước các không điểm của lát cắt này là $R$. Bây giờ hãy lấy bậc và dùng @eq:rrcv-divisor-form, @thm:rrcv-degree và @prop:rrcv-pullback.
:::

Ước $R$ là **ước phân nhánh của ánh xạ tách được**. Số $d_P$ là *số mũ của iđêan sai phân* tại $P$. T2 xét sự phân nhánh trong các trường số, ở đó các iđêan nguyên tố đóng vai trò của các điểm. Từ @eq:rrcv-hurwitz suy ra $g_C \geq g_D$.

*Điều kiện tách được là cần thiết.* Cho $p > 0$. Ánh xạ Frobenius $\mathbb{P}^1 \to \mathbb{P}^1$, $t \mapsto t^p$, có bậc $p$. Ở đây $d(t^p) = 0$, nên ánh xạ đầu tiên trong @eq:rrcv-hurwitz-sequence bằng $0$, và $\Omega_{C/D} = \Omega_C$ không có độ dài hữu hạn (@exr:rrcv-frobenius).

## Số mũ

::: proposition prop:rrcv-different (Số mũ của iđêan sai phân) {lean="none: được để lại cho một lượt sau"}
Trong tình huống của @thm:rrcv-hurwitz, cho $P$ là một điểm của $C$ với chỉ số phân nhánh $e$ trên $Q = f(P)$. Cho $\pi$ và $t$ lần lượt sinh ra các iđêan tối đại của $\mathcal{O}_{C, P}$ và $\mathcal{O}_{D, Q}$. Khi đó $dt = h\,d\pi$ trong $\Omega_{C, P}$, và $d_P$ là cấp của $h$ tại $P$. Hơn nữa

- ta có $d_P = e - 1$ nếu $e \neq 0$ trong $k$;
- ta có $d_P \geq e$ nếu $p$ chia hết $e$.

Vậy $d_P = 0$ khi và chỉ khi $e = 1$.
:::

::: proof
Trường thặng dư $\kappa(P)$ là tách được trên trường hoàn chỉnh $k$, nên $\Omega_{\kappa(P)/k} = 0$. Theo dãy thứ hai trong @thm:smo-sequences, lớp của $d\pi$ sinh ra $\Omega_{C} \otimes \kappa(P)$. Theo @thm:jrad-nakayama, $d\pi$ là một cơ sở của $\Omega_{C, P}$. Cũng vậy, $dt$ là một cơ sở của $\Omega_{D, Q}$. Vậy $(\Omega_{C/D})_P \cong \mathcal{O}_{C, P}/(h)$. Viết $t = u\pi^e$ với một phần tử khả nghịch $u$, và $du = u'd\pi$. Khi đó
$$ dt = (eu\pi^{e-1} + u'\pi^e)\,d\pi . $$ {#eq:rrcv-dt}
Nếu $e \neq 0$ trong $k$ thì số hạng thứ nhất có cấp $e - 1$ và số hạng thứ hai có cấp lớn hơn. Nếu $p$ chia hết $e$ thì số hạng thứ nhất bằng $0$.
:::

Ta nói rằng $f$ có **phân nhánh hoang dã** tại $P$ nếu $p > 0$ và $p$ chia hết $e_P$. Nếu $e_P > 1$ và $e_P$ nguyên tố cùng nhau với $p$ thì sự phân nhánh là *hiền*. Trong trường hợp hoang dã, chỉ số phân nhánh không xác định được $d_P$ (@fig:rrcv-wild).

::: figure fig:rrcv-wild {fig=g14-rrcv-wild width=0.95}
Hai ánh xạ bậc $3$ ở gần một điểm có $e = 3$. Bên trái, $3 \neq 0$ trong $k$, và độ dài của $\Omega_{C/D}$ là $2$. Bên phải, $p = 3$, và độ dài là $2(m + 1)$, trong đó $m$ nguyên tố cùng nhau với $3$. Hình vẽ ứng với $m = 1$.
:::

::: example ex:rrcv-artin-schreier (Các đường cong Artin-Schreier)
Cho $p > 0$, và cho $m \geq 1$ nguyên tố cùng nhau với $p$. Gọi $X$ là đường cong afin
$$ y^p - y = x^m . $$ {#eq:rrcv-artin-schreier}
Đạo hàm của $y^p - y - x^m$ theo $y$ là $-1$. Vậy $x : X \to \mathbb{A}^1$ là hữu hạn và étale, có bậc $p$, và $X$ là trơn.

*Một điểm ở vô cực.* Gọi $X'$ là một thành phần của $X$, và gọi $C$ là chuẩn hóa của $\mathbb{P}^1$ trong $K(X')$. Đây là một đường cong chính quy chứa $X'$. Cho $P$ là một điểm của $C$ nằm trên $\infty$, với chỉ số phân nhánh $e$. Khi đó $\operatorname{ord}_P(x) = -e$. Vậy $y$ có một cực điểm tại $P$, và
$$ p\operatorname{ord}_P(y) = \operatorname{ord}_P(y^p - y) = m\operatorname{ord}_P(x) = -me . $$
Vì $m$ nguyên tố cùng nhau với $p$, số $p$ chia hết $e$. Nhưng $e\deg P \leq [K(X') : k(x)] \leq p$ theo @eq:rrcv-fibre. Vậy $e = p$ và $\deg P = 1$, không có điểm nào khác nằm trên $\infty$, và $X' = X$. Điều tương tự cũng đúng trên bao đóng đại số của $k$. Vậy $X$ là liên thông hình học. Đường cong $C = X \cup \{P\}$ là một **đường cong Artin-Schreier**, và
$$ \operatorname{ord}_P(x) = -p , \qquad \operatorname{ord}_P(y) = -m . $$ {#eq:rrcv-as-orders}

*Giống.* Vì $x$ là étale trên $X$, dạng $dx$ không có không điểm và không có cực điểm trên $X$. Vậy $\operatorname{ord}_P(dx) = 2g - 2$. Phương trình cho ta $-dy = mx^{m-1}dx$. Vì $m \neq 0$ trong $k$, dạng $dy$ có cấp $-m - 1$ tại $P$, như trong @eq:rrcv-dt. Do đó $-m - 1 = -p(m - 1) + 2g - 2$, và
$$ g = \frac{(p - 1)(m - 1)}{2} . $$ {#eq:rrcv-as-genus}

*Iđêan sai phân.* Tại $\infty$, hàm $1/x$ là một tọa độ của $\mathbb{P}^1$, và $d(1/x) = -x^{-2}dx$ có cấp $2p + 2g - 2$ tại $P$. Vậy
$$ d_P = (p - 1)(m + 1) . $$ {#eq:rrcv-as-different}
Công thức Hurwitz cho cùng kết quả: $2g - 2 = -2p + (p - 1)(m + 1)$.

| $(p, m)$ | $(2, 3)$ | $(2, 5)$ | $(3, 2)$ | $(3, 4)$ | $(5, 2)$ |
| --- | --- | --- | --- | --- | --- |
| giống $g$ | 1 | 2 | 1 | 3 | 2 |
| $e_P - 1$ | 1 | 1 | 2 | 2 | 4 |
| $d_P = \deg R$ | 4 | 6 | 6 | 10 | 12 |
:::

*Đếm điểm.* Trên $\mathbb{F}_9$, xét phương trình $y^3 + y = x^4$. Đặt $y = cz$ với $c^2 = -1$ và $x = bw$ với $b^4 = -c$ trong một trường lớn hơn. Phương trình trở thành $z^3 - z = w^4$. Vậy trên bao đóng đại số, đường cong này là đường cong ứng với $(p, m) = (3, 4)$, và giống của nó là $3$. Với $x, y \in \mathbb{F}_9$, giá trị $x^4$ là chuẩn của $x$ xuống $\mathbb{F}_3$, còn $y^3 + y$ là vết của $y$, và vết nhận mỗi giá trị $3$ lần. Vậy có $9 \cdot 3$ điểm, và cùng với $P$ ta có $28$ điểm. Đường thẳng xạ ảnh có $10$ điểm. Chương trình đếm các điểm đó.

```go file=examples/G14/curves/curves.go region=artinschreier
// ArtinSchreier returns the genus of the curve y^p - y = x^m and the exponent d of the different of x at the point P
// over infinity. At P the functions x and y have poles of the orders p and m. The genus is the number of gaps, and d
// is the order of d(1/x) at P.
func ArtinSchreier(p, m int) (genus, d int) {
    genus = len(gaps(p, m, p*m))
    return genus, (2*genus - 2) + 2*p
}

// Points counts the points of the curve y^p + cy = x^m over the field f, with the one point at infinity.
func (f *Field) Points(c, m int) int {
    count := 1
    for x := range f.Order {
        for y := range f.Order {
            if f.Add(f.Power(y, f.P), f.Mul(c, y)) == f.Power(x, m) {
                count++
            }
        }
    }
    return count
}
```

## Đường thẳng

::: corollary cor:rrcv-line (Đường thẳng xạ ảnh không có phủ) {lean="none: được để lại cho một lượt sau"}
Cho $k$ là đóng đại số, $C$ là một lược đồ liên thông và $f : C \to \mathbb{P}^1_k$ là một cấu xạ hữu hạn và étale. Khi đó $f$ là một đẳng cấu.
:::

::: proof
Lược đồ $C$ là trơn và liên thông, nên nó là một đường cong trơn nguyên. Một ánh xạ étale là tách được, và $\Omega_{C/\mathbb{P}^1} = 0$. Vậy $2g_C - 2 = -2n$. Vì $g_C \geq 0$, ta được $n = 1$.
:::

Trên một trường đóng đại số có đặc số $0$, đường thẳng afin cũng không có phủ étale hữu hạn liên thông nào có bậc $n > 1$. Thật vậy, một phủ như thế mở rộng được thành một đường cong $C$ trên $\mathbb{P}^1$, và mọi $d_P$ ở trên $\infty$ đều bằng $e_P - 1$. Tổng của chúng nhiều nhất là $n - 1$, và $-2 \leq -2n + n - 1$ cho ta $n \leq 1$. Trong đặc số $p$, khẳng định này sai. Các đường cong $X$ trong @ex:rrcv-artin-schreier là các phủ étale liên thông bậc $p$ của $\mathbb{A}^1$, và giống của chúng không bị chặn.

::: corollary cor:rrcv-luroth (Ảnh của đường thẳng xạ ảnh) {lean="none: được để lại cho một lượt sau"}
Cho $k$ là một trường hoàn chỉnh, $D$ là một đường cong trơn liên thông hình học trên $k$, và $f : \mathbb{P}^1_k \to D$ là một cấu xạ không hằng. Khi đó $D \cong \mathbb{P}^1_k$.
:::

::: proof
Theo @lem:rrcv-finite, $f$ là hữu hạn, nên $K(D) \subseteq k(t)$ là một mở rộng hữu hạn. Gọi $M$ là trường con gồm mọi phần tử tách được trên $K(D)$. Khi đó $k(t)/M$ là thuần túy không tách được, có bậc $q$ nào đó là một lũy thừa của $p$ (hoặc $q = 1$). Lũy thừa bậc $q$ của mỗi phần tử của $k(t)$ thuộc $M$. Vậy $k(t^q) \subseteq M$. Cả $M$ lẫn $k(t^q)$ đều có chỉ số $q$ trong $k(t)$, nên $M = k(t^q)$.

Vậy $f$ là hợp thành của ánh xạ $t \mapsto t^q$ và một cấu xạ hữu hạn tách được $\mathbb{P}^1_k \to D$ có bậc $n$ nào đó. Theo @eq:rrcv-hurwitz, $-2 \geq n(2g_D - 2)$, nên $g_D = 0$. Ảnh của một điểm hữu tỉ là một điểm hữu tỉ của $D$. Bây giờ hãy dùng @prop:rrcv-genus-zero.
:::

::: check chk:rrcv-hurwitz

1. Cho $k$ có đặc số khác $2$, và cho $f : C \to \mathbb{P}^1$ là tách được, có bậc $2$, trong đó $C$ có giống $g$ và $k$ là đóng đại số. Ánh xạ $f$ có bao nhiêu điểm rẽ nhánh?
2. Trả lời cùng câu hỏi đó trong đặc số $2$ cho đường cong $y^2 - y = x^5$ và ánh xạ $x$.
3. Cho $f : C \to D$ là tách được với $g_C = g_D = 2$. Tìm $\deg f$.
:::
