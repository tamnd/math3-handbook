---
title: "Bậc nhúng và tấn công MOV"
source: content/C9-cryptography/07-elliptic-curves/05-eccp-mov.md
source_hash: "ec0bada0"
translator: agent
reviewed_by: ""
---

Tấn công trên các đường cong dị thường đã chuyển bài toán lôgarit rời rạc vào nhóm cộng của $\mathbb{F}_p$. Cặp ghép Weil của T4 chuyển bài toán này vào một nhóm nhân, nhóm các căn của đơn vị trong một trường mở rộng. Ở đó phương pháp tính chỉ số áp dụng được (@sec:dlgc-index-calculus), và phương pháp này chạy trong thời gian dưới mũ. Trường mở rộng có thể rất lớn, và khi đó phép chuyển không đem lại gì. Bậc của trường mở rộng, tức là bậc nhúng, quyết định điều này. Mục này định nghĩa bậc nhúng, chứng minh phép chuyển, và tính bậc nhúng cho các đường cong mẫu. T4 mô tả tấn công này trong một đoạn văn (@sec:eccr-attacks); ở đây ta chứng minh rằng tấn công này đúng.

## Bậc nhúng

::: definition def:eccp-embedding-degree (Bậc nhúng)
Cho $E$ là một đường cong eliptic trên $\mathbb{F}_p$ và cho $n \ne p$ là một số nguyên tố chia hết $\#E(\mathbb{F}_p)$. **Bậc nhúng** của $E$ đối với $n$ là số nguyên $k \ge 1$ nhỏ nhất với $n \mid p^k - 1$, tức là cấp của $p$ trong $(\mathbb{Z}/n)^\times$.
:::

Bậc nhúng chia hết $n - 1$, và với phần lớn các đường cong, bậc nhúng có cỡ bằng cỡ của $n$. Với đường cong nguyên tố $y^2 = x^3 - 3x + 41$ và $n = 1021$, bậc nhúng là 340, nên phép chuyển rơi vào $\mathbb{F}_{1019^{340}}$, một trường 3398 bit cho một nhóm 10 bit. @fig:eccp-degrees cho thấy mọi cấp nguyên tố mà một đường cong trên $\mathbb{F}_{1019}$ có thể có. Một chương trình đã đếm số điểm của tất cả 1037342 đường cong $y^2 = x^3 + ax + b$ trên $\mathbb{F}_{1019}$, và mỗi số nguyên tố này đều xuất hiện. Bậc nhỏ nhất là 12, ứng với $n = 1033$, cấp của đường cong $y^2 = x^3 + x + 20$.

::: figure fig:eccp-degrees {fig=c9-eccp-degrees width=0.9}
Bậc nhúng $k$ của mỗi số nguyên tố $n \ne 1019$ trong khoảng Hasse $957 \le n \le 1083$ của $p = 1019$, trên thang lôgarit. Sáu trong 17 số nguyên tố có bậc lớn nhất có thể, $n - 1$. Đường cong nguyên tố, với $n = 1021$, có $k = 340$. Chỉ có $n = 1033$ và $n = 1051$ có bậc dưới 100, cụ thể là 12 và 35.
:::

Các đường cong siêu kỳ dị thì khác. Theo @def:ecff-supersingular, vết của một đường cong siêu kỳ dị trên $\mathbb{F}_p$ là một bội của $p$.

::: proposition prop:eccp-supersingular-degree (Bậc nhúng của một đường cong siêu kỳ dị)
Cho $p \ge 5$ và cho $E$ là một đường cong eliptic siêu kỳ dị trên $\mathbb{F}_p$. Khi đó $\#E(\mathbb{F}_p) = p + 1$, và mọi số nguyên tố $n > 2$ chia hết $p + 1$ đều có bậc nhúng 2.
:::

@exr:eccp-supersingular-proof yêu cầu chứng minh mệnh đề này, từ cận Hasse. Với đường cong mẫu siêu kỳ dị $y^2 = x^3 + x$, có 1020 điểm, nhóm con cấp 17 sinh bởi $P = (568, 136)$ có bậc nhúng 2: thật vậy, $1019 \equiv -1 \pmod{17}$.

## Phép chuyển

Công cụ là cặp ghép Weil $e_n$ của @def:isog-weil-pairing. Ta dùng các tính chất của cặp ghép này từ @thm:isog-weil-properties: cặp ghép có tính song tuyến tính, thỏa mãn $e_n(P, P) = 1$, không suy biến, và giao hoán với mọi tự đẳng cấu của $\overline{\mathbb{F}}_p$. Các giá trị của cặp ghép là các căn bậc $n$ của 1. Ta cũng dùng tự đồng cấu Frobenius $\varphi(x, y) = (x^p, y^p)$ của @def:ecff-frobenius. Ánh xạ này là một đồng cấu, và một điểm nằm trong $E(\mathbb{F}_{p^j})$ khi và chỉ khi $\varphi^j$ giữ nguyên điểm đó (@prop:ecff-frobenius-hom).

