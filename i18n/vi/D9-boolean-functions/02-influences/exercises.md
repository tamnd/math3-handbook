---
title: "Bài tập"
source: content/D9-boolean-functions/02-influences/exercises.md
source_hash: "4cad5ff5"
translator: agent
reviewed_by: ""
---

::: exercise exr:infl-or {level=1}
Hàm $\mathrm{OR}_n$ chỉ bằng $1$ tại điểm $(1, \dots, 1)$. Tìm $\operatorname{Inf}_i[\mathrm{OR}_n]$ và $\mathbf{I}[\mathrm{OR}_n]$. Chỉ ra rằng @thm:infl-edge-isoperimetry đạt dấu bằng với $-\mathrm{OR}_n$, hàm có cùng các độ ảnh hưởng, và so sánh $\mathbf{I}[\mathrm{OR}_n]$ với $\operatorname{Var}(\mathrm{OR}_n)$.
:::

::: exercise exr:infl-parity {level=1}
Cho $|S| = k$. Tìm mọi độ ảnh hưởng của hàm chẵn lẻ $\chi_S$ và tổng độ ảnh hưởng của nó, trước hết bằng các tọa độ then chốt, sau đó bằng @prop:infl-fourier.
:::

::: exercise exr:infl-zero {level=1}
Cho $f \colon \{-1, 1\}^n \to \mathbb{R}$ có $\operatorname{Inf}_i[f] = 0$. Chỉ ra rằng $f$ không phụ thuộc vào $x_i$, tức là $f(x^{i \to 1}) = f(x^{i \to -1})$ với mọi $x$.
:::

::: exercise exr:infl-majority-seven {level=1}
Tìm độ ảnh hưởng của một người bỏ phiếu trong $\mathrm{Maj}_7$ bằng cách đếm các bộ phiếu. Sau đó tìm $\mathbf{I}[\mathrm{Maj}_7]$, và so sánh nó với các cận $\sqrt{7/2}$ và $\sqrt{7}$ và với $\sqrt{14 / \pi}$.
:::

::: exercise exr:infl-subcube {level=1}
Cho $A$ là một hình lập phương con của $\{-1, 1\}^n$ có đối chiều $k$: $k$ tọa độ được cố định, và $n - k$ tọa độ tự do. Đếm các cạnh bên trong $A$ và các cạnh biên, và kiểm tra @eq:infl-degree-count. Với hàm $f$ bằng $-1$ trên $A$ và bằng $1$ ở ngoài $A$, tìm mỗi $\operatorname{Inf}_i[f]$ và $\mathbf{I}[f]$.
:::

::: exercise exr:infl-random {level=2}
Chọn ngẫu nhiên và độc lập mỗi giá trị trong $2^n$ giá trị của $f$, bằng $1$ hoặc $-1$ với xác suất $\frac{1}{2}$. Tìm trung bình của $\mathbf{I}[f]$ theo hai cách: bằng các tọa độ then chốt, và bằng trung bình của $\hat{f}(S)^2$ cùng @prop:infl-fourier.
:::

::: exercise exr:infl-level-one {level=2}
Chỉ ra rằng mọi hàm Boole $f$ có $\sum_{i=1}^n \hat{f}(\{i\})^2 \le 1$. Điều này nói gì về các độ ảnh hưởng của một hàm Boole tăng? Với $t > 0$, có bao nhiêu tọa độ của hàm đó có thể có độ ảnh hưởng ít nhất là $t$? Từ đó suy ra cận nào cho $\mathbf{I}[f]$, và cận đó so với @thm:infl-majority thì thế nào?
:::

::: exercise exr:infl-balanced-search {level=2 compute=true}
Một hàm Boole $f$ là *cân bằng* nếu $\mathbb{E}[f] = 0$.

