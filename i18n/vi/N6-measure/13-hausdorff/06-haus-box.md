---
title: "Số chiều đếm hộp"
source: content/N6-measure/13-hausdorff/06-haus-box.md
source_hash: "bb3af129"
translator: agent
reviewed_by: ""
---

Số chiều Hausdorff lấy cận dưới đúng trên mọi phủ, nên máy tính không thể tìm nó từ dữ liệu. Một cách đếm đơn giản hơn dùng một lưới. Với $\delta > 0$, các khối lập phương lưới có cạnh $\delta$ trong $\mathbb{R}^n$ là các tập $[k_1 \delta, (k_1 + 1)\delta) \times \dots \times [k_n \delta, (k_n + 1)\delta)$ với $k_1, \dots, k_n \in \mathbb{Z}$.

::: definition def:haus-box-dimension (Số chiều đếm hộp)
Cho $E \subseteq \mathbb{R}^n$ khác rỗng và bị chặn, và cho $N_\delta(E)$ là số khối lập phương lưới có cạnh $\delta$ cắt $E$. **Các số chiều đếm hộp dưới và trên** của $E$ là
$$ \underline{\dim}_B E = \liminf_{\delta \to 0} \frac{\log N_\delta(E)}{\log(1/\delta)} , \qquad \overline{\dim}_B E = \limsup_{\delta \to 0} \frac{\log N_\delta(E)}{\log(1/\delta)} . $$
Nếu chúng bằng nhau, giá trị chung của chúng là số chiều đếm hộp $\dim_B E$.
:::

