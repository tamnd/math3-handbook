---
title: "Lấy mẫu loại bỏ từng phần"
source: content/D15-randomized-algorithms/08-algorithmic-local-lemma/06-alll-prs.md
source_hash: "6ba2dd4f"
translator: agent
reviewed_by: ""
---

Thuật toán lấy mẫu lại tìm ra một phép gán tốt, nhưng đầu ra của nó không phân phối đều trên các phép gán tốt. Mục này thay đổi thuật toán một chút, để trên một lớp các thể hiện, đầu ra của nó có đúng phân phối của các biến với điều kiện không biến cố nào xảy ra. Phương pháp này là của Guo, Jerrum và Liu [@guojerrumliu2019].

Chúng ta làm việc trong khung cảnh của @def:lll-resampling. Gọi $\mu$ là phân phối của $(X_1, \dots, X_m)$, một độ đo tích. Với một phép gán $\sigma$ các giá trị cho mọi biến, gọi

$$
\operatorname{occ}(\sigma) = \{\, i \in [n] : \sigma \in A_i \,\}
$$

là tập các biến cố xảy ra tại $\sigma$. Với một tập $I$ các biến cố, gọi $S(I) = \bigcup_{i \in I} S_i$ là tập các biến của chúng, và gọi $\Gamma[I] = I \cup \bigcup_{i \in I} \Gamma(i)$ là tập các biến cố ở gần một biến cố nào đó của $I$.

## Các thể hiện cực biên

::: definition def:alll-extremal (Thể hiện cực biên) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Các biến cố $A_1, \dots, A_n$ tạo thành một **thể hiện cực biên** nếu $A_i \cap A_j = \emptyset$ với mọi $i$ và mọi $j \in \Gamma(i)$: hai biến cố có chung một biến không bao giờ cùng xảy ra.
:::

Công thức vòng là cực biên, như @ex:alll-ring cho thấy. Trong một thể hiện cực biên, $\operatorname{occ}(\sigma)$ luôn là một tập độc lập của đồ thị phụ thuộc $G$. Khi đó phân phối của $\operatorname{occ}(\sigma)$ được cho bởi các số của Shearer ở @sec:alll-beyond, với $p_i = \mathbb{P}(A_i)$.

Với mỗi $I \subseteq [n]$, $\mu(\operatorname{occ} = I) = q_I$. Để thấy điều này, hãy viết hàm chỉ thị của biến cố thành một tích và khai triển nó:

$$
\begin{aligned} \mathbf{1}[\operatorname{occ}(\sigma) = I] &= \prod_{i \in I} \mathbf{1}_{A_i} \prod_{j \notin I} \big(1 - \mathbf{1}_{A_j}\big) \\ &= \sum_{J \supseteq I} (-1)^{|J| - |I|} \prod_{j \in J} \mathbf{1}_{A_j}. \end{aligned}
$$

Lấy trung bình của từng số hạng. Nếu $J$ không độc lập, hai biến cố của $J$ là láng giềng, chúng không bao giờ cùng xảy ra, và số hạng bằng $0$. Nếu $J$ độc lập, các biến cố của $J$ phụ thuộc vào các tập biến rời nhau, nên chúng độc lập, và trung bình là $\prod_{j \in J} p_j$. Tổng là $q_I$. Nói riêng, mọi $q_I$ đều không nhỏ hơn $0$, và $\mu(\text{không biến cố nào xảy ra}) = q_\emptyset$: cận của Shearer @eq:alll-shearer đạt dấu bằng. Với vòng, số này là $577/2048$, như trong @ex:alll-ring.

## Thuật toán

::: algorithm alg:alll-prs (Lấy mẫu loại bỏ từng phần) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Đầu vào: một thể hiện cực biên. Đầu ra: một phép gán $\sigma$ mà tại đó không biến cố nào xảy ra.

1. Rút mỗi $X_v$ theo phân phối của nó, một cách độc lập.
2. Chừng nào $I = \operatorname{occ}(\sigma)$ còn khác rỗng, rút giá trị mới cho mọi $X_v$ với $v \in S(I)$, theo phân phối của chúng và độc lập với mọi lần rút trước đó. Mỗi lần đi qua bước này là một lượt.
3. Trả về $\sigma$.
:::

Đây là một thuật toán Las Vegas: đầu ra của nó luôn tốt, và số lượt của nó là ngẫu nhiên. Guo, Jerrum và Liu gọi nó là **lấy mẫu loại bỏ từng phần**, một cái tên do Cohn, Pemantle và Propp đặt ra [@guojerrumliu2019]. Lấy mẫu loại bỏ thông thường rút lại mọi biến. Thuật toán này chỉ rút lại các biến của những biến cố đang xảy ra. Với một thể hiện cực biên, tập $\operatorname{occ}(\sigma)$ là độc lập, nên một lượt là bước song song của @rem:alll-parallel với tập lớn nhất có thể. Trong chương trình, một `Instance` cho miền giá trị của mỗi biến và các biến cố, và `Resample` trả về các biến của những biến cố đang xảy ra.

