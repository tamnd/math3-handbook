---
title: "Từ đặc số p đến đặc số 0"
source: content/F8-model-theory/05-algebraically-closed-fields/08-acfm-lefschetz.md
source_hash: "0c5ffacd"
translator: agent
reviewed_by: ""
---

Một câu về các đa thức đúng trên $\mathbb{C}$ khi và chỉ khi câu ấy đúng trên bao đóng đại số của $\mathbb{F}_p$ với mọi $p$ trừ hữu hạn $p$. Đây là **nguyên lý Lefschetz** dưới dạng mà logic chứng minh. F2 chứng minh bốn dạng tương đương của nguyên lý này (@lem:dfn-lefschetz). Mục này thêm một dạng thứ năm với siêu tích, đưa ra một ví dụ về điều mà nguyên lý không nói, và dùng nguyên lý cùng với tính compact để chặn các bậc.

## Năm dạng

Trong mục này $\overline{\mathbb{F}_p}$ là một bao đóng đại số của $\mathbb{F}_p$, và $\mathcal{P}$ là tập các số nguyên tố.

::: theorem thm:acfm-lefschetz (Nguyên lý Lefschetz)
Với mỗi câu $\sigma$ của $\mathcal{L}_{\mathrm{ring}}$, các phát biểu sau tương đương.

1. Ta có $\mathbb{C} \models \sigma$.
2. Ta có $\operatorname{ACF}_0 \models \sigma$.
3. Có một số $N$ sao cho $\operatorname{ACF}_p \models \sigma$ với mỗi số nguyên tố $p > N$.
4. Ta có $\operatorname{ACF}_p \models \sigma$ với vô hạn số nguyên tố $p$.
5. Ta có $\prod_{p \in \mathcal{P}} \overline{\mathbb{F}_p} / U \models \sigma$ với mỗi siêu lọc không chính $U$ trên $\mathcal{P}$.
:::

::: proof
Các phát biểu từ 1 đến 4 tương đương theo @lem:dfn-lefschetz. Đặt $L_U = \prod_p \overline{\mathbb{F}_p} / U$.

Từ 3 đến 5. Một siêu lọc không chính không chứa tập hữu hạn nào (@prop:club-finite-principal), nên chứa mỗi tập có phần bù hữu hạn. Theo 3, tập $\{p : \overline{\mathbb{F}_p} \models \sigma\}$ chứa tập $\{p : p > N\}$, một tập có phần bù hữu hạn, nên thuộc $U$. Theo @thm:lsk-los, $L_U \models \sigma$.

Từ 5 đến 2. Trên $\mathcal{P}$ có các siêu lọc không chính (@thm:club-ultrafilter-exists, áp dụng cho lọc các tập có phần bù hữu hạn). Với một siêu lọc như thế, $L_U$ là một trường đóng đại số đặc số $0$, theo @thm:lsk-los như trong @ex:ulpr-complex. Vậy $L_U \models \operatorname{ACF}_0$ và $L_U \models \sigma$. Vì $\operatorname{ACF}_0$ đầy đủ (@cor:acfm-complete), lý thuyết này không có hệ quả $\neg \sigma$, nên có hệ quả $\sigma$.
:::

Chứng minh từ 5 đến 2 chỉ dùng một siêu lọc. Vậy phát biểu 5 đúng với mỗi siêu lọc không chính $U$ nếu phát biểu ấy đúng với một siêu lọc như thế. Theo @ex:ulpr-complex, $L_U$ đẳng cấu với $\mathbb{C}$, vì $L_U$ có $2^{\aleph_0}$ phần tử (@thm:ulpr-size-countable) và các trường đóng đại số có cùng một đặc số và cùng một cỡ không đếm được thì đẳng cấu với nhau (@prop:mstr-spectra). @fig:acfm-bridge vẽ năm dạng này.

::: figure fig:acfm-bridge {fig=f8-acfm-bridge width=0.95}
Các trường $\overline{\mathbb{F}_p}$ trên một đường gồm các số nguyên tố, và trường $\mathbb{C}$ ở cuối. Một câu đúng với mọi $p > N$ thì đúng trong siêu tích theo mỗi siêu lọc không chính $U$, và do đó đúng trong $\mathbb{C}$. Hình vẽ bỏ qua các cỡ: mỗi trường $\overline{\mathbb{F}_p}$ đếm được, còn $\mathbb{C}$ thì không.
:::

