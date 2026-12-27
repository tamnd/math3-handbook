---
title: "Đẳng giống"
source: content/C9-cryptography/07-elliptic-curves/08-eccp-isogenies.md
source_hash: "6a88a694"
translator: agent
reviewed_by: ""
---

Mọi lược đồ của chương này cho tới đây đều dựa trên một bài toán lôgarit rời rạc trên một đường cong. Một máy tính lượng tử cỡ lớn sẽ chấm dứt điều đó. Các lược đồ dựa trên bài toán này đã được biết là không an toàn trước máy tính lượng tử, vì thuật toán Shor [@nistir8545, Mục 3.4]. @thm:dlgc-shor phát biểu dạng modulo một số nguyên tố của thuật toán này. Các đường cong cho một loại bài toán thứ hai, không đòi hỏi tìm một lôgarit. Cho hai đường cong, hãy tìm một đẳng giống giữa chúng. Mục này xét đồ thị chứa bài toán đó, một hàm băm xây dựng trên đồ thị này, và điều đã xảy ra với các lược đồ dùng đồ thị này.

## Đồ thị các đường cong siêu kỳ dị

Cho $p > 3$ là một số nguyên tố với $p \equiv 3 \pmod 4$, và cho $E_0$ là đường cong $y^2 = x^3 - x$. Theo @prop:ecff-x3-minus-x, ta có $\#E_0(\mathbb{F}_p) = p + 1$, nên vết của đường cong bằng 0, $E_0$ là đường cong siêu kỳ dị (@def:ecff-supersingular), và các nghiệm của $T^2 + p$ là $\pm i\sqrt{p}$. Theo @thm:ecff-extension-count, ta có $\#E_0(\mathbb{F}_{p^2}) = p^2 + 1 + 2p = (p + 1)^2$, và vết trên $\mathbb{F}_{p^2}$ là $-2p$.

Cho $E$ là một đường cong trên $\mathbb{F}_{p^2}$ được nối với $E_0$ bởi một chuỗi các đẳng giống trên $\mathbb{F}_{p^2}$. Khi đó mọi điểm cấp 2 của $E$ đều nằm trên $\mathbb{F}_{p^2}$. Thật vậy, $\#E(\mathbb{F}_{p^2}) = (p + 1)^2$ theo @exr:isog-isogenous-count, nên $E$ cũng có vết $a = -2p$ trên $q = p^2$. Với tự đồng cấu Frobenius $\varphi$ của $E$ trên $\mathbb{F}_{p^2}$, @lem:ecff-char-poly cho $\deg(p + \varphi) = p^2 + ap + q = 0$, nên $\varphi = [-p]$. Theo @prop:ecff-frobenius-hom (c), nhóm $E(\mathbb{F}_{p^2})$ là hạt nhân của $\varphi - 1 = [-(p + 1)]$, tức là $E[p + 1]$, và nhóm này chứa $E[2]$ vì $p + 1$ chẵn.

Vậy mỗi đường cong $y^2 = x^3 + ax + b$ như vậy có ba điểm $(x_0, 0)$ cấp 2 trên $\mathbb{F}_{p^2}$. Với hạt nhân $\{O, (x_0, 0)\}$, tổng trong @thm:isog-velu chỉ có một điểm cấp 2, với $v = f'(x_0) = 3x_0^2 + a$, $u = 4f(x_0) = 0$ và $w = x_0v$. Đường cong ảnh và ánh xạ là
$$ E' : \ y^2 = x^3 + (a - 5v)x + (b - 7x_0v) , \qquad X = x + \frac{v}{x - x_0} . $$ {#eq:eccp-two-isogeny}
Đẳng giống đối ngẫu $\hat{\phi}$ đi ngược từ $E'$ về $E$. Hạt nhân của đẳng giống đối ngẫu là $\phi(E[2])$: tập này nằm trong $\ker \hat{\phi}$, vì $\hat{\phi}\phi = [2]$, và tập này có $4/2 = 2$ phần tử, bằng số phần tử của $\ker \hat{\phi}$. Vậy nếu $x_1$ là một trong hai nghiệm còn lại, thì điểm $(X(x_1), 0)$ sinh ra hạt nhân của bước quay lui. Chia cho $x - X(x_1)$ ta được một đa thức bậc hai cho hai nghiệm còn lại của $E'$.

