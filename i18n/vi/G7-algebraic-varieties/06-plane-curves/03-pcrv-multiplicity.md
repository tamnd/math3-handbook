---
title: "Bội và tiếp tuyến"
source: content/G7-algebraic-varieties/06-plane-curves/03-pcrv-multiplicity.md
source_hash: "d0445c7c"
translator: agent
reviewed_by: ""
---


## Phần thấp nhất

Đường cong $y^2 = x^3 - 3x + 2$ chứa điểm $(1, 0)$. Ta dời điểm này về gốc tọa độ. Với $f = y^2 - x^3 + 3x - 2$ ta được
$$ f(1 + x, y) = y^2 - (1 + x)^3 + 3(1 + x) - 2 = y^2 - 3x^2 - x^3 . $$
Các số hạng có bậc thấp nhất là $y^2 - 3x^2$. Vậy nếu $\operatorname{char} k \ne 2, 3$, ta chờ đợi hai tiếp tuyến với hệ số góc $\pm\sqrt{3}$.

::: definition def:pcrv-multiplicity (Bội và các tiếp tuyến)
Cho $f \in k[x, y]$ khác không và $p = (a, b) \in \mathbb{A}^2$. Sắp các số hạng của $f(a + x, b + y)$ theo bậc:
$$ f(a + x, b + y) = f_m(x, y) + f_{m + 1}(x, y) + \cdots , \qquad f_m \ne 0 , $$
trong đó $f_j$ là $0$ hoặc là một dạng bậc $j$. Số $m_p(f) = m$ là **bội của một điểm trên đường cong**, ở đây là của $p$ trên đường cong $f = 0$, và $f_m$ là *phần thấp nhất* của $f$ tại $p$. Nếu $m \ge 1$ thì $f_m$ là một tích của $m$ dạng tuyến tính $\ell_1, \dots, \ell_m$. Mỗi đường thẳng $\ell_i(x - a, y - b) = 0$ là một **tiếp tuyến của đường cong tại một điểm**, ở đây là của $f = 0$ tại $p$. Số các $\ell_i$ xác định đường thẳng này là *bội của tiếp tuyến*.

Cho $F$ là một dạng khác không trong $k[x, y, z]$ và $p \in \mathbb{P}^2$. Khi đó $m_p(F)$ và các tiếp tuyến của $F$ tại $p$ là bội và các tiếp tuyến của một khử thuần nhất hóa của $F$ trong một phần afin chứa $p$.
:::

::: lean def:pcrv-multiplicity
:::

Phân tích của $f_m$ tồn tại vì $k$ đóng đại số (@prop:pvar-line-hypersurface). Định nghĩa có nghĩa với mọi $f$ khác không, kể cả khi có nhân tử bội. Ta có $m_p(f) = 0$ khi và chỉ khi $f(p) \ne 0$. Phần thứ hai cần một chứng minh, vì $p$ nằm trong nhiều hơn một phần afin (@prop:pcrv-invariant).

Một điểm có $m_p(F) = 1$, $2$, $3$ được gọi là một điểm *đơn*, một điểm *kép*, một điểm *bội ba*. Một điểm đơn có một tiếp tuyến.

::: definition def:pcrv-ordinary (Điểm bội thường)
Cho $m \ge 2$. Một điểm $p$ với $m_p(F) = m$ là một **điểm bội thường** của $F$ nếu $F$ có $m$ tiếp tuyến khác nhau tại $p$. Một điểm kép thường còn được gọi là một *điểm nút*.
:::

::: lean def:pcrv-ordinary
:::

::: example ex:pcrv-lemniscate (Đường lemniscate)
Cho $\operatorname{char} k \ne 2$ và $f = (x^2 + y^2)^2 - x^2 + y^2$. Phần thấp nhất tại gốc tọa độ là $y^2 - x^2 = (y - x)(y + x)$. Vậy gốc tọa độ là một điểm nút với các tiếp tuyến $y = x$ và $y = -x$.