::: example ex:acfm-lefschetz-limits (Điều mà nguyên lý không nói)
1. Mỗi phần tử của $\overline{\mathbb{F}_p}$ đại số trên $\mathbb{F}_p$, còn $\mathbb{C}$ có các phần tử siêu việt. Ở đây không có mâu thuẫn: “mỗi phần tử đại số trên trường nguyên tố” là một tuyển vô hạn trên mọi đa thức, và không câu nào nói được điều đó. Trong $L_U$, nếu bậc của $a_p$ trên $\mathbb{F}_p$ tiến tới vô hạn thì lớp của dãy $(a_p)$ là siêu việt trên $\mathbb{Q}$. Thật vậy, cho $h \neq 0$ là một đa thức hệ số nguyên bậc $e$. Với mọi $p$ đủ lớn, $h$ modulo $p$ là một đa thức khác đa thức không có bậc không quá $e$, và $a_p$ không là nghiệm của đa thức này. Vậy $h$ khác $0$ tại lớp ấy, theo @thm:lsk-los.
2. Câu “$x \mapsto x^3$ là đơn ánh” đúng trong $\overline{\mathbb{F}_3}$, ở đó ánh xạ này là ánh xạ Frobenius. Với $p \neq 3$, đa thức $x^2 + x + 1$ có một nghiệm $\omega \neq 1$, vì $\omega = 1$ sẽ cho $3 = 0$. Khi đó $\omega^3 = 1 = 1^3$. Vậy câu này đúng với một $p$, và sai trong $\mathbb{C}$, như các dạng 3 và 4 dự đoán.
:::

## Cận nhờ tính compact

Định lý không điểm nói rằng các đa thức $f_1, \dots, f_r$ không có không điểm chung thì có một chứng chỉ $1 = g_1 f_1 + \dots + g_r f_r$. Tính compact chỉ ra rằng bậc của các $g_i$ có một cận chỉ phụ thuộc vào dạng của bài toán.

::: corollary cor:acfm-degree-bound (Một cận đều cho định lý không điểm)
1. Với mọi $n, r, d \geq 1$, có một số $D$ với tính chất sau. Cho $K$ là một trường bất kỳ, $\overline{K}$ là một bao đóng đại số của $K$, và $f_1, \dots, f_r \in K[x_1, \dots, x_n]$ là các đa thức bậc không quá $d$ không có không điểm chung trong $\overline{K}^n$. Khi đó có $g_1, \dots, g_r \in K[x]$ bậc không quá $D$ sao cho $1 = g_1 f_1 + \dots + g_r f_r$.
2. Với mọi $n, r, d \geq 1$, có các số $m \geq 1$ và $D'$ với tính chất sau. Cho $K$ là một trường, và cho $f, f_1, \dots, f_r \in K[x]$ là các đa thức bậc không quá $d$. Nếu $f$ bằng $0$ tại mỗi không điểm chung của các $f_i$ trong $\overline{K}^n$, thì có các $h_i \in K[x]$ bậc không quá $D'$ sao cho $f^m = h_1 f_1 + \dots + h_r f_r$.
:::

::: proof
1. Trước hết cho $K$ là một trường đóng đại số. Gọi $c$ là một bộ biến cho các hệ số của $r$ đa thức $f_{c, i}$ bậc không quá $d$ theo $x$. Gọi $\tau_D(c)$ là công thức nói rằng có $g_1, \dots, g_r$ bậc không quá $D$ sao cho $\sum_i g_i f_{c, i} = 1$. Đây đúng là một công thức: công thức nói rằng các hệ số của các $g_i$ tồn tại, và mỗi hệ số của $\sum_i g_i f_{c, i} - 1$, một đa thức theo các hệ số ấy và theo $c$, bằng $0$. Nếu $D \leq D'$, thì $\tau_D(c) \rightarrow \tau_{D'}(c)$ đúng trong mỗi trường. Gọi $\zeta(c)$ là công thức $\neg \exists x \, \bigwedge_i f_{c, i}(x) = 0$. Ta dùng tính compact trong bốn bước.

