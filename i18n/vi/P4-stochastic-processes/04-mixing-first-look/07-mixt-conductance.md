---
title: Độ dẫn và bất đẳng thức Cheeger
source: content/P4-stochastic-processes/04-mixing-first-look/07-mixt-conductance.md
source_hash: "0a6ca78a"
translator: agent
reviewed_by: ""
---

Hãy hình dung hai căn phòng lớn nối với nhau bằng một cánh cửa hẹp. Một người khách đi ngẫu nhiên sẽ ở lâu trong phòng thứ nhất, không phải vì căn phòng lớn, mà vì cánh cửa hẹp. Mục này đo độ rộng của cánh cửa.

::: definition def:mixt-conductance (Độ dẫn của xích)
Cho $P$ tối giản với phân phối dừng $\pi$. Với $A, B \subseteq S$, đặt
$$ Q(A, B) = \sum_{x \in A} \sum_{y \in B} \pi(x) P(x, y) $$
là luồng từ $A$ đến $B$, và với $A \ne \emptyset$, đặt $\Phi(A) = \frac{Q(A, A^c)}{\pi(A)}$. **Độ dẫn của xích** là
$$ \Phi_* = \min \Big\{ \Phi(A) : A \subseteq S , \ 0 < \pi(A) \le \tfrac12 \Big\} . $$
:::

::: lean def:mixt-conductance
:::

Vậy $Q(A, B)$ là xác suất để một xích dừng ở trong $A$ tại thời điểm $0$ và ở trong $B$ tại thời điểm $1$. Số $\Phi(A)$ là xác suất rời $A$ sau một bước, khi xuất phát trong $A$ theo phân phối dừng. Tính tối giản cho $\Phi_* > 0$. Ngoài ra $Q(A, A^c) = Q(A^c, A)$, kể cả khi không có tính khả nghịch: cả hai đều bằng $\pi(A) - Q(A, A)$, vì $Q(S, A) = \pi(A) = Q(A, S)$. Một tập có $\Phi(A)$ nhỏ là một chỗ thắt cổ chai, và $\Phi_*$ còn được gọi là tỉ số thắt cổ chai của xích.

Định nghĩa chỉ dùng luồng giữa các trạng thái khác nhau, nên phiên bản lười của $P$ có độ dẫn bằng một nửa độ dẫn của $P$.

::: proposition prop:mixt-bottleneck (Cận theo chỗ thắt cổ chai)
Cho $P$ tối giản, khả nghịch hay không. Với mỗi $A$ có $0 < \pi(A) \le \frac12$ và mỗi $t \ge 0$, ta có $d(t) \ge \frac12 - t \, \Phi(A)$. Vậy
$$ t_{\mathrm{mix}}(\tfrac14) \ge \frac{1}{4 \Phi(A)} , \qquad \text{và nói riêng} \qquad t_{\mathrm{mix}}(\tfrac14) \ge \frac{1}{4 \Phi_*} . $$
:::

::: proof
Cho xích xuất phát với phân phối $\mu(x) = \pi(x) \mathbf{1}_A(x)/\pi(A)$. Vì $\mu \le \pi/\pi(A)$ nên cũng có $\mu P^r \le \pi P^r/\pi(A) = \pi/\pi(A)$ với mỗi $r$. Nếu xích ở ngoài $A$ tại thời điểm $t$ thì nó đã rời $A$ ở một bước $r + 1 \le t$ nào đó. Vậy
$$ \mu P^t(A^c) \le \sum_{r = 0}^{t - 1} \sum_{x \in A} \mu P^r(x) P(x, A^c) \le t \, \frac{Q(A, A^c)}{\pi(A)} = t \, \Phi(A) . $$
Vì $\pi(A^c) \ge \frac12$, ta được $d_{TV}(\mu P^t, \pi) \ge \pi(A^c) - \mu P^t(A^c) \ge \frac12 - t \Phi(A)$. Phân phối $\mu P^t$ là một trung bình của các phân phối $P^t(x, \cdot)$, nên khoảng cách của nó đến $\pi$ không vượt quá $d(t)$. Nếu $d(t) \le \frac14$ thì $t \Phi(A) \ge \frac14$.
:::

::: lean prop:mixt-bottleneck
:::

Mệnh đề chỉ cần một tập tốt, không cần tập tốt nhất. Đây là cách thường dùng để chứng minh một xích là chậm.

