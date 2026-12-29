---
title: "Lời giải"
source: content/F11-homotopy-type-theory/08-circle-fundamental-group/solutions.md
source_hash: "07229523"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:scir-opening
1. Ở phía trên chỗ xuất phát một tầng: $2 - 2 + 1 = 1$.
2. Không phải lúc nào cũng vậy. Một chuyến đi có thể đứng yên, và chuyến kia có thể đi lên một vòng rồi đi xuống một vòng. Bóng của chúng là hai vòng khác nhau, nhưng có thể biến dạng vòng này thành vòng kia. Chương này chứng minh rằng trong lý thuyết kiểu, hai vòng có cùng số tầng thì bằng nhau với tư cách là các đường.
3. Đường $\mathrm{ua}(\mathrm{succ}) : \mathbb{Z} = \mathbb{Z}$, mà tính đơn trị tạo ra từ tương đương liền sau của @ex:eqvt-successor.
:::

::: answer chk:scir-homotopy-groups
1. Kiểu $\pi_1(A, a)$ là $\lVert a = a \rVert_0$, và một phép $0$-chặt cụt là một tập hợp nhờ hàm tạo $\tau^0$ của nó (@def:trnc-n), dù $a = a$ là gì.
2. Chỉ $\pi_1(A, a)$. Với $k \ge 2$, nhóm $\pi_k(A, a)$ tầm thường theo phần 1 của @prop:scir-vanishing với $n = 1$.
3. Theo @eq:scir-powers, $p^{\mathrm{neg}(1)} \equiv p^{\mathrm{neg}(0)} \bullet p^{-1} \equiv p^{-1} \bullet p^{-1}$. Luật grupoit $(p \bullet q)^{-1} = q^{-1} \bullet p^{-1}$ của @exr:pths-inverse-concat, với $q \equiv p$, cho một đường từ $(p \bullet p)^{-1}$ tới nó.
:::

::: answer chk:scir-cover
1. Đó là $\mathbb{Z}$, theo một phán đoán, vì phép đệ quy của đường tròn tính ra được trên $\mathrm{base}$ theo phán đoán.
2. $c(\mathrm{pos}(2)) \equiv (\kappa(\mathrm{zero}) \bullet \kappa(\mathrm{pos}(0))) \bullet \kappa(\mathrm{pos}(1))$, một đường từ $\iota(\mathrm{zero})$ tới $\iota(\mathrm{pos}(2))$.
3. Họ với phép đổi chỗ có vòng $\kappa(0_{\mathbf{2}}) \bullet \kappa(1_{\mathbf{2}})$ trong không gian toàn phần, vì phép đổi chỗ trở về chỗ bắt đầu sau hai bước. Hàm liền sau không bao giờ trở về chỗ bắt đầu. Vậy không gian toàn phần của $\mathrm{code}$ là một đường thẳng không có vòng nào, và bước 3 của chứng minh co rút nó.
:::

::: answer chk:scir-encode
1. (E1) đòi hỏi $\mathrm{decode}(\mathrm{base}, \mathrm{zero}) = \mathrm{refl}$, và $\mathrm{loop}^{\mathrm{zero}} \equiv \mathrm{refl}$ theo @eq:scir-powers. (E2) đòi hỏi một phép vận chuyển trong $\mathrm{code}$ dọc theo $\mathrm{loop}^z$. Phép vận chuyển đó chỉ tính ra được sai khác các đường $\tau$ và $\tau'$, đến từ tính đơn trị, nên nó cần @lem:scir-transport-powers.
2. Mỗi $Q(x)$ là một mệnh đề, vì $\mathrm{code}(x)$ là một tập hợp. Một họ các mệnh đề trên $S^1$ có một lát cắt ngay khi nó có một phần tử tại $\mathrm{base}$, theo @lem:scir-prop-induction.
3. Cả hai vòng đều có số vòng quấn $1$: $\mathrm{encode}$ đưa vòng thứ nhất tới $\mathrm{pred}(\mathrm{succ}(\mathrm{zero}))$ rồi áp dụng $\mathrm{succ}$, và được $\mathrm{pos}(0)$. Vì $\mathrm{encode}(\mathrm{base}, -)$ là một tương đương, @thm:eqvt-ap-equivalence cho một đường giữa hai vòng. Vậy chúng bằng nhau.
:::

::: answer chk:scir-winding
1. Chuyến đi là $\mathrm{zero}$, $\mathrm{pos}(0)$, $\mathrm{zero}$, $\mathrm{neg}(0)$. Vậy số vòng quấn là $\mathrm{neg}(0)$, tức là $-1$.
2. Phần 3 cho $\mathrm{wind}(p) + \mathrm{wind}(p^{-1}) = \mathrm{wind}(p \bullet p^{-1}) = \mathrm{wind}(\mathrm{refl}) \equiv \mathrm{zero}$. Vậy $\mathrm{wind}(p^{-1})$ là một nghịch đảo của $\mathrm{wind}(p)$ đối với phép cộng của @eq:scir-add, và đó là số đối.
3. Không. Quy tắc của đường tròn trên $\mathrm{loop}$ là một đường, và phép vận chuyển dọc theo $\mathrm{ua}(\mathrm{succ})$ là $\mathrm{succ}$ chỉ sai khác đường của @lem:uafe-transport-ua. Trong lý thuyết kiểu lập phương, cả hai bước đều tính ra được, như mục đó nói.
:::

::: answer chk:scir-maps
1. Bậc là $3 \cdot 2 = 6$. Ánh xạ $m_2$ quay hai lần, và $m_3$ biến mỗi vòng quay thành ba vòng.
2. Không có họ đường $\prod_{x : S^1} (\mathrm{base} = x)$ nào, theo @pit:scir-conjugation. Một đường tới mỗi $x$ riêng lẻ chỉ tồn tại thuần túy, còn $\varphi_x$ phải là một hàm có dữ liệu.
3. Có. Tương đương của @thm:scir-self-maps đưa chúng tới $(f(\mathrm{base}), \deg(f))$ và $(g(\mathrm{base}), \deg(g))$. Hai cặp này bằng nhau theo @thm:pths-sigma-paths, với $\mathrm{refl}$ trên thành phần thứ nhất và đường đã cho trên thành phần thứ hai. Theo @thm:eqvt-ap-equivalence, ta được một đường $f = g$.
:::

::: answer chk:scir-bouquet
1. Bắt đầu từ từ rỗng: $b$, rồi $b a$, rồi $b$, rồi từ rỗng, rồi $a$. Dạng rút gọn là $a$.
2. Ở hai chỗ. Định nghĩa của $\sigma_x$ quyết định xem chữ cái cuối cùng của $w$ có là $\bar{x}$ hay không. Chứng minh rằng $\mathrm{Red}(A)$ là một tập hợp dùng định lý Hedberg, và định lý này cần đẳng thức quyết định được trên các từ.
3. Từ rỗng, các từ $a^{+} \cdots a^{+}$ và các từ $a^{-} \cdots a^{-}$. Từ có $n + 1$ chữ cái $a^{+}$ ứng với $\mathrm{pos}(n)$, từ có $n + 1$ chữ cái $a^{-}$ ứng với $\mathrm{neg}(n)$, và từ rỗng ứng với $\mathrm{zero}$.
:::

