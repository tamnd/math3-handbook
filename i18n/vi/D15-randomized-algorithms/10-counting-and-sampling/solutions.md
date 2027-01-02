---
title: "Lời giải"
source: content/D15-randomized-algorithms/10-counting-and-sampling/solutions.md
source_hash: "01a6a69a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cntg-opening

1. Bảy: cặp ghép rỗng, $4$ cạnh, và $2$ cặp cạnh đối nhau $\{12, 34\}$ và $\{14, 23\}$.
2. Các cặp ghép $\{23\}$ và $\{14, 23\}$. $4$ cặp ghép còn lại của đồ thị này, $\emptyset$, $\{12\}$, $\{13\}$ và $\{14\}$, không chứa cạnh $23$, và điều này cho tỉ lệ $\frac46$.
:::

::: answer chk:cntg-schemes

1. Chúng ta cần $9 \ge (1 - \varepsilon) \cdot 10$, nên $\varepsilon \ge \frac{1}{10}$. Cận trên $9 \le (1 + \varepsilon) \cdot 10$ luôn đúng.
2. Con $C_4 - 1$ là đường đi $2, 3, 4$, với $3$ cặp ghép $\emptyset$, $\{23\}$ và $\{34\}$. Tỉ lệ của nó là $\frac37$.
:::

::: answer chk:cntg-product

1. Định lý đòi $s \ge 16 \cdot 1 \cdot 7/(\frac14)^2 = 1792$.
2. Chứng minh tính $\mathbb{E} Y$ và $\mathbb{E} Y^2$ dưới dạng tích của các trung bình của các thừa số. Điều này cần các thừa số độc lập. Nếu cùng các mẫu được dùng cho hai tỉ số thì các thừa số có thể tương quan, và phương sai của tích có thể lớn hơn cận.
:::

::: answer chk:cntg-jvv-counting

1. Dung sai là $\varepsilon/(6\ell) = \frac{1}{120}$, và $s = \lceil 1152 \cdot 10 \cdot 4 \rceil = 46080$.
2. Trong cận của phương sai. Từ $\mu_i \ge \frac13$, ta được $1/\mu_i - 1 \le 2$, nên $\operatorname{Var} X_i \le 2\mu_i^2/s$, và @thm:cntg-product-estimator áp dụng được với $c = 2$.
:::

::: answer chk:cntg-karp-luby

1. Một cặp không phải là đầu tiên khi phép gán của nó nằm trong một tập đứng trước. Các tập $S_1$ và $S_2$ rời nhau, nên mọi cặp như vậy có $j = 3$. Chúng là $(3, 1111)$, nằm trong $S_1$, và $(3, 0011)$ và $(3, 1011)$, nằm trong $S_2$. Ở đây một phép gán được viết dưới dạng $x_1 x_2 x_3 x_4$.
2. Các nghiệm của một công thức ở dạng chuẩn hội là giao của các tập nghiệm của các mệnh đề tuyển của nó, không phải hợp của chúng. Vậy phương pháp không có các tập với kích thước đã biết mà hợp của chúng là tập các nghiệm. Mỗi mệnh đề tuyển của một công thức như vậy có nhiều nghiệm, nhưng phần chung của chúng có thể rỗng, và @exr:cntg-cnf chỉ ra rằng một sơ đồ xấp xỉ sẽ quyết định được phần chung đó có rỗng hay không.
:::

::: answer chk:cntg-jvv-sampling

1. Hàm bao $\beta$ phụ thuộc vào $\hat C(x)$. Với một giá trị của $\hat C(x)$ cho mọi lần thử, các lần thử là độc lập và có cùng phân phối khi biết $\hat C$, và Bước 4 của chứng minh có thể tính tổng một cấp số nhân. Ngoài ra, chỉ một lần gọi tại gốc có thể là xấu, nên nó chỉ cộng thêm $\delta'$ vào sai số. Một lần gọi mới trong mỗi lần thử sẽ thay đổi $\beta$ từ lần thử này sang lần thử khác và sẽ cộng thêm $R\delta'$.
2. Theo tích thu gọn của @sec:cntg-jvv-sampling, $\tilde p = 1/N$ với mỗi nghiệm, trong đó $N = f(x)$. Cũng có $\hat C = N$, nên $\beta = 1/N$. Vậy $\min(1, \beta/\tilde p) = 1$: mỗi lần thử đi đến một nghiệm đều chấp nhận nghiệm đó.
:::

::: answer chk:cntg-colourings

