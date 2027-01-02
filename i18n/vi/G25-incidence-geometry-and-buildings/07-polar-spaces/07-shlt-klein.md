---
title: "Hai họ và mặt bậc hai Klein"
source: content/G25-incidence-geometry-and-buildings/07-polar-spaces/07-shlt-klein.md
source_hash: "59d9b7d9"
translator: agent
reviewed_by: ""
---

Trong lưới của @sec:shlt-opening, các đường thẳng chia thành hai lớp, các hàng và các cột. Hai hàng không cắt nhau, một hàng và một cột cắt nhau tại một điểm, và mỗi điểm nằm trên một đường thẳng của mỗi lớp. Trong mục này, ta chứng minh rằng điều tương tự xảy ra với mặt bậc hai $x_1 y_1 + \dots + x_n y_n$ trong mỗi số chiều và trên mỗi trường. Sau đó ta xét trường hợp $n = 3$, mặt bậc hai Klein. Các điểm của mặt bậc hai này là các đường thẳng của một không gian xạ ảnh có số chiều $3$, và hai lớp mặt phẳng của mặt bậc hai này là các điểm và các mặt phẳng của không gian xạ ảnh đó.

## Phần bù trực giao trong một không gian không suy biến

Trước hết ta cần một ít đại số tuyến tính. Một dạng song tuyến tính đối xứng hoặc thay phiên $B$ trên $V$ là không suy biến nếu $0$ là vectơ duy nhất trực giao với toàn bộ $V$. Với một tập con $X$ của $V$, gọi $X^\perp$ là tập các vectơ $v$ sao cho $B(x, v) = 0$ với mọi $x \in X$.

::: lemma lem:shlt-perp-dim (Số chiều của các phần bù trực giao) {lean="none: this library has not stated it yet"}
Giả sử $B$ là một dạng song tuyến tính đối xứng hoặc thay phiên không suy biến trên một không gian $V$ có số chiều hữu hạn $m$, và giả sử $X$, $Y$ là các không gian con. Khi đó:

1. $\dim X^\perp = m - \dim X$;
2. $(X^\perp)^\perp = X$;
3. $(X \cap Y)^\perp = X^\perp + Y^\perp$.
:::

::: proof
1. Giả sử $x_1, \dots, x_k$ là một cơ sở của $X$. Khi đó $X^\perp$ là tập các nghiệm $v$ của $k$ phương trình tuyến tính $B(x_i, v) = 0$. Giả sử $\sum_i c_i B(x_i, v) = 0$ với mọi $v$. Khi đó $B(\sum_i c_i x_i, v) = 0$ với mọi $v$, nên $\sum_i c_i x_i = 0$ và mọi $c_i$ bằng $0$. Vậy $k$ phương trình này độc lập, và các nghiệm của các phương trình này tạo thành một không gian con có số chiều $m - k$.
2. Mỗi $x \in X$ trực giao với mỗi vectơ của $X^\perp$, nên $X \subseteq (X^\perp)^\perp$. Theo phần 1, cả hai không gian con này có số chiều $\dim X$.
3. Một vectơ trực giao với $X^\perp + Y^\perp$ khi và chỉ khi vectơ đó trực giao với $X^\perp$ và với $Y^\perp$. Theo phần 2, điều này cho $(X^\perp + Y^\perp)^\perp = X \cap Y$. Ta áp dụng $\perp$ cho cả hai vế và lại dùng phần 2.
:::

## Hai họ

Trong phần này, $F$ là một trường, $n \ge 1$, và $Q = x_1 y_1 + \dots + x_n y_n$ trên $V = F^{2n}$. Giả sử $e_i$ và $f_i$ là các vectơ đơn vị của $x_i$ và $y_i$. Khi đó $B(e_i, f_i) = 1$, và mọi giá trị khác của $B$ trên các vectơ đơn vị bằng $0$. Vậy một vectơ trực giao với mọi vectơ đơn vị là $0$, và $B$ không suy biến. Các không gian con $\langle e_1, \dots, e_n \rangle$ và $\langle f_1, \dots, f_n \rangle$ là hoàn toàn kỳ dị có số chiều $n$, và theo phần 3 của @lem:shlt-split, áp dụng $n$ lần, $n$ là số chiều lớn nhất của một không gian con hoàn toàn kỳ dị. Gọi $\mathcal{M}$ là tập các không gian con hoàn toàn kỳ dị có số chiều $n$.

Giả sử $n \ge 2$. Theo @thm:shlt-forms và @thm:shlt-maximal, các phần tử của $\mathcal{M}$ là các không gian con kỳ dị tối đại của không gian cực của $Q$. Mỗi không gian con hoàn toàn kỳ dị nằm trong một phần tử của $\mathcal{M}$. Với $n = 1$, tập $\mathcal{M}$ có hai phần tử $\langle e_1 \rangle$ và $\langle f_1 \rangle$, và không gian con hoàn toàn kỳ dị duy nhất có số chiều $0$ là $0$. Với $U \in \mathcal{M}$, ta có $U \subseteq U^\perp$, vì $U$ là hoàn toàn kỳ dị, và $\dim U^\perp = n$ theo @lem:shlt-perp-dim. Vậy $U^\perp = U$.

