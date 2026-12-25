---
title: "Các đặc trưng của GL2 trên một trường hữu hạn"
source: content/A8-representations-of-finite-groups/06-mackey-theory/06-mck-gl2.md
source_hash: "86249b7c"
translator: agent
reviewed_by: ""
---

A4, Mục 10.8, đã đếm các lớp liên hợp của $\mathrm{GL}_2$ trên một trường hữu hạn. Mục này tìm tất cả các đặc trưng bất khả quy và bậc của chúng. Cảm sinh từ các ma trận tam giác cho phần lớn các đặc trưng đó, công thức Mackey quyết định đặc trưng nào bất khả quy, và một phép đếm với nhóm afin tìm ra phần còn lại.

Trong suốt mục này, $F$ là một trường hữu hạn có $q$ phần tử, và $G = \mathrm{GL}_2(F)$, có cấp $(q^2 - 1)(q^2 - q) = q(q - 1)^2(q + 1)$.

## Các lớp

Theo A4, @prop:canf-classes-gl2, $G$ có $q^2 - 1$ lớp, chia thành bốn họ. @fig:mck-gl2-classes vẽ chúng với $q = 5$.

| Họ | Đại diện | Số lớp | Số phần tử trong một lớp | Số đường thẳng bất động |
| --- | --- | --- | --- | --- |
| vô hướng | $aI$ | $q - 1$ | $1$ | $q + 1$ |
| một khối | $J(a) = \begin{pmatrix} a & 1 \\ 0 & a \end{pmatrix}$ | $q - 1$ | $q^2 - 1$ | $1$ |
| tách | $\operatorname{diag}(a, b)$, $a \ne b$ | $(q - 1)(q - 2)/2$ | $q(q + 1)$ | $2$ |
| eliptic | không có trị riêng trong $F$ | $q(q - 1)/2$ | $q(q - 1)$ | $0$ |

Cột cuối đếm các đường thẳng đi qua $0$ trong $F^2$ mà ma trận biến thành chính nó, tức là các đường thẳng riêng của nó. Một ma trận eliptic $g$ có đa thức đặc trưng $f$ bất khả quy bậc $2$. Vành $F[g]$ đẳng cấu với $F[x]/(f)$, là một trường có $q^2$ phần tử theo A4, @prop:rquo-irreducible-maximal và @thm:rquo-adjoin-root. Chứng minh trong A4 cho thấy tâm hóa tử của $g$ là $F[g]^{\times}$, có cấp $q^2 - 1$. Vậy một phần tử eliptic là một phần tử khác không của một trường $E$ có $q^2$ phần tử, tác động lên $E \cong F^2$ bằng phép nhân.

::: figure fig:mck-gl2-classes {fig=a8-mck-gl2-classes width=0.95}
$480$ phần tử của $\mathrm{GL}_2$ trên trường có $5$ phần tử, chia thành bốn dải, mỗi dải ứng với một họ. Độ rộng của một dải là số phần tử của nó: $4 \cdot 1 = 4$ phần tử vô hướng, $4 \cdot 24 = 96$ phần tử một khối, $6 \cdot 30 = 180$ phần tử tách và $10 \cdot 20 = 200$ phần tử eliptic. Các vạch bên trong một dải phân tách các lớp của nó.
:::

## Ma trận tam giác và đường thẳng

Gọi $B$ là nhóm con gồm các ma trận tam giác trên trong $G$, có cấp $q(q - 1)^2$. Gọi $T$ là nhóm các ma trận đường chéo, và $U$ là nhóm các ma trận $\begin{pmatrix} 1 & b \\ 0 & 1 \end{pmatrix}$. Ánh xạ $B \to T$ giữ lại đường chéo là một đồng cấu với hạt nhân $U$, nên $U$ chuẩn tắc trong $B$ và $B/U \cong T$.

Nhóm $G$ tác động lên $q + 1$ đường thẳng đi qua $0$ trong $F^2$, và tác động này bắc cầu. Nhóm con ổn định của đường thẳng $L_0 = \langle e_1 \rangle$ là $B$. Vậy các lớp kề trái $xB$ tương ứng với các đường thẳng $xL_0$, và $\operatorname{Ind}_B^G 1$ là đặc trưng hoán vị $\pi$ trên các đường thẳng (@prop:indr-induced-perm). Đặt $w = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$.