1. Các kích thước là $3^3 = 27$, $3 \cdot 2 \cdot 3 = 18$ và $3 \cdot 2 \cdot 2 = 12$, và các tỉ số là $\frac{18}{27} = \frac23$ và $\frac{12}{18} = \frac23$. Với cạnh thứ nhất, đồ thị $G_1$ có bậc lớn nhất $1$, và cận $\frac{3 - 1}{3 - 1 + 1} = \frac23$ được đạt. Với cạnh thứ hai, bậc lớn nhất là $2$, và cận là $\frac12$.
2. Chỉ trong các bộ lấy mẫu. @thm:mcmc-colourings cần $q > 2\Delta'$ cho đồ thị $G_{i-1}$ có bậc lớn nhất $\Delta'$, và cận của nó cho thời gian trộn có thừa số $(q - \Delta)/(q - 2\Delta)$.
:::

::: answer chk:cntg-known

1. Nếu đồ thị không có chu trình Hamilton nào thì số đếm là $0$, và sơ đồ cho ra $0$ với xác suất ít nhất là $\frac34$. Nếu nó có một chu trình như vậy thì số đếm ít nhất là $1$, và đầu ra ít nhất là $(1 - \varepsilon) \ge \frac{1}{2}$ với $\varepsilon \le \frac12$, với xác suất ít nhất là $\frac34$. Vậy câu "đầu ra là dương" trả lời câu hỏi với một sai số không quá $\frac14$ ở cả hai phía.
2. Tỉ lệ là $\pi/4 \approx 0.785$. Với $n = 20$, tỉ lệ vào khoảng $2.46 \cdot 10^{-8}$, tức là nhỏ hơn trên $3 \cdot 10^7$ lần.
:::

## Bài tập

::: solution exr:cntg-kmn
Trong $K_{2,2}$ có $1$ cặp ghép rỗng, $4$ cặp ghép có một cạnh, và $2$ cặp ghép hoàn hảo, nên tổng cộng có $7$. Trong $K_{3,3}$, các số là $1$, $9$, $\binom32^2 \cdot 2! = 18$ và $3! = 6$, nên tổng cộng có $34$. Tổng quát, một cặp ghép có $k$ cạnh trong $K_{m,n}$ được cho bởi $k$ đỉnh ở phía có $m$ đỉnh, $k$ đỉnh ở phía kia, và một song ánh giữa chúng. Điều này cho $\binom{m}{k} \binom{n}{k} k!$ cặp ghép có kích thước $k$.
:::

::: solution exr:cntg-fibonacci
Viết $a_n = |\mathcal{M}(P_n)|$. Khi đó $a_1 = 1$ và $a_2 = 2$. Với $n \ge 3$, một cặp ghép không chứa cạnh cuối cùng $\{n - 1, n\}$ là một cặp ghép của $P_{n-1}$. Một cặp ghép chứa cạnh đó là một cặp ghép của $P_{n-2}$ có thêm cạnh này. Vậy $a_n = a_{n-1} + a_{n-2}$. Vì $a_1 = F_2$ và $a_2 = F_3$, quy nạp cho $a_n = F_{n+1}$. Các giá trị với $P_2, \dots, P_8$ là $2, 3, 5, 8, 13, 21, 34$. Chương trình `TestNumbersFibonacci` kiểm tra các giá trị cho đến $P_{30}$, là đồ thị có $F_{31} = 1346269$ cặp ghép.
:::

::: solution exr:cntg-p4-ratio

1. Các số đếm là $|\mathcal{M}(G_0)| = 1$, $|\mathcal{M}(G_1)| = 2$, $|\mathcal{M}(G_2)| = 3$ và $|\mathcal{M}(G_3)| = 5$. Vậy các tỉ số là $\frac12$, $\frac23$ và $\frac35$.
2. Với các mẫu chính xác, $sX_i$ có phân phối nhị thức với các tham số $s$ và $\rho_i$, nên $\operatorname{Var} X_i/\rho_i^2 = (1 - \rho_i)/(s\rho_i)$. Với $s = 10$, các giá trị này là $\frac{1}{10}$, $\frac{1}{20}$ và $\frac{1}{15}$. Theo đẳng thức của @thm:cntg-product-estimator,
$$
\frac{\operatorname{Var} Y}{(\mathbb{E} Y)^2}
    = \frac{11}{10} \cdot \frac{21}{20} \cdot \frac{16}{15} - 1
    = \frac{154}{125} - 1 = \frac{29}{125} = 0.232 .
