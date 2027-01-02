---
title: Bài tập
source: content/C23-mathematical-biology/05-stochastic-epidemics/exercises.md
source_hash: "a93fe3bd"
translator: agent
reviewed_by: ""
---

::: exercise exr:epst-nobody {level=1}
Cho $R_0 = 2$ và $E I = 1$. Tính xác suất $P_0$ để không ai trong $n$ người dễ nhiễm bị nhiễm, với $m = 1$ và $m = 2$. Làm điều này cho ba phân phối của $I$: phân phối mũ, thời gian hằng số 1, và phân phối gamma có tham số hình dạng 2 với $\varphi(\theta) = (1 + \theta/2)^{-2}$. Vì sao $P_0$ không phụ thuộc vào $n$?
:::

::: exercise exr:epst-q-three {level=1}
Cho $R_0 = 3$ và $m = 1$. Tìm xác suất $q$ của một đợt bùng phát nhỏ trong @thm:epst-threshold cho phân phối mũ và cho một thời gian lây nhiễm hằng số. Với phân phối mũ, hãy giải phương trình bậc hai bằng tay. Với phân phối hằng số, hãy dùng phép lặp $s \mapsto e^{-3(1 - s)}$ bắt đầu từ $s = 0$.
:::

::: exercise exr:epst-sellke-rule {level=1}
Cho $n = 5$, $m = 1$ và $\lambda = 2$. Các ngưỡng đã sắp thứ tự là $0.3$, $0.5$, $0.8$, $1.6$ và $2.5$. Các thời gian lây nhiễm, theo thứ tự bị nhiễm và với người đầu tiên đứng đầu, là $1.0$, $0.5$, $0.75$, $2.0$, $0.25$ và $1.0$.

1. Dùng @cor:epst-final-index để tìm $T$. Các ngưỡng nào thuộc về những người thoát?
2. Đổi thời gian lây nhiễm thứ tư từ $2.0$ thành $0.5$, rồi tìm lại $T$.
:::

::: exercise exr:epst-seir-rates {level=1}
Trong xích SEIR, một người đã nhiễm trước hết ở trạng thái tiềm ẩn, rồi mới đang lây nhiễm. Trạng thái là $(S, E, I)$. Một tiếp xúc gây nhiễm với tốc độ $\lambda S I/n$ và chuyển một người từ $S$ sang $E$. Một người ở trạng thái tiềm ẩn trở thành đang lây nhiễm với tốc độ $\alpha$, và một người đang lây nhiễm bị loại khỏi quá trình lây với tốc độ $\gamma$. Hãy viết xích này thành một xích Markov phụ thuộc mật độ (@def:epst-density-dependent): cho $d$, $L$, $E_n$, các tốc độ $\beta_\ell$ và độ trôi $b$. Phần 2 của @thm:epst-kurtz có áp dụng được không?
:::

::: exercise exr:epst-p0-p1 {level=1}
Cho $\varphi_0 = \varphi(\lambda)$ và $\varphi_1 = \varphi(\lambda (n - 1)/n)$.

1. Dùng các dòng $\ell = 0$ và $\ell = 1$ của @eq:epst-final-law để chứng minh rằng $P_0 = \varphi_0^m$ và $P_1 = n \varphi_1 (\varphi_1^m - \varphi_0^m)$.
2. Kiểm tra giá trị $P_1 = 1/6$ của @ex:epst-household.
3. Cho $m = 1$ và $n \to \infty$. Chứng minh rằng $P_1 \to -\lambda \varphi(\lambda) \varphi'(\lambda)$, và rằng số này là $P(\xi = 0) P(\xi = 1)$ với phân phối số con của @sec:epst-threshold. Vì sao ta dự đoán được tích này?
:::

::: exercise exr:epst-household-list {level=2}
Lấy hộ gia đình của @ex:epst-household với phân phối mũ có trung bình 1 và $\lambda = 2$. Dùng xích Markov của $(S, I)$ ở cuối @sec:epst-sellke, với tốc độ $\lambda s k/n$ cho một ca nhiễm và $k$ cho một sự loại khỏi quá trình lây. Liệt kê mọi đường đi từ $(2, 1)$ tới một trạng thái có $I = 0$, cùng với xác suất của chúng. Tìm $P_0$, $P_1$ và $P_2$ mà không dùng @thm:epst-final-law.
:::