::: example ex:mixt-dumbbell (Hai clique và một cạnh)
Nối hai đồ thị đầy đủ, mỗi đồ thị 8 đỉnh, bằng một cạnh, và lấy bước đi lười (@fig:mixt-dumbbell). Đồ thị có 57 cạnh, nên tổng các bậc bằng 114, và $\pi(x) = \deg(x)/114$. Với mỗi cạnh giữa $x$ và $y$, luồng từ $x$ đến $y$ bằng $\frac{1}{2 \cdot 114}$. Cho $A$ là một trong hai clique. Khi đó $\pi(A) = \frac12$, có một cạnh rời khỏi $A$, và
$$ \Phi(A) = \frac{1/228}{1/2} = \frac{1}{114} . $$
Theo @exr:mixt-cliques, không có tập nào tốt hơn, nên $\Phi_* = \frac{1}{114}$. Mệnh đề cho $t_{\mathrm{mix}}(\frac14) \ge 28.5$, còn giá trị thật là 50. Đồ thị đầy đủ 16 đỉnh có cùng số trạng thái, và bước đi lười trên nó có $t_{\mathrm{mix}}(\frac14) = 2$.
:::

::: figure fig:mixt-dumbbell {fig=p4-mixt-dumbbell width=1.0}
Hai đồ thị đầy đủ 8 đỉnh, nối với nhau bằng một cạnh. Tập tô đậm $A$ mang một nửa khối lượng dừng, và chỉ có cạnh màu cam dẫn ra khỏi nó. Luồng qua cạnh này bằng $\frac{1}{228}$ tổng khối lượng ở mỗi bước.
:::

::: algorithm alg:mixt-conductance (Độ dẫn bằng tìm kiếm)
Hàm này thử mọi tập trạng thái, mỗi tập được cho bởi các bit của một số. Khối lượng công việc tăng gấp đôi với mỗi trạng thái thêm vào, nên cách này dùng được cho khoảng 20 trạng thái.

```go file=examples/P4/mixing/mixing.go region=conductance
// Conductance returns the smallest Q(A, not A) / pi(A) over the sets A with 0 < pi(A) <= 1/2, and a set where it is
// attained. Bit x of the set says whether x is in A. The work grows like 2^n, so n should be at most about 20.
func Conductance(P Matrix, pi []float64) (phi float64, set uint) {
    n := len(P)
    phi = math.Inf(1)
    for A := uint(1); A < 1<<n; A++ {
        mass, flow := 0.0, 0.0
        for x := range n {
            if A>>x&1 == 0 {
                continue
            }
            mass += pi[x]
            for y := range n {
                if A>>y&1 == 0 {
                    flow += pi[x] * P[x][y]
                }
            }
        }
        if mass <= 0.5+1e-12 && flow/mass < phi {
            phi, set = flow/mass, A
        }
    }
    return phi, set
}
```
:::

::: lean alg:mixt-conductance
:::

Với các xích lớn hơn, việc tìm kiếm là vô vọng, và người ta dựa vào định lý tiếp theo hoặc vào việc đoán một tập tốt. Với bước đi lười trên $\{0, 1\}^3$, chương trình tìm được $\Phi_* = \frac16$, với một mặt của hình lập phương là tập tốt nhất.

## Bất đẳng thức Cheeger