$$
Cận với $c = 1$ là $(1 + \frac{1}{10})^3 - 1 = \frac{331}{1000} = 0.331$.
:::

::: solution exr:cntg-log-estimate
Chúng ta có thể giả sử $f(x) > 0$, vì lôgarit phải tồn tại. Trên biến cố $|L - \ln f(x)| \le \varepsilon/2$, ta có $e^{-\varepsilon/2} f(x) \le e^L \le e^{\varepsilon/2} f(x)$. Ở đây $e^{-\varepsilon/2} \ge 1 - \varepsilon/2 \ge 1 - \varepsilon$. Với $0 \le t \le 1$, @exr:cntg-variance-bound cho $e^t \le 1 + t + (e - 2)t^2 \le 1 + 2t$, nên $e^{\varepsilon/2} \le 1 + \varepsilon$. Vậy $e^L$ nằm trong $[(1 - \varepsilon) f(x), (1 + \varepsilon) f(x)]$ với xác suất ít nhất là $1 - \delta$.
:::

::: solution exr:cntg-two-clauses
Viết một phép gán dưới dạng $x_1 x_2 x_3$. Khi đó $S_1 = \{110, 111\}$ và $S_2 = \{011, 111\}$, nên $W = 4$. Hợp là $\{110, 111, 011\}$, có $3$ nghiệm, và $p = \frac34$. Với $\varepsilon = \frac12$ và $m = 2$, định lý lấy $N = \lceil 4 \cdot 2 \cdot 4 \rceil = 32$. Theo chứng minh của @thm:cntg-karp-luby,
$$
\frac{\operatorname{Var} Z}{|S|^2} = \frac{1 - p}{Np}
    = \frac{1/4}{32 \cdot 3/4} = \frac{1}{96} ,
$$
thấp hơn nhiều so với cận $m/N = \frac{1}{16}$.
:::

::: solution exr:cntg-variance-bound

1. Với $0 \le t \le 1$ và $r \ge 2$, ta có $t^r \le t^2$. Vậy
$$
e^t = 1 + t + \sum_{r \ge 2} \frac{t^r}{r!}
    \le 1 + t + t^2 \sum_{r \ge 2} \frac{1}{r!}
    = 1 + t + (e - 2) t^2 .
$$
2. Theo đẳng thức của @thm:cntg-product-estimator, $\operatorname{Var} Y/(\mathbb{E} Y)^2 = (1 + c/s)^\ell - 1$. Bất đẳng thức Bernoulli cho $(1 + c/s)^\ell \ge 1 + c\ell/s = 1 + \varepsilon^2/16$.
:::

::: solution exr:cntg-plain-monte-carlo

1. Công thức có một nghiệm, nên mỗi lần rút thỏa mãn nó với xác suất $2^{-n}$. Ước lượng bằng $0$ khi không lần rút nào thỏa mãn nó. Theo bất đẳng thức Bernoulli, điều này có xác suất $(1 - 2^{-n})^N \ge 1 - N 2^{-n}$.
2. Với $\varepsilon < 1$, đầu ra $0$ nằm ngoài $[1 - \varepsilon, 1 + \varepsilon]$. Vậy đầu ra nằm trong khoảng này với xác suất không quá $N 2^{-n}$. Bảo đảm đòi $\frac34$, nên $N 2^{-n} \ge \frac34$, tức là $N \ge 3 \cdot 2^{n-2}$.
3. Bộ ước lượng của Karp và Luby chỉ rút từ các nghiệm của các mệnh đề hội, nên một lần thử là một lần trúng với xác suất ít nhất là $1/m$, dù có ít nghiệm đến đâu. Sai số tương đối của nó phụ thuộc vào $m$, không phụ thuộc vào $2^n$.
:::

::: solution exr:cntg-independent-sets

