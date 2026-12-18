---
title: Ánh xạ logistic khi tham số vượt quá 4
source: content/N10-dynamical-systems/08-symbolic-dynamics/05-symb-logistic.md
source_hash: "14f2fb1a"
translator: agent
reviewed_by: ""
---

Mục này quay lại ví dụ mở đầu. Với $\mu > 4$, ánh xạ logistic $f(x) = \mu x (1 - x)$ đưa một số điểm của $[0, 1]$ ra khỏi khoảng, và các điểm không bao giờ rời đi tạo thành một tập Cantor $\Lambda$. Các tên của @fig:symb-opening biến $f$ trên $\Lambda$ thành phép dịch trên $\Sigma_2$.

## Tập các điểm ở lại

Cho $\mu > 4$. Giá trị lớn nhất của $f$ là $f(\frac12) = \mu/4 > 1$. Phương trình $f(x) = 1$ có hai nghiệm $a$ và $1 - a$, với
$$ a = \frac{1 - \sqrt{1 - 4/\mu}}{2} \in \Big( 0, \frac12 \Big) . $$
Đặt $I_0 = [0, a]$ và $I_1 = [1 - a, 1]$. Một điểm của $[0, 1]$ có $f(x) \in [0, 1]$ khi và chỉ khi $x \in I_0 \cup I_1$. Một điểm đã rời $[0, 1]$ thì không bao giờ quay lại: nếu $x < 0$, thì $f(x) < x$, và nếu $x > 1$, thì $f(x) < 0$; vậy quỹ đạo giảm tới $-\infty$. Ánh xạ $f$ tăng trên $I_0$ và giảm trên $I_1$, và nó biến mỗi khoảng đó lên $[0, 1]$.

Gọi $\Lambda_n$ là tập các $x \in [0, 1]$ với $f^k(x) \in [0, 1]$ với $1 \le k \le n$, và đặt $\Lambda = \bigcap_n \Lambda_n$, tập các điểm có quỹ đạo ở lại trong $[0, 1]$.

::: definition def:symb-itinerary (Hành trình)
Cho $\mu > 4$ và $x \in \Lambda$. **Hành trình** của $x$ là dãy $S(x) = s_0 s_1 s_2 \ldots \in \Sigma_2$ với $s_k = 0$ khi $f^k(x) \in I_0$ và $s_k = 1$ khi $f^k(x) \in I_1$.
:::

Với một từ $w = w_0 \ldots w_{n-1}$, gọi $I_w$ là tập các $x \in [0, 1]$ với $f^k(x) \in I_{w_k}$ với $0 \le k < n$. Khi đó $\Lambda_n$ là hợp của $2^n$ tập $I_w$ với $w$ độ dài $n$. Chẳng hạn, $S(0) = \overline{0}$, $S(1) = 1\overline{0}$, và điểm bất động $1 - 1/\mu$ có $S = \overline{1}$. Theo định nghĩa, $S(f(x)) = \sigma(S(x))$.

::: lemma lem:symb-intervals (Các khoảng của một từ)
Cho $\mu > 4$, và cho $g_0 \colon [0, 1] \to I_0$ và $g_1 \colon [0, 1] \to I_1$ là các nghịch đảo của $f$ trên $I_0$ và trên $I_1$. Với mọi từ $w$ độ dài $n$,
$$ I_w = g_{w_0} \circ g_{w_1} \circ \cdots \circ g_{w_{n-1}} ([0, 1]) , $$
là một khoảng đóng khác rỗng, và $f^n$ biến nó lên $[0, 1]$. $2^n$ khoảng $I_w$ rời nhau, và $I_{wj} \subseteq I_w$ với $j = 0, 1$.
:::

