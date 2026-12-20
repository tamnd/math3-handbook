---
title: "Định lý Mordell yếu khi có một điểm cấp 2"
source: content/T4-elliptic-curves/04-mordell/05-mord-weak.md
source_hash: "03ad4e60"
translator: agent
reviewed_by: ""
---

Tính hữu hạn của $E(\mathbb{Q})/2E(\mathbb{Q})$ với mọi đường cong eliptic $E$ trên $\mathbb{Q}$ là **định lý Mordell yếu**. Mục này chứng minh nó khi $E$ có một điểm hữu tỉ cấp 2. Công cụ là một cặp ánh xạ giữa $E$ và một đường cong thứ hai, mỗi ánh xạ gánh một nửa công việc của phép nhân với 2.

## Đường cong và đường cong đi cặp

Cho $T = (x_T, 0)$ là một điểm hữu tỉ cấp 2 trên mô hình @eq:mord-integral. Phép tịnh tiến $x \mapsto x + x_T$ đưa $T$ về $(0, 0)$ và giữ các hệ số nguyên, vì $x_T$ là một nghiệm hữu tỉ của đa thức bậc ba monic hệ số nguyên $f$, do đó là một số nguyên. Vậy ta có thể giả sử $E$ là
$$ y^2 = x^3 + ax^2 + bx , \qquad b(a^2 - 4b) \neq 0 , $$ {#eq:mord-two-torsion}
với $T = (0, 0)$. Biệt thức của nó là $\Delta = 16b^2(a^2 - 4b)$. Đường cong đi cặp là
$$ \bar{E} : \ y^2 = x^3 + \bar{a}x^2 + \bar{b}x , \qquad \bar{a} = -2a , \quad \bar{b} = a^2 - 4b . $$
Nó có cùng dạng, với $\bar{T} = (0, 0)$ và $\bar{a}^2 - 4\bar{b} = 16b$. Vậy $\bar{b}(\bar{a}^2 - 4\bar{b}) \neq 0$, và $\bar{E}$ là một đường cong eliptic.

::: proposition prop:mord-two-isogeny (Đẳng giống bậc 2 và đẳng giống đối ngẫu)
Cho $K$ là một trường có đặc số khác 2, và cho $E$ và $\bar{E}$ như trên, với $a, b \in K$. Định nghĩa $\phi : E(K) \to \bar{E}(K)$ và $\psi : \bar{E}(K) \to E(K)$ bởi $\phi(O) = \phi(T) = \bar{O}$, $\psi(\bar{O}) = \psi(\bar{T}) = O$, và trong các trường hợp còn lại
$$ \phi(x, y) = \Bigl(\frac{y^2}{x^2}, \frac{y(x^2 - b)}{x^2}\Bigr) , \qquad \psi(\bar{x}, \bar{y}) = \Bigl(\frac{\bar{y}^2}{4\bar{x}^2}, \frac{\bar{y}(\bar{x}^2 - \bar{b})}{8\bar{x}^2}\Bigr) . $$
Khi đó:

(a) $\phi$ và $\psi$ là các đồng cấu nhóm;

(b) $\psi \circ \phi$ là phép nhân với 2 trên $E(K)$, và $\phi \circ \psi$ là phép nhân với 2 trên $\bar{E}(K)$;

(c) $\ker \phi = \{O, T\}$ và $\ker \psi = \{\bar{O}, \bar{T}\}$.
:::

::: proof
Điểm afin duy nhất có $x = 0$ là $T$, nên các công thức có nghĩa. Đặt $\bar{x} = y^2/x^2 = x + a + b/x$. Khi đó
$$ (\bar{x} - a)^2 - 4b = \Bigl(x - \frac{b}{x}\Bigr)^2 = \frac{(x^2 - b)^2}{x^2} , $$
và $\bar{x}^3 + \bar{a}\bar{x}^2 + \bar{b}\bar{x} = \bar{x}((\bar{x} - a)^2 - 4b) = y^2(x^2 - b)^2/x^4$. Đây là $\bar{y}^2$, nên $\phi(P)$ nằm trên $\bar{E}$.

*Phần (c).* Một điểm afin $P \neq T$ đi tới một điểm afin, nên $\ker \phi = \{O, T\}$. Điều tương tự đúng với $\psi$.

*Phần (a) cho $\phi$.* Theo @exr:glaw-collinear-sum, chỉ cần chứng tỏ $\phi(P_1) + \phi(P_2) + \phi(P_3) = \bar{O}$ mỗi khi $P_1$, $P_2$, $P_3$ là ba điểm của một đường thẳng, tính cả bội. Có ba trường hợp.

(i) Các đường thẳng qua $O$. Chúng cho $P + (-P) + O$ và $O + O + O$. Ánh xạ $\phi$ là lẻ, vì $\bar{x}$ chẵn theo $y$ và $\bar{y}$ lẻ. Vậy $\phi(-P) = -\phi(P)$.

(ii) Các đường thẳng $y = \lambda x$ qua $T$. Hai điểm còn lại thỏa mãn $x^2 + (a - \lambda^2)x + b = 0$, nên $x_1x_2 = b$, và cả hai đều có $\bar{x} = \lambda^2$. Vì $\bar{y} = (y/x)(x - b/x) = \lambda(x_1 - x_2)$ tại điểm thứ nhất, ta có $\phi(P_2) = -\phi(P_1)$.

(iii) Các đường thẳng $y = \lambda x + \nu$ với $\nu \neq 0$. Các $x_i$ là nghiệm của
$$ x^3 + (a - \lambda^2)x^2 + (b - 2\lambda\nu)x - \nu^2 , $$
nên $x_1x_2x_3 = \nu^2 \neq 0$. Đặt $u_i = y_i/x_i = \lambda + \nu/x_i$. Thế $x = \nu/(u - \lambda)$ cho thấy các $u_i$ là nghiệm của
$$ g(u) = \nu u^3 - (b + \lambda\nu)u^2 + (2b\lambda - a\nu)u + (a\lambda\nu - b\lambda^2 - \nu^2) . $$
Bây giờ $\phi(P_i) = (u_i^2, u_i(x_i - b/x_i))$. Đặt $\bar{\lambda} = (\lambda\nu - b)/\nu$ và $\bar{\nu} = (\nu^2 - a\lambda\nu + b\lambda^2)/\nu$. Dùng $g(u_i) = 0$, một phép tính cho $u_i(x_i - b/x_i) = \bar{\lambda}u_i^2 + \bar{\nu}$. Vậy ba điểm $\phi(P_i)$ nằm trên đường thẳng $\bar{y} = \bar{\lambda}\bar{x} + \bar{\nu}$. Các tọa độ $\bar{x}$ của chúng là các nghiệm của $G(\bar{x}) = \bar{x}^3 + \bar{a}\bar{x}^2 + \bar{b}\bar{x} - (\bar{\lambda}\bar{x} + \bar{\nu})^2$, tính cả bội, vì
$$ \nu^2\,G(u^2) = -g(u)\,g(-u) = \nu^2 \prod_i (u^2 - u_i^2) . $$
Vậy các $\phi(P_i)$ là ba điểm của một đường thẳng trên $\bar{E}$, và tổng của chúng là $\bar{O}$.

*Phần (a) cho $\psi$.* Áp dụng cách dựng trên cho $\bar{E}$. Nó cho một ánh xạ tới $y^2 = x^3 + 4ax^2 + 16bx$, và phép đổi biến chấp nhận được $(x, y) \mapsto (x/4, y/8)$ đưa đường cong này về $E$. Ánh xạ hợp là $\psi$, một hợp của các đồng cấu.

*Phần (b).* Phép nhân đôi trên @eq:mord-two-torsion cho $x(2P) = (x^2 - b)^2/(4y^2)$, theo công thức tiếp tuyến. Các công thức cũng cho $x(\psi(\phi(P))) = \bar{y}^2/(4\bar{x}^2) = (x^2 - b)^2/(4y^2)$. Các tọa độ $y$ cũng bằng nhau: cả hai đều bằng
$$ \frac{(x^2 - b)(x^4 + 2ax^3 + 6bx^2 + 2abx + b^2)}{8y^3} $$
sau khi dùng $y^2 = x^3 + ax^2 + bx$. Các điểm $O$, $T$ và các điểm có $y = 0$ đi tới $O$ ở cả hai vế. Cùng phép tính trên $\bar{E}$ cho $\phi \circ \psi = 2$.
:::

Ánh xạ $\phi$ là *đẳng giống bậc 2* của $E$, và $\psi$ là đẳng giống đối ngẫu của nó. Chương 5 dùng chúng để tính hạng, và Chương 9 đặt chúng vào lý thuyết tổng quát của các đẳng giống (@fig:mord-isogeny).

::: figure fig:mord-isogeny {fig=t4-mord-isogeny width=0.95}
Đẳng giống bậc 2 $\phi$ từ $E : y^2 = x^3 - x$ tới $\bar{E} : y^2 = x^3 + 4x$, và đẳng giống đối ngẫu $\psi$ theo chiều ngược lại, trên các điểm thực. Điểm $P = (2, \sqrt{6})$ đi tới $\phi(P) = (\tfrac32, \tfrac54\sqrt{6})$, và $\psi$ đưa nó về $2P$, với $x = \tfrac{25}{24}$. Ánh xạ $\phi$ gửi $T = (0, 0)$ tới $\bar{O}$, và $\psi$ gửi $\bar{T}$ tới $O$.
:::

## Ánh xạ vào các lớp bình phương

Ký hiệu $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$ là nhóm các số hữu tỉ khác không theo môđulô các bình phương. Mỗi lớp chứa đúng một số nguyên không có ước chính phương, nên các lớp là $\pm 1, \pm 2, \pm 3, \pm 5, \pm 6, \dots$. Mỗi phần tử có cấp 1 hoặc 2.

::: proposition prop:mord-alpha-hom (Ánh xạ alpha)
Cho $E$ là @eq:mord-two-torsion trên $\mathbb{Q}$, và cho $\Gamma = E(\mathbb{Q})$ và $\bar{\Gamma} = \bar{E}(\mathbb{Q})$. Định nghĩa $\alpha : \Gamma \to \mathbb{Q}^\times/\mathbb{Q}^{\times 2}$ bởi
$$ \alpha(O) = 1 , \qquad \alpha(T) = b , \qquad \alpha(x, y) = x \quad \text{for } x \neq 0 , $$
mỗi giá trị lấy theo môđulô các bình phương. Khi đó $\alpha$ là một đồng cấu, và hạt nhân của nó là $\psi(\bar{\Gamma})$.
:::

::: proof
Các lớp theo môđulô các bình phương có cấp 1 hoặc 2, và $\alpha(-P) = \alpha(P)$. Vậy theo @exr:glaw-collinear-sum, chỉ cần chứng tỏ $\alpha(P_1)\alpha(P_2)\alpha(P_3) = 1$ với ba điểm của một đường thẳng. Các đường thẳng qua $O$ cho $P, -P, O$ với tích $x^2$, hoặc $T, T, O$ với tích $b^2$. Một đường thẳng $y = \lambda x$ cắt $E$ thêm tại hai điểm với $x_1x_2 = b \neq 0$, nên tích là $b \cdot b$. Một đường thẳng $y = \lambda x + \nu$ với $\nu \neq 0$ không đi qua $T$, và $x_1x_2x_3 = \nu^2$. Trong mọi trường hợp, tích là một bình phương.

Về hạt nhân, $\psi(\bar{x}, \bar{y})$ có tọa độ thứ nhất là $(\bar{y}/2\bar{x})^2$, một bình phương. Nó bằng $T$ chỉ khi $\bar{y} = 0$ và $\bar{x}^2 + \bar{a}\bar{x} + \bar{b} = 0$, phương trình có biệt thức $16b$, nên khi đó $b$ là một bình phương. Ngược lại, giả sử $\alpha(P) = 1$. Nếu $P = T$, thì $b = w^2$ và $\psi(a + 2w, 0) = T$. Nếu $P = (x, y)$ với $x = w^2$ và $w \neq 0$, đặt
$$ \bar{x} = 2w^2 + a + \frac{2y}{w} , \qquad \bar{y} = 2w\bar{x} . $$
Một phép tính với $y^2 = x^3 + ax^2 + bx$ cho thấy $(\bar{x}, \bar{y})$ nằm trên $\bar{E}$ và $\psi(\bar{x}, \bar{y}) = (x, y)$. Ở đây $\bar{x} \neq 0$, vì $\bar{x} = 0$ sẽ buộc $a^2 = 4b$.
:::

Cùng cách dựng trên $\bar{E}$ cho $\bar{\alpha} : \bar{\Gamma} \to \mathbb{Q}^\times/\mathbb{Q}^{\times 2}$, với hạt nhân $\phi(\Gamma)$.

::: proposition prop:mord-alpha-image (Ảnh của alpha)
Trong @prop:mord-alpha-hom, lấy $a, b \in \mathbb{Z}$. Mỗi lớp trong $\alpha(\Gamma)$ là $d$ theo môđulô các bình phương, với $d$ là một số nguyên không có ước chính phương chia hết $b$, mang dấu bất kỳ. Vậy $\alpha(\Gamma)$ có nhiều nhất $2^{k + 1}$ phần tử, trong đó $k$ là số các số nguyên tố chia hết $b$.
:::

::: proof
Với $O$ và $T$ điều này đúng. Cho $P = (x, y)$ với $x \neq 0$, và viết $x = m/e^2$ và $y = n/e^3$ theo @lem:mord-shape. Lớp của $x$ là lớp của $m$, nên cho $d$ là phần không có ước chính phương của $m$, với $m = dM^2$. Nhân phương trình với $e^6$ ta được
$$ n^2 = m(m^2 + ame^2 + be^4) . $$
Cho $p$ là một số nguyên tố chia hết $d$ nhưng không chia hết $b$. Khi đó $p$ chia hết $m$ với số mũ lẻ và không chia hết $e$. Vậy $p$ không chia hết $m^2 + ame^2 + be^4 \equiv be^4$ theo môđulô $p$. Khi đó số mũ của $p$ trong $n^2$ là lẻ, điều này không thể xảy ra. Vậy mọi ước nguyên tố của $d$ đều chia hết $b$.
:::

Chứng minh cũng chỉ ra cách tìm ảnh. Với mỗi ứng viên $d$, đặt $m = dM^2$. Khi đó phương trình trở thành
$$ N^2 = dM^4 + aM^2e^2 + \frac{b}{d}e^4 , $$ {#eq:mord-quartic}
và một nghiệm nguyên với $M \neq 0$, $e > 0$ cho điểm $(dM^2/e^2, dMN/e^3)$ với $\alpha = d$.

::: algorithm alg:mord-alpha (Ảnh của alpha bằng cách tìm kiếm)
Đầu vào: các số nguyên $a$, $b$ với $b(a^2 - 4b) \neq 0$, và một cận tìm kiếm $B$.
1. $\text{hit} \gets \{1, b\}$ theo môđulô các bình phương, các lớp của $O$ và $T$
2. với mỗi ước không có ước chính phương $d > 0$ của $b$ và mỗi dấu $\pm d$:
3. với $1 \leq M, e \leq B$: nếu @eq:mord-quartic có một số nguyên $N$, thêm $d$ vào hit
4. trả về hit
:::

Một ứng viên mà phép tìm kiếm bỏ sót vẫn có thể nằm trong ảnh, với một điểm vượt quá cận. Chương 5 thêm các phép thử địa phương để chứng minh rằng một số ứng viên không nằm trong ảnh.

```go file=examples/T4/height/alpha.go region=alpha
// Image finds the classes d among the candidates that alpha hits, by the
// points O, T and a search for N^2 = d M^4 + a M^2 e^2 + (b/d) e^4 with
// 1 <= M, e <= bound, which gives the point (d M^2/e^2, d M N/e^3).
func Image(E *ellcurve.Curve[*big.Rat], bound int64) ([]int64, error) {
    a, b, err := TwoIsogenyForm(E)
    if err != nil {
        return nil, err
    }
    hit := []int64{1, Squarefree(big.NewRat(b, 1))}
    for _, d := range Candidates(b) {
        for M := int64(1); M <= bound && !slices.Contains(hit, d); M++ {
            for e := int64(1); e <= bound; e++ {
                N2 := d*M*M*M*M + a*M*M*e*e + (b/d)*e*e*e*e
                if N := isqrt(N2); N >= 0 && N*N == N2 {
                    hit = append(hit, d)
                    break
                }
            }
        }
    }
    slices.Sort(hit)
    return slices.Compact(hit), nil
}
```

## Định lý yếu và công thức chỉ số

::: theorem thm:mord-weak (Định lý Mordell yếu khi có một điểm cấp 2)
Cho $E$ là @eq:mord-two-torsion với $a, b \in \mathbb{Z}$. Khi đó $E(\mathbb{Q})/2E(\mathbb{Q})$ hữu hạn, và
$$ [\Gamma : 2\Gamma] \leq |\alpha(\Gamma)|\,|\bar{\alpha}(\bar{\Gamma})| . $$
:::

::: proof
Vì $\psi(\phi(P)) = 2P$, ta có $2\Gamma = \psi(\phi(\Gamma)) \subseteq \psi(\bar{\Gamma}) \subseteq \Gamma$, nên $[\Gamma : 2\Gamma] = [\Gamma : \psi(\bar{\Gamma})]\,[\psi(\bar{\Gamma}) : \psi(\phi(\Gamma))]$. Thừa số thứ nhất là $|\alpha(\Gamma)|$, theo @prop:mord-alpha-hom và định lý đẳng cấu. Ánh xạ $\psi$ gửi $\bar{\Gamma}$ lên $\psi(\bar{\Gamma})$ và $\phi(\Gamma)$ lên $2\Gamma$, nên thừa số thứ hai nhiều nhất là $[\bar{\Gamma} : \phi(\Gamma)] = |\bar{\alpha}(\bar{\Gamma})|$. Cả hai ảnh đều hữu hạn theo @prop:mord-alpha-image.
:::

Bây giờ định lý Mordell đúng với mọi đường cong trên $\mathbb{Q}$ có một điểm hữu tỉ cấp 2. Đưa đường cong về dạng @eq:mord-two-torsion. Độ cao ngây thơ có các tính chất (a) đến (c) của @thm:mord-descent theo @prop:mord-finite-height và @thm:mord-height-lemmas, và @thm:mord-weak cho (d).

Cận của @thm:mord-weak mất một thừa số, và phép đếm chính xác lấy lại thừa số đó. Ký hiệu $\Gamma[2]$ là tập các điểm $P$ có $2P = O$.

::: proposition prop:mord-index-formula (Công thức chỉ số)
Cho $E$ là @eq:mord-two-torsion với $a, b \in \mathbb{Z}$, có hạng $r$. Đặt $\varepsilon = 1$ nếu $a^2 - 4b$ là một bình phương và $\varepsilon = 2$ trong trường hợp ngược lại. Khi đó
$$ [\Gamma : 2\Gamma] = \frac{|\alpha(\Gamma)|\,|\bar{\alpha}(\bar{\Gamma})|}{\varepsilon} , \qquad 2^r = \frac{|\alpha(\Gamma)|\,|\bar{\alpha}(\bar{\Gamma})|}{4} . $$
:::

::: proof
Như trong chứng minh của @thm:mord-weak, $[\Gamma : 2\Gamma] = |\alpha(\Gamma)|\,[\psi(\bar{\Gamma}) : \psi(\phi(\Gamma))]$. Ánh xạ $\bar{\Gamma} \to \psi(\bar{\Gamma})/\psi(\phi(\Gamma))$ là toàn ánh, với hạt nhân $\phi(\Gamma) + \{\bar{O}, \bar{T}\}$. Vậy thừa số thứ hai là $|\bar{\alpha}(\bar{\Gamma})|$ chia cho 1 hoặc 2, tùy theo $\bar{T}$ có nằm trong $\phi(\Gamma)$ hay không. Bây giờ $\bar{T} = \phi(x, 0)$ với một nghiệm hữu tỉ $x \neq 0$ của $x^2 + ax + b$, nghiệm này tồn tại đúng khi $a^2 - 4b$ là một bình phương. Điều này cho công thức thứ nhất.

Với công thức thứ hai, viết $\Gamma \cong \mathbb{Z}^r \times F$ với $F$ hữu hạn. Khi đó $\Gamma/2\Gamma \cong (\mathbb{Z}/2\mathbb{Z})^r \times F/2F$. Trên nhóm hữu hạn $F$, hạt nhân và đối hạt nhân của phép nhân với 2 có cùng cỡ, nên $|F/2F| = |\Gamma[2]|$. Các điểm cấp 2 là $T$ và các điểm ứng với nghiệm của $x^2 + ax + b$, nên $|\Gamma[2]| = 4/\varepsilon$. Do đó $2^r \cdot 4/\varepsilon = |\alpha(\Gamma)|\,|\bar{\alpha}(\bar{\Gamma})|/\varepsilon$.
:::

::: example ex:mord-x3-minus-2x (Một đường cong có hạng 1)
Lấy $y^2 = x^3 - 2x$, nên $a = 0$ và $b = -2$. Các ứng viên cho $\alpha$ là $\pm 1$ và $\pm 2$. Cả bốn đều xuất hiện: $\alpha(T) = -2$, $\alpha(-1, 1) = -1$ và $\alpha(2, 2) = 2$. Đường cong đi cặp là $\bar{E} : y^2 = x^3 + 8x$. Với $\bar{x} < 0$, giá trị $\bar{x}(\bar{x}^2 + 8)$ âm và không thể là $\bar{y}^2$, nên các lớp $-1$ và $-2$ bị bỏ lỡ. Lớp $\bar{\alpha}(\bar{T}) = 8 = 2$ được đạt tới. Vậy $|\alpha(\Gamma)| = 4$, $|\bar{\alpha}(\bar{\Gamma})| = 2$, và $2^r = 4 \cdot 2/4 = 2$. Hạng bằng 1.
:::

Ở đây $a^2 - 4b = 8$ không phải là một bình phương, nên $\varepsilon = 2$ và $[\Gamma : 2\Gamma] = 8/2 = 4$. Ảnh của $\alpha$ trên $y^2 = x^3 - x$ được vẽ trong @fig:mord-alpha.

::: figure fig:mord-alpha {fig=t4-mord-alpha width=0.9}
Ánh xạ $\alpha$ trên $y^2 = x^3 - x$. Bốn điểm hữu tỉ $O$, $(0, 0)$, $(1, 0)$ và $(-1, 0)$ đi tới các lớp $1$ và $-1$. Các ứng viên là các lớp của các ước $\pm 1$ của $b = -1$, và các lớp khác, như $\pm 2$ và $\pm 3$, không thể được đạt tới.
:::

::: check chk:mord-weak
1. Tính $\phi(-1, 1)$ trên $y^2 = x^3 - 2x$, và kiểm tra rằng nó nằm trên $\bar{E}$.
2. Liệt kê các ứng viên cho $\alpha$ khi $b = 6$.
3. Trên $y^2 = x^3 - 2x$, tại sao $\alpha(2, 2)\,\alpha(-1, 1) = \alpha(T)$?
:::