```go file=examples/D15/lll/lll.go region=prs
// PRS draws all variables. While some event happens, it draws again all variables of all events that happen.
// It returns the final values, the number of rounds and the number of resampled events.
func PRS(in *Instance, r *rand.Rand) (x []int, rounds, events int) {
    x = make([]int, len(in.Dom))
    for i := range x {
        x[i] = r.IntN(in.Dom[i])
    }
    for {
        vars, bad := in.Resample(x)
        if bad == 0 {
            return x, rounds, events
        }
        rounds++
        events += bad
        for _, i := range vars {
            x[i] = r.IntN(in.Dom[i])
        }
    }
}
```

::: theorem thm:alll-prs-extremal (Lấy mẫu chính xác trên các thể hiện cực biên) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Cho các biến cố tạo thành một thể hiện cực biên với $q = \mu(\text{không biến cố nào xảy ra}) > 0$, và gọi $L$ là số lượt của @alg:alll-prs. Khi đó $\mathbb{P}(L > t) \le (1 - q)^t$ với mọi $t \ge 0$, và $\mathbb{E}\,L \le 1/q$. Đầu ra có phân phối $\mu(\,\cdot \mid \text{không biến cố nào xảy ra})$, và nó độc lập với $L$.
:::

Chứng minh có bốn bước.

1. Tách biến cố $\operatorname{occ} = I$ thành một phần trên các biến $S(I)$ và một phần trên các biến còn lại.
2. Chứng minh rằng sau một lượt xuất phát từ một trạng thái có $\operatorname{occ} = I$, trạng thái có phân phối $\mu(\,\cdot \mid B_I)$ với một biến cố $B_I$ trên các biến còn lại.
3. Chứng minh bằng quy nạp theo số lượt rằng, khi biết các tập biến cố đã xảy ra cho tới lúc đó, trạng thái có phân phối $\mu(\,\cdot \mid \operatorname{occ} = I)$, trong đó $I$ là tập cuối cùng trong các tập đó.
4. Chặn xác suất để một lượt là lượt cuối cùng.

::: proof
Bước 1. Cho $I$ là một tập độc lập khác rỗng, đặt $U = S(I)$, và gọi $W$ là tập các biến còn lại. Viết $\sigma = (\sigma_U, \sigma_W)$. Gọi $E_I$ là biến cố mọi $A_i$ với $i \in I$ đều xảy ra; nó chỉ phụ thuộc vào $\sigma_U$. Gọi $B_I$ là biến cố không $A_j$ nào với $j \notin \Gamma[I]$ xảy ra. Một $j$ như vậy không có biến chung nào với các biến cố của $I$, nên $B_I$ chỉ phụ thuộc vào $\sigma_W$. Chúng ta khẳng định rằng $\{\operatorname{occ} = I\} = E_I \cap B_I$. Nếu $\sigma \in E_I \cap B_I$, các biến cố của $I$ xảy ra và không biến cố nào ngoài $\Gamma[I]$ xảy ra. Một biến cố $j \in \Gamma[I] \setminus I$ là láng giềng của một $i \in I$ nào đó, và $A_i$ xảy ra, nên $A_j$ không xảy ra, vì thể hiện là cực biên. Vậy $\operatorname{occ}(\sigma) = I$. Bao hàm thức còn lại thấy ngay từ các định nghĩa.

Bước 2. Vì $\mu$ là một độ đo tích và $E_I$ và $B_I$ phụ thuộc vào các tập biến rời nhau, $\mu(\,\cdot \mid E_I \cap B_I)$ là tích của $\mu_U(\,\cdot \mid E_I)$ và $\mu_W(\,\cdot \mid B_I)$. Giả sử trạng thái có phân phối này. Lượt đó rút lại $\sigma_U$ theo $\mu_U$, một cách độc lập, và giữ nguyên $\sigma_W$. Vậy trạng thái mới có phân phối $\mu_U \otimes \mu_W(\,\cdot \mid B_I) = \mu(\,\cdot \mid B_I)$.