::: theorem thm:eccp-mov (Phép chuyển của Menezes, Okamoto và Vanstone)
Cho $E$ là một đường cong eliptic trên $\mathbb{F}_p$ với $p > 3$. Cho $P \in E(\mathbb{F}_p)$ có cấp nguyên tố $n$, với $n \ne p$ và $n \nmid p - 1$, và gọi $k$ là bậc nhúng.

1. Ta có $E[n] \cap E(\mathbb{F}_p) = \langle P \rangle$.
2. Với $j \ge 1$, ta có $E[n] \subseteq E(\mathbb{F}_{p^j})$ khi và chỉ khi $k \mid j$.
3. Với mọi $T \in E[n] \setminus \langle P \rangle$, ánh xạ $R \mapsto e_n(R, T)$ là một đồng cấu đơn ánh từ $\langle P \rangle$ vào nhóm $\mu_n$ các căn bậc $n$ của 1, và $\mu_n \subseteq \mathbb{F}_{p^k}^\times$.
:::

::: proof
Vì $n \ne p$, ta có $E[n] \cong \mathbb{Z}/n \times \mathbb{Z}/n$ theo @prop:isog-deg-n. Phần 1. Nếu $E[n] \subseteq E(\mathbb{F}_p)$, thì $n \mid p - 1$ theo @prop:isog-roots-of-unity, trái với giả thiết. Vậy $E[n] \cap E(\mathbb{F}_p)$ là một nhóm con thực sự của một nhóm cấp $n^2$, và nhóm con này chứa $\langle P \rangle$, có cấp $n$. Theo định lý Lagrange, nhóm con đó là $\langle P \rangle$.

Tiếp theo, cố định $T \in E[n] \setminus \langle P \rangle$. Khi đó $P$ và $T$ sinh ra $E[n]$, vì nhóm sinh bởi hai điểm này có nhiều hơn $n$ phần tử và cấp của nhóm chia hết $n^2$. Đặt $\zeta = e_n(P, T)$. Nếu $\zeta^a = 1$ với một số $0 < a < n$ nào đó, thì $e_n(aP, T) = \zeta^a = 1$ và $e_n(aP, P) = e_n(P, P)^a = 1$, nên $e_n(aP, \cdot)$ bằng 1 trên toàn bộ $E[n]$, và $aP = O$ do tính không suy biến. Điều này sai. Vậy $\zeta$ có cấp đúng bằng $n$.

Phần 2. Ánh xạ $\sigma : z \mapsto z^p$ là một tự đẳng cấu của $\overline{\mathbb{F}}_p$, và $\varphi$ áp dụng ánh xạ này cho từng tọa độ. Các hệ số của $E$ nằm trong $\mathbb{F}_p$, nên phần 4 của @thm:isog-weil-properties cho $e_n(\varphi R, \varphi S) = e_n(R, S)^p$. Đồng cấu $\varphi$ biến $E[n]$ thành chính nó; viết $\varphi T = cP + dT$. Khi đó $\varphi P = P$, và
$$ \zeta^p = e_n(\varphi P, \varphi T) = e_n(P, cP + dT) = e_n(P, P)^c \, e_n(P, T)^d = \zeta^d , $$
nên $d \equiv p \pmod n$. Vì $n \nmid p - 1$, có một số nguyên $s$ với $s(p - 1) \equiv c \pmod n$. Đặt $T' = T + sP$. Khi đó
$$ \varphi T' = cP + pT + sP = pT' + (c + s - ps)P = pT' . $$
Vậy $\varphi$ giữ nguyên $P$ và nhân $T'$ với $p$, và $\varphi^j(aP + bT') = aP + p^j b\, T'$. Do đó $\varphi^j$ giữ nguyên mọi điểm của $E[n]$ khi và chỉ khi $p^j \equiv 1 \pmod n$, tức là khi $k \mid j$. Theo @prop:ecff-frobenius-hom, đây chính là khẳng định.

