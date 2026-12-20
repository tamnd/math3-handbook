---
title: Hệ hàm lặp
source: content/N3-real-analysis/08-contractions/06-cmap-fractals.md
source_hash: "832e4973"
translator: agent
reviewed_by: ""
---

Tập Cantor của Chương 4 gồm hai bản sao của chính nó, mỗi bản lớn bằng một phần ba. Nhiều tập khác là hợp của các bản sao nhỏ hơn của chính chúng, và nguyên lý ánh xạ co dựng được tất cả các tập đó. Giờ đây các điểm của không gian là các tập, nên trước hết ta cần một khoảng cách giữa các tập.

## Khoảng cách Hausdorff

Cho $(X, d)$ là một không gian mêtric, và cho $\mathcal{K}(X)$ là tập các tập con compact không rỗng của $X$. Với $A \subseteq X$ và $\varepsilon \ge 0$, đặt $A_\varepsilon = \{ x \in X : d(x, A) \le \varepsilon \}$ là tập các điểm cách $A$ không quá $\varepsilon$, trong đó $d(x, A)$ là khoảng cách từ một điểm đến một tập (@def:ms-distance-to-set).

::: definition def:cmap-hausdorff-distance (Khoảng cách Hausdorff)
**Khoảng cách Hausdorff** của $A, B \in \mathcal{K}(X)$ là
$$ d_H(A, B) = \max \Big( \sup_{a \in A} d(a, B), \ \sup_{b \in B} d(b, A) \Big) . $$
:::

::: lean def:cmap-hausdorff-distance
:::

Vậy $d_H(A, B) \le \varepsilon$ khi và chỉ khi $A \subseteq B_\varepsilon$ và $B \subseteq A_\varepsilon$. Mỗi tập phải nằm gần tập kia, và một bao hàm là chưa đủ. Trong @fig:cmap-hausdorff-distance, hình tròn nằm gần đoạn thẳng, trong khi một đầu của đoạn thẳng ở xa hình tròn.

::: figure fig:cmap-hausdorff-distance {fig=n3-cmap-hausdorff-distance width=0.7}
Hình tròn đơn vị $A$ và đoạn thẳng $B$ từ $(-0.8, 0)$ tới $(2.8, 0)$, với các lân cận $A_\varepsilon$ và $B_\varepsilon$ cho $\varepsilon = 1.1$. Tập $B_\varepsilon$ chứa $A$, còn $A_\varepsilon$ không chứa phần bên phải của $B$, nên $d_H(A, B) > 1.1$. Khoảng cách là $1.8$, độ dài của đoạn nét đứt từ đầu mút bên phải của $B$ tới điểm gần nhất của $A$.
:::

::: proposition prop:cmap-hausdorff-metric (Khoảng cách Hausdorff là một mêtric)
Khoảng cách Hausdorff là một mêtric trên $\mathcal{K}(X)$.
:::

::: proof
Các tập compact bị chặn (@prop:cpt-closed-bounded), nên $d_H(A, B)$ hữu hạn. Nó đối xứng theo dạng của nó. Nếu $d_H(A, B) = 0$, thì $d(a, B) = 0$ với mỗi $a \in A$. Vậy $a$ nằm trong bao đóng của $B$, chính là $B$. Tương tự $B \subseteq A$, nên $A = B$.

Với bất đẳng thức tam giác, cho $A, B, C \in \mathcal{K}(X)$ và $a \in A$. Theo @cor:mcont-nearest-point, có một $b \in B$ với $d(a, b) = d(a, B)$. Khi đó
$$ d(a, C) \le d(a, b) + d(b, C) \le d_H(A, B) + d_H(B, C) . $$
Cận cho $d(c, A)$ với $c \in C$ cũng vậy, với vai trò của $A$ và $C$ đổi cho nhau.
:::

::: lean prop:cmap-hausdorff-metric
:::

::: example ex:cmap-hausdorff-cantor (Các bước dựng tập Cantor)
Cho $C_n$ là các bước dựng của tập Cantor $C$ (@def:cpt-cantor-set). Mỗi điểm của $C_n$ nằm trong một đoạn của $C_n$ có độ dài $3^{-n}$, mà các đầu mút nằm trong $C$, nên $d(x, C) \le \tfrac12 3^{-n}$. Vì $C \subseteq C_n$, điều này cho $d_H(C_n, C) \le \tfrac12 3^{-n}$, và $C_n \to C$ trong $\mathcal{K}(\mathbb{R})$. Mặt khác, $d_H(C_n, [0, 1]) = \tfrac16$ với mỗi $n \ge 1$: điểm $\tfrac12$ cách $C_n$ một khoảng $\tfrac16$, và không điểm nào của $[0, 1]$ ở xa $C_n$ hơn.
:::