::: proposition prop:mck-bruhat (Hai lớp kép) {lean="none: phát biểu là một phép tính trong GL2 trên một trường hữu hạn, phần này dài và được để lại cho một lượt sau"}
$G = B \sqcup BwB$, và $B \cap wBw^{-1} = T$.
:::

::: proof
Theo Mục 6.1, các lớp kép $B \backslash G/B$ tương ứng với các quỹ đạo của $B$ trên các đường thẳng. Nhóm $B$ giữ cố định $L_0$. Các đường thẳng còn lại là $\langle (x, 1) \rangle$ với $x \in F$, và $\begin{pmatrix} 1 & b \\ 0 & 1 \end{pmatrix}$ biến $\langle (x, 1) \rangle$ thành $\langle (x + b, 1) \rangle$. Vậy $B$ bắc cầu trên $q$ đường thẳng này, và có hai quỹ đạo. Ma trận $w$ biến $L_0$ thành $\langle e_2 \rangle \ne L_0$, nên $B$ và $BwB$ là hai lớp kép. Cuối cùng, $wBw^{-1}$ là nhóm các ma trận tam giác dưới, và giao của nó với $B$ là $T$.
:::

@prop:mck-double-coset-size kiểm tra các cỡ: $|BwB| = |B|^2/|T| = q^2(q - 1)^2$, và $|B| + |BwB| = q(q - 1)^2(q + 1) = |G|$. @fig:mck-lines cho thấy hai quỹ đạo với $q = 5$.

::: figure fig:mck-lines {fig=a8-mck-lines width=0.8}
$6$ đường thẳng đi qua $0$ trong mặt phẳng trên $\mathbb{Z}/5$, vẽ thành các điểm trên một đường tròn: đường thẳng $L_0 = \langle (1, 0) \rangle$ ở trên cùng, và các đường thẳng $\langle (x, 1) \rangle$ với $x = 0, \dots, 4$. Nhóm $B$ giữ cố định $L_0$. Ma trận với $b = 1$ trong $U$ di chuyển năm đường thẳng còn lại theo một chu trình, như các mũi tên cho thấy. Vậy $B$ có hai quỹ đạo, và $G = B \sqcup BwB$.
:::

## Đặc trưng Steinberg

Tác động lên các đường thẳng là bắc cầu kép, vì $G$ biến một cặp vectơ độc lập tuyến tính bất kỳ thành một cặp bất kỳ khác. Theo @thm:indr-doubly-transitive, $\pi - 1$ bất khả quy, như Chương 5 đã tìm ra.

::: definition def:mck-steinberg (Đặc trưng Steinberg)
**Biểu diễn Steinberg** của $G$ là biểu diễn bất khả quy có đặc trưng $\mathrm{St} = \pi - 1$, trong đó $\pi = \operatorname{Ind}_B^G 1$ là đặc trưng hoán vị trên $q + 1$ đường thẳng.
:::

::: lean def:mck-steinberg
:::

::: proposition prop:mck-steinberg (Các giá trị của đặc trưng Steinberg) {lean="none: phát biểu là một phép tính trong GL2 trên một trường hữu hạn, phần này dài và được để lại cho một lượt sau"}
Đặc trưng $\mathrm{St}$ bất khả quy, có bậc $q$. Các giá trị của nó tại các lớp vô hướng, một khối, tách và eliptic là $q$, $0$, $1$ và $-1$.
:::

::: proof
Nó bất khả quy theo nhận xét ở trên. Giá trị $\pi(g)$ là số đường thẳng mà $g$ giữ cố định, lấy từ cột cuối của bảng. Trừ đi $1$.
:::

## Chuỗi chính

Cho $\alpha$ và $\beta$ là các đặc trưng tuyến tính của $F^{\times}$. Khi đó
$$ (\alpha \otimes \beta)\begin{pmatrix} a & b \\ 0 & d \end{pmatrix} = \alpha(a)\beta(d) $$
là một đặc trưng tuyến tính của $B$, vì đường chéo của một tích các ma trận tam giác là tích các đường chéo. Nó bằng $1$ trên $U$.

::: definition def:mck-principal-series (Chuỗi chính)
**Biểu diễn chuỗi chính** $W(\alpha, \beta)$ là $\operatorname{Ind}_B^G(\alpha \otimes \beta)$, có bậc $[G : B] = q + 1$. Ta cũng viết $W(\alpha, \beta)$ cho đặc trưng của nó.
:::

::: lean def:mck-principal-series
:::

