---
title: "Định lý Donsker cho các lớp"
source: content/P7-mathematical-statistics/07-empirical-processes/04-dnkc-donsker.md
source_hash: "f3c979ac"
translator: agent
reviewed_by: ""
---

Bây giờ ta đưa ra giới hạn của $G_n$ trên một lớp $\mathcal{F}$, và một điều kiện về số phủ.

## Cầu của một phân phối

Cho $\mathcal{F}$ có một hàm bao $F$ với $P F^2 < \infty$. Theo định lý giới hạn trung tâm cho vectơ (@thm:lind-multivariate), các giới hạn tại $f_1, \ldots, f_k$ có phân phối chuẩn đồng thời với các hiệp phương sai $P f_i f_j - P f_i \, P f_j$. Một **cầu Brown theo P** (cầu $P$) là một [[gaussian-process|quá trình Gauss]] $(G_P f)_{f \in \mathcal{F}}$ có kỳ vọng $0$ và hàm hiệp phương sai
$$ \operatorname{Cov}(G_P f, G_P g) = P f g - P f \, P g . $$ {#eq:dnkc-bridge}

::: definition def:dnkc-donsker (Lớp Donsker) {lean="none: Mathlib không có loại hội tụ yếu này"}
Cho $\mathcal{F}$ thỏa mãn quy tắc về cận trên đúng, với một hàm bao $F$ có $P F^2 < \infty$. Lớp này là một **lớp Donsker** đối với $P$ nếu $G_n \Rightarrow G_P$ trong $\ell^\infty(\mathcal{F})$ với một cầu Brown $G_P$ theo $P$ có mọi quỹ đạo thuộc $UC_\rho(\mathcal{F})$, trong đó $\rho$ là một khoảng cách mà đối với nó $\mathcal{F}$ hoàn toàn bị chặn.
:::

Nếu $P$ là phân phối đều trên $[0, 1]$ và $\mathcal{F}$ gồm các nửa đường thẳng $\mathbf{1}_{(-\infty, t]}$ thì cầu Brown theo $P$ là cầu Brown $B$ trên $[0, 1]$ (@exr:dnkc-bridge-covariance).

Đặt $H(\varepsilon) = \sup_Q \ln N(\mathcal{F}, L_2(Q), \varepsilon \lVert F \rVert_{Q,2})$, trong đó $Q$ chạy qua các phân phối có giá hữu hạn và có $\lVert F \rVert_{Q,2} > 0$ (nếu không có $Q$ nào như vậy, đặt $H = 0$). Đặt $J(a) = \int_0^a \sqrt{H(\varepsilon)} \, d\varepsilon$. Lớp này thỏa mãn **điều kiện entropy đều** nếu
$$ J(1) = \int_0^1 \sqrt{H(\varepsilon)} \, d\varepsilon < \infty . $$ {#eq:dnkc-entropy}
Vì $H$ là hàm không tăng, khi đó $H$ hữu hạn với mọi $\varepsilon > 0$. Hai phần tử của lớp khác nhau nhiều nhất là $2F$, nên $H(\varepsilon) = 0$ với $\varepsilon > 2$. Do đó $J(a) \le J(1) + \sqrt{H(1)} \le 2 J(1)$ với mọi $a$: tích phân đến vô cùng cũng hữu hạn.

## Độ lớn của các thay đổi

::: lemma lem:dnkc-maximal (Các thay đổi trên một tập các cặp) {lean="none: kết quả này dựa trên phương pháp xâu chuỗi"}
Giả sử $P F^2 < \infty$ và @eq:dnkc-entropy đúng. Cho $\mathcal{A} \subseteq \mathcal{F} \times \mathcal{F}$ là một tập khác rỗng gồm các cặp mà các hiệu $f - g$ thỏa mãn quy tắc về cận trên đúng, và đặt $\theta_n = \sup_{\mathcal{A}} \lVert f - g \rVert_{P_n, 2}$. Khi đó
$$ E \sup_{(f, g) \in \mathcal{A}} \lvert G_n (f - g) \rvert \le 52 \, E \Big[ \lVert F \rVert_{P_n, 2} \, J \Big( \frac{\theta_n}{\lVert F \rVert_{P_n, 2}} \Big) \Big] , $$ {#eq:dnkc-maximal}
trong đó biểu thức trong dấu ngoặc bằng $0$ nếu $\lVert F \rVert_{P_n, 2} = 0$. Nếu $\lvert f - g \rvert \le a F$ với mọi cặp trong $\mathcal{A}$ thì vế phải không vượt quá $52 \, J(a) \lVert F \rVert_{P,2}$.
:::

::: proof
Theo @thm:vcu-symmetrization, vế trái không vượt quá $2 \, E \sup_{\mathcal{A}} \lvert Z_f - Z_g \rvert$ với $Z_f = n^{-1/2} \sum_i \varepsilon_i f(X_i)$ và các dấu ngẫu nhiên $\varepsilon_i$. Giữ cố định mẫu. Theo @ex:chn-processes, quá trình $Z$ thỏa mãn @eq:chn-exponential đối với khoảng cách $\lVert f - g \rVert_{P_n, 2}$, và các quỹ đạo của quá trình này liên tục đối với khoảng cách đó. Mọi cặp của $\mathcal{A}$ có khoảng cách nhỏ hơn $\delta$ với mỗi $\delta > \theta_n$. Phân phối $P_n$ có giá hữu hạn, nên đối với kỳ vọng theo các dấu, @thm:chn-continuity cho
$$ E_\varepsilon \sup_{\mathcal{A}} \lvert Z_f - Z_g \rvert \le 26 \int_0^\delta \sqrt{\ln N(\mathcal{F}, L_2(P_n), \varepsilon)} \, d\varepsilon \le 26 \, \lVert F \rVert_{P_n, 2} \, J \Big( \frac{\delta}{\lVert F \rVert_{P_n, 2}} \Big) . $$
Bước cuối đặt $\varepsilon = u \lVert F \rVert_{P_n, 2}$. Cho $\delta \to \theta_n$, rồi lấy kỳ vọng theo mẫu. Nếu $\lvert f - g \rvert \le a F$ thì $\theta_n \le a \lVert F \rVert_{P_n, 2}$, và $E \lVert F \rVert_{P_n, 2} \le \lVert F \rVert_{P, 2}$ theo bất đẳng thức Cauchy-Schwarz.
:::

Nếu ta thêm hàm $0$ vào $\mathcal{F}$ thì $H$ tăng nhiều nhất là $\ln 2$. Các cặp $(f, 0)$ có $\lvert f - 0 \rvert \le F$, nên với mọi $n$
$$ E \lVert G_n \rVert_{\mathcal{F}} \le 52 \, \big( J(1) + 1 \big) \lVert F \rVert_{P, 2} . $$ {#eq:dnkc-size}

## Định lý

::: theorem thm:dnkc-donsker (Định lý Donsker cho các lớp) {lean="none: kết quả này dựa trên phương pháp xâu chuỗi"}
Cho $\mathcal{F}$ thỏa mãn quy tắc về cận trên đúng, với một hàm bao $F$ có $P F^2 < \infty$, và giả sử $\mathcal{F}$ thỏa mãn điều kiện entropy đều @eq:dnkc-entropy. Khi đó $\mathcal{F}$ là một lớp Donsker đối với $P$, và các quỹ đạo của $G_P$ liên tục đều đối với khoảng cách $\rho(f, g) = \lVert f - g \rVert_{P, 2}$.
:::

Chứng minh gồm bốn bước:

1. Lớp này hoàn toàn bị chặn đối với $\rho$, vì một mẫu là một phân phối có giá hữu hạn.
2. Theo bổ đề, các thay đổi của $G_n$ là nhỏ nếu các khoảng cách trong mẫu là nhỏ.
3. Các khoảng cách này gần với các khoảng cách thật, vì các bình phương $(f - g)^2$ tạo thành một lớp Glivenko-Cantelli.
4. Vậy $G_n$ đồng liên tục tiệm cận, và tiêu chuẩn hội tụ yếu cho ta giới hạn.

::: proof
Nếu $P F^2 = 0$ thì $G_n = 0$ hầu chắc chắn. Vậy ta giả sử $P F^2 > 0$.

*Bước 1.* Giả sử $f_1, \ldots, f_m \in \mathcal{F}$ có các khoảng cách $\rho(f_i, f_j) \ge 3 \varepsilon \lVert F \rVert_{P,2}$ với $i \ne j$. Theo luật mạnh số lớn cho hữu hạn hàm $(f_i - f_j)^2$ và $F^2$, có một số $n$ và một mẫu với $\lVert f_i - f_j \rVert_{P_n, 2} \ge 2 \varepsilon \lVert F \rVert_{P_n, 2} > 0$ với mọi $i \ne j$. Theo @prop:rmn-packing, $m \le N(\mathcal{F}, L_2(P_n), \varepsilon \lVert F \rVert_{P_n, 2}) \le e^{H(\varepsilon)}$. Cũng theo mệnh đề này, áp dụng cho $\rho$
$$ N \big( \mathcal{F}, L_2(P), 3 \varepsilon \lVert F \rVert_{P,2} \big) \le e^{H(\varepsilon)} < \infty . $$ {#eq:dnkc-total}

*Bước 2.* Với $\delta > 0$, cho $\mathcal{A}_\delta$ gồm các cặp có $\rho(f, g) < \delta$. Các hiệu của chúng thỏa mãn quy tắc về cận trên đúng, như Mục 7.2 đã chỉ ra. Đặt $a_n = \theta_n / \lVert F \rVert_{P_n, 2}$, và $a_n = 0$ nếu $\lVert F \rVert_{P_n, 2} = 0$; trong trường hợp thứ hai, cận trên đúng bằng $0$. Theo @lem:dnkc-maximal và bất đẳng thức Cauchy-Schwarz
$$ E \sup_{\mathcal{A}_\delta} \lvert G_n (f - g) \rvert \le 52 \, \lVert F \rVert_{P, 2} \, \big( E J(a_n)^2 \big)^{1/2} . $$

*Bước 3.* Gọi $\mathcal{H}$ là lớp gồm mọi hàm $(f - g)^2$ với $f, g \in \mathcal{F}$. Hàm bao $4 F^2$ của lớp này có kỳ vọng hữu hạn. Với $f, g, f', g' \in \mathcal{F}$
$$ \lvert (f - g)^2 - (f' - g')^2 \rvert \le 4 F \, \big( \lvert f - f' \rvert + \lvert g - g' \rvert \big) . $$
Cho $Q$ có giá hữu hạn và $Q F^2 > 0$, và gọi $R$ là phân phối có mật độ $F^2 / Q F^2$ đối với $Q$. Khi đó $\lVert F h \rVert_{Q,2} = (Q F^2)^{1/2} \lVert h \rVert_{R,2}$ với mọi $h$. Gọi $f'$ và $g'$ là các tâm gần $f$ và $g$ nhất trong một lưới của $\mathcal{F}$ với bán kính $\varepsilon \lVert F \rVert_{R,2}$ trong $L_2(R)$. Khi đó
$$ \lVert (f - g)^2 - (f' - g')^2 \rVert_{Q,2} \le 4 \cdot 2 \varepsilon \, (Q F^2)^{1/2} \lVert F \rVert_{R,2} = 2 \varepsilon \, \lVert 4 F^2 \rVert_{Q,2} . $$
Vậy $N(\mathcal{H}, L_2(Q), 2 \varepsilon \lVert 4F^2 \rVert_{Q,2}) \le e^{2 H(\varepsilon)}$ với mọi $Q$. Theo @thm:dnkc-gc-vc, $\mathcal{H}$ là một lớp Glivenko-Cantelli. Đây là chỗ ta dùng $P F^2 < \infty$. Vậy $\limsup_n \theta_n^2 \le \delta^2$ hầu chắc chắn. Ta cũng có $\lVert F \rVert_{P_n, 2} \to \lVert F \rVert_{P, 2}$. Hàm $J$ liên tục, bị chặn và không giảm, nên theo định lý hội tụ trội
$$ \limsup_n E \sup_{\mathcal{A}_\delta} \lvert G_n (f - g) \rvert \le 52 \, \lVert F \rVert_{P, 2} \, J \Big( \frac{\delta}{\lVert F \rVert_{P,2}} \Big) . $$ {#eq:dnkc-modulus}

*Bước 4.* Vế phải tiến tới $0$ khi $\delta \to 0$. Vậy theo bất đẳng thức Markov, $G_n$ đồng liên tục tiệm cận đối với $\rho$. Theo @thm:lind-multivariate, mọi vectơ hội tụ đến các vectơ của một cầu Brown theo $P$. Cùng với bước 1, lớp này thỏa mãn cả hai giả thiết của @thm:dnkc-criterion.
:::

Cầu này có một bản sửa đổi liên tục ngay cả đối với khoảng cách của chính nó $\sigma(f, g) = (\operatorname{Var} (G_P f - G_P g))^{1/2} \le \rho(f, g)$. Theo @eq:dnkc-total, tích phân entropy đối với $\sigma$ không vượt quá $6 \lVert F \rVert_{P,2} J(1)$, và ta áp dụng được @thm:chn-continuity.

::: corollary cor:dnkc-vc-donsker (Các lớp có số chiều hữu hạn) {lean="none: kết quả này dựa trên phương pháp xâu chuỗi"}
Cho $\mathcal{F}$ thỏa mãn quy tắc về cận trên đúng, giả sử các phần dưới đồ thị của lớp này có số chiều VC hữu hạn, và giả sử $P F^2 < \infty$. Khi đó $\mathcal{F}$ là một lớp Donsker đối với $P$.
:::

::: proof
Với số chiều $d \ge 1$, @prop:dnkc-vc-subgraph cho $H(\varepsilon) \le 7 d \ln(4/\varepsilon)$ khi $\varepsilon < 1$. Căn bậc hai của vế phải khả tích trên $(0, 1)$. Số chiều $0$ có nghĩa là lớp chỉ có một hàm.
:::

::: example ex:dnkc-empirical-df (Hàm phân phối thực nghiệm)
Các nửa đường thẳng có số chiều VC là $1$ và hàm bao $1$. Với dữ liệu đều trên $[0, 1]$ có hàm phân phối thực nghiệm $U_n$, hệ quả trên cho $\sqrt n \, (U_n(t) - t) \Rightarrow B$ trong $\ell^\infty([0, 1])$. Các quỹ đạo của $B$ liên tục, vì ở đây $\rho(s, t) = \sqrt{\lvert s - t \rvert}$. Bây giờ cho $F$ là một hàm phân phối tùy ý. Hệ quả cũng đúng với phân phối $P$ có hàm phân phối $F$, nên $\sqrt n \, (F_n - F) \Rightarrow G_P$ trong $\ell^\infty(\mathbb{R})$. Hiệp phương sai của $G_P$ là $F(\min(s, t)) - F(s) F(t)$, và đây cũng là hiệp phương sai của $B \circ F$. Cả hai quá trình có các quỹ đạo liên tục đều đối với khoảng cách $\rho(s, t) = \lvert F(s) - F(t) \rvert^{1/2}$, nên chúng có cùng phân phối. Do đó
$$ \sqrt n \, (F_n - F) \Rightarrow B \circ F \quad \text{trong } \ell^\infty(\mathbb{R}) \text{ với mọi } F . $$ {#eq:dnkc-donsker-line}
@fig:dnkc-process cho thấy một số quỹ đạo.
:::

::: figure fig:dnkc-process {fig=p7-dnkc-process width=1.0 panels=4}
Các quỹ đạo của $\sqrt n \, (U_n(t) - t)$ với dữ liệu đều, tất cả có cùng một thang đo theo chiều dọc. (a) $n = 10$. (b) $n = 100$. (c) $n = 1000$. (d) Một quỹ đạo của cầu Brown $B$, được tính tại $1000$ điểm.
:::

Từ các ngoặc, ta có một định lý thứ hai cùng loại, nhưng chỉ với một phân phối $P$.

::: theorem thm:dnkc-ossiander (Định lý Donsker với các ngoặc, phát biểu mà không chứng minh) {lean="none: Mathlib không có loại hội tụ yếu này"}
Cho $\mathcal{F}$ thỏa mãn quy tắc về cận trên đúng, với một hàm bao $F$ có $P F^2 < \infty$. Nếu
$$ \int_0^1 \sqrt{\ln N_{[\,]}(\mathcal{F}, L_2(P), \varepsilon)} \, d\varepsilon < \infty , $$ {#eq:dnkc-ossiander}
thì $\mathcal{F}$ là một lớp Donsker đối với $P$.
:::

Đây là một định lý của Ossiander [@ossiander1987]. Không có chứng minh nào ở đây dùng định lý này.

::: check chk:dnkc-donsker
1. Chỉ ra rằng $G_P$ và cầu $G_P$ trên lớp $\{f + c : f \in \mathcal{F}\}$ có cùng hiệp phương sai, với một hằng số $c$.
2. Ở bước nào, chứng minh dùng các số phủ đối với một phân phối khác $P$ và $P_n$?
3. Lớp gồm mọi hình chữ nhật trong mặt phẳng có các cạnh song song với các trục có phải là một lớp Donsker đối với mọi $P$ không?
:::
