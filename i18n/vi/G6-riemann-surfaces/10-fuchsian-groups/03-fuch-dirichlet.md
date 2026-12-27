---
title: "Miền Dirichlet"
source: content/G6-riemann-surfaces/10-fuchsian-groups/03-fuch-dirichlet.md
source_hash: "6d08a9bd"
translator: agent
reviewed_by: ""
---

Một viên lát của một nhóm Fuchs có thể được dựng chỉ từ các khoảng cách. Lấy một điểm $p$ và mọi ảnh của nó, rồi gán cho mỗi ảnh các điểm của $H$ gần nó nhất.

## Miền của một điểm

Cho $\Gamma$ là một nhóm Fuchs. Ta gọi một tập đóng $F \subset H$ là một *miền cơ bản* của $\Gamma$ nếu các tập $gF$ với $g \in \Gamma$ phủ $H$ và các phần trong của chúng đôi một rời nhau.

::: definition def:fuch-dirichlet-domain (Miền Dirichlet)
Cho $p \in H$ là một điểm với $\Gamma_p = \{ 1 \}$. **Miền Dirichlet** của $\Gamma$ với tâm $p$ là
$$ D_p = \{ z \in H : d(z, p) \leq d(z, gp) \text{ với mọi } g \in \Gamma \} . $$
:::

::: lean def:fuch-dirichlet-domain
:::

Những điểm $p$ như vậy tồn tại. Theo @thm:fuch-discrete, mỗi tập compact chỉ chứa hữu hạn điểm eliptic. Với $p \neq q$, các điểm thỏa mãn $d(z, p) = d(z, q)$ tạo thành *đường trung trực* của $p$ và $q$.

::: lemma lem:fuch-bisector (Đường trung trực) {lean="none: một đường trung trực là một đường trắc địa, và Mathlib không có đường trắc địa trong nửa mặt phẳng trên"}
Đường trung trực của hai điểm $p \neq q$ của $H$ là một đường trắc địa. Tập các điểm $z$ với $d(z, p) \leq d(z, q)$ là một trong hai phía của nó, và tập này lồi.
:::

::: proof
Một tự đẳng cấu đưa đường trắc địa qua $p$ và $q$ về đường tròn đơn vị và trung điểm của chúng về $i$. Khi đó $q = - \bar{p}$, và ta có thể giả sử $\operatorname{Re} p > 0$. Theo @eq:unfm-cosh, $d(z, p) \leq d(z, q)$ có nghĩa là $|z - p| \leq |z + \bar{p}|$, tức là $\operatorname{Re} z \geq 0$. Biên là đường trắc địa $\operatorname{Re} z = 0$. Trên một nửa đường tròn hoặc một đường thẳng đứng, $\operatorname{Re} z$ đơn điệu. Vậy một đoạn có cả hai đầu mút trong $\operatorname{Re} z \geq 0$ thì nằm trọn trong đó.
:::

::: theorem thm:fuch-dirichlet (Miền Dirichlet) {lean="none: các cạnh của một miền Dirichlet là các đường trung trực, tức là các đường trắc địa, và Mathlib không có đường trắc địa trong nửa mặt phẳng trên"}
Cho $\Gamma$ là một nhóm Fuchs và $D = D_p$ là một miền Dirichlet.

1. Tập $D$ đóng và lồi. Trong mỗi đĩa đóng quanh $p$, nó được bao bởi hữu hạn đường trung trực của $p$ và các điểm $gp$.
2. Tập $D$ là một miền cơ bản của $\Gamma$, và mỗi tập compact chỉ gặp hữu hạn trong số các tập $gD$.
3. Tập $D$ compact khi và chỉ khi $H/\Gamma$ compact.
:::

::: proof
1. Theo @lem:fuch-bisector, $D$ là giao của các tập lồi đóng. Cho $d(z, p) \leq R$. Nếu $d(z, gp) \leq d(z, p)$ thì $d(p, gp) \leq 2R$. Theo @thm:fuch-discrete, điều này chỉ đúng với hữu hạn $g$.
2. Quỹ đạo $\Gamma p$ không có điểm giới hạn trong $H$, nên với mỗi $z$ có một điểm $gp$ gần nhất. Khi đó $d(z, gp) \leq d(z, hp)$ với mọi $h$, nên $g^{-1} z \in D$. Vậy các tập $gD$ phủ $H$. Cho $z$ là một điểm trong của $D$ và $g \neq 1$. Khi đó $d(z, p) < d(z, gp)$, vì trên một đường trung trực có những điểm gần $z$ mà gần $gp$ hơn. Một điểm trong của cả $D$ lẫn $gD$ sẽ thỏa mãn bất đẳng thức này và, theo cùng lập luận cho $gD$, cả bất đẳng thức ngược lại. Nếu $gD$ chứa $z$ với $d(z, p) \leq R$ thì $d(z, gp) \leq d(z, p) \leq R$ và $d(p, gp) \leq 2R$, nên chỉ có hữu hạn $g$ như vậy.
3. Tập $D$ được ánh xạ lên $H/\Gamma$, nên một chiều là rõ ràng. Nếu $H/\Gamma$ compact thì nó được phủ bởi các ảnh của hữu hạn đĩa mở $\{ d(z, p) < n \}$, nên bởi ảnh của một đĩa có bán kính $R$ nào đó. Khi đó với $z \in D$ có một $g$ với $d(z, gp) < R$, nên $d(z, p) < R$. Vậy $D$ đóng và bị chặn.
:::