::: theorem thm:mck-principal-series (Chuỗi chính) {lean="none: phát biểu là một phép tính trong GL2 trên một trường hữu hạn, phần này dài và được để lại cho một lượt sau"}
Cho $\alpha, \beta, \alpha', \beta'$ là các đặc trưng tuyến tính của $F^{\times}$.

1. $\langle W(\alpha, \beta), W(\alpha', \beta') \rangle = [\alpha = \alpha', \beta = \beta'] + [\alpha = \beta', \beta = \alpha']$, trong đó $[\,\cdot\,]$ bằng $1$ khi điều kiện đúng và bằng $0$ trong trường hợp ngược lại.
2. Nếu $\alpha \ne \beta$, thì $W(\alpha, \beta)$ bất khả quy, và $W(\alpha, \beta) = W(\beta, \alpha)$. Các tập $\{\alpha, \beta\}$ khác nhau cho các đặc trưng khác nhau.
3. $W(\alpha, \alpha) = \alpha(\det) + \alpha(\det)\,\mathrm{St}$, và cả hai số hạng đều bất khả quy.
4. Tại $g \in G$, $W(\alpha, \beta)(g) = \sum_L \alpha(\lambda_L)\beta(\det g/\lambda_L)$, lấy tổng trên các đường thẳng $L$ mà $g$ giữ cố định, trong đó $\lambda_L$ là trị riêng của $g$ trên $L$.
:::

::: proof
Với phần 1, dùng @cor:mck-intertwining với $H = K = B$ và các đại diện $1, w$. Số hạng ứng với $1$ là $\langle \alpha \otimes \beta, \alpha' \otimes \beta' \rangle_B$. Các đặc trưng tuyến tính phân biệt thì trực giao, và $\alpha \otimes \beta = \alpha' \otimes \beta'$ đúng khi $\alpha = \alpha'$ và $\beta = \beta'$, nhờ các giá trị tại $\operatorname{diag}(a, 1)$ và $\operatorname{diag}(1, d)$. Với $w$, nhóm $K_w$ là $T$, và $w^{-1}\operatorname{diag}(a, d)w = \operatorname{diag}(d, a)$. Vậy ${}^w(\alpha \otimes \beta)$ là $\beta \otimes \alpha$ trên $T$, và số hạng ứng với $w$ là $\langle \beta \otimes \alpha, \alpha' \otimes \beta' \rangle_T$, bằng $1$ đúng khi $\beta = \alpha'$ và $\alpha = \beta'$.

Phần 2 suy ra từ phần 1 cùng với @thm:chor-irreducibility. Hai đặc trưng bất khả quy có tích trong bằng $1$ thì bằng nhau.

Với phần 3, thu hẹp của $\det$ về $B$ là $ad$, nên $\alpha \otimes \alpha = \operatorname{Res}_B(\alpha \circ \det)$. Theo @prop:indr-push-pull, $W(\alpha, \alpha) = \alpha(\det) \cdot \operatorname{Ind}_B^G 1 = \alpha(\det)(1 + \mathrm{St})$. Nhân với $\alpha(\det)$, có giá trị tuyệt đối $1$, giữ nguyên chuẩn, nên $\alpha(\det)\mathrm{St}$ bất khả quy.

Với phần 4, lớp kề $xB$ tương ứng với đường thẳng $L = xL_0$, và $x^{-1}gx \in B$ đúng khi $g$ giữ cố định $L$. Khi đó ma trận $x^{-1}gx$ là tam giác, với đường chéo gồm $\lambda_L$ và $\det g/\lambda_L$. Áp dụng $(\ast)$ của Mục 6.2.
:::

Danh sách đến lúc này có $q - 1$ đặc trưng $\alpha(\det)$ bậc $1$, $q - 1$ đặc trưng $\alpha(\det)\mathrm{St}$ bậc $q$, và $(q - 1)(q - 2)/2$ đặc trưng $W(\alpha, \beta)$ bậc $q + 1$. Chúng đôi một phân biệt. Ánh xạ $\det$ là toàn ánh lên $F^{\times}$, nên các $\alpha(\det)$ khác nhau, và theo phần 1 các đặc trưng $W$ ứng với các tập $\{\alpha, \beta\}$ khác nhau không có thành phần chung. Tổng cộng có $(q - 1)(q + 2)/2$ đặc trưng. Có $q^2 - 1$ lớp, nên vẫn còn thiếu $q(q - 1)/2$ đặc trưng bất khả quy.

## Các đặc trưng cusp

