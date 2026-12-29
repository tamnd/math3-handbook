---
title: "Xấp xỉ Poisson"
source: content/D15-randomized-algorithms/02-balls-into-bins/05-bins-poisson.md
source_hash: "da749d91"
translator: agent
reviewed_by: ""
---

Một cận trên của tải lớn nhất chỉ cần phân phối của một tải. Một cận dưới thì khó hơn. Tải lớn nhất chỉ nhỏ nếu mọi hộp đều có ít bi, và $n$ biến cố này phụ thuộc nhau. Nếu các tải độc lập, xác suất đó sẽ là tích của $n$ thừa số bằng nhau. Các tải không độc lập, nhưng chúng gần với các biến [[poisson-distribution|Poisson]] độc lập. Mục này phát biểu điều đó một cách chính xác, rồi chứng minh rằng tải lớn nhất ít nhất là $\ln n/\ln \ln n$ với xác suất cao.

Cố định $n \ge 1$. Với $k \ge 0$, gọi $X^{(k)} = (X^{(k)}_1, \dots, X^{(k)}_n)$ là các tải khi $k$ viên bi được bỏ vào $n$ hộp như trong @def:bins-model. Với $m > 0$, gọi $Y^{(m)} = (Y^{(m)}_1, \dots, Y^{(m)}_n)$ là $n$ biến ngẫu nhiên độc lập, mỗi biến có phân phối $\operatorname{Poisson}(m/n)$. Khi đó $S = Y^{(m)}_1 + \dots + Y^{(m)}_n$ có phân phối $\operatorname{Poisson}(m)$, theo @thm:jd-poisson-sum. Vectơ $Y^{(m)}$ là mô hình Poisson của các tải. Mỗi $Y^{(m)}_j$ có cùng trung bình $m/n$ như $X^{(m)}_j$, và với $n$ lớn, phân phối $\operatorname{Bin}(m, \frac{1}{n})$ của $X^{(m)}_j$ gần với $\operatorname{Poisson}(m/n)$, theo @thm:poisson-limit. @fig:bins-poisson cho thấy hai phân phối này.

::: figure fig:bins-poisson {fig=d15-bins-poisson width=0.8}
Phân phối $\operatorname{Bin}(n, \frac{1}{n})$ của một tải, với $n = 5$ và $n = 50$ (các cột), so với phân phối $\operatorname{Poisson}(1)$ (các chấm), tại các tải $k = 0, \dots, 5$. Khoảng cách biến phân toàn phần đến phân phối Poisson là $0.0626$ với $n = 5$ và $0.0056$ với $n = 50$.
:::

Kết quả đầu tiên là một đẳng thức chính xác. Nếu ta xét mô hình Poisson với điều kiện biết tổng của nó, ta được đúng các tải của mô hình bỏ bi vào hộp.

::: proposition prop:bins-poisson-conditional (Mô hình Poisson khi biết tổng của nó) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Cho $n \ge 1$ và $m > 0$, và đặt $S = Y^{(m)}_1 + \dots + Y^{(m)}_n$. Với mỗi số nguyên $k \ge 0$, phân phối của $Y^{(m)}$ khi biết $S = k$ là phân phối của $X^{(k)}$. Phân phối này không phụ thuộc $m$.
:::

::: proof
Cho $k_1, \dots, k_n \ge 0$ là các số nguyên với $k_1 + \dots + k_n = k$, và đặt $\lambda = m/n$. Các $Y^{(m)}_j$ độc lập, và $S$ có phân phối $\operatorname{Poisson}(n\lambda)$. Vậy
$$ \begin{aligned} \mathbb{P}\bigl(Y^{(m)} = (k_1, \dots, k_n) \mid S = k\bigr) &= \frac{\prod_{j} e^{-\lambda}\lambda^{k_j}/k_j!}{e^{-n\lambda}(n\lambda)^k/k!} \\ &= \frac{k!}{k_1! \cdots k_n!} \cdot \frac{1}{n^k} . \end{aligned} $$
Các lũy thừa của $e^{-\lambda}$ và của $\lambda$ triệt tiêu, vì $\sum_j k_j = k$. Mặt khác, $k$ viên bi cho các tải $(k_1, \dots, k_n)$ khi và chỉ khi có $k_j$ viên bi đi vào hộp $j$, với mỗi $j$. Có $k!/(k_1! \cdots k_n!)$ cách chọn viên bi nào đi vào hộp nào, và mỗi cách có xác suất $n^{-k}$. Vậy $\mathbb{P}(X^{(k)} = (k_1, \dots, k_n))$ là cùng số đó. Nếu tổng của các $k_j$ khác $k$, cả hai xác suất bằng $0$.
:::