Trên đường thẳng $z = 0$ của $F = (x^2 + y^2)^2 - x^2z^2 + y^2z^2$ ta có $x^2 + y^2 = 0$. Trong phần afin $x = 1$ đặt $y = i + u$ với $i^2 = -1$. Khi đó $1 + y^2 = 2iu + u^2$, và phần thấp nhất là $-4u^2 - 2z^2$. Vậy $[1 : i : 0]$ cũng là một điểm nút, và tương tự với $[1 : -i : 0]$. Hình thực cho thấy một điểm nút trong số ba.
:::

::: example ex:pcrv-trefoil (Ba tiếp tuyến)
Cho $\operatorname{char} k \ne 2, 3$ và $f = (x^2 + y^2)^2 + 3x^2y - y^3$. Phần thấp nhất tại gốc tọa độ là
$$ 3x^2y - y^3 = y\,(\sqrt{3}\,x - y)(\sqrt{3}\,x + y) . $$
Gốc tọa độ là một điểm bội ba thường với các tiếp tuyến $y = 0$, $y = \sqrt{3}\,x$ và $y = -\sqrt{3}\,x$ (@fig:pcrv-trefoil).
:::

::: figure fig:pcrv-trefoil {fig=g7-pcrv-trefoil width=0.55}
Đường cong $(x^2 + y^2)^2 + 3x^2y = y^3$ và ba tiếp tuyến của nó tại điểm bội ba.
:::

## Tính độc lập với tọa độ

::: proposition prop:pcrv-invariant (Bội và tọa độ) {lean="none: the Lean files state the multiplicity in one affine piece, but the independence of the piece and of the coordinates needs the multiplicity under linear changes of variables, which Mathlib does not have"}
Cho $F \in S$ là một dạng khác không và $p \in \mathbb{P}^2$.

1. Số $m_p(F)$ và các tiếp tuyến tại $p$ cùng với bội của chúng không phụ thuộc vào phần afin được dùng để tính chúng.
2. Cho $T$ là một phép đổi tọa độ của $\mathbb{P}^2$, cho bởi một ma trận $A$. Khi đó $m_p(F \circ A) = m_{T(p)}(F)$, và $T$ đưa các tiếp tuyến của $F \circ A$ tại $p$ đến các tiếp tuyến của $F$ tại $T(p)$, cùng với bội của chúng.
3. Cho $f \in k[x, y]$ khác không với phần thấp nhất $f_m$ tại gốc tọa độ. Cho $X, Y \in k[[x, y]]$ là các chuỗi lũy thừa không có số hạng hằng mà các phần tuyến tính $X_1, Y_1$ độc lập tuyến tính. Khi đó phần thấp nhất của chuỗi lũy thừa $f(X, Y)$ là $f_m(X_1, Y_1)$. Nói riêng $f(X, Y)$ có cấp $m$.
:::

::: proof
Ta chứng minh hai phần đầu ở đây và để phần thứ ba cho @exr:pcrv-invariant.

Cho $p = [a]$ với $a \in k^3$. Ta mô tả một phần afin có tọa độ mà trong đó $p$ là gốc bằng một mặt phẳng $W \subset k^3$ đi qua $0$ với $a \notin W$ và một cơ sở của $W$. Vectơ $w \in W$ thay cho điểm $[a + w]$. Khử thuần nhất hóa là hàm đa thức $w \mapsto F(a + w)$ trên $W$. Đặt $f_m$ là phần thấp nhất của nó.

Một vectơ khác cho $p$ là $\mu a$ với $\mu \ne 0$. Đặt $d$ là bậc của $F$. Khi đó $F(\mu a + w) = \mu^d F(a + \mu^{-1}w)$, vậy phần thấp nhất $f_m$ chỉ được nhân với hằng số $\mu^{d - m}$. Bội và các tiếp tuyến giữ nguyên, và ta có thể dùng một $a$ cho mọi phần afin.

