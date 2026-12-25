---
title: Nhóm chia được
source: content/A6-modules/07-injective-flat/03-injf-divisible.md
source_hash: "f8ac78fa"
translator: agent
reviewed_by: ""
---

## Các nhóm Prüfer

Hãy xem $\mathbb{Q}/\mathbb{Z}$ là tập các điểm hữu tỉ của đường tròn $\mathbb{R}/\mathbb{Z}$, sao cho $x \mapsto e^{2\pi i x}$ ánh xạ nó lên nhóm các căn của đơn vị trong $\mathbb{C}$. Phần tử $a/b + \mathbb{Z}$, với $a/b$ ở dạng tối giản, có cấp $b$. Ta viết $a/b$ thay cho $a/b + \mathbb{Z}$ khi không sợ nhầm lẫn. Các phần tử cấp $1$, $2$, $4$ và $8$ là $0$, $1/2$, $1/4$, $3/4$, $1/8$, $3/8$, $5/8$ và $7/8$. Phép nhân đôi đưa $3/8$ tới $3/4$, rồi tới $1/2$, rồi tới $0$ (@fig:injf-prufer).

::: definition def:injf-prufer-group (Nhóm Prüfer)
Cho $p$ là một số nguyên tố. **Nhóm Prüfer** $\mathbb{Z}(p^\infty)$ là nhóm con của $\mathbb{Q}/\mathbb{Z}$ gồm các phần tử có cấp là một lũy thừa của $p$:
$$ \mathbb{Z}(p^\infty) = \{ a/p^k + \mathbb{Z} : a \in \mathbb{Z},\ k \geq 0 \} . $$
Với $k \geq 0$, cho $H_k$ là nhóm con sinh bởi $1/p^k$.
:::

::: lean def:injf-prufer-group
:::

::: proposition prop:injf-prufer (Các nhóm Prüfer) {lean="none: thư viện này mới chỉ phát biểu rằng nhóm là chia được, chưa phát biểu danh sách các nhóm con"}
Cho $p$ là một số nguyên tố.

1. $\mathbb{Z}(p^\infty)$ chia được, nên nó là một $\mathbb{Z}$-môđun nội xạ.
2. $H_k \cong \mathbb{Z}/p^k$, và các nhóm con của $\mathbb{Z}(p^\infty)$ khác $\mathbb{Z}(p^\infty)$ chính là các $H_k$. Chúng tạo thành một xích $0 = H_0 \subset H_1 \subset H_2 \subset \cdots$.
3. $\mathbb{Q}/\mathbb{Z} = \bigoplus_p \mathbb{Z}(p^\infty)$, tổng lấy trên mọi số nguyên tố $p$.
:::

