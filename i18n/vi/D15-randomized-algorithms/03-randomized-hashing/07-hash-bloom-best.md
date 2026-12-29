---
title: "Chọn các tham số"
source: content/D15-randomized-algorithms/03-randomized-hashing/07-hash-bloom-best.md
source_hash: "a08c2161"
translator: agent
reviewed_by: ""
---

Một bộ lọc Bloom có hai tham số: số $c = m/n$ bit cho mỗi khóa, và số $k$ hàm băm. Nhiều hàm hơn cho một truy vấn nhiều cơ hội hơn để gặp một bit $0$, nhưng chúng cũng làm đầy mảng nhanh hơn. Mục này tìm $k$ tốt nhất cho xấp xỉ $(1 - e^{-kn/m})^k$ của @prop:hash-bloom-rate. Sau đó nó so sánh bộ nhớ của bộ lọc với bộ nhớ nhỏ nhất mà mọi cấu trúc đều cần.

::: proposition prop:hash-bloom-best (Số hàm tốt nhất) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Cho $c > 0$, và cho $f(k) = (1 - e^{-k/c})^k$ với số thực $k > 0$. Khi đó $f$ giảm trên $(0, k^*]$ và tăng trên $[k^*, \infty)$, trong đó $k^* = c\ln 2$, và
$$ f(k^*) = 2^{-c\ln 2} = \bigl(2^{-\ln 2}\bigr)^c \approx 0.6185^c . $$
Vậy số nguyên $k$ tốt nhất là $\lfloor k^* \rfloor$ hoặc $\lceil k^* \rceil$. Với một tỷ lệ mục tiêu $\varepsilon$, giá trị $f(k^*) = \varepsilon$ cần $c = \log_2(1/\varepsilon)/\ln 2 \approx 1.4427\log_2(1/\varepsilon)$ bit cho mỗi khóa.
:::

::: proof
Đặt $p = e^{-k/c}$, sao cho $k = -c\ln p$, và $p$ chạy từ $1$ xuống $0$ khi $k$ chạy từ $0$ tới $\infty$. Khi đó
$$ \ln f(k) = k\ln(1 - p) = -c\,g(p) , \qquad g(p) = \ln p \,\ln(1 - p) . $$
Vậy $f$ nhỏ ở nơi $g$ lớn. Với $0 < p < 1$,
$$ g'(p) = \frac{\ln(1 - p)}{p} - \frac{\ln p}{1 - p} = \frac{\psi(p)}{p(1 - p)} , \qquad \psi(p) = (1 - p)\ln(1 - p) - p\ln p . $$
Ta có $\psi(1 - p) = -\psi(p)$ và $\psi(\frac{1}{2}) = 0$, và $\psi(p) \to 0$ khi $p \to 0$. Hơn nữa, $\psi'(p) = -\ln(1 - p) - \ln p - 2$ và
$$ \psi''(p) = \frac{1}{1 - p} - \frac{1}{p} = -\frac{1 - 2p}{p(1 - p)} < 0 \quad \text{với } 0 < p < \tfrac{1}{2} . $$
Một hàm lõm ngặt trên $(0, \frac{1}{2}]$ có giới hạn $0$ ở cả hai đầu thì dương ở bên trong. Vậy $\psi > 0$ trên $(0, \frac{1}{2})$, và $\psi < 0$ trên $(\frac{1}{2}, 1)$ theo tính đối xứng. Do đó $g$ tăng trên $(0, \frac{1}{2}]$ và giảm trên $[\frac{1}{2}, 1)$.

Ánh xạ $k \mapsto p$ là giảm, và $p = \frac{1}{2}$ đúng tại $k = c\ln 2$. Vậy $\ln f = -cg$ giảm theo $k$ cho đến $k^*$ và tăng sau đó. Tại $k^*$, $f(k^*) = (\frac{1}{2})^{c\ln 2} = 2^{-c\ln 2}$. Một hàm giảm cho đến $k^*$ và tăng sau đó đạt giá trị nhỏ nhất trên các số nguyên tại $\lfloor k^* \rfloor$ hoặc $\lceil k^* \rceil$. Cuối cùng, $2^{-c\ln 2} = \varepsilon$ nghĩa là $c\ln 2 = \log_2(1/\varepsilon)$, và $1/\ln 2 = 1.4427$ đến bốn chữ số thập phân.
:::

Tại $k$ tốt nhất ta có $p = \frac{1}{2}$, nên khoảng một nửa số bit vẫn là $0$.

::: example ex:hash-bloom-numbers (Tám và mười bit cho mỗi khóa)
Với $c = 8$, số thực tốt nhất là $k^* = 8\ln 2 = 5.545$, với $f(k^*) = 2^{-8\ln 2} = 0.02142$. Các số nguyên cho
$$ f(4) = 0.02397 , \quad f(5) = 0.02168 , \quad f(6) = 0.02158 , \quad f(7) = 0.02293 , $$
nên $k = 6$ là tốt nhất, và nó gần như không thua gì $k^*$. Với $c = 10$ ta được $k^* = 6.931$ và $f(k^*) = 0.008193$, và
$$ f(6) = 0.008436 , \quad f(7) = 0.008194 , \quad f(8) = 0.008455 . $$
@fig:hash-bloom-rate cho thấy cả hai đường cong. Với tỷ lệ $\varepsilon = 0.01$, bộ lọc cần $1.4427\log_2 100 = 9.585$ bit cho mỗi khóa, với $k^* = \log_2 100 = 6.64$.
:::