Bước 3. Gọi $\sigma_0, \sigma_1, \dots$ là các trạng thái lúc bắt đầu và sau mỗi lượt, và đặt $I_\ell = \operatorname{occ}(\sigma_\ell)$. Chúng ta chứng minh bằng quy nạp theo $\ell$: khi biết $I_0, \dots, I_\ell$, trạng thái $\sigma_\ell$ có phân phối $\mu(\,\cdot \mid \operatorname{occ} = I_\ell)$. Với $\ell = 0$, điều này đúng, vì $\sigma_0$ có phân phối $\mu$. Giả sử điều này đúng với $\ell$, với $I = I_\ell \ne \emptyset$. Theo bước 2, khi biết $I_0, \dots, I_\ell$, trạng thái $\sigma_{\ell+1}$ có phân phối $\mu(\,\cdot \mid B_I)$. Mọi $\sigma \in B_I$ đều có $\operatorname{occ}(\sigma) \subseteq \Gamma[I]$. Vậy với mỗi $J$ có thể xảy ra tiếp theo, $J \subseteq \Gamma[I]$ và $\{\operatorname{occ} = J\} \subseteq B_I$. Do đó $\mu(\,\cdot \mid B_I)$, với điều kiện $\operatorname{occ} = J$, là $\mu(\,\cdot \mid \operatorname{occ} = J)$. Đây là khẳng định với $\ell + 1$. Khi thuật toán dừng, tập cuối cùng là rỗng. Vậy khi biết một lịch sử bất kỳ, đầu ra có phân phối $\mu(\,\cdot \mid \operatorname{occ} = \emptyset)$. Phân phối này không phụ thuộc vào lịch sử, nên đầu ra độc lập với lịch sử, và nói riêng độc lập với $L$.

Bước 4. Khi biết $I_0, \dots, I_\ell$ với $I = I_\ell \ne \emptyset$, lượt tiếp theo là lượt cuối cùng với xác suất

$$
\mu(\operatorname{occ} = \emptyset \mid B_I) = \frac{\mu(\operatorname{occ} = \emptyset)}{\mu(B_I)} = \frac{q}{\mu(B_I)} \ge q,
$$

vì $\{\operatorname{occ} = \emptyset\} \subseteq B_I$. Vậy $\mathbb{P}(L > 0) = 1 - q$, và $\mathbb{P}(L > t + 1 \mid L > t) \le 1 - q$ với mọi lịch sử. Bằng quy nạp, $\mathbb{P}(L > t) \le (1 - q)^t$, và $\mathbb{E}\,L = \sum_{t \ge 0} \mathbb{P}(L > t) \le 1/q$.
:::

Cận của $L$ là cận của lấy mẫu loại bỏ thông thường, phương pháp cũng thành công với xác suất $q$ ở mỗi lần thử. Cái lợi nằm ở khối lượng công việc trong mỗi lượt, khối lượng này nhỏ khi ít biến cố xảy ra. Guo, Jerrum và Liu cũng tìm ra giá trị trung bình chính xác của khối lượng công việc này.

::: theorem thm:alll-prs-time (Số biến cố được lấy mẫu lại trung bình) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Cho các biến cố tạo thành một thể hiện cực biên với $q_\emptyset > 0$. Khi đó trung bình của tổng số biến cố được lấy mẫu lại, $\sum_{\ell} |I_\ell|$ lấy trên mọi lượt, đúng bằng $\sum_{i=1}^{n} q_i / q_\emptyset$.
:::

Đây là Định lý 13 của [@guojerrumliu2019]; chúng tôi không chứng minh nó. Vậy trên các thể hiện cực biên, cận của @thm:alll-kolipaka-szegedy chính là chi phí chính xác của lấy mẫu loại bỏ từng phần.

::: example ex:alll-ring-uniform (Các nghiệm phân phối đều của vòng)
Chạy @alg:alll-prs trên công thức vòng. Trong mỗi lượt, thuật toán rút giá trị mới cho các biến của mọi mệnh đề tuyển sai cùng một lúc. Theo @thm:alll-prs-extremal, đầu ra phân phối đều trên $18464$ phép gán thỏa mãn. Số lượt có $\mathbb{P}(L > t) \le (1471/2048)^t$ và $\mathbb{E}\,L \le 2048/577 \approx 3.55$. Theo @thm:alll-prs-time, số mệnh đề tuyển được lấy mẫu lại trung bình đúng bằng $956/577 \approx 1.657$.
:::

Chương trình `TestPRSLaw` kiểm tra @thm:alll-prs-extremal trên các thể hiện nhỏ mà không cần mô phỏng. Với một thể hiện hữu hạn, nó tính phân phối chính xác của đầu ra bằng một hệ tuyến tính trên các số hữu tỷ, và so sánh phân phối này với phân phối đều trên các phép gán tốt. @sec:alll-sink-free đưa ra các thể hiện đó.

::: check chk:alll-prs

1. Công thức $(x_1 \vee x_2) \wedge (\neg x_2 \vee x_3)$, với các biến cố “mệnh đề tuyển sai”, có phải là một thể hiện cực biên không? Còn $(x_1 \vee x_2) \wedge (x_2 \vee x_3)$ thì sao?
:::