Hausdorff định nghĩa khoảng cách này trong cuốn sách năm 1914 của ông [@hausdorff1914]. Tính chất chính của nó là tính chất ta cần cho nguyên lý ánh xạ co.

::: theorem thm:cmap-hausdorff-complete (Các tập compact tạo thành một không gian đầy đủ)
Nếu $X$ đầy đủ, thì $\mathcal{K}(X)$ với khoảng cách Hausdorff là đầy đủ.
:::

::: proof
Cho $(A_n)$ là một dãy Cauchy trong $\mathcal{K}(X)$. Theo bất đẳng thức tam giác, một dãy Cauchy có một dãy con hội tụ thì hội tụ về cùng giới hạn. Vậy ta có thể chuyển sang một dãy con và giả sử $d_H(A_k, A_{k+1}) < 2^{-k}$ với mỗi $k$. Khi đó $d_H(A_k, A_j) < 2^{1-k}$ với $j > k$. Đặt
$$ A = \{ x \in X : d(x, A_k) \to 0 \text{ khi } k \to \infty \} . $$

*Bước 1: mỗi điểm của $A_k$ ở gần $A$.* Cho $x_k \in A_k$. Vì $d(x_k, A_{k+1}) < 2^{-k}$, có một $x_{k+1} \in A_{k+1}$ với $d(x_k, x_{k+1}) < 2^{-k}$. Tiếp tục theo cách đó. Theo @prop:cmpl-geometric-steps, dãy $(x_j)_{j \ge k}$ là một dãy Cauchy, và nó có một giới hạn $x$ với $d(x_k, x) \le 2^{1-k}$. Vì $d(x, A_j) \le d(x, x_j) \to 0$, điểm $x$ nằm trong $A$. Vậy $A$ không rỗng, và $d(y, A) \le 2^{1-k}$ với mỗi $y \in A_k$.

*Bước 2: mỗi điểm của $A$ ở gần $A_k$.* Cho $x \in A$ và $j > k$. Với một điểm $z \in A_j$ gần $x$ nhất, $d(z, A_k) \le d_H(A_j, A_k) < 2^{1-k}$, nên $d(x, A_k) \le d(x, A_j) + 2^{1-k}$. Cho $j \to \infty$: $d(x, A_k) \le 2^{1-k}$. Cùng với Bước 1, $d_H(A_k, A) \le 2^{1-k}$ một khi ta biết $A$ compact.

*Bước 3: $A$ compact.* Hàm $x \mapsto d(x, A_k)$ là một hàm Lipschitz với hằng số $1$ (@prop:ms-distance-to-set-lipschitz). Cho $y_m \in A$ với $y_m \to y$. Khi đó $d(y, A_k) \le d(y, y_m) + d(y_m, A_k) \le d(y, y_m) + 2^{1-k}$ theo Bước 2, nên $d(y, A_k) \to 0$, và $y \in A$. Vậy $A$ đóng, và đầy đủ theo @thm:cmpl-closed-subspace. Cho $\varepsilon > 0$, lấy $k$ với $2^{1-k} < \varepsilon$, và một $\varepsilon$-lưới hữu hạn $N$ của tập compact $A_k$. Mỗi điểm của $A$ cách $A_k$ không quá $2^{1-k}$ theo Bước 2, nên cách $N$ không quá $2\varepsilon$. Vậy $A$ hoàn toàn bị chặn, và compact theo @cor:cpt-closed-totally-bounded. Theo Bước 1 và 2, $d_H(A_k, A) \le 2^{1-k} \to 0$.
:::

::: lean thm:cmap-hausdorff-complete
:::

## Hệ hàm lặp

::: definition def:cmap-ifs (Hệ hàm lặp)
Cho $X$ là một không gian mêtric đầy đủ. Một **hệ hàm lặp** trên $X$ là một danh sách hữu hạn $f_1, \dots, f_m$ các ánh xạ co của $X$. Toán tử Hutchinson của nó biến một tập $A \subseteq X$ thành
$$ H(A) = f_1(A) \cup f_2(A) \cup \cdots \cup f_m(A) . $$
:::

::: lean def:cmap-ifs
:::