@fig:fuch-dirichlet cho thấy hình dạng phụ thuộc vào $p$. Mục 10.5 chứng minh rằng diện tích thì không.

::: figure fig:fuch-dirichlet {fig=g6-fuch-dirichlet width=0.95}
Các miền Dirichlet trong đĩa cho nhóm bát giác của Mục 10.1. Các điểm là ảnh của tâm $p$, và các đường cong mảnh là các đường trung trực của $p$ và các ảnh gần nhất của nó. (a) Tâm $p = 0$ cho bát giác đều. (b) Một tâm $p$ khác cho một đa giác có nhiều cạnh hơn và cùng diện tích.
:::

## Cạnh và phép ghép

Cho $g \neq 1$. Tập $D \cap gD$ nằm trên đường trung trực của $p$ và $gp$, và nó lồi. Vậy nó là tập rỗng, một điểm, hoặc một đoạn trắc địa, có thể có độ dài vô hạn. Trong trường hợp cuối, nó là một *cạnh* của $D$. Một tập $D \cap gD$ chỉ gồm một điểm cho một đỉnh, và mỗi đầu mút trong $H$ của một cạnh cũng cho một đỉnh.

Nếu $s = D \cap gD$ là một cạnh thì $g^{-1} s = g^{-1} D \cap D$ cũng là một cạnh. Ánh xạ $g_s = g^{-1}$ đưa $s$ tới một cạnh $s'$, và $g_{s'} = g = g_s^{-1}$. Có thể xảy ra $s' = s$. Khi đó $s$ nằm trên đường trung trực của $p, gp$ và trên đường trung trực của $p, g^{-1} p$. Vậy $gp = g^{-1} p$, và $g^2 = 1$. Với $z \in s$, trung điểm của $z$ và $gz$ nằm trong $s$ và được $g$ cố định. Vậy $g$ là eliptic cấp $2$ và cố định trung điểm của $s$. Trong trường hợp này, ta thêm trung điểm đó làm một đỉnh có góc $\pi$, và $g_s$ đổi chỗ hai nửa cạnh. Sau bước này, không cạnh nào được ghép với chính nó.