::: definition def:mck-cuspidal (Biểu diễn cusp)
Một biểu diễn bất khả quy $V$ của $G$ là một **biểu diễn cusp** khi không có vectơ khác không nào của $V$ được $U$ giữ cố định.
:::

::: lean def:mck-cuspidal
:::

::: theorem thm:mck-gl2-degrees (Các đặc trưng bất khả quy của GL2) {lean="none: phát biểu là một phép tính trong GL2 trên một trường hữu hạn, phần này dài và được để lại cho một lượt sau"}
Nhóm $G$ có $q^2 - 1$ đặc trưng bất khả quy sau:

1. $q - 1$ đặc trưng $\alpha(\det)$, có bậc $1$;
2. $q - 1$ đặc trưng $\alpha(\det)\mathrm{St}$, có bậc $q$;
3. $(q - 1)(q - 2)/2$ đặc trưng $W(\alpha, \beta)$ với $\alpha \ne \beta$, có bậc $q + 1$;
4. $q(q - 1)/2$ đặc trưng cusp, mỗi đặc trưng có bậc $q - 1$.
:::

::: proof
Trước hết, một $V$ bất khả quy là cusp đúng khi đặc trưng của nó không nằm trong danh sách 1 đến 3. Không gian $V^U$ gồm các vectơ được $U$ giữ cố định được $B$ biến thành chính nó, vì $U$ chuẩn tắc trong $B$. Nếu $V^U \ne 0$, thì $B$ tác động lên nó thông qua nhóm abel $B/U \cong T$, nên có một đường thẳng trong $V^U$ bất biến dưới $B$. Nhóm $B$ tác động lên đường thẳng đó bởi một đặc trưng $\alpha \otimes \beta$, nên theo luật thuận nghịch $V$ là một thành phần của $W(\alpha, \beta)$, và nó nằm trong danh sách. Ngược lại, nếu $V$ là một thành phần của $W(\alpha, \beta)$, thì $\operatorname{Res}_B V$ chứa $\alpha \otimes \beta$ theo luật thuận nghịch, và đặc trưng này bằng $1$ trên $U$. Vậy $V^U \ne 0$.

Vậy $q(q - 1)/2$ đặc trưng còn thiếu chính là các đặc trưng cusp. Gọi $P$ là nhóm các ma trận $\begin{pmatrix} a & b \\ 0 & 1 \end{pmatrix}$. Nó biến tập các vectơ $(x, 1)$ thành chính nó bởi $x \mapsto ax + b$, nên $P \cong \operatorname{Aff}(F)$, với $U$ là các phép tịnh tiến. Gọi $\chi$ là một đặc trưng cusp. Theo @prop:mck-affine-group, các đặc trưng bất khả quy của $P$ là $q - 1$ đặc trưng tuyến tính bằng $1$ trên $U$ và $\psi_{q-1}$. Nếu một trong $q - 1$ đặc trưng tuyến tính này là một thành phần của $\operatorname{Res}_P\chi$, nó sẽ cho một vectơ khác không được $U$ giữ cố định. Vậy $\operatorname{Res}_P\chi = m\,\psi_{q-1}$ với $m \ge 1$, và $\chi(1) \ge q - 1$.

Bây giờ ta đếm. Theo @cor:chor-sum-squares, các bậc cusp thỏa mãn
$$ \sum_{\chi \text{ cuspidal}}\chi(1)^2 = |G| - (q - 1)(1 + q^2) - \frac{(q - 1)(q - 2)}{2}(q + 1)^2 = \frac{q(q - 1)}{2}(q - 1)^2. $$
Có $q(q - 1)/2$ số hạng, mỗi số hạng ít nhất bằng $(q - 1)^2$. Vậy mỗi số hạng bằng đúng $(q - 1)^2$.
:::

Với $q = 3$ bốn họ có $2 + 2 + 1 + 3 = 8$ đặc trưng, với các bậc $1, 1, 3, 3, 4, 2, 2, 2$, như trong Chương 4. Với $q = 5$ chúng có $4 + 4 + 6 + 10 = 24$ đặc trưng, và với $q = 7$, $6 + 6 + 15 + 21 = 48$. @fig:mck-gl2-degrees cho thấy các bình phương của các bậc lấp đầy $|G|$ như thế nào. Với $q = 7$, $6 + 294 + 960 + 756 = 2016$. Với $q = 2$ định lý vẫn đúng, với $G \cong S_3$. Đặc trưng cusp duy nhất của nó có bậc $1$: đó là đặc trưng dấu, không có dạng $\alpha(\det)$.