Với $U, U' \in \mathcal{M}$, đặt $c(U, U') = n - \dim(U \cap U')$. Ta nói $U$ và $U'$ kề nhau nếu $c(U, U') = 1$. Trong lưới, $c$ bằng $0$ với một đường thẳng và chính đường thẳng đó, bằng $1$ với một hàng và một cột, và bằng $2$ với hai hàng hoặc hai cột. Kế hoạch:

1. Một không gian con hoàn toàn kỳ dị $K$ có số chiều $n - 1$ nằm trong đúng hai phần tử của $\mathcal{M}$, vì $K^\perp / K$ là một mặt phẳng hyperbolic có hai điểm kỳ dị.
2. Nếu ta đi từ một phần tử của $\mathcal{M}$ đến một phần tử kề với phần tử đó, thì số $c$ đến một phần tử thứ ba cố định thay đổi đúng $1$.
3. Hai phần tử bất kỳ của $\mathcal{M}$ được nối bởi một dãy các phần tử kề nhau.
4. Vậy tính chẵn lẻ của $c(U_0, U)$ với một $U_0$ cố định chia $\mathcal{M}$ thành hai lớp.

::: theorem thm:shlt-two-families (Hai họ không gian con tối đại) {lean="none: this library has not stated it yet"}
Giả sử $F$ là một trường, $n \ge 1$, và $Q = x_1 y_1 + \dots + x_n y_n$ trên $F^{2n}$, với $\mathcal{M}$ và $c$ như trên.

1. Mỗi không gian con hoàn toàn kỳ dị có số chiều $n - 1$ nằm trong đúng hai phần tử của $\mathcal{M}$.
2. Quan hệ "$c(U, U')$ là số chẵn" là một quan hệ tương đương trên $\mathcal{M}$ có đúng hai lớp.
3. Mỗi không gian con hoàn toàn kỳ dị có số chiều $n - 1$ nằm trong một phần tử của mỗi lớp.
4. Hai phần tử $U$, $U'$ của $\mathcal{M}$ với $U \cap U' = 0$ nằm trong cùng một lớp khi và chỉ khi $n$ chẵn.
:::

::: proof
Bước 1. Giả sử $K$ là hoàn toàn kỳ dị có số chiều $n - 1$. Theo các nhận xét ở trên, $K$ nằm trong một phần tử $U_1$ của $\mathcal{M}$. Mỗi phần tử của $\mathcal{M}$ chứa $K$ nằm trong $K^\perp$, và $\dim K^\perp = n + 1$ theo @lem:shlt-perp-dim. Trên không gian $\bar{V} = K^\perp / K$ có số chiều $2$, đặt $\bar{Q}(v + K) = Q(v)$. Dạng này được xác định tốt, vì $Q(v + k) = Q(v) + B(v, k) + Q(k) = Q(v)$ với $v \in K^\perp$ và $k \in K$. Dạng song tuyến tính của dạng này là $\bar{B}(v + K, w + K) = B(v, w)$. Nếu $v \in K^\perp$ và $B(v, K^\perp) = 0$, thì $v \in (K^\perp)^\perp = K$. Vậy $\bar{B}$ không suy biến. Các phần tử của $\mathcal{M}$ chứa $K$ tương ứng với các điểm kỳ dị của $\bar{V}$, qua $U \mapsto U / K$. Một trong các điểm này là $\langle \bar{u} \rangle = U_1 / K$. Chọn $\bar{w}$ với $\bar{B}(\bar{u}, \bar{w}) = 1$, và thay $\bar{w}$ bằng $\bar{w} - \bar{Q}(\bar{w}) \bar{u}$. Khi đó $\bar{Q}(\bar{w}) = 0$ và
$$ \bar{Q}(\alpha \bar{u} + \beta \bar{w}) = \alpha \beta. $$
Vậy $\bar{V}$ có đúng hai điểm kỳ dị, $\langle \bar{u} \rangle$ và $\langle \bar{w} \rangle$. Điều này chứng minh phần 1.

Bước 2. Giả sử $U_1, U_2 \in \mathcal{M}$ kề nhau, đặt $K = U_1 \cap U_2$, và giả sử $U' \in \mathcal{M}$. Ta chứng minh rằng $c(U_1, U')$ và $c(U_2, U')$ sai khác nhau đúng $1$. Đặt $J = K \cap U'$. Khi đó $(U_i \cap U') \cap K = J$, và $K$ là một siêu phẳng của $U_i$. Vậy không gian con $U_i \cap U'$ có số chiều $\dim J$ hoặc $\dim J + 1$.

Giả sử cả hai số chiều đều là $\dim J + 1$. Chọn $p_i \in (U_i \cap U') \setminus K$ với $i = 1, 2$. Khi đó $B(p_1, p_2) = 0$, vì cả hai vectơ nằm trong $U'$, và $B(p_2, K) = 0$, vì cả $p_2$ và $K$ nằm trong $U_2$. Vậy $p_2$ trực giao với $U_1 = K + \langle p_1 \rangle$. Khi đó $U_1 + \langle p_2 \rangle$ là hoàn toàn kỳ dị, vì $Q(u + t p_2) = Q(u) + t B(u, p_2) + t^2 Q(p_2) = 0$ với $u \in U_1$. Nhưng $p_2 \notin U_1$, vì $p_2 \notin K = U_1 \cap U_2$. Điều này cho một không gian con hoàn toàn kỳ dị có số chiều $n + 1$, và điều đó không thể xảy ra.

Giả sử cả hai số chiều đều là $\dim J$. Khi đó $U_1 \cap U' = J = U_2 \cap U'$. Theo @lem:shlt-perp-dim và $U'^\perp = U'$,
$$ (U' \cap K^\perp)^\perp = U' + K, \qquad \dim (U' + K) = n + (n - 1) - \dim J. $$
Vậy $\dim (U' \cap K^\perp) = 2n - \dim(U' + K) = \dim J + 1$. Chọn $u \in U' \cap K^\perp$ với $u \notin J$. Khi đó $u \notin K$, vì $u \in U'$. Không gian con $K + \langle u \rangle$ là hoàn toàn kỳ dị có số chiều $n$, như trong đoạn trước, và không gian con này chứa $K$. Theo Bước 1, không gian con này là $U_1$ hoặc $U_2$. Vậy $u \in U_i \cap U' = J$, và điều này sai.

Bước 3. Giả sử $U, U' \in \mathcal{M}$ với $U \ne U'$. Chọn $p \in U' \setminus U$. Vì $p \notin U = U^\perp$, ánh xạ tuyến tính $B(p, \cdot)$ khác $0$ trên $U$, và hạt nhân $H = U \cap p^\perp$ của ánh xạ này là một siêu phẳng của $U$. Hạt nhân này chứa $U \cap U'$, vì $p \in U'$. Không gian con $W = H + \langle p \rangle$ là hoàn toàn kỳ dị có số chiều $n$, và $W \cap U = H$, nên $W$ kề với $U$. Ngoài ra $W \cap U'$ chứa $(U \cap U') + \langle p \rangle$, nên $c(W, U') < c(U, U')$. Bằng quy nạp theo $c(U, U')$, có một dãy $U = W_0, W_1, \dots, W_k = U'$ trong đó $W_{i - 1}$ và $W_i$ kề nhau với mỗi $i$.

Bước 4. Cố định $U_0 \in \mathcal{M}$ và gọi $\varepsilon(U) \in \{0, 1\}$ là số dư của $c(U_0, U)$ modulo $2$. Giả sử $U, U' \in \mathcal{M}$, với một dãy $W_0, \dots, W_k$ từ $U$ đến $U'$ như trong Bước 3. Theo Bước 2, số $c(U, W_i)$ thay đổi $1$ ở mỗi bước, và số này bắt đầu bằng $c(U, U) = 0$. Vậy $c(U, U') \equiv k \pmod 2$. Tương tự, $c(U_0, U') \equiv c(U_0, U) + k \pmod 2$. Kết hợp lại,
$$ c(U, U') \equiv \varepsilon(U) + \varepsilon(U') \pmod 2. $$
Vậy $c(U, U')$ chẵn khi và chỉ khi $\varepsilon(U) = \varepsilon(U')$. Đây là một quan hệ tương đương có nhiều nhất hai lớp. Theo Bước 1, mỗi $K$ hoàn toàn kỳ dị có số chiều $n - 1$ nằm trong đúng hai phần tử $U_1, U_2$ của $\mathcal{M}$. Hai phần tử này cắt nhau theo $K$, nên $c(U_1, U_2) = 1$ là số lẻ, và $U_1$, $U_2$ nằm trong hai lớp khác nhau. Một siêu phẳng của $U_0$ là một $K$ như vậy, nên có đúng hai lớp. Điều này chứng minh các phần 2 và 3. Với phần 4, $c(U, U') = n$ nếu $U \cap U' = 0$.
:::

Với $n \ge 2$, ta gọi hai lớp này là **hai họ không gian con kỳ dị tối đại** của không gian cực của $Q$. Với lưới, $n = 2$. Hai họ là các hàng và các cột, và hai đường thẳng rời nhau nằm trong cùng một họ, như phần 4 nói. Hàm `Families` của chương trình tính các lớp từ quy tắc của phần 2. Hàm này trả về một lỗi nếu quy tắc đó không cho một quan hệ tương đương:

```go file=examples/G25/polar/polar.go region=families
// Families splits the maximal subspaces m of a polar space of rank n over a field with q elements: class[i] is the
// parity of n - dim(m[0] ∩ m[i]). It returns an error if "n - dim(M ∩ M') is even" is not the relation "same class".
func Families(m [][]int, n, q int) ([]int, error) {
    class := make([]int, len(m))
    for i := range m {
        class[i] = (n - Dim(common(m[0], m[i]), q)) % 2
    }
    for i := range m {
        for j := range m {
            if ((n-Dim(common(m[i], m[j]), q))%2 == 0) != (class[i] == class[j]) {
                return nil, fmt.Errorf("the subspaces %d and %d break the rule", i, j)
            }
        }
    }
    return class, nil
}
```

Các phép kiểm thử chạy hàm này với $n = 2, 3$ trên $\mathbb{F}_2$ và $\mathbb{F}_3$, và với $n = 4$ trên $\mathbb{F}_2$. Trong mỗi trường hợp, hai lớp có cùng số phần tử, và mỗi không gian con hoàn toàn kỳ dị có số chiều $n - 1$ nằm trong một phần tử của mỗi lớp.

::: example ex:shlt-planes-meet (Các mặt phẳng của mặt bậc hai trong $\mathbf{P}^5(\mathbb{F}_2)$)
Lấy $Q = x_1 y_1 + x_2 y_2 + x_3 y_3$ trên $\mathbb{F}_2$. Theo @ex:shlt-count-examples, có $30$ mặt phẳng kỳ dị, và chương trình tìm thấy hai họ, mỗi họ gồm $15$ mặt phẳng. Cố định một mặt phẳng $U$. Hai mặt phẳng khác nhau của cùng một họ có $c$ chẵn, nên $c = 2$, và hai mặt phẳng đó cắt nhau tại một điểm. Các mặt phẳng của hai họ khác nhau có $c = 1$ hoặc $c = 3$. Vậy hai mặt phẳng đó cắt nhau theo một đường thẳng, hoặc rời nhau. Chương trình tìm thấy rằng $14$ mặt phẳng cắt $U$ tại một điểm, $7$ mặt phẳng cắt $U$ theo một đường thẳng, và $8$ mặt phẳng rời $U$. Số $7$ cũng suy ra từ phần 3: mỗi đường thẳng trong $7$ đường thẳng của $U$ nằm trong đúng một mặt phẳng của họ kia.
:::

## Tương ứng Klein

Bây giờ giả sử $E = F^4$ với các vectơ đơn vị $e_1, \dots, e_4$. Các đường thẳng của $\mathbf{P}^3(F) = \mathbf{P}(E)$ là các không gian con có số chiều $2$ của $E$. Ta dùng bình phương ngoài $\Lambda^2 E$. Không gian này có số chiều $6$, với cơ sở gồm các $e_{ij} = e_i \wedge e_j$ với $i < j$ (@thm:wedge-basis). Với một đường thẳng $L = \langle u, v \rangle$, vectơ
$$ u \wedge v = \sum_{i < j} (u_i v_j - u_j v_i) \, e_{ij} $$
khác $0$, và một cơ sở khác của $L$ nhân vectơ này với một số khác $0$. Vậy vectơ này cho một điểm $\kappa(L) = \langle u \wedge v \rangle$ của $\mathbf{P}(\Lambda^2 E)$. Các tọa độ $x_{ij} = u_i v_j - u_j v_i$ của điểm này là các tọa độ Plücker của $L$, và $\kappa$ là đơn ánh (@def:wedge-decomposable, @prop:wedge-subspace). Trên $\Lambda^2 E$, đặt
$$ Q(x) = x_{12} x_{34} - x_{13} x_{24} + x_{14} x_{23}. $$ {#eq:shlt-klein}
Trong các tọa độ $x_{12}, -x_{13}, x_{14}$ và $x_{34}, x_{24}, x_{23}$, đây là dạng $x_1 y_1 + x_2 y_2 + x_3 y_3$. Vậy @thm:shlt-two-families áp dụng được với $n = 3$. Không gian cực của $Q$ là mặt bậc hai Klein. Không gian cực này có hạng $3$, và các không gian con kỳ dị tối đại của không gian cực này là các mặt phẳng. Ta gọi ánh xạ $\kappa$ là **tương ứng Klein**.

Đặt $e_{1234} = e_1 \wedge e_2 \wedge e_3 \wedge e_4$, và gọi $B$ là dạng song tuyến tính của $Q$. Ta dùng đồng nhất thức
$$ \omega \wedge \omega' = B(\omega, \omega') \, e_{1234} \qquad \text{với } \omega, \omega' \in \Lambda^2 E. $$ {#eq:shlt-wedge-form}
Để chứng minh đồng nhất thức này, ta tính cả hai vế với $\omega = \sum x_{ij} e_{ij}$ và $\omega' = \sum x'_{ij} e_{ij}$. Theo phần 4 của @prop:wedge-product-rules, $e_{ij} \wedge e_{kl} = 0$ nếu $\{i, j\}$ và $\{k, l\}$ giao nhau, và
$$ e_{12} \wedge e_{34} = e_{1234}, \qquad e_{13} \wedge e_{24} = -e_{1234}, \qquad e_{14} \wedge e_{23} = e_{1234}. $$
Theo phần 2 của cùng mệnh đề đó, $e_{kl} \wedge e_{ij} = e_{ij} \wedge e_{kl}$. Vậy vế trái của @eq:shlt-wedge-form là
$$ \big( x_{12} x'_{34} + x_{34} x'_{12} - x_{13} x'_{24} - x_{24} x'_{13} + x_{14} x'_{23} + x_{23} x'_{14} \big) \, e_{1234}, $$
và hệ số là $Q(\omega + \omega') - Q(\omega) - Q(\omega')$.

Định lý tiếp theo chuyển các đường thẳng cắt nhau của $\mathbf{P}^3(F)$ thành các điểm cộng tuyến của mặt bậc hai Klein. @fig:shlt-klein cho thấy phần 3 của định lý. Các đường thẳng đi qua một điểm $p$ trong một mặt phẳng $W$ được biến thành các điểm của một đường thẳng của mặt bậc hai.

::: figure fig:shlt-klein {fig=g25-shlt-klein width=0.85}
Một chùm phẳng và ảnh của chùm phẳng đó. Bên trái: các đường thẳng $pa$, $pc$ và $pb$ đi qua điểm $p$ và nằm trong mặt phẳng $W$, nên các đường thẳng này là phần tử của $[p, W]$. Bên phải: ảnh của các đường thẳng này qua $\kappa$ nằm trên một đường thẳng của mặt bậc hai Klein, và $\kappa([p, W])$ là toàn bộ đường thẳng này.
:::

::: theorem thm:shlt-klein (Tương ứng Klein) {lean="none: this library has not stated it yet"}
Giả sử $F$ là một trường, $E = F^4$, và $Q$ như trong @eq:shlt-klein.

1. Ánh xạ $\kappa$ là một song ánh từ các đường thẳng của $\mathbf{P}^3(F)$ đến các điểm kỳ dị của $Q$.
2. Hai đường thẳng $L$ và $L'$ cắt nhau khi và chỉ khi $B(\kappa(L), \kappa(L')) = 0$, nghĩa là khi và chỉ khi $\kappa(L)$ và $\kappa(L')$ cộng tuyến trong mặt bậc hai Klein.
3. Với một điểm $p$ và một mặt phẳng $W$ của $\mathbf{P}^3(F)$ với $p \in W$, gọi $[p, W]$ là tập các đường thẳng $L$ với $p \in L \subseteq W$. Các đường thẳng của mặt bậc hai Klein là các tập $\kappa([p, W])$.
4. Gọi hình sao $\mathrm{St}(p)$ là tập các đường thẳng đi qua một điểm $p$, và gọi tập $\mathrm{Pl}(W)$ là tập các đường thẳng nằm trong một mặt phẳng $W$. Các mặt phẳng kỳ dị của mặt bậc hai Klein là các tập $\kappa(\mathrm{St}(p))$ và $\kappa(\mathrm{Pl}(W))$. Hai loại này là hai họ.
:::

::: proof
1. Theo @thm:wedge-decomposable với $n = 4$, một vectơ $\omega \ne 0$ của $\Lambda^2 E$ có dạng $u \wedge v$ khi và chỉ khi $Q(\omega) = 0$. Ở đây $u, v$ độc lập theo @thm:wedge-independence. Vậy ảnh của $\kappa$ là tập các điểm kỳ dị, và $\kappa$ là đơn ánh.
2. Giả sử $L = \langle u, v \rangle$ và $L' = \langle u', v' \rangle$. Hai đường thẳng này cắt nhau khi và chỉ khi $u, v, u', v'$ phụ thuộc. Theo @thm:wedge-independence, điều này đúng khi và chỉ khi $u \wedge v \wedge u' \wedge v' = 0$. Theo @eq:shlt-wedge-form và tính kết hợp, tích này là $B(u \wedge v, u' \wedge v') \, e_{1234}$, và $e_{1234} \ne 0$. Cách phát biểu thứ hai là phần 2 của @thm:shlt-forms.
3. Ta dùng cùng một chữ cái cho một vectơ và cho điểm mà vectơ đó sinh ra. Giả sử $W = \langle p, a, b \rangle$. Các đường thẳng trong $[p, W]$ là các đường thẳng $\langle p, s a + t b \rangle$, mỗi đường thẳng ứng với một điểm $\langle s a + t b \rangle$ của đường thẳng $\langle a, b \rangle$. Ảnh của các đường thẳng này là các điểm $\langle p \wedge (s a + t b) \rangle = \langle s \, (p \wedge a) + t \, (p \wedge b) \rangle$. Đây là mọi điểm của không gian con $\langle p \wedge a, p \wedge b \rangle$ có số chiều $2$, và không gian con này là hoàn toàn kỳ dị. Ngược lại, một đường thẳng của mặt bậc hai Klein chứa hai điểm khác nhau $\kappa(L)$ và $\kappa(L')$. Theo phần 2, hai đường thẳng $L$ và $L'$ cắt nhau tại một điểm $p$, và hai đường thẳng đó sinh ra một mặt phẳng $W$. Khi đó đường thẳng của mặt bậc hai là $\kappa([p, W])$, theo phần đầu của chứng minh này với $L = \langle p, a \rangle$ và $L' = \langle p, b \rangle$.
4. Ánh xạ $a \mapsto p \wedge a$ là tuyến tính từ $E$ đến $\Lambda^2 E$, với hạt nhân $\langle p \rangle$ theo @thm:wedge-independence. Vậy ảnh của ánh xạ này là một không gian con có số chiều $3$. Mọi vectơ của ảnh có dạng $p \wedge a$, nên các vectơ này là kỳ dị, và ảnh là $\kappa(\mathrm{St}(p))$ cùng với $0$. Giả sử $W$ có cơ sở $w_1, w_2, w_3$, và mở rộng cơ sở này thành một cơ sở $w_1, \dots, w_4$ của $E$. Các vectơ $w_1 \wedge w_2$, $w_1 \wedge w_3$, $w_2 \wedge w_3$ là một phần của cơ sở của $\Lambda^2 E$ trong @thm:wedge-basis ứng với cơ sở này, nên các vectơ này độc lập. Mỗi vectơ của không gian con sinh bởi các vectơ này là một 2-vectơ của $\Lambda^2 W$. Theo @thm:wedge-decomposable cho $W$, với $n = 3$, vectơ đó là khả phân, vì không có bốn chỉ số trong $\{1, 2, 3\}$. Vậy không gian con có số chiều $3$ này là hoàn toàn kỳ dị, và các điểm của không gian con này là ảnh của các đường thẳng nằm trong $W$. Ngược lại, giả sử $T$ là một mặt phẳng kỳ dị của mặt bậc hai Klein. Mặt phẳng này chứa ba điểm $\kappa(L_1)$, $\kappa(L_2)$, $\kappa(L_3)$ không cùng nằm trên một đường thẳng của mặt bậc hai. Các đường thẳng $L_1, L_2, L_3$ đôi một cắt nhau, và theo phần 3, ba đường thẳng này không nằm trong cùng một tập $[p, W]$. Đặt $p = L_1 \cap L_2$. Nếu $p \in L_3$, thì cả ba đường thẳng nằm trong $\mathrm{St}(p)$, và $T = \kappa(\mathrm{St}(p))$, vì cả hai là các không gian con có số chiều $3$ của $\Lambda^2 E$ chứa ba vectơ độc lập. Nếu $p \notin L_3$, thì $L_3$ cắt $L_1$ và $L_2$ tại hai điểm khác nhau, nên $L_3$ nằm trong mặt phẳng $W = \langle L_1, L_2 \rangle$, và tương tự $T = \kappa(\mathrm{Pl}(W))$.

Với các họ, ta tính $c$. Hai hình sao khác nhau $\mathrm{St}(p)$ và $\mathrm{St}(p')$ có một đường thẳng chung duy nhất $pp'$, và hai tập khác nhau $\mathrm{Pl}(W)$ và $\mathrm{Pl}(W')$ có một đường thẳng chung duy nhất $W \cap W'$. Vậy trong cả hai trường hợp, $c = 3 - 1 = 2$. Một hình sao $\mathrm{St}(p)$ và một tập $\mathrm{Pl}(W)$ có các đường thẳng chung $[p, W]$ nếu $p \in W$, và không có đường thẳng chung nào nếu $p \notin W$. Vậy $c = 1$ hoặc $c = 3$. Theo @thm:shlt-two-families, các hình sao tạo thành một họ và các tập $\mathrm{Pl}(W)$ tạo thành họ kia.
:::

Hàm `Plucker` tính các tọa độ $x_{ij}$, và `Klein` là dạng @eq:shlt-klein. Hàm `Lines` liệt kê các đường thẳng của $\mathbf{P}^3(\mathbb{F}_q)$, mỗi đường thẳng với cơ sở ở dạng bậc thang rút gọn:

```go file=examples/G25/polar/polar.go region=klein
// Lines returns the lines of P^3(F_q), each as the two rows of its reduced echelon basis.
func Lines(f Field) [][2][]int {
    var lines [][2][]int
    for _, piv := range [][2]int{{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 3}} {
        // the free places: after the pivot of the row, and not the pivot of the other row
        var free [][2]int
        for r := range 2 {
            for c := piv[r] + 1; c < 4; c++ {
                if c != piv[0] && c != piv[1] {
                    free = append(free, [2]int{r, c})
                }
            }
        }
        vals := make([]int, len(free))
        for {
            u, v := make([]int, 4), make([]int, 4)
            u[piv[0]], v[piv[1]] = 1, 1
            for i, fc := range free {
                if fc[0] == 0 {
                    u[fc[1]] = vals[i]
                } else {
                    v[fc[1]] = vals[i]
                }
            }
            lines = append(lines, [2][]int{u, v})
            i := len(vals) - 1
            for i >= 0 && vals[i] == f.Q-1 {
                vals[i] = 0
                i--
            }
            if i < 0 {
                break
            }
            vals[i]++
        }
    }
    return lines
}

// Plucker returns (p12, p13, p14, p23, p24, p34) with pij = u_i v_j - u_j v_i.
func Plucker(f Field, u, v []int) []int {
    var p []int
    for i := range 4 {
        for j := i + 1; j < 4; j++ {
            p = append(p, f.Add(f.Mul(u[i], v[j]), f.Neg(f.Mul(u[j], v[i]))))
        }
    }
    return p
}

// Klein is the quadratic form x12 x34 - x13 x24 + x14 x23 on F^6.
func Klein(f Field) Form {
    c := grid(6, 6)
    c[0][5], c[1][4], c[2][3] = 1, f.Neg(1), 1
    return Quadratic(f, c)
}
```

Trên $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_4$, các phép kiểm thử kiểm tra các phần 1, 2 và 4 của định lý. Trên $\mathbb{F}_2$, mặt bậc hai Klein có $35$ điểm và $30$ mặt phẳng, và $\mathbf{P}^3(\mathbb{F}_2)$ có $35$ đường thẳng, $15$ điểm và $15$ mặt phẳng. Đây là sự trùng khớp mà ta đã thấy ở cuối @sec:shlt-counts.

::: example ex:shlt-regulus (Các đường thẳng cắt ba đường thẳng chéo nhau)
Lấy các đường thẳng $L_1 = \langle e_1, e_2 \rangle$, $L_2 = \langle e_3, e_4 \rangle$ và $L_3 = \langle e_1 + e_3, e_2 + e_4 \rangle$ của $\mathbf{P}^3(F)$. Ảnh của các đường thẳng này là
$$ \kappa(L_1) = \langle e_{12} \rangle, \qquad \kappa(L_2) = \langle e_{34} \rangle, \qquad \kappa(L_3) = \langle e_{12} + e_{14} - e_{23} + e_{34} \rangle, $$
vì $(e_1 + e_3) \wedge (e_2 + e_4) = e_{12} + e_{14} + e_3 \wedge e_2 + e_{34}$. Theo @eq:shlt-wedge-form, giá trị của $B$ trên hai trong các vectơ này là hệ số của $e_{1234}$ trong tích ngoài của hai vectơ đó. Với mỗi cặp, hệ số này là $1$, nên ba đường thẳng đôi một chéo nhau. Một đường thẳng $L$ có các tọa độ $x_{ij}$ cắt cả ba đường thẳng khi và chỉ khi
$$ x_{34} = 0, \qquad x_{12} = 0, \qquad x_{12} + x_{34} - x_{14} + x_{23} = 0. $$
Vậy $x_{23} = x_{14}$, và $Q = 0$ trở thành $x_{14}^2 = x_{13} x_{24}$. Nếu $x_{13} \ne 0$, ta chuẩn hóa để có $x_{13} = 1$, và nếu $x_{13} = 0$, thì $x_{14} = 0$. Vậy các nghiệm là các điểm với $(x_{13}, x_{14}, x_{23}, x_{24}) = (s^2, st, st, t^2)$, trong đó $(s : t) \in \mathbf{P}^1(F)$. Đây là ảnh của các đường thẳng
$$ M_{(s : t)} = \langle s e_1 + t e_2, \; s e_3 + t e_4 \rangle, $$
vì $(s e_1 + t e_2) \wedge (s e_3 + t e_4) = s^2 e_{13} + st \, e_{14} + st \, e_{23} + t^2 e_{24}$. Vậy có đúng $|F| + 1$ đường thẳng cắt $L_1$, $L_2$ và $L_3$ nếu $F$ hữu hạn, và chương trình xác nhận điều này với $q = 2, 3, 4$. Các điểm $(\alpha s, \alpha t, \beta s, \beta t)$ của các đường thẳng này thỏa $x_1 x_4 = x_2 x_3$. Với $u_1 = x_1$, $v_1 = x_4$, $u_2 = x_2$ và $v_2 = x_3$, đây là lưới @eq:shlt-grid. Các đường thẳng $M_{(s : t)}$ tạo thành một họ đường thẳng của lưới, và $L_1$, $L_2$, $L_3$ nằm trong họ kia.
:::

## Không gian các đường thẳng trên một vành chia

Hình học của các đường thẳng của $\mathbf{P}^3$ cũng có nghĩa trên một vành chia $D$, hoàn toàn không cần dạng nào. Ta theo Cameron [@cameronpps, Section 8.2]. Đặt $\mathbf{P}^3(D) = \mathbf{P}(D^4)$ với không gian vectơ phải $D^4$. Đây là một không gian xạ ảnh tổng hợp có số chiều $3$ (@prop:vebl-linear, @prop:vebl-linear-dimension). Vậy theo @eq:vebl-dimension, hai mặt phẳng khác nhau cắt nhau theo một đường thẳng, một đường thẳng không nằm trong một mặt phẳng cắt mặt phẳng đó tại một điểm, và hai đường thẳng trong một mặt phẳng cắt nhau. Các tập $[p, W]$, $\mathrm{St}(p)$ và $\mathrm{Pl}(W)$ được định nghĩa như trong @thm:shlt-klein.

::: proposition prop:shlt-line-space (Không gian các đường thẳng) {lean="none: this library has not stated it yet"}
Giả sử $D$ là một vành chia. Lấy các đường thẳng của $\mathbf{P}^3(D)$ làm điểm và các tập $[p, W]$ làm đường thẳng. Khi đó:

1. đây là một không gian cực theo tiên đề, và hai điểm của không gian cực này cộng tuyến khi và chỉ khi hai đường thẳng đó của $\mathbf{P}^3(D)$ cắt nhau;
2. các không gian con kỳ dị của không gian cực này là $\emptyset$, các tập $\{L\}$, các tập $[p, W]$, các tập $\mathrm{St}(p)$ và các tập $\mathrm{Pl}(W)$, và hạng của không gian cực này là $3$;
3. mỗi đường thẳng $[p, W]$ nằm trong đúng hai không gian con kỳ dị tối đại, $\mathrm{St}(p)$ và $\mathrm{Pl}(W)$.
:::

::: proof
1. Một tập $[p, W]$ tương ứng với các điểm của một đường thẳng của $W$ không chứa $p$, nên tập này có ít nhất ba phần tử. Hai đường thẳng khác nhau $L$, $L'$ của $\mathbf{P}^3(D)$ nằm trong một tập chung $[p, W]$ chỉ khi hai đường thẳng đó cắt nhau. Khi đó $p = L \cap L'$ và $W = \langle L, L' \rangle$ được xác định bởi $L$ và $L'$, nên hình học này là một không gian tuyến tính bộ phận. Nếu $L$ và $L'$ cắt nhau tại $p$, thì hai đường thẳng đó nằm trong $[p, \langle L, L' \rangle]$, nên cộng tuyến nghĩa là cắt nhau.

Với P2, giả sử $L$ là một đường thẳng của $\mathbf{P}^3(D)$ không thuộc $[p, W]$. Có ba trường hợp.

- Nếu $p \in L$, thì $L$ cắt mọi đường thẳng của $[p, W]$.
- Nếu $p \notin L$ và $L \subseteq W$, thì $L$ cắt mọi đường thẳng của $[p, W]$, vì các đường thẳng này nằm trong mặt phẳng $W$.
- Nếu $p \notin L$ và $L \not\subseteq W$, thì $L$ cắt $W$ tại một điểm $z \ne p$. Một đường thẳng $K$ của $[p, W]$ nằm trong $W$, nên $K$ cắt $L$ khi và chỉ khi $z \in K$, nghĩa là khi và chỉ khi $K = pz$.

Vậy $L$ cắt một đường thẳng của $[p, W]$ hoặc tất cả các đường thẳng đó.

Với P3, mỗi đường thẳng $L$ có một đường thẳng chéo nhau với $L$: chọn một cơ sở $v_1, \dots, v_4$ của $D^4$ với $L = \langle v_1, v_2 \rangle$, và lấy $\langle v_3, v_4 \rangle$. Có một đường thẳng $[p, W]$, nên hình học này là một không gian cực theo tiên đề.

2. Mỗi tập trong danh sách là kỳ dị: các phần tử của tập đó đôi một cắt nhau, và với hai phần tử $L$, $L'$, tập đó chứa tập $[L \cap L', \langle L, L' \rangle]$. Trước hết ta chứng minh một sự kiện về ba đường thẳng $L_1$, $L_2$, $L_3$ đôi một cắt nhau và không nằm trong cùng một tập $[p, W]$. Đặt $p = L_1 \cap L_2$ và $W = \langle L_1, L_2 \rangle$.

Trường hợp $p \in L_3$. Khi đó $L_3 \not\subseteq W$. Giả sử $L$ là một đường thẳng cắt $L_1$, $L_2$ và $L_3$. Nếu $p \notin L$, thì $L$ cắt $L_1$ và $L_2$ tại hai điểm khác nhau, nên $L \subseteq W$. Tương tự, $L \subseteq \langle L_1, L_3 \rangle$. Hai mặt phẳng này khác nhau và cả hai chứa $L_1$, nên $L = L_1$, trái với $p \notin L$. Vậy mỗi đường thẳng $L$ như vậy thuộc $\mathrm{St}(p)$.

Trường hợp $p \notin L_3$. Khi đó $L_3$ cắt $L_1$ và $L_2$ tại hai điểm khác nhau, nên $L_3 \subseteq W$, và ba đường thẳng là ba cạnh của một tam giác trong $W$. Một đường thẳng $L \not\subseteq W$ cắt $W$ tại một điểm, và điểm này không thể nằm trên cả ba cạnh. Vậy mỗi đường thẳng cắt $L_1$, $L_2$ và $L_3$ thuộc $\mathrm{Pl}(W)$.

Bây giờ giả sử $S$ là một không gian con kỳ dị có ít nhất hai phần tử. Không gian con này chứa hai đường thẳng $L_1$, $L_2$ cắt nhau tại một điểm $p$, và do đó chứa $[p, W]$ với $W = \langle L_1, L_2 \rangle$. Nếu $S = [p, W]$, thì ta đã xong. Nếu không, giả sử $L_3 \in S \setminus [p, W]$. Theo sự kiện trên, $S \subseteq \mathrm{St}(p)$ hoặc $S \subseteq \mathrm{Pl}(W)$.

Giả sử $S \subseteq \mathrm{St}(p)$. Khi đó $L_3$ đi qua $p$, và $L_3 \not\subseteq W$, vì $L_3 \notin [p, W]$. Giả sử $K$ là một đường thẳng đi qua $p$. Nếu $K = L_3$, thì $K \in S$. Nếu không, mặt phẳng $\langle K, L_3 \rangle$ cắt $W$ theo một đường thẳng $K'$ đi qua $p$, và $K' \ne L_3$. Ở đây $K' \in [p, W] \subseteq S$, và $K \in [p, \langle K', L_3 \rangle] \subseteq S$. Vậy $S = \mathrm{St}(p)$.

Giả sử $S \subseteq \mathrm{Pl}(W)$, với $L_3 \subseteq W$ và $p \notin L_3$, và giả sử $K$ là một đường thẳng của $W$. Nếu $p \in K$, thì $K \in [p, W] \subseteq S$. Nếu không, đặt $a = K \cap L_1$, nên $a \ne p$, và đặt $r = L_2 \cap L_3$. Khi đó $r \notin L_1$, vì ba đường thẳng không cùng đi qua một điểm, nên $a \ne r$. Tập $S$ chứa $[r, W]$, vì $L_2, L_3 \in S$, và do đó chứa đường thẳng $ar$. Bây giờ $L_1$ và $ar$ là hai phần tử của $S$ đi qua $a$, nên $S$ chứa $[a, W]$, và $K \in [a, W]$. Vậy $S = \mathrm{Pl}(W)$.

Vậy danh sách là đầy đủ. Một dãy các không gian con kỳ dị khác rỗng đôi một khác nhau có dạng $\{L\} \subset [p, W] \subset T$ với $T = \mathrm{St}(p)$ hoặc $T = \mathrm{Pl}(W)$, hoặc là một phần của một dãy như vậy. Không hình sao nào nằm trong một tập $\mathrm{Pl}(W')$ hoặc trong một hình sao khác, và không tập $\mathrm{Pl}(W)$ nào nằm trong một hình sao hoặc trong một tập $\mathrm{Pl}(W')$ khác. Vậy hạng là $3$.

3. Theo phần 2, các không gian con kỳ dị tối đại là các hình sao và các tập $\mathrm{Pl}(W)$. Một hình sao $\mathrm{St}(p')$ chứa $[p, W]$ khi và chỉ khi $p' = p$, và $\mathrm{Pl}(W')$ chứa $[p, W]$ khi và chỉ khi $W' = W$.
:::

Với một trường, @thm:shlt-klein cho thấy không gian cực này là mặt bậc hai Klein. Cameron nêu hai sự kiện [@cameronpps, Section 8.2]. Một không gian cực cổ điển, theo nghĩa của @sec:shlt-classification, trong đó mỗi đường thẳng nằm trong đúng hai mặt phẳng, là một mặt bậc hai hyperbolic. Với một vành chia không giao hoán, không gian các đường thẳng là một trong các không gian cực ngoại lệ có hạng $3$ của @sec:shlt-classification. Với một $D$ không đẳng cấu với vành đối của $D$, Cameron cũng nêu một lý do. Mặt phẳng $\mathrm{St}(p)$ là một mặt phẳng xạ ảnh trên $D$, và mặt phẳng $\mathrm{Pl}(W)$ là đối ngẫu của một mặt phẳng xạ ảnh trên $D$, và đối ngẫu này là một mặt phẳng trên vành đối. Nếu $D$ không đẳng cấu với vành đối của $D$, thì không gian cực có các mặt phẳng không đẳng cấu với nhau, và điều này không thể xảy ra trong một không gian cực cổ điển.

::: check chk:shlt-klein
1. Trên $\mathbb{F}_2$, có bao nhiêu đường thẳng của $\mathbf{P}^3(\mathbb{F}_2)$ cắt một đường thẳng $L$ cho trước tại một điểm? Hãy đếm số này trong $\mathbf{P}^3(\mathbb{F}_2)$, rồi đếm trong mặt bậc hai Klein bằng @prop:shlt-residue và @ex:shlt-residue-grid.
2. Hãy tính $B(e_{12}, e_{13})$ và $B(e_{12}, e_{34})$ từ @eq:shlt-klein. Ba vectơ này cho các đường thẳng nào của $\mathbf{P}^3(F)$, và các đường thẳng nào trong số đó cắt nhau?
3. Trong @thm:shlt-two-families với $n = 1$, $\mathcal{M}$ và hai lớp là gì?
4. Trên $\mathbb{F}_3$, mặt bậc hai $x_1 y_1 + x_2 y_2 + x_3 y_3$ có $80$ mặt phẳng kỳ dị. Có bao nhiêu mặt phẳng trong số đó cắt một mặt phẳng kỳ dị cố định $U$ theo một đường thẳng?
:::
