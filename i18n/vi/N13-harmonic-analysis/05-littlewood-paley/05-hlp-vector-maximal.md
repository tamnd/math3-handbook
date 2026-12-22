---
title: "Nhiều hàm cực đại cùng một lúc"
source: content/N13-harmonic-analysis/05-littlewood-paley/05-hlp-vector-maximal.md
source_hash: "0e51ef38"
translator: agent
reviewed_by: ""
---

Hàm cực đại không tuyến tính, nên @prop:hlp-marcinkiewicz-zygmund không nói gì về nó. Nhưng ta cần một cận cho các danh sách hàm cực đại nếu mỗi mảnh $\Delta_j f$ được thay bởi một trung bình riêng của nó. Với $r = \infty$ có ngay một cận: $\sup_j Mf_j \le M(\sup_j |f_j|)$.

::: theorem thm:hlp-fefferman-stein (Fefferman-Stein) {lean="none: new; the Carleson project has the maximal theorem but not for sequences"}
Cho $1 < p, r < \infty$. Có một hằng số $C$ chỉ phụ thuộc vào $n$, $p$ và $r$ sao cho với mọi dãy $(f_j)$ các hàm đo được trên $\mathbb{R}^n$
$$ \Big\lVert \Big( \sum_j (Mf_j)^r \Big)^{1/r} \Big\rVert_p \le C \, \Big\lVert \Big( \sum_j |f_j|^r \Big)^{1/r} \Big\rVert_p . $$ {#eq:hlp-fefferman-stein}
:::

Đây là **bất đẳng thức cực đại giá trị vectơ**. Trường hợp $p = r$ là định lý cực đại cho mỗi $f_j$. Với $p > r$ ta thử tổng của các $(Mf_j)^r$ với một hàm trọng $w$, và @thm:hmx-weighted chuyển toán tử cực đại từ các $f_j$ sang $w$. Không có bước như vậy với $p < r$. Ở đó ta chứng minh một cận yếu tại $p = 1$, rồi nội suy giữa $1$ và $r$.

::: proof
Cho vế phải hữu hạn. Khi đó mỗi $f_j$ thuộc $L^p$. Theo sự hội tụ đơn điệu chỉ cần xét hữu hạn hàm $f_1, \dots, f_N$, với $C$ không phụ thuộc vào $N$. Đặt $F = \big( \sum_j |f_j|^r \big)^{1/r}$.

*Trường hợp $p = r$.* Theo @prop:ldiff-maximal-lp, $\sum_j \int (Mf_j)^r \, dx \le C \sum_j \int |f_j|^r \, dx$.

*Trường hợp $p > r$.* Cho $q$ là số mũ liên hợp của $\frac pr$, và cho $w \ge 0$ là một hàm đơn giản với $\lVert w \rVert_q \le 1$. Theo @eq:hmx-weighted-strong với số mũ $r$, bất đẳng thức Hölder và định lý cực đại trong $L^q$, $1 < q < \infty$,
$$ \int \sum_j (Mf_j)^r \, w \, dx \le C \int F^r \, Mw \, dx \le C \, \lVert F^r \rVert_{p/r} \lVert Mw \rVert_q \le C' \lVert F \rVert_p^r . $$ {#eq:hlp-weight-duality}
Với một hàm đơn giản phức $h$ ta dùng $w = |h|$. Hàm $\sum_j (Mf_j)^r$ thuộc $L^{p/r}$, nên @lem:hip-converse chặn chuẩn của nó ở đó bởi $C' \lVert F \rVert_p^r$. Lấy căn bậc $r$, ta được khẳng định.

*Trường hợp $p < r$.* @exr:hlp-fs-small-p chứng minh với $F \in L^1(\mathbb{R}^n)$ và $\alpha > 0$
$$ \Big| \Big\{ \Big( \sum_j (Mf_j)^r \Big)^{1/r} > \alpha \Big\} \Big| \le \frac{C}{\alpha} \int F \, dx . $$ {#eq:hlp-fs-weak}
Ở ngoài các hình lập phương dừng của $F$ ở độ cao $\alpha$ ta có $F \le \alpha$, và trường hợp $p = r$ là đủ. Ở trong ta thay mỗi $|f_j|$ bởi các trung bình của nó trên các hình lập phương. Ở xa các hình lập phương, điều này chỉ thay đổi $Mf_j$ theo một thừa số hằng. Khi đó @thm:hip-marcinkiewicz cho cận giữa các số mũ $1$ và $r$.
:::

Nếu $k$ có một hàm trội xuyên tâm khả tích, thì $\sup_t |f_j * k_t| \le C Mf_j$ theo @thm:hmx-majorant. Vậy định lý chặn mọi danh sách $(f_j * k_{t_j})_j$, với các tỉ lệ $t_j$ khác nhau cho các $j$ khác nhau. Với $r = 1$ định lý sai.

::: example ex:hlp-many-intervals (Nhiều khoảng ngắn)
Cho $n = 1$, và cho $f_j$ là hàm chỉ thị của $[\frac{j-1}{N}, \frac jN)$ với $1 \le j \le N$. Khi đó $\sum_j f_j = 1_{[0, 1)}$ có chuẩn $1$ trong mỗi $L^p$. Tại điểm giữa của khoảng thứ $i$, khoảng tốt nhất cho $Mf_j$ kết thúc tại đầu xa của khoảng thứ $j$. Vậy $Mf_j = \frac{1}{2|i - j| + 1}$ ở đó. Với $N = 2K + 1$ và khoảng ở giữa
$$ \sum_{j=1}^N Mf_j\big( \tfrac12 \big) = 1 + 2 \sum_{m=1}^{K} \frac{1}{2m + 1} , $$ {#eq:hlp-many-intervals}
và tổng này tăng như $\log N$. Nó là $2.5746$ với $N = 9$ và $4.8755$ với $N = 99$. @exr:hlp-fs-one cho thấy tổng ít nhất là $\frac12 \log N$ trên cả $[0, 1)$. Với $r > 1$ tổng của các lũy thừa $(2m + 1)^{-r}$ hội tụ, và không có gì tăng lên.
:::

::: check chk:hlp-vector-maximal
1. Chứng minh $\sup_j Mf_j \le M(\sup_j |f_j|)$.
2. Vì sao ta không thể lấy $r = 1$ trong @eq:hlp-weight-duality?
3. Cho $f_j = 1_{E_j}$ với các tập rời nhau $E_j$. Định lý nói gì với $p = r$?
:::
