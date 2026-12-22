---
title: Các tính chất của tập Julia
source: content/N10-dynamical-systems/13-julia-sets/04-jul-properties.md
source_hash: "fb43f7f0"
translator: agent
reviewed_by: ""
---

Các ví dụ gợi ý rằng $J_c$ mang toàn bộ động lực học thú vị, và đó là một tập lớn. Mục này chứng minh một phần đầu của bức tranh đó, với một bổ đề về cách $f$ di chuyển các đĩa và một cận cho đạo hàm của đa thức.

::: definition def:jul-completely-invariant (Tập bất biến hoàn toàn)
Một tập $E \subseteq \mathbb{C}$ là một **tập bất biến hoàn toàn** dưới $f$ nếu $f^{-1}(E) = E$.
:::

Vì $f$ ánh xạ $\mathbb{C}$ lên $\mathbb{C}$, điều kiện này cũng cho $f(E) = f(f^{-1}(E)) = E$. Vậy $z \in E$ khi và chỉ khi $f(z) \in E$: các quỹ đạo không bao giờ đi vào hay rời khỏi $E$, dù tiến hay lùi.

::: lemma lem:jul-open (Nghiệm dịch chuyển ít)
Cho $f(z_0) = w_0$ và $|w - w_0| < \varepsilon^2$. Khi đó có một $z$ với $f(z) = w$ thỏa mãn $|z - z_0| < \varepsilon$. Do đó $f$ ánh xạ các tập mở lên các tập mở.
:::

::: proof
Gọi $z_1, z_2$ là các nghiệm của $z^2 = w - c$, sao cho $z^2 - (w - c) = (z - z_1)(z - z_2)$. Tại $z = z_0$, đẳng thức này là
$$ (z_0 - z_1)(z_0 - z_2) = z_0^2 + c - w = w_0 - w . $$
Tích của hai khoảng cách nhỏ hơn $\varepsilon^2$, nên một trong hai khoảng cách nhỏ hơn $\varepsilon$. Nếu $U$ mở và $z_0 \in U$, ta chọn $\varepsilon$ sao cho đĩa bán kính $\varepsilon$ tâm $z_0$ nằm trong $U$. Khi đó đĩa bán kính $\varepsilon^2$ tâm $w_0$ nằm trong $f(U)$.
:::

::: theorem thm:jul-invariant (Tính bất biến)
Các tập $K_c$, $\operatorname{int} K_c$, $J_c$ và $A(\infty)$ là bất biến hoàn toàn dưới $f_c$.
:::

::: proof
Quỹ đạo của $z$ bị chặn khi và chỉ khi quỹ đạo của $f(z)$ bị chặn, nên $f^{-1}(K_c) = K_c$, và phần bù $A(\infty)$ cũng bất biến hoàn toàn. Tập $f^{-1}(\operatorname{int} K_c)$ là mở, vì $f$ liên tục, và nằm trong $f^{-1}(K_c) = K_c$. Vậy nó nằm trong $\operatorname{int} K_c$. Ngược lại, $f(\operatorname{int} K_c)$ là mở theo @lem:jul-open và nằm trong $f(K_c) = K_c$, nên nó nằm trong $\operatorname{int} K_c$, nghĩa là $\operatorname{int} K_c \subseteq f^{-1}(\operatorname{int} K_c)$. Cuối cùng $J_c = K_c \setminus \operatorname{int} K_c$, và nghịch ảnh tôn trọng hiệu của các tập.
:::

Vậy $f$ ánh xạ $J_c$ lên chính nó, và mỗi điểm của $J_c$ có các nghịch ảnh nằm trong $J_c$. Bổ đề tiếp theo là công cụ giải tích duy nhất của chương trước mục cuối cùng. Nó chặn một đạo hàm bằng các giá trị trên một đường tròn.

::: lemma lem:jul-coefficient (Cận cho hệ số)
Cho $P$ là một đa thức, và giả sử $|P(z)| \le M$ trên đường tròn $|z - z_0| = r$. Khi đó $|P'(z_0)| \le M/r$.
:::

::: proof
Viết $P(z_0 + u) = \sum_{k=0}^{d} a_k u^k$, sao cho $a_1 = P'(z_0)$. Vì $\int_0^{2\pi} e^{imt}\,dt$ bằng $2\pi$ với $m = 0$ và bằng $0$ với mọi số nguyên $m$ khác,
$$ \frac{1}{2\pi} \int_0^{2\pi} P(z_0 + re^{it})\, e^{-it}\, dt = \sum_{k=0}^{d} a_k r^k \frac{1}{2\pi}\int_0^{2\pi} e^{i(k - 1)t}\, dt = a_1 r . $$
Tích phân của một hàm phức có môđun không vượt quá tích phân của môđun của hàm đó, và ở đây tích phân này không vượt quá $2\pi M$. Vậy $|a_1| r \le M$.
:::