::: answer chk:scir-classical
1. Đường thẳng thực với ánh xạ $x \mapsto (\cos 2\pi x, \sin 2\pi x)$, tức là đường xoắn ốc của @fig:fgrp-helix. Không gian toàn phần của $\mathrm{code}$ đóng vai trò của $\mathbb{R}$, và thớ $\mathbb{Z}$ ở phía trên $\mathrm{base}$ đóng vai trò của các số nguyên ở phía trên $(1, 0)$.
2. Đó là một định lý về một không gian gồm các điểm với một tôpô. Kiểu $S^1$ được cho bằng các quy tắc, và định lý phải đúng trong mọi mô hình của các quy tắc đó. Không bước nào của chứng minh trong tôpô áp dụng được cho các đường của một kiểu.
3. Phần 2 của @thm:scir-bouquet: bó đường tròn $W_A$ sẽ là một $1$-kiểu với mọi tập hợp $A$, cả khi không có đẳng thức quyết định được.
:::

## Bài tập

::: solution exr:scir-wind-example
Bằng tay. Phép nối được nhóm từ bên trái, nên phần 3 của @prop:scir-winding, dùng hai lần, cho
$$ \mathrm{wind}(\mathrm{loop}^{3} \bullet \mathrm{loop}^{-5} \bullet \mathrm{loop}) = (\mathrm{pos}(2) + \mathrm{neg}(4)) + \mathrm{pos}(0), $$
với phần 1 cho mỗi lũy thừa. Theo @eq:scir-add, $\mathrm{pos}(2) + \mathrm{neg}(4)$ áp dụng $\mathrm{pred}$ năm lần cho $\mathrm{pos}(2)$: nó đi qua $\mathrm{pos}(1)$, $\mathrm{pos}(0)$, $\mathrm{zero}$, $\mathrm{neg}(0)$ và kết thúc ở $\mathrm{neg}(1)$. Khi đó $\mathrm{neg}(1) + \mathrm{pos}(0) \equiv \mathrm{succ}(\mathrm{neg}(1)) \equiv \mathrm{neg}(0)$, tức là $-1$. Phần 4 cho cùng kết quả, với chuyến đi $0, 1, 2, 3, 2, 1, 0, -1, -2, -1$ qua chín chữ cái.

Bằng chương trình. `Walk` liệt kê chuyến đi, và `Wind` lấy điểm cuối của nó. Bài kiểm thử kiểm tra cả hai:

```go file=examples/F11/winding/winding_test.go region=exone
func TestExerciseOne(t *testing.T) {
    word := []int{3, -5, 1} // loop^3 . loop^-5 . loop
    if got := Wind(word); got != -1 {
        t.Fatalf("Wind = %d, want -1", got)
    }
    want := []int{0, 1, 2, 3, 2, 1, 0, -1, -2, -1}
    if got := Walk(word); !reflect.DeepEqual(got, want) {
        t.Fatalf("Walk = %v, want %v", got, want)
    }
}
```
:::

::: solution exr:scir-product-groups
Phần 1. Kiểu $\lVert X \rVert_0 \times \lVert Y \rVert_0$ là một tập hợp theo phần 3 của @thm:ntyp-closure. Quy nạp trên $\lVert X \times Y \rVert_0$ cho $\alpha$ với $\alpha(\lvert (x, y) \rvert_0) \equiv (\lvert x \rvert_0, \lvert y \rvert_0)$. Kiểu $\lVert Y \rVert_0 \to \lVert X \times Y \rVert_0$ là một tập hợp theo phần 4 của @thm:ntyp-closure. Quy nạp vào kiểu đó trên nhân tử thứ nhất, rồi trên nhân tử thứ hai, cho $\beta$ với $\beta(\lvert x \rvert_0, \lvert y \rvert_0) \equiv \lvert (x, y) \rvert_0$. Cả hai hợp thành đều đồng luân với ánh xạ đồng nhất, nhờ quy nạp vào các đường, vì các đường của một tập hợp là các mệnh đề. Tại các điểm, hai vế trùng nhau theo phán đoán. Vậy $\alpha$ là một tương đương.

Phần 2. Các phép chiếu $\mathrm{pr}_1$ và $\mathrm{pr}_2$ của $A \times B$ là các ánh xạ bảo toàn điểm gốc, với $\mathrm{refl}$ tại điểm gốc. Với mỗi $m$, gọi
$$ t_m : \Omega^m(A \times B, (a, b)) \to \Omega^m(A, a) \times \Omega^m(B, b) $$
là ánh xạ có các thành phần $\Omega^m(\mathrm{pr}_1)$ và $\Omega^m(\mathrm{pr}_2)$. Ta chỉ ra bằng quy nạp theo $m$, cho mọi kiểu có điểm gốc, rằng $t_m$ là một tương đương. Với $m = 0$, nó đồng luân với ánh xạ đồng nhất.

Ở bước quy nạp, xét $t_1 : \Omega(A \times B) \to \Omega(A) \times \Omega(B)$. Chỉ sai khác các luật đơn vị, đó là ánh xạ của @exr:pths-loop-product, nên nó là một tương đương. Nó đưa $\mathrm{refl}$ tới $(\mathrm{refl}, \mathrm{refl})$ theo phán đoán, và $\Omega(\mathrm{pr}_i) = \mathrm{pr}_i \circ t_1$ dưới dạng các ánh xạ bảo toàn điểm gốc. Các thành phần của $t_{m+1}$ là $\Omega^m(\Omega(\mathrm{pr}_i)) = \Omega^m(\mathrm{pr}_i) \circ \Omega^m(t_1)$, theo chứng minh phần 5 của @prop:scir-groups. Vậy $t_{m+1}$ là $\Omega^m(t_1)$, tiếp theo là ánh xạ $t_m$ của các kiểu có điểm gốc $\Omega(A)$ và $\Omega(B)$. Với một tương đương bảo toàn điểm gốc $(f, f_0)$, ánh xạ $\Omega(f)$ là một tương đương. Thật vậy, $\mathrm{ap}_f$ là một tương đương theo @thm:eqvt-ap-equivalence, và các phép nối với $f_0^{-1}$ và $f_0$ cũng vậy. Theo quy nạp, $\Omega^m(t_1)$ là một tương đương, và $t_{m+1}$ là hợp thành của hai tương đương.