**Đồ thị đẳng giống siêu kỳ dị** bậc 2 trên $\mathbb{F}_{p^2}$ có một đỉnh cho mỗi bất biến $j$ siêu kỳ dị (@def:glaw-j-invariant). Từ đỉnh của một đường cong $E$, đồ thị có một cạnh cho mỗi nhóm con trong ba nhóm con cấp 2 của $E$, đi tới bất biến $j$ của đường cong ảnh. Theo @thm:glaw-j-classifies, một đỉnh đại diện cho một đường cong sai khác một đẳng cấu trên $\overline{\mathbb{F}}_p$. Mọi bất biến $j$ siêu kỳ dị đều nằm trong $\mathbb{F}_{p^2}$. Có $\lfloor p/12 \rfloor + 2$ bất biến như vậy khi $p \equiv 11 \pmod{12}$ và $\lfloor p/12 \rfloor + 1$ bất biến khi $p \equiv 7 \pmod{12}$. Đồ thị liên thông, và với các đẳng giống có bậc nguyên tố $\ell \ne p$, đồ thị là $(\ell + 1)$-chính quy và có tính chất Ramanujan, nên các đường đi ngẫu nhiên trên đồ thị lan ra nhanh [@defeo2017, Định lý 47].

Chương trình của mục này tìm kiếm trên đồ thị theo chiều rộng bắt đầu từ $E_0$. Với $p = 179$, chương trình tìm được $16 = \lfloor 179/12 \rfloor + 2$ đỉnh (@fig:eccp-isogeny-graph), và với $p = 1019$, chương trình tìm được $86 = \lfloor 1019/12 \rfloor + 2$ đỉnh, trong đó 26 đỉnh nằm trong $\mathbb{F}_{1019}$. Chương trình cũng kiểm tra số đỉnh với sáu số nguyên tố khác. Vì việc tìm kiếm đi tới mọi bất biến $j$ siêu kỳ dị, đồ thị liên thông trong mỗi trường hợp. Tại $j = 0$ với $p = 179$, cả ba cạnh đều đi tới cùng đỉnh 121, vì đường cong có $j = 0$ có thêm các tự đẳng cấu. Vậy một đường đi tới 0 từ 121 sẽ đi tiếp tới 121 lần nữa, mặc dù trên các đường cong, đường đi đó không đi bước quay lui.

::: figure fig:eccp-isogeny-graph {fig=c9-eccp-isogeny-graph width=0.95}
Đồ thị đẳng giống siêu kỳ dị bậc 2 trên $\mathbb{F}_{179^2}$, với 16 đỉnh, được xếp thành các cột theo khoảng cách tới $j(E_0) = 1728 = 117$. Mỗi cạnh được vẽ một lần. Đường đi tô màu nhấn là giá trị băm của các bit 010010 theo @alg:eccp-cgl, và đường đi này kết thúc tại 112. Các bit 101101 cho cùng các đỉnh.
:::

## Hàm băm của Charles, Goren và Lauter

Một đường đi không bao giờ đi bước quay lui biến một xâu bit thành một đỉnh. Charles, Goren và Lauter đã đề xuất hàm băm này trên đồ thị siêu kỳ dị. Ở mỗi bước, đường cong hiện tại có ba cạnh, một trong số đó là cạnh quay lui, nên một bit chọn giữa hai cạnh còn lại. Quy tắc chọn cố định nào cũng được [@defeo2017, Mục 13]. Chương trình sắp thứ tự $\mathbb{F}_{p^2}$ theo cặp $(A, B)$ của $A + Bi$.

::: algorithm alg:eccp-cgl (Hàm băm bằng một đường đi trên đồ thị đẳng giống)
Đầu vào: các bit $m_1, \dots, m_s$; đường cong $E_0 : y^2 = x^3 - x$ trên $\mathbb{F}_{p^2}$ với các nghiệm $r_0 = 0$ và $r_1, r_2 = 1, -1$, theo thứ tự của chương trình.