*Các ký hiệu mới:* các hằng $c$. *Các câu:* $\Sigma = \operatorname{ACF} \cup \{\zeta(c)\} \cup \{\neg \tau_D(c) : D \geq 0\}$. Tập $\Sigma$ không có mô hình: trong một mô hình, các $f_{c, i}$ không có không điểm chung, nên theo @thm:acfm-nullstellensatz iđêan mà chúng sinh ra là toàn bộ vành, và $\tau_D(c)$ đúng với một $D$ nào đó. *Một phần hữu hạn:* theo @thm:lsk-compactness, có một phần hữu hạn không có mô hình. Phần này chứa $\neg \tau_D(c)$ với hữu hạn $D$, và công thức $\neg \tau_D(c)$ ứng với $D$ lớn nhất trong số đó kéo theo các công thức còn lại. Vậy $\operatorname{ACF} \cup \{\zeta(c), \neg \tau_D(c)\}$ không có mô hình. *Một mô hình của phần hữu hạn:* một trường đóng đại số với các hệ số $c$ thỏa mãn $\zeta(c)$ và không thỏa mãn $\tau_D(c)$ sẽ là một mô hình như thế. Vậy $\operatorname{ACF} \models \forall c \, (\zeta(c) \rightarrow \tau_D(c))$.

Bây giờ cho $K$ là một trường bất kỳ, và giả sử các $f_i$ không có không điểm chung trong $\overline{K}^n$. Theo bước đầu có các $g_i \in \overline{K}[x]$ bậc không quá $D$ sao cho $\sum_i g_i f_i = 1$. Vậy hệ tuyến tính cho các hệ số của các $g_i$ có một nghiệm trong $\overline{K}$. Các hệ số của hệ này nằm trong $K$. Chạy @alg:gauss-jordan trên ma trận mở rộng của hệ. Lần chạy chỉ dùng các phép toán của trường trên các phần tử của ma trận, nên lần chạy trên $K$ và lần chạy trên $\overline{K}$ giống nhau. Cột cuối cùng không phải là cột trụ, vì một phần tử trụ ở đó sẽ cho một hàng $0 = 1$, mà hàng này không có nghiệm trong $\overline{K}$. Vậy ta có thể giải ra các biến của các cột trụ khi cho các biến tự do bằng $0$, và ta được một nghiệm trong $K$.

2. Nếu $f = 0$, lấy $h_i = 0$. Giả sử $f \neq 0$. Gọi $D_1$ là số của phần 1 ứng với $n + 1$ biến, $r + 1$ đa thức và bậc $d + 1$, và đặt $m = \max(1, D_1)$. Các đa thức $f_1, \dots, f_r, 1 - t f$ không có không điểm chung trong $\overline{K}^{n + 1}$. Vậy $1 = \sum_i g_i f_i + g_0 (1 - t f)$ với các $g_i \in K[x, t]$ bậc không quá $D_1$. Như trong chứng minh của @thm:acfm-nullstellensatz, $f^m = \sum_i h_i f_i$ với $h_i = f^m g_i(x, 1/f)$. Nếu $g_i = \sum_j g_{ij} t^j$, thì $h_i = \sum_j g_{ij} f^{m - j}$ có bậc không quá $D_1 + m d$. Vậy ta có thể lấy $D' = (d + 1) m$.
:::

Bước thứ hai của chứng minh phần 1 chỉ ra rằng một chứng chỉ trên $\overline{K}$ cho ta một chứng chỉ trên $K$. Vậy phần 1 chứa định lý không điểm cho mọi trường: các đa thức trên $K$ không có không điểm chung trong $\overline{K}^n$ thì sinh ra $K[x]$. Tính compact không cho giá trị nào của $D$. A7 phát biểu các cận tường minh từ đại số, trong đó có một cận từ bài báo “Sharp effective Nullstellensatz” của Kollár [@kollar1988].

::: check chk:acfm-lefschetz
1. Câu $\forall x \, \exists y \, (y^2 = x)$ có đúng trong $\overline{\mathbb{F}_2}$ không? Có đúng trong $\mathbb{C}$ không? Điều này có phù hợp với định lý không?
2. Vì sao phần 1 của hệ quả cần giả thiết “không có không điểm chung trong $\overline{K}$” mà không phải “không có không điểm chung trong $K$”?
3. Với $n = 1$, $r = 2$ và $d = 1$, tìm $D$ nhỏ nhất dùng được cho mọi trường.
:::
