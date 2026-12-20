---
title: Tập hoàn toàn bị chặn
source: content/N3-real-analysis/04-compactness/03-cpt-totally-bounded.md
source_hash: "fd7cf589"
translator: agent
reviewed_by: ""
---

Một tập bị chặn nằm trong một hình cầu. Trong $\mathbb{R}^m$, một tập bị chặn cũng nằm trong hữu hạn hình cầu bán kính $\varepsilon$, với mỗi $\varepsilon > 0$, vì một khối lập phương có thể được cắt thành các khối lập phương nhỏ. Trong hình cầu đơn vị của $\ell^2$, điều này không còn đúng. Tính chất mạnh hơn đúng trong $\mathbb{R}^m$ là chủ đề của mục này.

::: definition def:cpt-epsilon-net (ε-lưới)
Cho $A$ là một tập con của một không gian mêtric $X$ và cho $\varepsilon > 0$. Một tập $S \subseteq X$ là một **ε-lưới** của $A$ khi mỗi điểm của $A$ nằm cách một điểm nào đó của $S$ một khoảng nhỏ hơn $\varepsilon$. Nói cách khác, $A \subseteq \bigcup_{s \in S} B(s, \varepsilon)$.
:::

::: lean def:cpt-epsilon-net
:::

::: definition def:cpt-totally-bounded (Tập hoàn toàn bị chặn)
Một tập con $A$ của một không gian mêtric là **hoàn toàn bị chặn** khi với mỗi $\varepsilon > 0$ nó có một $\varepsilon$-lưới hữu hạn.
:::

::: lean def:cpt-totally-bounded
:::

Các điểm của một $\varepsilon$-lưới có thể nằm ngoài $A$. Điều này cho thấy rõ rằng một tập con của một tập hoàn toàn bị chặn là hoàn toàn bị chặn, vì một $\varepsilon$-lưới của tập lớn hơn cũng là một lưới như vậy của tập nhỏ hơn. Trong các chứng minh dưới đây, ta thường muốn các điểm nằm trong $A$, và mệnh đề tiếp theo cho thấy ta chỉ mất một hệ số 2.

::: proposition prop:cpt-net-inside (Lưới gồm các điểm của tập)
Nếu $A$ có một $\varepsilon$-lưới hữu hạn với $n$ điểm, thì $A$ có một $2\varepsilon$-lưới với không quá $n$ điểm, tất cả đều là điểm của $A$. Vậy một tập $A$ là hoàn toàn bị chặn khi và chỉ khi với mỗi $\varepsilon > 0$ nó có một $\varepsilon$-lưới hữu hạn gồm các điểm của $A$.
:::

::: proof
Cho $S$ là một $\varepsilon$-lưới của $A$ với $n$ điểm. Với mỗi $s \in S$ mà hình cầu $B(s, \varepsilon)$ của nó giao $A$, chọn một điểm $a_s \in A \cap B(s, \varepsilon)$. Mỗi $x \in A$ nằm trong một $B(s, \varepsilon)$ nào đó, và khi đó $d(x, a_s) \le d(x, s) + d(s, a_s) < 2\varepsilon$. Vậy các điểm $a_s$ tạo thành một $2\varepsilon$-lưới của $A$.
:::

::: lean prop:cpt-net-inside
:::

Với một tập $A$ và $\varepsilon > 0$, số điểm nhỏ nhất của một $\varepsilon$-lưới của $A$ gồm các điểm của $A$ là [số phủ]{.idx} $N(A, \varepsilon)$. Nó hữu hạn với mỗi $\varepsilon$ khi và chỉ khi $A$ hoàn toàn bị chặn, và nó tăng khi $\varepsilon$ giảm. Với khoảng $[0, 1]$, các khoảng mở độ dài $2\varepsilon$ quanh $n$ điểm phủ $[0, 1]$ khi và chỉ khi $2\varepsilon n > 1$ với một cách chọn điểm tốt, nên $N([0, 1], \varepsilon) = \lfloor 1/(2\varepsilon) \rfloor + 1$. Lưới trong @fig:cpt-epsilon-net gồm các điểm của chính tập đó, như @prop:cpt-net-inside cho phép.

::: figure fig:cpt-epsilon-net {fig=n3-cpt-epsilon-net width=0.7}
Một hình lưỡi liềm $K$ trong mặt phẳng và một $\varepsilon$-lưới của nó, với bán kính $\varepsilon$ được đánh dấu ở bên trái. Các điểm của lưới nằm trong $K$, và các hình tròn mở bán kính $\varepsilon$ quanh chúng phủ $K$. Hai điểm bất kỳ của lưới cách nhau ít nhất $\varepsilon$, vì phương pháp tham lam của @alg:cpt-greedy-net đã chọn chúng.
:::

