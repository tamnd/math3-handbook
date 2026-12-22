---
title: Hội tụ theo phân phối
source: content/P1-probability/11-central-limit-theorem/02-clt-distribution.md
source_hash: "d527be63"
translator: agent
reviewed_by: ""
---

Định lý giới hạn trung tâm là một khẳng định về hội tụ theo phân phối (@def:convergence-in-distribution). Nhắc lại định nghĩa: $X_n \xrightarrow{d} X$ khi $F_{X_n}(x) \to F_X(x)$ tại mọi điểm $x$ mà $F_X$ liên tục. Các biến không cần sống trên cùng một không gian xác suất, vì chỉ các hàm phân phối của chúng tham gia. Mục này gom lại các sự kiện về kiểu hội tụ này mà phần còn lại của chương dùng đến.

## Vì sao chỉ các điểm liên tục

Các hằng $X_n = \frac1n$ hội tụ về 0, nhưng $F_{X_n}(0) = 0$ với mọi $n$, trong khi giới hạn có $F(0) = 1$. Một dãy hàm phân phối có thể hội tụ tại mọi điểm trừ các bước nhảy của giới hạn, và định nghĩa phải cho phép điều này. Với định lý giới hạn trung tâm, giới hạn $\Phi$ liên tục, nên điều kiện đúng tại mọi $x$. Nhưng các phân phối của các $Z_n$ có thể có bước nhảy riêng, như với tổng các lần tung đồng xu. Ví dụ tiếp theo có một dãy rời rạc với giới hạn liên tục.

::: example ex:clt-geometric-exponential (Thời gian chờ hình học trở thành mũ)
Cho $\lambda > 0$. Với $n > \lambda$, cho $G_n$ có phân phối hình học với xác suất thành công $p_n = \frac{\lambda}{n}$ (@def:geometric), nên $\mathbb{P}(G_n > k) = (1 - p_n)^k$ với $k = 0, 1, 2, \ldots$. Hãy nghĩ đến một phép thử trong mỗi bước thời gian dài $\frac1n$. Thời gian chờ theo thời gian thực là $T_n = \frac{G_n}{n}$. Với $x \ge 0$,
$$ \mathbb{P}(T_n > x) = \mathbb{P}(G_n > nx) = \Big(1 - \frac{\lambda}{n}\Big)^{\lfloor nx \rfloor} . $$
Số mũ là $nx - \theta$ với $0 \le \theta < 1$. Thừa số $(1 - \frac{\lambda}{n})^{-\theta}$ tiến về 1, và $(1 - \frac{\lambda}{n})^{nx} \to e^{-\lambda x}$ theo @prop:elem-exp-limit. Vậy $\mathbb{P}(T_n \le x) \to 1 - e^{-\lambda x}$ với mọi $x$, và $T_n$ hội tụ theo phân phối đến một biến mũ với cường độ $\lambda$ (@prop:exponential-geometric-limit). Mỗi $T_n$ là rời rạc, nhưng giới hạn có mật độ.
:::

::: example ex:clt-maximum (Thời gian chờ lớn nhất trong nhiều thời gian chờ)
Cho $X_1, X_2, \ldots$ là i.i.d. có phân phối mũ với cường độ 1, và đặt $M_n = \max(X_1, \ldots, X_n)$. Giá trị lớn nhất không vượt quá $x$ khi mọi $X_i$ đều như vậy, nên $\mathbb{P}(M_n \le x) = (1 - e^{-x})^n$ với $x \ge 0$. Giá trị lớn nhất tăng như $\ln n$. Hãy dịch nó: với mọi số thực $x$ và mọi $n > e^{-x}$,
$$ \mathbb{P}(M_n - \ln n \le x) = \Big(1 - \frac{e^{-x}}{n}\Big)^n \to \exp(-e^{-x}) . $$
Giới hạn $G(x) = \exp(-e^{-x})$ liên tục và tăng từ 0 đến 1, nên nó là một hàm phân phối. Đó là **phân phối Gumbel**. Ở đây phép định tâm đúng là $\ln n$, và không cần đổi thang. Tổng các $X_i$ cần phép định tâm $n$ và phép đổi thang $\sqrt n$. Mỗi bài toán có cách chuẩn hóa riêng, và phân phối giới hạn phụ thuộc vào nó.
:::