1. Viết một chương trình duyệt mọi hàm Boole cân bằng trên $4$ bit, rồi trên $5$ bit, và tìm giá trị nhỏ nhất của $\operatorname{MaxInf}[f]$. Có bao nhiêu hàm đạt giá trị đó? So sánh với cận $\frac{1}{n}$ của @thm:infl-poincare.
2. Một hàm là *đối xứng* nếu nó chỉ phụ thuộc vào số tọa độ bằng $-1$. Duyệt các hàm đối xứng cân bằng trên $4$ bit và trên $5$ bit. Hàm nào tốt nhất?
:::

::: exercise exr:infl-poincare-equality {level=2}
Kiểm tra trường hợp dấu bằng của @thm:infl-poincare với $f = x_1$ và với $f = (x_1 + x_2) / \sqrt{2}$. Tìm mọi hàm Boole có $\operatorname{Var}(f) = \mathbf{I}[f]$.
:::

::: exercise exr:infl-symmetric-threshold {level=2}
Một hàm $f$ trên $\{-1, 1\}^n$ là *đối xứng* nếu $f(x_{\sigma(1)}, \dots, x_{\sigma(n)}) = f(x)$ với mỗi hoán vị $\sigma$ của $[n]$.

1. Chỉ ra rằng một hàm đối xứng $f$ có các độ ảnh hưởng bằng nhau.
2. Chỉ ra rằng một hàm Boole tăng và đối xứng là một hàm ngưỡng $T_t$: $T_t(x) = -1$ khi và chỉ khi có ít nhất $t$ tọa độ bằng $-1$, với một $t \in \{0, 1, \dots, n + 1\}$.
3. Chỉ ra rằng $\operatorname{Inf}_i[T_t] = \binom{n-1}{t-1} / 2^{n-1}$, và tìm $t$ cho độ ảnh hưởng lớn nhất.
:::

::: exercise exr:infl-recursive-majority {level=2}
Cho $R_0(x_1) = x_1$, và cho $R_h$ trên $3^h$ bit là $\mathrm{Maj}_3$ của ba bản sao của $R_{h-1}$ trên các khối bit rời nhau. Vậy $R_2$ là quy tắc ủy ban trong @sec:infl-opening. Chỉ ra rằng mỗi tọa độ của $R_h$ có độ ảnh hưởng $2^{-h}$, và viết $\mathbf{I}[R_h]$ thành một lũy thừa của $n = 3^h$.
:::

::: exercise exr:infl-entropy {level=3}
Bài tập này chứng minh bất đẳng thức $2 e(A) \le |A| \log_2 |A|$ của @thm:infl-edge-isoperimetry bằng entropy. Cho $A \subseteq \{-1, 1\}^n$ khác rỗng, và cho $X = (X_1, \dots, X_n)$ có phân phối đều trên $A$, nên $H(X) = \log_2 |A|$. Viết $X_{-i}$ cho danh sách các tọa độ khác $X_i$. Ở đây $H$ là entropy theo cơ số $2$. Bạn có thể dùng hai kết quả của lý thuyết thông tin. Quy tắc dây chuyền nói rằng $H(X) = \sum_i H(X_i \mid X_1, \dots, X_{i-1})$. Thêm điều kiện không bao giờ làm tăng một entropy có điều kiện.

1. Chỉ ra rằng $\sum_{i=1}^n H(X_i \mid X_{-i}) \le H(X)$.
2. Chỉ ra rằng $H(X_i \mid X_{-i})$ là xác suất để $X^{\oplus i} \in A$.
3. Kết luận rằng $2 e(A) \le |A| \log_2 |A|$.
:::

::: exercise exr:infl-transitive {level=3}
Một hoán vị $\sigma$ của $[n]$ là một *phép đối xứng* của $f$ nếu $f(x^{\sigma}) = f(x)$ với mọi $x$, trong đó $(x^{\sigma})_j = x_{\sigma(j)}$. Các phép đối xứng tạo thành một nhóm. Nhóm này là *bắc cầu* nếu với mọi $i, j$ có một phép đối xứng đưa $i$ đến $j$.

