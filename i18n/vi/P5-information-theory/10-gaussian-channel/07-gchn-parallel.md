---
title: "Nhiều kênh, và một dải tần"
source: content/P5-information-theory/10-gaussian-channel/07-gchn-parallel.md
source_hash: "cf943108"
translator: agent
reviewed_by: ""
---

Một modem cho dây đồng chia dải tần của nó thành nhiều kênh hẹp. Một số kênh yên tĩnh, các kênh khác bị một đài phát thanh gây nhiễu. Modem có một ngân sách công suất chung cho tất cả các kênh. Modem nên dùng thêm công suất để cứu các kênh xấu, hay nên nuôi các kênh tốt?

## Phép rót nước (water-filling)

Lấy $k$ kênh Gauss độc lập có các công suất nhiễu $N_1, \ldots, N_k > 0$. Trong mỗi lần dùng, bên gửi đặt một số vào mỗi kênh. Một mã có độ dài $n$ gán cho mỗi thông điệp các số $x_{ij}$ cho lần dùng $i$ và kênh $j$, với $\sum_{i,j} x_{ij}^2 \le nP$. Giới hạn công suất là một ngân sách chung cho tất cả các kênh cộng lại.

Nếu kênh $j$ nhận phần công suất $P_j$ thì @thm:gchn-coding cho kênh này mọi tốc độ nhỏ hơn $C_j = \frac12 \log(1 + \frac{P_j}{N_j})$. Những phần công suất nào cho tổng lớn nhất của các số này? Hãy hình dung một cái bể có đáy ở độ cao $N_j$ tại vị trí $j$. Rót vào bể một lượng nước $P$. Nước lắng xuống ở một mực chung $\nu$, và một vị trí cao hơn $\nu$ thì vẫn khô. @fig:gchn-water cho thấy điều này với các công suất nhiễu 1, 2 và 5 và ngân sách 4.

::: figure fig:gchn-water {fig=p5-gchn-water width=0.8}
Ba kênh có các công suất nhiễu 1, 2 và 5 và ngân sách 4. Các cột tô xám là nhiễu. Nước ở phía trên các cột có lượng là 4 và có mực là 3.5. Kênh thứ ba vẫn khô.
:::

::: theorem thm:gchn-water-filling (Phép rót nước) {lean="none: chưa có trong Mathlib"}
Cho $N_1, \ldots, N_k > 0$ và $P > 0$.