::: definition def:fuch-side-pairing (Phép ghép cạnh) {lean="none: định nghĩa dùng các cạnh của một miền Dirichlet, tức là các đường trắc địa, và Mathlib không có đường trắc địa trong nửa mặt phẳng trên"}
Cho $P$ là một đa giác trắc địa. Một **phép ghép cạnh** của $P$ gán cho mỗi cạnh $s$ một cạnh $s' \neq s$ và một tự đẳng cấu $g_s$ của $H$ với $g_s(s) = s'$, sao cho $s'' = s$ và $g_{s'} = g_s^{-1}$. Ngoài ra, $P$ và $g_s P$ phải nằm ở hai phía khác nhau của $s'$.
:::

Vậy nếu một miền Dirichlet là một đa giác trắc địa thì nó có một phép ghép cạnh bằng các phần tử của $\Gamma$. Các phần tử này là đủ.

::: proposition prop:fuch-pairings-generate (Các phép ghép sinh ra nhóm) {lean="none: phát biểu dùng các phép ghép cạnh của một miền Dirichlet, vốn cần các đường trắc địa mà Mathlib không có"}
Cho $D$ là một miền Dirichlet của $\Gamma$. Các phần tử $g_s$, với $s$ chạy qua các cạnh của $D$, sinh ra $\Gamma$.
:::

::: proof
Cho $\Gamma'$ là nhóm con do chúng sinh ra. Cho $N$ là tập các điểm nằm trong ít nhất ba tập $gD$. Nếu $z \in D \cap gD \cap hD$ với $1, g, h$ đôi một khác nhau thì $z$ nằm trên đường trung trực của $p, gp$ và trên đường trung trực của $p, hp$. Đây là hai đường trắc địa khác nhau, vì $gp$ là ảnh đối xứng của $p$ qua đường thứ nhất. Chúng gặp nhau tại nhiều nhất một điểm. Theo phần 2 của @thm:fuch-dirichlet, mỗi tập compact chỉ chứa hữu hạn điểm của $N$. Vậy $H \setminus N$ liên thông.

Cho $A$ là hợp của các tập $gD$ với $g \in \Gamma'$ và $B$ là hợp của các tập còn lại. Cả hai đều đóng, vì mỗi tập compact chỉ gặp hữu hạn trong số các tập này, và $A \cup B = H$. Giả sử $B$ khác rỗng. Khi đó $A \setminus N$ và $B \setminus N$ khác rỗng, và có một điểm $z \in A \cap B$ nằm ngoài $N$. Vậy $z$ nằm trong đúng hai tập, $gD$ với $g \in \Gamma'$ và $hD$ với $h \notin \Gamma'$. Một đĩa nhỏ $U$ quanh $z$ được phủ bởi hai tập này. Cả hai đều có điểm trong nằm trong $U$, vì chúng là các tập lồi có điểm trong. Nếu $gD \cap hD \cap U$ là $\{ z \}$ thì tập liên thông $U \setminus \{ z \}$ sẽ là hợp của hai tập đóng rời nhau khác rỗng. Vậy $gD \cap hD$ là một đoạn, và $D \cap g^{-1} h D$ là một cạnh. Do đó $g^{-1} h \in \Gamma'$ và $h \in \Gamma'$, mâu thuẫn.
:::

## Nhóm modula

Đặt $S(z) = - 1/z$ và $T(z) = z + 1$. N5 chứng tỏ rằng mỗi điểm của $H$ có một ảnh trong $F = \{ z \in H : |\operatorname{Re} z| \leq \frac{1}{2}, \, |z| \geq 1 \}$ (@prop:ell-fundamental-domain). N5 không chứng minh đầy đủ rằng không có phần nhỏ hơn nào của $F$ có tính chất này. Ta đặt $\rho = e^{2 \pi i/3}$.

::: proposition prop:fuch-modular-domain (Miền modula) {lean="none: Lean chỉ chứng minh rằng S và T sinh ra nhóm và mỗi điểm có một ảnh trong F; thiếu khẳng định F là miền Dirichlet tâm 2i và các điểm eliptic"}
Tập $F$ là miền Dirichlet của $\operatorname{PSL}(2, \mathbb{Z})$ với tâm $2i$, và $S$ và $T$ sinh ra $\operatorname{PSL}(2, \mathbb{Z})$. Trong $F$, các điểm eliptic là $i$, có cấp $2$, và $\rho$ và $\rho + 1$, có cấp $3$.
:::

::: proof
Nếu $M$ cố định $2i$ thì $4c^2 + d^2 = 1$ theo @eq:fuch-imaginary-part. Vậy $c = 0$, và $M$ là một phép tịnh tiến có điểm bất động, nên $M = 1$. Đường trung trực của $2i$ và $2i \pm 1$ là các đường thẳng $\operatorname{Re} z = \pm \frac{1}{2}$. Ánh xạ $z \mapsto 1/\bar{z}$ bảo toàn $m_H$, đổi chỗ $2i$ và $S(2i) = \frac{i}{2}$, và cố định đường tròn đơn vị. Vậy đường tròn đơn vị là đường trung trực của hai điểm này. Do đó $D_{2i} \subset F$.

Với $z \in F$ và các số nguyên $c, d$, ta có
$$ |cz + d|^2 = c^2 |z|^2 + 2cd \operatorname{Re} z + d^2 \geq c^2 - |cd| + d^2 , $$ {#eq:fuch-modular-estimate}
và vế phải ít nhất bằng $1$ nếu $(c, d) \neq (0, 0)$, vì khi đó $c^2 - |cd| + d^2$ là một số nguyên dương. Nếu $z$ là một điểm trong của $F$ và $c \neq 0$ thì bất đẳng thức là ngặt. Giả sử $D_{2i} \neq F$. Khi đó có một điểm trong $z$ của $F$ không nằm trong $D_{2i}$. Một $M \neq 1$ nào đó đưa nó vào $D_{2i} \subset F$. Nếu $c \neq 0$ thì $\operatorname{Im} Mz < \operatorname{Im} z$. Nhưng @eq:fuch-modular-estimate áp dụng cho $M^{-1}$ và $Mz \in F$ cho $\operatorname{Im} z \leq \operatorname{Im} Mz$. Nếu $c = 0$ thì $M$ là một phép tịnh tiến theo một số nguyên $b \neq 0$, và $|\operatorname{Re} Mz| > \frac{1}{2}$. Cả hai trường hợp đều không thể xảy ra. Vậy $D_{2i} = F$. Mỗi cạnh của $F$ nằm trên đường trung trực của $2i$ và một trong các điểm $2i \pm 1$ và $S(2i)$, nên các phép ghép là $T^{\pm 1}$ và $S$. Theo @prop:fuch-pairings-generate, chúng sinh ra nhóm.

Cho $M \neq 1$ cố định $z \in F$. Khi đó $c \neq 0$ và $|cz + d| = 1$, nên đẳng thức xảy ra trong @eq:fuch-modular-estimate và $c^2 - |cd| + d^2 = 1$. Vậy $|z| = 1$, và $(c, d) = \pm (1, 0)$, hoặc $\pm (1, \pm 1)$ và khi đó $|\operatorname{Re} z| = \frac{1}{2}$. Trong trường hợp thứ nhất, $Mz = a - 1/z = a - \bar{z}$, nên $a = 2 \operatorname{Re} z$ và $z$ là $i$, $\rho$ hoặc $\rho + 1$. Tại $i$, chỉ có $\pm (c, d) = (1, 0), (0, 1)$ thỏa mãn $|ci + d| = 1$, và tại $\rho$ chỉ có $(1, 0), (0, 1), (1, 1)$. Mỗi cặp ứng với nhiều nhất một phần tử của nhóm con ổn định. Vậy các cấp lần lượt không quá $2$ và $3$. Các phần tử $S$ và $ST$ cố định $i$ và $\rho$ và có các cấp đó, và $T \rho = \rho + 1$.
:::

@fig:fuch-modular vẽ một số ảnh. Điểm $i$ là trung điểm của cung của $F$, nơi $S$ ghép cung đó với chính nó.

::: figure fig:fuch-modular {fig=g6-fuch-modular width=0.95}
Miền modula $F$ (tô đậm) và các ảnh của nó qua các từ ngắn theo $S$ và $T$. Các đường cong đậm là biên của $F$. Điểm $2i$ là tâm, $i$ có cấp $2$, và $\rho$ và $\rho + 1$ có cấp $3$.
:::

::: algorithm alg:fuch-reduce (Đưa về miền modula)
Đầu vào: một điểm $z \in H$.

Đầu ra: một điểm $w \in F$ và một ma trận $M \in \operatorname{SL}_2(\mathbb{Z})$ với $w = Mz$.
1. Đặt $w = z$ và $M = I$.
2. Cho $n$ là một số nguyên gần $\operatorname{Re} w$ nhất. Thay $w$ bởi $w - n$ và $M$ bởi $T^{-n} M$.
3. Nếu $|w| \geq 1$ thì trả về $w$ và $M$. Ngược lại, thay $w$ bởi $- 1/w$ và $M$ bởi $SM$, rồi quay lại bước 2.
:::

::: lean alg:fuch-reduce
:::

Thuật toán dừng. Ở bước 3, phần ảo của $w$ được chia cho $|w|^2 < 1$, nên nó tăng lên. Mọi giá trị của nó đều có dạng $\operatorname{Im} z / |cz + d|^2$ với các số nguyên $c$, $d$. Chỉ có hữu hạn cặp $(c, d)$ thỏa mãn $|cz + d| \leq 1$.

```go file=examples/G6/fuchsian/fuchsian.go region=reduce
// Reduce moves z into the modular domain F. It returns the image w and the
// matrix [a, b, c, d] with w = (az + b)/(cz + d). The tolerance is for
// rounding errors on the boundary arc of F.
func Reduce(z complex128) (complex128, [4]int) {
    w, m := z, [4]int{1, 0, 0, 1}
    for {
        n := int(math.Round(real(w)))
        w -= complex(float64(n), 0)
        m[0], m[1] = m[0]-n*m[2], m[1]-n*m[3]
        if cmplx.Abs(w) >= 1-1e-12 {
            return w, m
        }
        w = -1 / w
        m = [4]int{-m[2], -m[3], m[0], m[1]}
    }
}
```

Với $z = 0.3 + 0.1i$, bước 2 không làm gì, và $|z|^2 = 0.1$. Khi đó $S(z) = - \bar{z}/|z|^2 = - 3 + i$, và $T^3$ đưa điểm này tới $i$ (@fig:fuch-reduction). Vậy $z$ là một điểm eliptic cấp $2$.

::: figure fig:fuch-reduction {fig=g6-fuch-reduction width=0.9}
Phép đưa $z = 0.3 + 0.1i$ về miền modula. Mũi tên liền là $S$ và đưa $z$ tới $-3 + i$. Mũi tên nét đứt là $T^3$ và đưa điểm này tới $i$ trên biên của $F$ (tô đậm).
:::

::: check chk:fuch-dirichlet
1. Tìm miền Dirichlet với tâm $i$ của nhóm sinh bởi $z \mapsto 4z$.
2. Phần tử nào của $\operatorname{PSL}(2, \mathbb{Z})$ cho đường trung trực $|z - 1| = 1$ của $2i$ và một ảnh của $2i$? Phần tử đó có cần cho $F$ không?
3. Đưa $z = \frac{2 + i}{5}$ về miền modula.
:::