1. Chỉ ra rằng $\operatorname{Inf}_{\sigma(i)}[f] = \operatorname{Inf}_i[f]$ với mỗi phép đối xứng $\sigma$ và mỗi $i$.
2. Kết luận rằng một hàm Boole $f$ có nhóm các phép đối xứng bắc cầu thì có $\operatorname{Inf}_i[f] = \mathbf{I}[f] / n \ge \operatorname{Var}(f) / n$ với mọi $i$.
3. Chỉ ra rằng các phép đối xứng của $\mathrm{Tribes}_{w, s}$ tạo thành một nhóm bắc cầu.
:::

::: exercise exr:infl-mean-zero {level=3}
1. Chỉ ra rằng một hàm Boole có bậc không quá $1$ là một hằng số, một hàm độc tài $x_i$ hoặc phủ định $-x_i$ của nó.
2. Cho $f$ là hàm Boole với $\mathbb{E}[f] = 0$. Chỉ ra rằng $\mathbf{I}[f] \ge 1$, và dấu bằng chỉ xảy ra với $f = \pm x_i$.
:::

::: exercise exr:infl-subcube-equality {level=4}
Bạn chỉ ra rằng trong mọi tập gồm $2^k$ điểm của $\{-1, 1\}^n$, các tập có ít cạnh biên nhất chính là các hình lập phương con.

1. Theo @thm:infl-edge-isoperimetry, một tập có $a = 2^k$ điểm có $|\partial A| \ge 2^k (n - k)$, và các hình lập phương con đạt cận này. Cho $A$ đạt cận này. Đi lại chứng minh bằng quy nạp theo $n$. Chỉ ra rằng dấu bằng buộc ba điều sau xảy ra: dấu bằng với $A_1$, và với $A_{-1}$ khi tập này khác rỗng; mỗi điểm của $A_{-1}$ có bản sao trong $A_1$; và $g(t) = 0$ với $t = a_{-1} / a_1$.
2. Chỉ ra rằng $g(t) > 0$ với $0 < t < 1$. Vậy $a_{-1} = 0$ hoặc $a_{-1} = a_1$.
3. Trong mỗi trường hợp trong hai trường hợp đó, chỉ ra rằng $A$ là một hình lập phương con.
:::

::: exercise exr:infl-lean-majority {level=2 lean=true}
Trong Lean, viết hàm đa số của ba bit với `true` cho $-1$. Chỉ ra rằng bit thứ nhất là tọa độ then chốt tại đúng $4$ trong $8$ đầu vào, nên độ ảnh hưởng của nó là $\frac{1}{2}$.

```lean
def maj3 (a b c : Bool) : Bool := (a && b) || (a && c) || (b && c)

example : (Finset.univ.filter
    (fun p : Bool × Bool × Bool => maj3 p.1 p.2.1 p.2.2 ≠ maj3 (!p.1) p.2.1 p.2.2)).card = 4 := by
  sorry
```
:::

## Cùng trao đổi

- Đa số của $9$ phiếu và quy tắc ba ủy ban đều công bằng. Giải thích cho một người bạn vì sao một trong hai quy tắc cho mỗi người bỏ phiếu nhiều quyền lực hơn, bằng các số $70/256$ và $1/4$.
- Hàm bộ lạc cho mỗi người bỏ phiếu quyền lực xấp xỉ $\ln n / n$. Một quy tắc với các quyền lực nhỏ như vậy có tốt cho một cuộc bầu cử không? Trong thực tế, điều gì có thể trục trặc?
- *Dạy lại cho người khác.* Giải thích phép quy nạp của @thm:infl-edge-isoperimetry trên bảng đen với ba điểm trong @ex:infl-three-eighths. Cắt theo một tọa độ, đếm ba loại cạnh bên trong, và tính $t$.
- Dự án: tính $\operatorname{MaxInf}[\mathrm{Tribes}_{w, s}] \cdot n / \ln n$ với các độ dài $n$ nằm giữa $n_w$ và $n_{w+1}$, dùng các tọa độ giả như trong @sec:infl-tribes. Sau đó thử dựng, bằng cách tìm kiếm với các thay đổi ngẫu nhiên, những hàm cân bằng trên $8$ bit có độ ảnh hưởng lớn nhất nhỏ hơn so với hàm bộ lạc.