1. Một nút là một đồ thị $H$. Nếu $H$ không có đỉnh nào thì nó là một lá có một tập độc lập, là $\emptyset$. Nếu không, cho $v$ là đỉnh nhỏ nhất của $H$. Các con của nó là $H - v$ và $H - v - N(v)$, trong đó $N(v)$ là tập các láng giềng của $v$. Một tập độc lập của $H - v$ đi đến chính nó, và một tập độc lập $J$ của $H - v - N(v)$ đi đến $J \cup \{v\}$. Mỗi tập độc lập của $H$ đến từ đúng một trong hai con này, tùy theo việc nó có chứa $v$ hay không. Độ sâu không quá $n$, và mỗi nút có nhiều nhất $2$ con.
2. Cho $B$ là tập các tập độc lập của $H - e$ chứa cả $u$ lẫn $v$. Đây chính là các tập độc lập của $H - e$ không độc lập trong $H$, nên $|\mathcal{I}(H - e)| = |\mathcal{I}(H)| + |B|$. Với $J \in B$, tập $J \setminus \{v\}$ độc lập trong $H - e$ và không chứa $v$, nên nó độc lập trong $H$. Ánh xạ $J \mapsto J \setminus \{v\}$ là đơn ánh trên $B$, vì $J$ là ảnh của nó có thêm $v$. Vậy $|B| \le |\mathcal{I}(H)|$, và $|\mathcal{I}(H - e)| \le 2 |\mathcal{I}(H)|$.
3. Với $P_3$: $8$, $6$ và $5$. Cạnh $12$ loại bỏ $2$ tập chứa cả $1$ lẫn $2$, và cạnh $23$ loại bỏ $\{2, 3\}$. Với $C_4$, các kích thước là $16$, $12$, $10$, $8$ và $7$: đồ thị có các cạnh $12, 23$ có $5 \cdot 2 = 10$ tập, đường đi $P_4$ có $8$ tập, và cạnh cuối cùng loại bỏ $\{1, 4\}$. Chương trình `TestNumbersExercises` kiểm tra các số đếm của $P_3$ và $C_4$.
4. Lấy $A_j = \mathcal{I}(G_{m-j})$ với $0 \le j \le m$. Các tập này lồng nhau, $|A_m| = 2^n$, và các tỉ số ít nhất là $\frac12$ theo phần 2. Một mẫu của $\mathcal{I}(G_{i-1})$ nằm trong $\mathcal{I}(G_i)$ nếu nó không chứa cả hai đầu mút của $e_i$. Dạng thứ nhất của @thm:cntg-jvv-counting, với dung sai $\varepsilon/(6m)$ và $s = \lceil 1152m/\varepsilon^2 \rceil$, cho $2^n X_1 \cdots X_m$ nằm trong phạm vi thừa số $1 \pm \varepsilon$ của $|\mathcal{I}(G)|$ với xác suất ít nhất là $\frac78$. Bộ lấy mẫu được dùng trên các đồ thị $G_{i-1}$, là các đầu vào của cùng bài toán.
:::

::: solution exr:cntg-exact-sampler

1. Một con có $f(y_i) = 0$ có xác suất $0$, nên bước đi không bao giờ đến một lá không có nghiệm. Cho $\omega \in \Omega(x)$, và cho $x = y_0, \dots, y_t$ là đường đi đến lá cho $\omega$. Bước đi đi theo đường đi đó với xác suất
$$
\frac{f(y_1)}{f(y_0)} \cdots \frac{f(y_t)}{f(y_{t-1})}
    = \frac{f(y_t)}{f(x)} = \frac{1}{f(x)} .
$$
Các nghiệm khác nhau có các lá khác nhau, nên mỗi nghiệm có xác suất $1/f(x)$.
2. Gốc $P_3$ có các con $P_3 - 1$, là đường đi $2, 3$ với các cặp ghép $\emptyset$ và $\{23\}$, và $P_3 - 1 - 2$, là đồ thị có một đỉnh $3$, với cặp ghép duy nhất cho $\{12\}$. Nút $P_3 - 1$ có hai con, mỗi con có một cặp ghép. Với các số đếm $2e^{-\eta}$ và $1$ tại gốc,
$$
\tilde p(\emptyset) = \tilde p(\{23\})
    = \frac{e^{-\eta}}{2e^{-\eta} + 1} \approx 0.319168 , \qquad
    \tilde p(\{12\}) = \frac{1}{2e^{-\eta} + 1} \approx 0.361664 .