Vậy $N_\delta(E)$ tăng xấp xỉ như $\delta^{-\dim_B E}$. Chỉ cần lấy $\delta = \rho^k$ với một $\rho \in (0, 1)$. Thật vậy, nếu $\delta' \le \delta$, một khối lập phương có cạnh $\delta'$ cắt nhiều nhất $2^n$ khối lập phương có cạnh $\delta$, nên $N_\delta(E) \le 2^n N_{\delta'}(E)$. Với $\rho^{k+1} \le \delta < \rho^k$ điều này cho $2^{-n} N_{\rho^k}(E) \le N_\delta(E) \le 2^n N_{\rho^{k+1}}(E)$. Vì $\log(1/\delta)/\log(\rho^{-k}) \to 1$, các thừa số $2^{\pm n}$ không làm đổi các giới hạn.

::: theorem thm:haus-box-compare (Số chiều Hausdorff và số chiều đếm hộp)
Với mọi $E \subseteq \mathbb{R}^n$ khác rỗng và bị chặn,
$$ \dim_H E \le \underline{\dim}_B E \le \overline{\dim}_B E \le n . $$
:::

::: proof
$N_\delta(E)$ khối lập phương phủ $E$, và mỗi khối có đường kính $\sqrt n \, \delta$. Vậy $\mathcal{H}^s_{\sqrt n \delta}(E) \le N_\delta(E) (\sqrt n \, \delta)^s$. Cho $s > t > \underline{\dim}_B E$. Có các $\delta_k \to 0$ với $N_{\delta_k}(E) \le \delta_k^{-t}$, và khi đó $\mathcal{H}^s_{\sqrt n \delta_k}(E) \le n^{s/2} \delta_k^{s - t} \to 0$. Vậy $\mathcal{H}^s(E) = 0$ và $\dim_H E \le s$. Với bất đẳng thức cuối, nếu $E$ nằm trong một khối lập phương có cạnh $R$, thì $N_\delta(E) \le (R/\delta + 2)^n$.
:::

Bất đẳng thức đầu tiên có thể là ngặt. Mỗi khoảng lưới cắt $[0, 1]$ chứa một số hữu tỉ của $[0, 1]$, nên $N_\delta(\mathbb{Q} \cap [0, 1]) = N_\delta([0, 1]) \ge 1/\delta$. Tập $\mathbb{Q} \cap [0, 1]$ có số chiều đếm hộp $1$, nhưng có số chiều Hausdorff $0$, vì nó đếm được. Vậy số chiều đếm hộp không ổn định đếm được: $\mathbb{Q} \cap [0, 1]$ là hợp đếm được của các điểm, mỗi điểm có số chiều đếm hộp $0$.

Với các tập tự đồng dạng, hai số chiều bằng nhau. Cho $F$ là tập hút của $q$ phép đồng dạng có tỉ số $r$. Chứng minh của @thm:haus-self-similar phủ $F$ bằng $q^k$ tập có đường kính $\delta = r^k \operatorname{diam} F$, và một tập có đường kính không quá $\delta$ cắt nhiều nhất $2^n$ khối lập phương lưới có cạnh $\delta$. Vậy $N_\delta(F) \le 2^n q^k$, và $\overline{\dim}_B F \le \log q/\log(1/r) = s$. Với điều kiện tập mở, @thm:haus-self-similar và @thm:haus-box-compare cho $\dim_H F = \dim_B F = s$. Điều này cũng đúng với các tỉ số không bằng nhau [@falconer2014, Chapter 9].

## Đếm hộp từ các điểm

Trò chơi hỗn loạn của N3 (@alg:cmap-chaos-game) cho nhiều điểm của một tập hút. Ta đếm các ô vuông lưới chứa một điểm, với nhiều giá trị $\delta$, và khớp một đường thẳng cho $\log N_\delta$ theo $\log(1/\delta)$.

::: algorithm alg:haus-box-count (Số chiều đếm hộp từ các điểm)
1. cho các điểm $(x_1, y_1), \dots, (x_N, y_N)$ của trò chơi hỗn loạn, một cơ số $\beta > 1$ và một danh sách các mức $k$
2. với mỗi mức $k$
3. | đặt $\delta = \beta^{-k}$ và cho $N_\delta$ là số các cặp khác nhau $(\lfloor x_i/\delta \rfloor, \lfloor y_i/\delta \rfloor)$
4. trả về hệ số góc của đường thẳng bình phương tối thiểu qua các điểm $(\log(1/\delta), \log N_\delta)$
:::

```go file=examples/N6/hausdorff/hausdorff.go region=count
seen := make(map[[2]int64]bool)
for _, p := range pts {
    i := int64(math.Floor(p.X / delta))
    j := int64(math.Floor(p.Y / delta))
    seen[[2]int64{i, j}] = true
}
return len(seen)
```

Một tập gồm $P$ điểm có $N_\delta \le P$, nên các mức phải dừng khi mỗi hộp của tập hút vẫn còn chứa nhiều điểm. Các bài kiểm thử Go dùng từ $2 \times 10^5$ tới $10^6$ điểm. Chúng tìm được các hệ số góc $0.6309$ cho tập Cantor ($\delta = 3^{-k}$, $k = 2, \dots, 7$) và $1.6091$ cho tam giác Sierpiński ($\delta = 2^{-k}$, $k = 3, \dots, 8$). Hệ số góc là $1.2956$ cho đường cong Koch và $1.8928$ cho thảm Sierpiński của @exr:haus-carpet. Mỗi hệ số góc cách số chiều đồng dạng không quá $0.05$. @fig:haus-box-loglog cho thấy các đường khớp như vậy.

::: figure fig:haus-box-loglog {fig=n6-haus-box-loglog width=0.8}
$\log N_\delta$ theo $\log(1/\delta)$ với $2 \times 10^5$ điểm của trò chơi hỗn loạn, với $\delta = 3^{-k}$ cho tập Cantor và đường cong Koch và $\delta = 2^{-k}$ cho tam giác Sierpiński. Lần chạy này dùng một bộ sinh ngẫu nhiên khác với các bài kiểm thử Go. Các đường khớp bỏ qua các mức đầu tiên và dùng $k \ge 2$ cho tập Cantor và đường cong Koch và $k \ge 3$ cho tam giác Sierpiński. Các hệ số góc khớp được là $0.63$, $1.29$ và $1.60$, so với các số chiều $0.6309$, $1.2619$ và $1.5850$.
:::

@fig:haus-dimensions tập hợp các số chiều của chương.

::: figure fig:haus-dimensions {fig=n6-haus-dimensions width=0.8}
Các số chiều Hausdorff của các tập của chương (các cột, hoặc một chấm đặc tại $0$ cho ba tập đếm được). Các vòng tròn đánh dấu số chiều đếm hộp ở chỗ nó khác: $\{1/n : n \ge 1\}$ có số chiều đếm hộp $\frac12$ (@exr:haus-one-over-n) và $\mathbb{Q} \cap [0, 1]$ có số chiều đếm hộp $1$.
:::

::: check chk:haus-box
1. Tìm $N_{1/4}$ của đoạn thẳng $[0, 1] \times \{0\}$ trong $\mathbb{R}^2$.
2. Số chiều đếm hộp của một tập hữu hạn là bao nhiêu?
3. Vì sao không thể dùng trò chơi hỗn loạn với $\delta$ nhỏ?
:::
