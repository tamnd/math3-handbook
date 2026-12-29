---
title: "Bài tập"
source: content/D9-boolean-functions/05-testing-and-learning/exercises.md
source_hash: "9d873358"
translator: agent
reviewed_by: ""
---

::: exercise exr:tlrn-and-two {level=1}
Cho $\mathrm{AND}_2$ là hàm chỉ bằng $-1$ tại $(-1, -1)$. Tìm bốn hệ số của nó và xác suất để phép thử BLR chấp nhận nó. Kiểm tra kết quả bằng cách đếm các cặp được chấp nhận trong $16$ cặp $(x, y)$. Những hàm chẵn lẻ nào gần $\mathrm{AND}_2$ nhất?
:::

::: exercise exr:tlrn-two-parities {level=1}
Cho $S \ne T$. Chỉ ra rằng $\operatorname{dist}(\chi_S, \chi_T) = \frac{1}{2}$. Suy ra rằng một hàm $f$ là $\delta$-gần nhiều nhất một hàm chẵn lẻ khi $\delta < \frac{1}{4}$.
:::

::: exercise exr:tlrn-acceptance-one {level=1}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ qua phép thử BLR với xác suất $1$. Chỉ ra rằng $f$ là một hàm chẵn lẻ theo hai cách: bằng @prop:wcub-homomorphisms, và bằng @lem:tlrn-blr-acceptance.
:::

::: exercise exr:tlrn-dictator-concentration {level=1}
Cho $0 \le \varepsilon < 1$ và $1 \le k \le n$.

1. Hàm độc tài $x_i$ là $\varepsilon$-tập trung đến những bậc nào?
2. Hàm $\chi_S$ với $\lvert S \rvert = k$ là $\varepsilon$-tập trung đến những bậc nào?
3. So sánh với bậc mà @prop:tlrn-influence cho ta đối với $\chi_S$.
:::

::: exercise exr:tlrn-and-norm {level=1}
Cho $n \ge 1$ và cho $\mathrm{AND}_n$ là hàm chỉ bằng $-1$ tại $(-1, \dots, -1)$. Chỉ ra rằng $\lVert \widehat{\mathrm{AND}_n} \rVert_1 = 3 - 2^{2-n}$. So sánh với cận của @prop:tlrn-one-norm cho một cây quyết định của $\mathrm{AND}_n$.
:::

::: exercise exr:tlrn-always-rejected {level=2}
Tìm mọi hàm $f \colon \{-1, 1\}^n \to \{-1, 1\}$ mà phép thử BLR bác bỏ với xác suất $1$.
:::

::: exercise exr:tlrn-random {level=2}
Chọn $f$ theo phân phối đều trong tất cả các hàm $\{-1, 1\}^n \to \{-1, 1\}$, khi đó $2^n$ giá trị là các dấu ngẫu nhiên cân đối độc lập. Cho $A$ là xác suất để phép thử BLR chấp nhận $f$, và đặt $T = 2A - 1 = \mathbb{E}_{x, y}[f(x) f(y) f(xy)]$.

1. Chỉ ra rằng $\mathbb{E}[A] = \frac{1}{2}$. Gợi ý: ba điểm $x$, $y$ và $xy$ là phân biệt, trừ khi $x = \mathbf{1}$, $y = \mathbf{1}$ hoặc $x = y$, trong đó $\mathbf{1} = (1, \dots, 1)$.
2. Chỉ ra rằng $\mathbb{E}[T^2] = 16^{-n} c_n$, trong đó $c_n$ là số các bộ $4$ phần tử $(x, y, x', y')$ sao cho mỗi điểm xuất hiện một số chẵn lần trong $x, y, xy, x', y', x'y'$.
3. Chỉ ra rằng $c_n = (3 \cdot 2^n - 2)^2 + 6 (2^n - 1)(2^n - 2)$. Vậy $\operatorname{Var}(A) \le \frac{15}{4} \cdot 4^{-n}$.
4. Chặn $\Pr[\lvert A - \frac{1}{2} \rvert \ge 0.01]$ với $n = 20$.
:::

::: exercise exr:tlrn-repeat {level=2}
Cho $0 < \varepsilon < 1$ và $k = \lceil \ln 3 / \varepsilon \rceil$. Chạy phép thử BLR $k$ lần, mỗi lần với $x$ và $y$ mới, và chấp nhận khi cả $k$ lần chạy đều chấp nhận. Chỉ ra rằng đây là một bộ thử cho các hàm chẵn lẻ với khoảng cách $\varepsilon$, theo nghĩa của @sec:tlrn-blr.
:::