::: proposition prop:jul-repelling (Các chu trình đẩy nằm trong tập Julia)
Mọi điểm tuần hoàn đẩy của $f_c$ nằm trong $J_c$, và mọi điểm tuần hoàn hút nằm trong $\operatorname{int} K_c$.
:::

::: proof
Khẳng định thứ hai có trong @sec:jul-basins. Cho $z_0$ có chu kỳ $n$ và nhân tử $\lambda$ với $|\lambda| > 1$. Quỹ đạo của nó bị chặn, nên $z_0 \in K_c$. Giả sử $z_0 \in \operatorname{int} K_c$, với đĩa đóng bán kính $r$ tâm $z_0$ nằm trong $K_c$. Với mọi $m$, đa thức $P = f^{nm}$ ánh xạ đĩa đó vào $K_c \subseteq D_R$, nên $|P| \le R$ trên đường tròn. Theo quy tắc dây chuyền $P'(z_0) = \lambda^m$, và @lem:jul-coefficient cho $|\lambda|^m \le R/r$ với mọi $m$. Điều này sai với $m$ lớn, nên $z_0 \notin \operatorname{int} K_c$, tức là $z_0 \in J_c$.
:::

Mệnh đề đặt các điểm bất động $(1 \mp \sqrt5)/2$ của basilica và $\alpha$, $\beta$ của con thỏ vào $J_c$, như các hình vẽ cho thấy. Với mọi $c$, một điểm bất động nằm trong $J_c$ ngay từ đầu. Đặt $\beta = \frac12 + \sqrt{\frac14 - c}$, với căn bậc hai có phần thực không âm. Khi đó $\operatorname{Re}(2\beta) \ge 1$, nên nhân tử $2\beta$ có $|2\beta| \ge 1$, với dấu bằng chỉ khi $\sqrt{1/4 - c} = 0$. Với $c \ne 1/4$, điểm $\beta$ là điểm đẩy, và nằm trong $J_c$.

## Tập Julia lớn đến đâu?

Thứ nhất, $J_c$ không có phần trong, vì một đĩa mở trong $J_c$ sẽ nằm trong $K_c$ và do đó trong $\operatorname{int} K_c$. Thứ hai, $K_c$ không có lỗ: miền hút $A(\infty)$ liên thông. Nếu $W$ là một thành phần bị chặn của $A(\infty)$ thì $\partial W \subseteq K_c$, nên $|f^n| \le R$ trên $\partial W$ với mọi $n$. Trên bao đóng của một tập mở bị chặn, một đa thức đạt môđun lớn nhất tại biên (@exr:jul-full), nên $|f^n| \le R$ trên $W$, và $W \subseteq K_c$, điều này sai. Với $c = 0$, có thể thấy cả hai sự kiện cùng lúc: $J_0$ là một đường tròn không có phần trong, và phần ngoài của đĩa đơn vị đóng là liên thông. Một hình vành khăn không bao giờ có thể là một tập Julia đặc, vì lỗ của nó sẽ là một phần bị chặn của $A(\infty)$.

$J_c$ là một tập vô hạn. Giả sử một tập hữu hạn $E$ có $|E|$ điểm là bất biến hoàn toàn. Mỗi $w \ne c$ có hai nghịch ảnh, còn $c$ chỉ có $0$, nên $f^{-1}(E)$ có $2|E| - 1$ điểm nếu $c \in E$ và $2|E|$ điểm trong trường hợp ngược lại. Vì $f^{-1}(E) = E$, điều này buộc $|E| = 1$ và $E = \{c\}$ với $f^{-1}(c) = \{c\}$, nên $c = 0$ và $E = \{0\}$. Nhưng $J_0$ là đường tròn đơn vị. Do đó $J_c$, khác rỗng, bất biến hoàn toàn và khác $\{0\}$, là vô hạn.

Còn nhiều điều hơn thế là đúng. Julia và Fatou đã chứng minh ba sự kiện sau với mọi $c$ [@milnor2006]. Mục cuối cùng của chương chứng minh hai sự kiện đầu.

1. $J_c$ không có điểm cô lập.
2. Với mọi $z \in J_c$, quỹ đạo ngược $\bigcup_{n} f^{-n}(z)$ trù mật trong $J_c$.
3. $J_c$ là bao đóng của tập các điểm tuần hoàn đẩy.

Sự kiện 2 cho một cách thứ hai để vẽ $J_c$. Bắt đầu tại một điểm của $J_c$, chẳng hạn điểm đẩy $\beta$, và áp dụng ngẫu nhiên một trong hai nhánh ngược $z \mapsto \pm\sqrt{z - c}$. Theo @thm:jul-invariant, mọi điểm đều ở lại trong $J_c$, và với xác suất $1$ chúng đến gần mọi điểm của nó. Các nhánh đảo ngược $f$, nên ở nơi $f$ đẩy thì chúng co, và các sai số làm tròn tắt dần.

