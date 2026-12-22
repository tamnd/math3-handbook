---
title: "Định lý Park-Pham"
source: content/D4-probabilistic-method/12-thresholds/04-kkc-park-pham.md
source_hash: "915b6b8c"
translator: agent
reviewed_by: ""
---

Mục này chứng minh giả thuyết Kahn và Kalai, với các hằng số tường minh. Chứng minh đi theo Park và Pham [@parkpham2024], nhưng dùng các vòng độc lập và phép chia đôi thay cho các tập có kích thước cố định của họ. Nó dựng một tập ngẫu nhiên $W$ qua một vài vòng và chỉ ra rằng $W$ thuộc $\mathcal{F}$ với xác suất ít nhất $1/2$. Nếu không, chứng minh dựng từ $W$ một phủ của $\mathcal{F}$, và một bổ đề đếm cho thấy phủ này trung bình là rẻ. Vì $\mathcal{F}$ không có phủ rẻ nào ở trên $q(\mathcal{F})$, sự thất bại phải hiếm.

::: theorem thm:kkc-park-pham (Định lý Park-Pham) {lean="none: the Park-Pham theorem is a long proof"}
Cho $\mathcal{F}$ là một họ tăng không tầm thường gồm các tập con của một tập hữu hạn, với $q = q(\mathcal{F})$ và $\ell = \ell(\mathcal{F})$. Khi đó
$$ p_c(\mathcal{F}) \le 16 \, q \, \big( \lfloor \log_2 \ell \rfloor + 1 \big) . $$ {#eq:kkc-park-pham}
Nếu $\ell \ge 2$ thì $p_c(\mathcal{F}) \le 32 \, q \log_2 \ell < 46.2 \, q \ln \ell$.
:::

Ta gọi kết quả này là **định lý Park-Pham**. Dạng thứ hai suy ra từ dạng thứ nhất: với $\ell \ge 2$ ta có $\lfloor \log_2 \ell \rfloor \ge 1$, nên $\lfloor \log_2 \ell \rfloor + 1 \le 2 \log_2 \ell$, và $32 / \ln 2 < 46.2$. Hằng số $K = 46.2$ không phải là hằng số tốt nhất. Điều quan trọng là có một hằng số và nó không phụ thuộc vào $\mathcal{F}$. Cùng với @thm:kkc-q-le-pc, định lý kẹp $p_c$ giữa $q$ và $q \log \ell$, sai khác các thừa số hằng.

## Các mảnh

Trong suốt chứng minh, ta cố định một thứ tự trên các tập con của $X$, để cụm từ “phần tử đầu tiên” của một họ có nghĩa.

Cho $\mathcal{H}'$ là một họ các tập con của $X$, cho $S \in \mathcal{H}'$, và cho $W \subseteq X$. Trong các phần tử $S''$ của $\mathcal{H}'$ có $S'' \subseteq W \cup S$, lấy phần tử đầu tiên có $|S'' \setminus W|$ nhỏ nhất. *Mảnh tối tiểu* của $S$ là
$$ T(S, W) = S'' \setminus W . $$ {#eq:kkc-fragment}
Một $S''$ như vậy tồn tại, vì chính $S$ nằm trong $W \cup S$. Vậy $|T(S, W)| \le |S \setminus W|$. @fig:kkc-fragment cho một ví dụ. Mảnh có ba tính chất suy ra ngay từ định nghĩa:

1. ta có $T(S, W) \subseteq S$, vì $S'' \subseteq W \cup S$;
2. ta có $T(S, W) \cap W = \emptyset$;
3. tập $T(S, W) \cup W$ chứa phần tử $S''$ của $\mathcal{H}'$.

::: figure fig:kkc-fragment {fig=d4-kkc-fragment width=1}
Một mảnh tối tiểu. Họ có bốn phần tử. Trong số đó, $S$ và $S''$ nằm trong $W \cup S$, và một phần tử thứ ba cũng vậy, với $3$ điểm ngoài $W$, phần tử này không được vẽ. Phần tử $S$ có $4$ điểm ngoài $W$ còn $S''$ có $2$, nên $S''$ thắng, và mảnh $T(S, W) = S'' \setminus W$ là cặp điểm được vẽ to hơn. Nó nằm trong $S$ và không giao với $W$.
:::

Mảnh là phần của $S$ vẫn còn cần đến sau khi đã có $W$, theo cách rẻ nhất mà họ cho phép. Nếu $W$ là một tập ngẫu nhiên có nhiều điểm thì phần lớn các mảnh đều nhỏ. Bổ đề sau làm rõ điều này.

::: lemma lem:kkc-fragment (Mảnh lớn thì hiếm) {lean="none: rests on the fragment construction of the Park-Pham proof"}
Cho $\mathcal{H}'$ là một họ các tập con của $X$, mỗi tập có nhiều nhất $m$ điểm. Cho $0 < \rho \le 1$, và đặt $W = X_\rho$. Với một số nguyên $t \ge 0$, gọi $M_t$ là số các tập $T(S, W)$ khác nhau có kích thước $t$, theo $S \in \mathcal{H}'$. Khi đó
$$ \mathbb{E}[M_t] \le \binom{m}{t} \Big( \frac{1 - \rho}{\rho} \Big)^t . $$
:::

::: proof
Gọi $A$ là tập các cặp $(W, T)$ sao cho $T = T(S, W)$ với một $S \in \mathcal{H}'$ nào đó và $|T| = t$. Khi đó
$$ \mathbb{E}[M_t] = \sum_{(W, T) \in A} \mathbb{P}(X_\rho = W) . $$
Cho mỗi cặp $(W, T) \in A$ ứng với cặp $(Z, T)$, trong đó $Z = W \cup T$.

Ta khẳng định rằng mọi phần tử $U$ của $\mathcal{H}'$ có $U \subseteq Z$ đều thỏa mãn $U \setminus W = T$. Cho $T = T(S, W)$, với phần tử $S''$ của định nghĩa. Vì $T \subseteq S$, ta được $U \subseteq W \cup T \subseteq W \cup S$, nên $U$ là một trong các phần tử mà định nghĩa đem so sánh. Do đó $|U \setminus W| \ge |S'' \setminus W| = |T|$. Nhưng $U \subseteq W \cup T$ cũng cho $U \setminus W \subseteq T$. Hai tập có cùng kích thước, nên $U \setminus W = T$.

Theo tính chất 3, có một phần tử của $\mathcal{H}'$ nằm trong $Z$. Gọi $S^*(Z)$ là phần tử đầu tiên như vậy. Theo khẳng định trên, $T = S^*(Z) \setminus W$, nên $T \subseteq S^*(Z)$. Vì $T \cap W = \emptyset$, ta lấy lại được $W = Z \setminus T$, và do đó ánh xạ là đơn ánh. Ảnh của nó nằm trong tập các cặp $(Z, T)$ sao cho $S^*(Z)$ tồn tại, $T \subseteq S^*(Z)$ và $|T| = t$. Với mỗi $Z$ có nhiều nhất $\binom{m}{t}$ tập $T$ như vậy, vì $|S^*(Z)| \le m$.

Cuối cùng, $|W| = |Z| - t$, nên
$$ \mathbb{P}(X_\rho = W) = \rho^{|Z| - t} (1 - \rho)^{N - |Z| + t} = \mathbb{P}(X_\rho = Z) \Big( \frac{1 - \rho}{\rho} \Big)^t . $$
Lấy tổng trên ảnh của ánh xạ,
$$ \mathbb{E}[M_t] \le \sum_{Z \subseteq X} \binom{m}{t} \Big( \frac{1 - \rho}{\rho} \Big)^t \mathbb{P}(X_\rho = Z) = \binom{m}{t} \Big( \frac{1 - \rho}{\rho} \Big)^t . $$
:::

Bổ đề đếm các mảnh, chứ không đếm các tập của họ. Cận không phụ thuộc vào $|\mathcal{H}'|$, và đó là lý do kích thước của $\mathcal{F}$ không đi vào định lý.

Một chương trình tìm mảnh bằng một lượt quét qua họ. Nó lưu mỗi tập thành một từ bit, để phép thử $U \subseteq W \cup S$ là `u &^ (w | s) == 0`.

::: algorithm alg:kkc-fragment (Mảnh tối tiểu)
1. đặt $best$ là rỗng (chưa có giá trị)
2. với mỗi phần tử $u$ của $\mathcal{H}'$, theo thứ tự đã cố định: nếu $u \subseteq W \cup S$ và hoặc $best$ chưa có giá trị, hoặc $|u \setminus W| < |best|$, thì đặt $best = u \setminus W$
3. trả về $best$
:::

```go file=examples/D4/thresholds/thresholds.go region=fragment
best, found := uint32(0), false
for _, u := range h {
    if u&^(w|s) == 0 { // u lies inside W and S together
        if t := u &^ w; !found || size(t) < size(best) {
            best, found = t, true
        }
    }
}
```

Các phép kiểm thử kiểm tra ba tính chất trên $200$ họ ngẫu nhiên, mỗi họ với một tập ngẫu nhiên $W$. Chúng cũng kiểm tra @lem:kkc-fragment một cách chính xác. Với $40$ họ ngẫu nhiên trên nhiều nhất $8$ điểm và với $\rho \in \{0.1, 0.3, 0.5, 0.8, 1\}$, chúng tính $\mathbb{E}[M_t]$ như một tổng trên cả $2^N$ tập $W$ và so sánh nó với cận.

## Các vòng

Bây giờ cố định $p > q(\mathcal{F})$, để $\mathcal{F}$ không là $p$-nhỏ: mỗi phủ có chi phí tại $p$ lớn hơn $1/2$. Đặt
$$ r = \lfloor \log_2 \ell \rfloor + 1 , \qquad \rho = 16 p . $$
Ta có thể giả sử $16 r p < 1$, vì nếu không thì $p_c(\mathcal{F}) < 1 \le 16 r p$. Khi đó $\rho < 1$. Cho $W_1, \dots, W_r$ là các tập ngẫu nhiên độc lập, mỗi tập có luật của $X_\rho$, và đặt $W = W_1 \cup \dots \cup W_r$.

Các cận của các vòng là $\ell_0 = \ell$ và $\ell_i = \lfloor \ell_{i-1}/2 \rfloor$, nên $\ell_i = \lfloor \ell / 2^i \rfloor$. Vì $2^{r-1} \le \ell < 2^r$, ta được $\ell_{r-1} \ge 1$ và $\ell_r = 0$. Bắt đầu với $\mathcal{H}_0 = \mathcal{H}$, họ các phần tử tối tiểu của $\mathcal{F}$. Ở vòng $i = 1, \dots, r$, với mỗi $S \in \mathcal{H}_{i-1}$, gọi $T_i(S)$ là mảnh tối tiểu $T(S, W_i)$ đối với họ $\mathcal{H}' = \mathcal{H}_{i-1}$. Chia các mảnh theo kích thước:
$$ \mathcal{H}_i = \{ T_i(S) : S \in \mathcal{H}_{i-1}, \ |T_i(S)| \le \ell_i \} , \qquad \mathcal{G}_i = \{ T_i(S) : S \in \mathcal{H}_{i-1}, \ |T_i(S)| > \ell_i \} . $$
Các mảnh nhỏ đi tiếp sang vòng sau, còn các mảnh lớn được để riêng. Theo quy nạp, mỗi phần tử của $\mathcal{H}_i$ có nhiều nhất $\ell_i$ điểm. @fig:kkc-rounds vẽ các tập ngẫu nhiên của các vòng.

::: figure fig:kkc-rounds {fig=d4-kkc-rounds width=1}
Các vòng của chứng minh với $\ell = 8$, nên $r = 4$, trên một tập $24$ điểm. Mỗi vòng $W_i$ chứa mỗi điểm với xác suất $\rho = 0.2$, một cách độc lập (hạt giống 2026), và có cận $\ell_i$ ở bên phải: $4$, $2$, $1$ và $0$. Các vòng chứa $3$, $3$, $4$ và $1$ điểm, và hợp $W$ của chúng ở hàng dưới cùng chứa $10$ điểm. Hợp này có luật của $X_{p'}$ với $p' = 1 - 0.8^4 = 0.5904$.
:::

Theo tính chất 3 và quy nạp theo $i$, mỗi phần tử của $\mathcal{H}_i$, cùng với $W_1 \cup \dots \cup W_i$, chứa một phần tử của $\mathcal{H}$. Với $i = 0$, điều này là rõ. Nếu $T = T_i(S) \in \mathcal{H}_i$ thì $T \cup W_i$ chứa một phần tử $S''$ của $\mathcal{H}_{i-1}$, và $S'' \cup W_1 \cup \dots \cup W_{i-1}$ chứa một phần tử của $\mathcal{H}$.

::: lemma lem:kkc-cover (Các mảnh lớn tạo thành một phủ) {lean="none: rests on the fragment construction of the Park-Pham proof"}
Nếu $W \notin \mathcal{F}$ thì $\mathcal{G} = \mathcal{G}_1 \cup \dots \cup \mathcal{G}_r$ là một phủ của $\mathcal{F}$.
:::

::: proof
Vì $\ell_r = 0$, họ $\mathcal{H}_r$ hoặc rỗng hoặc bằng $\{ \emptyset \}$. Nếu $\emptyset \in \mathcal{H}_r$ thì theo nhận xét trước bổ đề, $W = \emptyset \cup W_1 \cup \dots \cup W_r$ chứa một phần tử của $\mathcal{H}$, nên $W \in \mathcal{F}$. Do đó $W \notin \mathcal{F}$ cho $\mathcal{H}_r = \emptyset$.

Cho $S_0 \in \mathcal{H}$. Ta đi theo các mảnh của nó: chừng nào $T_i(S_{i-1})$ còn nhỏ, đặt $S_i = T_i(S_{i-1}) \in \mathcal{H}_i$. Vì $\mathcal{H}_r$ rỗng, chuỗi dừng ở một vòng $i \le r$ nào đó với $T_i(S_{i-1}) \in \mathcal{G}_i$. Theo tính chất 1, $T_i(S_{i-1}) \subseteq S_{i-1} \subseteq \dots \subseteq S_0$. Vậy $S_0$ chứa một phần tử của $\mathcal{G}$.
:::

Các phép kiểm thử chạy các vòng trên $500$ họ ngẫu nhiên, với các tập ngẫu nhiên $W_i$ chứa mỗi điểm với xác suất $0.3$. Trong mỗi lần chạy, chúng kiểm tra rằng $\mathcal{H}_r$ không chứa tập khác rỗng nào. Trong mỗi lần chạy có $W \notin \mathcal{F}$, chúng kiểm tra rằng $\mathcal{H}_r$ rỗng và $\mathcal{G}$ là một phủ.

## Chứng minh định lý

::: proof
Chứng minh của @thm:kkc-park-pham. Giữ $p$, $r$, $\rho$ và các vòng như trên. Gọi $C$ là chi phí của $\mathcal{G}$ tại $p$. Vì $\mathcal{F}$ không là $p$-nhỏ, @lem:kkc-cover cho
$$ \mathbb{P}(W \notin \mathcal{F}) \le \mathbb{P}(C > 1/2) \le 2 \, \mathbb{E}[C] , $$
theo bất đẳng thức Markov. Ta chặn $\mathbb{E}[C]$.

Chi phí của $\mathcal{G}$ nhiều nhất là tổng các chi phí của $\mathcal{G}_1, \dots, \mathcal{G}_r$. Cố định một vòng $i$ và đặt $m = \ell_{i-1}$. Họ $\mathcal{H}_{i-1}$ chỉ phụ thuộc vào $W_1, \dots, W_{i-1}$, và $W_i$ độc lập với chúng. Vậy ta có thể áp dụng @lem:kkc-fragment cho $\mathcal{H}' = \mathcal{H}_{i-1}$, khi đã biết $W_1, \dots, W_{i-1}$. Một mảnh lớn có kích thước $t > \ell_i = \lfloor m/2 \rfloor$, tức là $t \ge (m + 1)/2$. Vì $(1 - \rho) p / \rho \le p / \rho = 1/16$,
$$ \mathbb{E}[\text{chi phí của } \mathcal{G}_i] \le \sum_{t \ge (m + 1)/2} \binom{m}{t} \Big( \frac{1 - \rho}{\rho} \Big)^t p^t \le \sum_{t \ge (m + 1)/2} \binom{m}{t} 16^{-t} \le 4^{-(m + 1)} \sum_{t = 0}^{m} \binom{m}{t} = \frac{2^{-m}}{4} . $$
Các cận $\ell_0 > \ell_1 > \dots > \ell_{r-1} \ge 1$ là các số nguyên dương khác nhau. Vậy
$$ \mathbb{E}[C] \le \frac{1}{4} \sum_{i=1}^{r} 2^{-\ell_{i-1}} < \frac{1}{4} \sum_{m=1}^{\infty} 2^{-m} = \frac{1}{4} , $$
và $\mathbb{P}(W \notin \mathcal{F}) < 1/2$.

Mỗi điểm nằm ngoài $W$ với xác suất $(1 - \rho)^r$, một cách độc lập, nên $W$ có luật của $X_{p'}$ với $p' = 1 - (1 - \rho)^r$. Theo cận hợp trên các vòng, $p' \le r \rho = 16 r p$. Do đó $\mu_{p'}(\mathcal{F}) > 1/2$, và $p_c(\mathcal{F}) < p' \le 16 r p$, vì $\mu_p(\mathcal{F})$ tăng. Điều này đúng với mỗi $p > q(\mathcal{F})$. Cho $p$ giảm về $q(\mathcal{F})$, ta được @eq:kkc-park-pham.
:::

Thừa số $\lfloor \log_2 \ell \rfloor + 1$ đếm số vòng chia đôi $\ell$ cho đến $0$, và thừa số $16$ làm cho mỗi mảnh lớn rẻ so với tập ngẫu nhiên của vòng chứa nó.

Các phép kiểm thử tính $q$ và $p_c$, như trong @sec:kkc-expectation, cho $50$ họ ngẫu nhiên trên nhiều nhất $8$ điểm, và kiểm tra @eq:kkc-park-pham. Tỉ số $p_c / \big( q (\lfloor \log_2 \ell \rfloor + 1) \big)$ lớn nhất mà chúng gặp là $1.27$, nhỏ hơn $16$ rất nhiều.

## Dạng phân số

Định lý của Frankston, Kahn, Narayanan và Park suy ra ngay.

::: corollary cor:kkc-fknp (Ngưỡng kỳ vọng phân số) {lean="none: rests on thm:kkc-park-pham"}
Với mỗi họ tăng không tầm thường $\mathcal{F}$, ta có $p_c(\mathcal{F}) \le 16 \, q_f(\mathcal{F}) \big( \lfloor \log_2 \ell \rfloor + 1 \big)$. Nếu các phần tử tối tiểu của $\mathcal{F}$ mang một độ đo $\tau$-trải thì $p_c(\mathcal{F}) \le 16 \, \tau \big( \lfloor \log_2 \ell \rfloor + 1 \big)$.
:::

::: proof
Theo @prop:kkc-fractional, $q(\mathcal{F}) \le q_f(\mathcal{F})$, và theo @prop:kkc-spread-bound, $q(\mathcal{F}) < \tau$. Thay một trong hai cận vào @eq:kkc-park-pham.
:::

Trong thực hành, dạng thứ hai là dạng được dùng. @sec:kkc-consequences tìm một độ đo trải cho ba tính chất của đồ thị và siêu đồ thị ngẫu nhiên.

::: check chk:kkc-park-pham
1. Với $\ell = 1$, chứng minh dùng bao nhiêu vòng, và $\ell_0$, $\ell_1$ bằng bao nhiêu?
2. Trong chứng minh của @lem:kkc-fragment, vì sao ánh xạ $(W, T) \mapsto (W \cup T, T)$ là đơn ánh?
3. Chứng minh dùng giả thiết $p > q(\mathcal{F})$ ở đâu?
:::