Bây giờ đặt $m := k - 1$, $X := \Omega^m(A, a)$ và $Y := \Omega^m(B, b)$. Lấy cặp các đường tại điểm gốc của các thành phần làm đường tại điểm gốc của $t_m$. Khi đó $\Omega^m(\mathrm{pr}_i) = \mathrm{pr}_i \circ t_m$ dưới dạng các ánh xạ bảo toàn điểm gốc, nên $\pi_1(\Omega^m(\mathrm{pr}_i)) = \pi_1(\mathrm{pr}_i) \circ \pi_1(t_m)$. Ánh xạ $\pi_1(t_m)$ là một tương đương theo phần 3 của @lem:trnc-functor, vì $\Omega(t_m)$ là một tương đương. Ánh xạ $\pi_1(X \times Y) \to \pi_1(X) \times \pi_1(Y)$ với các thành phần $\pi_1(\mathrm{pr}_1)$ và $\pi_1(\mathrm{pr}_2)$ là phép chặt cụt của $t_1$ cho $X$ và $Y$, tiếp theo là ánh xạ $\alpha$ của phần 1. Vậy nó cũng là một tương đương. Do đó các ánh xạ $\pi_1(\Omega^m(\mathrm{pr}_1))$ và $\pi_1(\Omega^m(\mathrm{pr}_2))$ cùng nhau cho một tương đương, và cả hai đều là đồng cấu. Theo phần 5 của @prop:scir-groups, $\pi_k(\mathrm{pr}_1)$ và $\pi_k(\mathrm{pr}_2)$ cho một đẳng cấu nhóm $\pi_k(A \times B, (a, b)) \cong \pi_k(A, a) \times \pi_k(B, b)$.

Phần 3. Theo @cor:scir-circle-groups, $\pi_1(S^1 \times S^1) \cong \mathbb{Z} \times \mathbb{Z}$, và $\pi_k(S^1 \times S^1)$ tầm thường với $k \ge 2$. @cor:fgrp-torus của G5 cho $\mathbb{Z}^2$ với xuyến tôpô, cũng là tích của hai đường tròn.
:::

::: solution exr:scir-set-groups
Cho $A$ là một tập hợp. Khi đó $a = a$ là một mệnh đề với phần tử $\mathrm{refl}_a$, nên $\Omega(A, a)$ có kiểu nền co rút được. Các đường trong một kiểu co rút được tạo thành một kiểu co rút được (@prop:ntyp-cumulative với $n = -2$). Theo @lem:scir-loop-shift và quy nạp theo $k$, kiểu nền của $\Omega^k(A, a)$ co rút được với mỗi $k \ge 1$. Một kiểu co rút được là một tập hợp, nên $\pi_k(A, a) \simeq \Omega^k(A, a)$ theo @cor:trnc-of-ntype, và $\pi_k(A, a)$ tầm thường.

Với $\mathcal{U}_0$, nhóm $\pi_1(\mathcal{U}_0, \mathbf{2}) \equiv \lVert \mathbf{2} = \mathbf{2} \rVert_0$ có các phần tử $\lvert \mathrm{refl} \rvert_0$ và $\lvert \mathrm{ua}(\mathrm{exch}) \rvert_0$. Nếu chúng bằng nhau thì @thm:trnc-paths tại $n = -1$ sẽ cho một phần tử của $\lVert \mathrm{refl} = \mathrm{ua}(\mathrm{exch}) \rVert$. @prop:uafe-universe-not-set cho $(\mathrm{refl} = \mathrm{ua}(\mathrm{exch})) \to \mathbf{0}$, và @cor:trnc-recursion mở rộng nó cho phép chặt cụt. Vậy hai phần tử này khác nhau. Phần thứ nhất không áp dụng được vì $\mathcal{U}_0$ không phải là một tập hợp, và đó là điều mà @prop:uafe-universe-not-set nói.
:::

::: solution exr:scir-degree-product
Phần 1, số đối. Với $z \equiv \mathrm{zero}$, cả hai vế đều là $\mathrm{refl}$, vì $\mathrm{refl}^{-1} \equiv \mathrm{refl}$. Với $z \equiv \mathrm{pos}(n)$, ta chỉ ra $p^{\mathrm{neg}(n)} = (p^{\mathrm{pos}(n)})^{-1}$ bằng quy nạp theo $n$. Trường hợp $0$ là $p^{-1} \equiv p^{-1}$. Với $n + 1$,
$$ \begin{aligned} p^{\mathrm{neg}(n+1)} &\equiv p^{\mathrm{neg}(n)} \bullet p^{-1} = (p^{\mathrm{pos}(n)})^{-1} \bullet p^{-1} = (p \bullet p^{\mathrm{pos}(n)})^{-1} \\ &= (p^{\mathrm{pos}(n)} \bullet p)^{-1} \equiv (p^{\mathrm{pos}(n+1)})^{-1} , \end{aligned} $$
theo giả thiết quy nạp, luật $(q \bullet r)^{-1} = r^{-1} \bullet q^{-1}$ của @exr:pths-inverse-concat, và phần 3 của @lem:scir-powers. Với $z \equiv \mathrm{neg}(n)$, lấy nghịch đảo trường hợp $\mathrm{pos}(n)$, và dùng $(q^{-1})^{-1} = q$.

Phần 1, lũy thừa của một lũy thừa. Ta dùng quy nạp theo $w$. Các trường hợp $\mathrm{zero}$ và $\mathrm{pos}(0)$ đúng theo quy tắc tính. Với $\mathrm{pos}(n+1)$, phần 2 của @lem:scir-powers cho
$$ (p^z)^{\mathrm{pos}(n+1)} \equiv (p^z)^{\mathrm{pos}(n)} \bullet p^z = p^{z \cdot \mathrm{pos}(n)} \bullet p^z = p^{z \cdot \mathrm{pos}(n) + z} \equiv p^{z \cdot \mathrm{pos}(n+1)} . $$
Với $\mathrm{neg}(0)$, $(p^z)^{\mathrm{neg}(0)} \equiv (p^z)^{-1} = p^{-z} \equiv p^{z \cdot \mathrm{neg}(0)}$ theo khẳng định thứ nhất. Trường hợp $\mathrm{neg}(n+1)$ là trường hợp $\mathrm{pos}(n+1)$ với $(p^z)^{-1} = p^{-z}$ thay cho $p^z$.

Phần 2. Vì $f(\mathrm{base}) \equiv \mathrm{base}$ và $\varphi_{\mathrm{base}} \equiv \mathrm{wind}$, ta có $\deg(f) \equiv \mathrm{wind}(\mathrm{ap}_f(\mathrm{loop}))$, và cũng như vậy với $g$ và $g \circ f$. Đặt $d := \deg(f)$ và $e := \deg(g)$. Phần 1 của @prop:scir-winding cho $\mathrm{ap}_f(\mathrm{loop}) = \mathrm{loop}^d$ và $\mathrm{ap}_g(\mathrm{loop}) = \mathrm{loop}^e$. Khi đó
$$ \mathrm{ap}_{g \circ f}(\mathrm{loop}) = \mathrm{ap}_g(\mathrm{loop}^d) = \mathrm{ap}_g(\mathrm{loop})^d = (\mathrm{loop}^e)^d = \mathrm{loop}^{e \cdot d} , $$
theo phần 3 của @prop:pths-ap-laws, phần 4 của @lem:scir-powers và phần 1. Áp dụng $\mathrm{wind}$ và phần 1 của @prop:scir-winding: $\deg(g \circ f) = e \cdot d$.