$$
Nếu mọi lần thử đều chấp nhận thì đây là phân phối của đầu ra, và khoảng cách của nó đến phân phối đều là $0.361664 - \frac13 \approx 0.02833$.
3. Với $\beta = \frac13$, lần thử luôn giữ $\emptyset$ và $\{23\}$, vì ở đó $\beta > \tilde p$, và giữ $\{12\}$ với xác suất $\beta/\tilde p(\{12\})$. Vậy $q_\omega$ là $0.319168$, $0.319168$ và $\frac13$, và một lần thử thành công với xác suất $a \approx 0.971669$. Phân phối của đầu ra là $q_\omega/a$, vào khoảng $0.32847$, $0.32847$ và $0.34305$, với khoảng cách $0.34305 - \frac13 \approx 0.00972$ đến phân phối đều. Bước 2 của @alg:cntg-jvv-sampler lấy $\beta = e^{-7\eta}/3 = e^{-7/8}/3 \approx 0.13896$. Số này thấp hơn mọi $\tilde p$, nên $q_\omega = \beta$ với cả ba cặp ghép, và phân phối của đầu ra là đều chính xác. Bây giờ một lần thử thành công với xác suất $3\beta = e^{-7/8} \approx 0.4169$. Cái giá của phân phối chính xác là một tỉ lệ chấp nhận thấp hơn.
:::

::: solution exr:cntg-colouring-sharp

1. Cho $e = uv$ và cho $W$ là tập $\Delta - 1$ đỉnh còn lại. Trong $K_{\Delta + 1} - e$, hãy tô $W$ trước, bằng các màu khác nhau, theo $q(q - 1) \cdots (q - \Delta + 2)$ cách. Sau đó $u$ và $v$ mỗi đỉnh nhận một trong $q - \Delta + 1$ màu còn lại, theo $(q - \Delta + 1)^2$ cách. Trong $K_{\Delta + 1}$, chúng cũng phải khác nhau, theo $(q - \Delta + 1)(q - \Delta)$ cách. Vậy tỉ số là $(q - \Delta)/(q - \Delta + 1)$. Với $\Delta = 1$, tập $W$ rỗng, và thừa số thứ nhất là $1$.
2. Các kích thước là $27$, $18$, $12$ và $6$, và các tỉ số là $\frac23$, $\frac23$ và $\frac12$. Tỉ số cuối cùng là cận với $\Delta = 2$ và $q = 3$, như phần 1 nói.
3. Với $q = \Delta$, đồ thị $K_{\Delta + 1}$ không có cách tô màu đúng nào bằng $\Delta$ màu, nhưng $K_{\Delta + 1} - e$ có $\Delta! > 0$ cách tô màu như vậy: hãy cho $u$ và $v$ cùng một màu, và cho $\Delta - 1$ đỉnh còn lại các màu còn lại. Tỉ số là $0$, nên cận $\frac12$ không còn đúng.
:::

::: solution exr:cntg-grid

1. Phép đệ quy cho $10012$ cặp ghép.
2. Định lý lấy $s = 6144$. Chương trình `TestNumbersGridEstimate` chạy bộ ước lượng $20$ lần với bộ sinh `rand.NewPCG(2026, 70)`. Cả $20$ ước lượng đều nằm trong phạm vi $25\%$ quanh $10012$. Ước lượng nhỏ nhất là $9440$, trung vị là $9894$ và ước lượng lớn nhất là $11169$. Định lý chỉ hứa hẹn rằng mỗi ước lượng nằm trong phạm vi $50\%$ với xác suất ít nhất là $\frac78$. Ở đây cận phương sai của @thm:cntg-product-estimator không chặt. Hãy lấy các cạnh theo thứ tự của hàm `Grid` của gói. Khi đó $21$ trong $24$ tỉ số ít nhất là $0.6$. Phương sai tương đối chính xác của tích, vào khoảng $0.0019$, nhỏ hơn một nửa cận $(1 + \frac{1}{6144})^{24} - 1 \approx 0.0039$.
:::

::: solution exr:cntg-boxes
Cho $W = \mathrm{area}(R_1) + \dots + \mathrm{area}(R_n)$, và cho $A$ là diện tích của hợp, với $W > 0$. Một lần thử rút $j$ với xác suất $\mathrm{area}(R_j)/W$ và một điểm $a$ có phân phối đều trên $R_j$, và nó ghi nhận một lần trúng nếu $a \notin R_i$ với mọi $i < j$. Đầu ra là $Z = WH/N$.

Cặp $(j, a)$ có mật độ $1/W$ trên hợp rời của các $R_j$. Gọi $(j, a)$ là đầu tiên nếu $j$ là chỉ số nhỏ nhất với $a \in R_j$. Với mỗi điểm $a$ của hợp có đúng một cặp đầu tiên, nên các cặp đầu tiên có tổng diện tích $A$, và một lần trúng có xác suất $p = A/W$. Số hình chữ nhật chứa một điểm không quá $n$, và tích phân của số này trên hợp là $W$, nên $W \le nA$ và $p \ge 1/n$. Số lần trúng $H$ có phân phối nhị thức với các tham số $N$ và $p$. Vậy $\mathbb{E} Z = Wp = A$ và
$$
\frac{\operatorname{Var} Z}{A^2} = \frac{1 - p}{Np}
    \le \frac{n}{N} \le \frac{\varepsilon^2}{4} .