1. gán $E \gets E_0$
2. với $k = 1, \dots, s$:
3. | gán $x_0 \gets r_{1 + m_k}$; gán $(E, X) \gets$ @eq:eccp-two-isogeny với hạt nhân $\{O, (x_0, 0)\}$, và $X$ tại nghiệm tiếp theo của đường cong cũ
4. | gán $r_0 \gets X$; gán $r_1, r_2 \gets$ các nghiệm còn lại của đường cong mới, theo thứ tự
5. trả về $j(E)$
:::

Ở bước đầu, bước có hạt nhân $\{O, (0, 0)\}$ đóng vai trò bước quay lui. Đó là tự đồng cấu $1 + [i]$ của @thm:isog-endomorphism-classification, với $[i](x, y) = (-x, iy)$, và bước này dẫn trở lại $j = 1728$. Hàm `Step` chứa các bước 3 và 4.

```go file=examples/C9/curves/isogeny.go region=cgl
// IsoCurve is y^2 = x^3 + Ax + B over F_{p^2}, with the first coordinates
// R[0], R[1], R[2] of its three points of order 2. After a step, (R[0], 0)
// spans the kernel of the step back, and R[1] comes before R[2] in the
// order of less.
type IsoCurve struct {
    F    Field2
    A, B F2
    R    [3]F2
}

// less orders F_{p^2} by the pair (A, B).
func less(u, v F2) bool { return u.A < v.A || (u.A == v.A && u.B < v.B) }

// c is the integer n as an element of F_{p^2}.
func (E IsoCurve) c(n int64) F2 { return F2{A: Mod(n, E.F.P)} }

// J is the j-invariant 1728 * 4A^3 / (4A^3 + 27B^2).
func (E IsoCurve) J() F2 {
    F := E.F
    a3 := F.Mul(E.c(4), F.Mul(E.A, F.Mul(E.A, E.A)))
    d := F.Add(a3, F.Mul(E.c(27), F.Mul(E.B, E.B)))
    return F.Mul(F.Mul(E.c(1728), a3), F.Inv(d))
}

// Step is the 2-isogeny with kernel {O, (x0, 0)}, x0 = R[k], by the
// formulas of Velu: v = 3x0^2 + A, A' = A - 5v and B' = B - 7 x0 v. The
// point (R[i], 0) with i = k + 1 mod 3 goes to (X, 0), X = R[i] +
// v/(R[i] - x0), which spans the kernel of the dual isogeny. The other
// roots of x^3 + A'x + B' = (x - X)(x^2 + Xx + X^2 + A') are
// (-X + s)/2 and (-X - s)/2, with s^2 = -3X^2 - 4A'.
func (E IsoCurve) Step(k int) IsoCurve {
    F := E.F
    x0, ri := E.R[k], E.R[(k+1)%3]
    v := F.Add(F.Mul(E.c(3), F.Mul(x0, x0)), E.A)
    A := F.Sub(E.A, F.Mul(E.c(5), v))
    B := F.Sub(E.B, F.Mul(E.c(7), F.Mul(x0, v)))
    X := F.Add(ri, F.Mul(v, F.Inv(F.Sub(ri, x0))))
    s, ok := F.Sqrt(F.Neg(F.Add(F.Mul(E.c(3), F.Mul(X, X)), F.Mul(E.c(4), A))))
    if !ok {
        panic("the points of order 2 are not defined over F_{p^2}")
    }
    h := F.Inv(E.c(2))
    r1, r2 := F.Mul(F.Sub(s, X), h), F.Mul(F.Neg(F.Add(s, X)), h)
    if less(r2, r1) {
        r1, r2 = r2, r1
    }
    return IsoCurve{F: F, A: A, B: B, R: [3]F2{X, r1, r2}}
}

// Hash is the hash of Charles, Goren and Lauter on the bits m (each 0 or
// 1). For each bit b it takes the step with kernel (R[1 + b], 0), so it
// never takes the step back, and it returns the j-invariant at the end.
func (E IsoCurve) Hash(m []byte) F2 {
    for _, b := range m {
        E = E.Step(1 + int(b))
    }
    return E.J()
}
```