Phần 3. Cả hai ánh xạ đều giữ $\mathrm{base}$ cố định theo phán đoán. Theo @ex:scir-degrees và phần 2, $\deg(m_3 \circ m_2) = \mathrm{pos}(2) \cdot \mathrm{pos}(1) \equiv \mathrm{pos}(2) + \mathrm{pos}(2)$, và biểu thức này tính ra $\mathrm{pos}(5)$, tức là số nguyên $6$.
:::

::: solution exr:scir-double-circle
Đặt $D(Y) := \sum_{n : Y} \sum_{s : Y} (n = s) \times (n = s)$ và $D(h)(n, s, p, q) := (h(n), h(s), \mathrm{ap}_h(p), \mathrm{ap}_h(q))$.

Các ánh xạ đi ra từ $\Sigma \mathbf{2}$. Phần 2 của @prop:hits-suspension-maps cho $(\Sigma \mathbf{2} \to Y) \simeq \sum_{n} \sum_{s} (\mathbf{2} \to (n = s))$. Ánh xạ $k \mapsto (k(0_{\mathbf{2}}), k(1_{\mathbf{2}}))$ là một tương đương $(\mathbf{2} \to C) \simeq C \times C$, với nghịch đảo nhờ quy nạp trên $\mathbf{2}$ và các đồng luân nhờ tính ngoại diên của hàm. Điều này cho $\alpha'_Y$, đưa $t$ tới $(t(\mathrm{N}), t(\mathrm{S}), \mathrm{ap}_t(\mathrm{merid}(0_{\mathbf{2}})), \mathrm{ap}_t(\mathrm{merid}(1_{\mathbf{2}})))$.

Các ánh xạ đi ra từ bộ đối cân bằng. Theo @prop:hits-coequalizer-universal, một ánh xạ đi ra là $h : \mathbf{2} \to Y$ với các đường $h(e) = h(\mathrm{exch}(e))$ với mỗi $e$. Như ở trên, đây là hai điểm $y_0, y_1$ với $p : y_0 = y_1$ và $q : y_1 = y_0$. Ánh xạ $(y_0, y_1, p, q) \mapsto (y_0, y_1, p, q^{-1})$ là một tương đương lên $D(Y)$. Hợp thành là $\alpha_Y$, và nó đưa $t$ tới $(t(\iota 0_{\mathbf{2}}), t(\iota 1_{\mathbf{2}}), \mathrm{ap}_t(\kappa 0_{\mathbf{2}}), \mathrm{ap}_t(\kappa 1_{\mathbf{2}})^{-1})$.

Tính tự nhiên. Với $h : Y \to Z$, phần 3 của @prop:pths-ap-laws cho $\mathrm{ap}_{h \circ t} = \mathrm{ap}_h \circ \mathrm{ap}_t$, và phần 2 chuyển $\mathrm{ap}_h$ qua phép lấy nghịch đảo. Vậy cả hai họ thỏa mãn điều kiện của @cor:hits-yoneda-data, và hệ quả này cho $\mathrm{coeq}(\mathrm{id}_{\mathbf{2}}, \mathrm{exch}) \simeq \Sigma \mathbf{2}$. Cuối cùng, $\Sigma \mathbf{2} \simeq S^1$ theo @thm:hits-circle-suspension.
:::

::: solution exr:scir-cyclic
Viết các phần tử của $\mathrm{Fin}(n)$ bằng tên của chúng là $0, \dots, n - 1$, nên $c(k)$ có tên $k + 1$ với $k < n - 1$, và $c(n - 1) = 0$. Theo @cor:hits-flattening-circle, không gian toàn phần là $\mathrm{coeq}(\mathrm{id}, c)$. Ta so sánh các ánh xạ đi ra bằng @cor:hits-yoneda-data và $D(Y) := \sum_{y : Y} (y = y)$, với $D(h)(y, l) := (h(y), \mathrm{ap}_h(l))$. Phần 2 của @thm:hits-circle-universal cho $\alpha'_Y : (S^1 \to Y) \simeq D(Y)$.

Ta dùng @prop:hits-coequalizer-universal, và các phần 2 và 3 của @prop:uafe-universal dọc theo phép đệ quy $\mathrm{Fin}(n+1) \equiv \mathrm{Fin}(n) + \mathbf{1}$. Vậy một ánh xạ đi ra từ $\mathrm{coeq}(\mathrm{id}, c)$ là một danh sách các điểm cùng với các đường
$$ y_0, \dots, y_{n-1} : Y, \qquad p_k : y_k = y_{k+1} \ (k < n - 1), \qquad p_{n-1} : y_{n-1} = y_0 . $$
Gọi $E(Y)$ là kiểu của các danh sách này, và gọi $\chi_Y : (\mathrm{coeq}(\mathrm{id}, c) \to Y) \simeq E(Y)$ là tương đương vừa mô tả. Với $h : Y \to Z$, gọi $E(h)$ là ánh xạ áp dụng $h$ cho các điểm và $\mathrm{ap}_h$ cho các đường. Khi đó $\chi_Z(h \circ t) = E(h)(\chi_Y(t))$ theo phần 3 của @prop:pths-ap-laws.

Định nghĩa $\rho_Y : D(Y) \to E(Y)$ bằng $\rho_Y(y, l) := (y, \dots, y;\ \mathrm{refl}, \dots, \mathrm{refl}, l)$. Cố định $y_0$. Các bộ $(y_1, p_0, \dots, y_{n-1}, p_{n-2})$ tạo thành một kiểu co rút được. Tâm của nó có mọi điểm là $y_0$ và mọi đường là $\mathrm{refl}$. Điều này suy ra sau $n - 1$ lần dùng @prop:eqvt-singleton và phần 1 của @lem:hits-contract-base. Cũng phần 1 đó, với tâm này, đặt vòng $l : y_0 = y_0$ vào chỗ của $p_{n-1}$. Vậy $\rho_Y$ là một tương đương ở phía trên mỗi $y_0$, và nó là một tương đương theo @thm:eqvt-total.

Ánh xạ $\rho$ có tính tự nhiên: $E(h)(\rho_Y(y, l)) = \rho_Z(D(h)(y, l))$, vì $\mathrm{ap}_h(\mathrm{refl}) \equiv \mathrm{refl}$. Đặt $\alpha_Y := \rho_Y^{-1} \circ \chi_Y$. Khi đó
$$ \begin{aligned} \rho_Z(\alpha_Z(h \circ t)) &= \chi_Z(h \circ t) = E(h)(\chi_Y(t)) \\ &= E(h)(\rho_Y(\alpha_Y(t))) = \rho_Z(D(h)(\alpha_Y(t))) . \end{aligned} $$
Vì $\rho_Z$ là một tương đương, $\alpha_Z(h \circ t) = D(h)(\alpha_Y(t))$. Ánh xạ $\alpha'$ có tính tự nhiên theo phần 3 của @prop:pths-ap-laws. Vậy @cor:hits-yoneda-data cho thấy không gian toàn phần tương đương với $S^1$.