$$
Bất đẳng thức Chebyshev (@thm:chebyshev-inequality) cho $\mathbb{P}(|Z - A| \ge \varepsilon A) \le \frac14$. Một lần thử tìm $j$ từ các tổng dồn của các diện tích trong thời gian $O(\log n)$, rút hai tọa độ có phân phối đều, và kiểm tra nhiều nhất $n - 1$ hình chữ nhật, nên nó tốn thời gian $O(n)$.
:::

::: solution exr:cntg-bias-constants

1. Theo @lem:cntg-biased-ratios, $|\mu_i - \rho_i| \le \eta = \varepsilon/(3k\ell)$. Vì $\rho_i \ge 1/k$, số này không quá $\frac{\varepsilon}{3\ell} \rho_i$. Cũng có $\mu_i \ge \frac1k - \frac{\varepsilon}{3k\ell} \ge \frac1k - \frac{1}{3k} = \frac{2}{3k}$.
2. $\operatorname{Var} X_i = \mu_i(1 - \mu_i)/s = \frac{\mu_i^2}{s}(\frac{1}{\mu_i} - 1) \le \frac{\mu_i^2}{s}(\frac{3k}{2} - 1)$.
3. @thm:cntg-product-estimator với $c$ này và độ chính xác $\varepsilon/6$ cần $s \ge 16c\ell \cdot 36/\varepsilon^2 = 576(\frac{3k}{2} - 1)\ell/\varepsilon^2 = 288(3k - 2)\ell/\varepsilon^2$. Khi đó @eq:cntg-good-event đúng với xác suất ít nhất là $\frac78$. Phần còn lại của chứng minh của @thm:cntg-jvv-counting chỉ dùng biến cố này và khoảng của phần 1, nên nó vẫn đúng mà không cần thay đổi. Với $k = 2$, ta được $\eta = \varepsilon/(6\ell)$, $\mu_i \ge \frac13$, $c = 2$ và $s = \lceil 1152\ell/\varepsilon^2 \rceil$, là các hằng số của định lý.
:::

::: solution exr:cntg-bootstrap