::: exercise exr:epst-reed-frost {level=2}
Cho thời gian lây nhiễm là hằng số $c > 0$. Trong @def:epst-standard, vẽ một mũi tên từ $j$ tới $i$ nếu $w(j, i) < \infty$, nghĩa là nếu $E_{j,i} < c$.

1. Chứng minh rằng một người $i \le n$ bị nhiễm khi và chỉ khi có một đường đi gồm các mũi tên dẫn tới người đó từ một trong $m$ người đầu tiên.
2. Chứng minh rằng các mũi tên có mặt một cách độc lập, mỗi mũi tên với xác suất $p = 1 - e^{-\lambda c/n}$. Suy ra rằng $T$ có phân phối của quy mô cuối cùng trong mô hình Reed-Frost của @def:brp-reed-frost, với $m$ người ở thế hệ 0 và $T$ được đếm không kể họ.
3. Gọi những người ở khoảng cách $g$ tới những người đầu tiên trong đồ thị các mũi tên là tầng $g$. Chứng minh rằng cỡ của các tầng có phân phối của cỡ các thế hệ Reed-Frost.
4. Người gây nhiễm cho $i$ là người tới $i$ đầu tiên theo thời gian. Hãy cho một ví dụ trong đó $i$ và người gây nhiễm cho $i$ cùng ở tầng 1. Như vậy chuỗi các ca nhiễm theo thời gian không phải là chuỗi Reed-Frost.
:::

::: exercise exr:epst-latent {level=2}
Thay đổi @def:epst-standard như sau. Mỗi người $j$ có một thời gian tiềm ẩn $\Lambda^{(j)} \ge 0$, rồi sau đó là thời gian lây nhiễm $I^{(j)}$. Các cặp $(\Lambda^{(j)}, I^{(j)})$ độc lập, có phân phối đồng thời bất kỳ sao cho $I^{(j)}$ có phân phối $L$, và độc lập với các quá trình Poisson. Cho $w(j, i)$ là điểm đầu tiên của $\Pi_{j,i}$ trong $[\Lambda^{(j)}, \Lambda^{(j)} + I^{(j)})$, hoặc $\infty$ nếu không có điểm nào. Chứng minh rằng quy mô cuối cùng có cùng phân phối như khi không có thời gian tiềm ẩn. Gợi ý: vẽ các mũi tên như trong @exr:epst-reed-frost, và tìm phân phối của chúng khi biết mọi cặp.
:::