Với $n = 4$, không gian toàn phần là một hình vuông: bốn điểm, được nối thành một chu trình bởi $\kappa(0), \dots, \kappa(3)$. Nếu $c$ có hai chu trình, kiểu $\mathrm{Fin}(n)$ tách thành hai phần mà $c$ bảo toàn. Khi đó không gian toàn phần là tổng của hai đường tròn, mỗi chu trình một đường tròn, như trong @ex:hits-two-cycles. Hàm `Components` của chương trình đếm các phần này.
:::

::: solution exr:scir-auto
Gọi $F : S^1 \times \mathbb{Z} \to (S^1 \to S^1)$ là nghịch đảo của tương đương trong @thm:scir-self-maps. Khi đó
$$ (S^1 \simeq S^1) \equiv \sum_{f} \mathrm{isEquiv}(f) \simeq \sum_{(x, d) : S^1 \times \mathbb{Z}} \mathrm{isEquiv}(F(x, d)) . $$
Mỗi $\mathrm{isEquiv}(F(x, d))$ là một mệnh đề theo @thm:uafe-equivalence-property.

Bước 1: điểm không ảnh hưởng gì. Cố định $d$. Kiểu các cặp phép kéo theo giữa $\mathrm{isEquiv}(F(x, d))$ và $\mathrm{isEquiv}(F(\mathrm{base}, d))$ là một mệnh đề với mỗi $x$, theo các phần 3 và 4 của @thm:ntyp-closure. Với $x \equiv \mathrm{base}$, kiểu này có cặp hai ánh xạ đồng nhất. Vậy @lem:scir-prop-induction cho các phép kéo theo với mỗi $x$. Hai mệnh đề kéo theo lẫn nhau thì tương đương.

Bước 2: các ánh xạ $m_d$. Theo @ex:scir-degrees, $m_d$ đi tới $(\mathrm{base}, d)$, nên $F(\mathrm{base}, d) = m_d$. Giả sử $m_d$ là một tương đương. Vì $m_d(\mathrm{base}) \equiv \mathrm{base}$, @thm:eqvt-ap-equivalence làm cho $\mathrm{ap}_{m_d}$ thành một tương đương trên $\mathrm{base} = \mathrm{base}$. Vậy $\mathrm{ap}_{m_d}(u) = \mathrm{loop}$ với một $u$ nào đó, và $u = \mathrm{loop}^z$ với $z := \mathrm{wind}(u)$. Như trong @exr:scir-degree-product, $\mathrm{ap}_{m_d}(\mathrm{loop}^z) = (\mathrm{loop}^d)^z = \mathrm{loop}^{d \cdot z}$. Áp dụng $\mathrm{wind}$: $d \cdot z = 1$, nên $d = 1$ hoặc $d = -1$. Ngược lại, $m_1 = \mathrm{id}$, vì cả hai đi tới $(\mathrm{base}, 1)$ theo @ex:scir-degrees. Ánh xạ $m_{-1} \circ m_{-1}$ giữ $\mathrm{base}$ cố định và có bậc $(-1) \cdot (-1) = 1$ theo @exr:scir-degree-product, nên nó bằng $\mathrm{id}$ như trong @chk:scir-maps. Vậy $m_{-1}$ là nghịch đảo của chính nó.

Bước 3. Kiểu $(d = 1) + (d = -1)$ là một mệnh đề, vì $\mathbb{Z}$ là một tập hợp và $1 \ne -1$. Theo các bước 1 và 2, nó tương đương với $\mathrm{isEquiv}(F(x, d))$ với mỗi $x$. Vậy
$$ (S^1 \simeq S^1) \simeq S^1 \times \sum_{d : \mathbb{Z}} \bigl((d = 1) + (d = -1)\bigr) \simeq S^1 \times (\mathbf{1} + \mathbf{1}) \simeq S^1 + S^1 , $$
vì kiểu Σ này tách thành hai kiểu một điểm có gốc, mỗi kiểu co rút được theo @prop:eqvt-singleton. Hai bản sao của $S^1$ là các phép quay và các phép phản xạ.
:::

::: solution exr:scir-pi-loops
Đặt $P(x) := (x = x)$. Phần 1 của @thm:hits-circle-universal cho $\prod_{x} P(x) \simeq \sum_{u : \mathrm{base} = \mathrm{base}} (u =^P_{\mathrm{loop}} u)$. Kiểu $u =^P_{\mathrm{loop}} u$ là $\mathrm{transport}^P(\mathrm{loop}, u) = u$. Trong chứng minh của @lem:scir-loops-everywhere, ta đã dựng một đường $c_u : \mathrm{transport}^P(\mathrm{loop}, u) = u$ từ phần 4 của @thm:pths-transport-paths và phần 3 của @lem:scir-powers. Phép nối với $c_u^{-1}$ là một tương đương từ kiểu này tới $u = u$. Kiểu $\mathrm{base} = \mathrm{base}$ là một tập hợp theo @cor:scir-circle-groups, nên $u = u$ là một mệnh đề với phần tử $\mathrm{refl}$, và nó co rút được. Theo @prop:eqvt-fibre-projection và phần 2 của @thm:eqvt-contractible-fibres, phép chiếu thứ nhất của một kiểu Σ có các thớ co rút được là một tương đương. Vậy
$$ \prod_{x : S^1} (x = x) \simeq (\mathrm{base} = \mathrm{base}) \simeq \mathbb{Z} . $$
Lát cắt ứng với $1$ có giá trị $\mathrm{loop}$ tại $\mathrm{base}$. Tại mỗi điểm $x$, nó là vòng $\varphi_x^{-1}(1)$, đi đúng một lượt quanh đường tròn từ $x$. Thật vậy, mỗi kiểu $x = x$ là một tập hợp, nên theo @lem:scir-prop-induction chỉ cần so sánh các giá trị tại $\mathrm{base}$. Ở đó cả hai đều là $\mathrm{loop}$.
:::

::: solution exr:scir-sphere-maps
Phần 2 của @thm:hits-suspension-loops với $n = 2$ cho $(S^2 \to_\bullet (S^1, \mathrm{base})) \simeq \Omega^2(S^1, \mathrm{base})$. Kiểu nền của $\Omega^2(S^1, \mathrm{base})$ là $\mathrm{refl}_{\mathrm{base}} = \mathrm{refl}_{\mathrm{base}}$, một kiểu đường trong tập hợp $\mathrm{base} = \mathrm{base}$. Vậy nó là một mệnh đề với phần tử $\mathrm{refl}$, và nó co rút được. Một kiểu tương đương với một kiểu co rút được thì co rút được, theo phần 2 của @thm:ntyp-closure. Điều này cho thấy $\pi_2(S^1, \mathrm{base})$ tầm thường, như trong phần 3 của @cor:scir-circle-groups. Nó còn nói nhiều hơn: chính kiểu của các ánh xạ bảo toàn điểm gốc co rút được, không chỉ tập hợp các thành phần liên thông của nó.
:::