Phần 3. Do tính song tuyến tính, $R \mapsto e_n(R, T)$ là một đồng cấu, và đồng cấu này biến $aP$ thành $\zeta^a$. Vì $\zeta$ có cấp $n$, hạt nhân của đồng cấu là tầm thường. Nhóm $\mathbb{F}_{p^k}^\times$ là nhóm cyclic cấp $p^k - 1$ (@prop:ffld-generators), và $n \mid p^k - 1$, nên nhóm này chứa $n$ nghiệm của $z^n = 1$. Đây là tất cả các nghiệm trong $\overline{\mathbb{F}}_p$, nên $\mu_n \subseteq \mathbb{F}_{p^k}^\times$.
:::

Vậy một lôgarit trong $\langle P \rangle$ trở thành một lôgarit trong một nhóm con của $\mathbb{F}_{p^k}^\times$: nếu $Q = mP$, thì $e_n(Q, T) = \zeta^m$. Để tính cặp ghép, các hàm Miller của T4 cần $n - 1$ bước (@alg:isog-miller), quá nhiều với một số $n$ thực tế. Thuật toán của chính Miller đi theo các chữ số nhị phân của $n$ [@miller2004]. Mỗi bước dùng quy tắc
$$ f_{i+j,P} = f_{i,P}\, f_{j,P}\, \frac{\ell_{iP,jP}}{v_{(i+j)P}} , $$ {#eq:eccp-miller-step}
và quy tắc này đúng vì lý do sau. Theo T4, hàm $f_{i,P}$ có ước $i(P) - (iP) - (i - 1)(O)$, còn thương của đường thẳng và đường thẳng đứng cộng thêm vào ước này $(iP) + (jP) - ((i+j)P) - (O)$. Vậy cả hai vế đều có ước $(i+j)(P) - ((i+j)P) - (i+j-1)(O)$. Cả hai vế đều là tích của các đường thẳng $y - \lambda x - c$ và các đường thẳng đứng $x - x_R$, nên chúng có cùng hệ số dẫn đầu tại $O$. Do đó thương của chúng là một hàm không có không điểm nào, không có cực điểm nào, và bằng 1 tại $O$, tức là hằng số 1. Vậy việc tính $f_{n,P}(Q)$ tốn nhiều nhất là $2\log_2 n$ bước, như với phương pháp nhân đôi và cộng. Chương trình kiểm tra rằng hai phương pháp cho cùng các giá trị trên ví dụ dưới đây.

```go file=examples/C9/curves/pairing.go region=miller
// line is the value at Q of the line through R and S, the tangent if
// R = S, written y - lambda x - c; it is x - x(R) when the line is vertical.
func (E Curve2) line(R, S, Q Point2) F2 {
    F := E.F
    if E.opposite(R, S) {
        return F.Sub(Q.X, R.X)
    }
    l := E.slope(R, S)
    return F.Sub(F.Sub(Q.Y, R.Y), F.Mul(l, F.Sub(Q.X, R.X)))
}

// vert is x - x(R) at Q, and 1 for R = O.
func (E Curve2) vert(R, Q Point2) F2 {
    if R.Inf {
        return One
    }
    return E.F.Sub(Q.X, R.X)
}

// Miller returns f_{n,P}(Q) for P of order n. It follows the binary digits
// of n with f_{i+j,P} = f_{i,P} f_{j,P} l_{iP,jP} / v_{(i+j)P}, so it takes
// at most 2 log2(n) steps. It returns ok = false if Q is a zero or a pole
// of a factor, which happens only when Q lies in the group of P.
func (E Curve2) Miller(n int64, P, Q Point2) (f F2, ok bool) {
    F := E.F
    L := 0
    for n>>uint(L+1) > 0 {
        L++
    }
    f, T := One, P
    step := func(S Point2) bool { // multiply f by l_{T,S}/v_{T+S} at Q
        U := E.Add(T, S)
        num, den := E.line(T, S, Q), E.vert(U, Q)
        if num == (F2{}) || den == (F2{}) {
            return false
        }
        f, T = F.Mul(f, F.Mul(num, F.Inv(den))), U
        return true
    }
    for i := L - 1; i >= 0; i-- {
        f = F.Mul(f, f)
        if !step(T) {
            return F2{}, false
        }
        if n>>uint(i)&1 == 1 && !step(P) {
            return F2{}, false
        }
    }
    return f, T.Inf
}

// Weil returns e_n(P, Q) = (-1)^n f_{n,P}(Q) / f_{n,Q}(P), for P and Q of
// order n with Q not in the group of P.
func (E Curve2) Weil(n int64, P, Q Point2) (F2, bool) {
    a, ok1 := E.Miller(n, P, Q)
    b, ok2 := E.Miller(n, Q, P)
    if !ok1 || !ok2 {
        return F2{}, false
    }
    e := E.F.Mul(a, E.F.Inv(b))
    if n%2 == 1 {
        e = E.F.Neg(e)
    }
    return e, true
}
```

## Tấn công

::: algorithm alg:eccp-mov (Tấn công MOV)
Đầu vào: đường cong $E$ trên $\mathbb{F}_p$, một điểm $P \in E(\mathbb{F}_p)$ có cấp nguyên tố $n$ với $n \ne p$, $n \nmid p - 1$ và bậc nhúng $k$ nhỏ, và điểm $Q = mP$.

1. Tính $N = \#E(\mathbb{F}_{p^k})$ theo @thm:ecff-extension-count, và viết $N = n^v h$ với $n \nmid h$.
2. Chọn một điểm ngẫu nhiên $R \in E(\mathbb{F}_{p^k})$ và đặt $T = hR$. Nếu $T = O$, lặp lại bước này. Chừng nào $nT \ne O$, thay $T$ bằng $nT$.
3. Nếu $T \in E(\mathbb{F}_p)$, quay lại bước 2.
4. Tính $\zeta = e_n(P, T)$ và $\eta = e_n(Q, T)$ bằng thuật toán Miller trong $\mathbb{F}_{p^k}$.
5. Giải $\zeta^m = \eta$ trong $\mathbb{F}_{p^k}^\times$ bằng phương pháp tính chỉ số, và trả về $m$.
:::

Bước 1 chỉ cần $\#E(\mathbb{F}_p)$. Ở bước 2, điểm $T$ có cấp $n$, vì nhóm $E(\mathbb{F}_{p^k})$ có cấp $n^v h$. Theo phần 1 của @thm:eccp-mov, phép kiểm tra ở bước 3 chấp nhận điểm $T$ khi và chỉ khi $T \notin \langle P \rangle$, và khi đó phần 3 nói rằng $\zeta$ có cấp $n$ và $\eta = \zeta^m$ xác định $m$. Mỗi lượt đi qua các bước 2 đến 4 tốn một lượng phép toán trong $\mathbb{F}_{p^k}$ bị chặn bởi một đa thức theo $k \log_2 p$, tức là cỡ của trường tính bằng bit. Trong ví dụ dưới đây, một lượt thất bại với xác suất $1/17$. Vậy mọi thứ phụ thuộc vào bước 5. Với một đường cong siêu kỳ dị trên $\mathbb{F}_p$, ta có $k \le 2$, và tấn công giải bài toán lôgarit trong thời gian dưới mũ [@mov1993]. Tên gọi **tấn công MOV** lấy từ tên của ba tác giả.

::: example ex:eccp-mov (Một phép chuyển vào $\mathbb{F}_{1019^2}$)
Lấy $E : y^2 = x^3 + x$ trên $\mathbb{F}_{1019}$, điểm $P = (568, 136)$ có cấp $n = 17$, và điểm $Q = (824, 157)$. Ở đây $k = 2$, và $\mathbb{F}_{1019^2} = \mathbb{F}_{1019}(i)$ với $i^2 = -1$, vì $-1$ không phải là số chính phương modulo $1019 \equiv 3 \pmod 4$. Vết bằng 0, nên @thm:ecff-extension-count cho $N = 1019^2 + 1 - (0 - 2 \cdot 1019) = 1020^2$, và $17^2 \parallel N$. Nhóm con các điểm có cấp là lũy thừa của 17 trong $E(\mathbb{F}_{1019^2})$ chứa $E[17]$ theo @thm:eccp-mov và có cấp $17^2$, nên nhóm con này là $E[17]$. Phép nhân với $h = 3600$ triệt tiêu phần còn lại và là một song ánh trên $E[17]$, nên $T = 3600R$ có phân phối đều trong $E[17]$. Điểm $T$ là $O$ hoặc một điểm của $\langle P \rangle$ với xác suất $17/289 = 1/17$, và khi đó thuật toán chọn lại. Một điểm mà bước 2 có thể trả về là
$$ T = (-568, 136i) = (451, 136i) , $$
và điểm này nằm trên $E$ vì $(136i)^2 = -136^2 = (-568)^3 + (-568)$; @sec:eccp-pairings giải thích điểm này đến từ đâu. Thuật toán Miller, với 4 phép nhân đôi và 1 phép cộng cho $17 = 10001_2$, cho
$$ \zeta = e_{17}(P, T) = 498 + 885i , \qquad \eta = e_{17}(Q, T) = 297 + 266i . $$
Một lần tìm kiếm qua 17 lũy thừa của $\zeta$ tìm được $\zeta^{11} = \eta$, nên $Q = 11P$, và thật vậy $11 \cdot (568, 136) = (824, 157)$.
:::

Chương trình `MOV` chạy các bước này và tìm kiếm trong các lũy thừa của $\zeta$, và cách tìm kiếm này chỉ dùng được khi $n$ rất nhỏ. Chương trình đã giải được cả 17 lôgarit trong nhóm của $P$. Trường hợp $m = 0$ không cần điểm nào, và với 16 trường hợp còn lại, chương trình đã chọn tổng cộng 17 điểm ngẫu nhiên.

```go file=examples/C9/curves/pairing.go region=mov
// MOV finds m with Q = mP for a point P of E(F_p) of prime order n, when
// n divides p + 1 and not p - 1, so that the embedding degree is 2. It
// moves the problem into F_{p^2} with the Weil pairing and solves it there
// by search, which only a toy n allows. It also returns the number of
// random points that it tried.
func MOV(E Curve, P, Q Point, n int64, rng *rand.Rand) (m int64, tries int) {
    if Q.Inf {
        return 0, 0
    }
    p, E2 := E.M, Over2(E)
    a := p + 1 - E.Count()
    N := p*p + 1 - (a*a - 2*p) // #E(F_{p^2}), by alpha^2 + conj(alpha)^2 = a^2 - 2p
    h := N
    for h%n == 0 {
        h /= n
    }
    for {
        tries++
        T := E2.Mul(h, E2.Random(rng)) // a point of order a power of n
        if T.Inf {
            continue
        }
        for U := E2.Mul(n, T); !U.Inf; U = E2.Mul(n, T) {
            T = U
        }
        if T.X.B == 0 && T.Y.B == 0 {
            continue // T lies in E(F_p), so in the group of P
        }
        zeta, _ := E2.Weil(n, Lift(P), T) // a primitive n-th root of 1
        eta, _ := E2.Weil(n, Lift(Q), T)  // eta = zeta^m
        z := One
        for m = 0; m < n; m++ {
            if z == eta {
                return m, tries
            }
            z = E2.F.Mul(z, zeta)
        }
        panic("no logarithm: the input is not as required")
    }
}
```

## Tấn công có ý nghĩa gì đối với việc chọn đường cong

Một đường cong dùng cho bài toán lôgarit rời rạc cần một bậc nhúng lớn. SP 800-186 đòi hỏi $k \ge 2^{10}$, và ghi chú rằng các đường cong mà tài liệu này quy định có bậc nhúng gần với $n$, “điều thường gặp ở các đường cong eliptic” [@sp800186, Phụ lục C.1]. Một bậc nhúng nhỏ là hiếm, vì $p^k - 1$ có ít ước nguyên tố lớn: vì $p^k - 1 < p^k$, số này có nhiều nhất là $k\log_2 p / (b - 1)$ ước nguyên tố có từ $b$ bit trở lên. @exr:eccp-degree-count phát biểu chính xác điều này cho $k \le 6$. Một đường cong siêu kỳ dị có $k \le 2$ theo @prop:eccp-supersingular-degree, nên các tiêu chuẩn cho bài toán lôgarit rời rạc loại trừ đường cong này.

Cùng tính chất này còn có một mặt thứ hai. Một cặp ghép vào $\mathbb{F}_{p^k}$ với $k$ nhỏ là một công cụ, không chỉ là một điểm yếu. Cặp ghép này giải được bài toán Diffie-Hellman quyết định trong nhóm các điểm (@sec:eccp-pairings). Cặp ghép cũng cho các giao thức mới, chẳng hạn một cuộc trao đổi khóa giữa ba bên trong một vòng và mã hóa với một định danh làm khóa công khai (@sec:eccp-ibe). Các giao thức đó chọn $k$ có chủ đích, đủ lớn để phương pháp tính chỉ số trong $\mathbb{F}_{p^k}$ chạy quá chậm và đủ nhỏ để cặp ghép tính được với chi phí thấp.

::: check chk:eccp-mov
1. Tính bậc nhúng của $n = 7$ với một đường cong trên $\mathbb{F}_{13}$ có 14 điểm, và của $n = 5$ với một đường cong trên $\mathbb{F}_{11}$ có 10 điểm. @thm:eccp-mov có áp dụng được cho cả hai trường hợp không?
2. Trong chứng minh của @thm:eccp-mov, giả thiết $n \nmid p - 1$ được dùng ở đâu? Nêu một đường cong và một số $n \mid p - 1$ mà với chúng phần 1 không đúng.
3. Trong @ex:eccp-mov, vì sao $\zeta^{1019} = \zeta^{-1}$, và điều này thể hiện thế nào trong các số $498 + 885i$ và $498 + 134i$?
:::