::: proof
1. Cho $x = a/p^k$ và $n = p^j m$ với $p \nmid m$. Vì $m$ nguyên tố cùng nhau với $p^{k+j}$, có $m'$ với $mm' \equiv 1 \pmod{p^{k+j}}$. Đặt $y = m'a/p^{k+j}$. Khi đó $ny = mm'a/p^k$, và $ny - x = (mm' - 1)a/p^k$ là một số nguyên, vì $p^{k+j}$ chia hết $mm' - 1$. Vậy $ny = x$ trong $\mathbb{Q}/\mathbb{Z}$, và @thm:injf-pid-divisible cho tính nội xạ.

2. Phần tử $1/p^k$ có cấp $p^k$, nên $H_k \cong \mathbb{Z}/p^k$. Cho $H$ là một nhóm con, và cho $a/p^k \in H$ với $p \nmid a$. Chọn $b$ với $ab \equiv 1 \pmod{p^k}$. Khi đó $b \cdot a/p^k = 1/p^k$ trong $\mathbb{Q}/\mathbb{Z}$, nên $H_k \subseteq H$. Mỗi phần tử khác không của $H$ có dạng này với một $k$ nào đó. Vậy $H$ là hợp của các $H_k$ mà nó chứa. Nếu các $k$ này có giá trị lớn nhất $K$, thì $H = H_K$. Nếu không, thì $H = \mathbb{Z}(p^\infty)$.

3. Cho $x = a/n$ với $n = p_1^{e_1} \cdots p_s^{e_s}$. Các số $n/p_i^{e_i}$ có ước chung lớn nhất bằng $1$, nên $\sum_i c_i n/p_i^{e_i} = 1$ với các số nguyên $c_i$ nào đó. Khi đó $a/n = \sum_i c_i a/p_i^{e_i}$, một tổng các phần tử của các nhóm $\mathbb{Z}(p_i^\infty)$. Vậy các nhóm này sinh ra $\mathbb{Q}/\mathbb{Z}$. Cho $x_1 + \dots + x_s = 0$ với $x_i \in \mathbb{Z}(p_i^\infty)$ có cấp $p_i^{f_i}$, với các số nguyên tố $p_i$ phân biệt. Nhân với $N = p_2^{f_2} \cdots p_s^{f_s}$. Ta được $N x_1 = 0$. Cấp của $x_1$ chia hết $N$ và $p_1^{f_1}$, nên nó bằng $1$, và $x_1 = 0$. Tương tự, mỗi $x_i = 0$, nên tổng là trực tiếp.
:::

::: figure fig:injf-prufer {fig=a6-injf-prufer width=0.75}
Nhóm Prüfer $\mathbb{Z}(2^\infty)$ trên đường tròn $\mathbb{R}/\mathbb{Z}$. Các điểm của $H_1$, $H_2$ và $H_3$, có cấp là ước của $2$, $4$ và $8$, được vẽ trên ba đường tròn, đường tròn ngoài cùng dành cho $H_3$. Phép nhân đôi ánh xạ $H_{k+1}$ lên $H_k$, hai điểm thành một. Các mũi tên đi theo $3/8 \mapsto 3/4 \mapsto 1/2 \mapsto 0$.
:::

Vậy $\mathbb{Z}(p^\infty)$ là hợp của xích các nhóm cyclic $\mathbb{Z}/p \subset \mathbb{Z}/p^2 \subset \cdots$ trong @fig:injf-prufer. Nó không hữu hạn sinh, vì một tập hữu hạn các phần tử nằm trong một $H_k$. Chứng minh của phần 1 là một thuật toán.

::: algorithm alg:injf-prufer (Phép chia trong một nhóm Prüfer) {lean="none: chứng minh cần các nhóm con của nhóm Prüfer, mà Lean chưa có"}
Đầu vào: một số nguyên tố $p$, một phần tử $x = a/p^k$ của $\mathbb{Z}(p^\infty)$, và $n \geq 1$. Đầu ra: mọi $y \in \mathbb{Z}(p^\infty)$ với $ny = x$.

1. viết $n = p^j m$ với $p \nmid m$
2. $m' \gets$ nghịch đảo của $m$ modulo $p^{k+j}$
3. $y_0 \gets m'a/p^{k+j}$
4. trả về $y_0 + i/p^j$ với $i = 0, 1, \dots, p^j - 1$, mỗi số được rút gọn modulo $1$
:::

Chứng minh của phần 1 chỉ ra rằng $ny_0 = x$. Các nghiệm khác sai khác $y_0$ một nghiệm của $ny = 0$ trong $\mathbb{Z}(p^\infty)$. Một phần tử cấp $p^l$ thỏa mãn $ny = 0$ đúng khi $p^l$ chia hết $n$, tức là khi $l \leq j$. Vậy các nghiệm này là $p^j$ phần tử của $H_j$. Với $4y = 1/2$ trong $\mathbb{Z}(2^\infty)$, ta có $j = 2$ và $m = 1$, và các nghiệm là $1/8$, $3/8$, $5/8$ và $7/8$ (@fig:injf-divisible). Với $6y = 1/4$, ta có $j = 1$, $m = 3$ và $m' = 3$, vì $9 \equiv 1 \pmod 8$. Các nghiệm là $3/8$ và $7/8$. Trong $\mathbb{Q}/\mathbb{Z}$, cùng phương trình đó có sáu nghiệm $(1 + 4t)/24$, $t = 0, \dots, 5$, và $3/8$ và $7/8$ là hai nghiệm trong số đó có cấp là một lũy thừa của $2$. Hàm `Divide` trong `examples/A6/injflat` làm theo thuật toán, và phép thử `TestDivide` kiểm tra các nghiệm này.

```go file=examples/A6/injflat/injflat.go region=divide
j, m := int64(0), n
for m%p == 0 {
    j, m = j+1, m/p
}
pk, pj := power(p, k), power(p, j)
mod := pk * pj
y0 := inverse(m, mod) * (a % mod) % mod
var ys []Frac
for i := int64(0); i < pj; i++ {
    ys = append(ys, NewFrac(y0+i*pk, mod))
}
```

::: figure fig:injf-divisible {fig=a6-injf-divisible width=0.6}
Phép chia cho $4$ trong $\mathbb{Q}/\mathbb{Z}$. Phương trình $4y = 1/2$ có bốn nghiệm $1/8$, $3/8$, $5/8$ và $7/8$, cách nhau một phần tư vòng. Phép nhân với $4$ quay mỗi nghiệm đi xa gấp bốn lần quanh đường tròn, và nghiệm nào cũng rơi vào $1/2$.
:::

Mỗi nhóm chia được là một tổng trực tiếp của các bản sao của $\mathbb{Q}$ và của các nhóm Prüfer, và số bản sao của mỗi loại được xác định bởi nhóm đó [@rotman1995, Chapter 10]. Ta không dùng kết quả này, và @exr:injf-baer1940 chứng minh nó.

## Mọi môđun đều nằm trong một môđun nội xạ

Nhóm $\mathbb{Z}/n$ nằm trong nhóm chia được $\mathbb{Q}/\mathbb{Z}$, qua $1 \mapsto 1/n$, và $\mathbb{Z}$ nằm trong $\mathbb{Q}$. Vậy mỗi nhóm abel hữu hạn sinh nằm trong một nhóm $\mathbb{Q}^r \oplus (\mathbb{Q}/\mathbb{Z})^s$, nhóm này chia được nên nội xạ. Các ánh xạ vào $\mathbb{Q}/\mathbb{Z}$ làm được điều này cho mọi môđun.

::: definition def:injf-character-module (Môđun đặc trưng)
Cho $R$ là một vành và $M$ là một $R$-môđun trái. **Môđun đặc trưng** của $M$ là nhóm abel
$$ M^+ = \operatorname{Hom}_{\mathbb{Z}}(M, \mathbb{Q}/\mathbb{Z}) , $$
là một $R$-môđun phải với $(\varphi r)(m) = \varphi(rm)$. Với một ánh xạ tuyến tính $u: M \to N$, ánh xạ $u^+: N^+ \to M^+$ là $\varphi \mapsto \varphi u$. Môđun đặc trưng của một $R$-môđun phải là một $R$-môđun trái theo cách tương tự.
:::

::: lean def:injf-character-module
:::

Với một nhóm abel hữu hạn $A$, ta có $A^+ \cong A$ (@exr:hadj-pontryagin), và $\mathbb{Z}^+ \cong \mathbb{Q}/\mathbb{Z}$ qua $\varphi \mapsto \varphi(1)$.

::: proposition prop:injf-character (Các đặc trưng tách các phần tử)
Cho $M$ là một $R$-môđun trái.

1. Với mỗi $m \in M$ khác không, có $\varphi \in M^+$ với $\varphi(m) \neq 0$.
2. Một ánh xạ tuyến tính $u: M \to N$ là đơn ánh khi và chỉ khi $u^+: N^+ \to M^+$ là toàn ánh.
:::

::: proof
1. Nhóm con $\mathbb{Z}m$ đẳng cấu với $\mathbb{Z}$ hoặc với $\mathbb{Z}/n$ với $n \geq 2$. Đặt $\varphi_0(km) = k/2$ trong trường hợp thứ nhất và $\varphi_0(km) = k/n$ trong trường hợp thứ hai. Đây là một đồng cấu xác định tốt $\mathbb{Z}m \to \mathbb{Q}/\mathbb{Z}$ với $\varphi_0(m) \neq 0$. Vì $\mathbb{Q}/\mathbb{Z}$ nội xạ, $\varphi_0$ mở rộng được thành $\varphi: M \to \mathbb{Q}/\mathbb{Z}$.

2. Nếu $u$ là đơn ánh, thì mỗi $\varphi: M \to \mathbb{Q}/\mathbb{Z}$ bằng $\psi u$ với một $\psi$ nào đó, vì $\mathbb{Q}/\mathbb{Z}$ nội xạ. Vậy $u^+$ là toàn ánh. Nếu $u(m) = 0$ với $m \neq 0$, lấy $\varphi$ như trong phần 1. Mỗi $\psi u$ bằng $0$ tại $m$, nên $\varphi$ không có dạng $\psi u$.
:::

::: lean prop:injf-character
:::

::: theorem thm:injf-enough-injectives (Có đủ môđun nội xạ)
Cho $R$ là một vành.

1. Với mỗi nhóm chia được $D$, nhóm $\operatorname{Hom}_{\mathbb{Z}}(R, D)$ là một $R$-môđun trái nội xạ, với $(rg)(s) = g(sr)$.
2. Mỗi $R$-môđun trái $M$ là một môđun con của một $R$-môđun trái nội xạ.
:::

::: proof
1. Cho $i: A \to B$ là đơn ánh và $f: A \to \operatorname{Hom}_{\mathbb{Z}}(R, D)$ tuyến tính. Ánh xạ $f_0(a) = f(a)(1)$ là một đồng cấu $A \to D$. Vì $D$ là một $\mathbb{Z}$-môđun nội xạ, $f_0 = g_0 i$ với một đồng cấu $g_0: B \to D$ nào đó. Đặt $g(b)(s) = g_0(sb)$. Khi đó $g(rb)(s) = g_0(srb) = g(b)(sr) = (r\,g(b))(s)$, nên $g$ tuyến tính. Với $a \in A$, $g(i(a))(s) = g_0(i(sa)) = f(sa)(1) = (s f(a))(1) = f(a)(s)$, nên $gi = f$.

2. Cho $D = \prod_{\varphi \in M^+} \mathbb{Q}/\mathbb{Z}$, một tích các bản sao của $\mathbb{Q}/\mathbb{Z}$, mỗi bản sao ứng với một đặc trưng của $M$. Nó chia được, vì ta có thể chia trong từng tọa độ. Đồng cấu $j: M \to D$, $j(m) = (\varphi(m))_\varphi$, là đơn ánh theo phần 1 của @prop:injf-character. Cho $J(m)$ là ánh xạ $s \mapsto j(sm)$ trong $\operatorname{Hom}_{\mathbb{Z}}(R, D)$. Khi đó $J(rm)(s) = j(srm) = (r J(m))(s)$, nên $J$ tuyến tính, và $J$ là đơn ánh vì $J(m)(1) = j(m)$. Theo phần 1, $J$ đặt $M$ vào bên trong một môđun nội xạ.
:::

::: lean thm:injf-enough-injectives
:::

Phần 1 là phép liên hợp của @thm:hadj-adjunction, với $R$ xem như một $(\mathbb{Z}, R)$-song môđun: các ánh xạ $A \to \operatorname{Hom}_{\mathbb{Z}}(R, D)$ tương ứng với các ánh xạ $R \otimes_R A \cong A \to D$, và chứng minh mở rộng các ánh xạ loại thứ hai. Với $D = \mathbb{Q}/\mathbb{Z}$, môđun $\operatorname{Hom}_{\mathbb{Z}}(R, D)$ là môđun đặc trưng của $R$ xem như một $R$-môđun phải. Với $R = \mathbb{Z}$, ta có $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}, D) \cong D$, và chứng minh đặt $M$ vào bên trong một tích các bản sao của $\mathbb{Q}/\mathbb{Z}$. Với $M = \mathbb{Z}/n$, một đặc trưng là đủ: ánh xạ $1 \mapsto 1/n$ là đơn ánh.

::: check chk:injf-divisible
1. Liệt kê các phần tử của $H_2$ trong $\mathbb{Z}(3^\infty)$, và giải $3y = 1/3$ trong $\mathbb{Z}(3^\infty)$.
2. Viết $1/12$ thành tổng của một phần tử của $\mathbb{Z}(2^\infty)$ và một phần tử của $\mathbb{Z}(3^\infty)$.
3. Tìm một đặc trưng $\varphi$ của $\mathbb{Z} \oplus \mathbb{Z}/6$ với $\varphi(0, 3) \neq 0$.
:::