::: theorem thm:cmap-hutchinson (Định lý Hutchinson)
Cho $f_1, \dots, f_m$ là một hệ hàm lặp trên một không gian mêtric đầy đủ $X$, với các hằng số co $L_1, \dots, L_m$, và đặt $L = \max_i L_i$. Khi đó $H$ biến $\mathcal{K}(X)$ vào chính nó, và
$$ d_H(H(A), H(B)) \le L \, d_H(A, B) \qquad (A, B \in \mathcal{K}(X)) . $$
Vậy có đúng một tập compact không rỗng $F$ với $H(F) = F$, và $H^n(B) \to F$ theo khoảng cách Hausdorff với mỗi $B \in \mathcal{K}(X)$.
:::

::: proof
Mỗi $f_i(A)$ compact theo @thm:mcont-compact-image, và hợp hữu hạn các tập compact là compact. Vậy $H(A) \in \mathcal{K}(X)$. Đặt $d_H(A, B) = r$, và cho $y \in H(A)$, chẳng hạn $y = f_i(a)$ với $a \in A$. Có một $b \in B$ với $d(a, b) \le r$, và khi đó $d(y, f_i(b)) \le L_i r \le Lr$ với $f_i(b) \in H(B)$. Vậy $d(y, H(B)) \le Lr$. Điều tương tự đúng khi đổi vai trò của $A$ và $B$, và điều này chứng minh cận. Phần còn lại suy ra từ @thm:cmap-banach và @thm:cmap-hausdorff-complete.
:::

::: definition def:cmap-attractor (Tập hút)
Tập $F$ của @thm:cmap-hutchinson là **tập hút** của hệ hàm lặp.
:::

Tập hút của hai ánh xạ $x/3$ và $x/3 + \tfrac23$ trên $\mathbb{R}$ là tập Cantor (@exr:cmap-cantor-ifs). Ba ánh xạ $f_i(x) = \tfrac12 (x + v_i)$ của mặt phẳng, với các đỉnh $v_1, v_2, v_3$ của một tam giác, có tập hút là tam giác Sierpiński. Định lý cho phép ta bắt đầu phép lặp từ một tập compact không rỗng bất kỳ. @fig:cmap-sierpinski bắt đầu từ một hình vuông, hình vuông này thậm chí không nằm trong tam giác.

::: figure fig:cmap-sierpinski {fig=n3-cmap-sierpinski width=1}
Các tập $B$, $H(B)$, $H^2(B)$, $H^3(B)$ và $H^5(B)$ cho ba ánh xạ $x \mapsto \tfrac12 (x + v_i)$ với các đỉnh $v_i$ của một tam giác, bắt đầu từ hình vuông $B$. Mỗi bước thay mỗi bản sao bằng ba bản sao có kích thước bằng một nửa. Các tập hội tụ theo khoảng cách Hausdorff về tam giác Sierpiński, bất kể điểm xuất phát.
:::

Các ánh xạ afin $x \mapsto Ax + b$ của mặt phẳng cho nhiều hình dạng. Hằng số của một ánh xạ như vậy là chuẩn $\lVert A \rVert$ của ma trận theo chuẩn Euclid. Bốn ánh xạ afin, với các hằng số $0.16$, $0.85$, $0.34$ và $0.38$, cho cây dương xỉ Barnsley trong @fig:cmap-fern [@barnsley1993]. Ánh xạ lớn nhất biến toàn bộ cây dương xỉ lên cây dương xỉ bỏ đi cặp lá thấp nhất. Hai ánh xạ có độ lớn khoảng $0.35$ biến cây dương xỉ lên hai lá này, và ánh xạ cuối cùng ép dẹt nó lên thân cây.

::: figure fig:cmap-fern {fig=n3-cmap-fern width=0.45}
Tập hút của bốn ánh xạ afin của Barnsley, vẽ bằng trò chơi hỗn loạn với $50\,000$ điểm, mỗi điểm đánh dấu một ô vuông nhỏ. Toàn bộ cây dương xỉ, mỗi lá và mỗi lá nhỏ của một lá đều là bản sao của nhau.
:::

## Vẽ một tập hút

Có hai thuật toán vẽ một tập hút. Thuật toán thứ nhất theo dõi một điểm, và ở mỗi bước áp dụng một ánh xạ được chọn ngẫu nhiên.

::: algorithm alg:cmap-chaos-game (Trò chơi hỗn loạn)
1. cho các ánh xạ co $f_1, \dots, f_m$ với các xác suất $p_1, \dots, p_m > 0$, một điểm $x_0$, và các số $N$ và $s$
2. với $k = 1, \dots, N + s$
3. | chọn ngẫu nhiên một chỉ số $i$, với xác suất $p_i$
4. | đặt $x_k = f_i(x_{k-1})$
5. trả về $x_{s+1}, \dots, x_{s+N}$
:::