::: figure fig:hash-bloom-rate {fig=d15-hash-bloom-rate width=0.8}
Tỷ lệ xấp xỉ $(1 - e^{-k/c})^k$ theo $k$ từ $1$ đến $14$, trên thang lôgarit, với $c = m/n = 8$ (nét liền) và $c = 10$ (nét đứt). Các chấm đánh dấu các số nguyên. Các đường mảnh đánh dấu các giá trị nhỏ nhất $0.02142$ tại $k^* = 5.545$ và $0.008193$ tại $k^* = 6.931$.
:::

$1.44\log_2(1/\varepsilon)$ bit cho mỗi khóa có tốt không? Không cấu trúc nào có thể tốt hơn nhiều. Hãy coi một cấu trúc bất kỳ cho các tập gồm $n$ khóa lấy từ một tập vũ trụ $U$ gồm $u$ khóa là hai quy tắc. Quy tắc thứ nhất viết một xâu $\sigma(S)$ gồm $B$ bit cho mỗi tập $S$, và quy tắc thứ hai trả lời một truy vấn $y$ chỉ từ xâu đó. Với một xâu $w$, gọi $Q(w)$ là tập các $y \in U$ nhận câu trả lời “có”.

::: proposition prop:hash-space-lower (Bộ nhớ nhỏ nhất cho một bộ lọc) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Cho $1 \le n < u$ và $0 < \varepsilon < 1$. Giả sử với mọi tập $S \subseteq U$ gồm $n$ khóa, $S \subseteq Q(\sigma(S))$ và $|Q(\sigma(S)) \setminus S| \le \varepsilon(u - n)$. Khi đó, với $M = n + \varepsilon(u - n)$,
$$ 2^B \binom{M'}{n} \ge \binom{u}{n} \quad \text{với } M' = \lfloor M \rfloor , \qquad \text{nên} \qquad B \ge n\log_2\frac{u}{n + \varepsilon(u - n)} . $$
Khi $u/n \to \infty$, vế phải chia cho $n$ tiến tới $\log_2(1/\varepsilon)$.
:::

::: proof
Cố định một xâu $w$ bằng $\sigma(S)$ với ít nhất một $S$. Mỗi $S$ với $\sigma(S) = w$ là một tập con của $Q(w)$ có $n$ khóa, và $Q(w)$ có nhiều nhất $M$ khóa, nên có nhiều nhất $M'$ khóa. Vậy nhiều nhất $\binom{M'}{n}$ tập $S$ có $\sigma(S) = w$. Có nhiều nhất $2^B$ xâu, và mỗi tập trong $\binom{u}{n}$ tập có xâu của nó, nên ta được bất đẳng thức đếm. Tiếp theo,
$$ \frac{\binom{u}{n}}{\binom{M'}{n}} = \prod_{i=0}^{n-1} \frac{u - i}{M' - i} \ge \Bigl(\frac{u}{M'}\Bigr)^n \ge \Bigl(\frac{u}{M}\Bigr)^n , $$
vì $(u - i)/(M' - i) \ge u/M'$ tương đương với $iu \ge iM'$, và điều này đúng vì $M' \le u$. Ở đây $M' \ge n$, vì $M \ge n$. Lấy $\log_2$ cho cận của $B$. Cuối cùng, $u/(n + \varepsilon(u - n)) \to 1/\varepsilon$ khi $u/n \to \infty$.
:::

Chứng minh chỉ đếm, nên nó áp dụng cho mọi cấu trúc. Một bộ lọc Bloom là ngẫu nhiên, nên phép so sánh cần một dạng ngẫu nhiên hóa của cận này, và @exr:hash-space-random chứng minh dạng đó. Nó mất tổng cộng khoảng $\log_2(n+1) + 1.45$ bit, ít hơn $22$ bit với $n = 10^6$. Với $u = 2^{32}$, $n = 10^6$ và $\varepsilon = 0.01$, cận là $6.61$ bit cho mỗi khóa, so với $9.585$ của bộ lọc Bloom (@fig:hash-space). Thừa số $1/\ln 2 = 1.4427$ có thể bỏ được, sai khác một số hạng cộng cho mỗi khóa. @exr:hash-fingerprints làm điều này với các dấu vân tay ngắn, nếu một hàm băm hoàn hảo đối với $S$ vào $n$ ô chỉ tốn một số bit hằng số cho mỗi khóa.

::: figure fig:hash-space {fig=d15-hash-space width=0.8}
Số bit cho mỗi khóa theo tỷ lệ dương tính giả $\varepsilon$, từ $10^{-1}$ đến $10^{-6}$ trên thang lôgarit. Đường nét liền phía trên là bộ lọc Bloom với $k$ tốt nhất, $1.4427\log_2(1/\varepsilon)$ bit. Đường nét liền phía dưới là $\log_2(1/\varepsilon)$. Đường cong nét đứt là cận $\log_2\bigl(u/(n + \varepsilon(u - n))\bigr)$ của @prop:hash-space-lower với $u = 2^{32}$ và $n = 10^6$; nó cong xuống dưới $\log_2(1/\varepsilon)$ khi $\varepsilon$ nhỏ và kết thúc gần $12$ bit.
:::

::: pitfall pit:hash-bloom-best-k (k tốt nhất là cho xấp xỉ)
@prop:hash-bloom-best tối ưu hóa tỷ lệ xấp xỉ. Với một mảng nhỏ, tỷ lệ chính xác có thể lớn hơn nhiều, như với $m = 8$, $n = 1$ và $k = 6$ trong @sec:hash-bloom. Hãy tính công thức chính xác khi $m$ nhỏ.
:::

::: check chk:hash-bloom-best

1. Số nguyên $k$ tốt nhất với $c = 12$ là bao nhiêu?
2. Trong một bộ lọc với $k$ tốt nhất, khoảng bao nhiêu phần số bit là $0$?
3. Vì sao cận dưới của @prop:hash-space-lower không phụ thuộc vào cách cấu trúc trả lời các truy vấn?
:::