::: exercise exr:epst-monotone {level=2}
Cho $T(\lambda)$ là quy mô cuối cùng với tốc độ $\lambda$, khi $n$, $m$ và $L$ cố định. Dùng các ngưỡng và các thời gian lây nhiễm của @cor:epst-final-index cho mọi $\lambda$ cùng một lúc để chứng minh rằng $P(T(\lambda) \ge k) \le P(T(\lambda') \ge k)$ với $\lambda < \lambda'$ và mọi $k$.
:::

::: exercise exr:epst-float {level=2 compute=true}
Giải @eq:epst-final-law bằng số dấu phẩy động độ chính xác kép với $m = 1$, $R_0 = 2$ và phân phối mũ có trung bình 1, cho $n = 5, 6, 7, \dots$. Với mỗi $n$, hãy kiểm tra rằng tổng các số bằng 1 với sai lệch trong phạm vi $10^{-6}$ và rằng không số nào nhỏ hơn $-10^{-9}$. Tìm $n$ đầu tiên mà một phép kiểm tra thất bại, và số nhỏ nhất với $n$ này. So sánh với các phân số chính xác của hàm `ExactLaw`.
:::

::: exercise exr:epst-travellers {level=2}
Năm người du lịch đã nhiễm tới một thị trấn lớn, nơi không ai có miễn dịch, với $R_0 = 1.5$. Dùng @thm:epst-threshold với $m = 5$ để tìm xác suất không có đợt bùng phát lớn nào theo sau, cho phân phối mũ và cho một thời gian lây nhiễm hằng số. Với mỗi phân phối, cần bao nhiêu người du lịch để xác suất này nhỏ hơn 1 phần trăm?
:::

::: exercise exr:epst-variance-limit {level=2}
Cho $r^2 = \operatorname{Var} I/(E I)^2$, và cho $\sigma^2(\mu)$ là phương sai trong @eq:epst-clt-variance với một $R_0 > 1$ cố định.

1. Chứng minh rằng khi $\mu \to 0$, $\sigma^2(\mu) \to z \rho (1 + R_0^2 \rho r^2)/(1 - R_0 \rho)^2$, trong đó bây giờ $z$ là nghiệm của $1 - z = e^{-R_0 z}$ và $\rho = 1 - z$.
2. Chứng minh rằng giới hạn trong phần 1, nhân với $R_0 - 1$, dần tới $2(1 + r^2)$ khi $R_0 \downarrow 1$. Số này bằng 4 với phân phối mũ và bằng 2 với phân phối hằng số. Dùng @exr:sirm-near-one.
3. Với một $\mu > 0$ cố định, chứng minh rằng $\sigma^2$ vẫn bị chặn khi $R_0 \downarrow 1$. Vì sao giới hạn $\mu \to 0$ phải lấy trước trong phần 2?
:::

::: exercise exr:epst-critical-mean {level=3}
Cho $R_0 = 1$, $m = 1$, và phân phối mũ có trung bình 1, nên $\lambda = 1$.

1. Chứng minh rằng phân phối số con là phân phối hình học, $P(\xi = j) = 2^{-j-1}$, và dùng @prop:brp-dwass để chứng minh rằng tổng số con cháu có $P(N = j) = \binom{2j - 2}{j - 1}/(j \, 2^{2j-1})$.
2. Chứng minh rằng $E N = \infty$.
3. Chứng minh rằng $T_n$ hội tụ theo phân phối tới $N - 1$ và rằng $E T_n \to \infty$.
4. Các phân số chính xác cho $E T_n = 2.9043$, $3.9485$ và $5.2878$ với $n = 25$, $50$ và $100$, và $P(T_n \le 10) = 0.8992$, $0.8628$ và $0.8467$. Tính giới hạn của $P(T_n \le 10)$. Giải thích vì sao các xác suất có thể ổn định trong khi các giá trị trung bình tăng.
5. Phân phối nào thay cho phân phối trong phần 1 khi thời gian lây nhiễm là hằng số?
:::

::: exercise exr:epst-kurtz-competitors {level=3}
Hai loài cạnh tranh như trong @eq:lvco-competition. Xích $(X, Y)$ trên $\mathbb{Z}^2_{\ge 0}$ có các lần sinh của $X$ với tốc độ $X$, các lần chết của $X$ với tốc độ $X (X + a Y)/n$, các lần sinh của $Y$ với tốc độ $\rho Y$, và các lần chết của $Y$ với tốc độ $\rho Y (Y + b X)/n$. Ở đây $\rho$ là số của @sec:lvco-two-competitors, không phải $1 - z$.

1. Viết nó thành một xích Markov phụ thuộc mật độ, và chứng minh rằng độ trôi của nó là vế phải của @eq:lvco-competition.
2. Cho $X(0)/n \to x_0 > 0$ và $Y(0)/n \to y_0 > 0$. Chứng minh rằng phần 1 của @thm:epst-kurtz áp dụng được trên mỗi khoảng $[0, t_1]$. Vì sao phần 2 không áp dụng được?
3. Chứng minh rằng $(0, 0)$ là trạng thái hấp thụ và rằng xích tới được trạng thái đó từ mọi trạng thái với một xác suất dương. Vì sao điều này không mâu thuẫn với phần 2 của bài tập?
:::

::: exercise exr:epst-sis-from-n {level=3}
Cho $0 < \lambda < 1$ trong xích SIS, và cho $H_n = 1 + 1/2 + \dots + 1/n$. Dùng @prop:epst-sis-exact để chứng minh rằng $H_n \le E_n \tau_n \le H_n/(1 - \lambda)$. Gợi ý: chứng minh rằng $D_i \ge 1/i$, và chặn số hạng thứ $j$ của $D_i$ bởi $\lambda^{j - i}/j$.
:::

::: exercise exr:epst-sis-quasi {level=3}
Cho $Q_T$ là ma trận các tốc độ của xích SIS giữa các trạng thái $1, \dots, n$, với đường chéo lấy từ xích đầy đủ. Giả sử một vectơ xác suất $\pi$ trên $\{1, \dots, n\}$ và một số $\theta$ thỏa mãn $\pi Q_T = -\theta \pi$.

1. Chứng minh rằng khi bắt đầu với phân phối $\pi$, ta có $P_\pi(I(t) = j, \ \tau_n > t) = e^{-\theta t} \pi_j$.
2. Suy ra rằng $P_\pi(\tau_n > t) = e^{-\theta t}$ và $P_\pi(I(t) = j \mid \tau_n > t) = \pi_j$.
3. Cộng các phương trình $\pi Q_T = -\theta \pi$ theo mọi trạng thái, và chứng minh rằng $\theta = \pi_1$. Vậy $E_\pi \tau_n = 1/\pi_1$.
:::

::: exercise exr:epst-max-peak {level=3}
Lấy xích SIR của @ex:epst-sir-kurtz với $S(0)/n \to s_0$ và $I(0)/n \to i_0$, trong đó $s_0, i_0 > 0$, $s_0 + i_0 \le 1$ và $\lambda s_0 > 1$. Cho $M_n = \max_{t \ge 0} I(t)/n$. Chứng minh rằng $M_n \to i_{\max}$ theo xác suất, trong đó $i_{\max}$ là đỉnh @eq:sirm-peak với $R_0 = \lambda$. Gợi ý: để có cận trên, hãy chọn $t_1$ sau đỉnh sao cho $i(t_1)$ nhỏ. Sau $t_1$, tỉ phần $S/n$ vẫn nằm dưới $1/\lambda$, và trong xích nhảy, $I$ tăng với một xác suất nhỏ hơn $1/2$.
:::

::: exercise exr:epst-lean-choose {level=2 lean=true}
Đếm các cặp tập $\mathcal I \subset \mathcal S \subset \{1, \dots, n\}$ có $k$ và $\ell$ phần tử theo hai cách, để chứng minh rằng $\binom{n}{k} \binom{n - k}{\ell - k} = \binom{n}{\ell} \binom{\ell}{k}$ với $k \le \ell$. Đây là phép đếm trong phần 4 của chứng minh @thm:epst-final-law, lấy tổng theo các tập $\mathcal I$. Hãy chứng minh đẳng thức này trong Lean, với Mathlib. Dùng `Nat.choose_mul`.
:::

## Cùng thảo luận

- Khả năng có một đợt bùng phát lớn phụ thuộc vào toàn bộ phân phối của thời gian lây nhiễm, nhưng quy mô của một đợt bùng phát lớn chỉ phụ thuộc vào $R_0$. Điều này có ý nghĩa gì với một cơ quan y tế biết rõ $R_0$ nhưng biết kém phân phối của $I$?
- Một mô hình dự báo một con số cho một dịch bệnh mới. Bạn sẽ yêu cầu hai con số nào thay vào đó, và vì sao?
- Trong xích SIS, sự lây nhiễm luôn biến mất, nhưng thời gian đến lúc đó có thể dài hơn tuổi của vũ trụ. Theo nghĩa nào một bệnh như vậy là lưu hành địa phương?
- Các chứng minh trong chương này dùng giả thiết trộn lẫn đồng đều. Chứng minh nào sẽ còn đứng vững trong một thị trấn gồm các hộ gia đình, và chứng minh nào sẽ không?