1. Bước 1 của chứng minh của @thm:cntg-jvv-sampling chỉ cần mỗi lần gọi là tốt với xác suất ít nhất là $1 - \delta'$. Nó có điều này từ trung vị của các lần chạy nằm trong phạm vi thừa số $1 \pm \eta/2$ với xác suất ít nhất là $\frac34$. Không tính chất nào khác của sơ đồ được dùng. Mỗi con trong @ex:cntg-self-reducible có ít hơn cha của nó ít nhất một đỉnh, và các lá không có đỉnh nào, nên $d \le n$. Do đó $\eta/2 = 1/(4d + 4) \ge 1/(4(n + 1))$.
2. Cho $H$ là một nút của cây, với $m_H$ cạnh. Nếu $m_H = 0$ thì $|\mathcal{M}(H)| = 1$ chính xác. Nếu không, hãy sắp thứ tự các cạnh của $H$ và lấy $A_i = \mathcal{M}(H_i)$. Các tỉ số ít nhất là $\frac12$ theo @prop:cntg-matching-ratios, và $|A_0| = 1$. Đặt $\varepsilon' = 1/(4(n + 1))$. @thm:cntg-jvv-counting với $\ell = m_H \le m$ đòi dung sai $\varepsilon'/(6m_H) \ge 1/(24m(n + 1))$, và bộ lấy mẫu đáp ứng dung sai này, vì mỗi $H_i$ có nhiều nhất $n$ đỉnh và $m$ cạnh. Dạng thứ hai của định lý cho $1/Y$ nằm trong phạm vi thừa số $1 \pm \varepsilon'$ của $|\mathcal{M}(H)|$ với xác suất ít nhất là $\frac78 \ge \frac34$. Một lần chạy dùng $m_H \lceil 1152 m_H/\varepsilon'^2 \rceil \le m \lceil 18432\, m (n + 1)^2 \rceil$ mẫu.
3. Hãy dùng bộ đếm của phần 2 trong @alg:cntg-jvv-sampler. Theo phần 1, nó đủ chính xác, vì $\varepsilon' \le \eta/2$. Vậy chứng minh của @thm:cntg-jvv-sampling cho khoảng cách đến phân phối đều không quá $\delta$. Thuật toán thực hiện nhiều nhất $1 + Rdk$ lần gọi, với $R = \lceil 2e\ln(3/\delta) \rceil$, $d \le n$ và $k \le n$. Mỗi lần gọi là trung vị của $O(\ln(1/\delta'))$ lần chạy, với $\ln(1/\delta') = \ln(3(dk + 1)) + \ln(1/\delta)$, và mỗi lần chạy tốn $O(m^2 n^2)$ mẫu. Tổng thời gian không quá $t$ nhân với một đa thức theo $n$, $m$ và $\ln(1/\delta)$. Vậy một bộ lấy mẫu với dung sai cố định $1/(24m(n + 1))$ cho ra một bộ lấy mẫu với mọi dung sai $\delta$.
:::

::: solution exr:cntg-cnf

1. Nếu công thức không có nghiệm nào thì khoảng là $\{0\}$. Nếu nó có ít nhất một nghiệm thì ước lượng ít nhất là $\frac12$.
2. Cho $\varphi$ có các biến $x_1, \dots, x_n$. Công thức "$\varphi$ với $x_1 = 1$" là $\varphi \wedge x_1$, một công thức ở dạng chuẩn hội có thêm một mệnh đề tuyển. Tương tự, sau khi $x_1, \dots, x_{i-1}$ được cố định, lần gọi cho $x_i$ ước lượng số nghiệm của $\varphi$ có thêm một mệnh đề tuyển cho mỗi biến đã cố định và mệnh đề tuyển $x_i$. Mỗi lần gọi là trung vị của $2k + 1 \ge 8 \ln(4n)$ lần chạy của sơ đồ với $\varepsilon = \frac12$, nên theo mẹo trung vị, nó nằm sai phía của $0$ với xác suất không quá $\frac{1}{4n}$. Theo cận hợp (@thm:union-bound), cả $n$ lần gọi đều đúng với xác suất ít nhất là $\frac34$.
3. Thuật toán chỉ nói "thỏa được" sau khi nó đã kiểm tra phép gán cuối cùng với $\varphi$. Vậy trên một công thức không có nghiệm, nó không bao giờ nói "thỏa được". Bây giờ cho $\varphi$ có một nghiệm, và giả sử mọi lần gọi đều đúng. Ta chứng minh bằng quy nạp theo $i$ rằng $\varphi$ có một nghiệm trùng với $i$ giá trị cố định đầu tiên. Nếu $\varphi$ có một nghiệm như vậy với $x_i = 1$ thì lần gọi là dương và thuật toán đặt $x_i = 1$. Nếu không, nghiệm cho $i - 1$ có $x_i = 0$, và thuật toán đặt $x_i = 0$. Sau $n$ bước, mọi biến đều được cố định, nên phép gán cuối cùng thỏa mãn $\varphi$. Do đó câu trả lời là "thỏa được" với xác suất ít nhất là $\frac34$. Thời gian là $n$ lần gọi có thời gian đa thức.
:::

::: solution exr:cntg-volume

1. Vì $B(0, 1) \subseteq K$, ta có $K_0 = K \cap B(0, 1) = B(0, 1)$. Vì $2^{k/2} \ge r$, ta có $B(0, 2^{k/2}) \supseteq K$, và $K_k = K$.
2. Cho $x \in K_i$. Điểm $x/\sqrt2 = \frac{1}{\sqrt2} x + (1 - \frac{1}{\sqrt2}) \cdot 0$ nằm trên đoạn thẳng từ $0$ đến $x$, nên nó nằm trong $K$, vì $K$ lồi và $0 \in K$. Cũng có $|x/\sqrt2| \le 2^{i/2}/\sqrt2 = 2^{(i-1)/2}$. Vậy $x/\sqrt2 \in K_{i-1}$, tức là $x \in \sqrt2 \, K_{i-1}$. Phép co giãn với hệ số $\sqrt2$ nhân diện tích với $2$, nên $\mathrm{area}(K_i) \le 2 \, \mathrm{area}(K_{i-1})$.
3. Các tập lồng nhau, $K_0 \subseteq \dots \subseteq K_k$, nên
$$
\mathrm{area}(K) = \pi \prod_{i=1}^{k}
    \frac{\mathrm{area}(K_i)}{\mathrm{area}(K_{i-1})} ,
$$
với mỗi thừa số nằm giữa $1$ và $2$ theo phần 2.
4. Trong @lem:cntg-biased-ratios, hãy lấy $u$ là phân phối đều trên $K_i$, tức là diện tích chia cho $\mathrm{area}(K_i)$, và $B = K_{i-1}$. Chứng minh chỉ dùng $|\nu(B) - u(B)| \le \eta$ và $\rho \ge \frac12$, và cả hai đều đúng. Trong @thm:cntg-jvv-counting, với $A_i = K_i$ và $\ell = k$, tỉ lệ $X_i$ của $s$ mẫu độc lập của $K_i$ nằm trong $K_{i-1}$ lại là một tỉ lệ có phân phối nhị thức, và tích thu gọn là $\mathrm{area}(K_0)/\mathrm{area}(K_k) = \pi/\mathrm{area}(K)$. Tính hữu hạn không được dùng ở đâu cả. Vậy dạng thứ hai cho $\pi/Y$ nằm trong phạm vi thừa số $1 \pm \varepsilon$ của $\mathrm{area}(K)$ với xác suất ít nhất là $\frac78$.
5. Các điểm xa nhất của hình vuông là các đỉnh của nó, ở khoảng cách $5\sqrt2 \approx 7.071$, nên $r = 5\sqrt2$. Khi đó $k = \lceil 2\log_2(5\sqrt2) \rceil = \lceil 2\log_2 5 + 1 \rceil = \lceil 5.644 \rceil = 6$. Với $\varepsilon = \frac12$, dung sai là $\frac{1}{72}$, và mỗi tỉ số cần $s = 1152 \cdot 6 \cdot 4 = 27648$ mẫu.
:::

::: solution exr:cntg-lean-median
Giả sử $m < a$. Một số $z_j \le m$ nhỏ hơn $a$, nên nó không nằm trong $[a, b]$. Hai tập chỉ số $\{j : z_j \le m\}$ và $\{j : a \le z_j \le b\}$ rời nhau, và mỗi tập có ít nhất $k + 1$ phần tử. Vậy cùng nhau chúng có ít nhất $2k + 2$ phần tử, nhưng chỉ có $2k + 1$ chỉ số. Đây là một mâu thuẫn, nên $a \le m$. Tương tự, $m > b$ làm cho $\{j : m \le z_j\}$ và $\{j : a \le z_j \le b\}$ rời nhau, nên $m \le b$.

Chứng minh bằng Lean đi theo các bước này. Mã được viết cho Lean 4.36.0 và Mathlib tại commit của [@mathlib2026].

```lean
import Mathlib

theorem median_mem (k : ℕ) (z : Fin (2 * k + 1) → ℝ) (m a b : ℝ)
    (hle : k + 1 ≤ (Finset.univ.filter (fun j => z j ≤ m)).card)
    (hge : k + 1 ≤ (Finset.univ.filter (fun j => m ≤ z j)).card)
    (hin : k + 1 ≤ (Finset.univ.filter (fun j => a ≤ z j ∧ z j ≤ b)).card) :
    a ≤ m ∧ m ≤ b := by
  constructor
  · by_contra h
    rw [not_le] at h
    have hd : Disjoint (Finset.univ.filter (fun j => z j ≤ m))
        (Finset.univ.filter (fun j => a ≤ z j ∧ z j ≤ b)) := by
      rw [Finset.disjoint_filter]
      intro j _ h1 h2
      linarith [h2.1]
    have hu := Finset.card_union_of_disjoint hd
    have hc := Finset.card_le_univ (Finset.univ.filter (fun j => z j ≤ m) ∪
      Finset.univ.filter (fun j => a ≤ z j ∧ z j ≤ b))
    simp only [Fintype.card_fin] at hc
    omega
  · by_contra h
    rw [not_le] at h
    have hd : Disjoint (Finset.univ.filter (fun j => m ≤ z j))
        (Finset.univ.filter (fun j => a ≤ z j ∧ z j ≤ b)) := by
      rw [Finset.disjoint_filter]
      intro j _ h1 h2
      linarith [h2.2]
    have hu := Finset.card_union_of_disjoint hd
    have hc := Finset.card_le_univ (Finset.univ.filter (fun j => m ≤ z j) ∪
      Finset.univ.filter (fun j => a ≤ z j ∧ z j ≤ b))
    simp only [Fintype.card_fin] at hc
    omega
```
:::