Một khe nhỏ và một chỗ thắt cổ chai là hai dấu hiệu của một xích chậm. Với các xích khả nghịch, chúng luôn đi cùng nhau. Đây là **bất đẳng thức Cheeger cho xích**. Mối liên hệ là một công thức biểu diễn khe như một giá trị nhỏ nhất. Với $f : S \to \mathbb{R}$, đặt
$$ \mathcal{E}(f) = \langle (I - P) f, f \rangle_\pi = \frac12 \sum_{x, y} \pi(x) P(x, y) (f(x) - f(y))^2 . $$ {#eq:mixt-dirichlet}
Để thấy dạng thứ hai, hãy khai triển bình phương. Các số hạng chứa $f(x)^2$ và chứa $f(y)^2$ đều có tổng bằng $\langle f, f \rangle_\pi$, số hạng sau là do tính dừng. Trong cơ sở của @eq:mixt-eigenbasis, ta có $\mathcal{E}(f) = \sum_j (1 - \lambda_j) \langle f, f_j \rangle_\pi^2$. Vậy
$$ \mathcal{E}(f) \ge \gamma \, \langle f, f \rangle_\pi \quad \text{nếu } \pi(f) = 0 , \qquad \text{với dấu bằng khi } f = f_2 . $$ {#eq:mixt-gap-minimum}

::: theorem thm:mixt-cheeger (Bất đẳng thức Cheeger cho xích) {lean="none: bất đẳng thức Cheeger cần một vectơ riêng và một lập luận dài theo các tập mức, mà Lean chưa có"}
Cho $P$ tối giản và khả nghịch. Khi đó
$$ \frac{\Phi_*^2}{2} \le \gamma \le 2 \Phi_* . $$
:::

::: proof
Hướng chứng minh: hàm chỉ thị của một tập, khi đưa vào @eq:mixt-gap-minimum, cho cận trên. Với cận dưới, ta cắt hàm riêng $f_2$ ở mọi mức, và một trong các tập mức phải có luồng nhỏ.

*Cận trên.* Cho $0 < \pi(A) \le \frac12$ và $f = \mathbf{1}_A - \pi(A)$. Khi đó $\pi(f) = 0$ và $\langle f, f \rangle_\pi = \pi(A) \pi(A^c)$. Trong @eq:mixt-dirichlet chỉ có các cặp với đúng một trạng thái trong $A$ là đóng góp, nên $\mathcal{E}(f) = Q(A, A^c)$. Theo @eq:mixt-gap-minimum, $\gamma \le \frac{Q(A, A^c)}{\pi(A) \pi(A^c)} \le 2 \Phi(A)$.

*Cận dưới, bước 1: một hàm trên một tập nhỏ.* Cho $f = f_2$, với dấu được chọn sao cho $\pi(f > 0) \le \frac12$. Đặt $g = f^+$. Vì $\pi(f) = 0$ và $f \ne 0$ nên $g$ không đồng nhất bằng không. Vì $g \ge f$ và $P$ có các phần tử không âm nên $Pg \ge Pf$. Vậy tại những nơi $f(x) > 0$, ta có $(I - P) g(x) \le (I - P) f(x) = \gamma g(x)$. Nhân với $\pi(x) g(x)$ rồi lấy tổng. Các trạng thái có $g(x) = 0$ không đóng góp gì, nên
$$ \mathcal{E}(g) \le \gamma \, \langle g, g \rangle_\pi . $$ {#eq:mixt-cheeger-step}

*Bước 2: các tập mức.* Với $u > 0$, đặt $A_u = \{ x : g(x)^2 > u \}$. Nếu $A_u$ khác rỗng thì $\pi(A_u) \le \frac12$, nên $\Phi_* \pi(A_u) \le Q(A_u, A_u^c)$. Lấy tích phân theo $u$. Tích phân của $\mathbf{1}_{\{g(x)^2 > u\}}$ là $g(x)^2$, và tích phân của $\mathbf{1}_{\{g(x)^2 > u \ge g(y)^2\}}$ là $(g(x)^2 - g(y)^2)^+$. Vậy
$$ \Phi_* \langle g, g \rangle_\pi \le \sum_{x, y} \pi(x) P(x, y) \big( g(x)^2 - g(y)^2 \big)^+ = \frac12 \sum_{x, y} \pi(x) P(x, y) \, |g(x)^2 - g(y)^2| , $$ {#eq:mixt-levels-sum}
theo điều kiện cân bằng chi tiết.

*Bước 3: bất đẳng thức Cauchy-Schwarz.* Viết $|g(x)^2 - g(y)^2| = |g(x) - g(y)| \, (g(x) + g(y))$. Vế phải của @eq:mixt-levels-sum không vượt quá căn bậc hai của tích của $\mathcal{E}(g)$ và
$$ \frac12 \sum_{x, y} \pi(x) P(x, y) (g(x) + g(y))^2 = \langle g, g \rangle_\pi + \langle Pg, g \rangle_\pi = 2 \langle g, g \rangle_\pi - \mathcal{E}(g) \le 2 \langle g, g \rangle_\pi . $$
Vậy $\Phi_*^2 \langle g, g \rangle_\pi^2 \le 2 \, \mathcal{E}(g) \langle g, g \rangle_\pi \le 2 \gamma \, \langle g, g \rangle_\pi^2$, theo @eq:mixt-cheeger-step.
:::

Định lý nói về $\gamma$, không phải $\gamma_*$, và nó không cần tính lười. Với thời gian trộn, ta cần $\gamma_*$. Vậy với một xích khả nghịch lười, và không phải trong trường hợp tổng quát, định lý kết hợp với @thm:mixt-spectral-bounds để cho
$$ t_{\mathrm{mix}}(\varepsilon) \le \Big\lceil \frac{2}{\Phi_*^2} \log \frac{1}{\varepsilon \, \pi_{\min}} \Big\rceil . $$ {#eq:mixt-cheeger-mixing}

Mỗi vế của bất đẳng thức có bậc đúng đối với một số xích.

- Bước đi lười trên $\{0, 1\}^n$ có $\gamma = \frac1n$. Một nửa hình lập phương, tập $x_1 = 0$, có $\Phi(A) = \frac{1}{2n}$, và định lý nói rằng $\Phi_* \ge \frac \gamma2 = \frac{1}{2n}$. Vậy $\gamma = 2 \Phi_*$.
- Bước đi lười trên chu trình có số trạng thái $n$ chẵn có $\Phi_* = \frac1n$. Có ít nhất hai cạnh rời khỏi mỗi tập con thực sự khác rỗng, mỗi cạnh với luồng $\frac{1}{4n}$, và một nửa chu trình có đúng hai cạnh như vậy. Khe không vượt quá $\frac{\pi^2}{n^2}$, có bậc của $\Phi_*^2$ chứ không phải của $\Phi_*$.
- Hai clique của @ex:mixt-dumbbell có $\gamma \approx 0.0144$, nằm giữa $\frac12 \Phi_*^2 \approx 3.85 \cdot 10^{-5}$ và $2 \Phi_* \approx 0.0175$.

## Một bộ lấy mẫu bị mắc kẹt

Thuật toán Metropolis của P1 (@alg:metropolis, @thm:metropolis-stationary) cho, với mỗi phân phối $\pi$ trên một tập hữu hạn, một xích có phân phối dừng $\pi$. Nó được dùng khi $\pi$ dễ tính, sai khác một thừa số, nhưng khó lấy mẫu. Định lý hứa hẹn phân phối đúng trong giới hạn. Độ dẫn cho biết giới hạn có thể cần bao lâu.

::: example ex:mixt-two-modes (Một phân phối mục tiêu có hai mốt)
Cho $S = \{0, \ldots, 30\}$ và
$$ \pi(x) \propto \exp\Big( - 6 \Big( \frac{(x - 15)^2 - 64}{64} \Big)^2 \Big) . $$
Phân phối này có hai mốt bằng nhau tại $7$ và $23$, và $\pi(15) = e^{-6} \pi(7)$. Phân phối đề xuất bước lên hoặc xuống, mỗi hướng với xác suất $\frac12$ (@fig:mixt-metropolis). Để đi từ mốt này sang mốt kia, xích phải đi qua các trạng thái gần $15$. Với $A = \{0, \ldots, 14\}$, ta có $\pi(A) \approx 0.4998$ và chỉ có một lối ra, nên
$$ \Phi(A) = \frac{\pi(14) P(14, 15)}{\pi(A)} \approx 4.115 \cdot 10^{-4} , \qquad t_{\mathrm{mix}}(\tfrac14) \ge \frac{1}{4 \Phi(A)} \approx 607.5 . $$
Chương trình tìm được $\gamma \approx 1.574 \cdot 10^{-4}$. Trị riêng nhỏ nhất xấp xỉ $-0.697$, nên $\gamma_* = \gamma$ và $t_{\mathrm{rel}} \approx 6352$. Theo @thm:mixt-spectral-bounds, thời gian trộn ít nhất là 4403. Các lũy thừa của ma trận $31 \times 31$ cho $t_{\mathrm{mix}}(\frac14) = 4432$.
:::

::: figure fig:mixt-metropolis {fig=p4-mixt-metropolis width=1.0 panels=2}
Xích Metropolis của @ex:mixt-two-modes. Trong (a), đường nét đứt là chỗ thắt cổ chai giữa $14$ và $15$. Trong (b), một quỹ đạo từ $7$, được mô phỏng với một hạt giống cố định, lần đầu đến mốt kia $23$ sau 4992 bước. Nó trở lại $7$ sau 14641 bước.
:::

Hãy nhìn 4000 bước đầu của quỹ đạo. Xích di chuyển liên tục, và không có gì trong kết quả cho thấy một nửa phân phối mục tiêu bị bỏ sót. Một người dùng không biết $\pi$ sẽ báo cáo chỉ một mốt. Nếu hằng số $6$ trong phân phối mục tiêu tăng lên thì $\Phi(A)$ giảm theo hàm mũ, và thời gian trộn tăng ít nhất theo hàm mũ (@exr:mixt-depth). Vì lý do này, nhiều công trình về lấy mẫu là việc tìm các phân phối đề xuất có thể nhảy qua một chỗ thắt cổ chai.

::: pitfall pit:mixt-conductance-local (Nhanh bên trong không có nghĩa là nhanh)
Giữ xích của ví dụ trong $A = \{0, \ldots, 14\}$ bằng cách bác bỏ bước sang $15$. Khi đó thời gian trộn của nó là 20, so với 4432 cho xích đầy đủ. Các thống kê từ một lần chạy dài trong một mốt đo tốc độ này chứ không đo thời gian trộn. Các lần chạy từ những điểm xuất phát khác nhau có thể làm lộ ra vấn đề, nhưng chỉ khi một số lần chạy xuất phát ở các mốt khác nhau.
:::

::: check chk:mixt-conductance
1. Tìm $\Phi_*$ cho xích trên hai trạng thái với $P(0, 1) = P(1, 0) = a$.
2. Một xích có một tập $A$ với $\pi(A) = 0.3$ và $Q(A, A^c) = 10^{-6}$. Hãy chặn dưới $t_{\mathrm{mix}}(\frac14)$.
3. Những kết quả nào của mục này cần tính khả nghịch?
:::