::: exercise exr:tlrn-bent {level=2}
Cho $k \ge 1$.

1. Chỉ ra rằng $\mathrm{IP}_{2k}$ với $\theta = 2^{-k}$ đạt cận $1/\theta^2$ của @prop:tlrn-large-coefficients.
2. Cho $f$ là hàm Boole, và giả sử có đúng $1/\theta^2$ tập có $\lvert \hat{f}(S) \rvert \ge \theta$. Chỉ ra rằng các hệ số này bằng $\pm \theta$ và mọi hệ số khác bằng $0$.
3. Tìm mọi hàm Boole $f$ trên $2$ bit có bốn hệ số với giá trị tuyệt đối ít nhất là $\frac{1}{2}$.
:::

::: exercise exr:tlrn-sign {level=2}
Cho $f$ là hàm Boole và $h$ là hàm thực, cả hai trên $\{-1, 1\}^n$. Chứng minh của @thm:tlrn-low-degree chỉ ra rằng $\Pr[f \ne \operatorname{sgn} h] \le \mathbb{E}[(f - h)^2]$.

1. Hãy nêu $f$ và $h$ với $0 < \Pr[f \ne \operatorname{sgn} h] = \mathbb{E}[(f - h)^2] < 1$.
2. Cho $h$ có giá trị trong $[-1, 1]$. Tại mỗi $x$, cho $H(x)$ là một dấu ngẫu nhiên có trung bình $h(x)$, độc lập với các điểm khác. Chỉ ra rằng $\Pr[f \ne H] = \frac{1}{2} \mathbb{E}\lvert f - h \rvert \le \frac{1}{2} \sqrt{\mathbb{E}[(f - h)^2]}$.
3. Với những giá trị nào của $\mathbb{E}[(f - h)^2]$ thì cận thứ hai tốt hơn cận thứ nhất?
:::

::: exercise exr:tlrn-dnf-size {level=2}
Cho $f$ có một DNF có kích thước $s$, và cho $0 < \varepsilon \le 1$.

1. Bỏ mọi số hạng có nhiều hơn $\log_2(s/\varepsilon)$ literal. Chỉ ra rằng công thức mới tính một hàm $g$ có $\operatorname{dist}(f, g) \le \varepsilon$.
2. Chỉ ra rằng $W^{>d}[f] \le 2 W^{>d}[g] + 8 \operatorname{dist}(f, g)$ với mỗi $d$.
3. Suy ra rằng $f$ là $10\varepsilon$-tập trung đến bậc $2 \log_2(s/\varepsilon)/\varepsilon$.
:::

::: exercise exr:tlrn-majority-five {level=2 compute=true}
Cho $f(x) = \mathrm{Maj}_5(x_1, \dots, x_5)$ trên $15$ bit.

1. Tìm $W^1[f]$ và $W^{>1}[f]$. Chỉ ra rằng dấu của phần bậc 1 của $f$ là $f$.
2. Dùng `Examples` và `LowDegree` của examples/D9/learn với $d = 1$, $2000$ ví dụ và hạt giống $(15, 2000)$. Ghi lại các ước lượng và sai số của $\operatorname{sgn} g$.
3. @thm:tlrn-low-degree chỉ bảo đảm một khoảng cách nhỏ hơn $2 W^{>1}[f]$. Giải thích sai số bạn tìm được bằng biên $\lvert \sum_{i \le 5} x_i \rvert \ge 1$.
:::

::: exercise exr:tlrn-halfspaces {level=2}
Cho $h_1, \dots, h_k$ là các hàm ngưỡng tuyến tính trên $n$ bit, cho $G \colon \{-1, 1\}^k \to \{-1, 1\}$, và đặt $f(x) = G(h_1(x), \dots, h_k(x))$.

1. Chỉ ra rằng $\operatorname{NS}_\delta[f] \le \sum_j \operatorname{NS}_\delta[h_j]$.
2. Cho $0 < \varepsilon \le 1$. Chỉ ra rằng $f$ là $\varepsilon$-tập trung đến bậc $27k^2/(2\varepsilon^2)$.
3. Hãy nêu bậc này cho giao của hai nửa không gian và $\varepsilon = 0.1$.
:::

