---
title: "Chỉ số chính quy"
source: content/G14-cohomology-of-schemes/04-finiteness-and-vanishing/07-sfin-regularity.md
source_hash: "3758fdfb"
translator: agent
reviewed_by: ""
---

## Đọc theo một đường chéo

Mục 4.1 đã hỏi các khoảng hở dừng lại ở đâu. @thm:sfin-serre cho ta một $m_0$ nào đó, và chứng minh của định lý không cho một giá trị tốt. Ta hãy xét bó iđêan $\mathcal{I}$ của đường cong hữu tỉ bậc bốn. Từ $0 \to \mathcal{I}(m) \to \mathcal{O}(m) \to \mathcal{O}_C(m) \to 0$ và $\mathcal{O}_C(m) \cong \mathcal{O}_{\mathbb{P}^1}(4m)$, ta được
$$ h^2(\mathcal{I}(m)) = h^1(\mathbb{P}^1, \mathcal{O}(4m)) , \qquad h^3(\mathcal{I}(m)) = h^3(\mathbb{P}^3, \mathcal{O}(m)) . $$
Cùng với @eq:sfin-gaps ứng với $d = 4$, các đẳng thức này cho ta bảng trong @fig:sfin-regularity. Ở hàng $i = 3$, số khác không cuối cùng nằm ở cột $-4$, ở hàng $i = 2$ nó nằm ở cột $-1$, và ở hàng $i = 1$ nó nằm ở cột $1$. Đường chéo có $i + (\text{phép xoắn}) = 3$ chỉ gặp các số không, và bên phải nó cũng chỉ có các số không.

::: figure fig:sfin-regularity {fig=g14-sfin-regularity width=0.95}
Các số $h^i(\mathcal{I}(\text{phép xoắn}))$ đối với đường cong hữu tỉ bậc bốn, trong đó các dấu chấm chỉ số $0$. Đường chéo $m$ gồm các vị trí $(i, m - i)$. Đường chéo $m = 2$ gặp số $1$, còn đường chéo $m = 3$ chỉ gặp các số không.
:::