Với kết quả này, một kỳ vọng trong mô hình thật nhiều nhất là một thừa số cố định nhân với cùng kỳ vọng đó trong mô hình Poisson. Đây là **xấp xỉ Poisson cho bi và hộp**. Một hàm $f \colon \{0, 1, 2, \dots\}^n \to [0, \infty)$ của các tải có thể là hàm chỉ thị của một biến cố, chẳng hạn biến cố mọi tải nhiều nhất là $3$.

::: theorem thm:bins-poisson (Xấp xỉ Poisson) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Cho $n \ge 1$ và $m \ge 1$ là các số nguyên. Cho $f \colon \{0, 1, 2, \dots\}^n \to [0, \infty)$, và đặt $g(k) = \mathbb{E}f(X^{(k)})$ với $k \ge 0$. Giả sử $\mathbb{E}f(Y^{(m)})$ hữu hạn.

1. Trong mọi trường hợp, $\mathbb{E}f(X^{(m)}) \le e\sqrt{m} \; \mathbb{E}f(Y^{(m)})$.
2. Nếu $g$ không tăng, nghĩa là $g(k+1) \le g(k)$ với mọi $k \ge 0$, thì $\mathbb{E}f(X^{(m)}) \le 2 \, \mathbb{E}f(Y^{(m)})$.
:::

::: proof
Đặt $S = Y^{(m)}_1 + \dots + Y^{(m)}_n$. Theo @prop:bins-poisson-conditional, $\mathbb{E}[f(Y^{(m)}) \mid S = k] = g(k)$ với mỗi $k \ge 0$. Vậy, theo công thức kỳ vọng toàn phần,