::: exercise exr:tlrn-pairwise {level=3}
Cho $f$ có khoảng cách $\eta$ tới $\chi_S$.

1. Cho $E$ là tập mà trên đó $f \ne \chi_S$. Chỉ ra rằng phép thử BLR bác bỏ khi và chỉ khi số điểm nằm trong $E$ trong ba điểm $x$, $y$ và $xy$ là số lẻ.
2. Chỉ ra rằng hai điểm bất kỳ trong ba điểm là độc lập và có phân phối đều.
3. Chỉ ra rằng $\Pr[\text{bác bỏ}] \ge 3\eta - 6\eta^2$. Gợi ý: với các số $a, b, c \in \{0, 1\}$, kiểm tra rằng $[a + b + c \text{ lẻ}] \ge a + b + c - 2(ab + bc + ca)$.
4. Với những $\eta$ nào thì cận này tốt hơn @thm:tlrn-blr?
:::

::: exercise exr:tlrn-constant {level=3}
Cho $k \ge 3$.

1. Chỉ ra rằng $\operatorname{NS}_\delta[\chi_{[k]}] = \frac{1}{2}(1 - (1 - 2\delta)^k)$.
2. Cho $C$ là một hằng số sao cho $W^{\ge 1/\delta}[f] \le C \operatorname{NS}_\delta[f]$ với mọi $n$, mọi hàm Boole $f$ và mọi $0 < \delta \le \frac{1}{2}$. Chỉ ra rằng $C \ge \frac{2}{1 - e^{-2}}$.
3. Chỉ ra điều tương tự cho dạng $W^{> 1/\delta}[f] \le C \operatorname{NS}_\delta[f]$ của @prop:tlrn-noise. Gợi ý: lấy $\delta = 2/(2k - 1)$.
:::

::: exercise exr:tlrn-one-way {level=3}
Một ánh xạ $g$ trên các xâu $n$ bit là *một chiều* nếu có một chương trình nhanh tính được nó, nhưng không chương trình nhanh nào tìm được một nghịch ảnh của $g(x)$ với một phần đáng kể các $x$. Viết $S(x) = \{i : x_i = -1\}$. Cho $P$ là một chương trình không dùng lựa chọn ngẫu nhiên; nó nhận $g(x)$ và một $r \in \{-1, 1\}^n$ có phân phối đều, đưa ra một dấu, và thỏa

$$ \Pr_{x, r}[P(g(x), r) = \chi_{S(x)}(r)] \ge \frac{1}{2} + \gamma , \qquad 0 < \gamma \le \frac{1}{2} . $$

1. Gọi $x$ là tốt nếu $\Pr_r[P(g(x), r) = \chi_{S(x)}(r)] \ge \frac{1}{2} + \frac{\gamma}{2}$. Chỉ ra rằng $\Pr_x[x \text{ tốt}] \ge \gamma$.
2. Với $x$ tốt, đặt $F(r) = P(g(x), r)$. Chỉ ra rằng $\hat{F}(S(x)) \ge \gamma$.
3. Khi biết $g(x)$ nhưng không biết $x$, hãy mô tả một thuật toán tìm một nghịch ảnh của $g(x)$ với xác suất ít nhất là $\gamma(1 - \eta)$. Đếm số lần nó gọi $P$ và gọi $g$.
4. Giải thích bằng lời vì sao bit $\chi_{S(x)}(r)$ khó đoán từ $(g(x), r)$ khi $g$ là ánh xạ một chiều.
:::

::: exercise exr:tlrn-amano {level=4 source=odonnell2014}
Bạn chứng minh rằng $\mathbf{I}[f] \le w$ với mọi $f$ có một DNF độ rộng $w$. Một *mệnh đề tuyển* là một OR của các literal trên các tọa độ phân biệt, và một *công thức CNF* có độ rộng $w$ là một AND của các mệnh đề tuyển, mỗi mệnh đề tuyển có nhiều nhất là $w$ literal. Phủ định của một DNF độ rộng $w$ là một công thức CNF độ rộng $w$, và $\mathbf{I}[-f] = \mathbf{I}[f]$. Vậy cho $C$ là một công thức CNF độ rộng $w$, cho $A$ là tập các điểm mà tại đó $C$ “đúng”, và cho $\operatorname{piv}(y)$ là số các $j$ có $y^{\oplus j} \notin A$.