::: solution exr:scir-not-retract
Phần 1. Nếu $A$ co rút được thì $S^1$ là một cái co rút của một kiểu co rút được, nên nó co rút được theo @prop:eqvt-retract-contractible. Khi đó hai đường bất kỳ trong $S^1$ có cùng hai đầu mút đều bằng nhau, nên $\mathrm{loop} = \mathrm{refl}$, trái với @prop:hits-loop-nontrivial.

Phần 2. Nếu $A$ là một tập hợp thì $S^1$ là một tập hợp theo phần 1 của @thm:ntyp-closure với $n = 0$. Một lần nữa $\mathrm{loop} = \mathrm{refl}$, trái với @prop:hits-loop-nontrivial.

Phần 3. Lấy $s(x) := (x, \mathrm{base})$ và $r := \mathrm{pr}_1$. Khi đó $r \circ s \equiv \mathrm{id}$. Điều này phù hợp với các phần 1 và 2, theo đó $S^1 \times S^1$ không co rút được và cũng không phải là một tập hợp. Thật vậy, nó có vòng $(\mathrm{loop}, \mathrm{refl})$, và vòng này không phải là $\mathrm{refl}$.
:::

::: solution exr:scir-figure-eight
Bằng tay. Gọi $G : W_{\mathbf{2}} \to \mathcal{U}_0$ là họ có được từ phần 1 của @lem:scir-coeq-rules với $h(\star) := \mathrm{Fin}(3)$, $w(a) := \mathrm{ua}(t_a)$ và $w(b) := \mathrm{ua}(t_b)$. Cũng như với $\tau_x$ trong @sec:scir-bouquet, phép vận chuyển dọc theo $\ell_a$ là $t_a$ và dọc theo $\ell_b$ là $t_b$, chỉ sai khác các đường. Theo phần 1 của @prop:pths-transport-laws,
$$ \begin{aligned} \mathrm{transport}^G(\ell_a \bullet \ell_b, 0) &= t_b(t_a(0)) = t_b(1) = 2, \\ \mathrm{transport}^G(\ell_b \bullet \ell_a, 0) &= t_a(t_b(0)) = t_a(0) = 1 . \end{aligned} $$
Một đường $\ell_a \bullet \ell_b = \ell_b \bullet \ell_a$ sẽ cho một đường giữa hai kết quả vận chuyển, nhờ $\mathrm{ap}$ của $q \mapsto \mathrm{transport}^G(q, 0)$, và do đó cho một đường $2 = 1$ trong $\mathrm{Fin}(3)$. Các phần tử $1 \equiv \mathrm{inl}(\mathrm{inr}(\star))$ và $2 \equiv \mathrm{inr}(\star)$ khác nhau theo @thm:pths-coproduct. Vậy hai vòng khác nhau. Chứng minh dùng tính đơn trị cho $\mathcal{U}_0$ và không dùng đẳng thức quyết định được.

Bằng chương trình. `Transport` tác động bằng các hoán vị theo thứ tự từ trái sang phải:

```go file=examples/F11/winding/winding_test.go region=transpositions
func TestTranspositionsDoNotCommute(t *testing.T) {
    perms := [][]int{{1, 0, 2}, {0, 2, 1}} // the transpositions (0 1) and (1 2) of Fin 3
    a, b := Letter{0, false}, Letter{1, false}
    ab := Transport(perms, []Letter{a, b}, 0)
    ba := Transport(perms, []Letter{b, a}, 0)
    if ab != 2 || ba != 1 {
        t.Fatalf("0 goes to %d along ab and to %d along ba, want 2 and 1", ab, ba)
    }
    if Components(perms, 3) != 1 {
        t.Fatalf("the total space should be connected")
    }
}
```
:::

::: solution exr:scir-count-reduced
Bằng tay. Chữ cái đầu tiên là một trong $4$ chữ cái. Mỗi chữ cái sau đó có thể là một chữ cái bất kỳ, trừ chữ cái đối của chữ cái đứng ngay trước nó, nên có $3$ cách chọn. Điều này cho $4 \cdot 3^{n-1}$ từ. Với một kiểu $A$ có $k$ phần tử, có $2k$ chữ cái, và cùng cách đếm đó cho $2k (2k - 1)^{n-1}$ từ rút gọn có độ dài $n \ge 1$. Với $k = 1$, số này là $2$: các lũy thừa $a^{n}$ và $a^{-n}$.

Bằng chương trình. `CountReduced` liệt kê các từ rút gọn, và `Reduce` lần lượt áp dụng các ánh xạ $\sigma_x$ của @sec:scir-bouquet:

```go file=examples/F11/winding/winding_test.go region=reduced
func TestReduceExample(t *testing.T) {
    a, b := Letter{0, false}, Letter{1, false}
    word := []Letter{a, b, b.Partner(), a.Partner(), b} // a b b^-1 a^-1 b
    got, steps := Reduce(word)
    if !reflect.DeepEqual(got, []Letter{b}) {
        t.Fatalf("Reduce = %v, want [b]", got)
    }
    lengths := []int{}
    for _, s := range steps {
        lengths = append(lengths, len(s))
    }
    if !reflect.DeepEqual(lengths, []int{0, 1, 2, 1, 0, 1}) {
        t.Fatalf("step lengths %v", lengths)
    }
}

func TestCountReduced(t *testing.T) {
    want := []int{1, 4, 12, 36, 108}
    for n, w := range want {
        if got := CountReduced(2, n); got != w {
            t.Fatalf("length %d: %d reduced words, want %d", n, got, w)
        }
    }
    if got := CountReduced(1, 5); got != 2 {
        t.Fatalf("one loop, length 5: %d, want 2", got)
    }
}
```
:::

::: solution exr:scir-bouquet-suspension
Phần 1. Đặt $D(Y) := \sum_{y : Y} (A \to (y = y))$, với $D(h)(y, l) := (h(y), \mathrm{ap}_h \circ l)$. Theo @prop:hits-coequalizer-universal và phần 2 của @prop:uafe-universal, $(W_A \to Y) \simeq D(Y)$, nhờ $t \mapsto (t(\mathrm{pt}), \lambda a.\, \mathrm{ap}_t(\ell_a))$. Với phép treo, phần 2 của @prop:hits-suspension-maps và các phần 2 và 3 của @prop:uafe-universal cho
$$ (\Sigma(A + \mathbf{1}) \to Y) \simeq \sum_{n : Y} \ \sum_{(s, q) : \sum_{s : Y} n = s} \bigl(A \to (n = s)\bigr) . $$
Cặp $(s, q)$ nằm trong một kiểu một điểm có gốc, nên @prop:eqvt-singleton co rút nó về $(n, \mathrm{refl})$, và ta được $D(Y)$. Hợp thành này đưa $t$ tới $(t(\mathrm{N}), \lambda a.\, \mathrm{ap}_t(\mathrm{merid}(\mathrm{inl}\, a)) \bullet \mathrm{ap}_t(\mathrm{merid}(\mathrm{inr}\, \star))^{-1})$, chỉ sai khác một đường. Cả hai họ giao hoán với $D(h)$ theo các luật của @prop:pths-ap-laws, nên @cor:hits-yoneda-data cho một tương đương $s : W_A \simeq \Sigma(A + \mathbf{1})$.