::: example ex:eccp-cgl (Hàm băm trên $\mathbb{F}_{1019^2}$)
Với $p = 1019$, điểm xuất phát có $j(E_0) = 1728 \equiv 709$. Chương trình cho $H(0) = H(1) = 138$, giá trị của $j = 287496 = 66^3$ modulo 1019, và $H(10110010) = 348 + 660i$. Chương trình cũng tìm được $H(011) = H(00110) = 731 + 514i$. Ở đây các va chạm như vậy phải tồn tại: đồ thị có 86 đỉnh, và có 128 xâu 7 bit.
:::

Đồ thị đồ chơi quá nhỏ, nhưng va chạm là đối tượng mà mệnh đề tiếp theo giải thích. Với một số nguyên tố vài trăm bit, đồ thị có số đỉnh nhiều bằng số phần tử của nhóm của một đường cong đang được dùng.

::: proposition prop:eccp-cgl (Va chạm cho tự đồng cấu)
Cho $E_0$ là một đường cong siêu kỳ dị trên $\mathbb{F}_{p^2}$, $p > 3$, có mọi điểm cấp 2 trên $\mathbb{F}_{p^2}$, và cho các đường đi gồm các đẳng giống bậc 2 bắt đầu tại $E_0$ và không bao giờ đi bước quay lui.

