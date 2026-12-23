---
title: "Dao động tử phi điều hòa"
source: content/N12-spectral-theory/07-perturbation-theory/07-krel-anharmonic.md
source_hash: "136f7071"
translator: agent
reviewed_by: ""
---

Gọi $H_{osc}$ là dao động tử của @ex:sadj-oscillator. Với $\beta \ge 0$, đặt
$$ H(\beta) = H_{osc} \dotplus \beta x^4 , $$ {#eq:krel-anharmonic}
là tổng dạng của @exr:qfrm-form-sum, với dạng $\lVert u' \rVert^2 + \lVert x u \rVert^2 + \beta \lVert x^2 u \rVert^2$. Nó tự liên hợp và $H(\beta) \ge 1$. Chương 8 chứng minh rằng $H(\beta)$ có giải thức compact, nên trị riêng nhỏ nhất $E(\beta)$ của nó là cô lập. Trị riêng này là đơn, vì hai nghiệm thuộc $L^2$ của $-u'' + (x^2 + \beta x^4) u = E u$ có định thức Wronski không đổi, và định thức này dần tới $0$.

Các nhà vật lý đã tính chuỗi của $E(\beta)$ như một mô hình của lý thuyết trường. Nhưng $x^4$ quá lớn đối với @sec:krel-analytic. Hàm $u = (1 + x^2)^{-3/2}$ có $u'' \in L^2$ và $x^2 u \in L^2$, nên $u \in D(H_{osc})$ (lấy $\chi \in C_c^\infty(\mathbb{R})$ với $\chi = 1$ trên $[-1, 1]$: các hàm $\chi(x/k) u$ thuộc $C_c^\infty(\mathbb{R})$ và hội tụ tới $u$ theo chuẩn đồ thị), nhưng $x^4 u \notin L^2$. Vậy $H_{osc} + \beta x^4$ không xác định trên $D(H_{osc})$: họ này không thuộc kiểu (A) tại $\beta = 0$, và @thm:krel-rellich không áp dụng được ở đó.

Dấu hiệu xấu thứ hai là một lập luận của Dyson. Với $\beta < 0$, thế $x^2 + \beta x^4$ dần tới $-\infty$, và dạng không bị chặn dưới (@exr:krel-divergence). Vậy ta không thể mong $E(\beta)$ giải tích trên một đĩa quanh $0$.

## Chuỗi

Tuy vậy, các hệ số Rayleigh-Schrödinger vẫn tính được. Hệ số đầu tiên là giá trị kỳ vọng của $x^4$ ở hàm Gauss $g_0 = \pi^{-1/4} e^{-x^2/2}$:
$$ E_1 = \langle g_0, x^4 g_0 \rangle = \frac{1}{\sqrt\pi} \int_{\mathbb{R}} x^4 e^{-x^2} \, dx = \frac34 . $$
Bender và Wu tìm ra một công thức truy hồi cho mọi hệ số (@alg:krel-bender-wu), với các giá trị hữu tỉ chính xác:
$$ E(\beta) \sim 1 + \frac34 \beta - \frac{21}{16} \beta^2 + \frac{333}{64} \beta^3 - \frac{30885}{1024} \beta^4 + \frac{916731}{4096} \beta^5 - \cdots . $$ {#eq:krel-anharmonic-series}
Các hệ số đổi dấu luân phiên và tăng như giai thừa. Bender và Wu đã tìm được [@benderwu1969]
$$ E_k \approx (-1)^{k+1} \sqrt{\frac{24}{\pi^3}} \, \Big( \frac32 \Big)^k \, \Gamma\big( k + \tfrac12 \big) \qquad (k \to \infty) , $$ {#eq:krel-bender-wu}
nên $|E_{k+1} / E_k| \approx \frac32 k$, và chuỗi có bán kính hội tụ $0$. Ta phát biểu điều này mà không chứng minh; @exr:krel-divergence kiểm tra các tỉ số. Tại $k = 30$, tỉ số của $E_k$ và vế phải vào khoảng $0.954$.

Simon chứng minh rằng @eq:krel-anharmonic-series là một *chuỗi tiệm cận* [@reedsimon1978, Chapter XII]: với mọi $K$ có một $C_K$ sao cho
$$ \Big| E(\beta) - \sum_{k=0}^{K} E_k \beta^k \Big| \le C_K \beta^{K+1} \qquad (0 \le \beta \le 1) . $$
Với $\beta$ nhỏ, các số hạng giảm rồi tăng (@fig:krel-anharmonic); tổng riêng tốt nhất dừng ở gần số hạng nhỏ nhất, và sai số nhỏ nhất có cỡ bằng số hạng nhỏ nhất. Tỉ số của hai số hạng liên tiếp vào khoảng $\frac32 k \beta$, nên số hạng nhỏ nhất ở gần $k = 2/(3\beta)$. Với $\beta = 0.01$, tổng riêng bậc $8$ đã cách $E(\beta)$ không quá $3 \cdot 10^{-12}$. Với $\beta = 0.1$, sai số không bao giờ nhỏ hơn $9.8 \cdot 10^{-4}$, xấp xỉ bằng giá trị ở bậc $6$. Với $\beta = 1$, sai số tăng ngay từ bậc $1$ (@sec:krel-computing). Với $\beta$ lớn hơn, người ta dùng xấp xỉ Padé, là các hàm hữu tỉ có chuỗi Taylor trùng với @eq:krel-anharmonic-series tới một bậc cho trước. Với chuỗi này, chúng hội tụ tới $E(\beta)$ với mọi $\beta > 0$ [@simon1991].

::: figure fig:krel-anharmonic {fig=n12-krel-anharmonic width=0.95}
(a) Năng lượng chính xác $E(\beta)$ của trạng thái cơ bản của @eq:krel-anharmonic, được tính như trong @sec:krel-computing, và các tổng riêng của @eq:krel-anharmonic-series từ bậc $1$ đến bậc $4$, với $0 \le \beta \le 0.5$. Các tổng riêng bậc cao hơn rời xa $E(\beta)$ sớm hơn. (b) Sai số $|E(\beta) - \sum_{k \le K} E_k \beta^k|$ theo $K$, trên thang lôgarit, với $\beta = 0.01$ và $\beta = 0.1$. Với $\beta = 0.1$, sai số nhỏ nhất tại $K = 6$ rồi sau đó tăng.
:::

## Hiệu ứng Stark

Trường hợp xấu nhất là hiđrô trong một điện trường không đổi, $-\Delta - \frac{1}{|x|} + \beta x_3$. Các số hạng đầu tiên trong chuỗi của nó do Schrödinger tính năm 1926 khớp với độ dịch chuyển đo được của các vạch phổ. Nhưng với $\beta \ne 0$, thế dần tới $-\infty$ theo một hướng, phổ là toàn bộ $\mathbb{R}$, và không có trị riêng nào [@reedsimon1978, Chapter XII]. Chuỗi là tiệm cận, nhưng nó mô tả một trạng thái phân rã, không phải một trị riêng.

::: check chk:krel-anharmonic
1. Với $\langle g_0, x^2 g_0 \rangle = \frac12$ và $\langle g_0, x^4 g_0 \rangle = \frac34$, tính năng lượng của vectơ thử $g_0$ đối với $H(\beta)$, và so sánh với $1 + \frac34 \beta$.
2. Với $\beta = 0.1$, dùng @eq:krel-anharmonic-series để tìm số hạng nhỏ nhất trong các số hạng $|E_k| \beta^k$ với $1 \le k \le 5$, và giải thích vì sao các số hạng lại tăng khi $k$ lớn.
:::