```go file=examples/N3/ifs/ifs.go region=chaos
i := s.pick(rng)
x = s.Maps[i].Apply(x)
if k > skip {
    out = append(out, x)
}
```

Mỗi điểm tiến lại gần tập hút $F$. Vì $f_i(F) \subseteq F$,
$$ d(f_i(x), F) \le d \big( f_i(x), f_i(F) \big) \le L \, d(x, F) , $$
bởi vì điểm của $F$ gần $x$ nhất có ảnh nằm trong $f_i(F)$. Vậy $d(x_k, F) \le L^k d(x_0, F)$, và sau $s$ bước đầu tiên các điểm nằm cách $F$ không quá một điểm ảnh. Việc chúng lấp đầy $F$ là một định lý của xác suất: với xác suất $1$, các điểm tiến tới gần mỗi điểm của $F$. @fig:cmap-chaos-game cho thấy một nghìn điểm đầu tiên cho tam giác Sierpiński. Barnsley và Demko đã đưa ra phép lặp ngẫu nhiên này [@barnsleydemko1985].

::: figure fig:cmap-chaos-game {fig=n3-cmap-chaos-game width=0.55}
$1000$ điểm đầu tiên của trò chơi hỗn loạn cho tam giác Sierpiński, từ một điểm xuất phát nằm ngoài tam giác. Vài điểm đầu tiên, nối với nhau bằng một đường nét đứt, tiến lại gần tam giác và khoảng cách tới tam giác giảm một nửa sau mỗi bước. Các điểm về sau trải khắp toàn bộ tam giác.
:::

Thuật toán thứ hai lặp toán tử Hutchinson trên một tập các điểm ảnh.

::: algorithm alg:cmap-set-iteration (Phép lặp trên các tập)
1. cho các ánh xạ co $f_1, \dots, f_m$, một khung hình chia thành các điểm ảnh, và một tập $S_0$ các điểm ảnh
2. với $n = 0, 1, 2, \dots$
3. | gọi $S_{n+1}$ là tập các điểm ảnh chứa một điểm $f_i(c)$, với một chỉ số $i$ và tâm $c$ của một điểm ảnh của $S_n$
4. | dừng và trả về $S_{n+1}$ nếu $S_{n+1} = S_n$
:::

```go file=examples/N3/ifs/ifs.go region=sets
for j := 0; j < g.NY; j++ {
    for i := 0; i < g.NX; i++ {
        if !g.On[j*g.NX+i] {
            continue
        }
        c := g.Centre(i, j)
        for _, f := range s.Maps {
            next.Mark(f.Apply(c))
        }
    }
}
```

Cho $\delta$ là một nửa đường chéo của một điểm ảnh, và đồng nhất một tập các điểm ảnh với tập các tâm của chúng. Bước 3 tính $H(S_n)$ và dịch mỗi điểm đi nhiều nhất là $\delta$, nên $d_H(S_{n+1}, H(S_n)) \le \delta$. Theo bất đẳng thức tam giác và @thm:cmap-hutchinson,
$$ d_H(S_{n+1}, F) \le \delta + L \, d_H(S_n, F) , \qquad \text{nên} \qquad d_H(S_n, F) \le L^n d_H(S_0, F) + \frac{\delta}{1 - L} . $$
Phép lặp trên các tập là một ánh xạ co được tính với sai số $\delta$ ở mỗi bước, và các sai số cộng lại nhiều nhất là $\delta/(1 - L)$. Các phép thử dùng tam giác Sierpiński với các đỉnh $(0, 0)$, $(1, 0)$ và $(0, 1)$ trên một lưới $2^k \times 2^k$ điểm ảnh. Chúng kiểm tra rằng phép lặp dừng tại $3^k$ điểm ảnh $(i, j)$ mà $i$ và $j$ không có chung chữ số nhị phân $1$ nào. Với $k = 8$, phép lặp dừng sau $9$ bước.

::: check chk:cmap-fractals
1. Tìm $d_H(\{ 0 \}, [0, 1])$ và $d_H([0, 1], [0, 2])$ trong $\mathbb{R}$.
2. Tìm tập hút của hệ $f_1(x) = x/2$, $f_2(x) = x/2 + \tfrac12$ trên $\mathbb{R}$.
3. Tìm các điểm bất động của ba ánh xạ của tam giác Sierpiński, và chứng minh rằng chúng nằm trong tập hút.
:::