Chứng minh của @lem:hits-yoneda lấy $s$ là ánh xạ ứng với $\mathrm{id}_{\Sigma(A + \mathbf{1})}$. Dữ liệu của nó là dữ liệu của ánh xạ đồng nhất, có thành phần thứ nhất là $\mathrm{N}$. Thành phần thứ nhất trong dữ liệu của $s$ là $s(\mathrm{pt})$, nên có một đường $s(\mathrm{pt}) = \mathrm{N}$.

Phần 2. Theo định nghĩa của $\mathrm{Fin}$, $\Sigma \mathrm{Fin}(n+1) \equiv \Sigma(\mathrm{Fin}(n) + \mathbf{1})$. Phần 1 và phép liên hợp với đường $s(\mathrm{pt}) = \mathrm{N}$ cho $\Omega(W_{\mathrm{Fin}(n)}, \mathrm{pt}) \simeq \Omega(\Sigma \mathrm{Fin}(n+1), \mathrm{N})$. Kiểu $\mathrm{Fin}(n)$ có đẳng thức quyết định được theo @lem:ntyp-decidable-closure, nên áp dụng được @thm:scir-bouquet.

Phần 3. Với $n = 1$, ta được $\Omega(\Sigma \mathbf{2}, \mathrm{N}) \simeq \mathrm{Red}(\mathbf{1}) \simeq \mathbb{Z}$. Cùng với @thm:hits-circle-suspension, đây là @thm:scir-loops.
:::

::: solution exr:scir-random-words
Mỗi chữ cái trở thành $7$ cạnh trên đường tròn đơn vị. Mỗi cạnh quay một góc $2\pi/7$ quanh $0$, ngược chiều kim đồng hồ với $\mathrm{loop}$ và cùng chiều kim đồng hồ với $\mathrm{loop}^{-1}$. Góc này nhỏ hơn $\pi$, nên góc mà `TurningNumber` lấy trong $(-\pi, \pi]$ đúng bằng $\pm 2\pi/7$. Vậy mỗi chữ cái thêm $\pm 1$ vào số vòng quay, và tổng là điểm cuối của chuyến đi trong phần 4 của @prop:scir-winding. Cũng ý tưởng này tính bậc của một vòng đa giác trong @sec:fgrp-circle của G5.

```go file=examples/F11/winding/winding_test.go region=random
func TestRandomWordsAgainstAngles(t *testing.T) {
    r := rand.New(rand.NewPCG(8, 2026))
    for i := 0; i < 200; i++ {
        word := make([]int, 1+r.IntN(12))
        for j := range word {
            e := 1 + r.IntN(4)
            if r.IntN(2) == 0 {
                e = -e
            }
            word[j] = e
        }
        turn := TurningNumber(Polygon(word, 7))
        if math.Abs(turn-float64(Wind(word))) > 1e-9 {
            t.Fatalf("word %v: angle sum %v, winding number %d", word, turn, Wind(word))
        }
    }
}
```

Bài kiểm thử dùng một hạt giống cố định, nên nó lấy ra cùng $200$ từ trong mỗi lần chạy. Mỗi từ có nhiều nhất $12$ lũy thừa, và mỗi số mũ có giá trị tuyệt đối nhiều nhất là $4$.
:::

::: solution exr:scir-total-contractible
Viết $T(X, e)$ cho không gian toàn phần của $P_{(X, e)}$.

Chiều thứ nhất: giả sử tồn tại thuần túy một đường như vậy. Kiểu $\mathrm{isContr}(T(X, e))$ là một mệnh đề theo phần 5 của @thm:ntyp-closure. Vậy theo @cor:trnc-recursion, ta có thể giả sử có một đường $q : (X, e) = (\mathbb{Z}, \mathrm{succ})$. Phép vận chuyển dọc theo $q^{-1}$ trong họ $(Y, f) \mapsto \mathrm{isContr}(T(Y, f))$ chuyển @prop:scir-cover-contractible sang $(X, e)$, vì $\mathrm{code} \equiv P_{(\mathbb{Z}, \mathrm{succ})}$.

Chiều ngược lại. Cho $T(X, e)$ co rút được với tâm $(x_0, u_0)$. Điều cần chứng minh là một mệnh đề, và tồn tại thuần túy một đường $r : x_0 = \mathrm{base}$, theo @ex:trnc-circle-truncations và @thm:trnc-paths. Vậy ta được phép dùng $r$. Đặt $u := \mathrm{transport}(r, u_0) : X$. Theo @thm:eqvt-fundamental-identity, ánh xạ $p \mapsto \mathrm{transport}^{P}(p, u)$ là một tương đương $(\mathrm{base} = \mathrm{base}) \simeq X$. Cùng với @thm:scir-loops, ta được $G : \mathbb{Z} \simeq X$, $G(z) := \mathrm{transport}^P(\mathrm{loop}^z, u)$. Theo phần 1 của @lem:scir-powers và phần 1 của @prop:pths-transport-laws,
$$ G(\mathrm{succ}(z)) = \mathrm{transport}^P(\mathrm{loop}, G(z)) = e(G(z)) , $$
trong đó đường thứ hai là phép tính của $P_{(X, e)}$ dọc theo $\mathrm{loop}$, như với $\tau$ trong @eq:scir-tau. Theo @thm:pths-sigma-paths, một đường $(\mathbb{Z}, \mathrm{succ}) = (X, e)$ là một đường $\mathrm{ua}(G)$ cùng với một đường từ kết quả vận chuyển của $\mathrm{succ}$ tới $e$. Theo @lem:uafe-transport-ua và @prop:pths-transport-functions, kết quả vận chuyển có ánh xạ nền là $G \circ \mathrm{succ} \circ G^{-1}$. Các đường ở trên cho $G \circ \mathrm{succ} \circ G^{-1} \sim e$. Tính ngoại diên của hàm và @thm:uafe-equivalence-property biến điều này thành một đường giữa các tương đương.