## Bị chặn và hoàn toàn bị chặn

Một tập hoàn toàn bị chặn $A$ là bị chặn. Lấy một $1$-lưới hữu hạn $\{ s_1, \dots, s_n \}$ của $A$. Mỗi điểm của $A$ nằm cách một $s_i$ nào đó không quá $1$, nên $A$ nằm trong hình cầu quanh $s_1$ bán kính $1 + \max_i d(s_1, s_i)$. Trong $\mathbb{R}^m$ chiều ngược lại đúng.

::: proposition prop:cpt-rm-totally-bounded (Các tập bị chặn của $\mathbb{R}^m$)
Mỗi tập con bị chặn của $\mathbb{R}^m$, với một mêtric bất kỳ trong các mêtric $d_1$, $d_2$ và $d_\infty$, là hoàn toàn bị chặn.
:::

::: proof
Cho $A$ bị chặn, để $A$ nằm trong một khối lập phương $[-R, R]^m$. Cho $\varepsilon > 0$, đặt $h = \varepsilon / m$, và cho $G$ là tập các điểm có các tọa độ là bội nguyên của $h$ trong $[-R - h, R + h]$. Tập này hữu hạn. Mỗi $x \in A$ có một điểm $g \in G$ với $|x_j - g_j| \le h/2$ với mỗi $j$, bằng cách làm tròn mỗi tọa độ tới một bội gần nhất của $h$. Khi đó $d_\infty(x, g) \le d_2(x, g) \le d_1(x, g) \le mh/2 < \varepsilon$. Vậy $G$ là một $\varepsilon$-lưới hữu hạn của $A$ với mỗi mêtric trong ba mêtric.
:::

::: lean prop:cpt-rm-totally-bounded
:::

Trong số chiều vô hạn, các tập bị chặn không nhất thiết hoàn toàn bị chặn.

::: example ex:cpt-l2-ball-not-tb (Hình cầu đơn vị của $\ell^2$)
Hình cầu đóng đơn vị của $\ell^2$ chứa các vectơ đơn vị $e^{(n)}$, và $d_2(e^{(m)}, e^{(n)}) = \sqrt 2$ với $m \ne n$ (@fig:cpt-l2-unit-vectors). Một hình cầu $B(s, \sqrt 2 / 2)$ chứa không quá một vectơ trong số đó, vì hai điểm của hình cầu cách nhau một khoảng nhỏ hơn $\sqrt 2$. Vậy hữu hạn hình cầu như vậy chỉ chứa hữu hạn vectơ $e^{(n)}$, và chúng không phủ hình cầu đơn vị. Hình cầu đóng đơn vị của $\ell^2$ bị chặn nhưng không hoàn toàn bị chặn. Một không gian rời rạc vô hạn là một ví dụ khác: nó bị chặn, và các hình cầu bán kính $\tfrac12$ là các điểm đơn.
:::

::: figure fig:cpt-l2-unit-vectors {fig=n3-cpt-l2-unit-vectors width=0.6}
Ba vectơ đơn vị đầu tiên $e^{(1)}$, $e^{(2)}$ và $e^{(3)}$ của $\ell^2$, vẽ trong ba chiều. Mỗi vectơ có độ dài $1$, và hai vectơ bất kỳ cách nhau $\sqrt 2$. Điều tương tự đúng với tất cả vô hạn vectơ đơn vị, nên không họ hữu hạn hình cầu bán kính $\sqrt 2/2$ nào phủ chúng.
:::

## Một lưới tham lam

Một tập hữu hạn điểm luôn có một $\varepsilon$-lưới, chính là nó. Để tìm một lưới nhỏ, máy tính có thể đi qua các điểm một lần và chỉ giữ một điểm khi nó ở xa các điểm đã giữ cho tới lúc đó.

::: algorithm alg:cpt-greedy-net (Một ε-lưới tham lam)
1. cho các điểm $p_1, \dots, p_n$ của một không gian mêtric và một số $\varepsilon > 0$
2. đặt $S = \emptyset$
3. với $i = 1, 2, \dots, n$
4. | nếu $d(p_i, s) \ge \varepsilon$ với mỗi $s \in S$, thêm $p_i$ vào $S$
5. trả về $S$
:::

