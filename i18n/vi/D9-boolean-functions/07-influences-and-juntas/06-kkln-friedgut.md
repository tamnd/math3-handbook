---
title: "Định lý Friedgut"
source: content/D9-boolean-functions/07-influences-and-juntas/06-kkln-friedgut.md
source_hash: "c6ee3b3f"
translator: agent
reviewed_by: ""
---

Một $k$-junta Boole có $\mathbf{I}[f] \le k$, vì các độ ảnh hưởng của nó không vượt quá $1$ và bằng $0$ bên ngoài $k$ bit. Định lý Friedgut là một mệnh đề đảo: một tổng độ ảnh hưởng nhỏ làm cho $f$ gần một junta. Chứng minh ghép ba sự kiện đã có từ trước. Trọng lượng của $f$ ở các bậc lớn hơn một bậc $k$ là nhỏ, nhờ tổng độ ảnh hưởng. Các bit có độ ảnh hưởng nhỏ mang ít trọng lượng trên các tập có không quá $k$ phần tử, theo @lem:kkln-derivative. Và junta tốt nhất trên các bit còn lại gần $f$, theo @prop:kkln-best-junta.

## Trọng lượng ra ngoài J

::: lemma lem:kkln-outside-weight (Trọng lượng ra ngoài các bit có độ ảnh hưởng lớn) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$, cho $k \ge 1$ và $\tau > 0$, và cho $J = \{i : \operatorname{Inf}_i[f] \ge \tau\}$. Khi đó $|J| \le \mathbf{I}[f]/\tau$ và