$$ \mathbb{E}f(Y^{(m)}) = \sum_{k \ge 0} g(k) \, \mathbb{P}(S = k) . $$ {#eq:bins-poisson-total}

Mọi số hạng đều ít nhất là $0$.

Phần 1. Chỉ giữ số hạng $k = m$ trong @eq:bins-poisson-total. Điều này cho $\mathbb{E}f(Y^{(m)}) \ge g(m) e^{-m} m^m/m!$, nghĩa là $g(m) \le (m! \, e^m/m^m) \, \mathbb{E}f(Y^{(m)})$. Còn phải chứng minh $m! \le e\sqrt{m}\,(m/e)^m$. Hàm $\ln$ là hàm lõm, nên trên mỗi đoạn $[k-1, k]$ đồ thị của nó nằm phía trên dây cung của nó, và
$$ \int_{k-1}^{k} \ln x \, dx \ge \frac{\ln(k-1) + \ln k}{2} \quad \text{với } k \ge 2 . $$
Cộng các bất đẳng thức này với $k = 2, \dots, m$. Các vế trái cho $\int_1^m \ln x \, dx = m\ln m - m + 1$. Các vế phải cho $\ln m! - \frac{1}{2}\ln m$, vì $\ln 1 = 0$. Vậy $\ln m! \le m \ln m - m + 1 + \frac{1}{2}\ln m$, và đó là điều cần chứng minh.

Phần 2. Giữ các số hạng $k \le m$ trong @eq:bins-poisson-total, và dùng $g(k) \ge g(m)$ với $k \le m$. Điều này cho $\mathbb{E}f(Y^{(m)}) \ge g(m)\,\mathbb{P}(S \le m)$. Còn phải chứng minh $\mathbb{P}(S \le m) \ge \frac{1}{2}$. Với $a \ge 0$, đặt $F(a) = \sum_{k=0}^{m} e^{-a}a^k/k!$. Đạo hàm của $F$ là một tổng thu gọn, $F'(a) = -e^{-a}a^m/m!$, và $F(a) \to 0$ khi $a \to \infty$. Vậy
$$ \mathbb{P}(S \le m) = F(m) = \frac{1}{m!}\int_m^\infty h(x)\,dx , \qquad h(x) = x^m e^{-x} . $$
Ngoài ra $\frac{1}{m!}\int_0^\infty h(x)\,dx = 1$. Vậy chỉ cần chứng minh $\int_m^{2m} h \ge \int_0^m h$, và để có điều đó, chỉ cần chứng minh $h(m + t) \ge h(m - t)$ với $0 \le t < m$. Đặt $s = t/m$. Khi đó
$$ \ln h(m+t) - \ln h(m-t) = m\Bigl(\ln\frac{1+s}{1-s} - 2s\Bigr) \ge 0 , $$
vì $\ln\frac{1+s}{1-s} = 2(s + s^3/3 + s^5/5 + \cdots) \ge 2s$ với $0 \le s < 1$.
:::

Thừa số $2$ không xa giá trị thật. Các giá trị của $\mathbb{P}(S \le m)$ là $2/e = 0.735759$ với $m = 1$, $0.58304$ với $m = 10$ và $0.526562$ với $m = 100$. Theo định lý giới hạn trung tâm, chúng tiến tới $\frac{1}{2}$. Nếu $g$ không giảm, cùng chứng minh này dùng được với các số hạng $k \ge m$ và cận $\mathbb{P}(S \ge m) \ge \frac{1}{2}$, mà @exr:bins-poisson-increasing chứng minh.

::: pitfall pit:bins-poisson-monotone (Hàm nào phải đơn điệu)
Trong phần 2 của @thm:bins-poisson, giả thiết đặt lên $g$, tức là kỳ vọng xem như một hàm của số viên bi, chứ không đặt lên $f$ xem như một hàm của các tải. Với một biến cố $A$, hàm $g(k) = \mathbb{P}(X^{(k)} \in A)$ không tăng khi việc thêm một viên bi chỉ có thể phá hỏng $A$. Biến cố mọi tải nhiều nhất là $3$ có tính chất này. Với $n > 5$, biến cố có đúng $5$ hộp rỗng cho một hàm $g$ không phải là không tăng, cũng không phải là không giảm, và chỉ phần 1 áp dụng được cho nó.
:::

::: example ex:bins-poisson-counts (Các số đếm so với mô hình Poisson)
Trong một lần chạy với $m = n = 1000$ và bộ sinh `rand.NewPCG(5, 1000)` của gói math/rand/v2 trong Go, số hộp có các tải $0, 1, 2, 3, 4, 5$ lần lượt là $356$, $381$, $188$, $60$, $12$ và $3$. Trong mô hình Poisson, các số kỳ vọng là $1000\,e^{-1}/k!$, tức là $367.879$, $367.879$, $183.940$, $61.313$, $15.328$ và $3.066$. Các số đếm trong mô hình thật và trong mô hình Poisson khớp nhau trong phạm vi sai số ngẫu nhiên.
:::

Bây giờ đến cận dưới. Biến cố mọi hộp chứa ít hơn $k$ viên bi có hàm $g$ không tăng, nên phần 2 của @thm:bins-poisson áp dụng được. Trong mô hình Poisson, $n$ tải độc lập, và xác suất là một tích.

::: corollary cor:bins-max-load-lower (Cận dưới của tải lớn nhất) {lean="none: planned for Math3/D15/Ch02BallsBins.lean, which is not written yet"}
Bỏ $m = n$ viên bi vào $n \ge 443$ hộp như trong @def:bins-model. Khi đó

$$ \mathbb{P}\Bigl(\max_j X_j \ge \frac{\ln n}{\ln \ln n}\Bigr) \ge 1 - \frac{1}{n} . $$ {#eq:bins-max-load-lower}
:::

::: proof
Đặt $k = \lceil \ln n/\ln \ln n \rceil$. Các tải là số nguyên, nên $\max_j X_j \ge \ln n/\ln\ln n$ khi và chỉ khi $\max_j X_j \ge k$. Gọi $A$ là tập các vectơ tải có mọi thành phần nhiều nhất là $k - 1$, và gọi $f$ là hàm chỉ thị của nó. Khi đó $g(r) = \mathbb{P}(X^{(r)} \in A)$ không tăng theo $r$. Thật vậy, hãy bỏ $r + 1$ viên bi; $r$ viên đầu tiên cho các tải có phân phối của $X^{(r)}$, và viên cuối chỉ cộng thêm vào một tải. Vậy nếu các tải của cả $r + 1$ viên bi nằm trong $A$, thì các tải của $r$ viên đầu tiên nằm trong $A$. Theo phần 2 của @thm:bins-poisson với $m = n$,
$$ \mathbb{P}(X^{(n)} \in A) \le 2\,\mathbb{P}(Y^{(n)} \in A) = 2 \prod_{j=1}^{n} \mathbb{P}(Y^{(n)}_j \le k - 1) . $$
Mỗi $Y^{(n)}_j$ có phân phối $\operatorname{Poisson}(1)$, nên $\mathbb{P}(Y^{(n)}_j \ge k) \ge \mathbb{P}(Y^{(n)}_j = k) = 1/(e\,k!)$. Với $1 - x \le e^{-x}$,
$$ \mathbb{P}(X^{(n)} \in A) \le 2\Bigl(1 - \frac{1}{e\,k!}\Bigr)^{n} \le 2\exp\Bigl(-\frac{n}{e\,k!}\Bigr) . $$
Vế phải nhiều nhất là $2\exp(-\ln(2n)) = \frac{1}{n}$ nếu

$$ k! \le \rho(n) , \qquad \text{trong đó } \rho(n) = \frac{n}{e\ln(2n)} . $$ {#eq:bins-lower-condition}

Còn phải kiểm tra @eq:bins-lower-condition với mọi $n \ge 443$. Đạo hàm của $\rho$ là $(\ln(2n) - 1)/(e\ln^2(2n))$, một số dương với $n \ge 2$, nên $\rho$ tăng. Với $n \ge e^{e^3} = 5.28491 \cdot 10^8$, @exr:bins-lower-constants chứng minh $k! \le n/(2e\ln n)$. Vì $\ln(2n) \le 2\ln n$ với $n \ge 2$, điều này cho @eq:bins-lower-condition.

Bây giờ cho $443 \le n < e^{e^3}$. Khi đó $\ln n/\ln\ln n \le e^3/3 = 6.695$, nên $k \le 7$. Hàm $\ell/\ln \ell$ tăng với $\ell > e$, nên $k$ là một hàm không giảm của $n$ với $n > e^e$, và mỗi giá trị của $k$ ứng với một khoảng các giá trị của $n$. Trên một khoảng như vậy, $k!$ cố định và $\rho(n)$ tăng. Vậy nếu @eq:bins-lower-condition đúng tại một $n$ của khoảng, thì nó đúng tại mọi $n$ lớn hơn của khoảng đó. Chỉ cần kiểm tra $n = 443$ và $n$ đầu tiên của mỗi khoảng sau đó:

1. Tại $n = 443$ ta có $k = 4$ và $\rho(443) = 24.013 \ge 4! = 24$.
2. Từ $n = 5504$ trở đi, $k = 5$, và $\rho(5504) = 217.57 \ge 5! = 120$.
3. Từ $n = 332106$ trở đi, $k = 6$, và $\rho(332106) = 9113.2 \ge 6! = 720$.
4. Từ $n = 24128092$ trở đi, $k = 7$, và $\rho(24128092) = 501707.6 \ge 7! = 5040$.

Chương trình trong examples/D15/bins tìm các điểm đầu tiên này và kiểm tra bốn giá trị trên.
:::

Điều kiện @eq:bins-lower-condition không đúng khi $n$ nhỏ. Với $n = 100$ ta được $k = 4$, nhưng $\rho(100) = 6.943 < 24$. Chương trình thử mỗi $n \le 200000$. Các $n \ge 3$ mà điều kiện này sai là $3 \le n \le 83$ và $94 \le n \le 442$; với mọi $n \ge 3$ khác, nó đúng. Lần sai cuối cùng là tại $n = 442$, nơi $\rho(442) = 23.967 < 24$. Vậy $443$ là mốc nhỏ nhất mà từ đó chứng minh này bao quát mọi $n$ lớn hơn.

Với một $n$ cho trước, chứng minh cho nhiều hơn điều mà hệ quả nói. Với $n = 1000$ ta được $k = 4$, và chứng minh cho $\mathbb{P}(\max_j X_j < 4) \le 2\exp(-1000/(24e)) = 4.41 \cdot 10^{-7}$, nhỏ hơn $1/n = 10^{-3}$ rất nhiều. Với $n = 10^6$ ta được $k = 6$ và $720 \le \rho(10^6) = 25356$, và với $n = 10^9$ ta được $k = 7$ và $5040 \le \rho(10^9) = 1.718 \cdot 10^7$.

Vậy với một lựa chọn, tải lớn nhất nằm giữa $\ln n/\ln\ln n$ và $3\ln n/\ln\ln n$ với xác suất cao. @sec:bins-known phát biểu kết quả chặt hơn của Raab và Steger: tải lớn nhất là $(1 + o(1))\ln n/\ln\ln n$ với xác suất cao.

::: check chk:bins-poisson

1. Cho $n = 2$ và $m = 1$. Tính $\mathbb{P}(Y^{(1)} = (1, 0) \mid S = 1)$ và so sánh nó với $\mathbb{P}(X^{(1)} = (1, 0))$.
2. Hàm $g(r) = \mathbb{P}(\text{có hộp rỗng sau } r \text{ viên bi})$ có phải là không tăng theo $r$ không?
3. Bước nào trong chứng minh của @cor:bins-max-load-lower cần mô hình Poisson chứ không phải mô hình thật?
:::