## Hội tụ đều

Hội tụ từng điểm của các hàm thường là yếu. Với các hàm phân phối có giới hạn liên tục, nó tự động là đều. Pólya chứng minh điều này năm 1920, trong bài báo đặt tên cho định lý giới hạn trung tâm [@polya1920].

::: proposition prop:clt-polya (Định lý Pólya)
Cho $F_1, F_2, \ldots$ và $F$ là các hàm phân phối. Giả sử $F$ liên tục và $F_n(x) \to F(x)$ với mọi số thực $x$. Khi đó
$$ \sup_{x \in \mathbb{R}} |F_n(x) - F(x)| \to 0 . $$
:::

::: proof
Cho $k \ge 1$ là một số nguyên. Vì $F$ liên tục và tăng từ 0 đến 1, định lý giá trị trung gian (@thm:intermediate-value) cho các điểm $x_1 \le x_2 \le \cdots \le x_{k-1}$ với $F(x_j) = \frac{j}{k}$. Đặt $x_0 = -\infty$ và $x_k = +\infty$, với các quy ước $F_n(-\infty) = F(-\infty) = 0$ và $F_n(+\infty) = F(+\infty) = 1$.

Mỗi số thực $x$ nằm trong một khoảng $[x_j, x_{j+1}]$. Cả $F_n$ và $F$ đều tăng, nên
$$ F_n(x) - F(x) \le F_n(x_{j+1}) - F(x_j) = F_n(x_{j+1}) - F(x_{j+1}) + \frac1k , $$
$$ F_n(x) - F(x) \ge F_n(x_j) - F(x_{j+1}) = F_n(x_j) - F(x_j) - \frac1k . $$
Đặt $m_n = \max_{0 \le j \le k} |F_n(x_j) - F(x_j)|$. Hai dòng trên cho $|F_n(x) - F(x)| \le m_n + \frac1k$ với mọi $x$. Giá trị lớn nhất $m_n$ lấy trên một tập hữu hạn điểm, và mỗi số hạng tiến về 0, nên $m_n \to 0$. Do đó $\sup_x |F_n(x) - F(x)| \le \frac2k$ với mọi $n$ đủ lớn. Vì $k$ tùy ý, cận trên đúng tiến về 0.
:::

::: lean prop:clt-polya
:::

Với định lý giới hạn trung tâm, điều này có nghĩa là $|\mathbb{P}(Z_n \le x) - \Phi(x)|$ trở nên nhỏ cùng lúc với mọi $x$. Vậy $\mathbb{P}(a < Z_n \le b) \to \Phi(b) - \Phi(a)$ ngay cả khi $a$ và $b$ thay đổi theo $n$. Xấp xỉ chuẩn @eq:clt-approx dùng điều này. @sec:clt-berry-esseen cho một tốc độ cho cận trên đúng.

@fig:clt-cdf cho thấy cận trên đúng với tổng các lần tung đồng xu. Hình bậc thang cách xa $\Phi$ tại các bước nhảy của nó. Bước nhảy lớn nhất ở 0, nơi $\mathbb{P}(S_n = 0) \approx \sqrt{\frac{2}{\pi n}}$ với $n$ chẵn. Do đó khoảng cách ít nhất khoảng $\frac{0.4}{\sqrt n}$, và nó không thể giảm nhanh hơn $\frac{1}{\sqrt n}$.

::: figure fig:clt-cdf {fig=p1-clt-cdf width=1}
Hàm phân phối của $Z_n = \frac{S_n}{\sqrt n}$, trong đó $S_n$ là tổng của $n$ dấu $\pm 1$ độc lập với các xác suất $\frac12$, với $n = 4, 16, 64$, cùng $\Phi$ (nét đứt). Các khoảng cách lớn nhất đến $\Phi$ là $0.1875$, $0.098$ và $0.050$. Mỗi khoảng cách nằm ở bước nhảy tại 0, và bằng một nửa bước nhảy đó, $\frac12 \mathbb{P}(S_n = 0)$.
:::

## Phép biến đổi affine