::: algorithm alg:jul-inverse (Phép lặp ngược)
1. đầu vào: một tham số $c$, một điểm $z_0 \in J_c$, một số lượng $n$ và một số $s$ bước bỏ đi
2. $z \leftarrow z_0$
3. lặp lại $n + s$ lần: $z \leftarrow \sqrt{z - c}$; với xác suất $\frac12$, $z \leftarrow -z$; sau $s$ bước đầu, ghi lại $z$
4. trả về $n$ điểm đã ghi
:::

Hàm `Inverse` của gói Go thực hiện thuật toán này với bộ sinh của `math/rand/v2`.

```go file=examples/N10/julia/julia.go region=inverse
out := make([]complex128, 0, n)
z := z0
for k := 0; k < n+skip; k++ {
    z = cmplx.Sqrt(z - c)
    if rng.IntN(2) == 1 {
        z = -z
    }
    if k >= skip {
        out = append(out, z)
    }
}
```

::: pitfall pit:jul-inverse-start
Phép lặp ngược bắt đầu ở ngoài $J_c$ vẫn hoạt động, nhưng các điểm đầu tiên của nó sai. Quỹ đạo ngược của mọi điểm khác điểm ngoại lệ $0$ của $c = 0$ đều tích tụ trên $J_c$, nhưng một điểm xuất phát trong miền hút của một chu trình hút cho các điểm đầu tiên nằm trong miền hút đó, xa $J_c$. Với con thỏ, điểm xuất phát $0$ cho $\pm\sqrt{-c}$, các điểm này nằm trong $\operatorname{int} K_c$. Đây là lý do thuật toán bỏ đi $s$ bước đầu, và vì sao xuất phát tại $\beta$, một điểm nằm trong $J_c$, thì an toàn hơn.
:::

@fig:jul-inverse cho thấy phương pháp này với con thỏ. Với $10^3$ điểm, đường viền đã hiện ra, nhưng không đều: các điểm dồn lại ở đầu tai và hiếm khi tới những chỗ các phần của $K_c$ gặp nhau. Với $10^5$ điểm, đường viền gần như đầy đủ. Sự phân bố không đều này không phải lỗi của bộ sinh. Về lâu dài, các điểm được ghi tuân theo một phân phối cố định trên $J_c$, và phân phối này cho rất ít trọng số tại những chỗ hẹp giữa các phần của $K_c$. Với $c = -2$, có thể tìm chính xác phân phối này. Viết $z = 2\cos t$ với $t \in [0, \pi]$. Hai nhánh gửi $2\cos t$ tới $2\cos(t/2)$ và tới $-2\cos(t/2) = 2\cos(\pi - t/2)$, nên trên các góc chúng là $t \mapsto t/2$ và $t \mapsto \pi - t/2$. Mỗi nhánh chia đôi độ dài, và các ảnh $[0, \pi/2]$ và $[\pi/2, \pi]$ của chúng lát kín $[0, \pi]$. Vậy nếu $t$ phân phối đều trên $[0, \pi]$ thì nó vẫn phân phối đều sau một bước ngẫu nhiên. Khi đó các điểm $2\cos t$ có mật độ $1/(\pi\sqrt{4 - z^2})$ trên $(-2, 2)$, chính là mật độ $\rho$ của @eq:erg-logistic-density chuyển qua $z = 2 - 4x$. Mật độ lớn nhất gần các đầu mút $\pm 2$, như sự dồn điểm ở các đầu trong @fig:jul-inverse gợi ý.

::: figure fig:jul-inverse {fig=n10-jul-inverse panels=3 width=1.0}
Phép lặp ngược cho con thỏ từ $\beta$, với $10^3$, $10^4$ và $10^5$ điểm sau $20$ bước bỏ đi. Mỗi khung hình đánh dấu các ô của một lưới $150 \times 128$ mà các điểm ghé qua, trên nền $K_c$ vẽ nhạt. Các điểm dồn lại ở các đầu và tới những chỗ hẹp sau cùng.
:::

Hai phương pháp bổ sung cho nhau: thời gian thoát vẽ $K_c$ và cần một lưới, còn phép lặp ngược vẽ chính $J_c$ và chỉ cần một điểm xuất phát nằm trong nó.

::: check chk:jul-properties
1. Chứng minh rằng $\{0\}$ là bất biến hoàn toàn với $c = 0$, và tập $\{-1, 0\}$ không bất biến hoàn toàn với $c = -1$.
2. Áp dụng @lem:jul-coefficient cho $P(z) = z^d$ trên $|z| = r$ quanh $z_0 = 0$. Cận đó có chặt không?
3. Với $c = -2$, phép lặp ngược bắt đầu từ điểm nào, và vì sao mọi điểm của nó nằm trong $[-2, 2]$?
:::