Thuật toán $R(\pi, r)$ nhận một thứ tự $\pi$ của $[n]$ và một điểm $r$. Nó gán các tọa độ $z_i$ theo thứ tự $\pi$. Ở bước $i$, nếu trong các mệnh đề tuyển chưa “đúng” có cả hai mệnh đề tuyển một literal $x_i$ và $\neg x_i$, thì nó dừng. Nếu trong đó chỉ có $x_i$, hoặc chỉ có $\neg x_i$, thì $z_i$ *bị ép* nhận giá trị làm cho literal đó “đúng”. Trong trường hợp còn lại, $z_i = r_i$. Sau đó nó bỏ các mệnh đề tuyển vừa trở thành “đúng” và các literal vừa trở thành “sai”. Đặt $F_j(\pi, r) = 1$ nếu $j$ bị ép, và bằng $0$ trong trường hợp còn lại.

1. Chỉ ra rằng nếu $R(\pi, r)$ không dừng, thì kết quả $z$ của nó nằm trong $A$.
2. Cho $y \in A$ và $p(y) = \Pr_{\pi, r}[R(\pi, r) = y]$, với $\pi$ và $r$ có phân phối đều. Chỉ ra rằng $p(y) = \mathbb{E}_\pi\big[\prod_j 2^{F_j(\pi, y) - 1}\big]$.
3. Suy ra rằng $2^n p(y) \ge 2 \sum_j \mathbb{E}_\pi[F_j(\pi, y)]$.
4. Cho $y \in A$ và $y^{\oplus j} \notin A$. Chỉ ra rằng $\mathbb{E}_\pi[F_j(\pi, y)] \ge 1/w$.
5. Suy ra rằng $\mathbf{I}[f] \le w$, và hãy nêu một hàm mà với nó đẳng thức xảy ra.
:::

::: exercise exr:tlrn-lean-two-bits {level=2 lean=true}
Trong Lean, viết một điểm của $\{-1, 1\}^2$ dưới dạng một cặp giá trị Boole, với `true` cho $-1$. Chứng minh @lem:tlrn-blr-acceptance trên hai bit ở dạng số nguyên $8A = 64 + \sum_S c_S^3$. Ở đây $A$ là số cặp được chấp nhận và $c_S = \sum_x f(x) \chi_S(x) = 4 \hat{f}(S)$.

```lean
def sgnB (b : Bool) : ℤ := if b then -1 else 1

def tab (a b c d : Bool) : Bool × Bool → Bool
  | (false, false) => a
  | (false, true) => b
  | (true, false) => c
  | (true, true) => d

def mulPt (x y : Bool × Bool) : Bool × Bool := (xor x.1 y.1, xor x.2 y.2)

def coef (f : Bool × Bool → Bool) (S : Bool × Bool) : ℤ :=
  ∑ x : Bool × Bool, sgnB (f x) * sgnB (S.1 && x.1) * sgnB (S.2 && x.2)

def acc (f : Bool × Bool → Bool) : ℕ :=
  (Finset.univ.filter (fun p : (Bool × Bool) × (Bool × Bool) =>
    sgnB (f p.1) * sgnB (f p.2) * sgnB (f (mulPt p.1 p.2)) = 1)).card

example : ∀ a b c d : Bool,
    8 * (acc (tab a b c d) : ℤ) = 64 + ∑ S : Bool × Bool, coef (tab a b c d) S ^ 3 := by
  sorry
```
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao ba giá trị của một bảng có $2^{100}$ ô có thể nói lên điều gì đó về cả bảng. Một bảng sai tại $10^{-6}$ số điểm của nó có thể giấu gì khỏi phép thử?
- Thuật toán bậc thấp dùng các ví dụ ngẫu nhiên, còn phép tìm kiếm của Goldreich và Levin tự chọn các đầu vào của nó. Hãy nêu một tình huống thực tế mà ở đó thuật toán học được phép chọn các đầu vào, và một tình huống mà ở đó nó không được phép chọn.
- Dự án: thay đổi hạt giống và tỉ lệ lỗi của phép thử Go `TestBLRSampled` trong examples/D9/learn. Vẽ xác suất bác bỏ ước lượng từ mẫu theo $\eta$ với $\eta$ từ $0.01$ đến $0.3$, cùng với các đường cong $\eta$ và $3\eta - 6\eta^2$.
