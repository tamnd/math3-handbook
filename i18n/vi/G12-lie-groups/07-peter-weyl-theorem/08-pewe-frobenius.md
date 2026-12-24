---
title: "Các hàm trên $G/H$"
source: content/G12-lie-groups/07-peter-weyl-theorem/08-pewe-frobenius.md
source_hash: "0a53843b"
translator: agent
reviewed_by: ""
---

Cho $H$ là một nhóm con đóng của nhóm compact $G$. Một hàm trên $G/H$ cũng chính là một hàm $f$ trên $G$ với $f(gh) = f(g)$ với mọi $h \in H$. Vậy cho $L^2(G/H)$ là không gian con đóng gồm mọi $f \in L^2(G)$ với $R_hf = f$ với mọi $h \in H$. Với một nhóm Lie, đây là không gian $L^2$ ứng với độ đo bất biến trên $G/H$ có tổng khối lượng $1$ (@eq:lhaa-weil). Các ánh xạ $L_a$ giữ bất biến không gian con này.

Mặt cầu là một ví dụ: $S^2 = SO(3)/SO(2)$, ở đó $SO(2)$ là nhóm các phép xoay quanh trục $z$ (@prop:lgp-sphere-quotient). Những biểu diễn bất khả quy nào của $SO(3)$ xuất hiện trong $L^2(S^2)$? Để trả lời, chỉ cần biết thu hẹp của các $V_{2l}$ lên nhóm nhỏ $SO(2)$.

## Biểu diễn cảm sinh