::: proposition prop:cpt-greedy-net (Lưới tham lam gần nhỏ nhất)
Cho $A = \{ p_1, \dots, p_n \}$ và cho $S$ là kết quả của @alg:cpt-greedy-net. Khi đó $S$ là một $\varepsilon$-lưới của $A$ gồm các điểm của $A$, hai điểm bất kỳ của $S$ cách nhau ít nhất $\varepsilon$, và
$$ N(A, \varepsilon) \le |S| \le N(A, \varepsilon/2) . $$ {#eq:cpt-greedy-bound}
:::

::: proof
Mỗi điểm $p_i$ hoặc được thêm vào $S$, hoặc không được thêm vì $d(p_i, s) < \varepsilon$ với một $s$ nào đó đã có trong $S$. Trong cả hai trường hợp, nó nằm cách một điểm của $S$ một khoảng nhỏ hơn $\varepsilon$. Khi một điểm được thêm vào, nó cách mỗi điểm có trước của $S$ ít nhất $\varepsilon$. Điều này chứng minh hai khẳng định đầu, và bất đẳng thức bên trái của @eq:cpt-greedy-bound suy ra từ định nghĩa của $N(A, \varepsilon)$.

Với bất đẳng thức bên phải, cho $T \subseteq A$ là một $(\varepsilon/2)$-lưới của $A$ với $N(A, \varepsilon/2)$ điểm. Mỗi $s \in S$ nằm trong một hình cầu $B(t, \varepsilon/2)$ với $t \in T$. Hai điểm khác nhau của $S$ không thể nằm trong cùng một hình cầu, vì khi đó chúng sẽ cách nhau một khoảng nhỏ hơn $\varepsilon$. Vậy việc gán cho mỗi $s$ một $t$ như vậy cho một đơn ánh từ $S$ vào $T$, và $|S| \le |T|$.
:::

Gói Go của chương này làm việc với các điểm thuộc kiểu bất kỳ và một hàm khoảng cách bất kỳ. Thân vòng lặp quyết định có giữ một điểm hay không là:

```go file=examples/N3/cover/cover.go region=greedy
far := true
for _, j := range net {
    if d(x, pts[j]) < eps {
        far = false // x is covered by the ball about pts[j]
        break
    }
}
if far {
    net = append(net, i) // x starts a new ball
}
```

Các phép kiểm thử chạy phương pháp này trên 1001 điểm cách đều của $[0, 1]$. Với $\varepsilon = \tfrac12$, nó giữ ba điểm $0$, $\tfrac12$ và $1$, trong khi hai điểm $\tfrac14$ và $\tfrac34$ đã tạo thành một $\tfrac12$-lưới, nên $N([0, 1], \tfrac12) = 2$. Với $\varepsilon = 0.1$, nó giữ mười điểm cách nhau khoảng $0.1$, trong khi $N([0, 1], 0.1) = 6$. Vậy lưới tham lam có thể gần gấp đôi lưới nhỏ nhất, và hệ số trong @eq:cpt-greedy-bound thực sự xảy ra. Trên 50 vectơ đơn vị của $\mathbb{R}^{50}$ với $\varepsilon = 1.4$, phương pháp giữ cả 50 vectơ, như @ex:cpt-l2-ball-not-tb dự đoán, và với $\varepsilon = 1.5$ nó giữ một vectơ.

Cùng cách chọn tham lam đó áp dụng được cho một tập vô hạn $A$ không có $\varepsilon$-lưới hữu hạn. Chọn một $x_1 \in A$ bất kỳ. Cho $x_1, \dots, x_n$, các điểm này không phải là một $\varepsilon$-lưới của $A$, nên có một $x_{n+1} \in A$ với $d(x_{n+1}, x_i) \ge \varepsilon$ với mỗi $i \le n$. Kết quả là một dãy trong $A$ có các số hạng đôi một cách nhau ít nhất $\varepsilon$. @sec:cpt-equivalence dùng dãy này.

::: check chk:cpt-totally-bounded
1. Tìm $N([0, 1]^2, \varepsilon)$ với $d_\infty$ và $\varepsilon = \tfrac14$.
2. Chứng minh rằng bao đóng của một tập hoàn toàn bị chặn là hoàn toàn bị chặn.
3. $\mathbb{Z}$ có hoàn toàn bị chặn với mêtric $d(m, n) = |2^{-m} - 2^{-n}|$ không? Nó có bị chặn không?
:::