1. Có đúng một $\nu$ với $\sum_j \max(\nu - N_j, 0) = P$.
2. Đặt $P_j = \max(\nu - N_j, 0)$. Trong mọi cách chia công suất $P'_j \ge 0$ với $\sum_j P'_j \le P$, đây là cách chia duy nhất làm cho $\sum_j \frac12 \log(1 + \frac{P'_j}{N_j})$ lớn nhất.
3. Gọi $C$ là tổng lớn nhất này. Mỗi tốc độ nhỏ hơn $C$ đều đạt được với ngân sách $P$, và không có tốc độ nào lớn hơn $C$ đạt được.
:::

::: proof
*Mực nước.* Tổng trong phần 1 là một hàm liên tục của $\nu$. Hàm này bằng 0 cho đến khi $\nu$ bằng $N_j$ nhỏ nhất, và từ đó trở đi tăng ngặt và không bị chặn. Vậy theo @thm:intermediate-value, hàm nhận giá trị $P$ đúng một lần. Nói riêng, $\nu > 0$.

*Các phần công suất.* Vì $\ln t \le t - 1$, với dấu bằng chỉ khi $t = 1$, ta có
$$ \ln \Big( 1 + \frac{P'_j}{N_j} \Big) - \ln \Big( 1 + \frac{P_j}{N_j} \Big) = \ln \frac{N_j + P'_j}{N_j + P_j} \le \frac{P'_j - P_j}{N_j + P_j} \le \frac{P'_j - P_j}\nu . $$ {#eq:gchn-water}
Khi $P_j > 0$, bước cuối là một đẳng thức, vì $N_j + P_j = \nu$. Khi $P_j = 0$, ta có $N_j \ge \nu$ và $P'_j \ge 0$, nên bước cuối cũng đúng. Tổng theo $j$ không vượt quá $\frac1\nu (\sum_j P'_j - P) \le 0$. Nếu tổng này bằng 0 thì bất đẳng thức thứ nhất là đẳng thức với mỗi $j$, và do đó $P'_j = P_j$.

*Các tốc độ nhỏ hơn $C$.* Cho $0 \le R < C$ và đặt $R_j = \frac RC \, C_j$. Với mỗi kênh có $P_j > 0$, lấy các mã của @thm:gchn-coding có tốc độ $R_j < C_j$ và công suất $P_j$. Các kênh khác luôn gửi 0. Một thông điệp là một bộ gồm một phần cho mỗi kênh. Có ít nhất $2^{n \sum_j R_j} = 2^{nR}$ bộ, và mỗi bộ có tổng công suất không vượt quá $\sum_j n P_j = nP$. Bên nhận giải mã từng kênh một. Theo cận hợp (@thm:union-bound), sai số lớn nhất không vượt quá tổng của nhiều nhất $k$ sai số, và mỗi sai số đó dần tới 0.

*Các tốc độ lớn hơn $C$.* Lấy một mã có $M \ge 2$ thông điệp và sai số trung bình $e$. Ta dùng @lem:gchn-product-bound cho $nk$ vị trí của mã này, với $Q = \mathcal{N}(0, N_j + P_j)$ trong kênh $j$. Cố định một thông điệp và đặt $a_j = \sum_i x_{ij}^2$. Theo @eq:gchn-normal-divergence, các độ phân kỳ trong kênh $j$ có tổng là $nC_j + \frac{\log e}2 \cdot \frac{a_j - nP_j}{N_j + P_j}$. Như trong @eq:gchn-water, tổng này không vượt quá $nC_j + \frac{\log e}{2\nu} (a_j - nP_j)$. Tổng theo $j$ không vượt quá $nC$, vì $\sum_j a_j \le nP$. Vậy $(1 - e) \log M - 1 \le nC$. Với tốc độ $R > C$, điều này cho $e \ge 1 - \frac CR - \frac1{nR}$, và $e$ không thể dần tới 0.
:::

::: example ex:gchn-water (Ba kênh)
Cho các công suất nhiễu là 1, 2 và 5 và $P = 4$. Nếu chỉ hai kênh đầu bị ngập thì $(\nu - 1) + (\nu - 2) = 4$, nên $\nu = 3.5$. Mực này thấp hơn 5, đúng như cần có. Các phần công suất là 2.5, 1.5 và 0, và tổng là $\frac12 \log 3.5 + \frac12 \log 1.75 = 1.307$ bit cho mỗi lần dùng. Chia đều, mỗi kênh một phần $\frac43$, chỉ cho 1.150.
:::

Vậy modem nuôi các kênh tốt trước. Các kênh có nhiều nhiễu không nhận được gì cho đến khi mực nước lên tới chúng. Nếu $P$ lớn thì mọi kênh đều ngập, và các phần công suất chỉ chênh nhau đúng bằng mức chênh lệch của nhiễu (@exr:gchn-large-power).

## Từ một dải tần đến các số

Một tín hiệu theo thời gian là một hàm $f(t)$, không phải là một danh sách các số. Cho $W > 0$. Ta nói rằng $f$ *nằm trong dải tần* $W$ nếu $f$ liên tục và bình phương khả tích, và phép biến đổi Fourier của $f$ bằng 0 tại mọi tần số lớn hơn $W$ và mọi tần số nhỏ hơn $-W$. Định lý lấy mẫu được chứng minh trong N8 Giải tích Fourier, ở chương về phép lấy tổng Poisson. Định lý này nói rằng một hàm $f$ như vậy được xác định hoàn toàn bởi các giá trị của nó tại các thời điểm $\frac n{2W}$:
$$ f(t) = \sum_{n \in \mathbb{Z}} f\Big( \frac n{2W} \Big) \operatorname{sinc}(2Wt - n) , \qquad \int f(t)^2 \, dt = \frac1{2W} \sum_{n \in \mathbb{Z}} f\Big( \frac n{2W} \Big)^2 , $$ {#eq:gchn-sampling}
với $\operatorname{sinc}(u) = \frac{\sin \pi u}{\pi u}$ và $\operatorname{sinc}(0) = 1$. Theo chiều kia, mỗi cách chọn hữu hạn mẫu, với các mẫu khác bằng 0, cho một tín hiệu trong dải tần. Một dải tần có độ rộng $W$ bắt đầu từ một tần số khác, như dải tần của một đường dây điện thoại, có thể được dời về 0, và số mẫu vẫn giữ nguyên [@shannon1949b].

Vậy bên gửi trong dải tần này chọn $2W$ số thực trong mỗi giây. Theo công thức thứ hai, nếu trung bình bình phương của các mẫu không vượt quá $P$ thì công suất trung bình của tín hiệu không vượt quá $P$. Có một điểm cần cẩn thận. Một tín hiệu trong dải tần mà bằng 0 trước một thời điểm nào đó và sau một thời điểm nào đó thì bằng 0 ở mọi nơi. Vậy một tín hiệu có $2WT$ mẫu tự do không vừa trong đúng $T$ giây. Tín hiệu đó có các đuôi nhỏ ở bên ngoài. Ta không theo đuổi câu hỏi này xa hơn, và ta phát biểu kết quả cho các mẫu.

*Mô hình.* Bên gửi chọn $2W$ số trong mỗi giây. Trong $T$ giây có $n = 2WT$ số, và trung bình bình phương của tất cả các số này không vượt quá $P$. Nhiễu của mỗi mẫu có phân phối $\mathcal{N}(0, N_0 W)$, và các mẫu của nhiễu độc lập. Số $N_0$ là công suất của nhiễu trong một dải tần 1 Hz. Vậy nhiễu tăng theo dải tần, nhưng công suất của tín hiệu thì không.

::: corollary cor:gchn-band (Số bit trong một giây) {lean="none: chưa có trong Mathlib"}
Trong mô hình với $2W$ mẫu trong một giây, đặt
$$ C_W = W \log \Big( 1 + \frac P{N_0 W} \Big) . $$ {#eq:gchn-band}

1. Cho $n = 2WT$ là một số nguyên, và gửi $rT$ bit trong $T$ giây. Nếu $r < C_W$ thì tồn tại các mã như vậy có sai số lớn nhất dần tới 0 khi $T \to \infty$. Nếu $r > C_W$ thì sai số trung bình của mọi mã như vậy dần tới 1.
2. Số $C_W$ tăng ngặt theo $W$, và $C_W \to \frac P{N_0} \log e$ khi $W \to \infty$.
3. Cho $r > 0$, và gọi $E_b = \frac Pr$ là năng lượng cho một bit. Nếu các mã cho tốc độ $r$ có sai số dần tới 0 thì $\frac{E_b}{N_0} > \ln 2 = 0.693$.
:::

::: proof
*Phần 1.* Tốc độ cho mỗi mẫu là $\frac{rT}n = \frac r{2W}$. Ranh giới cho một mẫu là $\frac1{2W} C_W = \frac12 \log(1 + \frac P{N_0 W})$. Vậy @thm:gchn-coding và @thm:gchn-strong-converse cho hai nửa.

*Phần 2.* Đặt $t = \frac P{N_0 W}$. Khi đó $C_W = \frac P{N_0} \log e \cdot \frac{\ln(1 + t)}t$, và $\frac{\ln(1 + t)}t = \int_0^1 \frac{ds}{1 + st}$. Tích phân này giảm ngặt theo $t$ và dần tới 1 khi $t \to 0$. Và $t$ giảm về 0 khi $W$ tăng.

*Phần 3.* Theo phần 1 ta có $r \le C_W$, và số này nhỏ hơn $\frac P{N_0} \log e$. Vậy $\frac{E_b}{N_0} = \frac P{r N_0} > \frac1{\log e} = \ln 2$.
:::

Tính bằng đêxiben, $\ln 2$ là $-1.59$ dB. Trong mô hình này, không đường truyền vô tuyến nào có thể hoạt động với năng lượng cho một bit nhỏ hơn mức đó, dù dải tần rộng đến đâu. @fig:gchn-band vẽ $C_W$.

::: figure fig:gchn-band {fig=p5-gchn-band width=0.8}
Số $C_W$ theo độ rộng $W$ của dải tần, với $\frac P{N_0} = 1$. Khi $W$ nhỏ, đường cong dốc. Khi $W$ lớn, đường cong đến gần giới hạn $\log e = 1.443$, là đường nét đứt.
:::

::: example ex:gchn-telephone (Đường dây điện thoại)
Cho $W = 3100$ và $\frac P{N_0 W} = 1000$. Khi đó $C_W = 3100 \log 1001 = 30898$ bit trong một giây, đúng như @sec:gchn-opening đã hứa. Công suất gấp đôi cho 33996, chỉ nhiều hơn 3098. Dải tần rộng gấp đôi với cùng công suất cho 55606, mặc dù khi đó mỗi mẫu có nhiễu gấp đôi. Với một dải tần rộng vô hạn, giới hạn là $3100000 \cdot \log e = 4472355$ bit trong một giây.
:::

::: check chk:gchn-parallel
1. Hai kênh có nhiễu 1 và 4, và ngân sách là 2. Tìm $\nu$ và các phần công suất. Kể từ ngân sách nào thì kênh thứ hai nhận được công suất?
2. Vì sao với ngân sách trong @thm:gchn-water-filling, không có nghiệm nào có mực nước thấp hơn $N_j$ nhỏ nhất?
3. Một đường truyền có $\frac{E_b}{N_0} = 0.5$. @cor:gchn-band nói gì về đường truyền này?
4. Một dải tần trở nên rộng gấp đôi, và công suất cũng trở nên lớn gấp đôi. Số $C_W$ thay đổi thế nào?
:::