$$ \sum_{S \not\subseteq J, \, |S| \le k} \hat{f}(S)^2 \le 3^{k - 1} \, \tau^{1/2} \, \mathbf{I}[f] . $$ {#eq:kkln-outside-weight}
:::

::: proof
Mỗi $i \in J$ góp ít nhất $\tau$ vào $\mathbf{I}[f]$, nên $\tau |J| \le \mathbf{I}[f]$. Một tập $S \not\subseteq J$ chứa một $i \notin J$ nào đó. Vậy mỗi số hạng của @eq:kkln-outside-weight xuất hiện trong ít nhất một trong các tổng $\sum_{S \ni i, \, |S| \le k} \hat{f}(S)^2$ với $i \notin J$. Theo dạng thứ hai của @lem:kkln-derivative, mỗi tổng như vậy không vượt quá $3^{k - 1} \operatorname{Inf}_i[f]^{3/2}$. Với $i \notin J$, $\operatorname{Inf}_i[f] < \tau$, nên $\operatorname{Inf}_i[f]^{3/2} \le \tau^{1/2} \operatorname{Inf}_i[f]$. Tổng theo $i \notin J$ không vượt quá $3^{k - 1} \tau^{1/2} \mathbf{I}[f]$.
:::

Vậy các tập bên ngoài $J$ chia thành hai lớp: các tập có không quá $k$ phần tử và các tập có nhiều phần tử hơn. @fig:kkln-lattice cho thấy các lớp này với hàm trong ví dụ chi tiết của @sec:kkln-juntas.

::: figure fig:kkln-lattice {fig=d9-kkln-lattice width=0.8}
Các tập con của $\{1, 2, 3, 4\}$ với $J = \{1, 2\}$ và $k = 2$. Các tập nằm trong $J$ có màu xanh lam, các tập có không quá $2$ phần tử và không nằm trong $J$ có màu cam, và các tập có nhiều hơn $2$ phần tử có màu trắng. Với hàm của @sec:kkln-juntas, ba lớp này mang các trọng lượng $\frac{10}{16}$, $\frac{4}{16}$ và $\frac{2}{16}$.
:::

## Định lý

::: theorem thm:kkln-friedgut (Friedgut) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ và $0 < \varepsilon \le 1$. Khi đó $f$ là $\varepsilon$-gần một junta Boole của không quá $27^{\mathbf{I}[f]/\varepsilon}$ bit. Chính xác hơn, đặt $I = \mathbf{I}[f]$.

1. Nếu $I \le \varepsilon$, thì $f$ là $\frac{1}{2} \varepsilon$-gần một hằng số.
2. Nếu $I > \varepsilon$, đặt $k = \lceil I/\varepsilon \rceil - 1$, $\tau = \varepsilon^2 \, 9^{1 - k} / I^2$ và $J = \{i : \operatorname{Inf}_i[f] \ge \tau\}$. Khi đó $\sum_{S \not\subseteq J} \hat{f}(S)^2 \le 2 \varepsilon$, hàm $\operatorname{sgn} \mathbb{E}_{\bar{J}} f$ là $\varepsilon$-gần $f$, và $|J| \le I^3 \, 9^{k - 1} / \varepsilon^2$.
:::

Đây là **định lý junta của Friedgut**. Theo phần ghi chú của [@odonnell2014, Chapter 9], định lý này có từ bài báo năm 1998 của Friedgut [@friedgut1998]. Kế hoạch chứng minh có bốn bước.

1. Trọng lượng ở các bậc lớn hơn $k$ không vượt quá $\varepsilon$, nhờ tổng độ ảnh hưởng.
2. Trọng lượng trên các tập có không quá $k$ phần tử và không nằm trong $J$ không vượt quá $\varepsilon$, theo @lem:kkln-outside-weight.
3. Vậy trọng lượng bên ngoài $J$ không vượt quá $2 \varepsilon$, và @prop:kkln-best-junta cho khoảng cách $\varepsilon$.
4. Theo @lem:kkln-outside-weight, số phần tử của $J$ không vượt quá $27^{I/\varepsilon}$.

::: proof
Phần 1. Theo @thm:infl-poincare, $\operatorname{Var}(f) \le I \le \varepsilon$. Lấy $J = \emptyset$. Trọng lượng bên ngoài $\emptyset$ là $\sum_{S \ne \emptyset} \hat{f}(S)^2 = \operatorname{Var}(f)$. Theo @eq:kkln-best-junta, hằng số $\operatorname{sgn} \mathbb{E}[f]$ có khoảng cách đến $f$ không quá $\frac{1}{2} \operatorname{Var}(f) \le \frac{1}{2} \varepsilon$. Trường hợp này bao gồm $I = 0$, khi đó $f$ là hằng. Một hằng số là một $0$-junta, và $1 \le 27^{I/\varepsilon}$.

Phần 2, Bước 1. Đặt $d = I/\varepsilon > 1$. Khi đó $k = \lceil d \rceil - 1 \ge 1$ và $k < d \le k + 1$. Theo @prop:infl-fourier, $I = \sum_S |S| \hat{f}(S)^2$. Mỗi tập với $|S| > k$ có $|S| \ge k + 1 \ge d$, nên $d \, W^{> k}[f] \le I$ và $W^{> k}[f] \le I/d = \varepsilon$. Đây là lập luận của @prop:tlrn-influence.

Bước 2. Theo @lem:kkln-outside-weight, các tập $S \not\subseteq J$ với $|S| \le k$ mang trọng lượng không quá $3^{k - 1} \tau^{1/2} I = 3^{k - 1} \cdot \varepsilon \, 3^{1 - k} I^{-1} \cdot I = \varepsilon$.

Bước 3. Một tập $S \not\subseteq J$ có $|S| \le k$ hoặc $|S| > k$. Vậy $\sum_{S \not\subseteq J} \hat{f}(S)^2 \le 2 \varepsilon$, và theo @eq:kkln-best-junta hàm $\operatorname{sgn} \mathbb{E}_{\bar{J}} f$ có khoảng cách đến $f$ không quá $\frac{1}{2} \cdot 2 \varepsilon = \varepsilon$. Hàm này chỉ phụ thuộc vào $J$.

Bước 4. Theo @lem:kkln-outside-weight, $|J| \le I/\tau = I^3 \, 9^{k - 1}/\varepsilon^2$. Ở đây $I^3/\varepsilon^2 = d^3 \varepsilon \le d^3$ và $k - 1 < d - 1$, nên $|J| < d^3 \, 9^{d - 1}$. Hàm $x^3 \, 3^{-x}$ trên $x > 0$ đạt giá trị lớn nhất tại $x = 3/\ln 3$, và giá trị này là $(3/(e \ln 3))^3 < 1.02$. Vậy $d^3 < 1.02 \cdot 3^d < 9 \cdot 3^d$, và $|J| < 9^{d - 1} \cdot 9 \cdot 3^d = 27^d$.
:::

Chứng minh cho các hằng số tường minh: bậc $k < I/\varepsilon$, ngưỡng cắt $\tau$, và cận $I^3 \, 9^{k - 1}/\varepsilon^2$. O'Donnell chứng minh cùng định lý này với $\tau = \varepsilon^2 \, 9^{-k}/I^2$ và $k = I/\varepsilon$, nên với cận $I^3 \, 9^k / \varepsilon^2$ [@odonnell2014, Theorem 9.28]. Nhận xét 9.29 của ông thay cơ số $9$ bằng $(2/\eta + 1)^2$ với mọi $\eta > 0$, với cái giá là thừa số $I^{2 + \eta}/\varepsilon^{1 + \eta}$ thay cho $I^3/\varepsilon^2$. Vậy cơ số của hàm mũ không phải là điều quan trọng. Điều quan trọng là số bit không phụ thuộc vào $n$.

```go file=examples/D9/kkl/kkl.go region=friedgut
q := new(big.Rat).Quo(total, eps)
c := new(big.Int).Quo(q.Num(), q.Denom()) // floor(I/eps)
if !q.IsInt() {
    c.Add(c, big.NewInt(1))
}
k := int(c.Int64()) - 1
I, _ := total.Float64()
e, _ := eps.Float64()
tau := e * e * math.Pow(9, float64(1-k)) / (I * I)
return k, tau, I / tau
```

## Một ví dụ chi tiết

Cho $I = 2$ và $\varepsilon = \frac{1}{10}$. Khi đó $I/\varepsilon = 20$, $k = 19$ và $\tau = \frac{1}{100} \cdot 9^{-18}/4 \approx 1.67 \cdot 10^{-20}$. Cận của $|J|$ là $800 \cdot 9^{18} \approx 1.2008 \cdot 10^{20}$, và $27^{20} \approx 4.2391 \cdot 10^{28}$. Vậy định lý chỉ cho thông tin khi $n > 10^{20}$. Có hai lý do làm cho số này lớn. Bậc $k$ tăng như $I/\varepsilon$, vì tổng độ ảnh hưởng chỉ kiểm soát trọng lượng ở bậc cao thông qua bất đẳng thức Markov. Và @lem:kkln-derivative mất một thừa số $3$ ở mỗi bậc: nhiễu với $\rho = 1/\sqrt{3}$ nhân trọng lượng ở bậc $j$ với $3^{-j}$.

Với nhiều hàm, cận này rất xa giá trị thật. @fig:kkln-bits cho thấy $f = \mathrm{Maj}(x_1, x_2, \mathrm{Tribes}_{3, 5}(x_3, \dots, x_{17}))$. Các độ ảnh hưởng của nó là $\frac{1}{2}$ với $x_1$ và $x_2$, và $\frac{1}{2} \cdot \frac{2401}{16384} \approx 0.0733$ với $15$ bit còn lại, vì một bit như vậy chỉ có vai trò khi $x_1 \ne x_2$. Vậy $\mathbf{I}[f] \approx 2.0991$. Với $\varepsilon = \frac{1}{4}$, chứng minh lấy $k = 8$ và $\tau \approx 2.97 \cdot 10^{-9}$, nên $J$ chứa cả $17$ bit. Nhưng hàm tốt nhất của $x_1$ và $x_2$ đã có khoảng cách $\frac{1}{2}(1 - (7/8)^5) \approx 0.2435 \le \frac{1}{4}$ đến $f$. Hàm này chỉ sai khi $x_1 \ne x_2$ và hàm bộ lạc bằng $-1$.

::: figure fig:kkln-bits {fig=d9-kkln-bits width=0.8}
Các độ ảnh hưởng của $f = \mathrm{Maj}(x_1, x_2, \mathrm{Tribes}_{3, 5}(x_3, \dots, x_{17}))$ theo thứ tự giảm dần, trên một trục lôgarit. Đường nét đứt là ngưỡng cắt $\tau$ của @thm:kkln-friedgut với $\varepsilon = \frac{1}{4}$, nằm rất xa bên dưới cả $17$ độ ảnh hưởng. Một ngưỡng cắt tại $0.1$ sẽ giữ lại $x_1$ và $x_2$, và hàm tốt nhất của chúng là $0.2435$-gần $f$.
:::

Định lý nói về trường hợp xấu nhất, và @sec:kkln-sharp chỉ ra rằng trong trường hợp xấu nhất, số bit tăng theo hàm mũ của $\mathbf{I}[f]$. Công dụng của nó là định tính: một họ hàm có tổng độ ảnh hưởng bị chặn thì gần một họ junta có kích thước bị chặn, dù $n$ là bao nhiêu. Chương 8 phát biểu các tiêu chuẩn cùng loại cho ngưỡng của các tính chất của đồ thị.

::: check chk:kkln-friedgut

1. Trong @lem:kkln-outside-weight, tại sao một tập $S$ có hai tọa độ bên ngoài $J$ không gây ra vấn đề gì?
2. Tìm $k$, $\tau$ và cận của $|J|$ với $I = 1$ và $\varepsilon = \frac{1}{2}$.
3. Tại sao cần thừa số $\frac{1}{2}$ của @eq:kkln-best-junta để đạt khoảng cách $\varepsilon$ chứ không phải $2 \varepsilon$?
:::