1. Hợp thành $\phi : E_0 \to E$ của một đường đi độ dài $s$ có hạt nhân cyclic cấp $2^s$. Hai xâu bit khác nhau cho hai hạt nhân khác nhau.
2. Giả sử các xâu $m$ và $m'$ cho các đường đi $\phi : E_0 \to E$ và $\psi : E_0 \to E'$ có độ dài $s$ và $t$ với $j(E) = j(E')$. Khi đó có một đẳng cấu $\iota : E \to E'$, và $\alpha = \hat{\psi}\iota\phi$ là một tự đồng cấu của $E_0$ có bậc $2^{s + t}$.
3. Nếu thêm vào đó $m \ne m'$, thì $\alpha$ không phải là một số nguyên $[m_0]$.
:::

::: proof
1. Viết $\phi = \phi_s \cdots \phi_1$ và $\chi = \phi_{s - 1} \cdots \phi_1 : E_0 \to E_{s - 1}$. Mỗi $\phi_k$ là toàn ánh với các thớ là các lớp kề của $\ker \phi_k$ (@thm:isog-kernel-degree), nên theo quy nạp, $\ker \phi = \chi^{-1}(\ker \phi_s)$ có $2^{s - 1} \cdot 2 = 2^s$ điểm. Với $s = 1$, hạt nhân có cấp 2 nên là nhóm cyclic. Giả sử $s \ge 2$. Theo quy nạp, $\ker \chi$ là nhóm cyclic. Một nhóm con của $E_0[2^s] \cong (\mathbb{Z}/2^s)^2$ (@prop:isog-deg-n) là tích của nhiều nhất là hai nhóm cyclic. Nếu nhóm con đó không cyclic, nhóm con đó chứa bốn điểm của $E_0[2]$. Giả sử $\ker \phi \supseteq E_0[2]$. Vì $\ker \chi$ là cyclic, nhóm này chứa đúng một điểm cấp 2, nên có $Q \in E_0[2]$ với $\chi(Q) \ne O$. Khi đó $\chi(Q) = \phi_{s - 1}(Q')$ với $Q' = \phi_{s - 2} \cdots \phi_1(Q) \in E_{s - 2}[2]$, nên $\chi(Q)$ nằm trong $\phi_{s - 1}(E_{s - 2}[2]) = \ker \hat{\phi}_{s - 1}$, như đã chỉ ra ở trên @fig:eccp-isogeny-graph. Ngoài ra $\phi_s(\chi(Q)) = \phi(Q) = O$. Vậy các hạt nhân của $\phi_s$ và $\hat{\phi}_{s - 1}$ đều là nhóm $\{O, \chi(Q)\}$, và bước $s$ là bước quay lui. Điều này bị loại trừ, nên $\ker \phi$ là cyclic.

Với khẳng định thứ hai, các xâu có độ dài khác nhau cho các hạt nhân có cấp khác nhau. Giả sử $m$ và $m'$ có cùng độ dài và khác nhau lần đầu tại bit thứ $k$. Khi đó $k - 1$ bước đầu tiên trùng nhau, và các hợp thành của $k$ bước đầu tiên có hạt nhân $C \ne C'$ cấp $2^k$, vì $C$ là tạo ảnh của hạt nhân của bước $k$. Trong một nhóm cyclic, với mỗi cấp chỉ có một nhóm con có cấp đó. Vậy $C$ là nhóm con cấp $2^k$ của $\ker \phi$ và $C'$ là nhóm con cấp $2^k$ của $\ker \psi$, và $\ker \phi \ne \ker \psi$.

2. Đẳng cấu $\iota$ tồn tại theo @thm:glaw-j-classifies. Bậc có tính nhân (@lem:isog-field-degree), $\deg \iota = 1$ và $\deg \hat{\psi} = \deg \psi$ (@thm:isog-dual), nên $\deg \alpha = 2^t \cdot 1 \cdot 2^s$.

3. Giả sử $\alpha = [m_0]$. Khi đó $m_0^2 = \deg \alpha = 2^{s + t}$ theo @prop:isog-deg-n, nên $s + t = 2h$ và $m_0 = \pm 2^h$. Hạt nhân của $\alpha$ là $E_0[2^h] \cong (\mathbb{Z}/2^h)^2$, và hạt nhân này chứa $\ker \phi$, là nhóm cyclic cấp $2^s$ theo phần 1. Mọi điểm của $E_0[2^h]$ có cấp không vượt quá $2^h$, nên $s \le h$. Theo @thm:isog-dual, ta có $\hat{\alpha} = \hat{\phi}\hat{\iota}\psi$ và $\hat{\alpha} = \widehat{[m_0]} = [m_0]$, trong đó $\hat{\iota} = \iota^{-1}$ vì $\hat{\iota}\iota = [1]$. Cùng lập luận cho $t \le h$, nên $s = t = h$. Bây giờ $\hat{\psi}\psi = [2^h]$, và $\hat{\psi}$ là một đồng cấu, nên
$$ \hat{\psi}(\iota\phi \mp \psi) = [m_0] \mp [2^h] = 0 $$
với dấu ứng với $m_0 = \pm 2^h$. Nếu $\iota\phi \mp \psi$ khác 0, thì hợp thành của $\iota\phi \mp \psi$ với $\hat{\psi}$ sẽ có bậc $2^h \deg(\iota\phi \mp \psi) > 0$. Do đó $\iota\phi = \pm\psi$, và $\ker \phi = \ker \psi$. Theo phần 1, ta có $m = m'$.
:::

Vậy một va chạm của hàm băm cho một tự đồng cấu của $E_0$ không phải là một số nguyên. Theo ngôn ngữ của @thm:isog-endomorphism-classification, hàm băm kháng va chạm nếu việc tìm các tự đồng cấu như vậy của $E_0$ là khó. Ngược lại, việc tìm va chạm tương đương với việc tính một tự đồng cấu của đường cong xuất phát không phải là một số nguyên [@defeo2017, Mục 13]. Với điểm xuất phát của ta, việc này dễ. Tự đẳng cấu $[i]$ của $E_0$ biến $(1, 0)$ thành $(-1, 0)$ và biến đường đi của một xâu $0w$ thành một đường đi bắt đầu bằng bit 1 và không bao giờ quay lui. Vậy $H(0w) = H(1w')$ với một xâu $w'$ có cùng độ dài với $w$. Chương trình kiểm tra điều này với mọi $w$ có nhiều nhất là 12 bit, và với 7983 trong số 8191 xâu này, $w'$ là phần bù của $w$ (@exr:eccp-cgl-mirror). Trong @fig:eccp-isogeny-graph, các xâu 010010 và 101101 minh họa điều này.

Vậy đường cong xuất phát phải là một đường cong mà không ai biết vành tự đồng cấu, và khẳng định rằng các tự đồng cấu như vậy khó tìm là một giả thiết. Trong vòng thứ hai của quy trình của NIST cho các chữ ký bổ sung, không có tấn công nào trong thời gian đa thức lên các giả thiết như vậy được báo cáo, dù là cổ điển hay lượng tử [@nistir8610, Mục 3.3]. De Feo báo cáo các điểm yếu của hàm băm có thể dẫn tới cửa hậu trong các tham số được chọn [@defeo2017, Mục 13].

## Trao đổi khóa SIDH và tấn công năm 2022

Trao đổi khóa SIDH của Jao và De Feo cho hai bên đi trên hai đồ thị có cùng các đỉnh [@defeo2017, Mục 14]. Lấy các số nguyên tố nhỏ $\ell_A \ne \ell_B$ và một số nguyên tố $p = \ell_A^{e_A}\ell_B^{e_B}f \mp 1$ với một đối thừa số nhỏ $f$. Lấy một đường cong siêu kỳ dị $E$ trên $\mathbb{F}_{p^2}$ có $(p \pm 1)^2$ điểm, một cơ sở $P_A, Q_A$ của $E[\ell_A^{e_A}]$ và một cơ sở $P_B, Q_B$ của $E[\ell_B^{e_B}]$. Bên $A$ chọn một điểm bí mật $R_A = m_AP_A + n_AQ_A$ cấp $\ell_A^{e_A}$ và tính đẳng giống $\alpha : E \to E_A = E/\langle R_A \rangle$. Bên $A$ công bố $E_A$ cùng với $\alpha(P_B)$ và $\alpha(Q_B)$. Bên $B$ làm tương tự với $R_B$, $\beta : E \to E_B$, $\beta(P_A)$ và $\beta(Q_A)$. Khi đó bên $A$ tính $E_B/\langle m_A\beta(P_A) + n_A\beta(Q_A) \rangle$, và bên $B$ tính đường cong ứng với số bí mật của mình trên $E_A$.

Cả hai bên đều được cùng một bất biến $j$. Vì $\beta$ là một đồng cấu, ta có $m_A\beta(P_A) + n_A\beta(Q_A) = \beta(R_A)$. Hợp thành $E \to E_B \to E_B/\langle \beta(R_A) \rangle$ có hạt nhân $\beta^{-1}\langle \beta(R_A) \rangle = \langle R_A \rangle + \langle R_B \rangle$. Điều tương tự đúng ở phía bên $A$. Hai đẳng giống tách được có cùng hạt nhân sai khác nhau một đẳng cấu giữa các ảnh của chúng, theo @lem:isog-factor áp dụng theo cả hai chiều, nên @thm:glaw-j-classifies cho một bất biến $j$ chung.

Các điểm bổ sung $\alpha(P_B)$ và $\alpha(Q_B)$ làm cho cuộc trao đổi khóa hoạt động, và cũng chính hai điểm này đã làm lộ cuộc trao đổi khóa. Hai điểm này xác định $\alpha$ trên toàn bộ nhóm $E[\ell_B^{e_B}]$, có cấp nguyên tố cùng nhau với $\deg \alpha$, và @exr:eccp-sidh-torsion chỉ ra một người quan sát biết được gì từ đó. Năm 2022, Castryck và Decru đã chỉ ra rằng đẳng giống bí mật có thể được khôi phục một cách hiệu quả từ dữ liệu công khai [@castryckdecru2023], và các tấn công dựa trên các ảnh này của các điểm xoắn [@nistir8545, Mục 3.4]. Hệ mã hóa SIKE, xây dựng trên SIDH, đã ở vòng thứ tư của quy trình của NIST, và các tác giả nộp hồ sơ đã thừa nhận rằng SIKE không an toàn [@nistir8545, Mục 1]. NIST đã loại SIKE [@nistir8545, Mục 3.4]. Các lược đồ khác trên đẳng giống không dùng các điểm bổ sung này [@nistir8545, Mục 3.4]. Hàm băm của @prop:eccp-cgl là một trong số đó, vì hàm băm này chỉ công bố các đường cong.

## CSIDH và SQIsign

Có hai lược đồ không công bố ảnh nào của các điểm xoắn. Trong trao đổi khóa CSIDH, các đường cong là siêu kỳ dị trên một trường nguyên tố lớn $\mathbb{F}_p$, và một nhóm giao hoán tác động lên chúng. Nhờ đó hai bên có thể kết hợp các số bí mật của mình theo thứ tự nào cũng được, như trong trao đổi khóa Diffie-Hellman [@castryck2018]. Nhóm này là một nhóm lớp của một order trong một trường bậc hai ảo, như trong @def:cmul-class-number. Nhóm tác động tự do và bắc cầu lên các đường cong siêu kỳ dị trên $\mathbb{F}_p$ có vành các tự đồng cấu xác định trên $\mathbb{F}_p$ là order đó [@castryck2018, Mục 3]. Trao đổi khóa cũ hơn của Couveignes và của Rostovtsev và Stolbunov dùng các đường cong thường có cùng cấu trúc [@defeo2017, Định lý 53]. Với trao đổi khóa đó, Childs, Jao và Soukharev đã điều chỉnh các thuật toán lượng tử của Kuperberg và Regev, tìm ra số bí mật trong thời gian dưới mũ [@defeo2017, Mục 14.1]. CSIDH có cùng cấu trúc giao hoán, và các tác giả của CSIDH đưa ra mức an toàn của hệ này, khóa công khai 64 byte ở mức của AES-128, như một giả thuyết [@castryck2018].

Lược đồ chữ ký SQIsign dựa trên tính khó được giả định của việc tìm các đẳng giống giữa các đường cong siêu kỳ dị và của việc tính vành tự đồng cấu của chúng. Lược đồ biến một giao thức định danh thành chữ ký bằng phép biến đổi Fiat-Shamir. Trong số các ứng viên cùng vòng với nó, SQIsign có tổng cỡ khóa và cỡ chữ ký nhỏ nhất [@nistir8610, Mục 3.3]. SQIsign tránh các điểm xoắn mà các tấn công lên SIKE đã dùng. Vào tháng 5 năm 2026, NIST đã chọn SQIsign là một trong chín ứng viên cho vòng thứ ba của quy trình cho các chữ ký bổ sung [@nistir8610]. Các lược đồ mà NIST đã đưa thành tiêu chuẩn là chủ đề của Chương 11, Các tiêu chuẩn hậu lượng tử.

## Những gì còn mở

Tính đến năm 2026, ba câu hỏi vẫn còn mở. Việc tìm một đẳng giống giữa hai đường cong siêu kỳ dị cho trước, và việc tính vành tự đồng cấu của một đường cong, có khó không? Một tác động giao hoán như tác động của CSIDH có đủ mạnh ở các cỡ đang được dùng không? Có thể làm cho bước ký của SQIsign, vốn phức tạp về mặt toán học, chạy hoàn toàn trong thời gian hằng số không [@nistir8610, Mục 3.3]? Tấn công năm 2022 là một lời nhắc nhở, như các đường cong không hợp lệ của @sec:eccp-opening. Một bài toán khó là chưa đủ; dữ liệu được công bố không được cho một con đường ngắn hơn tới lời giải.

::: check chk:eccp-isogenies
1. Áp dụng @eq:eccp-two-isogeny cho $E_0 : y^2 = x^3 - x$ với $x_0 = 1$. Bạn được đường cong nào, và bất biến $j$ của đường cong đó là gì?
2. Vì sao một bước của @alg:eccp-cgl có hai lựa chọn chứ không phải ba, và điểm nào của đường cong mới sinh ra hạt nhân của bước quay lui?
3. Trong phần 3 của @prop:eccp-cgl, tính chất nào loại trừ một va chạm của hai đường đi có độ dài 3 và 4 với $\alpha$ là một số nguyên, trước khi lập luận chính bắt đầu?
:::