Vì sao cần từ “thuần túy”. Gọi $C$ là kiểu của các cặp $(X, e)$ có không gian toàn phần co rút được, và gọi $c_0$ là cặp $(\mathbb{Z}, \mathrm{succ})$. Giả sử $k$ cho một đường $(X, e) = (\mathbb{Z}, \mathrm{succ})$ với mỗi phần tử của $C$. Tính co rút được là một mệnh đề, nên $k$ nâng lên thành các đường trong $C$, và $C$ co rút được với tâm $c_0$. Khi đó kiểu vòng của nó tại $c_0$ co rút được. Cũng theo nhận xét đó, kiểu này tương đương với kiểu vòng của $(\mathbb{Z}, \mathrm{succ})$ trong $\sum_{Y} (Y \simeq Y)$. Nhưng phép dựng ở trên với $G := \mathrm{succ}$ cho một vòng ở đó có thành phần thứ nhất là $\mathrm{ua}(\mathrm{succ})$. Nếu vòng này là $\mathrm{refl}$ thì phép vận chuyển dọc theo $\mathrm{ua}(\mathrm{succ})$ sẽ là ánh xạ đồng nhất, nên $\mathrm{pos}(0) = \mathrm{zero}$. Ánh xạ $\mathbb{Z} \to \mathbf{2}$ đưa $\mathrm{zero}$ tới $0_{\mathbf{2}}$ và đưa mọi số nguyên khác tới $1_{\mathbf{2}}$ biến đường này thành $1_{\mathbf{2}} = 0_{\mathbf{2}}$, trái với @prop:mltt-true-false. Vậy kiểu vòng không co rút được, và không tồn tại $k$ nào như vậy. Lý do là việc chọn $u$ trong chứng minh. Cặp $(X, e)$ có nhiều đường tới $(\mathbb{Z}, \mathrm{succ})$, mỗi $u$ một đường, và không đường nào tốt hơn các đường khác.
:::

::: solution exr:scir-free-hom
Phần 1. Trước hết, $\mathrm{red}(u v) = \sigma_v(\mathrm{red}(u))$ với mọi từ $u$ và $v$, nhờ quy nạp theo $v$, vì $\mathrm{red}(u v x) \equiv \sigma_x(\mathrm{red}(u v))$. Với một từ rút gọn $u$, điều này nói rằng $\mathrm{red}(u v) = \sigma_v(u)$.

Ta chứng minh $\sigma_{\mathrm{red}(v)}(u) = \sigma_v(u)$ bằng quy nạp theo $v$. Với $\varnothing$, cả hai vế đều là $u$. Với $v x$, đặt $w := \mathrm{red}(v)$, nên $\mathrm{red}(v x) \equiv \sigma_x(w)$. Nếu $w \equiv w' \bar{x}$ thì $\sigma_x(w) = w'$, và
$$ \sigma_x(\sigma_w(u)) \equiv \sigma_x(\sigma_{\bar{x}}(\sigma_{w'}(u))) = \sigma_{w'}(u) , $$
vì $\sigma_x$ và $\sigma_{\bar{x}}$ là nghịch đảo của nhau. Trong trường hợp còn lại, $\sigma_x(w) = w x$, và $\sigma_{w x}(u) \equiv \sigma_x(\sigma_w(u))$. Vậy trong cả hai trường hợp, $\sigma_{\mathrm{red}(v x)}(u) = \sigma_x(\sigma_w(u))$. Theo giả thiết quy nạp, vế này bằng $\sigma_x(\sigma_v(u)) \equiv \sigma_{v x}(u)$.

Bây giờ cho $u$, $v$ và $w$ là các từ rút gọn. Khi đó $(u \cdot v) \cdot w = \sigma_w(\sigma_v(u))$. Ở phía kia,
$$ u \cdot (v \cdot w) = \sigma_{\mathrm{red}(v w)}(u) = \sigma_{v w}(u) = \sigma_w(\sigma_v(u)) , $$
trong đó đường cuối cùng có được nhờ quy nạp theo $w$.

Phần 2. Với các chữ cái, đặt $h(a^{+}) := h(a)$ và $h(a^{-}) := h(a)^{-1}$, nên $h(\bar{x})\, h(x) = 1$. Với các từ, đặt $M(\varnothing) := 1$ và $M(v x) := M(v)\, h(x)$. Khi đó $M(u v) = M(u)\, M(v)$ nhờ quy nạp theo $v$. Với một từ rút gọn $w$, ta có $M(\sigma_x(w)) = M(w)\, h(x)$. Nếu $w \equiv w' \bar{x}$ thì vế phải là $M(w')\, h(\bar{x})\, h(x) = M(w')$, và trong trường hợp còn lại, hai vế trùng nhau theo phán đoán. Vậy $M(\mathrm{red}(v)) = M(v)$ nhờ quy nạp theo $v$. Gọi $H$ là $M$ trên các từ rút gọn. Khi đó $H(u \cdot v) = M(\mathrm{red}(u v)) = M(u v) = H(u)\, H(v)$, và $H(a^{+}) = h(a)$.

Cho $H'$ là một đồng cấu khác như vậy. Nó đưa $\varnothing$ tới $1$. Vì $a^{+} \cdot a^{-} = \varnothing$, nó đưa $a^{-}$ tới $h(a)^{-1}$. Nếu $v x$ là rút gọn thì $v \cdot x = \sigma_x(v) = v x$, nên $H'(v x) = H'(v)\, h(x)$. Theo quy nạp theo độ dài, $H'(u) = H(u)$ với mỗi từ rút gọn $u$. Tính ngoại diên của hàm cho một đường giữa các đồng cấu, vì $G$ là một tập hợp. Đây là tính chất phổ dụng của @thm:pres-universal trong A3.

Phần 3. Trong phần 1, phần việc chính là phép xét trường hợp cho $\sigma_x(w)$. Nó cho thấy rút gọn $v$ trước không làm thay đổi dạng rút gọn của $u v$. Trong @thm:scir-bouquet, phần việc chính là tương đương của phần 1. Khi đó tính kết hợp có được mà không tốn thêm công, từ tính kết hợp của phép nối. A3 có một chứng minh thứ ba trong @prop:pres-free-is-group, với tính duy nhất của các dạng rút gọn trong @thm:pres-reduced-unique.
:::

::: solution exr:scir-lean
```lean
import Mathlib.Topology.Covering.FundamentalGroupCircle

instance : Fact ((0 : ℝ) < 1) := ⟨one_pos⟩

/-- The loop that goes around the circle `AddCircle 1` three times backward. -/
example : AddCircle.windingNumber (x := ((0 : ℝ) : AddCircle (1 : ℝ)))
    (.of (.mk (AddCircle.zsmulLoop 1 0 (-3)))) = -3 :=
  AddCircle.windingNumber_zsmulLoop 0 (-3)

/-- The winding number of a product of two classes is the sum. -/
example (γ δ : FundamentalGroup (AddCircle (1 : ℝ)) ((0 : ℝ) : AddCircle (1 : ℝ))) :
    AddCircle.windingNumber (γ * δ) =
      AddCircle.windingNumber γ + AddCircle.windingNumber δ := by
  simp [AddCircle.windingNumber, map_mul]
```

Lời giải này đã được kiểm tra bằng Lean 4.36.0 và Mathlib trên máy kiểm thử của chúng tôi.

Khẳng định thứ nhất là bổ đề `AddCircle.windingNumber_zsmulLoop` của Mathlib. Khẳng định thứ hai đúng vì Mathlib dựng số vòng quấn như một đồng cấu, nên `simp` với `map_mul` chứng minh được nó. Điều này khớp với phần 3 của @prop:scir-winding. Mathlib định nghĩa số vòng quấn bằng cách nâng các vòng lên đường thẳng thực, như trong @thm:fgrp-circle của G5. Trong chương này, đường nâng là một phép vận chuyển trong họ $\mathrm{code}$.
:::
