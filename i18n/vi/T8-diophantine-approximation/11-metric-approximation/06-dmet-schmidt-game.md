---
title: "Một trò chơi với các khoảng"
source: content/T8-diophantine-approximation/11-metric-approximation/06-dmet-schmidt-game.md
source_hash: "d8d0757d"
translator: agent
reviewed_by: ""
---

Tập các số xấp xỉ kém có độ đo $0$ (@exr:dmet-bad-null). Một tập Cantor có thể cho thấy số chiều của nó là $1$. Schmidt tìm được một chứng minh hay hơn, một trò chơi của hai người. Nó cho số chiều, và nó cho thấy các tập như vậy có điểm chung ngay cả khi có vô hạn tập.

::: definition def:dmet-schmidt-game (Trò chơi Schmidt và các tập thắng) {lean="none: Mathlib has no topological games of this kind"}
Cho $\alpha, \beta \in (0, 1)$, và cho $S \subseteq \mathbb{R}$. Trong **trò chơi Schmidt**, trước tiên Bob chọn một khoảng đóng $B_0$ có bán kính $\rho > 0$ bất kỳ. Sau đó Alice chọn một khoảng đóng $A_1 \subseteq B_0$ có bán kính $\alpha\rho$, Bob chọn $B_1 \subseteq A_1$ có bán kính $\alpha\beta\rho$, và cứ thế tiếp tục. Bán kính được nhân với $\alpha$ ở mỗi nước đi của Alice, và với $\beta$ ở mỗi nước đi của Bob. Đúng một điểm $\xi$ nằm trong mọi khoảng. Alice thắng nếu $\xi \in S$.

Tập $S$ là $(\alpha, \beta)$-thắng nếu Alice có một chiến lược thắng trước mọi nước đi của Bob. Nó là $\alpha$-thắng nếu nó là $(\alpha, \beta)$-thắng với mỗi $\beta \in (0, 1)$. Nó là một **tập thắng** nếu nó là $\alpha$-thắng với một $\alpha$ nào đó.
:::

Alice thường muốn tránh xa một điểm $z$, như trong @fig:dmet-game.

::: figure fig:dmet-game {fig=t8-dmet-game width=0.95}
Hai lượt với $\alpha = \beta = \frac12$. Mỗi hàng ứng với một nước đi, và thời gian đi xuống dưới. Khoảng tối quanh $z$ bị cấm. Alice đi ra xa nó hai lần, và sau đó không nước đi nào của Bob có thể chạm tới nó.
:::

::: theorem thm:dmet-winning-dimension (Schmidt) {lean="none: Mathlib has dimH but no winning sets"}
Nếu $S \subseteq \mathbb{R}$ là một tập thắng, thì $S \cap I$ có số chiều Hausdorff $1$ với mỗi khoảng mở $I \neq \emptyset$.
:::

::: proof
Cho $S$ là $\alpha$-thắng, cho $N \geq 3$ là một số nguyên, và lấy $\beta = \frac1N$. Alice chơi theo một chiến lược thắng. Bob bắt đầu với một khoảng $B_0 \subseteq I$ có độ dài $\ell_0$.

*Nhiều ván cùng một lúc.* Khi Alice đã chọn một khoảng có độ dài $\ell$, hãy cắt nó thành $N$ khoảng đóng có độ dài $\frac\ell N$ nằm cạnh nhau. Bob xét khoảng thứ nhất, thứ ba, thứ năm, v.v. Đây là $M \geq \frac N2$ nước đi, và các khe hở giữa chúng ít nhất là $\frac\ell N$. Ta theo dõi cả $M$ nước đi, cùng với câu trả lời của Alice cho mỗi nước. Sau $k$ lượt, có $M^k$ khoảng có độ dài $\ell_k = \ell_0(\frac\alpha N)^k$. Khoảng cách giữa hai khoảng bất kỳ trong số đó ít nhất là $\ell_k$. Gọi $E_k$ là hợp của chúng và $E = \bigcap E_k$. Mỗi điểm của $E$ là kết quả của một ván mà Alice chơi theo chiến lược của mình. Vậy $E \subseteq S \cap I$.

