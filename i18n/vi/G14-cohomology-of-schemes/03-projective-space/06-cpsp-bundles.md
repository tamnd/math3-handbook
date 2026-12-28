---
title: "Phân thớ vectơ trên đường thẳng"
source: content/G14-cohomology-of-schemes/03-projective-space/06-cpsp-bundles.md
source_hash: "e1ee8519"
translator: agent
reviewed_by: ""
---

## Ma trận chuyển

Cho $k$ là một trường và $\mathcal{E}$ là một bó tự do địa phương hạng hữu hạn $r$ trên $\mathbb{P}^1_k$. Ta cũng nói $\mathcal{E}$ là một *phân thớ vectơ*. Đặt $t = x_1/x_0$, khi đó $U_0 = \operatorname{Spec} k[t]$ và $U_1 = \operatorname{Spec} k[t^{-1}]$. Cả hai vành đều là miền iđêan chính, nên $\mathcal{E}$ có một cơ sở $e_1, \dots, e_r$ trên $U_0$ và một cơ sở $f_1, \dots, f_r$ trên $U_1$ (@cor:snf-torsion-free). Trên $U_0 \cap U_1$, ta được một ma trận $M$ với
$$ (f_1, \dots, f_r) = (e_1, \dots, e_r)\,M , \qquad M \in \operatorname{GL}_r(k[t, t^{-1}]) . $$ {#eq:cpsp-transition}
Đối với $\mathcal{O}(d)$ và các cơ sở $x_0^d$ và $x_1^d$, ma trận đó là $M = (t^d)$. Khi chọn các cơ sở khác, $M$ đổi thành $PMQ$ với $P \in \operatorname{GL}_r(k[t])$ và $Q \in \operatorname{GL}_r(k[t^{-1}])$. Vậy ta được phép thực hiện các phép biến đổi hàng với các đa thức theo $t$ và các phép biến đổi cột với các đa thức theo $t^{-1}$. Những phân thớ nào ứng với các ma trận
$$ \begin{pmatrix} t^{-1} & 1 \\ 0 & t \end{pmatrix} \qquad \text{và} \qquad \begin{pmatrix} t & 1 \\ 0 & t^{-1} \end{pmatrix} \, ? $$ {#eq:cpsp-two-matrices}
Trong ma trận thứ hai, hãy lấy cột thứ hai trừ đi $t^{-1}$ lần cột thứ nhất. Kết quả là $\operatorname{diag}(t, t^{-1})$, nên phân thớ này là $\mathcal{O}(1) \oplus \mathcal{O}(-1)$. Trong ma trận thứ nhất, bước này cần đến thừa số $t$, mà các phép biến đổi cột không cho phép dùng thừa số đó. Ta sẽ trở lại ma trận này ở dưới.

## Mỗi phân thớ là một tổng các phân thớ đường

::: theorem thm:cpsp-splitting (Phân thớ trên đường thẳng xạ ảnh) {lean="none: phát biểu dùng các bó tự do địa phương trên đường thẳng xạ ảnh trên một trường, mà Mathlib không có"}
Cho $k$ là một trường và $\mathcal{E}$ là một bó tự do địa phương hạng $r$ trên $\mathbb{P}^1_k$. Tồn tại các số nguyên $a_1 \geq a_2 \geq \dots \geq a_r$ sao cho
$$ \mathcal{E} \cong \mathcal{O}(a_1) \oplus \dots \oplus \mathcal{O}(a_r) , $$ {#eq:cpsp-splitting}
và $\mathcal{E}$ xác định các số này.
:::

::: proof
Ta dùng quy nạp theo $r$. Trường hợp $r = 0$ là hiển nhiên, vì không có gì phải chứng minh. Cho $r \geq 1$.

*Phép xoắn lớn nhất.* Theo @thm:qcoh-serre, tồn tại $m$ và $N$ cùng với một ánh xạ toàn ánh $\mathcal{O}^N \to \mathcal{E}^\vee(m)$. Hạt nhân của ánh xạ này là một hạng tử trực tiếp địa phương, nên ánh xạ đối ngẫu $\mathcal{E}(-m) \to \mathcal{O}^N$ là đơn ánh. Do đó $H^0(\mathcal{E}(-a)) \subseteq H^0(\mathcal{O}(m - a))^N = 0$ với $a > m$. Cũng theo định lý đó, $H^0(\mathcal{E}(-a)) \neq 0$ với một $a$ nào đó. Vậy có một số $a$ lớn nhất sao cho $H^0(\mathcal{E}(-a)) \neq 0$. Gọi $s \neq 0$ là một lát cắt của $\mathcal{E}(-a)$.

*Lát cắt này không triệt tiêu tại điểm nào.* Giả sử $s$ bằng $0$ trong thớ thặng dư tại một điểm đóng $x$. Trong một trong hai vành $k[t]$, $k[t^{-1}]$, iđêan của $x$ được sinh bởi một đa thức bất khả quy. Vậy phép nhân với một dạng thuần nhất $F$ có bậc $d \geq 1$ nào đó là một đẳng cấu từ $\mathcal{O}(-d)$ lên bó iđêan của $x$. Gần $x$, các hệ số của $s$ trong một cơ sở chia hết cho phương trình của $x$. Vậy $s$ đến từ một lát cắt khác không của $\mathcal{E}(-a-d)$. Điều này mâu thuẫn với cách chọn $a$.

*Thương.* Lát cắt $s$ là một ánh xạ $\mathcal{O}(a) \to \mathcal{E}$. Gọi $x$ là một điểm đóng. Giá trị $s(x) \neq 0$ là một phần tử của một cơ sở của thớ thặng dư. Hãy nâng các phần tử còn lại của cơ sở đó thành các lát cắt gần $x$. Theo @prop:qcoh-nakayama, $r$ lát cắt này sinh ra $\mathcal{E}$ gần $x$, và $r$ phần tử sinh của một môđun tự do hạng $r$ luôn là một cơ sở (@prop:talg-surjective-injective). Vậy gần $x$, ánh xạ trên là đơn ánh, và đối hạt nhân $\mathcal{Q}$ của nó tự do hạng $r - 1$. Mỗi tập con đóng khác rỗng của $\mathbb{P}^1_k$ đều có một điểm đóng, nên khẳng định này đúng ở mọi nơi. Theo giả thiết quy nạp, $\mathcal{Q} \cong \bigoplus_i \mathcal{O}(b_i)$.

*Mọi $b_i \leq a$.* Hãy xoắn dãy $0 \to \mathcal{O}(a) \to \mathcal{E} \to \mathcal{Q} \to 0$ với $-a-1$. Ta có $H^0(\mathcal{E}(-a-1)) = 0$ và $H^1(\mathcal{O}(-1)) = 0$. Vậy $H^0(\mathcal{Q}(-a-1)) = 0$, tức là $b_i - a - 1 < 0$.

*Dãy này chẻ ra.* Hãy lấy tích tensor của dãy với $\mathcal{Q}^\vee$, một bó tự do địa phương. Nhóm $H^1(\mathcal{Q}^\vee(a)) = \bigoplus_i H^1(\mathcal{O}(a - b_i))$ bằng $0$, vì $a - b_i \geq 0$. Vậy $H^0(\mathcal{Q}^\vee \otimes \mathcal{E}) \to H^0(\mathcal{Q}^\vee \otimes \mathcal{Q})$ là toàn ánh. Một lát cắt có ảnh là ánh xạ đồng nhất của $\mathcal{Q}$ chính là một ánh xạ $\mathcal{Q} \to \mathcal{E}$ làm dãy chẻ ra. Vậy $\mathcal{E} \cong \mathcal{O}(a) \oplus \mathcal{Q}$.

*Tính duy nhất.* Theo @cor:cpsp-numbers, hàm
$$ h(m) = h^0(\mathcal{E}(m)) = \sum_i \max(0, a_i + m + 1) $$ {#eq:cpsp-section-function}
thỏa mãn $h(m) - 2h(m - 1) + h(m - 2) = \#\{i : a_i = -m\}$. Vậy $\mathcal{E}$ xác định các số $a_i$.
:::

::: definition def:cpsp-splitting-type (Kiểu phân rã) {lean="none: phát biểu dùng các bó tự do địa phương trên đường thẳng xạ ảnh trên một trường, mà Mathlib không có"}
Dãy $(a_1, \dots, a_r)$ với $a_1 \geq \dots \geq a_r$ trong @thm:cpsp-splitting là **kiểu phân rã** của $\mathcal{E}$. Tổng $a_1 + \dots + a_r$ là *bậc* của $\mathcal{E}$. Đó là số $d$ sao cho $\det\mathcal{E} \cong \mathcal{O}(d)$.
:::

Hai phân thớ có cùng hạng và cùng bậc có thể có kiểu phân rã khác nhau. Các lát cắt phân biệt chúng (@fig:cpsp-splitting).

::: figure fig:cpsp-splitting {fig=g14-cpsp-splitting width=0.85}
Hàm $m \mapsto h^0(\mathcal{E}(m))$ đối với các kiểu phân rã $(0, 0)$ và $(2, -2)$. Cả hai phân thớ đều có hạng $2$ và bậc $0$. Hai hàm bằng nhau với $m \leq -3$ và với $m \geq 1$. Theo @eq:cpsp-section-function, bước từ $m - 1$ đến $m$ lớn hơn bước ngay trước nó một lượng bằng số các $i$ có $a_i = -m$. Với kiểu thứ nhất, bước tăng thêm $2$ tại $m = 0$; với kiểu thứ hai, bước tăng thêm $1$ tại $m = -2$ và tại $m = 2$.
:::

Kết quả tiếp theo phát biểu lại định lý bằng ngôn ngữ ma trận, và nó có một chứng minh bằng thuật toán.

::: corollary cor:cpsp-matrix (Rút gọn một ma trận chuyển) {lean="none: một phát biểu về ma trận, cần một định nghĩa mới về bậc của các hàng"}
Cho $M \in \operatorname{GL}_r(k[t, t^{-1}])$. Tồn tại $P \in \operatorname{GL}_r(k[t])$ và $Q \in \operatorname{GL}_r(k[t^{-1}])$ sao cho $PMQ = \operatorname{diag}(t^{a_1}, \dots, t^{a_r})$ với $a_1 \geq \dots \geq a_r$. Các số $a_i$ chỉ phụ thuộc vào $M$.
:::

::: proof
Phân thớ của $M$ có một kiểu phân rã. Các cơ sở tương ứng cho ta $P$ và $Q$. Sau đây là một chứng minh thứ hai cho sự tồn tại. Gọi $d_i$ là số mũ cao nhất của $t$ trong hàng $i$, và gọi $v_i \in k^r$ là vectơ gồm các hệ số của $t^{d_i}$ trong hàng này, gọi là vectơ hệ số đầu của hàng.

Nếu $\sum c_iv_i = 0$ với $c \neq 0$, hãy chọn $j$ sao cho $c_j \neq 0$ và $d_j$ lớn nhất có thể. Thay hàng $j$ bằng tổng của $c_it^{d_j - d_i}$ lần hàng $i$, lấy trên mọi $i$ có $c_i \neq 0$. Đây là một phép biến đổi hàng trên $k[t]$, và nó làm $d_j$ nhỏ đi. Ta có $\det M = ut^e$ với $u \in k^\times$. Phép biến đổi này nhân $\det M$ với $c_j$, nên $e$ không đổi. Ta luôn có $e \leq \sum d_i$. Vậy quá trình phải dừng.

Khi đó các vectơ $v_i$ độc lập tuyến tính. Viết $M = \operatorname{diag}(t^{d_1}, \dots, t^{d_r})\,R$. Các phần tử của $R$ thuộc $k[t^{-1}]$, và tại $t^{-1} = 0$, các hàng của $R$ là các $v_i$. Vậy $\det R$, bằng một hằng số nhân với $t^{e - \sum d_i}$, khác $0$ tại $t^{-1} = 0$. Do đó $\det R$ là một hằng số, và $R \in \operatorname{GL}_r(k[t^{-1}])$. Lấy $Q = R^{-1}$, rồi sắp xếp lại các hàng và các cột theo cùng một thứ tự.
:::

Chương trình thực hiện các bước này trên $\mathbb{F}_p$. Ở đây `top` trả về $d_i$ và $v_i$, còn `relation` trả về $c$:

```go file=examples/G14/projective/projective.go region=split
// Split returns the splitting type of the bundle on P^1 over F_p with the given transition matrix over F_p[t, 1/t]. The
// matrix must be invertible. Column j holds the coordinates of the basis vector f_j over U_1 in the basis over U_0.
func Split(p int, matrix [][]Laurent) []int {
    m := slices.Clone(matrix)
    for {
        degrees := make([]int, len(m))
        leading := make([][]int, len(m))
        for i, row := range m {
            degrees[i], leading[i] = top(row)
        }
        c := relation(p, leading)
        if c == nil { // the leading rows are independent
            slices.Sort(degrees)
            slices.Reverse(degrees)
            return degrees
        }
        big := -1
        for i := range m {
            if c[i] != 0 && (big < 0 || degrees[i] > degrees[big]) {
                big = i
            }
        }
        sum := make([]Laurent, len(m))
        for i, row := range m {
            addMultiple(p, sum, row, c[i], degrees[big]-degrees[i])
        }
        m[big] = sum // its degree is less than degrees[big]
    }
}
```

::: example ex:cpsp-extension (Ma trận thứ nhất)
Với ma trận thứ nhất trong @eq:cpsp-two-matrices, ta có $d_1 = 0$, $d_2 = 1$ và $v_1 = v_2 = (0, 1)$. Lấy hàng 2 trừ đi $t$ lần hàng 1. Bây giờ các hàng là $(t^{-1}, 1)$ và $(-1, 0)$, với $d_1 = d_2 = 0$ và các vectơ độc lập tuyến tính $(0, 1)$, $(-1, 0)$. Vậy phân thớ này là $\mathcal{O} \oplus \mathcal{O}$. Mặt khác, $f_1 = t^{-1}e_1$, và $f_2 = te_2$ modulo $e_1$. Vậy có một dãy khớp
$$ 0 \to \mathcal{O}(-1) \to \mathcal{O} \oplus \mathcal{O} \to \mathcal{O}(1) \to 0 . $$
Dãy này không chẻ ra, theo tính duy nhất. Nó ứng với một lớp khác không trong $H^1(\mathcal{O}(-2)) = k$ (@prop:shfc-ext-one).
:::

::: example ex:cpsp-tangent-line (Bó tiếp xúc của mặt phẳng trên một đường thẳng)
Cho $L \subseteq \mathbb{P}^2_k$ là một đường thẳng và $\mathcal{T}$ là bó tiếp xúc của $\mathbb{P}^2_k$. Đối ngẫu của dãy đối pháp @eq:smo-conormal-exact là
$$ 0 \to \mathcal{T}_L \to \mathcal{T}|_L \to \mathcal{O}_L(1) \to 0 , \qquad \mathcal{T}_L = \mathcal{O}_L(2) . $$
Dãy này chẻ ra, vì $H^1(\mathcal{O}_L(2 - 1)) = 0$. Vậy $\mathcal{T}|_L \cong \mathcal{O}_L(2) \oplus \mathcal{O}_L(1)$ với mỗi đường thẳng $L$. Nhưng $\mathcal{T}$ không phải là một tổng của các bó $\mathcal{O}(a)$ trên $\mathbb{P}^2_k$ (@cor:cpsp-tangent).
:::

::: example ex:cpsp-thickening (Phân thớ đường trên các số đối ngẫu)
Cho $X = \mathbb{P}^1_{k[\varepsilon]}$ với $\varepsilon^2 = 0$. Bó iđêan $\varepsilon\mathcal{O}_X$ là $\mathcal{O}$ trên $\mathbb{P}^1_k$. Các nhóm $H^1$ và $H^2$ của bó này bằng $0$. Theo @prop:shfc-thickening-picard, ánh xạ thu hẹp $\operatorname{Pic} X \to \operatorname{Pic} \mathbb{P}^1_k = \mathbb{Z}$ là một đẳng cấu. Trong Mục 1.6, iđêan là $\mathcal{O}(-2)$, và hạt nhân là $H^1(\mathcal{O}(-2)) = k$.
:::

## Tiêu chuẩn Horrocks

Trên $\mathbb{P}^2$, bó $\Omega^1$ không phải là một tổng các phân thớ đường, và $H^1(\Omega^1) \neq 0$ chứng tỏ điều đó. Định lý tiếp theo nói rằng các nhóm ở giữa là cản trở duy nhất.

::: theorem thm:cpsp-horrocks (Tiêu chuẩn Horrocks) {lean="none: phát biểu dùng đối đồng điều của các bó tự do địa phương trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $k$ là một trường, $n \geq 1$, và $\mathcal{E}$ là một bó tự do địa phương hạng $r$ trên $\mathbb{P}^n_k$. Khi đó $\mathcal{E}$ đẳng cấu với một tổng trực tiếp của các bó $\mathcal{O}(a_i)$ khi và chỉ khi $H^i(\mathcal{E}(m)) = 0$ với mọi $0 < i < n$ và mọi $m \in \mathbb{Z}$.
:::

Đây là **tiêu chuẩn Horrocks**. Trong @fig:cpsp-lift có bước đi từ một siêu phẳng lên cả không gian.

::: figure fig:cpsp-lift {fig=g14-cpsp-lift width=0.8}
Siêu phẳng $H$ trong $\mathbb{P}^n$ với các bó $\mathcal{F}|_H$ và $\mathcal{E}|_H$, và các bó $\mathcal{F}$ và $\mathcal{E}$ trên $\mathbb{P}^n$. Các mũi tên đi xuống là các ánh xạ thu hẹp. Đẳng cấu $\varphi_H$ đã cho trước, và mũi tên nét đứt $\varphi$ là ánh xạ nâng của nó. Ánh xạ nâng này tồn tại vì các nhóm $H^1(\mathcal{E}(-a_i - 1))$ bằng $0$.
:::

::: proof
Với một tổng các phân thớ đường, các nhóm này bằng $0$ theo @thm:cpsp-cohomology. Để chứng minh chiều ngược lại, ta dùng quy nạp theo $n$. Với $n = 1$, không có điều kiện nào, và @thm:cpsp-splitting cho ta khẳng định. Cho $n \geq 2$ và đặt $H = V_+(x_n) \cong \mathbb{P}^{n-1}_k$.

*Thu hẹp.* Phép nhân với $x_n$ là đơn ánh trên một bó tự do địa phương. Vậy ta có các dãy khớp
$$ 0 \to \mathcal{E}(m - 1) \xrightarrow{\ x_n\ } \mathcal{E}(m) \to \mathcal{E}|_H(m) \to 0 . $$ {#eq:cpsp-restriction}
Cho $0 < i < n - 1$. Khi đó $H^i(\mathcal{E}|_H(m))$ đứng giữa $H^i(\mathcal{E}(m)) = 0$ và $H^{i+1}(\mathcal{E}(m - 1)) = 0$. Vậy nhóm này bằng $0$. Theo giả thiết quy nạp, có một đẳng cấu $\varphi_H : \mathcal{F}|_H \to \mathcal{E}|_H$ với $\mathcal{F} = \bigoplus_{i=1}^r \mathcal{O}(a_i)$ trên $\mathbb{P}^n_k$.

*Phép nâng.* Một ánh xạ $\mathcal{F} \to \mathcal{E}$ là một họ lát cắt của các bó $\mathcal{E}(-a_i)$, và một ánh xạ $\mathcal{F}|_H \to \mathcal{E}|_H$ là một họ lát cắt của các bó $\mathcal{E}|_H(-a_i)$. Theo @eq:cpsp-restriction với $m = -a_i$, ánh xạ thu hẹp $H^0(\mathcal{E}(-a_i)) \to H^0(\mathcal{E}|_H(-a_i))$ là toàn ánh, vì $H^1(\mathcal{E}(-a_i - 1)) = 0$. Vậy $\varphi_H$ là thu hẹp của một ánh xạ $\varphi : \mathcal{F} \to \mathcal{E}$.

*Định thức.* Giả sử $\det\mathcal{F} \cong \mathcal{O}(a)$ và $\det\mathcal{E} \cong \mathcal{O}(b)$ (@cor:lbd-pic-pn). Các thu hẹp lên $H$ đẳng cấu với nhau, nên $\mathcal{O}_H(a) \cong \mathcal{O}_H(b)$ và $a = b$, vì $\dim H \geq 1$. Vậy $\det\varphi$ là một lát cắt của $\mathcal{O}(b - a) = \mathcal{O}$, tức là một hằng số trong $k$. Trên $H$, hằng số này là $\det\varphi_H \neq 0$. Vậy nó là phần tử khả nghịch, và $\varphi$ là một đẳng cấu.
:::

Với $n = 2$, điều kiện là $H^1(\mathcal{E}(m)) = 0$ với mọi $m$. Các bó $\Omega^p$ với $0 < p < n$ vi phạm điều kiện ở đúng một chỗ, $i = p$ và $m = 0$ (@thm:cpsp-bott). Trong @exr:cpsp-null-correlation, một phân thớ hạng $2$ trên $\mathbb{P}^3$ cũng vi phạm điều kiện.

::: check chk:cpsp-bundles

1. Tìm kiểu phân rã của phân thớ có ma trận $\begin{pmatrix} t^{-2} & t \\ 0 & t^2 \end{pmatrix}$.
2. Một phân thớ hạng $3$ trên $\mathbb{P}^1$ có $h^0(\mathcal{E}(m)) = 0, 1, 2, 5, 8$ với $m = -2, -1, 0, 1, 2$. Tìm kiểu phân rã của nó.
3. Chứng minh của @thm:cpsp-horrocks dùng $n \geq 2$ ở đâu?
4. Với những kiểu phân rã $(a_1, a_2)$ nào có bậc $0$ thì $H^1(\mathbb{P}^1, \mathcal{E}) = 0$?
:::