::: proof
Quy nạp theo $n$. Với $n = 1$, khoảng $I_{w_0} = g_{w_0}([0, 1])$ được $f$ biến lên $[0, 1]$. Với một từ dài hơn $w = w_0 w'$, một điểm $x$ nằm trong $I_w$ khi và chỉ khi $x \in I_{w_0}$ và $f(x) \in I_{w'}$, tức là $x = g_{w_0}(y)$ với $y \in I_{w'}$. Vậy $I_w = g_{w_0}(I_{w'})$, một khoảng đóng vì $g_{w_0}$ là một phép đồng phôi lên ảnh của nó, và $f^n = f^{n-1} \circ f$ biến nó lên $f^{n-1}(I_{w'}) = [0, 1]$. Hai từ khác nhau độ dài $n$ khác nhau lần đầu tại một vị trí $k$ nào đó, và khi đó các điểm của chúng có $f^k(x)$ trong hai tập rời nhau $I_0$ và $I_1$. Bao hàm $I_{wj} \subseteq I_w$ là định nghĩa.
:::

@fig:symb-logistic-cantor chỉ ra bốn bước đầu tiên với $\mu = 5$. Thứ tự của các khoảng $I_w$ dọc theo đường thẳng không phải là thứ tự của các số nhị phân $w$, vì $g_1$ đảo hướng. Trong hai khoảng con của $I_1$, khoảng nằm trong $I_{10}$ ở bên phải.

::: figure fig:symb-logistic-cantor {fig=n10-symb-logistic-cantor panels=2 width=1.0}
Tập $\Lambda$ với $\mu = 5$, với $a = 0.2764$. (a) Đồ thị của $f^2$ trên $\Lambda_1$, cắt tại độ cao $1$: bốn nhánh dốc, mỗi nhánh biến một khoảng $I_w$ với $w$ độ dài $2$ lên $[0, 1]$. (b) Các bước $\Lambda_n$ với $n = 1, \ldots, 4$, mỗi bước có $2^n$ khoảng. Ở đây $|f'| \ge \sqrt5$ trên $\Lambda_1$, và các khoảng của $\Lambda_n$ có độ dài không quá $a \cdot 5^{-(n-1)/2}$.
:::

## Định lý mã hóa

Đạo hàm $f'(x) = \mu (1 - 2x)$ có độ lớn nhỏ nhất trên $I_0 \cup I_1$ tại các đầu mút trong $a$ và $1 - a$:
$$ |f'(x)| \ge \mu (1 - 2a) = \mu \sqrt{1 - 4/\mu} = \sqrt{\mu^2 - 4\mu} \qquad (x \in I_0 \cup I_1) . $$ {#eq:symb-expansion}
Cận $c = \sqrt{\mu^2 - 4\mu}$ lớn hơn $1$ khi và chỉ khi $\mu^2 - 4\mu - 1 > 0$, tức là khi $\mu > 2 + \sqrt5 = 4.236$. Với $\mu = 4.5$ nó bằng $1.5$, và với $\mu = 5$ nó bằng $\sqrt5$.

::: theorem thm:symb-logistic (Ánh xạ logistic khi tham số vượt quá 4)
Cho $\mu > 4$. Tập $\Lambda$ compact, không có điểm cô lập, và không chứa khoảng nào, nên nó đồng phôi với tập Cantor. Hành trình $S \colon \Lambda \to \Sigma_2$ là một phép đồng phôi với $S \circ f = \sigma \circ S$, một phép liên hợp từ $f$ trên $\Lambda$ tới phép dịch trên $\Sigma_2$.
:::

Ta chứng minh định lý với $\mu > 2 + \sqrt5$. Với $4 < \mu \le 2 + \sqrt5$, đạo hàm nhỏ hơn $1$ gần $a$ và $1 - a$, và chứng minh cần một phép lặp của $f$ giãn trên $\Lambda$; @exr:symb-logistic-proof thực hiện điều này với $\mu = 4.1$ bằng $f^2$.

::: proof
Cho $\mu > 2 + \sqrt5$ và $c = \sqrt{\mu^2 - 4\mu} > 1$. Cho $w$ là một từ độ dài $n$. Theo @lem:symb-intervals, $f^{n-1}$ biến $I_w$ lên $I_{w_{n-1}}$, có độ dài $a$, và dọc đường các điểm ở lại trong $I_0 \cup I_1$. Theo quy tắc dây chuyền và @eq:symb-expansion, $|(f^{n-1})'| \ge c^{n-1}$ trên $I_w$, nên theo định lý giá trị trung bình
$$ |I_w| \le a\, c^{-(n-1)} . $$ {#eq:symb-length}

Với $s \in \Sigma_2$, các khoảng $I_{s_0 \ldots s_{n-1}}$ khác rỗng, đóng và lồng nhau, nên giao của chúng khác rỗng, và theo @eq:symb-length nó là một điểm duy nhất $x(s)$. Một điểm $x \in \Lambda$ có $S(x) = s$ khi và chỉ khi $x$ nằm trong mọi khoảng đó. Vậy $S$ là một song ánh từ $\Lambda$ lên $\Sigma_2$, với nghịch đảo $s \mapsto x(s)$.

Ánh xạ ngược liên tục: nếu $s$ và $t$ trùng nhau ở $n$ ký hiệu đầu tiên, thì $x(s)$ và $x(t)$ nằm trong cùng một khoảng $I_w$, nên $|x(s) - x(t)| \le a\, c^{-(n-1)}$. Tập $\Lambda$ là ảnh của không gian compact $\Sigma_2$ qua một ánh xạ liên tục, nên nó compact, và một song ánh liên tục từ một không gian compact lên một không gian mêtric là một phép đồng phôi. Vậy $S$ là một phép đồng phôi, và $S \circ f = \sigma \circ S$ đã được nhận xét ở trên. Theo @prop:symb-cantor, $\Lambda$ không có điểm cô lập. Nó không chứa khoảng nào, vì theo @eq:symb-length nó nằm trong một hợp các khoảng rời nhau có độ dài không quá $a\, c^{-(n-1)}$. Vậy $\Lambda$ là một tập Cantor, đồng phôi với $C$ qua $h \circ S$.
:::

Mọi điều đã chứng minh về phép dịch bây giờ đúng cho $f$ trên $\Lambda$. Theo @thm:symb-shift, $f$ có đúng $2^n$ điểm với $f^n(x) = x$, tất cả nằm trong $\Lambda$, và chúng trù mật trong $\Lambda$. Theo @prop:symb-dense-orbit, có một quỹ đạo trù mật trong $\Lambda$, và hai quỹ đạo trong $\Lambda$ tách xa nhau. Các điểm của $[0, 1]$ nằm ngoài $\Lambda$ thoát ra $-\infty$. Với $\mu = 4$ không điểm nào thoát ra, $\Lambda = [0, 1]$, và $f$ liên hợp với ánh xạ lều theo @prop:orb-tent-logistic; đến lượt mình, @sec:symb-markov mã hóa ánh xạ lều. Chương 7 theo dõi họ logistic từ $\mu = 0$ đến $4$.

## Tính các hành trình

Một hành trình được tính bằng cách lặp $f$ và so sánh với $\frac12$, vì $I_0$ nằm bên trái $\frac12$ và $I_1$ nằm bên phải. Chiều ngược lại, từ một từ đến khoảng của nó, dùng @lem:symb-intervals, với các nhánh ngược
$$ g_0(y) = \frac{1 - \sqrt{1 - 4y/\mu}}{2} , \qquad g_1(y) = \frac{1 + \sqrt{1 - 4y/\mu}}{2} . $$

::: algorithm alg:symb-itinerary (Hành trình và điểm của ánh xạ logistic khi tham số vượt quá 4)
1. đầu vào: $\mu > 4$, và hoặc một điểm $x \in [0, 1]$ cùng một độ dài $n$, hoặc một từ $w = w_0 \ldots w_{n-1}$
2. hành trình: với $k = 0, \ldots, n - 1$, dừng nếu $x \notin [0, 1]$ (quỹ đạo thoát ra); ngược lại ghi $s_k = 0$ nếu $x < \frac12$ và $s_k = 1$ trong trường hợp còn lại, và đặt $x \leftarrow f(x)$
3. điểm: $[\ell, r] \leftarrow [0, 1]$
4. với $k = n - 1$ giảm dần tới $0$: $[\ell, r] \leftarrow g_{w_k}([\ell, r])$, đổi chỗ hai đầu mút khi $w_k = 1$
5. trả về hành trình $s_0 \ldots s_{n-1}$, hoặc khoảng $I_w = [\ell, r]$, có độ dài không quá $a\, c^{-(n-1)}$ theo @eq:symb-length
:::

Các hàm `Itinerary` và `Point` của gói `shift` làm theo bước 2 và các bước 3 đến 5.

```go file=examples/N10/shift/shift.go region=point
branch := func(sym int, y float64) float64 {
    r := math.Sqrt(1 - 4*y/mu)
    if sym == 0 {
        return (1 - r) / 2
    }
    return (1 + r) / 2
}
lo, hi = 0, 1
for k := len(s) - 1; k >= 0; k-- {
    lo, hi = branch(s[k], lo), branch(s[k], hi)
    if lo > hi {
        lo, hi = hi, lo
    }
}
return lo, hi
```

Hành trình tính bằng số dấu phẩy động chỉ đáng tin cậy trong một số bước hạn chế. Theo @eq:symb-expansion, sai số của $f^k(x)$ tăng như $c^k$, nên với độ chính xác kép có nhiều nhất khoảng $52 \log 2/\log c$ ký hiệu đúng, tức là $89$ với $\mu = 4.5$. Vì $c$ chỉ là một cận dưới của $|f'|$, số thực sự nhỏ hơn, khoảng $33$ với $\mu = 4.5$. Chiều ngược lại không có giới hạn như vậy, vì với $c > 1$ các nhánh $g_j$ co.

::: check chk:symb-logistic
1. Với $\mu = 4.5$, tìm $a$, và kiểm tra rằng $I_0 = [0, \frac13]$ và $I_1 = [\frac23, 1]$.
2. Điểm nào của $\Lambda$ có hành trình $\overline{0}$, và điểm nào có $\overline{1}$?
3. Với $\mu = 5$, có bao nhiêu điểm của $\Lambda$ có $f^4(x) = x$, và bao nhiêu điểm trong số đó có chu kỳ nguyên tố $4$?
:::