*Khối lượng.* Như trong @sec:dmet-jarnik, có một độ đo $\mu$ cho mỗi khoảng của $E_k$ khối lượng $M^{-k}$, với $\mu(E) = 1$. Cho $U$ là một tập đóng có đường kính $d$ với $\ell_{k+1} \leq d < \ell_k$. Nó gặp không quá một khoảng của $E_k$, nên $\mu(U) \leq M^{-k}$. Đặt $s = \frac{\log M}{\log(N/\alpha)}$. Khi đó $(\ell_{k+1}/\ell_0)^s = M^{-k-1}$, do đó $\mu(U) \leq M(d/\ell_0)^s$. Theo nguyên lý phân bố khối lượng (N6, @thm:haus-mass-distribution), ta có
$$ \dim_H(S \cap I) \geq \frac{\log M}{\log(N/\alpha)} \geq \frac{\log N - \log2}{\log N + \log(1/\alpha)} . $$ {#eq:dmet-winning-dimension}
Ở đây $\alpha$ cố định, và $S$ là $(\alpha, \frac1N)$-thắng với mọi $N \geq 3$. Khi $N \to \infty$, vế phải tiến đến $1$.
:::

::: proposition prop:dmet-winning-intersection (Vô hạn tập thắng) {lean="none: Mathlib has no winning sets"}
Cho $0 < \alpha < 1$. Nếu $S_1, S_2, \dots$ là $\alpha$-thắng, thì $\bigcap_jS_j$ là $\alpha$-thắng. Nếu $S$ là $\alpha$-thắng, thì mỗi tập tịnh tiến $S + t$ cũng vậy.
:::

::: proof
Cho Bob chơi với $\beta$, và đánh số các nước đi của Alice là $1, 2, 3, \dots$. Alice dùng các nước $1, 3, 5, \dots$ cho $S_1$, các nước $2, 6, 10, \dots$ cho $S_2$, và nói chung các nước $k \equiv 2^{j-1} \pmod{2^j}$ cho $S_j$. Giữa hai nước liên tiếp dành cho $S_j$ có $2^j - 1$ nước khác của Alice và $2^j$ nước của Bob. Tất cả chúng nhân bán kính với $\beta_j = \beta(\alpha\beta)^{2^j-1}$. Vậy các nước dành cho $S_j$ thuộc về một trò chơi cho $S_j$ với các số $\alpha$ và $\beta_j$, trong đó mọi thứ ở giữa chúng được tính là một nước đi của Bob. Alice theo một chiến lược thắng của trò chơi này. Các trò chơi với mọi $j$ có cùng một kết quả $\xi$, và nó nằm trong mọi $S_j$.

Với $S + t$, Alice dời mọi khoảng đi $-t$, và chơi cho $S$.
:::

## Các số xấp xỉ kém tạo thành một tập thắng

Gọi $\mathrm{Bad}$ là tập các số xấp xỉ kém: các số thực $\xi$ có một số $c > 0$ sao cho $\lvert\xi - \frac pq\rvert \geq \frac c{q^2}$ với mọi phân số.

::: theorem thm:dmet-bad-winning (Schmidt) {lean="none: Mathlib has neither winning sets nor badly approximable numbers"}
Tập $\mathrm{Bad}$ là $\alpha$-thắng với $0 < \alpha \leq \frac12$.
:::

Ý tưởng là như sau: Alice phải tránh khoảng có bán kính $\frac c{q^2}$ quanh mỗi phân số. Cô xếp các phân số theo $q$. Khi khoảng đang chơi có bán kính nhỏ hơn $\frac1{q^2}$ một chút, chỉ có một phân số như vậy ở gần nó, và Alice chạy ra xa phân số này.

::: proof
Cho $\beta \in (0, 1)$ và đặt $\gamma = 1 - 2\alpha + \alpha\beta$. Khi đó $0 < \gamma < 1$.

*Chạy ra xa.* Cho khoảng của Bob có tâm $b$ và bán kính $\rho$, và cho $z$ là một điểm. Alice đặt khoảng của mình càng xa $z$ càng tốt, nên tâm của nó là $b + (1 - \alpha)\rho$ hoặc $b - (1 - \alpha)\rho$. Tâm của khoảng tiếp theo của Bob khác tâm này không quá $\alpha(1 - \beta)\rho$. Vậy khoảng cách từ tâm đến $z$ tăng ít nhất
$$ (1 - \alpha)\rho - \alpha(1 - \beta)\rho = \gamma\rho $$ {#eq:dmet-run}
trong lượt này. Chọn $t$ với $(\alpha\beta)^t \leq \frac\gamma2$. Sau $t$ lượt loại này, tâm cách $z$ ít nhất $\gamma\rho$, và bán kính không quá $\frac{\gamma\rho}2$. Vậy mọi điểm của khoảng cách $z$ ít nhất $\frac{\gamma\rho}2$.

*Kế hoạch của Alice.* Đặt $R = (\alpha\beta)^{-t}$. Alice đi các nước tùy ý cho đến khi Bob có một khoảng với bán kính $r \leq \frac1{4R}$. Đặt $c = \frac{\gamma r}2$. Từ đây trở đi, trò chơi gồm các giai đoạn, mỗi giai đoạn có $t$ lượt. Giai đoạn $j$ bắt đầu với bán kính $rR^{1-j}$, và nó ứng với các phân số tối giản $\frac pq$ có $R^{j-1} \leq q^2 < R^j$. Ta gọi một phân số như vậy là nguy hiểm nếu khoảng mở có bán kính $\frac c{q^2}$ quanh nó gặp khoảng của Bob ở đầu giai đoạn.

*Không quá một phân số nguy hiểm.* Hai phân số khác nhau của giai đoạn $j$ cách nhau ít nhất $\frac1{qq'} > R^{-j}$. Hai phân số nguy hiểm cách nhau không quá
$$ 2rR^{1-j} + 2cR^{1-j} \leq \bigl(\tfrac12 + \tfrac\gamma4\bigr)R^{-j} < R^{-j} . $$ {#eq:dmet-one-danger}
Vậy có không quá một phân số nguy hiểm, $z = \frac pq$. Nếu nó tồn tại, Alice chạy ra xa nó trong $t$ lượt. Sau các lượt này, mọi điểm của khoảng cách $z$ ít nhất $\frac\gamma2rR^{1-j} = cR^{1-j} \geq \frac c{q^2}$. Nếu không có phân số nào nguy hiểm, cô đi các nước tùy ý.

Kết quả $\xi$ của trò chơi cách mỗi phân số $\frac pq$ ít nhất $\frac c{q^2}$, vì mỗi $q$ thuộc về một giai đoạn. Vậy $\xi \in \mathrm{Bad}$.
:::

Vậy $\mathrm{Bad}$ có độ đo $0$ và số chiều $1$. Theo @prop:dmet-winning-intersection, nó gặp mỗi tập tịnh tiến của nó, và với các số thực $t_1, t_2, \dots$, giao của mọi tập $\mathrm{Bad} + t_i$ vẫn có số chiều $1$. Vậy một tập nhỏ theo nghĩa độ đo có thể là một tập lớn đối với một trò chơi. @exr:dmet-sum-of-two dùng điều này để viết mỗi số thực thành tổng của hai số xấp xỉ kém.

::: example ex:dmet-game (Một giai đoạn gần tỉ số vàng)
Cho $\alpha = \beta = \frac12$ và $r = \frac1{64}$. Khi đó $\gamma = \frac14$, $t = 2$, $R = 16$ và $c = \frac1{512}$. Giai đoạn $j$ ứng với các mẫu số $4^{j-1} \leq q < 4^j$.

Đặt $\theta = \frac{\sqrt5-1}2$. Số này thỏa mãn $q^2\lvert\theta - \frac pq\rvert \geq 1 - \theta = 0.38\ldots$ với mọi phân số. Nếu khoảng của Bob có tâm $\theta$ ở đầu giai đoạn $j$, thì không có phân số nào nguy hiểm, vì $q^2(rR^{1-j} + \frac c{q^2}) < \frac14 + \frac1{512}$. Alice được chọn tự do.

Bây giờ cho Bob nhắm vào phân số $\frac35$, một phân số hội tụ của $\theta$. Giả sử giai đoạn 2 bắt đầu với tâm $\frac35$ và bán kính $\frac1{1024}$. Lúc này $z = \frac35$ là nguy hiểm. Alice lấy nửa bên trái, kết thúc tại $\frac35$. Bob quay lại xa nhất có thể, đến tâm $\frac35 - \frac1{4096}$ và bán kính $\frac1{4096}$. Alice lại lấy nửa bên trái, và bây giờ khoảng kết thúc tại $\frac35 - \frac1{4096}$. Mọi điểm về sau cách $\frac35$ ít nhất chừng ấy, và $\frac1{4096} > \frac c{25} = \frac1{12800}$.
:::

Hàm `Play` trong chương trình của ta chơi cho Alice trong trường hợp này với các phân số chính xác. `Danger` tìm các phân số nguy hiểm, và `Away` là nước đi ra xa $z$.

```go file=examples/T8/metric/dmet_game.go region=game
// Play lets Alice play for alpha = beta = 1/2 with c = 1/512. The first ball
// has the radius 1/64. A stage has two rounds and divides the radius by 16. In
// stage j the denominators are those with 4^(j-1) <= q < 4^j. It returns the
// last ball and the number of stages with a dangerous fraction.
func Play(b Ball, stages int, bob func(Ball) Ball) (last Ball, danger int) {
    half, c := big.NewRat(1, 2), big.NewRat(1, 512)
    for q := int64(1); stages > 0; stages, q = stages-1, 4*q {
        z := b.C
        if d := Danger(b, q, 4*q, c); len(d) > 0 {
            z, danger = d[0], danger+1
        }
        for range 2 {
            b = bob(Away(b, z, half))
        }
    }
    return b, danger
}
```

Nếu Bob nhắm vào $\frac12$ trong năm giai đoạn, thì khai triển của mọi điểm trong khoảng cuối cùng bắt đầu bằng $[0; 2, 47, 1, 1, 5]$. Không thương riêng nào có thể lớn hơn $\frac1c = 512$, theo sai số của một phân số hội tụ (T1, @thm:cfr-error).

::: check chk:dmet-schmidt-game
1. Tập các số vô tỉ có phải là tập thắng không?
2. Một tập $S$ với $\frac12 \notin S$ có thể là $\alpha$-thắng với $\alpha > \frac12$ không?
3. Chứng minh của @thm:dmet-bad-winning dùng $\alpha \leq \frac12$ ở đâu?
:::
