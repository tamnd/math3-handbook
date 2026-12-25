---
title: "Hai hệ quả, và nhiều hơn nữa"
source: content/T3-analytic-number-theory/12-riemann-hypothesis/08-anrh-consequences.md
source_hash: "e869563c"
translator: agent
reviewed_by: ""
---

Giả thuyết cho các cận mạnh trong những bài toán không nhắc tới không điểm. Ta chứng minh hai hệ quả của nó. Một hệ quả là một cận cho số nguyên tố đầu tiên mà tại đó một đặc trưng khác $1$, và hệ quả kia là một cận cho số không phải thặng dư bậc hai nhỏ nhất. Ta phát biểu các hệ quả khác kèm theo nguồn.

## Phi thặng dư nhỏ nhất

Cho $p$ là một số nguyên tố lẻ. [[quadratic-nonresidue|Phi thặng dư bậc hai]] nhỏ nhất modulo $p$ lớn đến mức nào?

::: theorem thm:anrh-ankeny (Ankeny)
Cho $\chi$ là một đặc trưng modulo $q$ với $\chi \neq \chi_0$. Giả sử mọi không điểm của $L(s, \chi)$ với $0 < \sigma < 1$ đều có $\sigma = \frac12$. Khi đó tồn tại một số nguyên tố $\ell$ với $\ell \nmid q$, $\chi(\ell) \neq 1$ và
$$ \ell \le C \log^2 q , $$ {#eq:anrh-ankeny}
trong đó $C$ là một hằng số tuyệt đối.
:::

::: proof
Cho $y \ge 2$, và giả sử $\chi(\ell) = 1$ với mọi số nguyên tố $\ell \le y$ có $\ell \nmid q$. Ta cố định một trọng số $w \ge 0$ thuộc lớp $C^2$, bằng 0 ở ngoài $[\frac12, 1]$, với $W(1) = \int w(u) \, du = 1$. Ta tính tổng $\sum_n \chi(n) \Lambda(n) \, w(\frac ny)$ theo hai cách.

*Bước 1: với các số nguyên tố.* Ta có $\chi(n) = 1$ với mọi lũy thừa nguyên tố $n \le y$ nguyên tố cùng nhau với $q$. Các lũy thừa của các ước nguyên tố của $q$ đóng góp $O(\log q \log y)$ như trong @eq:anxf-imprimitive. Vậy theo định lý số nguyên tố, tổng này là $y + o(y) + O(\log q \log y)$ khi $y \to \infty$.

*Bước 2: với các không điểm.* Gọi $\chi^*$ là đặc trưng nguyên thủy cảm sinh $\chi$. Hàm L của nó có cùng các không điểm với $0 < \sigma < 1$, và việc thay $\chi$ bằng $\chi^*$ chỉ gây ra một sai số $O(\log q \log y)$. Biến đổi Mellin của $w(\frac uy)$ là $y^s W(s)$. Theo @eq:anxf-smooth-perron, tổng cho $\chi^*$ là
$$ - \frac{1}{2\pi i} \int_{2 - i\infty}^{2 + i\infty} \frac{L'}{L}(s, \chi^*) \, W(s) \, y^s \, ds . $$
Ta dời đường lấy tích phân tới $\sigma = -\frac12$, như trong chứng minh của @thm:anxf-smooth. Không có cực điểm tại $1$. Các không điểm trong dải cho $-\sum_\rho W(\rho) y^\rho$, và một không điểm có thể có tại $0$ cho $O(1)$. Trên đường mới, ta có $\frac{L'}{L}(s, \chi^*) = O(\log q(|t| + 2))$ theo @eq:anxf-unit-interval-l và @eq:anxf-local-sum-l. Vì $W(s) = O(\frac{1}{1 + t^2})$ ở đó và trên đường tới hạn, tích phân là $O(y^{-1/2} \log q)$. Mọi $\rho$ đều có phần thực $\frac12$, nên $\sum_\rho W(\rho) y^\rho = O\big( \sqrt y \sum_\rho \frac{1}{1 + \gamma_\rho^2} \big) = O(\sqrt y \log q)$.

*Bước 3: so sánh.* Kết hợp lại, $y + o(y) = O(\sqrt y \log q + \log q \log y) = O(\sqrt y \log q)$. Vậy tồn tại một hằng số tuyệt đối $y_0$ với $\sqrt y = O(\log q)$ khi $y \ge y_0$. Điều này có nghĩa là $y = O(\log^2 q)$, và nó cũng đúng với $y < y_0$, vì $q \ge 3$. Nếu $y = C \log^2 q$ với $C$ đủ lớn, ta có mâu thuẫn.
:::

Chứng minh này không tính $C$.

::: corollary cor:anrh-nonresidue (Phi thặng dư bậc hai nhỏ nhất)
Nếu giả thuyết Riemann tổng quát đúng, thì phi thặng dư bậc hai nhỏ nhất modulo một số nguyên tố lẻ $p$ là $O(\log^2 p)$.
:::

::: proof
Lấy $\chi(n) = \big( \frac np \big)$ và $q = p$. Số nguyên tố $\ell$ của định lý có $\chi(\ell) = -1$.
:::

Phi thặng dư nhỏ nhất luôn là một số nguyên tố, vì tích của các thặng dư là một thặng dư. Gọi $n_p$ là số nguyên tố này. Trong các số nguyên tố $100 < p \le 10^6$, thương $\frac{n_p}{\log^2 p}$ lớn nhất tại $p = 479$. Ở đó $n_p = 13$, và thương bằng $0.3413$. Theo @thm:anls-linnik, các ngoại lệ đối với một cận $p^\varepsilon$ là hiếm, và điều này không cần giả thuyết nào.

- *Các hằng số.* Ankeny chứng minh định lý của ông vào năm 1952 [@ankeny1952]. Năm 1990, Bach đưa ra các hằng số tường minh dưới giả thuyết Riemann tổng quát [@bach1990]: với mọi nhóm con thực sự của $(\mathbb{Z}/q\mathbb{Z})^\times$, có một số nguyên tố $\ell < 2 \log^2 q$ không thuộc nhóm con đó, và có một số như vậy với $\ell \nmid q$ và $\ell < 3 \log^2 q$. Năm 2015, dưới cùng giả thuyết, Lamzouri, Li và Soundararajan chứng minh được $n_p < \log^2 p$ với mọi số nguyên tố $p \ge 5$ [@lamzourietal2015].
- *Phép thử Miller.* Nếu $n$ lẻ và là hợp số, thì các cơ số mà với chúng $n$ vượt qua [[miller-rabin-test|phép thử Miller-Rabin]] nằm trong một nhóm con thực sự modulo $n$. Theo định lý Bach, khi đó có một cơ số $b < 2 \log^2 n$ chứng minh rằng $n$ là hợp số. Vậy giả thuyết tổng quát cho các đặc trưng modulo $n$ cho một phép thử không dùng ngẫu nhiên, chạy trong thời gian đa thức [@miller1976].

## Khoảng cách giữa các không điểm

Với $\alpha \in \mathbb{R}$, đặt
$$ F(\alpha, T) = \Big( \frac{T}{2\pi} \log T \Big)^{-1} \sum_{0 < \gamma, \gamma' \le T} T^{i\alpha(\gamma - \gamma')} \, \frac{4}{4 + (\gamma - \gamma')^2} . $$ {#eq:anrh-pair}
Năm 1973, dưới giả thuyết Riemann, Montgomery chứng minh rằng với mỗi $\alpha$ cố định có $0 < |\alpha| < 1$, ta có $F(\alpha, T) \to |\alpha|$ khi $T \to \infty$ [@montgomery1973]. Định lý này chỉ nói được điều gì đó về $\sum r\big( (\gamma - \gamma') \frac{\log T}{2\pi} \big)$ nếu biến đổi Fourier của $r$ bằng 0 ở ngoài $(-1, 1)$. *Giả thuyết* của ông là một khẳng định khác: $F(\alpha, T) \to 1$ với $|\alpha| \ge 1$. Nó sẽ kéo theo rằng các hiệu của các độ cao đã chuẩn hóa có mật độ
$$ 1 - \Big( \frac{\sin \pi u}{\pi u} \Big)^2 . $$ {#eq:anrh-pair-density}
Đây cũng là mật độ ứng với các trị riêng của các ma trận Hermite ngẫu nhiên cỡ lớn. Các tính toán của Odlyzko rất khớp với nó [@odlyzko1987].

## Một hằng số sẽ phải bằng không

Hàm $\xi(\frac12 + \frac{iz}{2})$ là một tích phân Fourier. Với một thừa số $e^{tu^2}$ ở trong tích phân, ta được một họ $H_t(z)$, trong đó $H_0(z) = \frac18 \xi(\frac12 + \frac{iz}{2})$. Tồn tại một số thực $\Lambda$, gọi là *hằng số de Bruijn-Newman*, sao cho mọi không điểm của $H_t$ đều là số thực khi và chỉ khi $t \ge \Lambda$ [@debruijn1950] [@newman1976]. Giả thuyết Riemann tương đương với $\Lambda \le 0$. Năm 2020, Rodgers và Tao chứng minh rằng $\Lambda \ge 0$ [@rodgerstao2020], và người ta biết rằng $\Lambda \le 0.2$ [@platttrudgian2021].

::: check chk:anrh-consequences
1. Vì sao phi thặng dư bậc hai nhỏ nhất là một số nguyên tố?
2. Chứng minh của @thm:anrh-ankeny dùng $\chi \neq \chi_0$ ở chỗ nào?
3. Phần nào của @eq:anrh-pair-density là một định lý?
:::