Lấy một mặt phẳng thứ hai $W'$ với $a \notin W'$. Vì $k^3 = W \oplus ka$, mỗi $w' \in W'$ là $w' = \varphi(w') + \lambda(w')a$ với các ánh xạ tuyến tính $\varphi : W' \to W$ và $\lambda : W' \to k$. Ánh xạ $\varphi$ là đơn ánh vì $a \notin W'$, vậy nó là một đẳng cấu. Khi đó $F(a + w) = \sum_{j = m}^{d} f_j(w)$, và
$$ F(a + w') = F\bigl((1 + \lambda(w'))a + \varphi(w')\bigr) = \sum_{j = m}^{d} (1 + \lambda(w'))^{d - j} f_j(\varphi(w')) . $$ {#eq:pcrv-two-charts}
Bước cuối dùng $F(sa + w) = \sum_j s^{d - j} f_j(w)$, đúng vì $F$ là một dạng bậc $d$. Các số hạng có bậc thấp nhất ở vế phải của @eq:pcrv-two-charts là $f_m(\varphi(w'))$, và biểu thức này khác $0$. Vậy bội là $m$ trong cả hai phần. Một không điểm $w'$ của $f_m \circ \varphi$ ứng với tiếp tuyến đi qua $a$ và $w'$. Các vectơ $a$ và $\varphi(w')$ sinh ra cùng một mặt phẳng trong $k^3$ như $a$ và $w'$. Vậy các tiếp tuyến trùng nhau, cùng với bội của chúng.

Với phần thứ hai, $w \mapsto F(Aa + Aw)$ là hàm của $F$ tại $T(p) = [Aa]$ trên mặt phẳng $AW$. Trong các tọa độ mà $A$ chuyển từ $W$ sang $AW$, nó là cùng một đa thức như hàm của $F \circ A$ tại $p$ trên $W$.
:::

Vành địa phương cho một chứng minh thứ hai rằng bội không phụ thuộc vào tọa độ.

::: proposition prop:pcrv-local-ring (Bội của vành địa phương) {lean="none: Mathlib has no Hilbert-Samuel multiplicity of a local ring, so the multiplicity e(A) has no statement there"}
Cho $f \in k[x, y]$ khác không với $f(p) = 0$. Khi đó $m_p(f)$ là bội $e(A)$ của vành địa phương $A = \mathcal{O}_{\mathbb{A}^2, p}/(f)$. Nếu $f$ không có nhân tử bội thì $A$ là vành địa phương của đa tạp $V(f)$ tại $p$.
:::

::: proof
Dời $p$ về gốc tọa độ. Theo @prop:mrat-local-ring $\mathcal{O}_{\mathbb{A}^2, p}$ là $R = k[x, y]_{(x, y)}$, và khẳng định thứ nhất là @prop:hsam-plane-curve cho hai biến. Nếu $f$ không có nhân tử bội thì $I(V(f)) = (f)$, vậy $k[V(f)] = k[x, y]/(f)$, và địa phương hóa tại điểm đó cho $R/(f)$.
:::

Theo @lem:hsam-lowest-form vành phân bậc liên kết của $A$ là $k[x, y]/(f_m)$. Vậy vành địa phương cũng biết các tiếp tuyến.

::: proposition prop:pcrv-simple (Điểm đơn và điểm trơn) {lean="none: Mathlib has no local ring of a plane curve at a point and no components through a point, so the equivalence of the three conditions has no statement there"}
Cho $F$ là một đường cong bậc $d$ và $p \in V(F)$. Các điều sau tương đương.

1. $m_p(F) = 1$.
2. Không phải tất cả $\partial F/\partial x$, $\partial F/\partial y$, $\partial F/\partial z$ đều triệt tiêu tại $p$.
3. $p$ chỉ nằm trên một thành phần, thành phần này không bội, và $p$ là một điểm trơn của đa tạp $V(F)$.
:::

::: proof
Ta có thể giả sử $p = [a : b : 1]$. Đặt $f = F(x, y, 1)$. Phần tuyến tính của $f$ tại $p$ có các hệ số $\partial f/\partial x$ và $\partial f/\partial y$ tại $(a, b)$. Đó là các giá trị của $\partial F/\partial x$ và $\partial F/\partial y$ tại $(a, b, 1)$. Nếu cả hai bằng $0$ thì đồng nhất thức Euler $x\,\partial F/\partial x + y\,\partial F/\partial y + z\,\partial F/\partial z = dF$ và $F(p) = 0$ cho $\partial F/\partial z = 0$ tại $p$. Vậy 1 và 2 tương đương.

Các bội cộng lại, $m_p(GH) = m_p(G) + m_p(H)$, vì tích của các phần thấp nhất khác $0$ (@exr:pcrv-product). Vậy 1 đúng khi và chỉ khi một nhân tử bất khả quy $F_i$ có bội $1$ tại $p$, số mũ của nó là $1$, và không nhân tử nào khác triệt tiêu tại $p$. Khi đó gần $p$ đa tạp $V(F)$ là $V(F_i)$, và iđêan của nó được sinh bởi $F_i$. Nó trơn tại $p$ khi và chỉ khi phần tuyến tính của $F_i$ khác $0$, theo @def:tspc-smooth, vì $\dim V(F_i) = 1$.
:::

Ta gọi $p$ là một *điểm trơn của đường cong* $F$ nếu $m_p(F) = 1$, và một *điểm kỳ dị* nếu $m_p(F) \ge 2$. Một đường cong là *trơn* nếu mọi điểm của nó đều trơn. Vậy mọi điểm của một thành phần bội đều kỳ dị. Tại một điểm trơn tiếp tuyến là không gian tiếp xúc xạ ảnh của $V(F)$ trong @def:tspc-projective.

## Một chương trình

::: algorithm alg:pcrv-multiplicity (Bội và phần thấp nhất)
*Đầu vào:* các hệ số của một $f \in k[x, y]$ khác không và một điểm $(a, b)$. *Đầu ra:* bội $m$ và phần thấp nhất $f_m$.

1. Tính các hệ số của $f(a + x, b + y)$.
2. Với $m = 0, 1, 2, \dots$ xem các hệ số của $x^iy^{m - i}$ với $0 \le i \le m$. Dừng ở $m$ đầu tiên mà một trong số chúng khác $0$.
:::

```go file=examples/G7/curves/curves.go region=multiplicity
g := f.Shift(a, b, p) // f(a + x, b + y)
for m := 0; ; m++ {
    low := make([]int, m+1) // low[i] is the coefficient of x^i y^(m-i)
    found := false
    for i := range low {
        low[i] = g.at(i, m-i)
        found = found || low[i] != 0
    }
    if found {
        return m, low
    }
}
```

Chương trình làm việc trên $\mathbb{F}_p$. Với đường cong của @ex:pcrv-trefoil trên $\mathbb{F}_{11}$ nó trả về $m = 3$ và các hệ số của $3x^2y - y^3$. Ở đây $5^2 = 3$, vậy các tiếp tuyến có hệ số góc $0$, $5$ và $6$.

::: check chk:pcrv-multiplicity
1. Tìm bội và các tiếp tuyến của $x^2y^2 + x^3 - xy^2$ tại gốc tọa độ, trong đó $\operatorname{char} k \ne 2$. Gốc tọa độ có phải là một điểm bội ba thường không?
2. $m_p(L^3)$ bằng bao nhiêu với một đường thẳng $L$ và một điểm $p$ trên nó? Đường cong $L^3$ có những tiếp tuyến nào tại $p$?
3. Chứng tỏ rằng một đường cong bậc $d$ có $m_p(F) \le d$ tại mọi điểm. Khi nào $m_p(F) = d$?
:::