::: definition def:pewe-induced (Biểu diễn cảm sinh) {lean="none: Mathlib có không gian L2 của các hàm có giá trị vectơ, nhưng không có biểu diễn cảm sinh"}
Cho $E$ là một biểu diễn của $H$ trên một không gian có số chiều hữu hạn với một tích vô hướng bất biến. **Biểu diễn cảm sinh của một nhóm compact** $G$ từ $E$ là không gian
$$ \operatorname{Ind}_H^G E = \{ F \in L^2(G; E) : F(gh) = h^{-1}F(g) \text{ với mỗi } h \in H \text{ và hầu hết mọi } g \} $$ {#eq:pewe-induced}
với tác động $(L_aF)(g) = F(a^{-1}g)$. Với biểu diễn tầm thường $E = \mathbb{C}$, nó là $L^2(G/H)$.
:::

Đây là một biểu diễn unita trên một không gian Hilbert khả li, nên @thm:pewe-unitary áp dụng được cho nó.

Với một nhóm Lie $G$, các hàm trong $\operatorname{Ind}_H^G E$ là các lát cắt của một [[vector-bundle|phân thớ vectơ]]. Trong $G \times E$, đồng nhất $(gh, w)$ với $(g, hw)$ với mọi $h \in H$, và cho $[g, w]$ là lớp tương ứng. Các lớp trên lớp kề $gH$ là một bản sao của $E$, vì mỗi lớp có đúng một đại diện với thành phần thứ nhất là $g$. Theo @thm:gsub-bundle, $G \to G/H$ là một phân thớ chính, nên các bản sao này tạo thành một phân thớ vectơ trên $G/H$. Hàm $F$ cho lát cắt $gH \mapsto [g, F(g)]$. Lát cắt này được định nghĩa tốt: $[gh, F(gh)] = [gh, h^{-1}F(g)] = [g, F(g)]$.

::: theorem thm:pewe-frobenius (Luật thuận nghịch Frobenius) {lean="none: phát biểu dùng biểu diễn cảm sinh của các nhóm compact, mà thư viện này chưa định nghĩa"}
Cho $H$ là một nhóm con đóng của một nhóm compact $G$, $V$ là một biểu diễn bất khả quy của $G$, và $E$ là một biểu diễn hữu hạn chiều của $H$. Với một $H$-ánh xạ $\ell \colon V \to E$, cho
$$ (S_\ell v)(g) = \ell(g^{-1}v) . $$ {#eq:pewe-frobenius}
Khi đó $\ell \mapsto S_\ell$ là một song ánh tuyến tính từ $\operatorname{Hom}_H(V, E)$ đến $\operatorname{Hom}_G(V, \operatorname{Ind}_H^G E)$. Vậy $V$ có bội $\dim\operatorname{Hom}_H(V, E)$ trong $\operatorname{Ind}_H^G E$. Nói riêng, $V$ xuất hiện trong $L^2(G/H)$ đúng $\dim V^H$ lần, ở đó $V^H$ là không gian các vectơ mà $H$ giữ cố định.
:::

::: proof
*Ánh xạ $S_\ell$.* Hàm $F = S_\ell v$ liên tục, và $F(gh) = \ell(h^{-1}g^{-1}v) = h^{-1}F(g)$. Hơn nữa, $(S_\ell(av))(g) = \ell(g^{-1}av) = (S_\ell v)(a^{-1}g)$. Vậy $S_\ell$ là một $G$-ánh xạ vào $\operatorname{Ind}_H^G E$. Vì $\ell(v) = (S_\ell v)(e)$, ánh xạ $\ell \mapsto S_\ell$ là đơn ánh.

*Mỗi $G$-ánh xạ có các giá trị liên tục.* Cho $S \colon V \to \operatorname{Ind}_H^G E$ là một $G$-ánh xạ. Trung bình $\int \overline{\chi_V(a)}\,av \, da$ là $v/d_V$, vì theo bổ đề Schur nó là $cv$ với $c \, d_V = \int |\chi_V|^2 dg = 1$. Áp dụng $S$, ta được $Sv = d_V\int \overline{\chi_V(a)}\,L_a(Sv) \, da = d_V \, \overline{\chi_V} * Sv$, với mỗi tọa độ của $Sv$ trong $E$. Theo định lý Fubini, tích phân bằng tích chập hầu khắp nơi. Theo @prop:pewe-convolution, tích chập là một hàm liên tục. Vậy từ đây $Sv$ là hàm liên tục này. Hệ thức $(Sv)(gh) = h^{-1}(Sv)(g)$ đúng với hầu hết mọi $g$, và do tính liên tục, nó đúng với mọi $g$.

*Mỗi $G$-ánh xạ là một $S_\ell$ nào đó.* Cho $\ell(v) = (Sv)(e)$. Khi đó $\ell(hv) = (L_hSv)(e) = (Sv)(h^{-1}) = h\,\ell(v)$, nên $\ell$ là một $H$-ánh xạ. Và $(Sv)(g) = (L_{g^{-1}}Sv)(e) = (S(g^{-1}v))(e) = \ell(g^{-1}v)$.

*Bội.* Bội là $\dim\operatorname{Hom}_G(V, \operatorname{Ind}_H^G E)$ theo @thm:pewe-unitary. Với $E = \mathbb{C}$, không gian $\operatorname{Hom}_H(V, \mathbb{C})$ gồm các dạng $v \mapsto \langle w, v \rangle$ với $w \in V^H$.
:::

## Mặt cầu và không gian xạ ảnh

::: example ex:pewe-sphere (Mặt cầu $S^2$)
Theo @eq:pewe-chi, các phép xoay góc $\theta$ quanh trục $z$ tác động lên $V_{2l}$ với các trị riêng $e^{ij\theta}$ với $j = -l, \dots, l$, mỗi trị riêng một lần. Vậy $V_{2l}^{SO(2)}$ có số chiều $1$ (@fig:pewe-frobenius), và
$$ L^2(S^2) = \bigoplus_{l=0}^\infty \mathcal{H}_l , \qquad \mathcal{H}_l \cong V_{2l} , \quad \dim\mathcal{H}_l = 2l + 1 . $$ {#eq:pewe-sphere}
Mỗi số chiều lẻ xuất hiện đúng một lần. Theo @thm:sutw-harmonics, đây là các đa thức điều hòa bậc $l$.

Cho $E_s = \mathbb{C}$ với tác động của $SO(2)$ bởi $e^{is\theta}$, $s \in \mathbb{Z}$. Khi đó $V_{2l}$ xuất hiện một lần nếu $l \ge |s|$ và không xuất hiện nếu $l < |s|$. Với $E = E_1 \oplus E_{-1}$, các lát cắt là các trường vectơ tiếp xúc của $S^2$ với hệ số phức, vì một phép xoay tác động lên $T_{\mathbf{e}_3}S^2$ bởi chính phép xoay đó. Vậy trong các trường này, mỗi $V_{2l}$ với $l \ge 1$ xuất hiện hai lần, và $V_0$ không xuất hiện: không có trường nào khác $0$ bất biến dưới mọi phép quay.
:::

::: figure fig:pewe-frobenius {fig=g12-pewe-frobenius width=1.0}
Luật thuận nghịch Frobenius với $S^2$. Bên trái: các trọng của $V_4$ với các phép xoay quanh trục $z$, ở đó chỉ trọng $0$ ứng với một vectơ cố định $v_0$. Bên phải: hàm mà $v_0$ cho trên mặt cầu. Hàm đó là $P_2(z)$, dương trên phần tô bóng.
:::

::: example ex:pewe-projective (Không gian xạ ảnh)
Mặt phẳng xạ ảnh $\mathbb{RP}^2$ là $SO(3)/O(2)$, ở đó $O(2)$ là nhóm các phép quay biến trục $z$, xem như một đường thẳng, thành chính nó. Các hàm trên $\mathbb{RP}^2$ là các hàm chẵn trên $S^2$. Các đa thức trong $\mathcal{H}_l$ chẵn hay lẻ tùy theo $l$ chẵn hay lẻ. Vậy $L^2(\mathbb{RP}^2)$ có các phần với số chiều $1, 5, 9, 13, \dots$.

Với $\mathbb{CP}^2 = SU(3)/U(2)$, các phần có số chiều $1, 8, 27, 64, 125, \dots$, tức là các số $(k + 1)^3$ (@fig:pewe-projective). @exr:pewe-cp2 chứng minh điều này.
:::

::: figure fig:pewe-projective {fig=g12-pewe-projective width=0.85}
Số chiều của các phần bất khả quy của $L^2(\mathbb{CP}^2)$ dưới $SU(3)$. Phần thứ $k$ được vẽ thành một hình lập phương gồm $(k + 1)^3$ hình lập phương nhỏ, với $k = 0, 1, 2, 3$.
:::

## Tính các phần

Với $f \in L^2(S^2)$, phép chiếu trong @thm:pewe-plancherel trở thành một tích phân trên mặt cầu. Cho $v_0 \in V_{2l}$ là một vectơ đơn vị mà $SO(2)$ giữ cố định. Vì $f(gh) = f(g)$, ta có thể thay $\chi_{2l}(x^{-1}g)$ trong $f * \chi_{2l}$ bằng trung bình của nó trên các phép thế $x \to xh$. Trung bình của $h^{-1}$ trên $V_{2l}$ là phép chiếu lên $\mathbb{C}v_0$, nên trung bình này là $\langle v_0, x^{-1}gv_0 \rangle$. Viết $x^{-1}g$ thành tích của một phép xoay quanh trục $z$, một phép xoay góc $\beta$ quanh trục $y$ và một phép xoay quanh trục $z$ (@sec:sutw-wigner). Hai phép xoay ngoài cùng giữ cố định $v_0$. Vậy theo @prop:sutw-middle, trung bình là $P_l(\cos\beta)$, ở đó $\beta$ là góc giữa $x\mathbf{e}_3$ và $g\mathbf{e}_3$, còn $P_l$ là đa thức Legendre. Vậy phần $f_l \in \mathcal{H}_l$ của $f$ là
$$ f_l(p) = (2l + 1)\int_{S^2} f(q)\,P_l(\langle p, q \rangle) \, d\sigma(q) , $$ {#eq:pewe-sphere-part}
ở đó $\sigma$ là diện tích chia cho $4\pi$.

::: algorithm alg:pewe-fourier (Hệ số Fourier với $SO(3)$ và $S^2$)
**Đầu vào:** một hàm lớp trên $SO(3)$ cho dưới dạng một hàm $f$ của góc, hoặc một hàm $f$ trên $S^2$; một bậc. **Đầu ra:** các hệ số $c_l = \langle \chi_{2l}, f \rangle$, hoặc giá trị $f_l(p)$ tại một điểm $p$.

1. Với một hàm lớp, dùng $c_l = \frac1\pi\int_0^\pi f(\theta)\,(\cos l\theta - \cos(l + 1)\theta) \, d\theta$, như trong @ex:pewe-angle, với công thức Simpson. Đây là hàm `ClassCoefficients` của gói.
2. Với một hàm trên $S^2$, tính trung bình của $f(q)\,P_l(\langle p, q \rangle)$ trên $64$ điểm của mỗi đường tròn ở độ cao $z$.
3. Lấy tích phân của trung bình này theo $z \in [-1, 1]$ bằng công thức Simpson, và nhân với $\frac12(2l + 1)$. Theo Archimedes, $z$ có phân phối đều đối với $\sigma$.
:::

```go file=examples/G12/peterweyl/fourier.go region=sphere
func SpherePart(f func([3]float64) float64, l int, x [3]float64) float64 {
    const m = 64
    circle := func(z float64) float64 { // the mean at the height z
        r, s := math.Sqrt(math.Max(0, 1-z*z)), 0.0
        for j := range m {
            phi := 2 * math.Pi * float64(j) / m
            y := [3]float64{r * math.Cos(phi), r * math.Sin(phi), z}
            s += f(y) * Legendre(l, x[0]*y[0]+x[1]*y[1]+x[2]*y[2])
        }
        return s / m
    }
    return float64(2*l+1) / 2 * simpson(circle, -1, 1, 400)
}
```

::: example ex:pewe-lamp (Một quả bóng trắng dưới một ngọn đèn)
Một ngọn đèn ở xa phía trên một quả bóng trắng cho độ sáng $f = \max(0, z)$. Chương trình tìm được các phần $f_0 = \frac14$, $f_1 = \frac12z$, $f_2 = \frac5{16}P_2(z)$, $f_3 = 0$ và $f_4 = -\frac3{32}P_4(z)$. Bình phương của $P_l(z)$ có trung bình $1/(2l + 1)$. Vậy $f_0 + f_1 + f_2$ có bình phương chuẩn $\frac1{16} + \frac1{12} + \frac5{256} = \frac{127}{768}$. Với $f$, nó là $\frac16$. Vậy chín tọa độ giữ $\frac{127}{128}$ của bình phương chuẩn, hay $99.2\%$.
:::

::: check chk:pewe-frobenius
1. Những $V_m$ nào xuất hiện trong $L^2(SU(2)/T)$ với nhóm con đường chéo $T$, và bao nhiêu lần?
2. Cho $H = \{e\}$. Định lý nói gì về $L^2(G)$?
3. $V_{2l}$ xuất hiện bao nhiêu lần trong $L^2(SO(3)/D)$, ở đó $D$ có bốn phần tử: phần tử đơn vị và các phép xoay nửa vòng quanh ba trục?
:::