::: figure fig:mck-gl2-degrees {fig=a8-mck-gl2-degrees width=0.95}
Tổng các bình phương của các bậc của $\mathrm{GL}_2$ trên các trường có $3$, $5$ và $7$ phần tử, vẽ thành các thanh có độ dài $|G| = 48$, $480$ và $2016$, mỗi thanh được co giãn về cùng một độ rộng. Bốn phần là các đặc trưng tuyến tính, các đặc trưng Steinberg xoắn, chuỗi chính và các đặc trưng cusp. Với $q = 7$ các phần là $6$, $294$, $960$ và $756$.
:::

## Tính các bậc

Gói `examples/A8/mackey` dựng $G$ với $q$ nguyên tố, dưới dạng các hoán vị của $q^2 - 1$ vectơ khác không, và đi theo chứng minh.

::: algorithm alg:mck-gl2 (Các bậc của GL2 trên một trường nguyên tố)
Đầu vào: một số nguyên tố $q \ge 3$. Đầu ra: các đặc trưng của chuỗi chính, cùng số lượng và bậc của các đặc trưng cusp.

1. Dựng $G$ và $B$, cùng các lớp của chúng.
2. Với mỗi cặp chỉ số $i \le j$ của các đặc trưng tuyến tính của $F^{\times}$, cảm sinh $\alpha_i \otimes \alpha_j$ từ $B$ lên $G$. Với $i < j$ giữ lại $W(\alpha_i, \alpha_j)$. Với $i = j$ giữ lại $\alpha_i(\det)$ và $W(\alpha_i, \alpha_i) - \alpha_i(\det)$.
3. Kiểm tra rằng các đặc trưng được giữ lại là trực chuẩn.
4. Lấy $|G|$ trừ đi các bình phương của các bậc của chúng. Số đặc trưng cusp bằng số lớp trừ đi số đặc trưng được giữ lại. Tìm bậc $d$ sao cho $d^2$ nhân với số này bằng phần còn lại.
:::

```go file=examples/A8/mackey/mackey.go region=gl2
var irr [][]characters.Cyc
for i := range m {
    for j := i; j < m; j++ {
        ab := characters.FromPerm(clB, m, func(b groups.Perm) characters.Cyc {
            e := Entries(p, b)
            return lin(i, e[0][0]).Mul(lin(j, e[1][1]))
        })
        w := induce.Induce(cl, clB, in, ab)
        if i < j {
            irr = append(irr, w)
            continue
        }
        det := characters.FromPerm(cl, m, func(g groups.Perm) characters.Cyc { return lin(i, Det(p, g)) })
        st := make([]characters.Cyc, len(w))
        for c := range w {
            st[c] = w[c].Sub(det[c])
        }
        irr = append(irr, det, st)
    }
}
rest := int64(len(cl.G.Elems))
for _, chi := range irr {
    d, _ := chi[0].Rational()
    rest -= d.Num().Int64() * d.Num().Int64()
}
cusp := len(cl.Rep) - len(irr)
deg := int64(0)
for deg*deg*int64(cusp) < rest {
    deg++
}
```

Ở đây `lin(i, a)` là $\alpha_i(a) = \zeta^{i\ell}$ với $a = r^{\ell}$, trong đó $r$ là phần tử sinh nhỏ nhất của $F^{\times}$ và $\zeta = e^{2\pi i/(q - 1)}$. Hàm `Entries` đọc lại ma trận từ hoán vị. Phép kiểm tra ở bước 3 chạy sau đoạn mã trên, trong hàm `Principal`. Các phép kiểm thử xác nhận các bậc $1, 1, 2, 2, 2, 3, 3, 4$ với $q = 3$, $24$ bậc với $q = 5$ (bốn bậc $1$, mười bậc $4$, bốn bậc $5$, sáu bậc $6$), và $48$ bậc với $q = 7$.

::: check chk:mck-gl2
1. Tìm $|B|$, $|T|$ và $|U|$ với $q = 4$, và kiểm tra rằng $|B| = |T|\,|U|$.
2. Tính $W(\alpha, \beta)$ tại $\operatorname{diag}(a, b)$ với $a \ne b$ từ phần 4 của @thm:mck-principal-series.
3. Nhóm $\mathrm{GL}_2$ trên trường có $4$ phần tử có bao nhiêu đặc trưng cusp, và chúng có bậc bao nhiêu?
:::
