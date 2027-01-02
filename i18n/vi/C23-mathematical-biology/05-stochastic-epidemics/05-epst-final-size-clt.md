---
title: Quy mô của một dịch bệnh lớn
source: content/C23-mathematical-biology/05-stochastic-epidemics/05-epst-final-size-clt.md
source_hash: "47aeca6f"
translator: agent
reviewed_by: ""
---

Trong thị trấn, các đợt bùng phát lớn kết thúc với từ 656 đến 886 ca bệnh. Các độ lệch của một đợt bùng phát lớn so với $n z$ lớn đến đâu, và chúng phụ thuộc thế nào vào phân phối của thời gian lây nhiễm?

Ta trả lời câu hỏi này trong một khung cảnh mà ở đó các đợt bùng phát nhỏ không xảy ra: số $m = m_n$ các ca bệnh đầu tiên tăng theo $n$, với $m_n/n \to \mu > 0$. Theo @thm:epst-threshold, với $m$ cố định, một đợt bùng phát nhỏ có xác suất $q^m$. Vậy với $m$ lớn, dịch bệnh là đợt bùng phát lớn với một xác suất gần 1, và giai đoạn đầu không phải là chuyện may rủi.

## Luật số lớn

Cho $0 < E I < \infty$ và $R_0 = \lambda E I$, với $R_0 > 0$ bất kỳ. Đặt
$$ h(x) = 1 - e^{-R_0 (x + \mu)} - x , \qquad 0 \le x \le 1 . $$
Khi đó $h(0) = 1 - e^{-R_0 \mu} > 0$, $h(1) = -e^{-R_0 (1 + \mu)} < 0$, và $h'' < 0$. Một hàm lõm ngặt dương tại 0 và âm tại 1 có đúng một nghiệm $z$ trong $(0, 1)$. Thật vậy, nếu $z_1 < z_2$ là hai nghiệm, thì tính lõm giữa $0$ và $z_2$ sẽ cho $h(z_1) > 0$. Ngoài ra $h > 0$ trên $[0, z)$ và $h < 0$ trên $(z, 1]$. Đặt $\rho = 1 - z$, là tỉ phần thoát khỏi bệnh. Nghiệm này thỏa mãn
$$ 1 - z = e^{-R_0 (z + \mu)} . $$ {#eq:epst-final-mu}
Khi $\mu \to 0$ và $R_0 > 1$, phương trình này trở thành phương trình quy mô cuối cùng của Chương 4.

Đạo hàm tại nghiệm là $h'(z) = R_0 e^{-R_0 (z + \mu)} - 1 = R_0 \rho - 1$. Tính lõm cho $h(0) \le h(z) + h'(z)(0 - z) = -z h'(z)$, nên
$$ 1 - R_0 \rho = -h'(z) \ge \frac{h(0)}{z} > 0 . $$ {#eq:epst-slope}
Vậy vào lúc kết thúc một dịch bệnh lớn, tỉ phần $\rho$ nằm dưới $1/R_0$: dịch bệnh vượt qua ngưỡng, như trong @thm:sirm-final-size.

::: theorem thm:epst-lln (Luật số lớn cho quy mô cuối cùng) {lean="none: chứng minh dùng định lý Glivenko-Cantelli và cách dựng Sellke, các điều này chưa có dạng Lean trong bộ sách này"}
Cho $\lambda > 0$ và $0 < E I < \infty$. Cho $m_n/n \to \mu > 0$, và gọi $T_n$ là quy mô cuối cùng của mô hình dịch bệnh chuẩn với $n$ người dễ nhiễm và $m_n$ người đang nhiễm. Khi đó $T_n/n \to z$ theo xác suất, trong đó $z$ là nghiệm của @eq:epst-final-mu trong $(0, 1)$.
:::

::: proof
Theo @cor:epst-final-index, ta có thể lấy $T_n = \min\{ k : C_n(\lambda W_{k+m_n}/n) \le k \}$, trong đó $C_n(a)$ là số ngưỡng trong $n$ ngưỡng độc lập có phân phối mũ với trung bình 1 nhiều nhất bằng $a$, và các $I_j$ độc lập với chúng. Thật vậy, $Q_{(k+1)} > a$ đúng khi và chỉ khi $C_n(a) \le k$. Đặt $F(a) = 1 - e^{-a}$. Theo @prop:slaw-glivenko-cantelli, $\sup_a |C_n(a)/n - F(a)| \to 0$ theo xác suất.

Theo luật mạnh số lớn (@thm:slaw-kolmogorov), $W_k/k \to E I$ hầu chắc chắn. Vì $\lfloor xn \rfloor + m_n \ge m_n \to \infty$,
$$ \sup_{0 \le x \le 1} \Big| \frac{W_{\lfloor xn \rfloor + m_n}}{n} - (x + \mu) E I \Big| \le \frac{n + m_n}{n} \sup_{k \ge m_n} \Big| \frac{W_k}{k} - E I \Big| + E I \sup_{x} \Big| \frac{\lfloor xn \rfloor + m_n}{n} - x - \mu \Big| \to 0 $$
hầu chắc chắn. Vì $F$ có hằng số Lipschitz 1, hàm $D_n(k) = C_n(\lambda W_{k+m_n}/n) - k$ thỏa mãn
$$ \Delta_n = \sup_{0 \le x \le 1} \Big| \frac{D_n(\lfloor xn \rfloor)}{n} - h(x) \Big| \to 0 \quad \text{theo xác suất.} $$
Cho $0 < \varepsilon < z$. Gọi $\eta_1 > 0$ là giá trị nhỏ nhất của $h$ trên $[0, z - \varepsilon]$. Nếu $z + \varepsilon/2 < 1$, gọi $-\eta_2 < 0$ là giá trị lớn nhất của $h$ trên $[z + \varepsilon/2, 1]$; trong trường hợp ngược lại, dù sao cũng có $T_n \le n < (z + \varepsilon) n$. Trên biến cố $\Delta_n < \min(\eta_1, \eta_2)$, ta có $D_n(k) > 0$ với $k \le (z - \varepsilon) n$, và $D_n(k) < 0$ với $k = \lceil (z + \varepsilon/2) n \rceil$. Vậy $(z - \varepsilon) n < T_n < (z + \varepsilon) n$ khi $n$ lớn, với một xác suất dần tới 1.
:::

Trong định lý này không có đợt bùng phát nhỏ nào xảy ra, vì $h(0) > 0$: $m_n$ ca bệnh đầu tiên lây nhiễm ngay cho một tỉ phần dương của thị trấn. Đây là lý do mà lập luận cho giai đoạn đầu trong bước 5 của chứng minh @thm:epst-threshold không cần đến ở đây.

## Định lý giới hạn trung tâm

::: theorem thm:epst-clt (Định lý giới hạn trung tâm cho quy mô cuối cùng) {lean="none: chứng minh dùng các bất đẳng thức martingale với một tham số liên tục và định lý giới hạn trung tâm, các điều này chưa có dạng Lean trong bộ sách này"}
Trong khung cảnh của @thm:epst-lln, cho thêm $\operatorname{Var} I < \infty$ và $\sqrt n (m_n/n - \mu) \to 0$. Khi đó
$$ \sqrt n \Big( \frac{T_n}{n} - z \Big) \Rightarrow N(0, \sigma^2) , \qquad \sigma^2 = \frac{\rho z + \lambda^2 \rho^2 (z + \mu) \operatorname{Var} I}{(1 - R_0 \rho)^2} . $$ {#eq:epst-clt-variance}
:::

Chứng minh có bốn bước. Một đồng nhất thức chính xác viết $T_n$ như số đếm các ngưỡng nằm dưới áp lực cuối cùng. Một khai triển bậc nhất quanh điểm giới hạn tách sai số thành một phần đến từ các ngưỡng và một phần đến từ các thời gian lây nhiễm. Các bất đẳng thức martingale cho thấy rằng có thể đọc cả hai phần tại các điểm cố định thay vì tại điểm cuối cùng ngẫu nhiên. Tại các điểm cố định, hai phần là các tổng độc lập, và định lý giới hạn trung tâm cho các phân phối của chúng.

::: proof
Ta dùng cách biểu diễn của chứng minh @thm:epst-lln và viết $T = T_n$, $m = m_n$ và $a_k = \lambda W_{k+m}/n$.

1\. Một đồng nhất thức chính xác. Quy tắc không dừng tại $T - 1$, nên $Q_{(T)} \le a_{T-1}$, tức là $C_n(a_{T-1}) \ge T$. Nó dừng tại $T$, nên $C_n(a_T) \le T$. Vì $a_{T-1} \le a_T$ và $C_n$ không giảm, $T \le C_n(a_{T-1}) \le C_n(a_T) \le T$. Với $T = 0$, riêng bất đẳng thức thứ hai đã cho $C_n(a_0) = 0$. Vậy trong mọi trường hợp
$$ T = C_n(A_n) , \qquad A_n = a_T = \frac{\lambda W_{T+m}}{n} . $$

2\. Khai triển. Đặt $F(a) = 1 - e^{-a}$ và $a^* = R_0 (z + \mu)$, để $F(a^*) = z$ và $F'(a^*) = \rho$. Đặt
$$ B_n(a) = \frac{C_n(a) - n F(a)}{\sqrt n} , \qquad V_n(k) = \frac{W_k - k E I}{\sqrt n} , \qquad U_n = \sqrt n \Big( \frac{T}{n} - z \Big) . $$
Khi đó $A_n = R_0 (T + m)/n + \lambda V_n(T + m)/\sqrt n$, nên
$$ \sqrt n (A_n - a^*) = R_0 U_n + R_0 \sqrt n \Big( \frac{m}{n} - \mu \Big) + \lambda V_n(T + m) . $$
Theo bước 1, $U_n = \sqrt n (F(A_n) - F(a^*)) + B_n(A_n)$. Định lý giá trị trung bình cho một điểm $\zeta_n$ nằm giữa $A_n$ và $a^*$ với $F(A_n) - F(a^*) = F'(\zeta_n)(A_n - a^*)$. Do đó
$$ \big( 1 - R_0 F'(\zeta_n) \big) U_n = F'(\zeta_n) \Big( R_0 \sqrt n \Big( \frac{m}{n} - \mu \Big) + \lambda V_n(T + m) \Big) + B_n(A_n) . $$
Theo @thm:epst-lln và luật mạnh số lớn, $A_n \to a^*$ theo xác suất, nên $F'(\zeta_n) \to \rho$, và $1 - R_0 F'(\zeta_n) \to 1 - R_0 \rho > 0$ theo @eq:epst-slope.

3\. Các ngưỡng tại một điểm cố định. Với một ngưỡng $Q$ có phân phối mũ, quá trình $M(a) = (1\{Q \le a\} - F(a))/(1 - F(a))$ là một martingale theo $a$ đối với thông tin $\{ 1\{Q \le u\} : u \le a \}$. Thật vậy, với $a < b$, trên $\{Q \le a\}$ cả $M(a)$ và $M(b)$ đều bằng 1. Trên $\{Q > a\}$ ta có $M(a) = -F(a)/(1 - F(a))$, và
$$ E[M(b) \mid Q > a] = \frac{1}{1 - F(b)} \Big( \frac{F(b) - F(a)}{1 - F(a)} - F(b) \Big) = -\frac{F(a)}{1 - F(a)} . $$
Ngoài ra $E M(a)^2 = F(a)/(1 - F(a)) = e^a - 1$. Tổng $Z(a) = (C_n(a) - n F(a))/(1 - F(a))$ của $n$ bản sao độc lập là một martingale với $E Z(a)^2 = n (e^a - 1)$. Các số gia của nó trực giao với quá khứ, nên $E(Z(b) - Z(a))^2 = n (e^b - e^a)$ với $a < b$. Cố định $\delta > 0$. Theo @thm:mart-doob-lp với $p = 2$, áp dụng trên các tập hữu hạn điểm của $[a^*, a^* + \delta]$, và theo định lý hội tụ đơn điệu trên các tập ngày càng mịn hơn,
$$ E \sup_{a^* \le a \le a^* + \delta} |Z(a) - Z(a^*)|^2 \le 4 n (e^{a^* + \delta} - e^{a^*}) . $$
Các tập này gồm các điểm hữu tỉ cùng với hai đầu mút. Các quỹ đạo của $Z$ liên tục phải, nên cận trên đúng trên các tập đó là cận trên đúng trên khoảng. Bây giờ
$$ B_n(a) - B_n(a^*) = \frac{(1 - F(a))(Z(a) - Z(a^*)) + (F(a^*) - F(a)) Z(a^*)}{\sqrt n} , $$
và $|F(a) - F(a^*)| \le \delta$ trên khoảng này. Vậy cận trên đúng của $|B_n(a) - B_n(a^*)|$ trên $[a^*, a^* + \delta]$ có mômen cấp hai nhiều nhất bằng $2 \cdot 4 (e^{a^* + \delta} - e^{a^*}) + 2 \delta^2 (e^{a^*} - 1)$, và số này dần tới 0 khi $\delta \to 0$, đều theo $n$. Trên $[a^* - \delta, a^*]$ ta dùng $|Z(a) - Z(a^*)| \le |Z(a) - Z(a^* - \delta)| + |Z(a^*) - Z(a^* - \delta)|$, và cùng lập luận đó cho một cận dần tới 0, với 16 thay cho 4. Cho trước $\varepsilon > 0$, chọn $\delta$ sao cho cả hai cận đều nhỏ hơn $\varepsilon^3/2$. Khi đó theo bất đẳng thức Chebyshev
$$ P\big( |B_n(A_n) - B_n(a^*)| > \varepsilon \big) \le P(|A_n - a^*| > \delta) + \varepsilon , $$
và số hạng thứ nhất dần tới 0. Vậy $B_n(A_n) - B_n(a^*) \to 0$ theo xác suất.

4\. Các thời gian lây nhiễm tại một điểm cố định. Đặt $k_n = \lfloor (z + \mu) n \rfloor$. Các tổng $W_k - k E I$ tạo thành một martingale theo $k$ với các số gia trực giao có phương sai $\operatorname{Var} I$. Theo @thm:mart-doob-lp với $p = 2$, với $\delta > 0$,
$$ E \max_{|k - k_n| \le \delta n} \big| V_n(k) - V_n(k_n) \big|^2 \le 4 \delta \operatorname{Var} I + 16 \delta \operatorname{Var} I = 20 \delta \operatorname{Var} I . $$
Số hạng thứ nhất là giá trị lớn nhất ở phía trên $k_n$. Với giá trị lớn nhất ở phía dưới $k_n$, ta so sánh với giá trị tại $k_n - \lfloor \delta n \rfloor$, như trong bước 3. Theo @thm:epst-lln và $m/n \to \mu$, $|T + m - k_n| \le \delta n$ với một xác suất dần tới 1. Như trong bước 3, $V_n(T + m) - V_n(k_n) \to 0$ theo xác suất.

5\. Giới hạn. Biến $B_n(a^*)$ là một hàm của các ngưỡng, và $V_n(k_n)$ là một hàm của các thời gian lây nhiễm. Hai họ này độc lập theo @cor:epst-final-index, nên $B_n(a^*)$ và $V_n(k_n)$ độc lập. Số đếm $C_n(a^*)$ là một tổng của $n$ biến chỉ báo độc lập có trung bình $z$, nên @thm:chf-clt cho $B_n(a^*) \Rightarrow N(0, z \rho)$. Ngoài ra $V_n(k_n) = \sqrt{k_n/n} \, (W_{k_n} - k_n E I)/\sqrt{k_n} \Rightarrow N(0, (z + \mu) \operatorname{Var} I)$, theo @thm:chf-clt và @thm:wconv-slutsky. Nếu $\operatorname{Var} I = 0$, thì $V_n = 0$. Do tính độc lập, hàm đặc trưng của $\rho \lambda V_n(k_n) + B_n(a^*)$ là tích của hai hàm đặc trưng. Nó hội tụ tới hàm đặc trưng của $N(0, z \rho + \rho^2 \lambda^2 (z + \mu) \operatorname{Var} I)$, nên @thm:chf-levy-continuity cho sự hội tụ theo phân phối tới phân phối chuẩn này. Theo các bước 2 đến 4 và giả thiết về $m_n$,
$$ U_n = \frac{\rho \lambda V_n(k_n) + B_n(a^*) + o_P(1)}{1 - R_0 \rho + o_P(1)} , $$
trong đó $o_P(1)$ dần tới 0 theo xác suất. @thm:wconv-slutsky cho $U_n \Rightarrow N(0, \sigma^2)$.
:::

Hai số hạng của $\sigma^2$ có các nguồn gốc rõ ràng. Số hạng $\rho z$ là phương sai của số đếm các ngưỡng nằm dưới một áp lực cố định. Số hạng $\lambda^2 \rho^2 (z + \mu) \operatorname{Var} I$ đến từ tổng các thời gian lây nhiễm của $(z + \mu) n$ người đã nhiễm. Thừa số $(1 - R_0 \rho)^{-2}$ làm cả hai số hạng lớn lên. Giới hạn $z$ là giao điểm của đường thẳng $y = x$ với đường cong $y = F(R_0 (x + \mu))$. Tại giao điểm, đường thẳng có hệ số góc 1 và đường cong có hệ số góc $R_0 \rho < 1$. Nếu hai hệ số góc gần nhau, một dịch chuyển nhỏ của đường cong làm giao điểm di chuyển xa.

Với $\mu = 0$, công thức này là công thức của Britton và Pardoux [@brittonpardoux2018, Theorem 3.3.2, page 54], những người phát biểu nó cho một ca bệnh đầu tiên, "conditionally upon the event that the epidemic takes off" (với điều kiện là dịch bệnh bùng lên). Họ khai thác "the independence of the two processes" (tính độc lập của hai quá trình), điều "follows from that of the two collections of random variables" (suy ra từ tính độc lập của hai họ biến ngẫu nhiên) $(I_i)$ và $(Q_i)$, và họ dẫn chiếu tới công trình của Scalia-Tomba cho một lập luận đầy đủ hơn. Định lý của ta cần $\mu > 0$, điều này bỏ đi điều kiện về việc dịch bệnh bùng lên.

::: example ex:epst-clt-town (Một thị trấn mười nghìn người)
Cho $n = 10\,000$, $m = 100$, nên $\mu = 0.01$, và $R_0 = 2$ với $E I = 1$. Nghiệm của @eq:epst-final-mu là $z = 0.80347$, nên $n z = 8034.7$, và $\rho = 0.19653$, $1 - R_0 \rho = 0.60694$. Với phân phối hằng số, $\operatorname{Var} I = 0$, và $\sigma^2 = \rho z/(1 - R_0 \rho)^2$, điều này cho độ lệch chuẩn $\sqrt{n \sigma^2} = 65.47$ của $T$. Với phân phối mũ, $\operatorname{Var} I = 1$, và độ lệch chuẩn là $87.74$. Gói này chạy mỗi trường hợp $2\,000$ lần, với bộ sinh PCG và các hạt giống $(10000, 0)$ và $(10000, 1)$. Các trung bình là $8030.6$ và $8029.9$, và các độ lệch chuẩn là $65.67$ và $88.36$.
:::

```go file=examples/C23/stochastic/stochastic.go region=clt
// Variance returns the variance of the normal limit of sqrt(n) (T/n - z), for the rate lambda,
// the law of I, and m/n -> mu.
func Variance(lambda float64, law Law, mu float64) float64 {
    r0 := lambda * law.Mean
    z := Fraction(r0, mu)
    rho := 1 - z
    num := rho*z + lambda*lambda*rho*rho*(z+mu)*law.Var
    return num / ((1 - r0*rho) * (1 - r0*rho))
}
```

::: pitfall pit:epst-clt-fixed-m (Một phân phối chuẩn với ít ca bệnh đầu tiên)
Với một $m$ cố định, quy mô cuối cùng không gần một phân phối chuẩn, vì với xác suất $q^m$ đợt bùng phát là nhỏ. Một phân phối chuẩn khớp với mọi lần chạy của thị trấn của @sec:epst-opening có trung bình gần 391 và không khớp với lần chạy nào. Công thức với $\mu = 0$ chỉ mô tả các đợt bùng phát lớn. Britton và Pardoux phát biểu trường hợp này [@brittonpardoux2018, Theorem 3.3.2, page 54], và chương này không chứng minh nó.
:::

::: check chk:epst-final-size-clt
1. Hãy chứng minh rằng $\sigma^2 \to \infty$ nếu $\mu = 0$ và $R_0 \downarrow 1$. Thừa số nào gây ra điều này?
2. Trong bước 1 của chứng minh, vì sao $C_n(a_{T-1}) \ge T$?
3. Trong @ex:epst-clt-town, độ lệch chuẩn của $T$ với phân phối gamma có tham số hình dạng 2, với $\operatorname{Var} I = 1/2$, là bao nhiêu? Dùng $z = 0.80347$.
:::