::: definition def:sfin-regularity (Chỉ số chính quy của một bó mạch lạc) {lean="none: định nghĩa dùng đối đồng điều của các bó mạch lạc trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $k$ là một trường, $n \geq 0$, và $\mathcal{F}$ là một bó mạch lạc trên $\mathbb{P}^n_k$. Với $m \in \mathbb{Z}$, bó $\mathcal{F}$ được gọi là *$m$-chính quy* nếu
$$ H^i(\mathbb{P}^n_k, \mathcal{F}(m - i)) = 0 \quad \text{với mọi } i > 0 . $$ {#eq:sfin-regular}
**Chỉ số chính quy Castelnuovo-Mumford** $\operatorname{reg}\mathcal{F}$ là số $m$ nhỏ nhất sao cho $\mathcal{F}$ là $m$-chính quy. Chỉ số này là $-\infty$ nếu $\mathcal{F}$ là $m$-chính quy với mọi $m$.
:::

Chỉ có $i = 1, \dots, n$ là có vai trò. Theo @thm:sfin-serre, $\mathcal{F}$ là $m$-chính quy với mọi $m$ đủ lớn. Đối với bó không, và đối với mỗi bó có giá hữu hạn, mọi nhóm $H^i$ với $i > 0$ đều bằng $0$. Vậy các bó này có chỉ số chính quy $-\infty$. Theo phần 1 của định lý tiếp theo, tập mọi số $m$ mà $\mathcal{F}$ là $m$-chính quy không có khoảng hở: cùng với $m$, tập này chứa mọi số lớn hơn $m$.

## Định lý Mumford

Nếu một đường chéo chỉ gồm các số $0$ thì cả miền bên phải nó cũng chỉ gồm các số $0$. Đường chéo đó cũng kiểm soát $H^0$.

::: theorem thm:sfin-mumford (Các hệ quả của tính chính quy) {lean="none: phát biểu dùng đối đồng điều của các bó mạch lạc trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $k$ là một trường, $n \geq 0$, và $\mathcal{F}$ là một bó mạch lạc $m$-chính quy trên $\mathbb{P}^n_k$. Đặt $S_1 = H^0(\mathbb{P}^n_k, \mathcal{O}(1))$ với $n \geq 1$ và $S_1 = kx_0$ với $n = 0$. Với mỗi $q \geq m$, ta có các điều sau.

1. Bó $\mathcal{F}$ là $q$-chính quy. Vậy $H^i(\mathbb{P}^n_k, \mathcal{F}(r)) = 0$ với mọi $i > 0$ và $r \geq m - i$.
2. Ánh xạ nhân $S_1 \otimes_k H^0(\mathbb{P}^n_k, \mathcal{F}(q)) \to H^0(\mathbb{P}^n_k, \mathcal{F}(q + 1))$ là toàn ánh.
3. Bó $\mathcal{F}(q)$ sinh bởi các lát cắt toàn cục của nó.
:::

::: proof
Nếu $n = 0$ thì $\mathcal{F}$ là một không gian vectơ hữu hạn chiều không có đối đồng điều bậc cao, và $x_0$ là một đẳng cấu từ $\mathcal{F}(q)$ đến $\mathcal{F}(q + 1)$. Mọi khẳng định đều đúng. Bây giờ cho $n \geq 1$.

*Một bước trong phức Koszul.* Đặt $V = S_1$, một không gian vectơ có số chiều $n + 1$. Theo @lem:cpsp-koszul, có các bó tự do địa phương $\Omega^p$ với $\Omega^0 = \mathcal{O}$ và $\Omega^{n+1} = 0$, và có các dãy khớp
$$ 0 \to \Omega^p \to \Lambda^pV \otimes_k \mathcal{O}(-p) \to \Omega^{p-1} \to 0 \qquad (1 \leq p \leq n + 1) . $$
Với $p = 1$, ánh xạ thứ hai là phép nhân $V \otimes \mathcal{O}(-1) \to \mathcal{O}$. Tích tenxơ với $\mathcal{F}(r + 1)$ giữ cho các dãy này khớp, vì $\Omega^{p-1}$ là phẳng. Ta đặt $\mathcal{Z}_p = \Omega^p \otimes \mathcal{F}(r + 1)$ và được
$$ 0 \to \mathcal{Z}_p \to \Lambda^pV \otimes_k \mathcal{F}(r + 1 - p) \to \mathcal{Z}_{p-1} \to 0 , \qquad \mathcal{Z}_0 = \mathcal{F}(r + 1) , \quad \mathcal{Z}_{n+1} = 0 . $$ {#eq:sfin-koszul-steps}
Ta khẳng định rằng, với $i \geq 0$ và $r \in \mathbb{Z}$,
$$ \text{nếu } H^{i+j}(\mathcal{F}(r - j)) = 0 \text{ với mọi } j \geq 1 , \text{ thì } V \otimes_k H^i(\mathcal{F}(r)) \to H^i(\mathcal{F}(r + 1)) \text{ là toàn ánh.} $$ {#eq:sfin-koszul-chase}
Theo dãy ứng với $p = 1$, chỉ cần chứng minh $H^{i+1}(\mathcal{Z}_1) = 0$. Ta chỉ ra rằng $H^{i+j}(\mathcal{Z}_j) = 0$ với $j = n + 1, n, \dots, 1$, theo thứ tự này. Với $j = n + 1$, bó này bằng $0$. Dãy ứng với $p = j + 1$ cho ta đoạn khớp
$$ \Lambda^{j+1}V \otimes_k H^{i+j}(\mathcal{F}(r - j)) \to H^{i+j}(\mathcal{Z}_j) \to H^{i+j+1}(\mathcal{Z}_{j+1}) . $$
Nhóm bên trái bằng $0$ theo giả thiết, và nhóm bên phải bằng $0$ theo bước trước. Khẳng định được chứng minh.

*Phần 1 và phần 2.* Cho $\mathcal{F}$ là $m$-chính quy. Lấy $i = 0$ và $r = m$ trong @eq:sfin-koszul-chase. Giả thiết ở đó là $H^j(\mathcal{F}(m - j)) = 0$ với $j \geq 1$, và giả thiết này đúng. Vậy phần 2 đúng với $q = m$. Bây giờ lấy $i \geq 1$ và $r = m - i$. Giả thiết là $H^{i+j}(\mathcal{F}(m - i - j)) = 0$, và giả thiết này cũng đúng. Vậy $V \otimes_k H^i(\mathcal{F}(m - i)) \to H^i(\mathcal{F}(m + 1 - i))$ là toàn ánh. Vế trái bằng $0$, nên vế phải bằng $0$. Điều này đúng với mọi $i \geq 1$, do đó $\mathcal{F}$ là $(m + 1)$-chính quy. Bằng quy nạp, phần 1 và phần 2 đúng với mọi $q \geq m$.

*Phần 3.* Theo @thm:qcoh-serre, $\mathcal{F}(q + r)$ sinh bởi các lát cắt toàn cục với một $r \geq 0$ nào đó. Theo phần 2, nhóm $H^0(\mathcal{F}(q + r))$ được sinh bởi các tích $Gs$, trong đó $G$ là một dạng bậc $r$ và $s \in H^0(\mathcal{F}(q))$. Trên mảnh $x_j \neq 0$, ta có $Gs = (G/x_j^r) \cdot x_j^rs$. Vậy trên mảnh này, các lát cắt $x_j^rs$ sinh ra $\mathcal{F}(q + r)$, và các lát cắt $s$ sinh ra $\mathcal{F}(q)$.
:::

Nhiều sách chứng minh định lý này bằng một siêu phẳng tổng quát và quy nạp theo $n$. Một siêu phẳng như vậy cần một trường vô hạn. Phức Koszul dùng được trên mọi trường.

Số $3$ là đúng đối với đường cong bậc bốn. Bó iđêan của nó là $3$-chính quy, và bó này có $h^0(\mathcal{I}(2)) = 1$, $h^0(\mathcal{I}(3)) = 7$ và $h^0(\mathcal{I}(4)) = 18$, theo @eq:sfin-gap và theo chương trình `examples/G14/regularity`. Bốn tích của dạng bậc hai với các tọa độ không sinh ra được không gian các dạng bậc ba, vì không gian này có số chiều $7$. Từ bậc $3$ trở đi, các tích với các tọa độ cho ta tất cả. Chương trình tìm mọi $h^i(\mathcal{I}(m))$ của một đường cong như vậy từ một hạng và từ Chương 3:

```go file=examples/G14/regularity/regularity.go region=ideal
// Ideal returns h^0, ..., h^n of the sheaf I(m), where I is the ideal sheaf of the curve in P^n.
func (c Curve) Ideal(m int) []int {
    space := projective.LineBundle(len(c)-1, m) // h^i of O(m) on P^n
    h0, h1 := c.Line(m)                         // h^i of O_C(m)
    rank := c.Forms(m)                          // the rank of H^0(O(m)) -> H^0(O_C(m))
    ideal := space
    ideal[0] -= rank
    ideal[1] += h0 - rank
    ideal[2] += h1
    return ideal
}
```

## Chỉ số chính quy và các phương trình

::: corollary cor:sfin-equations (Bậc của các phương trình) {lean="none: phát biểu dùng đối đồng điều của một bó iđêan trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $X \subseteq \mathbb{P}^n_k$, $n \geq 1$, là một lược đồ con đóng có iđêan bão hòa $I \subseteq S$, và giả sử bó iđêan $\mathcal{I}_X$ của nó là $m$-chính quy với $m \geq 0$. Khi đó:

1. Iđêan $I$ được sinh bởi các dạng có bậc không quá $m$, và $X$ được xác định bởi các dạng trong $I_m$.
2. Ánh xạ $S_q \to H^0(X, \mathcal{O}_X(q))$ là toàn ánh với mọi $q \geq m - 1$.
3. Ta có $H^i(X, \mathcal{O}_X(q)) = 0$ với mọi $i > 0$ và mọi $q \geq m - 1 - i$ thỏa mãn $q \geq -n$.
:::

::: proof
Ta có $I_q = H^0(\mathcal{I}_X(q))$ với mọi $q \geq 0$, như trong Mục 4.3. Theo phần 2 của @thm:sfin-mumford, $I_{q+1} = S_1I_q$ với mọi $q \geq m$. Vậy $I$ được sinh bởi các phần tử có bậc không quá $m$. Theo phần 3, các dạng trong $I_m$ sinh ra $\mathcal{I}_X(m)$, nên chúng xác định $X$. Phần 1 cho ta $H^1(\mathcal{I}_X(q)) = 0$ với $q \geq m - 1$, và nhóm này chứa đối hạt nhân của $S_q \to H^0(X, \mathcal{O}_X(q))$. Đối với phát biểu cuối cùng, hãy xét $H^i(\mathcal{O}(q)) \to H^i(\mathcal{O}_X(q)) \to H^{i+1}(\mathcal{I}_X(q))$. Nhóm thứ nhất bằng $0$ vì $i > 0$ và $q \geq -n$. Nhóm cuối cùng bằng $0$ vì $q \geq m - (i + 1)$.
:::

Vậy một con số duy nhất trả lời câu hỏi của Mục 4.1: các khoảng hở của $X$ dừng lại chậm nhất ở bậc $\operatorname{reg}\mathcal{I}_X - 1$.

::: example ex:sfin-regularities (Vài chỉ số chính quy)

1. Cho $C_d$, $d \geq 3$, là đường cong của Mục 4.1. Cũng như đối với đường cong bậc bốn, $h^2(\mathcal{I}_d(m - 2)) = h^1(\mathbb{P}^1, \mathcal{O}(d(m - 2)))$ bằng $0$ khi và chỉ khi $m \geq 2$, và $h^3(\mathcal{I}_d(m - 3)) = 0$ khi và chỉ khi $m \geq 0$. Theo @eq:sfin-gaps, $h^1(\mathcal{I}_d(m - 1)) = 0$ với mọi $m \geq d - 1$, và với $d \geq 4$, số này khác $0$ nếu $m = d - 2$. Vậy $\operatorname{reg}\mathcal{I}_d = d - 1$. Chỉ số này là $2$ đối với đường bậc ba xoắn và là $3$ đối với đường cong bậc bốn.
2. Đối với một đường cong phẳng $X$ bậc $d$, bó iđêan là $\mathcal{O}(-d)$. Theo @cor:cpsp-numbers, $H^1$ luôn bằng $0$, và $h^2(\mathcal{O}(m - 2 - d)) = 0$ khi và chỉ khi $m \geq d$. Vậy chỉ số chính quy là $d$. Iđêan cần đến phần tử sinh bậc $d$ của nó, đúng như hệ quả nói.
3. Đối với hai đường thẳng chéo nhau, @eq:sfin-skew và $h^2(\mathcal{I}(m - 2)) = 2h^1(\mathbb{P}^1, \mathcal{O}(m - 2))$ cho ta chỉ số chính quy $2$. Iđêan được sinh bởi bốn dạng bậc hai $x_ix_j$ với $i \in \{0, 1\}$ và $j \in \{2, 3\}$.
:::

Chỉ số chính quy có các tính chất tốt trong các dãy khớp.

::: proposition prop:sfin-regularity-sequence (Tính chính quy trong một dãy khớp ngắn) {lean="none: phát biểu dùng đối đồng điều của các bó mạch lạc trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ là một dãy khớp các bó mạch lạc trên $\mathbb{P}^n_k$ và $m \in \mathbb{Z}$.

1. Nếu $\mathcal{F}'$ và $\mathcal{F}''$ là $m$-chính quy thì $\mathcal{F}$ cũng là $m$-chính quy.
2. Nếu $\mathcal{F}$ là $m$-chính quy và $\mathcal{F}'$ là $(m + 1)$-chính quy thì $\mathcal{F}''$ là $m$-chính quy.
3. Nếu $\mathcal{F}$ là $m$-chính quy, $\mathcal{F}''$ là $(m - 1)$-chính quy và $H^0(\mathcal{F}(m - 1)) \to H^0(\mathcal{F}''(m - 1))$ là toàn ánh thì $\mathcal{F}'$ là $m$-chính quy.
:::

::: proof
Cho $i > 0$. Đối với phần 1, nhóm $H^i(\mathcal{F}(m - i))$ đứng giữa $H^i(\mathcal{F}'(m - i))$ và $H^i(\mathcal{F}''(m - i))$. Đối với phần 2, nhóm $H^i(\mathcal{F}''(m - i))$ đứng giữa $H^i(\mathcal{F}(m - i))$ và $H^{i+1}(\mathcal{F}'(m + 1 - (i + 1)))$. Đối với phần 3, nhóm $H^i(\mathcal{F}'(m - i))$ đứng giữa $H^{i-1}(\mathcal{F}''(m - i))$ và $H^i(\mathcal{F}(m - i))$. Với $i \geq 2$, nhóm thứ nhất bằng $0$, vì $m - i = (m - 1) - (i - 1)$. Với $i = 1$, ánh xạ đứng trước nhóm đó là toàn ánh theo giả thiết, nên $H^1(\mathcal{F}'(m - 1))$ là một nhóm con của $H^1(\mathcal{F}(m - 1)) = 0$.
:::

Chỉ số chính quy phụ thuộc vào bó, và ta thường chỉ biết các đặc trưng Euler $\chi(\mathcal{F}(m))$ của bó đó. Chương 9 cho một cận của chỉ số chính quy của một bó iđêan, và cận này chỉ dùng các số đó.

::: check chk:sfin-regularity

1. Tìm chỉ số chính quy của $\mathcal{O} \oplus \mathcal{O}(-3)$ trên $\mathbb{P}^2_k$.
2. Cho $\mathcal{F}$ trên $\mathbb{P}^3_k$ là $0$-chính quy. Ba nhóm nào bằng $0$ theo định nghĩa? Những nhóm $H^1(\mathcal{F}(r))$ nào bằng $0$ theo định lý?
3. Trong chứng minh phần 1, đối với đường cong bậc bốn và $m = 3$, hãy theo dõi bước đi từ số không $H^1(\mathcal{I}(2))$ đến số không $H^1(\mathcal{I}(3))$. Bước này dùng hai vị trí nào khác của @fig:sfin-regularity?
:::