Ta thường biết giới hạn của một dãy và muốn giới hạn của một dãy đã đổi thang. Chẳng hạn, định lý cho $Z_n$ cho phân phối của $\overline{X}_n$ với $n$ lớn, và @sec:clt-general dùng một phép đổi thang với thừa số thay đổi theo $n$. Quy tắc đúng như ta chờ đợi, với một sự kiện về hàm phân phối trong chứng minh.

Một hàm phân phối $F$ có nhiều nhất đếm được bước nhảy. Thật vậy, các bước nhảy là các phần rời nhau của $[0, 1]$, nên với mỗi $k$ có nhiều nhất $k$ bước nhảy có độ lớn lớn hơn $\frac1k$. Do đó các điểm liên tục của $F$ trù mật: mỗi khoảng chứa một điểm như vậy.

::: proposition prop:clt-affine (Phép biến đổi affine giữ hội tụ theo phân phối)
Cho $Z_n \xrightarrow{d} Z$. Cho $a_n \to a$ và $b_n \to b$ là các số thực với $a_n > 0$ và $a > 0$. Khi đó $a_n Z_n + b_n \xrightarrow{d} aZ + b$.
:::

::: proof
Cho $F_n$ và $F$ là các hàm phân phối của $Z_n$ và $Z$. Khi đó $\mathbb{P}(a_n Z_n + b_n \le y) = F_n(y_n)$ với $y_n = \frac{y - b_n}{a_n}$, và $\mathbb{P}(aZ + b \le y) = F(x)$ với $x = \frac{y - b}{a}$. Cho $y$ là một điểm liên tục của hàm thứ hai, nên $F$ liên tục tại $x$. Cho $\varepsilon > 0$.

Vì $F$ liên tục tại $x$, và các điểm liên tục của $F$ trù mật, có các điểm liên tục $x' < x < x''$ của $F$ với $F(x'') - F(x') < \varepsilon$. Ta có $y_n \to x$, nên $x' < y_n < x''$ với mọi $n$ đủ lớn. Vì $F_n$ tăng,
$$ F_n(x') \le F_n(y_n) \le F_n(x'') . $$
Vế trái tiến về $F(x') > F(x) - \varepsilon$, và vế phải tiến về $F(x'') < F(x) + \varepsilon$. Vậy $|F_n(y_n) - F(x)| < 2\varepsilon$ với mọi $n$ đủ lớn.
:::

::: lean prop:clt-affine
:::

Với $a_n = \frac{\sigma}{\sqrt n}$, thừa số tiến về 0, và mệnh đề không áp dụng được. Điều này đúng: $\overline{X}_n = \mu + \frac{\sigma}{\sqrt n} Z_n$ hội tụ đến hằng $\mu$, chính là luật yếu (@thm:weak-law). Định lý giới hạn trung tâm nhìn cùng sai số đó qua một kính lúp có độ phóng $\sqrt n$.

::: pitfall pit:clt-no-density (Hội tụ của hàm phân phối không phải là hội tụ của mật độ)
Hội tụ theo phân phối không nói gì về mật độ hay xác suất tại từng điểm. Tổng các lần tung đồng xu không có mật độ, và $\mathbb{P}(Z_n = 0) \approx \sqrt{\frac{2}{\pi n}}$ trong khi $\mathbb{P}(Z = 0) = 0$ với giới hạn chuẩn. Một khẳng định về xác suất của từng giá trị cần một định lý giới hạn địa phương, chẳng hạn dạng địa phương của @thm:de-moivre-laplace. Ngay cả khi mỗi $Z_n$ có mật độ, các mật độ không nhất thiết hội tụ về $\varphi$.
:::

::: check chk:clt-distribution
1. Cho $X_n$ có phân phối đều trên $\{\frac1n, \frac2n, \ldots, \frac nn\}$. Chứng minh rằng $X_n \xrightarrow{d} U$, với $U$ có phân phối đều trên $[0, 1]$.
2. Hội tụ trong phần 1 có đều theo $x$ không? Hãy trả lời bằng @prop:clt-polya và bằng một cận trực tiếp.
3. Nếu $Z_n \xrightarrow{d} Z$ với $Z$ chuẩn tắc, giới hạn theo phân phối của $3 - 2Z_n$ là gì?
:::
